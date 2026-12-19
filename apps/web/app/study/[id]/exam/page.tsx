import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { noteExam, noteExamMcqs, noteExamSource, questionPool, type PoolQuestion } from "@aaptakosha/core";
import { noteExams } from "@aaptakosha/content";
import { Bi } from "@/components/bi";
import { Markdown } from "@/components/markdown";
import { Quiz } from "@/components/quiz";
import { content, titleOf } from "@/lib/content";
import { pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export function generateStaticParams() {
  return Object.keys(noteExams).map((id) => ({ id }));
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  return pageMeta(`/study/${id}/exam`, `Exam practice · ${titleOf(content.entry(id)) || id}`);
}

/** SAQ / LAQ / viva and MCQs taken from one study note's exam section. */
export default async function NoteExamPage({ params }: Params) {
  const { id } = await params;
  if (!noteExams[id] || content.entry(id)?.kind !== "study_note") notFound();
  const doc = await content.get(id, "study_note");
  const exam = noteExam(noteExamSource(doc));
  let questions: PoolQuestion[] = noteExamMcqs(id, exam).map((q) => ({ ...q, assessment_id: id, subject_id: doc.subject_id ?? "" }));
  if (doc.exam_md && doc.related?.assessment) {
    const a = await content.get(doc.related.assessment, "assessment");
    questions = questionPool([a]);
  }
  return (
    <div className="reader stack">
      <p className="muted small"><Link href={`/study/${id}`}>← {titleOf(content.entry(id))}</Link></p>
      <h1><Bi en="Exam practice" hi="परीक्षा अभ्यास" /></h1>
      {exam.written.map((b, i) => (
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
