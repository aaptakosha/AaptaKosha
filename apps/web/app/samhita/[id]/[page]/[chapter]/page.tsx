import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterHubLevel } from "@/components/samhita-levels";
import { getDivision, getText, hubParams, stateOf } from "@/lib/structure";
import { SITE_URL } from "@/lib/site";

/** /samhita/<text>/<division>/<chapter> — chapter hub with tabs Read · Notes · Practice. */
export const dynamicParams = false;

export function generateStaticParams() {
  return hubParams();
}

type Params = { params: Promise<{ id: string; page: string; chapter: string }> };

function find(id: string, page: string, slug: string) {
  const t = getText(id);
  const d = getDivision(id, page);
  const c = d?.chapters.find((x) => x.slug === slug);
  return t && d && c && stateOf(c).live ? { t, d, c } : undefined;
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id, page, chapter } = await params;
  const f = find(id, page, chapter);
  if (!f) return {};
  return {
    title: `${f.c.sa} · ${f.d.title.en} ${f.c.label} · ${f.t.title.en}`,
    description: `${f.t.title.en}, ${f.d.title.en} ${f.c.label}: ${f.c.iast} — read the text, study notes and practice.`,
    alternates: { canonical: `/samhita/${id}/${page}/${chapter}` },
  };
}

export default async function ChapterHubPage({ params }: Params) {
  const { id, page, chapter } = await params;
  const f = find(id, page, chapter);
  if (!f) notFound();
  const url = `${SITE_URL}/samhita/${id}/${page}/${chapter}`;
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: `${f.c.sa} · ${f.d.title.en} ${f.c.label} · ${f.t.title.en}`,
    description: `${f.t.title.en}, ${f.d.title.en} ${f.c.label}: ${f.c.iast}. Read the text with padaccheda, anvaya, Hindi bhavartha and AaptaKosha editorial commentary, plus notes and practice.`,
    url,
    inLanguage: ["sa", "hi", "en"],
    learningResourceType: "chapter",
    educationalLevel: "Undergraduate",
    isAccessibleForFree: true,
    isPartOf: { "@type": "Book", name: f.t.title.en, url: `${SITE_URL}/samhita/${id}` },
    publisher: { "@id": `${SITE_URL}/#organization` },
  };
  return (
    <>
      <script
        type="application/ld+json"
        // Static, trusted object built from content; escape "<" so it cannot close the script tag.
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, "\\u003c") }}
      />
      <ChapterHubLevel text={f.t} division={f.d} chapter={f.c} />
    </>
  );
}
