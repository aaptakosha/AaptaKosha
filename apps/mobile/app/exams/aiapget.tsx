import { countLabel, isPyqEntry } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, H2, LinkRow, P, Screen } from "../../src/components/ui";
import { titleOf } from "../../src/links";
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
        {pyqSets.map((a) => (
          <LinkRow key={a.content_id} href={{ pathname: "/practice/[id]", params: { id: a.content_id } }} title={titleOf(a)} right={a.question_count ? countLabel(locale, a.question_count, "questions") : undefined} />
        ))}
      </Card>
      <Card style={{ paddingVertical: 4 }}>
        <LinkRow href={{ pathname: "/coming-soon", params: { title: t("subject_notes") } }} title={t("subject_notes")} right={t("coming_soon")} />
        <LinkRow href={{ pathname: "/coming-soon", params: { title: t("model_papers") } }} title={t("model_papers")} right={t("coming_soon")} />
      </Card>
    </Screen>
  );
}
