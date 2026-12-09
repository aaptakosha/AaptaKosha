import { Stack, useLocalSearchParams } from "expo-router";
import { countLabel, questionPool, subjectName } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Quiz } from "../../../src/components/quiz";
import { H1, Loading, P, Screen } from "../../../src/components/ui";
import { useApp } from "../../../src/providers";
import { useAsync } from "../../../src/use-content";

/** All questions for one subject in practice mode. */
export default function SubjectPractice() {
  const { subject } = useLocalSearchParams<{ subject: string }>();
  const { locale } = useApp();
  const questions = useAsync(async () => questionPool(await content.assessments(subject ? [subject] : ["-"])), [subject]);
  if (!questions) return <Loading />;
  if (!subject || !questions.length) return <Screen><P>Not found: {subject}</P></Screen>;
  return (
    <Screen>
      <Stack.Screen options={{ title: subjectName(subject, "en") }} />
      <H1>{subjectName(subject, "hi")}</H1>
      <P muted>{`${subjectName(subject, "en")} · ${countLabel(locale, questions.length, "questions")}`}</P>
      <Quiz questions={questions} mode="practice" subjectIds={[subject]} />
    </Screen>
  );
}
