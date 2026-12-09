/**
 * Text structure of the Samhitas: every Sthana / Khanda and every chapter of each text, written or not,
 * with AI-drafted intros. Data lives in packages/content/structure/<text>.json (validated by content
 * validation); this module holds the schema and the pure helpers both apps use for the card levels
 * Samhita → text → sthana → chapter hub.
 */
import { z } from "zod";
import type { ProgressRecord } from "./userdata";

const Str = z.string().min(1);
const Bi = z.strictObject({ en: Str, hi: Str });
const SaEn = z.strictObject({ sa: Str, en: Str });

export const StructureChapter = z.strictObject({
  /** number within its series (Bhavaprakasha Nighantu vargas restart at 1) */
  no: z.number().int().positive(),
  /** number as shown on the card ("6.1" for a Nighantu varga) */
  label: Str,
  /** URL segment of the chapter hub (/samhita/<text>/<division>/<slug>) */
  slug: z.string().regex(/^[a-z0-9-]+$/),
  /** content_id the chapter has (or will have) in the registry */
  id: Str,
  sa: Str,
  iast: Str,
  /** study notes written for this chapter */
  notes: z.array(Str).optional(),
});
export type StructureChapter = z.infer<typeof StructureChapter>;

export const StructureGroup = z.strictObject({
  title: SaEn,
  gloss: Bi,
  /** 1-based positions in the division's chapter list (inclusive) */
  from: z.number().int().positive(),
  to: z.number().int().positive(),
});
export type StructureGroup = z.infer<typeof StructureGroup>;

export const StructureDivision = z.strictObject({
  id: z.string().regex(/^[a-z0-9-]+$/),
  kind: z.enum(["sthana", "khanda", "group"]),
  title: SaEn,
  gloss: Bi.optional(),
  intro: Bi.optional(),
  /** declared chapter count; must equal chapters.length */
  count: z.number().int().positive(),
  groups: z.array(StructureGroup).optional(),
  chapters: z.array(StructureChapter).min(1),
});
export type StructureDivision = z.infer<typeof StructureDivision>;

const Person = z.strictObject({ sa: Str, en: Str, role: Bi });
const Commentary = z.strictObject({ name: SaEn, author: Bi, period: Bi.optional() });

export const SamhitaStructure = z.strictObject({
  text_id: z.string().regex(/^[a-z0-9-]+$/),
  order: z.number().int().positive(),
  title: SaEn,
  tagline: Bi,
  /** intros are AI-drafted until a subject expert reviews them */
  review_status: z.enum(["ai_drafted", "expert_reviewed"]),
  intro: z.strictObject({
    lineage: z.array(Person).min(1),
    period: Bi,
    structure: Bi,
    importance: Bi,
    commentaries: z.array(Commentary),
    exam_points: z.array(Bi),
  }),
  divisions: z.array(StructureDivision).min(1),
});
export type SamhitaStructure = z.infer<typeof SamhitaStructure>;

/** Per-chapter study material, generated from the content (packages/content/src/generated/chapter-links.json). */
export type ChapterLinks = {
  /** verses in the written chapter */
  verses?: number;
  /** verses whose reading or translation still awaits review */
  review_pending?: number;
  /** distinct MCQs tied to this chapter, and the sets they are in */
  mcq?: number;
  sets?: string[];
  /** flashcards tied to this chapter, and their decks */
  cards?: number;
  decks?: string[];
};
export type ChapterLinksMap = Record<string, ChapterLinks>;

export type ChapterState = {
  chapter: StructureChapter;
  /** the chapter text is in the library */
  written: boolean;
  notes: string[];
  links: ChapterLinks;
  /** anything to open: text, notes or practice */
  live: boolean;
};

export function chapterState(c: StructureChapter, has: (id: string) => boolean, links: ChapterLinksMap): ChapterState {
  const written = has(c.id);
  const notes = (c.notes ?? []).filter(has);
  const l = links[c.id] ?? {};
  return { chapter: c, written, notes, links: l, live: written || notes.length > 0 || (l.mcq ?? 0) > 0 || (l.cards ?? 0) > 0 };
}

export type DivisionSummary = {
  division: StructureDivision;
  total: number;
  written: number;
  notes: number;
  mcq: number;
  cards: number;
  review_pending: number;
  live: boolean;
  /** content_ids of the written chapters (for progress) */
  writtenIds: string[];
};

export function divisionSummary(d: StructureDivision, has: (id: string) => boolean, links: ChapterLinksMap): DivisionSummary {
  const states = d.chapters.map((c) => chapterState(c, has, links));
  const sum = (f: (s: ChapterState) => number) => states.reduce((a, s) => a + f(s), 0);
  return {
    division: d,
    total: d.chapters.length,
    written: states.filter((s) => s.written).length,
    notes: sum((s) => s.notes.length),
    mcq: sum((s) => s.links.mcq ?? 0),
    cards: sum((s) => s.links.cards ?? 0),
    review_pending: sum((s) => (s.written ? (s.links.review_pending ?? 0) : 0)),
    live: states.some((s) => s.live),
    writtenIds: states.filter((s) => s.written).map((s) => s.chapter.id),
  };
}

export type TextSummary = Omit<DivisionSummary, "division"> & { text: SamhitaStructure; divisions: DivisionSummary[] };

export function textSummary(t: SamhitaStructure, has: (id: string) => boolean, links: ChapterLinksMap): TextSummary {
  const divisions = t.divisions.map((d) => divisionSummary(d, has, links));
  const sum = (f: (s: DivisionSummary) => number) => divisions.reduce((a, s) => a + f(s), 0);
  return {
    text: t,
    divisions,
    total: sum((d) => d.total),
    written: sum((d) => d.written),
    notes: sum((d) => d.notes),
    mcq: sum((d) => d.mcq),
    cards: sum((d) => d.cards),
    review_pending: sum((d) => d.review_pending),
    live: divisions.some((d) => d.live),
    writtenIds: divisions.flatMap((d) => d.writtenIds),
  };
}

export type ChapterLocation = { text: SamhitaStructure; division: StructureDivision; chapter: StructureChapter; index: number };

/** Where a content_id sits in the structure (for breadcrumbs and the hub link from the reader). */
export function locateChapter(structures: readonly SamhitaStructure[], contentId: string): ChapterLocation | undefined {
  for (const text of structures)
    for (const division of text.divisions) {
      const index = division.chapters.findIndex((c) => c.id === contentId);
      if (index >= 0) return { text, division, chapter: division.chapters[index]!, index };
    }
  return undefined;
}

export function findText(structures: readonly SamhitaStructure[], textId: string): SamhitaStructure | undefined {
  return structures.find((t) => t.text_id === textId);
}

export function findDivision(t: SamhitaStructure | undefined, divisionId: string): StructureDivision | undefined {
  return t?.divisions.find((d) => d.id === divisionId);
}

export const samhitaPaths = {
  library: () => "/samhita",
  text: (textId: string) => `/samhita/${textId}`,
  division: (textId: string, divisionId: string) => `/samhita/${textId}/${divisionId}`,
  hub: (textId: string, divisionId: string, slug: string) => `/samhita/${textId}/${divisionId}/${slug}`,
  /** the Read tab: the chapter reader (part 1 is the chapter URL itself) */
  read: (contentId: string, part = 1) => (part > 1 ? `/samhita/${contentId}/${part}` : `/samhita/${contentId}`),
};

export type ReadProgress = {
  /** mean reading percent over the chapters (0–100) */
  read: number;
  /** chapters finished */
  completed: number;
  /** chapters started or finished */
  started: number;
  total: number;
};

/** Reading progress over a set of chapters, from the learner's local progress records. */
export function readProgress(ids: readonly string[], progress: Record<string, ProgressRecord | undefined>): ReadProgress {
  let pct = 0;
  let completed = 0;
  let started = 0;
  for (const id of ids) {
    const p = progress[id];
    if (!p) continue;
    started++;
    if (p.status === "completed") completed++;
    pct += p.status === "completed" ? 100 : Math.max(0, Math.min(100, p.percent));
  }
  return { read: ids.length ? Math.round(pct / ids.length) : 0, completed, started, total: ids.length };
}

/** Groups (e.g. Charaka Sutrasthana's catushkas) with their chapters; one untitled group when none. */
export function divisionGroups(d: StructureDivision): { title?: StructureGroup; chapters: StructureChapter[] }[] {
  if (!d.groups?.length) return [{ chapters: d.chapters }];
  return d.groups.map((g) => ({ title: g, chapters: d.chapters.slice(g.from - 1, g.to) }));
}

/** Structural problems in one text (used by content validation). */
export function structureIssues(t: SamhitaStructure): string[] {
  const out: string[] = [];
  const ids = new Set<string>();
  const divs = new Set<string>();
  for (const d of t.divisions) {
    if (divs.has(d.id)) out.push(`${t.text_id}: duplicate division ${d.id}`);
    divs.add(d.id);
    if (d.count !== d.chapters.length) out.push(`${t.text_id}/${d.id}: count ${d.count} but ${d.chapters.length} chapters`);
    const slugs = new Set<string>();
    for (const c of d.chapters) {
      if (slugs.has(c.slug)) out.push(`${t.text_id}/${d.id}: duplicate slug ${c.slug}`);
      slugs.add(c.slug);
      if (ids.has(c.id)) out.push(`${t.text_id}: duplicate chapter id ${c.id}`);
      ids.add(c.id);
    }
    let next = 1;
    for (const g of d.groups ?? []) {
      if (g.from !== next || g.to < g.from) out.push(`${t.text_id}/${d.id}: group ${g.title.en} ${g.from}–${g.to} does not continue at ${next}`);
      next = g.to + 1;
    }
    if (d.groups?.length && next !== d.chapters.length + 1) out.push(`${t.text_id}/${d.id}: groups end at ${next - 1}, not ${d.chapters.length}`);
  }
  return out;
}
