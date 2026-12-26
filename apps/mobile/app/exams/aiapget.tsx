import { aiapgetYears, countLabel, isPyqEntry } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, H2, LinkRow, P, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";

const pyqSets = content.list("assessment").filter(isPyqEntry);

/** AIAPGET preparation: official previous-year papers now; subject-wise notes and model papers are coming. */
export default function AiapgetScreen() {
  const { t, locale } = useApp();
  return (
    <Screen>
      <P muted>{t("aiapget_prep_sub")}</P>
      <Card>
        <H2>{t("aiapget_pyq")}</H2>
        {aiapgetYears(pyqSets).map((y) => (
          <LinkRow key={y.year} href={{ pathname: "/practice/aiapget/[year]", params: { year: String(y.year) } }} title={`P-NET (AIAPGET) ${y.year}`} right={countLabel(locale, y.questions, "questions")} />
        ))}
      </Card>
      <Card style={{ paddingVertical: 4 }}>
        <LinkRow href={{ pathname: "/coming-soon", params: { title: t("subject_notes") } }} title={t("subject_notes")} right={t("coming_soon")} />
        <LinkRow href={{ pathname: "/coming-soon", params: { title: t("model_papers") } }} title={t("model_papers")} right={t("coming_soon")} />
      </Card>
    </Screen>
  );
}
