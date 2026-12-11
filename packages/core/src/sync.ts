/**
 * Supabase sync for UserData. Kept free of a hard dependency on
 * @supabase/supabase-js: apps pass their client, which satisfies SupabaseLike.
 * Every table is protected by row-level security (see supabase/migrations),
 * so a client can only ever read or write rows whose user_id = auth.uid().
 *
 * Sync is incremental:
 * - pull pages through each table with .range() (PostgREST caps a response at
 *   1,000 rows, so an unpaged select would silently drop rows), and after the
 *   first sync only asks for rows the SERVER stamped (synced_at) after the last
 *   one it saw, minus a small overlap. (Pulling by the client-written
 *   updated_at lost rows: an edit made on the phone at 10:00 but uploaded at
 *   10:05 was never fetched by a browser that had already seen a 10:02 row.)
 * - push only the local records changed since the last successful push; a row
 *   the database rejects (e.g. too long) is skipped instead of blocking every
 *   later sync.
 * The cursor is stored per account on the device (see local-store.ts).
 * Until migration 20261211120000 is applied (no synced_at / user_prefs), it
 * falls back to the old client-stamp cursor and skips preferences.
 */
import type { CardState } from "./srs";
import type { Bookmark, Note, Pref, ProgressRecord, QuizAttempt, StudyDay, UserData } from "./userdata";
import { PREF_KEYS, emptyUserData, mergeUserData } from "./userdata";

type PgError = { message: string; code?: string } | null;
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
  prefs: "user_prefs",
} as const;
type Part = keyof typeof TABLES;
const PARTS = Object.keys(TABLES) as Part[];

/** Server-written column the pull cursor follows (migration 20261211120000). */
const SERVER_STAMP = "synced_at";
/** Pull a little before the cursor so a row committed just after a later-stamped one is not missed (merge is idempotent). */
const OVERLAP_MS = 2 * 60 * 1000;
/** Legacy (client-written) column each table was ordered and filtered by before synced_at existed. */
const STAMP: Record<Part, string> = {
  bookmarks: "updated_at",
  notes: "updated_at",
  progress: "updated_at",
  cards: "updated_at",
  attempts: "completed_at",
  study_days: "updated_at",
  prefs: "updated_at",
};
const CONFLICT: Record<Part, string> = {
  bookmarks: "id",
  notes: "id",
  progress: "user_id,content_id",
  cards: "user_id,card_id",
  attempts: "id",
  study_days: "user_id,day",
  prefs: "user_id,key",
};

export const PAGE_SIZE = 1000;
const PUSH_CHUNK = 500;

export type SyncCursor = {
  /** "server": `pulled` holds synced_at values. Older cursors held client updated_at values and are discarded (one full pull). */
  mode?: "server" | "client";
  /** newest stamp seen per table */
  pulled: Partial<Record<Part, string>>;
  /** client time of the last successful push */
  pushed_at?: string;
  /** preferences changed while the server had no user_prefs table yet: push them all once it does */
  prefs_pending?: boolean;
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

const isMissingColumn = (e: NonNullable<PgError>) => e.code === "42703" || /synced_at/.test(e.message);
const isMissingTable = (e: NonNullable<PgError>) => e.code === "42P01" || e.code === "PGRST205" || /user_prefs/.test(e.message);
/** Errors caused by the row itself (constraint, bad value): retrying will never help. */
const isRowError = (e: NonNullable<PgError>) => !!e.code && /^(22|23)/.test(e.code);

class MissingSchema extends Error {}

function minus(iso: string, ms: number): string {
  const t = Date.parse(iso);
  return Number.isFinite(t) ? new Date(t - ms).toISOString() : iso;
}

async function selectPaged(client: SupabaseLike, part: Part, col: string, since?: string): Promise<Rows> {
  const out: Rows = [];
  for (let from = 0; ; from += PAGE_SIZE) {
    let q = client.from(TABLES[part]).select("*");
    if (since) q = q.gt(col, since);
    const { data, error } = await q.order(col, { ascending: true }).range(from, from + PAGE_SIZE - 1);
    if (error) {
      if ((col === SERVER_STAMP && isMissingColumn(error)) || (part === "prefs" && isMissingTable(error))) throw new MissingSchema(error.message);
      throw new Error(`${TABLES[part]}: ${error.message}`);
    }
    const rows = data ?? [];
    out.push(...rows);
    if (rows.length < PAGE_SIZE) return out;
  }
}

/** Upsert in chunks. A chunk the database rejects for a row-level reason is retried row by row, skipping the bad rows. */
async function upsert(client: SupabaseLike, part: Part, rows: Rows): Promise<{ sent: number; skipped: number }> {
  let sent = 0;
  let skipped = 0;
  for (let i = 0; i < rows.length; i += PUSH_CHUNK) {
    const chunk = rows.slice(i, i + PUSH_CHUNK);
    const { error } = await client.from(TABLES[part]).upsert(chunk, { onConflict: CONFLICT[part] });
    if (!error) {
      sent += chunk.length;
      continue;
    }
    if (part === "prefs" && isMissingTable(error)) throw new MissingSchema(error.message);
    if (!isRowError(error)) throw new Error(`${TABLES[part]}: ${error.message}`);
    for (const row of chunk) {
      const r = await client.from(TABLES[part]).upsert([row], { onConflict: CONFLICT[part] });
      if (!r.error) sent++;
      else if (isRowError(r.error)) {
        skipped++;
        (globalThis as { console?: { warn(...a: unknown[]): void } }).console?.warn(`sync: skipped a ${TABLES[part]} row the server rejects: ${r.error.message}`);
      } else throw new Error(`${TABLES[part]}: ${r.error.message}`);
    }
  }
  return { sent, skipped };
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
  for (const r of rows.prefs) {
    const key = String(r.key) as Pref["key"];
    if (!PREF_KEYS.includes(key)) continue;
    d.prefs[key] = { key, value: r.value, updated_at: String(r.updated_at) };
  }
  return d;
}

/** Pull the account's rows (all of them, or only those the server stamped after the cursor). */
export async function pullUserData(client: SupabaseLike, cursor?: SyncCursor): Promise<{ data: UserData; pulled: SyncCursor["pulled"]; mode: "server" | "client"; prefs: boolean }> {
  // A cursor from before the server stamp existed is not comparable: start over once (the merge keeps local edits).
  const prev = cursor?.mode === "server" ? cursor.pulled : undefined;
  let mode: "server" | "client" = "server";
  let prefs = true;
  const fetchPart = async (p: Part): Promise<Rows> => {
    if (mode === "server") {
      try {
        const since = prev?.[p];
        return await selectPaged(client, p, SERVER_STAMP, since ? minus(since, OVERLAP_MS) : undefined);
      } catch (e) {
        if (!(e instanceof MissingSchema)) throw e;
        if (p === "prefs") {
          prefs = false;
          return [];
        }
        mode = "client";
      }
    }
    if (p === "prefs") {
      prefs = false;
      return [];
    }
    // Legacy schema: client stamps, with a generous overlap against clock differences.
    const since = cursor?.mode === "client" ? cursor.pulled[p] : undefined;
    return selectPaged(client, p, STAMP[p], since ? minus(since, 24 * 60 * 60 * 1000) : undefined);
  };
  // Probe one table first so a missing synced_at is detected before the rest run in parallel.
  const first = await fetchPart(PARTS[0]!);
  const rest = await Promise.all(PARTS.slice(1).map(fetchPart));
  rest.unshift(first);
  const rows = Object.fromEntries(PARTS.map((p, i) => [p, rest[i]!])) as Record<Part, Rows>;
  const col = (p: Part) => (mode === "server" ? SERVER_STAMP : STAMP[p]);
  const pulled: SyncCursor["pulled"] = { ...(cursor?.mode === mode ? cursor.pulled : {}) };
  for (const p of PARTS) {
    for (const r of rows[p]) {
      const s = String(r[col(p)] ?? "");
      if (s && (!pulled[p] || s > pulled[p]!)) pulled[p] = s;
    }
  }
  return { data: rowsToData(rows), pulled, mode, prefs };
}

/** Push records (all, or only those stamped after `since`). Returns how many rows were sent. */
export async function pushUserData(client: SupabaseLike, userId: string, data: UserData, since?: string, opts: { prefs?: boolean } = {}): Promise<number> {
  const nul = <T extends object>(r: T) =>
    ({ ...Object.fromEntries(Object.entries(r).map(([k, v]) => [k, v === undefined ? null : v])), user_id: userId }) as Record<string, unknown>;
  let sent = 0;
  for (const p of PARTS) {
    if (p === "prefs" && opts.prefs === false) continue;
    const rows = Object.values((data[p] ?? {}) as Record<string, { updated_at?: string; completed_at?: string }>)
      .filter((r) => r && (!since || recordStamp(r) > since))
      // introduced_at is local only (daily new-card cap); flashcard_reviews has no such column.
      .map((r) => (p === "cards" ? Object.fromEntries(Object.entries(r).filter(([k]) => k !== "introduced_at")) : r))
      .map(nul);
    if (!rows.length) continue;
    try {
      sent += (await upsert(client, p, rows)).sent;
    } catch (e) {
      if (e instanceof MissingSchema) continue; // user_prefs not created yet: preferences stay local for now
      throw e;
    }
  }
  return sent;
}

/** Records of `local` changed since `since` that still win after the merge (so remote-newer rows are not pushed back). */
function changedSince(local: UserData, merged: UserData, since?: string): UserData {
  const out = emptyUserData();
  for (const p of PARTS) {
    const src = (local[p] ?? {}) as Record<string, { updated_at?: string; completed_at?: string }>;
    const dst = out[p] as Record<string, unknown>;
    const win = (merged[p] ?? {}) as Record<string, unknown>;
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
  const { data: remote, pulled, mode, prefs } = await pullUserData(client, cursor);
  const merged = mergeUserData(remote, local);
  // Preferences are pushed in full until user_prefs exists, so they go up as soon as it does.
  const changed = changedSince(local, merged, cursor.pushed_at);
  if (!prefs) changed.prefs = {};
  const pushed = await pushUserData(client, userId, changed, undefined, { prefs });
  if (!prefs) {
    // keep a full prefs push pending: next time compare from the start
    return { data: merged, cursor: { mode, pulled, pushed_at: startedAt, prefs_pending: true }, pushed };
  }
  const pendingPrefs = cursor.prefs_pending ? await pushUserData(client, userId, { ...emptyUserData(), prefs: local.prefs ?? {} }, undefined, { prefs }) : 0;
  return { data: merged, cursor: { mode, pulled, pushed_at: startedAt }, pushed: pushed + pendingPrefs };
}
