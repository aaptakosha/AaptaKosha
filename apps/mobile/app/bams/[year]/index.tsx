import { Link, Stack, useLocalSearchParams } from "expo-router";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { BAMS_YEARS, subjectPapers } from "@aaptakosha/core";
import { ComingSoon, Loading, P, Screen } from "../../../src/components/ui";
import { useCurricula } from "../../../src/bams";
import { useApp } from "../../../src/providers";
import { colors } from "../../../src/theme";

/** One professional year: its subjects, each with Paper 1 / Paper 2 chapter counts. */
export default function YearScreen() {
  const { year } = useLocalSearchParams<{ year: string }>();
  const { t, locale } = useApp();
  const curricula = useCurricula();
  const y = BAMS_YEARS.find((x) => String(x.year) === year);
  if (!y) return <Screen><P>Not found: {year}</P></Screen>;
  if (!curricula) return <Loading />;
  const c = curricula.find((x) => x.year === y.year);
  const other = locale === "hi" ? "en" : "hi";
  return (
    <Screen>
      <Stack.Screen options={{ title: y.short[locale] }} />
      <Text style={st.h1}>{y.title[locale]}</Text>
      <P muted>{y.title[other]}{c ? ` · NCISM ${c.version}` : ""}</P>
      {!c ? (
        <ComingSoon title={t("coming_soon")} note={t("coming_soon_note")} icon="school-outline" />
      ) : (
        c.subjects.map((s) => {
          const papers = subjectPapers(s);
          return (
            <Link key={s.subject_id} href={{ pathname: "/bams/[year]/[subject]", params: { year: String(y.year), subject: s.subject_id } }} asChild>
              <Pressable accessibilityRole="link" style={({ pressed }) => [st.card, { opacity: pressed ? 0.88 : 1 }]}>
                <View style={{ flex: 1, gap: 4 }}>
                  <Text style={st.title}>{locale === "hi" ? s.name_hi ?? s.name_en : s.name_en}</Text>
                  <Text style={st.sub}>{locale === "hi" ? s.name_en : s.name_hi ?? ""} · {s.subject_id}</Text>
                  <View style={st.papers}>
                    {papers.map((p) => (
                      <Text key={p.node.node_id} style={st.paper}>{p.label[locale]} · {p.chapters.length} {t("paper_chapters")}</Text>
                    ))}
                  </View>
                </View>
                <Text style={st.chev}>›</Text>
              </Pressable>
            </Link>
          );
        })
      )}
    </Screen>
  );
}

const st = StyleSheet.create({
  h1: { fontSize: 24, fontWeight: "700", color: colors.ink },
  card: { flexDirection: "row", alignItems: "center", backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, padding: 14, gap: 8, borderLeftWidth: 4, borderLeftColor: colors.nila },
  title: { fontSize: 17, fontWeight: "700", color: colors.ink },
  sub: { fontSize: 13, color: colors.muted },
  papers: { flexDirection: "row", flexWrap: "wrap", gap: 6, marginTop: 2 },
  paper: { fontSize: 12, color: colors.nila, backgroundColor: colors.nilaSoft, paddingHorizontal: 8, paddingVertical: 3, borderRadius: 999, overflow: "hidden" },
  chev: { fontSize: 24, color: colors.muted },
});
