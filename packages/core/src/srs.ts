/**
 * Spaced repetition using the SM-2 algorithm (Wozniak, 1987).
 *
 * Grades follow SM-2: 0–5, where < 3 is a failed recall. The UI exposes four
 * buttons that map to grades via REVIEW_BUTTONS.
 */
import { addDaysToDate, dayKey } from "./dates";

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
  /**
   * ISO timestamp of the card's first ever review (when it stopped being "new").
   * Local only: used for the daily new-card cap, not synced to the server.
   */
  introduced_at?: string;
  updated_at: string;
};

export type Grade = 0 | 1 | 2 | 3 | 4 | 5;

export const MIN_EASE = 1.3;
export const DEFAULT_EASE = 2.5;
/** Failed cards come back after this many minutes within the session. */
export const RELEARN_MINUTES = 10;
/** Default daily cap on new (never studied) cards. */
export const DAILY_NEW_CARDS = 20;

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
  // A card seen for the first time is "introduced" now; keep the original moment afterwards.
  const introduced_at = prev ? prev.introduced_at : iso;
  return {
    card_id: cardId,
    ease,
    interval_days: interval,
    repetitions,
    lapses,
    due_at: due.toISOString(),
    last_reviewed_at: iso,
    ...(introduced_at ? { introduced_at } : {}),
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

export type QueueOptions = {
  now?: Date;
  /** Daily cap on new cards: at most this many unseen cards are introduced per local calendar day. */
  newLimit?: number;
  reviewLimit?: number;
};

/**
 * Was this card first studied on the same local calendar day as `now`?
 * States synced from the server have no `introduced_at`; for those, a card whose
 * only history is today's first review (no lapses, at most one success) counts.
 */
export function introducedOn(state: CardState | undefined, now: Date = new Date()): boolean {
  if (!state) return false;
  const today = dayKey(now);
  if (state.introduced_at) return dayKey(new Date(state.introduced_at)) === today;
  return (
    !!state.last_reviewed_at &&
    dayKey(new Date(state.last_reviewed_at)) === today &&
    state.lapses === 0 &&
    state.repetitions <= 1 &&
    state.interval_days <= 1
  );
}

/** How many cards were introduced (first reviewed) today, across every state given. */
export function newCardsIntroducedToday(states: Readonly<Record<string, CardState | undefined>>, now: Date = new Date()): number {
  let n = 0;
  for (const s of Object.values(states)) if (introducedOn(s, now)) n++;
  return n;
}

export type StudyQueue = {
  /** Card ids in study order: due reviews first (most overdue first), then new cards. */
  queue: string[];
  /** Reviews due now (includes relearning cards whose short delay has passed). */
  due: number;
  /** New cards still allowed today under the daily cap. */
  fresh: number;
  /** New cards already introduced today (counted against the cap). */
  introducedToday: number;
};

/**
 * Today's study queue with counts. New cards are a daily cap: cards already
 * introduced today (anywhere in `states`, all decks) use up `newLimit`.
 */
export function studyQueue(
  cardIds: readonly string[],
  states: Readonly<Record<string, CardState | undefined>>,
  { now = new Date(), newLimit = DAILY_NEW_CARDS, reviewLimit = 200 }: QueueOptions = {},
): StudyQueue {
  const due: CardState[] = [];
  const unseen: string[] = [];
  for (const id of cardIds) {
    const s = states[id];
    if (!s) unseen.push(id);
    else if (isDue(s, now)) due.push(s);
  }
  due.sort((a, b) => a.due_at.localeCompare(b.due_at));
  const introducedToday = newCardsIntroducedToday(states, now);
  const allowed = Math.max(0, newLimit - introducedToday);
  const dueIds = due.slice(0, reviewLimit).map((s) => s.card_id);
  const freshIds = unseen.slice(0, allowed);
  return { queue: [...dueIds, ...freshIds], due: dueIds.length, fresh: freshIds.length, introducedToday };
}

/**
 * Build today's study queue: due review cards first (most overdue first),
 * then unseen cards in deck order, up to what is left of today's `newLimit`.
 */
export function buildQueue(
  cardIds: readonly string[],
  states: Readonly<Record<string, CardState | undefined>>,
  options: QueueOptions = {},
): string[] {
  return studyQueue(cardIds, states, options).queue;
}

/** When the next card not yet due will become due (e.g. a relearning card), if any. */
export function nextDueAt(
  cardIds: readonly string[],
  states: Readonly<Record<string, CardState | undefined>>,
  now: Date = new Date(),
): Date | undefined {
  let best: number | undefined;
  for (const id of cardIds) {
    const s = states[id];
    if (!s) continue;
    const t = new Date(s.due_at).getTime();
    if (t > now.getTime() && (best === undefined || t < best)) best = t;
  }
  return best === undefined ? undefined : new Date(best);
}

/** A card counts as "learned" once its interval reaches 21 days (common SRS convention). */
export function isMature(state: CardState | undefined): boolean {
  return !!state && state.interval_days >= 21;
}
