/**
 * The learner's own data (bookmarks, notes, progress, flashcard state, quiz
 * attempts, study days). Stored locally first (so everything works offline)
 * and synced to Supabase when signed in. All functions here are pure.
 */
import type { CardState, Grade } from "./srs";
import { review } from "./srs";
import { dayKey } from "./dates";

export type Bookmark = {
  id: string;
  content_id: string;
  verse_id?: string;
  label?: string;
  created_at: string;
  updated_at: string;
  deleted_at?: string;
};

export type Note = {
  id: string;
  content_id: string;
  verse_id?: string;
  body: string;
  created_at: string;
  updated_at: string;
  deleted_at?: string;
};

export type ProgressRecord = {
  content_id: string;
  status: "started" | "completed";
  /** 0–100 */
  percent: number;
  last_verse_id?: string;
  updated_at: string;
};

export type QuizAttempt = {
  id: string;
  mode: "practice" | "mock";
  assessment_id?: string;
  subject_ids: string[];
  total: number;
  correct: number;
  score: number;
  max_score: number;
  duration_seconds: number;
  answers: Record<string, string | null>;
  started_at: string;
  completed_at: string;
};

export type StudyDay = { day: string; minutes: number; activities: number; updated_at: string };

/**
 * Keys of per-account preferences synced between the app and the website (table user_prefs).
 * `exam` holds the learner's exam dates (see exam-plan.ts): the same date on every device.
 * `year` holds the professional year the reader picked: the same answer on every device.
 */
export const PREF_KEYS = ["reader", "locale", "exam", "year"] as const;
export type PrefKey = (typeof PREF_KEYS)[number];
/** A preference set by the learner on one device (reader settings, UI language); last write wins. */
export type Pref = { key: PrefKey; value: unknown; updated_at: string };

export type UserData = {
  version: 1;
  bookmarks: Record<string, Bookmark>;
  notes: Record<string, Note>;
  progress: Record<string, ProgressRecord>;
  cards: Record<string, CardState>;
  attempts: Record<string, QuizAttempt>;
  study_days: Record<string, StudyDay>;
  /** Synced preferences by key. Older saved data has none (parseUserData fills it in). */
  prefs: Partial<Record<PrefKey, Pref>>;
};

export function emptyUserData(): UserData {
  return { version: 1, bookmarks: {}, notes: {}, progress: {}, cards: {}, attempts: {}, study_days: {}, prefs: {} };
}

/** RFC 4122 v4 id; uses crypto.randomUUID when the platform provides it. */
export function newId(): string {
  const c = (globalThis as { crypto?: { randomUUID?: () => string } }).crypto;
  if (c?.randomUUID) return c.randomUUID();
  return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, (ch) => {
    const r = (Math.random() * 16) | 0;
    return (ch === "x" ? r : (r & 0x3) | 0x8).toString(16);
  });
}

const nowIso = (now?: Date) => (now ?? new Date()).toISOString();

export function bookmarkKey(contentId: string, verseId?: string): string {
  return verseId ? `${contentId}#${verseId}` : contentId;
}

export function isBookmarked(data: UserData, contentId: string, verseId?: string): boolean {
  const b = Object.values(data.bookmarks).find((x) => x.content_id === contentId && x.verse_id === verseId);
  return !!b && !b.deleted_at;
}

export function toggleBookmark(data: UserData, contentId: string, verseId?: string, label?: string, now?: Date): UserData {
  const t = nowIso(now);
  const existing = Object.values(data.bookmarks).find((x) => x.content_id === contentId && x.verse_id === verseId);
  if (existing) {
    const next = existing.deleted_at
      ? { ...existing, deleted_at: undefined, label: label ?? existing.label, updated_at: t }
      : { ...existing, deleted_at: t, updated_at: t };
    return { ...data, bookmarks: { ...data.bookmarks, [existing.id]: next } };
  }
  const b: Bookmark = { id: newId(), content_id: contentId, verse_id: verseId, label, created_at: t, updated_at: t };
  return { ...data, bookmarks: { ...data.bookmarks, [b.id]: b } };
}

export function upsertNote(
  data: UserData,
  input: { id?: string; content_id: string; verse_id?: string; body: string },
  now?: Date,
): { data: UserData; note: Note } {
  const t = nowIso(now);
  const prev = input.id ? data.notes[input.id] : undefined;
  const note: Note = prev
    ? { ...prev, body: input.body, updated_at: t, deleted_at: undefined }
    : { id: input.id ?? newId(), content_id: input.content_id, verse_id: input.verse_id, body: input.body, created_at: t, updated_at: t };
  return { data: { ...data, notes: { ...data.notes, [note.id]: note } }, note };
}

export function deleteNote(data: UserData, id: string, now?: Date): UserData {
  const prev = data.notes[id];
  if (!prev) return data;
  const t = nowIso(now);
  return { ...data, notes: { ...data.notes, [id]: { ...prev, deleted_at: t, updated_at: t } } };
}

export function liveBookmarks(data: UserData): Bookmark[] {
  return Object.values(data.bookmarks)
    .filter((b) => !b.deleted_at)
    .sort((a, b) => b.created_at.localeCompare(a.created_at));
}

export function liveNotes(data: UserData, contentId?: string): Note[] {
  return Object.values(data.notes)
    .filter((n) => !n.deleted_at && (!contentId || n.content_id === contentId))
    .sort((a, b) => b.updated_at.localeCompare(a.updated_at));
}

/** Record a preference the learner just chose on this device (stamped now, so it wins on the other devices). */
export function setPref(data: UserData, key: PrefKey, value: unknown, now?: Date): UserData {
  const prev = data.prefs?.[key];
  if (prev && JSON.stringify(prev.value) === JSON.stringify(value)) return data;
  return { ...data, prefs: { ...data.prefs, [key]: { key, value, updated_at: nowIso(now) } } };
}

export function markStudied(data: UserData, minutes = 0, now: Date = new Date()): UserData {
  const day = dayKey(now);
  const prev = data.study_days[day];
  const next: StudyDay = {
    day,
    minutes: (prev?.minutes ?? 0) + minutes,
    activities: (prev?.activities ?? 0) + 1,
    updated_at: now.toISOString(),
  };
  return { ...data, study_days: { ...data.study_days, [day]: next } };
}

export function recordProgress(
  data: UserData,
  contentId: string,
  percent: number,
  lastVerseId?: string,
  now?: Date,
): UserData {
  const prev = data.progress[contentId];
  const pct = Math.max(prev?.percent ?? 0, Math.min(100, Math.round(percent)));
  const rec: ProgressRecord = {
    content_id: contentId,
    percent: pct,
    status: pct >= 100 ? "completed" : "started",
    last_verse_id: lastVerseId ?? prev?.last_verse_id,
    updated_at: nowIso(now),
  };
  return markStudied({ ...data, progress: { ...data.progress, [contentId]: rec } }, 0, now);
}

export function recordReview(data: UserData, cardId: string, grade: Grade, now: Date = new Date()): UserData {
  const next = review(data.cards[cardId], cardId, grade, now);
  return markStudied({ ...data, cards: { ...data.cards, [cardId]: next } }, 0, now);
}

export function recordAttempt(data: UserData, attempt: QuizAttempt, now: Date = new Date()): UserData {
  return markStudied(
    { ...data, attempts: { ...data.attempts, [attempt.id]: attempt } },
    Math.round(attempt.duration_seconds / 60),
    now,
  );
}

type Stamped = { updated_at?: string; completed_at?: string };
const stamp = (x: Stamped) => x.updated_at ?? x.completed_at ?? "";

function mergeMap<T extends Stamped>(a: Record<string, T>, b: Record<string, T>): Record<string, T> {
  const out: Record<string, T> = { ...a };
  for (const [k, v] of Object.entries(b)) {
    const cur = out[k];
    if (!cur || stamp(v) > stamp(cur)) out[k] = v;
  }
  return out;
}

/** Card states: last write wins, but keep the earliest known `introduced_at` (it is local only, never synced). */
function mergeCards(a: Record<string, CardState>, b: Record<string, CardState>): Record<string, CardState> {
  const out = mergeMap(a, b);
  for (const k of Object.keys(out)) {
    const marks = [a[k]?.introduced_at, b[k]?.introduced_at].filter((x): x is string => !!x).sort();
    if (marks[0] && out[k]!.introduced_at !== marks[0]) out[k] = { ...out[k]!, introduced_at: marks[0] };
  }
  return out;
}

/** Study days from two devices: keep the larger counts so activity isn't lost to last-write-wins. */
function mergeDays(a: Record<string, StudyDay>, b: Record<string, StudyDay>): Record<string, StudyDay> {
  const out: Record<string, StudyDay> = { ...a };
  for (const [k, v] of Object.entries(b)) {
    const cur = out[k];
    if (!cur) out[k] = v;
    else if (cur.minutes >= v.minutes && cur.activities >= v.activities && cur.updated_at >= v.updated_at) continue;
    else if (v.minutes >= cur.minutes && v.activities >= cur.activities && v.updated_at >= cur.updated_at) out[k] = v;
    else
      out[k] = {
        day: k,
        minutes: Math.max(cur.minutes, v.minutes),
        activities: Math.max(cur.activities, v.activities),
        updated_at: cur.updated_at > v.updated_at ? cur.updated_at : v.updated_at,
      };
  }
  return out;
}

/** Last-write-wins merge, record by record (study days: max per field). Commutative for distinct timestamps. */
export function mergeUserData(a: UserData, b: UserData): UserData {
  return {
    version: 1,
    bookmarks: mergeMap(a.bookmarks, b.bookmarks),
    notes: mergeMap(a.notes, b.notes),
    progress: mergeMap(a.progress, b.progress),
    cards: mergeCards(a.cards, b.cards),
    attempts: mergeMap(a.attempts, b.attempts),
    study_days: mergeDays(a.study_days, b.study_days),
    prefs: mergeMap((a.prefs ?? {}) as Record<string, Pref>, (b.prefs ?? {}) as Record<string, Pref>) as UserData["prefs"],
  };
}

/** Defensive parse of locally stored JSON (older/corrupt values fall back to empty). */
export function parseUserData(raw: string | null | undefined): UserData {
  if (!raw) return emptyUserData();
  try {
    const v = JSON.parse(raw) as Partial<UserData>;
    if (v && v.version === 1) return { ...emptyUserData(), ...v, prefs: v.prefs ?? {} } as UserData;
  } catch {
    /* fall through */
  }
  return emptyUserData();
}
