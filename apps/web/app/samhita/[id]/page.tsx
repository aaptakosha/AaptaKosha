import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterReader } from "@/components/chapter-reader";
import { TextLevel } from "@/components/samhita-levels";
import { content } from "@/lib/content";
import { getText, structures } from "@/lib/structure";

/**
 * /samhita/<text> — a Samhita's cover card and its Sthana/Khanda cards;
 * /samhita/<content_id> — the chapter reader (the chapter hub's Read tab; part 1 of a long chapter).
 */
export const dynamicParams = false;

export function generateStaticParams() {
  return [...structures.map((t) => ({ id: t.text_id })), ...content.list("samhita_chapter").map((e) => ({ id: e.content_id }))];
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const t = getText(id);
  if (t) return { title: `${t.title.en} · ${t.title.sa}`, description: t.intro.importance.en, alternates: { canonical: `/samhita/${id}` } };
  const e = content.entry(id);
  return { title: e ? `${e.title_hi ?? id}` : id, alternates: { canonical: `/samhita/${id}` } };
}

export default async function SamhitaIdPage({ params }: Params) {
  const { id } = await params;
  const t = getText(id);
  if (t) return <TextLevel text={t} />;
  if (!content.has(id)) notFound();
  return <ChapterReader ch={await content.get(id, "samhita_chapter")} page={1} />;
}
