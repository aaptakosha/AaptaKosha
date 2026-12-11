import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterReader } from "@/components/chapter-reader";
import { DivisionLevel } from "@/components/samhita-levels";
import { chapterPages, extraPartParams } from "@/lib/chapter-pages";
import { content } from "@/lib/content";
import { chapterDescription, divisionParams, getDivision, getText } from "@/lib/structure";
import { pageMeta } from "@/lib/seo";

/**
 * /samhita/<text>/<division> — a Sthana/Khanda: its intro and chapter cards;
 * /samhita/<content_id>/<n> — later parts of a long chapter (part 1 is /samhita/<content_id>).
 */
export const dynamicParams = false;

export async function generateStaticParams() {
  return [...divisionParams(), ...(await extraPartParams())];
}

type Params = { params: Promise<{ id: string; page: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id, page } = await params;
  const d = getDivision(id, page);
  if (d) {
    const t = getText(id)!;
    return { title: `${d.title.en} · ${t.title.en}`, description: d.intro?.en, alternates: { canonical: `/samhita/${id}/${page}` } };
  }
  const e = content.entry(id);
  return pageMeta(`/samhita/${id}/${page}`, `${e?.title_hi ?? id} · भाग ${page}`, e ? `Part ${page}. ${chapterDescription(e)}` : undefined);
}

export default async function SamhitaSecondLevel({ params }: Params) {
  const { id, page } = await params;
  const t = getText(id);
  if (t) {
    const d = getDivision(id, page);
    if (!d) notFound();
    return <DivisionLevel text={t} division={d} />;
  }
  if (!content.has(id) || !/^[1-9]\d*$/.test(page)) notFound();
  const ch = await content.get(id, "samhita_chapter");
  const n = Number(page);
  if (n < 2 || n > chapterPages(ch).length) notFound();
  return <ChapterReader ch={ch} page={n} />;
}
