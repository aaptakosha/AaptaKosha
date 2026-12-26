import { countLabel, samhitaSthanas, textYearCounts, TEXT_TITLES, subjectYearMap } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { useMemo } from "react";
import { StyleSheet, Text, View } from "react-native";
import { ComingRow, LibraryGroupHead, LibraryRow } from "../../src/components/library-row";
import { Screen } from "../../src/components/ui";
import { useCurricula } from "../../src/bams";
import { LIBRARY_GROUPS, libraryGroupOf, libraryRankOf, type LibraryGroupId } from "../../src/library-texts";
import { useApp } from "../../src/providers";
import { useYear } from "../../src/year";
import { SAMHITA_SHORT, samhitaAccent, useColors, themed } from "../../src/theme";
import { titlePair } from "../../src/title-pair";

const chapters = content.list("samhita_chapter");

type Row =
  | { kind: "text"; id: string; title: { hi: string; en: string }; sthanas: number; held: number; soon: number; done: number; mine: number }
  | { kind: "coming"; id: string; title: { hi: string; en: string }; mine: number };

const fmt = (template: string, a: string | number, b?: string | number) =>
  template.split("{a}").join(String(a)).split("{b}").join(String(b ?? ""));

/**
 * Samhita library: the texts the library holds as rows (colour spine, counts above the title, read
 * progress on the row rule), the classics it has an introduction for as one-line "coming" rows, all
 * under the group they belong to. Groups and their order live in src/library-texts.ts.
 *
 * A reader who has chosen a year sees that year's texts first inside their group, marked "Your year":
 * which chapters belong to which year comes from the curriculum and the registry, not from a list here.
 */
export default function SamhitaTab() {
  const colors = useColors();  const st = useSt();

  const { t, locale, data } = useApp();
  const { year } = useYear();
  const curricula = useCurricula();
  const counts = useMemo(
    () => textYearCounts(chapters, subjectYearMap(curricula ?? []), year),
    [curricula, year],
  );

  const rows: Row[] = [];
  for (const text of content.samhitaLibrary()) {
    const sthanas = samhitaSthanas(text.text_id, chapters);
    const own = sthanas.flatMap((x) => x.chapters);
    const live = sthanas.filter((x) => x.status === "live").length;
    const done = own.filter((c) => data.progress[c.content_id]?.status === "completed").length;
    rows.push({ kind: "text", id: text.text_id, title: text.title, sthanas: sthanas.length, held: own.length, soon: sthanas.length - live, done, mine: counts.get(text.text_id) ?? 0 });
  }
  for (const entry of content.introNotesWithoutChapters()) {
    if (!entry.text_id) continue;
    rows.push({ kind: "coming", id: entry.text_id, title: TEXT_TITLES[entry.text_id] ?? { hi: entry.text_id, en: entry.text_id }, mine: 0 });
  }

  const byGroup: Record<string, Row[]> = {};
  for (const r of rows) (byGroup[libraryGroupOf(r.id)] ??= []).push(r);
  for (const list of Object.values(byGroup))
    list.sort((a, b) => {
      // The reader's own year first, then the library's usual order.
      if (a.mine !== b.mine) return b.mine - a.mine;
      if (a.kind !== b.kind) return a.kind === "text" ? -1 : 1;
      const ra = libraryRankOf(a.id);
      const rb = libraryRankOf(b.id);
      return ra !== rb ? ra - rb : a.title.en.localeCompare(b.title.en);
    });

  const inLibrary = rows.filter((r) => r.kind === "text").length;
  const sthanaLabel = (n: number) => `${n} ${n === 1 ? t("sthana") : t("sthanas")}`.toLowerCase();

  return (
    <Screen>
      <View style={st.head}>
        <Text style={st.headSub}>{year ? t("year_your_note") : t("samhita_library_sub")}</Text>
        <Text style={st.headCount}>{fmt(t("samhita_library_count"), inLibrary, rows.length)}</Text>
      </View>
      {LIBRARY_GROUPS.map((group: { id: LibraryGroupId; label: { en: string; hi: string } }) => {
        const list = byGroup[group.id];
        if (!list?.length) return null;
        return (
          <View key={group.id} style={st.group}>
            <LibraryGroupHead label={locale === "hi" ? group.label.hi : group.label.en} />
            {list.map((r) => {
              const pair = titlePair(locale, r.title.hi, r.title.en);
              const code = SAMHITA_SHORT[r.id]?.[locale] ?? "";
              if (r.kind === "coming") return <ComingRow key={r.id} code={code} main={pair.sa} sub={pair.en} mark={t("coming_soon")} />;
              const meta = [
                r.mine ? t("year_your") : "",
                sthanaLabel(r.sthanas),
                countLabel(locale, r.held, "chapters"),
                r.soon ? `${r.soon} ${t("coming_soon").toLowerCase()}` : "",
              ]
                .filter(Boolean)
                .join(" · ");
              return (
                <LibraryRow
                  key={r.id}
                  href={{ pathname: "/library/[text]", params: { text: r.id } }}
                  code={code}
                  meta={meta}
                  state={r.done === 0 ? t("not_started") : fmt(t("read_progress"), r.done, r.held)}
                  main={pair.sa}
                  sub={pair.en}
                  accent={samhitaAccent(colors, r.id).strong}
                  progress={{ done: r.done, total: r.held }}
                />
              );
            })}
          </View>
        );
      })}
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  head: { flexDirection: "row", alignItems: "baseline", justifyContent: "space-between", gap: 10, marginBottom: 2 },
  headSub: { flexShrink: 1, fontSize: 12.5, color: colors.muted },
  headCount: { fontSize: 11.5, fontWeight: "700", color: colors.muted },
  group: { marginTop: 4 },
}));
