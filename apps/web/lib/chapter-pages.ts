/** Splitting long samhita chapters into parts (server-only; deterministic, so static params and pages agree). */
import "server-only";
import { buildReaderGroups, paginateReader, type ReaderPage, type SamhitaChapter } from "@aaptakosha/core";
import { content } from "@/lib/content";
import { verseHtml } from "@/lib/verse-html";

/**
 * Verse HTML bytes per part. A page carries its verse HTML twice (markup + RSC payload) plus ~100 KB of
 * shared chrome (layout, header, toolbar, sources), so a part this size keeps the raw HTML under 300 KB.
 */
export const PART_BUDGET = 90_000;

const cache = new WeakMap<SamhitaChapter, ReaderPage[]>();

export function chapterPages(ch: SamhitaChapter): ReaderPage[] {
  let pages = cache.get(ch);
  if (!pages) {
    pages = paginateReader(buildReaderGroups(ch), (i) => (i.type === "verse" ? Buffer.byteLength(verseHtml(i.verse, i.index)) : 300), PART_BUDGET);
    cache.set(ch, pages);
  }
  return pages;
}

/** Every (chapter, part ≥ 2) pair, for static generation and the sitemap. */
export async function extraPartParams(): Promise<{ id: string; page: string }[]> {
  const out: { id: string; page: string }[] = [];
  for (const e of content.list("samhita_chapter")) {
    const n = chapterPages(await content.get(e.content_id, "samhita_chapter")).length;
    for (let p = 2; p <= n; p++) out.push({ id: e.content_id, page: String(p) });
  }
  return out;
}
