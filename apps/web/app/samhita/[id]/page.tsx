import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterReader } from "@/components/chapter-reader";
import { content } from "@/lib/content";

export const dynamicParams = false;

export function generateStaticParams() {
  return content.list("samhita_chapter").map((e) => ({ id: e.content_id }));
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const e = content.entry(id);
  return { title: e ? `${e.title_hi ?? id}` : id, alternates: { canonical: `/samhita/${id}` } };
}

export default async function ReaderPage({ params }: Params) {
  const { id } = await params;
  if (!content.has(id)) notFound();
  return <ChapterReader ch={await content.get(id, "samhita_chapter")} page={1} />;
}
