import { dayKey, isPyqEntry, pickDailyQuestions, questionPool } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Quiz } from "../src/components/quiz";
import { Loading, Notice, P, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";
import { useAsync } from "../src/use-content";

/** Daily Quiz: 10 questions from the chapter tests, the same set for everyone on a given day. */
export default function DailyQuizScreen() {
  const { t } = useApp();
  const today = dayKey();
  const pool = useAsync(async () => {
    const assessments = await content.getMany("assessment", (e) => !isPyqEntry(e));
    return {
      questions: pickDailyQuestions(questionPool(assessments), today, 10),
      subjects: [...new Set(assessments.map((a) => a.subject_id))],
    };
  }, [today]);
  if (!pool) return <Loading />;
  return (
    <Screen>
      <P muted>{t("daily_quiz_sub")} · {today}</P>
      {pool.questions.length ? (
        <Quiz key={today} questions={pool.questions} mode="practice" subjectIds={pool.subjects} />
      ) : (
        <Notice>{t("no_content_yet")}</Notice>
      )}
    </Screen>
  );
}
