import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterReader } from "@/components/chapter-reader";
import { chapterPages, extraPartParams } from "@/lib/chapter-pages";
import { content } from "@/lib/content";

/** Later parts of a long chapter (/samhita/<id>/2 …); part 1 is /samhita/<id>. */
export const dynamicParams = false;

export function generateStaticParams() {
  return extraPartParams();
}

type Params = { params: Promise<{ id: string; page: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id, page } = await params;
  const e = content.entry(id);
  return { title: `${e?.title_hi ?? id} · भाग ${page}`, alternates: { canonical: `/samhita/${id}/${page}` } };
}

export default async function ReaderPartPage({ params }: Params) {
  const { id, page } = await params;
  if (!content.has(id) || !/^[1-9]\d*$/.test(page)) notFound();
  const ch = await content.get(id, "samhita_chapter");
  const n = Number(page);
  if (n < 2 || n > chapterPages(ch).length) notFound();
  return <ChapterReader ch={ch} page={n} />;
}
