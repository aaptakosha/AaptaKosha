/**
 * Spaced repetition using the SM-2 algorithm (Wozniak, 1987).
 *
 * Grades follow SM-2: 0–5, where < 3 is a failed recall. The UI exposes four
 * buttons that map to grades via REVIEW_BUTTONS.
 */
import { addDaysToDate } from "./dates";

export type CardState = {
  card_id: string;
  /** easiness factor, never below 1.3 */
  ease: number;
  /** current interval in days (0 = relearn in the same session) */
  interval_days: number;
  /** consecutive successful reviews */
  repetitions: number;
  lapses: number;
  /** ISO timestamp */
  due_at: string;
  last_reviewed_at?: string;
  updated_at: string;
};

export type Grade = 0 | 1 | 2 | 3 | 4 | 5;

export const MIN_EASE = 1.3;
export const DEFAULT_EASE = 2.5;
/** Failed cards come back after this many minutes within the session. */
export const RELEARN_MINUTES = 10;

export const REVIEW_BUTTONS = [
  { key: "again", grade: 1 },
  { key: "hard", grade: 3 },
  { key: "good", grade: 4 },
  { key: "easy", grade: 5 },
] as const satisfies ReadonlyArray<{ key: string; grade: Grade }>;
export type ReviewButton = (typeof REVIEW_BUTTONS)[number]["key"];

export function newCardState(cardId: string, now: Date = new Date()): CardState {
  const iso = now.toISOString();
  return { card_id: cardId, ease: DEFAULT_EASE, interval_days: 0, repetitions: 0, lapses: 0, due_at: iso, updated_at: iso };
}

export function nextEase(ease: number, grade: Grade): number {
  const q = grade;
  const updated = ease + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02));
  return Math.max(MIN_EASE, Math.round(updated * 1000) / 1000);
}

/** Apply one review to a card and return the new state (pure). */
export function review(prev: CardState | undefined, cardId: string, grade: Grade, now: Date = new Date()): CardState {
  if (!Number.isInteger(grade) || grade < 0 || grade > 5) throw new RangeError(`grade must be 0-5, got ${grade}`);
  const state = prev ?? newCardState(cardId, now);
  const ease = nextEase(state.ease, grade);
  let repetitions: number;
  let interval: number;
  let lapses = state.lapses;
  let due: Date;
  if (grade < 3) {
    repetitions = 0;
    interval = 0;
    lapses = state.repetitions > 0 ? lapses + 1 : lapses;
    due = new Date(now.getTime() + RELEARN_MINUTES * 60 * 1000);
  } else {
    repetitions = state.repetitions + 1;
    if (repetitions === 1) interval = 1;
    else if (repetitions === 2) interval = 6;
    else interval = Math.max(1, Math.round(state.interval_days * ease));
    due = addDaysToDate(now, interval);
  }
  const iso = now.toISOString();
  return {
    card_id: cardId,
    ease,
    interval_days: interval,
    repetitions,
    lapses,
    due_at: due.toISOString(),
    last_reviewed_at: iso,
    updated_at: iso,
  };
}

export function gradeForButton(button: ReviewButton): Grade {
  const b = REVIEW_BUTTONS.find((x) => x.key === button);
  if (!b) throw new Error(`unknown review button ${button}`);
  return b.grade;
}

export function isDue(state: CardState | undefined, now: Date = new Date()): boolean {
  return !state || new Date(state.due_at).getTime() <= now.getTime();
}

export type QueueOptions = { now?: Date; newLimit?: number; reviewLimit?: number };

/**
 * Build today's study queue: due review cards first (most overdue first),
 * then up to `newLimit` unseen cards in deck order.
 */
export function buildQueue(
  cardIds: readonly string[],
  states: Readonly<Record<string, CardState | undefined>>,
  { now = new Date(), newLimit = 20, reviewLimit = 200 }: QueueOptions = {},
): string[] {
  const due: CardState[] = [];
  const fresh: string[] = [];
  for (const id of cardIds) {
    const s = states[id];
    if (!s) fresh.push(id);
    else if (isDue(s, now)) due.push(s);
  }
  due.sort((a, b) => a.due_at.localeCompare(b.due_at));
  return [...due.slice(0, reviewLimit).map((s) => s.card_id), ...fresh.slice(0, newLimit)];
}

/** A card counts as "learned" once its interval reaches 21 days (common SRS convention). */
export function isMature(state: CardState | undefined): boolean {
  return !!state && state.interval_days >= 21;
}
