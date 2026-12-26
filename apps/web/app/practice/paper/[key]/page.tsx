import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { assemblePapers, examName, isPyqEntry } from "@aaptakosha/core";
import { T } from "@/components/providers";
import { FullPaper } from "@/components/full-paper";
import { content } from "@/lib/content";
import { refLinksFor } from "@/lib/quiz-data";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

async function papers() {
  return assemblePapers(await content.getMany("assessment", isPyqEntry));
}

export async function generateStaticParams() {
  return (await papers()).map((p) => ({ key: p.key }));
}

type Params = { params: Promise<{ key: string }> };

const titleFor = (p: { exam: string; year: number; stream: string }) => `${examName(p.exam)} ${p.year} ${p.stream} (official NTA paper)`;

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { key } = await params;
  const p = (await papers()).find((x) => x.key === key);
  if (!p) return pageMeta(`/practice/paper/${key}`, key);
  return pageMeta(
    `/practice/paper/${key}`,
    titleFor(p.paper),
    describe(`${examName(p.paper.exam)} ${p.paper.year} ${p.paper.stream} official NTA paper as a timed test: ${p.questions.length} questions, ${p.paper.duration_minutes} minutes, +${p.paper.marks_correct} / ${p.paper.marks_wrong} marking, with answer key and explanations.`),
  );
}

export default async function PaperPage({ params }: Params) {
  const { key } = await params;
  const p = (await papers()).find((x) => x.key === key);
  if (!p) notFound();
  const parts = await Promise.all(p.parts.map((id) => content.get(id, "assessment")));
  const sources = [...new Map(parts.flatMap((a) => a.sources ?? []).map((s) => [s.name, s])).values()];
  const date = new Date(p.paper.exam_date + "T00:00:00Z").toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  return (
    <div className="stack">
      <nav className="crumbs"><Link href="/practice/aiapget"><T k="practice_title" /></Link></nav>
      <h1>{titleFor(p.paper)}</h1>
      <div className="notice small">
        <p><b>{p.paper.attribution}.</b> Exam date: {date}. {p.paper.total_questions} questions in the paper, {p.paper.duration_minutes} minutes, +{p.paper.marks_correct} / {p.paper.marks_wrong}.</p>
        <p>
          {p.questions.length} of {p.paper.total_questions} questions are included (English version). The rest are listed in each part&apos;s notes:{" "}
          {parts.map((a, i) => (
            <span key={a.content_id}>{i > 0 && " · "}<Link href={`/practice/${a.content_id}`}>Part {a.paper?.part}</Link></span>
          ))}
        </p>
        <p>
          <b>Source:</b>{" "}
          {sources.map((s, i) => (
            <span key={s.name}>{i > 0 && " · "}{s.url ? <a href={s.url} rel="noopener noreferrer" target="_blank">{s.name}</a> : s.name}</span>
          ))}
        </p>
      </div>
      <FullPaper
        questions={p.questions}
        durationMinutes={p.paper.duration_minutes}
        totalInPaper={p.paper.total_questions}
        marking={{ correct: p.paper.marks_correct, wrong: p.paper.marks_wrong }}
        refLinks={await refLinksFor(p.questions)}
      />
    </div>
  );
}
