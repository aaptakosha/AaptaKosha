import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { subjectName } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, chips, CoverCard } from "@/components/cards";
import { content, titleOf } from "@/lib/content";
import { notesBySubject } from "@/lib/notes";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export async function generateStaticParams() {
  return (await notesBySubject()).map((g) => ({ subject: g.subject }));
}

type Params = { params: Promise<{ subject: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { subject } = await params;
  const g = (await notesBySubject()).find((x) => x.subject === subject);
  const en = subjectName(subject, "en");
  return pageMeta(`/notes/${subject}`, `${en} notes`, describe(`${g?.items.length ?? ""} ${en} (${subjectName(subject, "hi")}) study notes for BAMS: chapter summaries, key shlokas, exam questions and common mistakes, mapped to the NCISM syllabus.`));
}

export default async function SubjectNotes({ params }: Params) {
  const { subject } = await params;
  const g = (await notesBySubject()).find((x) => x.subject === subject);
  if (!g) notFound();
  const docs = await Promise.all(g.items.map((e) => (e.kind === "study_note" ? content.get(e.content_id, "study_note") : undefined)));
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Notes", hi: "नोट्स" }, href: "/notes" }, { label: { en: subjectName(subject, "en"), hi: subjectName(subject, "hi") } }]} />
      <CoverCard eyebrow={<Bi en="Study notes" hi="अध्ययन नोट्स" />} sa={subjectName(subject, "hi")} en={subjectName(subject, "en")} chips={[chips.notes(g.items.length)]} />
      <ul className="hub-list">
        {g.items.map((e, i) => {
          const st = docs[i]?.review_status;
          return (
            <li key={e.content_id}>
              <Link href={`/study/${e.content_id}`} prefetch={false}>
                <span lang="hi">{titleOf(e)}</span>
                <span className="muted">{st === "source_checked" ? <Bi en="Source-checked" hi="स्रोत-जाँचा" /> : st === "expert_reviewed" ? <Bi en="Expert-reviewed" hi="विशेषज्ञ-समीक्षित" /> : st === "ai_drafted" ? <Bi en="AI-drafted" hi="AI-ड्राफ़्ट" /> : null}</span>
              </Link>
            </li>
          );
        })}
      </ul>
    </div>
  );
}
