/**
 * Card IA helpers shared by web and Android: curriculum level summaries, practice groupings
 * (subject-wise, Samhita-wise, AIAPGET years), best scores, deck progress and subject grouping.
 * Structure only — every count is read from the content registry; nothing is invented.
 */
import type { Curriculum, CurriculumNode, RegistryEntry } from "./schema";
import type { CardState } from "./srs";
import { isMature, studyQueue } from "./srs";
import type { QuizAttempt } from "./userdata";
import { chapterResources, subjectPapers } from "./explore";

// ----------------------------------------------------------------- scores

export type BestScore = { best: number; attempts: number };

/** Best percent and number of attempts among the learner's attempts that match. */
export function bestScore(attempts: Record<string, QuizAttempt | undefined>, match: (a: QuizAttempt) => boolean): BestScore {
  let best = 0;
  let n = 0;
  for (const a of Object.values(attempts)) {
    if (!a || !match(a)) continue;
    n++;
    const pct = a.max_score > 0 ? (Math.max(0, a.score) / a.max_score) * 100 : a.total ? (a.correct / a.total) * 100 : 0;
    best = Math.max(best, pct);
  }
  return { best: Math.round(best), attempts: n };
}

export const scoreMatch = {
  assessment: (ids: readonly string[]) => (a: QuizAttempt) => !!a.assessment_id && ids.includes(a.assessment_id),
  subject: (id: string) => (a: QuizAttempt) => a.mode === "practice" && !a.assessment_id && a.subject_ids.length === 1 && a.subject_ids[0] === id,
  mock: () => (a: QuizAttempt) => a.mode === "mock",
};

// ------------------------------------------------------------- curriculum

export type UnitSummary = {
  node: CurriculumNode;
  /** syllabus topics under the unit (all descendants) */
  topics: number;
  notes: number;
  samhita: number;
  quizzes: number;
  /** dravya sets linked from the unit */
  dravya: number;
  mcq: number;
  /** true when anything is linked (the unit gets a topic hub) */
  live: boolean;
};

function countDescendants(n: CurriculumNode): number {
  return (n.children ?? []).reduce((a, c) => a + 1 + countDescendants(c), 0);
}

export function unitSummary(node: CurriculumNode, entry: (id: string) => RegistryEntry | undefined): UnitSummary {
  const r = chapterResources(node, entry);
  const mcq = r.quizzes.reduce((a, id) => a + (entry(id)?.question_count ?? 0), 0);
  return {
    node,
    topics: countDescendants(node),
    // Notes badge counts primary notes only; supporting notes are labelled separately on the unit page.
    notes: r.notes.length,
    samhita: r.samhita.length,
    quizzes: r.quizzes.length,
    dravya: r.dravya.length,
    mcq,
    live: r.notes.length + r.supportingNotes.length + r.samhita.length + r.quizzes.length + r.dravya.length > 0,
  };
}

export type PaperSummary = {
  code: string;
  label: { en: string; hi: string };
  /** The paper's own name from the curriculum (e.g. "Applied Dravyaguna"); may be just an ordinal. */
  name: string;
  units: UnitSummary[];
};
export type SubjectSummary = {
  subject: Curriculum["subjects"][number];
  papers: PaperSummary[];
  units: number;
  liveUnits: number;
  notes: number;
  mcq: number;
  live: boolean;
};

export function subjectSummary(subject: Curriculum["subjects"][number], entry: (id: string) => RegistryEntry | undefined): SubjectSummary {
  const papers = subjectPapers(subject).map((p) => ({
    code: p.node.code,
    label: p.label,
    name: p.node.name,
    units: p.chapters.map((u) => unitSummary(u, entry)),
  }));
  const all = papers.flatMap((p) => p.units);
  return {
    subject,
    papers,
    units: all.length,
    liveUnits: all.filter((u) => u.live).length,
    notes: all.reduce((a, u) => a + u.notes, 0),
    mcq: all.reduce((a, u) => a + u.mcq, 0),
    live: all.some((u) => u.live),
  };
}

/** URL slug of a unit node: its node_id (already unique and URL-safe). */
export const curriculumPaths = {
  year: (year: number) => `/curriculum/${year}`,
  subject: (year: number, subjectId: string) => `/curriculum/${year}/${subjectId}`,
  unit: (year: number, subjectId: string, nodeId: string) => `/curriculum/${year}/${subjectId}/${nodeId}`,
};

// --------------------------------------------------------------- practice

export type AiapgetYear = { year: number; stream: string; parts: RegistryEntry[]; questions: number };

/** AIAPGET previous-year papers grouped by year (content ids "aiapget.<year>.<stream>.<part>"). */
export function aiapgetYears(entries: readonly RegistryEntry[]): AiapgetYear[] {
  const by = new Map<string, AiapgetYear>();
  for (const e of entries) {
    const m = /^aiapget\.(\d{4})\.([a-z-]+)\.\d+$/.exec(e.content_id);
    if (e.kind !== "assessment" || !m) continue;
    const key = `${m[1]}.${m[2]}`;
    const y: AiapgetYear = by.get(key) ?? { year: Number(m[1]), stream: m[2] ?? "", parts: [], questions: 0 };
    y.parts.push(e);
    y.questions += e.question_count ?? 0;
    by.set(key, y);
  }
  return [...by.values()]
    .map((y) => ({ ...y, parts: y.parts.sort((a, b) => a.content_id.localeCompare(b.content_id)) }))
    .sort((a, b) => b.year - a.year);
}

/** Sets that test one subject (PYQ papers excluded). */
export function subjectSets(entries: readonly RegistryEntry[], subjectId: string): RegistryEntry[] {
  return entries.filter((e) => e.kind === "assessment" && (e.subject_ids ?? []).includes(subjectId));
}

// ------------------------------------------------------------- flashcards

export type DeckProgress = { total: number; due: number; fresh: number; mastered: number; masteredPercent: number };

export function deckProgress(cardIds: readonly string[], states: Readonly<Record<string, CardState | undefined>>, now: Date = new Date()): DeckProgress {
  const q = studyQueue(cardIds, states, { now, newLimit: cardIds.length });
  const mastered = cardIds.filter((id) => isMature(states[id])).length;
  return { total: cardIds.length, due: q.due, fresh: q.fresh, mastered, masteredPercent: cardIds.length ? Math.round((mastered / cardIds.length) * 100) : 0 };
}

// ---------------------------------------------------------------- grouping

/** Group items by their first subject id, in the order the subjects are given; unknown subjects go last. */
export function groupBySubject<T>(items: readonly T[], subjectOf: (t: T) => string | undefined, order: readonly string[]): { subject: string; items: T[] }[] {
  const by = new Map<string, T[]>();
  for (const it of items) {
    const s = subjectOf(it) ?? "other";
    by.set(s, [...(by.get(s) ?? []), it]);
  }
  const rank = (s: string) => {
    const i = order.indexOf(s);
    return i < 0 ? order.length + (s === "other" ? 1 : 0) : i;
  };
  return [...by.entries()].sort((a, b) => rank(a[0]) - rank(b[0]) || a[0].localeCompare(b[0])).map(([subject, items]) => ({ subject, items }));
}
