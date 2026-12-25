import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { noteExam, noteExamMcqs, noteExamSource, questionPool, type PoolQuestion, type WrittenBlock } from "@aaptakosha/core";
import { noteExams } from "@aaptakosha/content";
import { Bi } from "@/components/bi";
import { Markdown } from "@/components/markdown";
import { Quiz } from "@/components/quiz";
import { WrittenQuestions } from "@/components/written-questions";
import { content, titleOf } from "@/lib/content";
import { describe, noteHeading, noteSummary, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export function generateStaticParams() {
  return Object.keys(noteExams).map((id) => ({ id }));
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const title = titleOf(content.entry(id)) || id;
  const doc = content.has(id) && content.entry(id)?.kind === "study_note" ? await content.get(id, "study_note") : undefined;
  // Exam pages used to fall back to the site-wide description; build one from the note itself.
  const summary = doc ? noteSummary(doc.body_md) : "";
  return pageMeta(
    `/study/${id}/exam`,
    `Exam practice · ${title}`,
    describe(summary || `${noteHeading(doc?.body_md ?? "") ?? title}:`, "SAQ, LAQ, viva and MCQ practice with answers on AaptaKosha."),
  );
}

/**
 * SAQ / LAQ / viva and MCQs for one study note. Exam material lives either in the note's own
 * markdown (legacy notes, `exam_md` / body_md headings) or, once migrated, in the assessment set
 * the note points at through `related.assessment`; the set wins when the note names one.
 */
export default async function NoteExamPage({ params }: Params) {
  const { id } = await params;
  if (!noteExams[id] || content.entry(id)?.kind !== "study_note") notFound();
  const doc = await content.get(id, "study_note");
  const exam = noteExam(noteExamSource(doc));
  const setId = doc.related?.assessment;
  const set = setId && content.has(setId) && content.entry(setId)?.kind === "assessment" ? await content.get(setId, "assessment") : undefined;
  const written: WrittenBlock[] = set?.written ?? [];
  const questions: PoolQuestion[] = set
    ? questionPool([set])
    : noteExamMcqs(id, exam).map((q) => ({ ...q, assessment_id: id, subject_id: doc.subject_id ?? "" }));
  return (
    <div className="reader stack">
      <p className="muted small"><Link href={`/study/${id}`}>← {titleOf(content.entry(id))}</Link></p>
      <h1><Bi en="Exam practice" hi="परीक्षा अभ्यास" /></h1>
      {written.length ? <WrittenQuestions blocks={written} /> : null}
      {!written.length && exam.written.map((b, i) => (
        <section key={i} className="card">
          <h3 className="section-title">{b.heading}</h3>
          <Markdown source={b.md} />
        </section>
      ))}
      {questions.length ? (
        <section className="stack">
          <h2><Bi en="MCQ practice" hi="MCQ अभ्यास" /></h2>
          <Quiz questions={questions} hints={{}} mode="practice" subjectIds={doc.subject_id ? [doc.subject_id] : []} />
        </section>
      ) : (
        exam.mcqBlocks.map((b, i) => (
          <section key={`m${i}`} className="card">
            <h3 className="section-title">{b.heading}</h3>
            <Markdown source={b.md} />
          </section>
        ))
      )}
    </div>
  );
}
