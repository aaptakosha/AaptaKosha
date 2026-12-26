import { Stack, router, useLocalSearchParams } from "expo-router";
import { useEffect, useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import {
  noteExam,
  noteExamMcqs,
  noteExamSource,
  questionPool,
  type NoteExam,
  type PoolQuestion,
  type StudyNote,
  type WrittenBlock,
} from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Markdown } from "../src/components/markdown";
import { Quiz } from "../src/components/quiz";
import { Button, Card, Eyebrow, H1, H2, Loading, Notice, P, Screen } from "../src/components/ui";
import { titleOf } from "../src/links";
import { useApp } from "../src/providers";
import { themed } from "../src/theme";

/** Exam material the note points at through related.assessment: MCQs and SAQ/LAQ/viva blocks. */
type Set = { questions: PoolQuestion[]; written: WrittenBlock[] };
type Loaded = { doc: StudyNote; exam: NoteExam; set?: Set };

const KIND_LABEL: Record<string, string> = { saq: "SAQ", laq: "LAQ", viva: "Viva" };

/**
 * Exam practice taken from study notes: part "written" shows SAQ / LAQ / viva blocks,
 * part "mcq" plays the note's MCQs as a quiz (and shows any it could not parse as text).
 *
 * Exam material lives either in the note's own markdown (legacy notes, exam_md / body_md
 * headings) or, once migrated, in the assessment set the note names; the set wins when the note
 * names one, exactly as on the website. Reading only the markdown left every migrated note — 253
 * of them — showing an empty page, which is what the chapter chips were advertising as full.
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
      list.map(async (id): Promise<Loaded> => {
        const doc = await content.get(id, "study_note");
        const exam = noteExam(noteExamSource(doc));
        const setId = doc.related?.assessment;
        const set =
          setId && content.entry(setId)?.kind === "assessment"
            ? await content
                .get(setId, "assessment")
                .then((a) => ({ questions: questionPool([a]), written: a.written ?? [] }))
                .catch((): Set => ({ questions: [], written: [] }))
            : undefined;
        return { doc, exam, set };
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
    const questions: PoolQuestion[] = docs.flatMap(({ doc, exam, set }) =>
      set?.questions.length
        ? set.questions
        : noteExamMcqs(doc.content_id, exam).map((q) => ({ ...q, assessment_id: doc.content_id, subject_id: doc.subject_id ?? "" })),
    );
    const unparsed = docs.filter(({ doc, exam, set }) => exam.mcqBlocks.length && !set?.questions.length && !noteExamMcqs(doc.content_id, exam).length);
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
        {!questions.length && !unparsed.length ? (
          <Notice>{hi ? "इस अध्याय के लिए अभी कोई प्रश्न नहीं लिखा गया।" : "No questions written for this chapter yet."}</Notice>
        ) : null}
      </Screen>
    );
  }

  return (
    <Screen>
      <Stack.Screen options={{ title }} />
      <H1>{title}</H1>
      {docs.map(({ doc, exam, set }) => (
        <View key={doc.content_id} style={{ gap: 10 }}>
          {docs.length > 1 ? <Eyebrow>{titleOf(content.entry(doc.content_id))}</Eyebrow> : null}
          {set?.written.length ? (
            <WrittenBlocks blocks={set.written} />
          ) : (
            exam.written.map((b, i) => (
              <Card key={i}>
                <H2>{b.heading}</H2>
                <Markdown source={b.md} />
              </Card>
            ))
          )}
          {!set?.written.length && !exam.written.length ? (
            <Notice>{hi ? "इस अध्याय के लिए अभी कोई लघु/दीर्घ प्रश्न नहीं लिखा गया।" : "No SAQ / LAQ written for this chapter yet."}</Notice>
          ) : null}
          <Button small variant="ghost" title={`📖 ${hi ? "पूरे नोट्स" : "Full notes"}`} onPress={() => router.push({ pathname: "/study/[id]", params: { id: doc.content_id } })} />
        </View>
      ))}
    </Screen>
  );
}

/**
 * SAQ / LAQ / viva practice carried by the note's assessment set (assessment.written), the same
 * shape the website renders. The answer stays collapsed so the question can be attempted first.
 */
function WrittenBlocks({ blocks }: { blocks: WrittenBlock[] }) {  const st = useSt();

  const { locale } = useApp();
  const hi = locale === "hi";
  const [open, setOpen] = useState<Record<string, boolean>>({});
  return (
    <>
      {blocks.map((block, i) => (
        <Card key={`${block.heading}-${i}`}>
          <H2>{block.heading}</H2>
          {block.questions.map((q, n) => {
            const answer = q.answer_points ?? q.explanation_hi;
            const shown = !!open[q.question_id];
            return (
              <View key={q.question_id} style={st.q}>
                <P>
                  <Text style={st.kind}>{KIND_LABEL[q.kind] ?? q.kind}</Text>
                  <Text style={st.n}> {n + 1}. </Text>
                  {q.prompt_hi}
                  {q.marks ? <Text style={st.marks}> · {q.marks} {hi ? "अंक" : "marks"}</Text> : null}
                </P>
                {answer ? (
                  <>
                    <Pressable
                      onPress={() => setOpen((m) => ({ ...m, [q.question_id]: !shown }))}
                      accessibilityRole="button"
                      accessibilityState={{ expanded: shown }}
                      hitSlop={6}
                    >
                      <Text style={st.toggle}>
                        {shown ? `▾ ${hi ? "उत्तर छिपाएँ" : "Hide answer"}` : `▸ ${hi ? "उत्तर दिखाएँ" : "Show answer"}`}
                      </Text>
                    </Pressable>
                    {shown ? (
                      <View style={st.answer}>
                        {q.answer_points ? (
                          <>
                            <Text style={st.answerLabel}>{hi ? "उत्तर" : "Answer"}</Text>
                            <Markdown source={q.answer_points} />
                          </>
                        ) : null}
                        {q.explanation_hi ? <Markdown source={q.explanation_hi} /> : null}
                      </View>
                    ) : null}
                  </>
                ) : (
                  <Text style={st.todo}>{hi ? "उत्तर अभी नहीं लिखा गया।" : "Answer not written yet."}</Text>
                )}
              </View>
            );
          })}
        </Card>
      ))}
    </>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  q: { gap: 4, borderTopWidth: 1, borderTopColor: colors.line, paddingTop: 8, marginTop: 4 },
  kind: { fontWeight: "700", fontSize: 11, color: colors.nila },
  n: { fontWeight: "700", color: colors.muted },
  marks: { color: colors.muted, fontSize: 13 },
  toggle: { fontWeight: "700", fontSize: 13, color: colors.forest, paddingVertical: 2 },
  answer: { backgroundColor: colors.forestSoft, borderRadius: 8, padding: 10, gap: 4 },
  answerLabel: { fontWeight: "700", color: colors.forest },
  todo: { fontSize: 12, color: colors.muted, fontStyle: "italic" },
}));
