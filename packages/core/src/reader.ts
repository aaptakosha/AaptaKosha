/**
 * Reader view models. The study order is fixed and identical on web and
 * mobile: श्लोक → हिन्दी अनुवाद → व्याख्या → टीका. Commentary blocks that span
 * a verse range are shown once, right after the last verse they cover.
 */
import type { CurriculumChapter, SamhitaChapter, TikaBlock, Unit, Verse } from "./schema";

export type ReaderItem =
  | { type: "verse"; verse: Verse; index: number }
  | { type: "tika_block"; block: TikaBlock };

export type ReaderGroup = { unit?: Unit; items: ReaderItem[] };

export type VerseLayer = { key: "sanskrit" | "anuvad" | "vyakhya" | "tika"; label_hi: string; label_en: string };

export const LAYER_ORDER: readonly VerseLayer[] = [
  { key: "sanskrit", label_hi: "श्लोक", label_en: "Shloka" },
  { key: "anuvad", label_hi: "हिन्दी अनुवाद", label_en: "Hindi translation" },
  { key: "vyakhya", label_hi: "व्याख्या", label_en: "Explanation" },
  { key: "tika", label_hi: "टीका", label_en: "Commentary" },
];

export function buildReaderGroups(chapter: SamhitaChapter): ReaderGroup[] {
  const unitOf = new Map<string, Unit>();
  for (const u of chapter.units) for (const id of u.verse_ids) if (!unitOf.has(id)) unitOf.set(id, u);

  const blocksAfter = new Map<string, TikaBlock[]>();
  const orphanBlocks: TikaBlock[] = [];
  const position = new Map(chapter.verses.map((v, i) => [v.verse_id, i]));
  for (const b of chapter.tika_blocks ?? []) {
    const last = b.verse_ids
      .map((id) => position.get(id))
      .filter((i): i is number => i !== undefined)
      .sort((x, y) => x - y)
      .pop();
    if (last === undefined) orphanBlocks.push(b);
    else {
      const key = chapter.verses[last]!.verse_id;
      blocksAfter.set(key, [...(blocksAfter.get(key) ?? []), b]);
    }
  }

  const groups: ReaderGroup[] = [];
  let current: ReaderGroup | undefined;
  chapter.verses.forEach((verse, index) => {
    const unit = unitOf.get(verse.verse_id);
    if (!current || current.unit !== unit) {
      // Verses outside any unit stay with the preceding unit's group to keep reading order intact.
      if (!current || unit) {
        current = { unit, items: [] };
        groups.push(current);
      }
    }
    current.items.push({ type: "verse", verse, index });
    for (const b of blocksAfter.get(verse.verse_id) ?? []) current.items.push({ type: "tika_block", block: b });
  });
  if (orphanBlocks.length) groups.push({ items: orphanBlocks.map((block) => ({ type: "tika_block", block })) });
  return groups;
}

export function chapterLayers(chapter: SamhitaChapter): { anuvad: number; vyakhya: number; tika: number; total: number } {
  let anuvad = 0;
  let vyakhya = 0;
  let tika = 0;
  for (const v of chapter.verses) {
    if (v.anuvad_hi) anuvad++;
    if (v.vyakhya_hi) vyakhya++;
    if (v.tika?.length || v.tika_block_ids?.length) tika++;
  }
  return { anuvad, vyakhya, tika, total: chapter.verses.length };
}

/** Reading progress (0–100) given the index of the verse the learner reached. */
export function readingPercent(chapter: { verses: unknown[] }, reachedIndex: number): number {
  if (!chapter.verses.length) return 100;
  return Math.round(((Math.min(reachedIndex, chapter.verses.length - 1) + 1) / chapter.verses.length) * 100);
}

/** Curriculum chapters: supplementary verses are placed after the verse they follow. */
export function curriculumVersesInOrder(ch: CurriculumChapter): CurriculumChapter["verses"] {
  const supp = ch.supplementary_verses ?? [];
  if (!supp.length) return ch.verses;
  const out: CurriculumChapter["verses"] = [];
  const placed = new Set<string>();
  for (const v of ch.verses) {
    out.push(v);
    for (const s of supp) {
      if (s.after_label && (s.after_label === v.label || s.after_label === v.label.split(".")[0])) {
        if (!placed.has(s.verse_id)) {
          out.push(s);
          placed.add(s.verse_id);
        }
      }
    }
  }
  for (const s of supp) if (!placed.has(s.verse_id)) out.push(s);
  return out;
}
