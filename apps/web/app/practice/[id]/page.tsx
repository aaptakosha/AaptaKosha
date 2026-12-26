import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { questionPool } from "@aaptakosha/core";
import { T } from "@/components/providers";
import { Quiz } from "@/components/quiz";
import { content, titleOf } from "@/lib/content";
import { hintsFor } from "@/lib/quiz-data";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export function generateStaticParams() {
  return content.list("assessment").map((e) => ({ id: e.content_id }));
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const e = content.entry(id);
  const title = titleOf(e) || id;
  const n = e?.question_count;
  const ch = e?.chapter_ref ? titleOf(content.entry(e.chapter_ref)) : "";
  return pageMeta(`/practice/${id}`, title, describe(`${title}: ${n ? `${n} ` : ""}MCQs with answers and explanations`, ch && ch !== title ? `on ${ch}` : "", "for BAMS exams and P-NET (AIAPGET) — free practice on AaptaKosha."));
}

export default async function AssessmentPage({ params }: Params) {
  const { id } = await params;
  if (content.entry(id)?.kind !== "assessment") notFound();
  const a = await content.get(id, "assessment");
  const questions = questionPool([a]);
  return (
    <div className="stack">
      <nav className="crumbs"><Link href="/practice"><T k="practice_title" /></Link></nav>
      <h1>{a.title_hi}</h1>
      {a.chapter_ref && content.has(a.chapter_ref) && (
        <p><Link href={content.entry(a.chapter_ref)?.kind === "samhita_chapter" ? `/samhita/${a.chapter_ref}` : `/study/${a.chapter_ref}`}>📜 {titleOf(content.entry(a.chapter_ref))}</Link></p>
      )}
      {a.sources && a.sources.length > 0 && (
        <div className="notice small">
          {a.provenance_note && <p>{a.provenance_note}</p>}
          <p>
            <b>Source:</b>{" "}
            {a.sources.map((s, i) => (
              <span key={s.name}>
                {i > 0 && " · "}
                {s.url ? <a href={s.url} rel="noopener noreferrer" target="_blank">{s.name}</a> : s.name}
              </span>
            ))}
          </p>
        </div>
      )}
      <Quiz questions={questions} hints={await hintsFor(questions)} mode="practice" assessmentId={a.content_id} subjectIds={[a.subject_id]} />
    </div>
  );
}
