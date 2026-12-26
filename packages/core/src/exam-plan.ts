/**
 * Exam countdown and pacing (pure).
 *
 * The learner sets one exam date, for a whole professional year or for one subject. From that date
 * and the content actually in the scope, this module works out what is left, what that means per
 * day, and how far off the line the learner is. It only uses what the app really records:
 * a samhita chapter or a study note read to the end (a `progress` record), and an MCQ answered in a
 * practice attempt. Nothing here invents a study plan — every number the UI shows can be traced
 * back to a count from the content registry and a record in the learner's own data, which is what
 * `ExamPlan.content` and `ExamMeasure` expose for the "where this comes from" panel.
 *
 * The pacing line is deliberately quiet: "on pace", "a little behind", "behind". A date set today
 * is day one, so nothing is ever shown as behind on the day the plan starts.
 */
import type { Curriculum, CurriculumNode, RegistryEntry } from "./schema";
import type { UserData } from "./userdata";
import { setPref } from "./userdata";
import { dayKey, daysBetween } from "./dates";
import { chapterResources } from "./explore";
import { countLabel, subjectName, t, type CountNoun, type Locale } from "./i18n";

// ------------------------------------------------------------------ scopes

/** What an exam date is set for: a whole professional year, or one subject of it. */
export type ExamScope = { kind: "year"; year: number } | { kind: "subject"; subjectId: string };

/** Stable key of a scope, used in the saved preference and in the sync table. */
export function examScopeKey(scope: ExamScope): string {
  return scope.kind === "year" ? `year:${scope.year}` : `subject:${scope.subjectId}`;
}

export function parseExamScopeKey(key: string): ExamScope | undefined {
  const y = /^year:([1-4])$/.exec(key);
  if (y) return { kind: "year", year: Number(y[1]) };
  const s = /^subject:([A-Za-z0-9][A-Za-z0-9-]*)$/.exec(key);
  return s?.[1] ? { kind: "subject", subjectId: s[1] } : undefined;
}

export function sameScope(a: ExamScope, b: ExamScope): boolean {
  return examScopeKey(a) === examScopeKey(b);
}

// ------------------------------------------------------------------- dates

/** A saved exam date: the day itself, and when it was set (the day the plan starts). */
export type ExamDate = { date: string; set_at: string };
/** Exam dates by scope key, e.g. { "year:2": {...}, "subject:AyUG-DG": {...} }. */
export type ExamDates = Record<string, ExamDate>;

const DAY_KEY = /^\d{4}-\d{2}-\d{2}$/;

/** A real calendar day key (YYYY-MM-DD), not just something that looks like one. */
export function isDayKey(v: unknown): v is string {
  if (typeof v !== "string" || !DAY_KEY.test(v)) return false;
  const [y, m, d] = v.split("-").map(Number) as [number, number, number];
  const t = new Date(Date.UTC(y, m - 1, d));
  return t.getUTCFullYear() === y && t.getUTCMonth() === m - 1 && t.getUTCDate() === d;
}

/** Month names for the short date label: fixed lists, so web and the app print the same day. */
const MONTHS = {
  en: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
  hi: ["जन", "फ़र", "मार्च", "अप्रै", "मई", "जून", "जुल", "अग", "सित", "अक्तू", "नव", "दिस"],
} as const;

/** A day key as a short readable date ("20 Mar 2027"), built from its parts so no timezone can shift it. */
export function examDayLabel(locale: "hi" | "en", key: string): string {
  if (!isDayKey(key)) return key;
  const [y, m, d] = key.split("-").map(Number) as [number, number, number];
  return `${d} ${MONTHS[locale][m - 1]} ${y}`;
}

/** Defensive parse of the saved preference (anything malformed is dropped, never guessed at). */
export function parseExamDates(value: unknown, now: Date = new Date()): ExamDates {
  const out: ExamDates = {};
  if (!value || typeof value !== "object" || Array.isArray(value)) return out;
  for (const [key, raw] of Object.entries(value as Record<string, unknown>)) {
    if (!parseExamScopeKey(key) || !raw || typeof raw !== "object") continue;
    const rec = raw as { date?: unknown; set_at?: unknown };
    if (!isDayKey(rec.date)) continue;
    const stamped = typeof rec.set_at === "string" ? Date.parse(rec.set_at) : NaN;
    // A date saved without a usable stamp counts as set today, so the plan starts today.
    out[key] = { date: rec.date, set_at: Number.isFinite(stamped) ? new Date(stamped).toISOString() : now.toISOString() };
  }
  return out;
}

/** The learner's saved exam dates (empty when none are set). */
export function examDates(data: UserData, now: Date = new Date()): ExamDates {
  return parseExamDates(data.prefs?.exam?.value, now);
}

/** Scopes that have a date, in display order: the years first (oldest first), then subjects by id. */
export function examScopes(data: UserData, now: Date = new Date()): ExamScope[] {
  const scopes = Object.keys(examDates(data, now)).flatMap((k) => parseExamScopeKey(k) ?? []);
  return scopes.sort((a, b) => {
    if (a.kind !== b.kind) return a.kind === "year" ? -1 : 1;
    if (a.kind === "year" && b.kind === "year") return a.year - b.year;
    return examScopeKey(a).localeCompare(examScopeKey(b));
  });
}

/** Save (or move) the exam date of one scope. The set time starts the pacing line. */
export function withExamDate(data: UserData, scope: ExamScope, date: string, now: Date = new Date()): UserData {
  const dates = { ...examDates(data, now), [examScopeKey(scope)]: { date, set_at: now.toISOString() } };
  return setPref(data, "exam", dates, now);
}

/** Remove the exam date of one scope (the reader changed their mind). */
export function withoutExamDate(data: UserData, scope: ExamScope, now: Date = new Date()): UserData {
  const dates = { ...examDates(data, now) };
  delete dates[examScopeKey(scope)];
  return setPref(data, "exam", dates, now);
}

// --------------------------------------------------------------- inventory

/** What the scope actually holds, read from the content registry and the curriculum. */
export type ExamScopeContent = {
  scope: ExamScope;
  /** readable samhita chapters linked from the scope */
  chapters: string[];
  /** study notes, modules and curriculum chapters linked from the scope */
  notes: string[];
  /** practice sets linked from the scope, with the questions each one carries */
  question_sets: { id: string; questions: number }[];
  /** syllabus breadth: units in the scope, and how many of them carry any material at all */
  units: { total: number; with_material: number };
};

function scopeSubjects(scope: ExamScope, curricula: readonly Curriculum[]) {
  return scope.kind === "year"
    ? curricula.filter((c) => c.year === scope.year).flatMap((c) => c.subjects)
    : curricula.flatMap((c) => c.subjects).filter((s) => s.subject_id === scope.subjectId);
}

function walkUnits(nodes: readonly CurriculumNode[], fn: (n: CurriculumNode) => void) {
  for (const n of nodes) {
    if (n.node_type !== "paper") fn(n);
    if (n.children) walkUnits(n.children, fn);
  }
}

/**
 * The content one exam scope covers: chapters, notes, question sets and syllabus breadth.
 * Links come from the curriculum (a subject's own nodes, or every subject of a year), so a scope
 * only ever counts material the curriculum actually attaches to it.
 */
export function examScopeContent(
  scope: ExamScope,
  entries: readonly RegistryEntry[],
  curricula: readonly Curriculum[],
): ExamScopeContent {
  const byId = new Map(entries.map((e) => [e.content_id, e]));
  const entry = (id: string) => byId.get(id);
  const chapters = new Set<string>();
  const notes = new Set<string>();
  const sets = new Map<string, number>();
  let units = 0;
  let withMaterial = 0;

  for (const subject of scopeSubjects(scope, curricula)) {
    // A synthetic paper node lets chapterResources walk the whole subject in one call.
    const root: CurriculumNode = { node_id: subject.subject_id, node_type: "paper", code: "", name: subject.name_en, status: "implicit", children: subject.nodes };
    const all = chapterResources(root, entry);
    for (const id of all.samhita) chapters.add(id);
    for (const id of [...all.notes, ...all.supportingNotes]) notes.add(id);
    for (const id of all.quizzes) sets.set(id, entry(id)?.question_count ?? 0);
    walkUnits(subject.nodes, (n) => {
      units++;
      const r = chapterResources(n, entry);
      if (r.samhita.length + r.notes.length + r.supportingNotes.length + r.quizzes.length + r.dravya.length > 0) withMaterial++;
    });
  }

  return {
    scope,
    chapters: [...chapters].sort(),
    notes: [...notes].sort(),
    question_sets: [...sets.entries()].map(([id, questions]) => ({ id, questions })).sort((a, b) => a.id.localeCompare(b.id)),
    units: { total: units, with_material: withMaterial },
  };
}

// -------------------------------------------------------------------- plan

export type ExamMeasureKind = "chapters" | "notes" | "questions";

/** One thing the target can be counted in, with the numbers behind it. */
export type ExamMeasure = {
  kind: ExamMeasureKind;
  /** items the scope holds */
  total: number;
  /** items the learner has finished (a chapter or note read to the end; a question answered) */
  done: number;
  remaining: number;
  /** items to cover today to finish on time; 0 when nothing is left */
  per_day: number;
  /** where a straight line from the day the date was set puts the learner today */
  expected_done: number;
  /** expected_done − done; negative means ahead of the line */
  lag: number;
};

/**
 * - no_date: no exam date for this scope
 * - date_passed: the date is in the past
 * - exam_today: the exam is today (nothing to pace)
 * - no_content: the scope has no material to count
 * - no_progress: a date is set but the learner has recorded nothing in this scope yet
 * - on_pace / slightly_behind / behind: the quiet pacing line
 */
export type ExamPaceStatus = "no_date" | "date_passed" | "exam_today" | "no_content" | "no_progress" | "on_pace" | "slightly_behind" | "behind";

export type ExamPlan = {
  scope: ExamScope;
  scope_key: string;
  content: ExamScopeContent;
  /** saved exam date (YYYY-MM-DD) */
  exam_date?: string;
  /** day the date was set: the day the pacing line starts */
  set_on?: string;
  /** days from today to the exam; 0 means today */
  days_left?: number;
  /** days from setting the date to the exam */
  span_days?: number;
  /** days from setting the date to today */
  elapsed_days?: number;
  /** every measure the scope's data supports, widest first (chapters, notes, questions) */
  measures: ExamMeasure[];
  /** the measure the daily target is stated in */
  primary?: ExamMeasure;
  status: ExamPaceStatus;
  /** how many items the primary measure is behind the line by (0 when on pace or ahead) */
  behind_by: number;
};

/** A lag up to this share of the scope still reads as "on pace" (one item in a small scope). */
const ON_PACE_SHARE = 0.05;
/** A lag up to this share of the scope reads as "a little behind"; beyond it, "behind". */
const SLIGHTLY_BEHIND_SHARE = 0.15;

/** Question ids the learner has answered in attempts of the scope's own sets. */
function answeredQuestions(data: UserData, setIds: ReadonlySet<string>): Set<string> {
  const out = new Set<string>();
  for (const attempt of Object.values(data.attempts)) {
    if (!attempt.assessment_id || !setIds.has(attempt.assessment_id)) continue;
    for (const [questionId, answer] of Object.entries(attempt.answers ?? {})) if (answer != null) out.add(questionId);
  }
  return out;
}

/**
 * The countdown and pacing for one scope.
 *
 * `today` is a local day key (see dates.ts). The pacing line is a straight line from the day the
 * date was set to the exam: on the first day it expects nothing, and the daily target is always
 * what is actually left divided by the days actually left, so a slow week raises the target
 * instead of producing a scolding.
 */
export function examPlan(
  data: UserData,
  scope: ExamScope,
  entries: readonly RegistryEntry[],
  curricula: readonly Curriculum[],
  today: string = dayKey(),
): ExamPlan {
  const content = examScopeContent(scope, entries, curricula);
  const scope_key = examScopeKey(scope);
  const saved = examDates(data)[scope_key];
  const base: ExamPlan = { scope, scope_key, content, measures: [], behind_by: 0, status: "no_date" };
  if (!saved) return base;

  const exam_date = saved.date;
  const set_on = dayKey(new Date(saved.set_at));
  const days_left = daysBetween(today, exam_date);
  const stamped: ExamPlan = { ...base, exam_date, set_on, days_left };
  if (days_left < 0) return { ...stamped, status: "date_passed" };

  const setIds = new Set(content.question_sets.map((s) => s.id));
  const questionTotal = content.question_sets.reduce((a, s) => a + s.questions, 0);
  const doneChapters = content.chapters.filter((id) => data.progress[id]?.status === "completed").length;
  const doneNotes = content.notes.filter((id) => data.progress[id]?.status === "completed").length;
  const doneQuestions = Math.min(answeredQuestions(data, setIds).size, questionTotal);

  const span = Math.max(1, daysBetween(set_on, exam_date));
  const elapsed = Math.min(span, Math.max(0, daysBetween(set_on, today)));
  const share = elapsed / span;

  const measure = (kind: ExamMeasureKind, total: number, done: number): ExamMeasure => {
    const finished = Math.min(done, total);
    const remaining = total - finished;
    const expected_done = Math.round(total * share);
    return {
      kind,
      total,
      done: finished,
      remaining,
      per_day: remaining === 0 ? 0 : Math.ceil(remaining / Math.max(1, days_left)),
      expected_done,
      lag: expected_done - finished,
    };
  };

  const measures = [
    measure("chapters", content.chapters.length, doneChapters),
    measure("notes", content.notes.length, doneNotes),
    measure("questions", questionTotal, doneQuestions),
  ].filter((m) => m.total > 0);

  const primary = measures[0];
  const counts: ExamPlan = { ...stamped, span_days: span, elapsed_days: elapsed, measures, primary };
  if (!primary) return { ...counts, status: "no_content" };
  if (days_left === 0) return { ...counts, status: "exam_today" };

  // Nothing recorded in this scope yet: say so rather than guess at a pace.
  const hasEvidence =
    content.chapters.some((id) => data.progress[id]) ||
    content.notes.some((id) => data.progress[id]) ||
    Object.values(data.attempts).some((a) => !!a.assessment_id && setIds.has(a.assessment_id));
  if (!hasEvidence) return { ...counts, status: "no_progress" };

  const lag = primary.lag;
  const onPaceBand = Math.max(1, Math.round(primary.total * ON_PACE_SHARE));
  const behindBand = Math.max(2, Math.round(primary.total * SLIGHTLY_BEHIND_SHARE));
  const status: ExamPaceStatus = lag <= onPaceBand ? "on_pace" : lag <= behindBand ? "slightly_behind" : "behind";
  return { ...counts, status, behind_by: status === "on_pace" ? 0 : Math.max(0, lag) };
}

/** Plans for every scope the learner has set a date for, in display order. */
export function examPlans(
  data: UserData,
  entries: readonly RegistryEntry[],
  curricula: readonly Curriculum[],
  today: string = dayKey(),
): ExamPlan[] {
  return examScopes(data).map((scope) => examPlan(data, scope, entries, curricula, today));
}

/**
 * The scope the exam screen opens on: the nearest date still ahead, else the first year that has a
 * curriculum. The reader picks any other scope from the same screen.
 */
export function defaultExamScope(data: UserData, curricula: readonly Curriculum[], today: string = dayKey()): ExamScope {
  const ahead = examScopes(data)
    .map((scope) => ({ scope, date: examDates(data)[examScopeKey(scope)]?.date }))
    .filter((x): x is { scope: ExamScope; date: string } => !!x.date && daysBetween(today, x.date) >= 0)
    .sort((a, b) => a.date.localeCompare(b.date));
  if (ahead[0]) return ahead[0].scope;
  const years = [...new Set(curricula.map((c) => c.year))].sort((a, b) => a - b);
  return { kind: "year", year: years[0] ?? 1 };
}

// ------------------------------------------------------------------ wording

/** The count noun each measure is spoken in. */
export const MEASURE_NOUN: Record<ExamMeasureKind, CountNoun> = { chapters: "chapters", notes: "notes", questions: "questions" };

/** "Whole year 2", or the subject's own name. */
export function examScopeName(locale: Locale, scope: ExamScope): string {
  return scope.kind === "year" ? `${t(locale, "exam_scope_year")} ${scope.year}` : subjectName(scope.subjectId, locale);
}

/**
 * The quiet line, in the reader's language: a headline for how the pace is going and the target for
 * today. Both apps print this, so the wording lives here with the numbers that fill it. Undefined
 * when the plan has no measure to speak in (no content, or no date yet).
 */
export function examPaceText(locale: Locale, plan: ExamPlan): { head: string; detail: string } | undefined {
  const p = plan.primary;
  if (!p) return undefined;
  const noun = MEASURE_NOUN[p.kind];
  const today =
    p.remaining === 0 ? t(locale, "exam_nothing_left") : `${t(locale, "exam_today")}: ${countLabel(locale, p.per_day, noun)}`;
  if (plan.status === "behind") {
    return { head: `${t(locale, "exam_behind_by")} ${countLabel(locale, plan.behind_by, noun)}.`, detail: `${today}. ${t(locale, "exam_catch_up")}` };
  }
  if (plan.status === "slightly_behind") return { head: t(locale, "exam_slightly_behind"), detail: `${today}. ${t(locale, "exam_catch_up")}` };
  return { head: t(locale, "exam_on_pace"), detail: today };
}
