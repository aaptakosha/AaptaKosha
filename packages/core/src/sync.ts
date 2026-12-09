/**
 * Supabase sync for UserData. Kept free of a hard dependency on
 * @supabase/supabase-js: apps pass their client, which satisfies SupabaseLike.
 * Every table is protected by row-level security (see supabase/migrations),
 * so a client can only ever read or write rows whose user_id = auth.uid().
 *
 * Sync is incremental:
 * - pull pages through each table with .range() (PostgREST caps a response at
 *   1,000 rows, so an unpaged select would silently drop rows), and after the
 *   first sync only asks for rows stamped after the last one it saw;
 * - push only the local records changed since the last successful push.
 * The cursor is stored per account on the device (see local-store.ts).
 */
import type { CardState } from "./srs";
import type { Bookmark, Note, ProgressRecord, QuizAttempt, StudyDay, UserData } from "./userdata";
import { emptyUserData, mergeUserData } from "./userdata";

type PgError = { message: string } | null;
type Rows = Record<string, unknown>[];

export interface QueryLike extends PromiseLike<{ data: Rows | null; error: PgError }> {
  gt(column: string, value: string): QueryLike;
  order(column: string, options?: { ascending?: boolean }): QueryLike;
  range(from: number, to: number): QueryLike;
}

export interface SupabaseLike {
  from(table: string): {
    select(columns: string): QueryLike;
    upsert(rows: Rows, options?: { onConflict?: string }): PromiseLike<{ error: PgError }>;
  };
}

export const TABLES = {
  bookmarks: "bookmarks",
  notes: "notes",
  progress: "progress",
  cards: "flashcard_reviews",
  attempts: "quiz_attempts",
  study_days: "study_days",
} as const;
type Part = keyof typeof TABLES;
const PARTS = Object.keys(TABLES) as Part[];

/** Column each table is ordered and filtered by. */
const STAMP: Record<Part, string> = {
  bookmarks: "updated_at",
  notes: "updated_at",
  progress: "updated_at",
  cards: "updated_at",
  attempts: "completed_at",
  study_days: "updated_at",
};
const CONFLICT: Record<Part, string> = {
  bookmarks: "id",
  notes: "id",
  progress: "user_id,content_id",
  cards: "user_id,card_id",
  attempts: "id",
  study_days: "user_id,day",
};

export const PAGE_SIZE = 1000;
const PUSH_CHUNK = 500;

export type SyncCursor = {
  /** newest server stamp seen per table */
  pulled: Partial<Record<Part, string>>;
  /** client time of the last successful push */
  pushed_at?: string;
};

export function parseSyncCursor(raw: string | null | undefined): SyncCursor {
  try {
    const v = raw ? (JSON.parse(raw) as SyncCursor) : null;
    if (v && typeof v === "object" && v.pulled) return v;
  } catch {
    /* fall through */
  }
  return { pulled: {} };
}

const undef = <T>(v: T | null | undefined): T | undefined => (v == null ? undefined : v);
const recordStamp = (r: { updated_at?: string; completed_at?: string }) => r.updated_at ?? r.completed_at ?? "";

async function selectPaged(client: SupabaseLike, part: Part, since?: string): Promise<Rows> {
  const out: Rows = [];
  for (let from = 0; ; from += PAGE_SIZE) {
    let q = client.from(TABLES[part]).select("*");
    if (since) q = q.gt(STAMP[part], since);
    const { data, error } = await q.order(STAMP[part], { ascending: true }).range(from, from + PAGE_SIZE - 1);
    if (error) throw new Error(`${TABLES[part]}: ${error.message}`);
    const rows = data ?? [];
    out.push(...rows);
    if (rows.length < PAGE_SIZE) return out;
  }
}

async function upsert(client: SupabaseLike, part: Part, rows: Rows) {
  for (let i = 0; i < rows.length; i += PUSH_CHUNK) {
    const { error } = await client.from(TABLES[part]).upsert(rows.slice(i, i + PUSH_CHUNK), { onConflict: CONFLICT[part] });
    if (error) throw new Error(`${TABLES[part]}: ${error.message}`);
  }
}

function rowsToData(rows: Record<Part, Rows>): UserData {
  const d = emptyUserData();
  for (const r of rows.bookmarks) {
    const b: Bookmark = {
      id: String(r.id), content_id: String(r.content_id), verse_id: undef(r.verse_id as string),
      label: undef(r.label as string), created_at: String(r.created_at), updated_at: String(r.updated_at),
      deleted_at: undef(r.deleted_at as string),
    };
    d.bookmarks[b.id] = b;
  }
  for (const r of rows.notes) {
    const n: Note = {
      id: String(r.id), content_id: String(r.content_id), verse_id: undef(r.verse_id as string), body: String(r.body ?? ""),
      created_at: String(r.created_at), updated_at: String(r.updated_at), deleted_at: undef(r.deleted_at as string),
    };
    d.notes[n.id] = n;
  }
  for (const r of rows.progress) {
    const p: ProgressRecord = {
      content_id: String(r.content_id), status: r.status === "completed" ? "completed" : "started",
      percent: Number(r.percent ?? 0), last_verse_id: undef(r.last_verse_id as string), updated_at: String(r.updated_at),
    };
    d.progress[p.content_id] = p;
  }
  for (const r of rows.cards) {
    const c: CardState = {
      card_id: String(r.card_id), ease: Number(r.ease), interval_days: Number(r.interval_days),
      repetitions: Number(r.repetitions), lapses: Number(r.lapses ?? 0), due_at: String(r.due_at),
      last_reviewed_at: undef(r.last_reviewed_at as string), updated_at: String(r.updated_at),
    };
    d.cards[c.card_id] = c;
  }
  for (const r of rows.attempts) {
    const a: QuizAttempt = {
      id: String(r.id), mode: r.mode === "mock" ? "mock" : "practice", assessment_id: undef(r.assessment_id as string),
      subject_ids: (r.subject_ids as string[] | null) ?? [], total: Number(r.total), correct: Number(r.correct),
      score: Number(r.score), max_score: Number(r.max_score), duration_seconds: Number(r.duration_seconds),
      answers: (r.answers as Record<string, string | null>) ?? {}, started_at: String(r.started_at),
      completed_at: String(r.completed_at),
    };
    d.attempts[a.id] = a;
  }
  for (const r of rows.study_days) {
    const s: StudyDay = { day: String(r.day), minutes: Number(r.minutes ?? 0), activities: Number(r.activities ?? 0), updated_at: String(r.updated_at) };
    d.study_days[s.day] = s;
  }
  return d;
}

/** Pull the account's rows (all of them, or only those newer than the cursor). */
export async function pullUserData(client: SupabaseLike, cursor?: SyncCursor): Promise<{ data: UserData; pulled: SyncCursor["pulled"] }> {
  const fetched = await Promise.all(PARTS.map((p) => selectPaged(client, p, cursor?.pulled[p])));
  const rows = Object.fromEntries(PARTS.map((p, i) => [p, fetched[i]!])) as Record<Part, Rows>;
  const pulled: SyncCursor["pulled"] = { ...(cursor?.pulled ?? {}) };
  for (const p of PARTS) {
    for (const r of rows[p]) {
      const s = String(r[STAMP[p]] ?? "");
      if (s && (!pulled[p] || s > pulled[p]!)) pulled[p] = s;
    }
  }
  return { data: rowsToData(rows), pulled };
}

/** Push records (all, or only those stamped after `since`). Returns how many rows were sent. */
export async function pushUserData(client: SupabaseLike, userId: string, data: UserData, since?: string): Promise<number> {
  const nul = <T extends object>(r: T) =>
    ({ ...Object.fromEntries(Object.entries(r).map(([k, v]) => [k, v === undefined ? null : v])), user_id: userId }) as Record<string, unknown>;
  let sent = 0;
  for (const p of PARTS) {
    const rows = Object.values(data[p] as Record<string, { updated_at?: string; completed_at?: string }>)
      .filter((r) => !since || recordStamp(r) > since)
      // introduced_at is local only (daily new-card cap); flashcard_reviews has no such column.
      .map((r) => (p === "cards" ? Object.fromEntries(Object.entries(r).filter(([k]) => k !== "introduced_at")) : r))
      .map(nul);
    sent += rows.length;
    await upsert(client, p, rows);
  }
  return sent;
}

/** Records of `local` changed since `since` that still win after the merge (so remote-newer rows are not pushed back). */
function changedSince(local: UserData, merged: UserData, since?: string): UserData {
  const out = emptyUserData();
  for (const p of PARTS) {
    const src = local[p] as Record<string, { updated_at?: string; completed_at?: string }>;
    const dst = out[p] as Record<string, unknown>;
    const win = merged[p] as Record<string, unknown>;
    for (const [k, v] of Object.entries(src)) {
      if (since && recordStamp(v) <= since) continue;
      // study days are merged field-wise (max), so push the merged row; other parts only when local won
      if (p === "study_days") dst[k] = win[k];
      else if (win[k] === v) dst[k] = v;
    }
  }
  return out;
}

/**
 * One sync round: pull what changed remotely, merge (last write wins per
 * record), push what changed locally. Returns the merged data and the new cursor.
 */
export async function syncUserData(
  client: SupabaseLike,
  userId: string,
  local: UserData,
  cursor: SyncCursor = { pulled: {} },
  now: () => Date = () => new Date(),
): Promise<{ data: UserData; cursor: SyncCursor; pushed: number }> {
  const startedAt = now().toISOString();
  const { data: remote, pulled } = await pullUserData(client, cursor);
  const merged = mergeUserData(remote, local);
  const pushed = await pushUserData(client, userId, changedSince(local, merged, cursor.pushed_at));
  return { data: merged, cursor: { pulled, pushed_at: startedAt }, pushed };
}
