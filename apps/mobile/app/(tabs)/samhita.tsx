import { countLabel, samhitaSthanas, TEXT_TITLES } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { StyleSheet, Text, View } from "react-native";
import { EntityCard } from "../../src/components/entity-card";
import { ComingRow, LibraryGroupHead } from "../../src/components/library-row";
import { Screen } from "../../src/components/ui";
import { LIBRARY_GROUPS, libraryGroupOf, libraryRankOf, type LibraryGroupId } from "../../src/library-texts";
import { useApp } from "../../src/providers";
import { SAMHITA_SHORT, samhitaAccentKey } from "../../src/theme";
import { useTheme } from "../../src/theme-mode";
import { titlePair } from "../../src/title-pair";

const chapters = content.list("samhita_chapter");

type Row =
  | { kind: "text"; id: string; title: { hi: string; en: string }; sthanas: number; held: number; soon: number; done: number }
  | { kind: "coming"; id: string; title: { hi: string; en: string } };

const fmt = (template: string, a: string | number, b?: string | number) =>
  template.split("{a}").join(String(a)).split("{b}").join(String(b ?? ""));

/**
 * Samhita library: the texts the library holds as cards (monogram panel in the text's colour, counts
 * under the title, read progress on the card rule), the classics it has an introduction for as one-line
 * "coming" rows, all under the group they belong to. The card is the same component the subject screens
 * use, so the two lists cannot drift apart. Groups and their order live in src/library-texts.ts.
 */
export default function SamhitaTab() {
  const { t, locale, data } = useApp();
  const { palette, colors } = useTheme();

  const rows: Row[] = [];
  for (const text of content.samhitaLibrary()) {
    const sthanas = samhitaSthanas(text.text_id, chapters);
    const own = sthanas.flatMap((x) => x.chapters);
    const live = sthanas.filter((x) => x.status === "live").length;
    const done = own.filter((c) => data.progress[c.content_id]?.status === "completed").length;
    rows.push({ kind: "text", id: text.text_id, title: text.title, sthanas: sthanas.length, held: own.length, soon: sthanas.length - live, done });
  }
  for (const entry of content.introNotesWithoutChapters()) {
    if (!entry.text_id) continue;
    rows.push({ kind: "coming", id: entry.text_id, title: TEXT_TITLES[entry.text_id] ?? { hi: entry.text_id, en: entry.text_id } });
  }

  const byGroup: Record<string, Row[]> = {};
  for (const r of rows) (byGroup[libraryGroupOf(r.id)] ??= []).push(r);
  for (const list of Object.values(byGroup))
    list.sort((a, b) => {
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
        <Text style={[st.headSub, { color: colors.muted }]}>{t("samhita_library_sub")}</Text>
        <Text style={[st.headCount, { color: colors.muted }]}>{fmt(t("samhita_library_count"), inLibrary, rows.length)}</Text>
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
              const meta = [sthanaLabel(r.sthanas), countLabel(locale, r.held, "chapters"), r.soon ? `${r.soon} ${t("coming_soon").toLowerCase()}` : ""]
                .filter(Boolean)
                .join(" · ");
              const accent = palette[samhitaAccentKey(r.id)];
              return (
                <EntityCard
                  key={r.id}
                  href={{ pathname: "/library/[text]", params: { text: r.id } }}
                  monogram={code}
                  accent={accent.strong}
                  accentInk={accent.ink}
                  title={pair.sa}
                  subtitle={pair.en}
                  meta={meta}
                  progress={{ done: r.done, total: r.held }}
                  soonLabel={t("coming_soon")}
                  size="samhita"
                />
              );
            })}
          </View>
        );
      })}
    </Screen>
  );
}

const st = StyleSheet.create({
  head: { flexDirection: "row", alignItems: "baseline", justifyContent: "space-between", gap: 10, marginBottom: 2 },
  headSub: { flexShrink: 1, fontSize: 12.5 },
  headCount: { fontSize: 11.5, fontWeight: "700" },
  group: { marginTop: 4, gap: 10 },
});
