import { StyleSheet, View } from "react-native";
import { countLabel, isPyqEntry } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, H2, LinkRow, P, Screen, Tile } from "../../src/components/ui";
import { titleOf } from "../../src/links";
import { useApp } from "../../src/providers";
import { paletteFor, useColors, themed } from "../../src/theme";

const assessments = content.list("assessment");
const pyqSets = assessments.filter(isPyqEntry);
const totalQuestions = assessments.reduce((a, e) => a + (e.question_count ?? 0), 0);

/** Exams hub: mock tests, AIAPGET preparation, previous-year questions. */
export default function ExamsScreen() {
  const st = useSt();
  const colors = useColors();

  const { t, locale } = useApp();
  return (
    <Screen>
      <View style={st.grid}>
        <Tile href="/mock" icon="timer-outline" title={t("mock_test")} subtitle={countLabel(locale, totalQuestions, "questions")} {...paletteFor(colors).sindoor} />
        <Tile href="/exams/aiapget" icon="ribbon-outline" title={t("aiapget_prep")} subtitle={t("aiapget_prep_sub")} {...paletteFor(colors).nila} />
      </View>
      <Card>
        <H2>{t("aiapget_pyq")}</H2>
        <P muted small>{t("aiapget_pyq_note")}</P>
        {pyqSets.map((a) => (
          <LinkRow key={a.content_id} href={{ pathname: "/practice/[id]", params: { id: a.content_id } }} title={titleOf(a)} right={a.question_count ? `${a.question_count}` : undefined} />
        ))}
      </Card>
      <Card style={{ paddingVertical: 4 }}>
        <LinkRow href={{ pathname: "/coming-soon", params: { title: t("university_pyq") } }} title={t("university_pyq")} right={t("coming_soon")} />
      </Card>
    </Screen>
  );
}

const useSt = themed((_colors) => StyleSheet.create({ grid: { flexDirection: "row", flexWrap: "wrap", gap: 12 } }));
