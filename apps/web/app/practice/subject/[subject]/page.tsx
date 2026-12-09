import type { Metadata } from "next";
import Link from "next/link";
import { Duo } from "@/components/bi";
import { notFound } from "next/navigation";
import { questionPool, subjectName } from "@aaptakosha/core";
import { Count, T } from "@/components/providers";
import { Quiz } from "@/components/quiz";
import { content } from "@/lib/content";
import { hintsFor } from "@/lib/quiz-data";

export const dynamicParams = false;

export function generateStaticParams() {
  return content.practiceSubjects().map((subject) => ({ subject }));
}

type Params = { params: Promise<{ subject: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { subject } = await params;
  return { title: subjectName(subject, "en") };
}

export default async function SubjectPractice({ params }: Params) {
  const { subject } = await params;
  const assessments = await content.assessments([subject]);
  if (!assessments.length) notFound();
  const questions = questionPool(assessments);
  return (
    <div className="stack">
      <nav className="crumbs"><Link href="/practice"><T k="practice_title" /></Link></nav>
      <h1><Duo hi={subjectName(subject, "hi")} en={subjectName(subject, "en")} /></h1>
      <p className="muted"><Count n={questions.length} noun="questions" /></p>
      <Quiz questions={questions} hints={await hintsFor(questions)} mode="practice" subjectIds={[subject]} />
    </div>
  );
}
