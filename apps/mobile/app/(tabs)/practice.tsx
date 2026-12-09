import { StyleSheet, View } from "react-native";
import { countLabel, isPyqEntry, subjectName } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, H2, LinkRow, P, Screen, Tile } from "../../src/components/ui";
import { titleOf } from "../../src/links";
import { useApp } from "../../src/providers";
import { palette } from "../../src/theme";

const assessments = content.list("assessment");
const subjects = content.practiceSubjects().filter((s) => s !== "AIAPGET");
const totalQuestions = assessments.reduce((a, e) => a + (e.question_count ?? 0), 0);
const pyqSets = assessments.filter(isPyqEntry);
const chapterTests = assessments.filter((a) => !isPyqEntry(a));

/** Practice tab: daily quiz, mock test, revision, then practice by subject, PYQ and chapter tests. */
export default function PracticeTab() {
  const { t, locale } = useApp();
  const other = locale === "hi" ? "en" : "hi";
  return (
    <Screen>
      <View style={st.tiles}>
        <Tile href="/daily-quiz" icon="flash-outline" title={t("daily_quiz")} subtitle={t("daily_quiz_sub")} {...palette.nila} />
        <Tile href="/mock" icon="timer-outline" title={t("mock_test")} subtitle={countLabel(locale, totalQuestions, "questions")} {...palette.sindoor} />
        <Tile href="/flashcards" icon="albums-outline" title={t("nav_flashcards")} subtitle="SM-2" {...palette.plum} />
        <Tile href="/dravya" icon="leaf-outline" title={t("nav_dravya")} {...palette.neem} />
      </View>

      <Card>
        <H2>{t("practice_by_subject")}</H2>
        {subjects.map((s) => (
          <LinkRow key={s} href={{ pathname: "/practice/subject/[subject]", params: { subject: s } }} title={subjectName(s, locale)} subtitle={subjectName(s, other)} />
        ))}
      </Card>

      {pyqSets.length > 0 ? (
        <Card>
          <H2>{t("aiapget_pyq")}</H2>
          <P muted small>{t("aiapget_pyq_note")}</P>
          {pyqSets.map((a) => (
            <LinkRow key={a.content_id} href={{ pathname: "/practice/[id]", params: { id: a.content_id } }} title={titleOf(a)} right={a.question_count ? `${a.question_count}` : undefined} />
          ))}
        </Card>
      ) : null}

      <Card>
        <H2>{t("chapter_tests")}</H2>
        {chapterTests.map((a) => (
          <LinkRow key={a.content_id} href={{ pathname: "/practice/[id]", params: { id: a.content_id } }} title={titleOf(a)} right={a.question_count ? `${a.question_count}` : undefined} />
        ))}
      </Card>
      <P muted small>{t("offline_ready")}</P>
    </Screen>
  );
}

const st = StyleSheet.create({
  tiles: { flexDirection: "row", flexWrap: "wrap", gap: 12 },
});
