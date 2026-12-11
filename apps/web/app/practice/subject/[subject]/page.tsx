import type { Metadata } from "next";
import { Duo } from "@/components/bi";
import { notFound } from "next/navigation";
import { questionPool, subjectName, subjectSets } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard } from "@/components/cards";
import { BestScore } from "@/components/study-stats";
import { titleOf } from "@/lib/content";
import { Count } from "@/components/providers";
import { Quiz } from "@/components/quiz";
import { content } from "@/lib/content";
import { hintsFor } from "@/lib/quiz-data";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export function generateStaticParams() {
  return content.practiceSubjects().map((subject) => ({ subject }));
}

type Params = { params: Promise<{ subject: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { subject } = await params;
  const en = subjectName(subject, "en");
  return pageMeta(`/practice/subject/${subject}`, en, describe(`${en} (${subjectName(subject, "hi")}) MCQ practice: every chapter set for this BAMS subject, with answers, explanations and your best score.`));
}

export default async function SubjectPractice({ params }: Params) {
  const { subject } = await params;
  const assessments = await content.assessments([subject]);
  if (!assessments.length) notFound();
  const questions = questionPool(assessments);
  const sets = subjectSets(content.list("assessment"), subject);
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Practice", hi: "अभ्यास" }, href: "/practice" }, { label: { en: "Subject-wise", hi: "विषयानुसार" }, href: "/practice/subjects" }, { label: { en: subjectName(subject, "en"), hi: subjectName(subject, "hi") } }]} />
      <h1><Duo hi={subjectName(subject, "hi")} en={subjectName(subject, "en")} /></h1>
      <p className="muted"><Count n={questions.length} noun="questions" /> · <BestScore scope={{ subject }} /></p>
      {sets.length > 1 && (
        <details className="card">
          <summary><Bi en={`Practise one set (${sets.length})`} hi={`एक सेट का अभ्यास (${sets.length})`} /></summary>
          <CardGrid>
            {sets.map((e) => (
              <CollectionCard key={e.content_id} href={`/practice/${e.content_id}`} sa={titleOf(e)} en="" chips={[chips.mcq(e.question_count ?? 0)]} extra={<BestScore scope={{ assessments: [e.content_id] }} />} />
            ))}
          </CardGrid>
        </details>
      )}
      <Quiz questions={questions} hints={await hintsFor(questions)} mode="practice" subjectIds={[subject]} />
    </div>
  );
}
