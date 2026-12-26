/**
 * The weekly summary: the last seven days of reading and practice folded into
 * one quiet line, plus the detail under it. Everything here is pure and reads
 * the records the app already keeps (progress, attempts, study_days), so there
 * is no second tracking store and nothing new is synced.
 *
 * A week with no reading, no questions and no study days carries no numbers at
 * all: the surfaces say nothing rather than dressing up zeros as achievement.
 */
import { addDays, dayKey } from "./dates";
import { countLabel, dayRange, fill, subjectName, t, type Locale } from "./i18n";
import type { QuizAttempt, UserData } from "./userdata";

/** Days in a week, counting today. */
export const WEEK_DAYS = 7;
/** Week-on-week movement is only reported for a subject with this many questions in each week. */
export const MIN_SUBJECT_QUESTIONS = 5;
/** Changes smaller than this are noise, so neither the line nor the detail reports them. */
export const MOVE_POINTS = 3;

/** Inclusive range of local day keys (YYYY-MM-DD). */
export type WeekWindow = { start: string; end: string };

export type WeeklyChapters = { read: number; finished: number; in_progress: number };

export type WeeklyQuestions = { answered: number; correct: number; /** 0–100, rounded */ accuracy: number };

export type WeeklySubject = {
  subject_id: string;
  questions: number;
  correct: number;
  /** 0–100, rounded */
  accuracy: number;
  /** last week's accuracy, when both weeks had at least MIN_SUBJECT_QUESTIONS */
  previous_accuracy?: number;
  /** percentage points: this week minus last week (only with previous_accuracy) */
  change?: number;
};

export type WeeklySummary = {
  window: WeekWindow;
  previous_window: WeekWindow;
  /** false when the week holds no reading, no questions and no study day: say nothing */
  has_data: boolean;
  chapters: WeeklyChapters;
  questions: WeeklyQuestions;
  previous: { answered: number; accuracy?: number };
  days_studied: number;
  /** minutes recorded by practice sets (the only activity that records a duration) */
  minutes: number;
  /** subjects practised this week, most questions first */
  subjects: WeeklySubject[];
  /** subjects whose accuracy moved by at least MOVE_POINTS, largest move first */
  moves: WeeklySubject[];
};

export type WeeklyOptions = {
  /** samhita chapter content ids; when given, only these count as a chapter read */
  chapterIds?: ReadonlySet<string>;
};

/** The seven days ending today (the learner's local day). */
export function weekWindow(today: string = dayKey()): WeekWindow {
  return { start: addDays(today, -(WEEK_DAYS - 1)), end: today };
}

/** The seven days before a window, for the week-on-week comparison. */
export function previousWeekWindow(window: WeekWindow): WeekWindow {
  return { start: addDays(window.start, -WEEK_DAYS), end: addDays(window.start, -1) };
}

/** Is this timestamp (ISO) on a local day inside the window? */
export function inWeek(iso: string, window: WeekWindow): boolean {
  if (!iso) return false;
  const day = dayKey(new Date(iso));
  return day >= window.start && day <= window.end;
}

export function computeWeeklySummary(data: UserData, now: Date = new Date(), opts: WeeklyOptions = {}): WeeklySummary {
  const window = weekWindow(dayKey(now));
  const previousWindow = previousWeekWindow(window);
  const thisWeek = attemptsIn(data, window);
  const lastWeek = attemptsIn(data, previousWindow);
  const questions = tally(thisWeek);
  const before = tally(lastWeek);
  const days = Object.keys(data.study_days).filter((d) => d >= window.start && d <= window.end);
  const chapters = chaptersIn(data, window, opts.chapterIds);
  const subjects = subjectRows(thisWeek, lastWeek);
  return {
    window,
    previous_window: previousWindow,
    has_data: chapters.read > 0 || questions.answered > 0 || days.length > 0,
    chapters,
    questions,
    previous: { answered: before.answered, accuracy: before.answered > 0 ? before.accuracy : undefined },
    days_studied: days.length,
    minutes: days.reduce((sum, d) => sum + (data.study_days[d]?.minutes ?? 0), 0),
    subjects,
    moves: subjects
      .filter((s) => s.change !== undefined && Math.abs(s.change) >= MOVE_POINTS)
      .sort((a, b) => Math.abs(b.change ?? 0) - Math.abs(a.change ?? 0)),
  };
}

/**
 * The one line a learner can read in ten seconds, or null for a week with
 * nothing in it. Composed here so the website and the app say the same words.
 */
export function weeklyLine(locale: Locale, summary: WeeklySummary): string | null {
  if (!summary.has_data) return null;
  const chapters = summary.chapters.read;
  const { answered, accuracy } = summary.questions;
  const parts: string[] = [];
  if (chapters > 0 && answered > 0) {
    parts.push(
      fill(t(locale, "weekly_line_both"), {
        chapters: countLabel(locale, chapters, "chapters"),
        questions: countLabel(locale, answered, "questions"),
        accuracy,
      }),
    );
  } else if (answered > 0) {
    parts.push(fill(t(locale, "weekly_line_questions"), { questions: countLabel(locale, answered, "questions"), accuracy }));
  } else if (chapters > 0) {
    parts.push(fill(t(locale, "weekly_line_chapters"), { chapters: countLabel(locale, chapters, "chapters") }));
  } else {
    parts.push(fill(t(locale, "weekly_line_days"), { days: countLabel(locale, summary.days_studied, "days") }));
  }
  const top = summary.moves[0];
  if (top && top.change) {
    parts.push(
      fill(t(locale, top.change > 0 ? "weekly_move_up" : "weekly_move_down"), {
        subject: subjectName(top.subject_id, locale),
        points: Math.abs(top.change),
      }),
    );
  }
  return parts.join(" ");
}

/** The window as a short label, e.g. "20 – 26 Dec". */
export function weeklyRange(locale: Locale, summary: WeeklySummary): string {
  return dayRange(locale, summary.window.start, summary.window.end);
}

// ---------------------------------------------------------------- internals

function percent(n: number, of: number): number {
  return of > 0 ? Math.round((n / of) * 100) : 0;
}

/** Questions the learner actually answered: a timed test can end with blanks. */
function answeredCount(a: QuizAttempt): number {
  const values = Object.values(a.answers ?? {});
  return values.length ? values.filter((v) => v != null).length : a.total;
}

function attemptsIn(data: UserData, window: WeekWindow): QuizAttempt[] {
  return Object.values(data.attempts).filter((a) => inWeek(a.completed_at, window));
}

function tally(attempts: readonly QuizAttempt[]): WeeklyQuestions {
  const answered = attempts.reduce((n, a) => n + answeredCount(a), 0);
  const correct = attempts.reduce((n, a) => n + a.correct, 0);
  return { answered, correct, accuracy: percent(correct, answered) };
}

function chaptersIn(data: UserData, window: WeekWindow, only?: ReadonlySet<string>): WeeklyChapters {
  let read = 0;
  let finished = 0;
  for (const p of Object.values(data.progress)) {
    if (only && !only.has(p.content_id)) continue;
    if (!inWeek(p.updated_at, window)) continue;
    read++;
    if (p.status === "completed") finished++;
  }
  return { read, finished, in_progress: read - finished };
}

/** Only single-subject attempts can be attributed to a subject; a mixed mock test counts in the week's total. */
function bySubject(attempts: readonly QuizAttempt[]): Map<string, { answered: number; correct: number }> {
  const out = new Map<string, { answered: number; correct: number }>();
  for (const a of attempts) {
    const only = a.subject_ids[0];
    if (!only || a.subject_ids.length !== 1) continue;
    const cur = out.get(only) ?? { answered: 0, correct: 0 };
    out.set(only, { answered: cur.answered + answeredCount(a), correct: cur.correct + a.correct });
  }
  return out;
}

function subjectRows(thisWeek: readonly QuizAttempt[], lastWeek: readonly QuizAttempt[]): WeeklySubject[] {
  const now = bySubject(thisWeek);
  const before = bySubject(lastWeek);
  const rows: WeeklySubject[] = [];
  for (const [subject_id, cur] of now) {
    const accuracy = percent(cur.correct, cur.answered);
    const row: WeeklySubject = { subject_id, questions: cur.answered, correct: cur.correct, accuracy };
    const prev = before.get(subject_id);
    if (prev && prev.answered >= MIN_SUBJECT_QUESTIONS && cur.answered >= MIN_SUBJECT_QUESTIONS) {
      row.previous_accuracy = percent(prev.correct, prev.answered);
      row.change = accuracy - row.previous_accuracy;
    }
    rows.push(row);
  }
  return rows.sort((a, b) => b.questions - a.questions || a.subject_id.localeCompare(b.subject_id));
}
