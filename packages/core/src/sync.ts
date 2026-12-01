/**
 * Supabase sync for UserData. Kept free of a hard dependency on
 * @supabase/supabase-js: apps pass their client, which satisfies SupabaseLike.
 * Every table is protected by row-level security (see supabase/migrations),
 * so a client can only ever read or write rows whose user_id = auth.uid().
 */
import type { CardState } from "./srs";
import type { Bookmark, Note, ProgressRecord, QuizAttempt, StudyDay, UserData } from "./userdata";
import { emptyUserData, mergeUserData } from "./userdata";

type PgError = { message: string } | null;
type Result<T> = PromiseLike<{ data: T | null; error: PgError }>;

export interface SupabaseLike {
  from(table: string): {
    select(columns: string): Result<Record<string, unknown>[]>;
    upsert(rows: Record<string, unknown>[], options?: { onConflict?: string }): PromiseLike<{ error: PgError }>;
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

const undef = <T>(v: T | null | undefined): T | undefined => (v == null ? undefined : v);

async function selectAll(client: SupabaseLike, table: string): Promise<Record<string, unknown>[]> {
  const { data, error } = await client.from(table).select("*");
  if (error) throw new Error(`${table}: ${error.message}`);
  return data ?? [];
}

async function upsert(client: SupabaseLike, table: string, rows: Record<string, unknown>[], onConflict: string) {
  if (!rows.length) return;
  const { error } = await client.from(table).upsert(rows, { onConflict });
  if (error) throw new Error(`${table}: ${error.message}`);
}

export async function pullUserData(client: SupabaseLike): Promise<UserData> {
  const [bm, nt, pr, cd, at, sd] = await Promise.all([
    selectAll(client, TABLES.bookmarks),
    selectAll(client, TABLES.notes),
    selectAll(client, TABLES.progress),
    selectAll(client, TABLES.cards),
    selectAll(client, TABLES.attempts),
    selectAll(client, TABLES.study_days),
  ]);
  const d = emptyUserData();
  for (const r of bm) {
    const b: Bookmark = {
      id: String(r.id), content_id: String(r.content_id), verse_id: undef(r.verse_id as string),
      label: undef(r.label as string), created_at: String(r.created_at), updated_at: String(r.updated_at),
      deleted_at: undef(r.deleted_at as string),
    };
    d.bookmarks[b.id] = b;
  }
  for (const r of nt) {
    const n: Note = {
      id: String(r.id), content_id: String(r.content_id), verse_id: undef(r.verse_id as string), body: String(r.body ?? ""),
      created_at: String(r.created_at), updated_at: String(r.updated_at), deleted_at: undef(r.deleted_at as string),
    };
    d.notes[n.id] = n;
  }
  for (const r of pr) {
    const p: ProgressRecord = {
      content_id: String(r.content_id), status: r.status === "completed" ? "completed" : "started",
      percent: Number(r.percent ?? 0), last_verse_id: undef(r.last_verse_id as string), updated_at: String(r.updated_at),
    };
    d.progress[p.content_id] = p;
  }
  for (const r of cd) {
    const c: CardState = {
      card_id: String(r.card_id), ease: Number(r.ease), interval_days: Number(r.interval_days),
      repetitions: Number(r.repetitions), lapses: Number(r.lapses ?? 0), due_at: String(r.due_at),
      last_reviewed_at: undef(r.last_reviewed_at as string), updated_at: String(r.updated_at),
    };
    d.cards[c.card_id] = c;
  }
  for (const r of at) {
    const a: QuizAttempt = {
      id: String(r.id), mode: r.mode === "mock" ? "mock" : "practice", assessment_id: undef(r.assessment_id as string),
      subject_ids: (r.subject_ids as string[] | null) ?? [], total: Number(r.total), correct: Number(r.correct),
      score: Number(r.score), max_score: Number(r.max_score), duration_seconds: Number(r.duration_seconds),
      answers: (r.answers as Record<string, string | null>) ?? {}, started_at: String(r.started_at),
      completed_at: String(r.completed_at),
    };
    d.attempts[a.id] = a;
  }
  for (const r of sd) {
    const s: StudyDay = { day: String(r.day), minutes: Number(r.minutes ?? 0), activities: Number(r.activities ?? 0), updated_at: String(r.updated_at) };
    d.study_days[s.day] = s;
  }
  return d;
}

export async function pushUserData(client: SupabaseLike, userId: string, data: UserData): Promise<void> {
  const withUser = <T extends object>(rows: T[]) => rows.map((r) => ({ ...r, user_id: userId }) as Record<string, unknown>);
  const nul = <T extends object>(r: T) =>
    Object.fromEntries(Object.entries(r).map(([k, v]) => [k, v === undefined ? null : v])) as T;
  await upsert(client, TABLES.bookmarks, withUser(Object.values(data.bookmarks).map(nul)), "id");
  await upsert(client, TABLES.notes, withUser(Object.values(data.notes).map(nul)), "id");
  await upsert(client, TABLES.progress, withUser(Object.values(data.progress).map(nul)), "user_id,content_id");
  await upsert(client, TABLES.cards, withUser(Object.values(data.cards).map(nul)), "user_id,card_id");
  await upsert(client, TABLES.attempts, withUser(Object.values(data.attempts).map(nul)), "id");
  await upsert(client, TABLES.study_days, withUser(Object.values(data.study_days).map(nul)), "user_id,day");
}

/** Pull remote, merge with local (last write wins per record), push the merged result. */
export async function syncUserData(client: SupabaseLike, userId: string, local: UserData): Promise<UserData> {
  const remote = await pullUserData(client);
  const merged = mergeUserData(remote, local);
  await pushUserData(client, userId, merged);
  return merged;
}
