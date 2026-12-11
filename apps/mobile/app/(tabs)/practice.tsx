import { StyleSheet, View } from "react-native";
import { countLabel, subjectName } from "@aaptakosha/core";
import { GroupTitle, LevelCard } from "../../src/components/level-card";
import { P, Screen, Tile } from "../../src/components/ui";
import { aiapget, assessments, practiceSubjects, samhitaPractice } from "../../src/practice-data";
import { useApp } from "../../src/providers";
import { scoreLine, scoreMatch } from "../../src/score";
import { colors, palette, samhitaAccent } from "../../src/theme";
import { titlePair } from "../../src/title-pair";

const totalQuestions = assessments.reduce((a, e) => a + (e.question_count ?? 0), 0);

/** Practice tab: daily quiz, timed mock (best score), flashcards; then subject-wise, Samhita-wise and AIAPGET year cards. */
export default function PracticeTab() {
  const { t, locale, data } = useApp();
  const soon = t("coming_soon");
  return (
    <Screen>
      <View style={st.tiles}>
        <Tile href="/daily-quiz" icon="flash-outline" title={t("daily_quiz")} subtitle={t("daily_quiz_sub")} {...palette.nila} />
        <Tile href="/flashcards" icon="albums-outline" title={t("nav_flashcards")} subtitle="SM-2" {...palette.plum} />
      </View>
      <LevelCard href="/mock" number="⏱" sa={locale === "hi" ? "समयबद्ध मॉक टेस्ट" : "Timed mock test"} en={countLabel(locale, totalQuestions, "questions")} extra={scoreLine(data.attempts, scoreMatch.mock(), locale)} accent={colors.sindoor} soonLabel={soon} />

      <GroupTitle>{locale === "hi" ? "विषयानुसार" : "Subject-wise"}</GroupTitle>
      {practiceSubjects.map((s) => (
        <LevelCard key={s.id} href={{ pathname: "/practice/subject/[subject]", params: { subject: s.id } }} number={s.id.replace(/^AyUG-/, "")} {...titlePair(locale, subjectName(s.id, "hi"), subjectName(s.id, "en"))} chips={[`MCQ ${s.sets.reduce((a, e) => a + (e.question_count ?? 0), 0)}`, locale === "hi" ? `${s.sets.length} सेट` : `${s.sets.length} sets`]} extra={scoreLine(data.attempts, scoreMatch.subject(s.id), locale)} accent={colors.nila} soonLabel={soon} />
      ))}

      <GroupTitle>{locale === "hi" ? "संहितानुसार" : "Samhita-wise"}</GroupTitle>
      {samhitaPractice.map((x) => (
        <LevelCard key={x.text.text_id} href={x.chapters ? { pathname: "/practice/samhita/[text]", params: { text: x.text.text_id } } : undefined} {...titlePair(locale, x.text.title.sa, x.text.title.en)} chips={[`MCQ ${x.mcq}`, locale === "hi" ? `${x.chapters} अध्याय` : `${x.chapters} ch`]} accent={samhitaAccent(x.text.text_id).strong} soonLabel={soon} />
      ))}

      <GroupTitle>AIAPGET</GroupTitle>
      {aiapget.map((y) => (
        <LevelCard key={y.year} href={{ pathname: "/practice/aiapget/[year]", params: { year: String(y.year) } }} number={String(y.year)} sa={`AIAPGET ${y.year}`} en={locale === "hi" ? "आधिकारिक NTA प्रश्नपत्र" : "Official NTA paper"} chips={[`MCQ ${y.questions}`, locale === "hi" ? `${y.parts.length} भाग` : `${y.parts.length} parts`]} extra={scoreLine(data.attempts, scoreMatch.assessment(y.parts.map((p) => p.content_id)), locale)} accent={colors.sindoor} soonLabel={soon} />
      ))}
      <P muted small>{t("offline_ready")}</P>
    </Screen>
  );
}

const st = StyleSheet.create({
  tiles: { flexDirection: "row", flexWrap: "wrap", gap: 12 },
});
