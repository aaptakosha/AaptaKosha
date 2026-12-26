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
export function readingPercent(chapter: { verses: ArrayLike<unknown> }, reachedIndex: number): number {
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

/**
 * On-demand reader layers (perf, Dec 2026). The chapter page's first HTML carries only the default
 * layers (श्लोक, भावार्थ, हिन्दी अनुवाद, व्याख्या); पदच्छेद · अन्वय · शब्दार्थ and every टीका are fetched
 * as one small JSON per chapter when the reader opens the study panel or turns the टीका layer on.
 * Compact keys keep the payload small; text is copied verbatim from the chapter.
 */
export type ReaderLayerPayload = {
  /** per verse: p = पदच्छेद, a = अन्वय, s = शब्दार्थ [pada, artha], t = टीका [label, author, text] */
  v: Record<string, { p?: string; a?: string; s?: [string, string][]; t?: [string, string, string][] }>;
  /** टीका blocks by block_id: [label, text] per entry */
  b: Record<string, [string, string][]>;
};

export function readerLayerPayload(chapter: SamhitaChapter): ReaderLayerPayload {
  const v: ReaderLayerPayload["v"] = {};
  for (const x of chapter.verses) {
    const e: ReaderLayerPayload["v"][string] = {};
    if (x.padaccheda_sa) e.p = x.padaccheda_sa;
    if (x.anvaya_sa) e.a = x.anvaya_sa;
    if (x.shabdartha?.length) e.s = x.shabdartha.map((w) => [w.pada, w.artha_hi]);
    if (x.tika?.length) e.t = x.tika.map((t) => [t.label_hi, t.author ?? "", t.text_hi]);
    if (Object.keys(e).length) v[x.verse_id] = e;
  }
  const b: ReaderLayerPayload["b"] = {};
  for (const blk of chapter.tika_blocks ?? []) b[blk.block_id] = blk.entries.map((t) => [t.label_hi, t.text_hi]);
  return { v, b };
}

/** True when a verse has a पदच्छेद · अन्वय · शब्दार्थ panel (its content loads on demand). */
export const hasStudyLayers = (v: Verse): boolean => Boolean(v.padaccheda_sa || v.anvaya_sa || v.shabdartha?.length);

/** One page of a long chapter: its slice of the reader groups (a unit cut across pages is `continued` on the later page). */
export type ReaderPage = { groups: (ReaderGroup & { continued?: boolean })[]; verseIds: string[] };

/**
 * Splits a long chapter into pages of roughly equal weight (perf, Dec 2026), cutting between units
 * where it can and inside a unit only when the unit alone is over budget. Verse order is unchanged;
 * a chapter at or under budget stays one page. `weigh` estimates an item's share of the page.
 */
export function paginateReader(groups: ReaderGroup[], weigh: (item: ReaderItem) => number, budget: number): ReaderPage[] {
  const gw = groups.map((g) => g.items.reduce((s, i) => s + weigh(i), 0));
  const total = gw.reduce((s, w) => s + w, 0);
  if (total <= budget || groups.length === 0) return [{ groups, verseIds: verseIdsOf(groups) }];
  const target = total / Math.ceil(total / budget);
  const pages: ReaderPage["groups"][] = [];
  let cur: ReaderPage["groups"] = [];
  let w = 0;
  const flush = () => {
    if (cur.length) pages.push(cur);
    cur = [];
    w = 0;
  };
  groups.forEach((g, gi) => {
    const weight = gw[gi]!;
    if (w > 0 && w + weight > target && (w >= target * 0.6 || w + weight > budget)) flush();
    if (weight <= budget) {
      cur.push(g);
      w += weight;
      return;
    }
    // One unit over budget: cut it between verses, keeping commentary blocks with the verse before them.
    let part: ReaderGroup & { continued?: boolean } = { unit: g.unit, items: [] };
    for (const item of g.items) {
      const iw = weigh(item);
      if (item.type === "verse" && w > 0 && w + iw > target) {
        if (part.items.length) cur.push(part);
        flush();
        part = { unit: g.unit, items: [], continued: true };
      }
      part.items.push(item);
      w += iw;
    }
    if (part.items.length) cur.push(part);
  });
  flush();
  return pages.map((gs) => ({ groups: gs, verseIds: verseIdsOf(gs) }));
}

function verseIdsOf(groups: ReaderGroup[]): string[] {
  return groups.flatMap((g) => g.items.flatMap((i) => (i.type === "verse" ? [i.verse.verse_id] : [])));
}

/**
 * A Samhitalaya group carries one Hindi translation, one shabdartha and one tika for
 * several shlokas. The reader shows them on every verse of the group, so a verse never
 * reads as untranslated when its group has a translation. Padaccheda and anvaya are
 * per verse and are never carried.
 */
export function withGroupLayers(chapter: SamhitaChapter): SamhitaChapter {
  const unitOf = new Map<string, string | undefined>();
  for (const u of chapter.units) for (const id of u.verse_ids) if (!unitOf.has(id)) unitOf.set(id, u.unit_id);
  let anchor: Verse | undefined;
  let currentUnit: string | undefined;
  let seen = false;
  const verses = chapter.verses.map((v) => {
    // a verse outside any unit stays with the group before it, as buildReaderGroups renders it
    const unit = unitOf.get(v.verse_id);
    if (!seen) {
      seen = true;
      currentUnit = unit;
    } else if (unit !== undefined && unit !== currentUnit) {
      anchor = undefined;
      currentUnit = unit;
    }
    const out: Verse = { ...v };
    if (anchor) {
      if (!out.anuvad_hi && anchor.anuvad_hi) out.anuvad_hi = anchor.anuvad_hi;
      if (!out.shabdartha?.length && anchor.shabdartha?.length) out.shabdartha = anchor.shabdartha;
      if (!out.tika?.length && anchor.tika?.length) out.tika = anchor.tika;
    }
    if (!anchor && (out.anuvad_hi || out.shabdartha?.length || out.tika?.length)) anchor = out;
    return out;
  });
  return { ...chapter, verses };
}
