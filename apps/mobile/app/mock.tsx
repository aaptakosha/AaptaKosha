import { questionPool } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Quiz } from "../src/components/quiz";
import { Loading, Notice, P, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";
import { useAsync } from "../src/use-content";

/** Timed mock test: 50 questions drawn from every chapter, 60 s each, auto-submits at 0:00. */
export default function MockScreen() {
  const { t } = useApp();
  const pool = useAsync(async () => {
    const assessments = await content.assessments();
    return { questions: questionPool(assessments), subjects: [...new Set(assessments.map((a) => a.subject_id))] };
  }, []);
  if (!pool) return <Loading />;
  return (
    <Screen>
      <P muted>{t("mock_test_desc")}</P>
      {pool.questions.length ? (
        <Quiz questions={pool.questions} mode="mock" subjectIds={pool.subjects} mock={{ count: 50, secondsPerQuestion: 60 }} />
      ) : (
        <Notice>{t("no_content_yet")}</Notice>
      )}
    </Screen>
  );
}
