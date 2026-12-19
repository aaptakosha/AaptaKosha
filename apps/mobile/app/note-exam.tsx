import { Stack, router, useLocalSearchParams } from "expo-router";
import { useEffect, useState } from "react";
import { View } from "react-native";
import { noteExam, noteExamMcqs, noteExamSource, questionPool, type NoteExam, type PoolQuestion, type StudyNote } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Markdown } from "../src/components/markdown";
import { Quiz } from "../src/components/quiz";
import { Button, Card, Eyebrow, H1, H2, Loading, P, Screen } from "../src/components/ui";
import { titleOf } from "../src/links";
import { useApp } from "../src/providers";

type Loaded = { doc: StudyNote; exam: NoteExam; assessmentQuestions?: PoolQuestion[] };

/**
 * Exam practice taken from study notes: part "written" shows SAQ / LAQ / viva blocks,
 * part "mcq" plays the note's MCQs as a quiz (and shows any it could not parse as text).
 */
export default function NoteExamScreen() {
  const { ids, part } = useLocalSearchParams<{ ids: string; part?: string }>();
  const { locale } = useApp();
  const hi = locale === "hi";
  const list = (ids ?? "").split(",").filter((id) => content.entry(id)?.kind === "study_note");
  const mcq = part === "mcq";
  const [docs, setDocs] = useState<Loaded[] | null>(null);
  useEffect(() => {
    let alive = true;
    setDocs(null);
    Promise.all(
      list.map(async (id) => {
        const doc = await content.get(id, "study_note");
        const exam = noteExam(noteExamSource(doc));
        const assessmentQuestions =
          doc.exam_md && doc.related?.assessment
            ? await content.get(doc.related.assessment, "assessment").then((a) => questionPool([a])).catch((): PoolQuestion[] => [])
            : undefined;
        return { doc, exam, assessmentQuestions };
      }),
    ).then(
      (ds) => alive && setDocs(ds),
      () => alive && setDocs([]),
    );
    return () => {
      alive = false;
    };
    // list is derived from ids
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ids]);

  const title = mcq ? (hi ? "MCQ अभ्यास" : "MCQ practice") : hi ? "लघु/दीर्घ प्रश्न · मौखिक" : "SAQ / LAQ · Viva";
  if (!list.length) return <Screen><P>Not found</P></Screen>;
  if (!docs) return <Loading />;

  if (mcq) {
    const questions: PoolQuestion[] = docs.flatMap(({ doc, exam, assessmentQuestions }) =>
      assessmentQuestions?.length
        ? assessmentQuestions
        : noteExamMcqs(doc.content_id, exam).map((q) => ({ ...q, assessment_id: doc.content_id, subject_id: doc.subject_id ?? "" })),
    );
    const unparsed = docs.filter(({ doc, exam, assessmentQuestions }) => exam.mcqBlocks.length && !assessmentQuestions?.length && !noteExamMcqs(doc.content_id, exam).length);
    return (
      <Screen>
        <Stack.Screen options={{ title }} />
        <H1>{title}</H1>
        <P muted small>{hi ? "परीक्षा अभ्यास।" : "Exam practice."}</P>
        {questions.length ? <Quiz questions={questions} mode="practice" subjectIds={[...new Set(docs.map((d) => d.doc.subject_id ?? ""))].filter(Boolean)} /> : null}
        {unparsed.map(({ doc, exam }) => (
          <Card key={doc.content_id}>
            <Eyebrow>{titleOf(content.entry(doc.content_id))}</Eyebrow>
            {exam.mcqBlocks.map((b, i) => (
              <View key={i} style={{ gap: 4 }}>
                <H2>{b.heading}</H2>
                <Markdown source={b.md} />
              </View>
            ))}
          </Card>
        ))}
      </Screen>
    );
  }

  return (
    <Screen>
      <Stack.Screen options={{ title }} />
      <H1>{title}</H1>
      {docs.map(({ doc, exam }) => (
        <View key={doc.content_id} style={{ gap: 10 }}>
          {docs.length > 1 ? <Eyebrow>{titleOf(content.entry(doc.content_id))}</Eyebrow> : null}
          {exam.written.map((b, i) => (
            <Card key={i}>
              <H2>{b.heading}</H2>
              <Markdown source={b.md} />
            </Card>
          ))}
          <Button small variant="ghost" title={`📖 ${hi ? "पूरे नोट्स" : "Full notes"}`} onPress={() => router.push({ pathname: "/study/[id]", params: { id: doc.content_id } })} />
        </View>
      ))}
    </Screen>
  );
}
