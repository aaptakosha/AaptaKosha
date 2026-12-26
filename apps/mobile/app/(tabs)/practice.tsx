import { BAMS_YEARS, countLabel } from "@aaptakosha/core";
import { useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { useCurricula } from "../../src/bams";
import { EntityCard } from "../../src/components/entity-card";
import { ComingSoon, Loading, P, Screen, Tile } from "../../src/components/ui";
import { aiapget, assessments, practiceSubjects } from "../../src/practice-data";
import { useApp } from "../../src/providers";
import { scoreLine, scoreMatch } from "../../src/score";
import { subjectColour, subjectMonogram } from "../../src/subject-visuals";
import { colors, palette } from "../../src/theme";
import { useTheme } from "../../src/theme-mode";
import { titlePair } from "../../src/title-pair";

const totalQuestions = assessments.reduce((a, e) => a + (e.question_count ?? 0), 0);

type TabKey = "y1" | "y2" | "y3" | "aiapget";

/**
 * Practice tab: daily quiz, flashcards and the timed mock, then one professional year at a time —
 * First, Second, Third, AIAPGET — with that year's papers listed under the tabs. A paper is one tap
 * from the top instead of a card the reader scrolls past, and every set is reachable exactly once
 * here: the samhita-wise list is gone because all of its sets already sit under their own paper.
 * Year membership comes from the NCISM curriculum content, not a list in this file.
 */
export default function PracticeTab() {
  const { t, locale, data } = useApp();
  const { mode } = useTheme();
  const curricula = useCurricula();
  const [tab, setTab] = useState<TabKey>("y1");
  if (!curricula) return <Loading />;

  const tabs: { key: TabKey; label: string }[] = [
    ...BAMS_YEARS.map((y) => ({ key: `y${y.year}` as TabKey, label: y.short[locale] })),
    // The tab strip is four narrow tabs: "P-NET" alone here, the full "P-NET (AIAPGET) <year>" in every row below.
    { key: "aiapget" as TabKey, label: "P-NET" },
  ];
  const year = tab === "aiapget" ? undefined : Number(tab.slice(1));
  const curriculum = curricula.find((c) => c.year === year);
  const papers = (curriculum?.subjects ?? []).map((s) => ({
    subject: s,
    sets: practiceSubjects.find((p) => p.id === s.subject_id)?.sets ?? [],
  }));
  const withSets = papers.filter((p) => p.sets.length > 0);
  const questions = withSets.reduce((a, p) => a + p.sets.reduce((b, e) => b + (e.question_count ?? 0), 0), 0);

  return (
    <Screen>
      <View style={st.tiles}>
        <Tile href="/daily-quiz" icon="flash-outline" title={t("daily_quiz")} subtitle={t("daily_quiz_sub")} {...palette.nila} />
        <Tile href="/flashcards" icon="albums-outline" title={t("nav_flashcards")} subtitle="SM-2" {...palette.plum} />
      </View>

      <EntityCard
        href="/mock"
        monogram="Mk"
        accent={colors.sindoor}
        accentInk={colors.sindoor}
        title={locale === "hi" ? "समयबद्ध मॉक टेस्ट" : "Timed mock test"}
        subtitle={locale === "hi" ? "Timed mock test" : "समयबद्ध मॉक टेस्ट"}
        meta={[countLabel(locale, totalQuestions, "questions"), scoreLine(data.attempts, scoreMatch.mock(), locale)].filter(Boolean).join(" · ")}
        soonLabel={t("coming_soon")}
      />

      <View>
        <View style={st.tabs} accessibilityRole="tablist">
          {tabs.map((x) => {
            const on = x.key === tab;
            return (
              <Pressable key={x.key} onPress={() => setTab(x.key)} accessibilityRole="tab" accessibilityState={{ selected: on }} style={[st.tab, on && st.tabOn]}>
                <Text style={[st.tabText, on && st.tabTextOn]} numberOfLines={1}>{x.label}</Text>
              </Pressable>
            );
          })}
        </View>

        {tab === "aiapget" ? (
          <View style={st.list}>
            {aiapget.map((y) => (
              <EntityCard
                key={y.year}
                href={{ pathname: "/practice/aiapget/[year]", params: { year: String(y.year) } }}
                monogram={String(y.year).slice(2)}
                accent={colors.sindoor}
                accentInk={colors.sindoor}
                title={`P-NET (AIAPGET) ${y.year}`}
                subtitle={locale === "hi" ? "आधिकारिक NTA प्रश्नपत्र" : "Official NTA paper"}
                chips={[countLabel(locale, y.questions, "questions"), locale === "hi" ? `${y.parts.length} भाग` : `${y.parts.length} parts`]}
                meta={scoreLine(data.attempts, scoreMatch.assessment(y.parts.map((p) => p.content_id)), locale) || undefined}
                soonLabel={t("coming_soon")}
              />
            ))}
          </View>
        ) : withSets.length ? (
          <>
            <View style={st.sub}>
              <Text style={st.subText}>{`${locale === "hi" ? curriculum?.title_hi ?? "" : curriculum?.title_en ?? ""} · ${papers.length} ${locale === "hi" ? "विषय" : "subjects"}`}</Text>
              <Text style={st.subCount}>{`${countLabel(locale, questions, "questions")}`}</Text>
            </View>
            <View style={st.list}>
              {withSets.map(({ subject, sets }) => {
                const pair = titlePair(locale, subject.name_hi, subject.name_en);
                return (
                  <EntityCard
                    key={subject.subject_id}
                    href={{ pathname: "/practice/subject/[subject]", params: { subject: subject.subject_id } }}
                    monogram={subjectMonogram(subject.subject_id, locale)}
                    accent={subjectColour(subject.subject_id, mode).tile}
                    accentInk={subjectColour(subject.subject_id, mode).ink}
                    title={pair.sa}
                    subtitle={pair.en}
                    chips={[locale === "hi" ? `${sets.length} सेट` : `${sets.length} sets`, countLabel(locale, sets.reduce((a, e) => a + (e.question_count ?? 0), 0), "questions")]}
                    meta={scoreLine(data.attempts, scoreMatch.subject(subject.subject_id), locale) || undefined}
                    soonLabel={t("coming_soon")}
                  />
                );
              })}
            </View>
          </>
        ) : (
          <View style={{ marginTop: 12 }}>
            <ComingSoon title={locale === "hi" ? curriculum?.title_hi ?? "" : curriculum?.title_en ?? ""} note={t("coming_soon_note")} />
          </View>
        )}
      </View>

      <P muted small>{t("offline_ready")}</P>
    </Screen>
  );
}

const st = StyleSheet.create({
  tiles: { flexDirection: "row", flexWrap: "wrap", gap: 12 },
  tabs: { flexDirection: "row", gap: 3, backgroundColor: colors.paperDeep, borderRadius: 13, padding: 3 },
  // 14 + a 16dp line = 44dp, Android's minimum touch target; the container grows to 52.
  tab: { flex: 1, alignItems: "center", justifyContent: "center", paddingVertical: 14, borderRadius: 10, borderWidth: 1, borderColor: "transparent" },
  tabOn: { backgroundColor: colors.card, borderColor: colors.line },
  tabText: { fontSize: 12.5, fontWeight: "600", letterSpacing: 0.2, color: colors.muted },
  tabTextOn: { color: colors.forest, fontWeight: "700" },
  sub: { flexDirection: "row", alignItems: "baseline", justifyContent: "space-between", gap: 10, marginTop: 10 },
  subText: { flexShrink: 1, fontSize: 11.5, color: colors.muted },
  subCount: { fontSize: 11.5, fontWeight: "700", color: colors.muted },
  list: { marginTop: 2 },
});
