import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { noteReviewBadge } from "@aaptakosha/core";
import { noteExams } from "@aaptakosha/content";
import { ChapterReader } from "@/components/chapter-reader";
import { Markdown } from "@/components/markdown";
import { ReadingTracker } from "@/components/reading-tracker";
import { ReviewBadge } from "@/components/review-badge";
import { TextLevel } from "@/components/samhita-levels";
import { VerseActions } from "@/components/verse-actions";
import { content, titleOf } from "@/lib/content";
import { chapterDescription, getText, structures } from "@/lib/structure";
import { describe, noteHeading, noteSummary, pageMeta } from "@/lib/seo";
import { SITE_URL } from "@/lib/site";

/**
 * /samhita/<text> — a Samhita's cover card and its Sthana/Khanda cards;
 * /samhita/<content_id> — the chapter reader (the chapter hub's Read tab; part 1 of a long chapter);
 * /samhita/<text_id> for an intro-only classic — its detailed introduction note
 * (the same note also reachable at /study/note.intro.<slug>).
 */
export const dynamicParams = false;

export function generateStaticParams() {
  const ids = [
    ...structures.map((t) => ({ id: t.text_id })),
    ...content.list("samhita_chapter").map((e) => ({ id: e.content_id })),
    ...content.introNotesWithoutChapters().flatMap((e) => (e.text_id ? [{ id: e.text_id }] : [])),
    // Every introduction note's own text id, not only the chapter-less ones: a classic that has
    // chapters can still carry an introduction under a text id that differs from its structure
    // file's (Rasaratna Samuccaya: /samhita/rasaratnasamuccaya vs /samhita/rasaratna-samucchaya),
    // and with dynamicParams = false the page would otherwise 404 instead of serving the note.
    ...content
      .list("study_note")
      .filter((e) => e.content_id.startsWith("note.intro.") && !!e.text_id)
      .map((e) => ({ id: e.text_id as string })),
  ];
  return [...new Map(ids.map((x) => [x.id, x])).values()];
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const t = getText(id);
  if (t) return { title: `${t.title.en} · ${t.title.sa}`, description: t.intro.importance.en, alternates: { canonical: `/samhita/${id}` } };
  const intro = content.introNote(id);
  if (intro) {
    // Each classic's introduction note gets its own description; these 20 pages used to share one sentence.
    const doc = await content.get(intro.content_id);
    const name = titleOf(intro);
    const summary = doc.kind === "study_note" ? noteSummary(doc.body_md) : "";
    return pageMeta(`/samhita/${id}`, name, describe(summary || `${noteHeading(doc.kind === "study_note" ? doc.body_md : "") ?? name}:`, "author, period, structure, importance and exam points."));
  }
  const e = content.entry(id);
  // Chapter titles repeat across the classics (प्रमेहनिदान अध्याय is a chapter in Charaka, Sushruta and
  // Ashtanga Hridaya), so name the book the chapter belongs to.
  const text = e?.text_id ? getText(e.text_id) : undefined;
  const chapterTitle = e ? `${e.title_hi ?? id}${text ? ` · ${text.title.en}` : ""}` : id;
  return pageMeta(`/samhita/${id}`, chapterTitle, e ? chapterDescription(e) : undefined);
}

export default async function SamhitaIdPage({ params }: Params) {
  const { id } = await params;
  const t = getText(id);
  if (t) return <TextLevel text={t} />;
  const intro = content.introNote(id);
  if (intro) {
    const doc = await content.get(intro.content_id);
    if (doc.kind !== "study_note") notFound();
    const exam = noteExams[intro.content_id];
    return (
      <div className="reader">
        <div className="review-row"><ReviewBadge badge={noteReviewBadge(doc)} /></div>
        <VerseActions contentId={intro.content_id} label={doc.title} />
        <Markdown source={doc.body_md} />
        {doc.related && (
          <section className="verse-actions-row">
            {doc.related.samhita && <Link className="btn" href={`/samhita/${doc.related.samhita}`}>📜 {titleOf(content.entry(doc.related.samhita)) || doc.related.samhita}</Link>}
            {doc.related.assessment && <Link className="btn" href={`/practice/${doc.related.assessment}`}>✅ Practice</Link>}
            {doc.related.dravya && <Link className="btn btn-ghost" href="/dravya">🌿 Dravya</Link>}
          </section>
        )}
        {exam && <section className="verse-actions-row"><Link className="btn" href={`/study/${intro.content_id}/exam`}>📝 SAQ / LAQ / Viva{exam.mcq ? ` · MCQ ${exam.mcq}` : ""}</Link></section>}
        <ReadingTracker contentId={intro.content_id} verseIds={[]} />
      </div>
    );
  }
  if (!content.has(id)) notFound();
  const ch = await content.get(id, "samhita_chapter");
  const parentText = getText(ch.text_id ?? "");
  const url = `${SITE_URL}/samhita/${id}`;
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: `${ch.title_hi} · ${parentText?.title.en ?? ch.text_id ?? ""}`,
    description: chapterDescription(content.entry(id) ?? { content_id: id }) || undefined,
    url,
    inLanguage: ["sa", "hi", "en"],
    learningResourceType: "chapter",
    educationalLevel: "Undergraduate",
    isAccessibleForFree: true,
    ...(parentText ? { isPartOf: { "@type": "Book", name: parentText.title.en, url: `${SITE_URL}/samhita/${parentText.text_id}` } } : {}),
    publisher: { "@id": `${SITE_URL}/#organization` },
  };
  return (
    <>
      <script
        type="application/ld+json"
        // Static, trusted object built from content; escape "<" so it cannot close the script tag.
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, "\\u003c") }}
      />
      <ChapterReader ch={ch} page={1} />
    </>
  );
}
