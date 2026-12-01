// Applies supabase/migrations/*.sql to an in-memory Postgres (PGlite, WASM)
// with a minimal stand-in for Supabase's auth schema, then checks that
// row-level security isolates every learner's data. Run: pnpm db:test
import { PGlite } from "@electric-sql/pglite";
import { readFileSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";

const here = dirname(fileURLToPath(import.meta.url));
const migrations = join(here, "..", "migrations");
const db = new PGlite();

await db.exec(`
  create role anon nologin;
  create role authenticated nologin;
  create schema auth;
  create table auth.users (id uuid primary key);
  create function auth.uid() returns uuid language sql stable
    as $$ select nullif(current_setting('request.jwt.claim.sub', true), '')::uuid $$;
  grant usage on schema auth to anon, authenticated;
  grant execute on function auth.uid() to anon, authenticated;
  grant usage on schema public to anon, authenticated;
`);
for (const f of readdirSync(migrations).filter((f) => f.endsWith(".sql")).sort()) {
  await db.exec(readFileSync(join(migrations, f), "utf8"));
}

const one = async (sql) => (await db.query(sql)).rows[0];
async function as(uid, sql) {
  await db.exec(`set role authenticated; select set_config('request.jwt.claim.sub', '${uid}', false);`);
  try {
    return await db.query(sql);
  } finally {
    await db.exec("reset role");
  }
}
async function rejects(fn, label) {
  let failed = false;
  try {
    await fn();
  } catch {
    failed = true;
  }
  assert.ok(failed, `${label} should be rejected`);
}

const noRls = await db.query(readFileSync(join(here, "rls_check.sql"), "utf8"));
assert.deepEqual(noRls.rows, [], "every public table must have RLS enabled");

const A = "11111111-1111-4111-8111-111111111111";
const B = "22222222-2222-4222-8222-222222222222";
await db.exec(`insert into auth.users values ('${A}'), ('${B}')`);
assert.equal((await one("select count(*)::int as n from public.profiles")).n, 2, "signup trigger creates profiles");

await as(A, `insert into public.notes (content_id, body) values ('charaka.sutra.01', 'नोट')`);
await as(A, `insert into public.bookmarks (content_id, verse_id) values ('charaka.sutra.01', 'charaka.sutra.01.015')`);
await as(A, `insert into public.progress (content_id, percent) values ('charaka.sutra.01', 40)`);
await as(A, `insert into public.flashcard_reviews (card_id) values ('deck.x.01')`);
await as(A, `insert into public.quiz_attempts (mode, total, correct, score, max_score, started_at) values ('mock', 10, 7, 7, 10, now())`);
await as(A, `insert into public.study_days (day, activities) values (current_date - 2, 1), (current_date - 1, 1), (current_date, 1)`);

for (const t of ["notes", "bookmarks", "progress", "flashcard_reviews", "quiz_attempts", "study_days", "streaks", "profiles"]) {
  const mine = (await as(A, `select count(*)::int as n from public.${t}`)).rows[0].n;
  const theirs = (await as(B, `select count(*)::int as n from public.${t} where ${t === "profiles" ? "id" : "user_id"} = '${A}'`)).rows[0].n;
  assert.ok(mine >= 1, `${t}: owner can read own rows`);
  assert.equal(theirs, 0, `${t}: another user cannot read them`);
}
assert.equal((await as(B, "update public.notes set body = 'x' returning id")).rows.length, 0, "cannot update others' notes");
assert.equal((await as(B, "delete from public.bookmarks returning id")).rows.length, 0, "cannot delete others' bookmarks");
await rejects(() => as(B, `insert into public.notes (user_id, content_id) values ('${A}', 'x')`), "inserting a row for another user");
await rejects(() => as(A, `insert into public.streaks (user_id) values ('${A}')`), "writing streaks directly");
await rejects(async () => {
  await db.exec("set role anon");
  try {
    await db.query("select * from public.notes");
  } finally {
    await db.exec("reset role");
  }
}, "anonymous read");

const streak = (await as(A, "select current_streak, longest_streak from public.streaks")).rows[0];
assert.deepEqual(streak, { current_streak: 3, longest_streak: 3 }, "streak trigger computes the streak");

console.log("supabase RLS checks passed");
