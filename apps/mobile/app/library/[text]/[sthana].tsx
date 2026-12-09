import { Stack, useLocalSearchParams } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { countLabel, samhitaSthanas, TEXT_TITLES } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { ComingSoon, LinkRow, P, Screen } from "../../../src/components/ui";
import { useApp } from "../../../src/providers";
import { colors, samhitaAccent } from "../../../src/theme";

const chapters = content.list("samhita_chapter");
const MARK = { full: "●", partial: "◐", outline: "○" } as const;

/** Chapters of one Sthana, in order, with reading progress. */
export default function SthanaChapters() {
  const { text, sthana } = useLocalSearchParams<{ text: string; sthana: string }>();
  const { t, locale, data } = useApp();
  const s = text ? samhitaSthanas(text, chapters).find((x) => x.section_id === sthana) : undefined;
  const title = TEXT_TITLES[text ?? ""];
  if (!s || !title) return <Screen><P>Not found</P></Screen>;
  const accent = samhitaAccent(text);
  return (
    <Screen>
      <Stack.Screen options={{ title: s.title[locale], headerTintColor: accent.ink }} />
      <View style={[st.head, { borderLeftColor: accent.strong }]}>
        <Text style={[st.eyebrow, { color: accent.ink }]}>{title[locale]}</Text>
        <Text style={st.title}>{s.title.hi}</Text>
        <Text style={st.sub}>{s.title.en}{s.chapters.length ? ` · ${countLabel(locale, s.chapters.length, "chapters")}` : ""}</Text>
      </View>
      {s.status === "soon" ? (
        <ComingSoon title={t("coming_soon")} note={t("coming_soon_note")} icon="book-outline" />
      ) : (
        <>
          <P muted small>● {t("completeness_full")}{"\n"}◐ {t("completeness_partial")}</P>
          <View style={st.list}>
            {s.chapters.map((c) => {
              const p = data.progress[c.content_id];
              const mark = c.completeness ? MARK[c.completeness] : "";
              return (
                <LinkRow
                  key={c.content_id}
                  href={{ pathname: "/samhita/[id]", params: { id: c.content_id } }}
                  title={`${c.chapter_no ?? ""}. ${c.title_hi ?? c.content_id}`}
                  subtitle={c.title_en}
                  right={p ? `${p.percent}% ${mark}` : mark || undefined}
                />
              );
            })}
          </View>
        </>
      )}
    </Screen>
  );
}

const st = StyleSheet.create({
  head: { borderLeftWidth: 4, paddingLeft: 12, gap: 2 },
  eyebrow: { fontSize: 12, fontWeight: "700", letterSpacing: 0.6, textTransform: "uppercase" },
  title: { fontSize: 24, fontWeight: "700", color: colors.ink },
  sub: { fontSize: 14, color: colors.muted },
  list: { backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, overflow: "hidden" },
});
