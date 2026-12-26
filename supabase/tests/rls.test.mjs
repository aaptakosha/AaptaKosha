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
  create function auth.jwt() returns jsonb language sql stable
    as $$ select coalesce(nullif(current_setting('request.jwt.claims', true), ''), '{}')::jsonb $$;
  grant usage on schema auth to anon, authenticated;
  grant execute on function auth.uid() to anon, authenticated;
  grant execute on function auth.jwt() to anon, authenticated;
  grant usage on schema public to anon, authenticated;
`);
for (const f of readdirSync(migrations).filter((f) => f.endsWith(".sql")).sort()) {
  await db.exec(readFileSync(join(migrations, f), "utf8"));
}

const one = async (sql) => (await db.query(sql)).rows[0];
async function as(uid, sql, email = "") {
  const claims = JSON.stringify({ sub: uid, email });
  await db.exec(
    `set role authenticated; select set_config('request.jwt.claim.sub', '${uid}', false); select set_config('request.jwt.claims', '${claims}', false);`,
  );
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

async function asAnonPlain(sql) {
  await db.exec("set role anon");
  try {
    return await db.query(sql);
  } finally {
    await db.exec("reset role");
  }
}
// Sync (20261211120000): the server stamps synced_at, keeps the newer write, and user_prefs is own-rows only.
{
  const before = (await as(A, "select synced_at, updated_at from public.progress where content_id = 'charaka.sutra.01'")).rows[0];
  await as(A, `insert into public.progress (content_id, percent, updated_at) values ('charaka.sutra.01', 10, '2000-01-01')
    on conflict (user_id, content_id) do update set percent = excluded.percent, updated_at = excluded.updated_at`);
  const kept = (await as(A, "select percent, synced_at from public.progress where content_id = 'charaka.sutra.01'")).rows[0];
  assert.equal(kept.percent, 40, "an older write arriving late does not overwrite a newer row");
  assert.deepEqual(kept.synced_at, before.synced_at, "a rejected late write does not bump synced_at");
  await as(A, `insert into public.progress (content_id, percent, updated_at) values ('charaka.sutra.01', 60, now() + interval '1 minute')
    on conflict (user_id, content_id) do update set percent = excluded.percent, updated_at = excluded.updated_at`);
  const newer = (await as(A, "select percent, synced_at from public.progress where content_id = 'charaka.sutra.01'")).rows[0];
  assert.equal(newer.percent, 60, "a newer write wins");
  assert.ok(newer.synced_at > before.synced_at, "synced_at moves forward on a real change");
  await as(A, `insert into public.study_days (day, minutes, activities, updated_at) values (current_date, 0, 0, '2000-01-01')
    on conflict (user_id, day) do update set minutes = excluded.minutes, activities = excluded.activities, updated_at = excluded.updated_at`);
  assert.equal((await as(A, "select activities from public.study_days where day = current_date")).rows[0].activities, 1, "study day counts never go down");
  await as(A, `insert into public.user_prefs (key, value) values ('reader', '{"layer":"tika"}')`);
  assert.equal((await as(B, "select count(*)::int as n from public.user_prefs")).rows[0].n, 0, "user_prefs: another user cannot read them");
  await rejects(() => as(B, `insert into public.user_prefs (user_id, key, value) values ('${A}', 'locale', '"hi"')`), "user_prefs for another user");
  await as(A, `insert into public.user_prefs (key, value) values ('year', '2') on conflict (user_id, key) do update set value = excluded.value`);
  assert.equal((await as(A, "select value from public.user_prefs where key = 'year'")).rows[0].value, 2, "the chosen professional year is stored on the account");
  await rejects(() => as(A, `insert into public.user_prefs (key, value) values ('something', '1')`), "unknown pref key");
  await rejects(() => asAnonPlain("select * from public.user_prefs"), "anonymous user_prefs read");
}

const streak = (await as(A, "select current_streak, longest_streak from public.streaks")).rows[0];
assert.deepEqual(streak, { current_streak: 3, longest_streak: 3 }, "streak trigger computes the streak");

// Feedback: anyone can send, only admins can read it or change its status.
async function asAnon(sql) {
  await db.exec("set role anon; select set_config('request.jwt.claim.sub', '', false); select set_config('request.jwt.claims', '', false);");
  try {
    return await db.query(sql);
  } finally {
    await db.exec("reset role");
  }
}
const ADMIN = "33333333-3333-4333-8333-333333333333";
await db.exec(`insert into auth.users values ('${ADMIN}')`);
await asAnon(`insert into public.feedback (kind, rating, message, page) values ('general', 5, 'बहुत अच्छा', '/')`);
await as(A, `insert into public.feedback (user_id, kind, message, content_ref) values ('${A}', 'content_error', 'typo', 'charaka.sutra.01#charaka.sutra.01.015')`);
await rejects(() => as(B, `insert into public.feedback (user_id, message) values ('${A}', 'spoofed')`), "feedback for another user");
await rejects(() => asAnon(`insert into public.feedback (user_id, message) values ('${A}', 'spoofed')`), "anonymous feedback with a user_id");
await rejects(() => asAnon(`insert into public.feedback (message) values (repeat('x', 2001))`), "feedback over 2000 chars");
await rejects(() => asAnon(`insert into public.feedback (message, rating) values ('x', 6)`), "rating out of range");
await rejects(() => asAnon(`insert into public.feedback (message, status) values ('x', 'done')`), "setting status on insert");
await rejects(() => asAnon("select * from public.feedback"), "anonymous feedback read");
await rejects(() => asAnon("select public.is_admin()"), "anonymous is_admin()");
assert.equal((await as(A, "select count(*)::int as n from public.feedback")).rows[0].n, 0, "non-admin sees no feedback");
assert.equal((await as(A, "select public.is_admin() as a")).rows[0].a, false, "non-admin is not admin");
assert.equal((await as(A, "update public.feedback set status = 'done' returning id")).rows.length, 0, "non-admin cannot update feedback");
await rejects(() => as(A, "select * from public.admins"), "reading admins");
await rejects(() => as(A, `insert into public.admins values ('a@example.com')`), "adding an admin");
const asAdmin = (sql) => as(ADMIN, sql, "AaptaKosha@Gmail.com");
assert.equal((await asAdmin("select public.is_admin() as a")).rows[0].a, true, "listed email is admin (case-insensitive)");
assert.equal((await asAdmin("select count(*)::int as n from public.feedback")).rows[0].n, 2, "admin reads all feedback");
assert.equal((await asAdmin("update public.feedback set status = 'seen' returning id")).rows.length, 2, "admin can mark feedback seen");
await rejects(() => asAdmin("update public.feedback set message = 'edited'"), "admin editing the message");
await rejects(() => asAdmin("delete from public.feedback"), "deleting feedback");

// Account deletion: only the signed-in caller's own data goes; feedback is anonymised.
await as(B, `insert into public.notes (content_id, body) values ('charaka.sutra.01', 'B note')`);
await as(A, `insert into public.feedback (user_id, message, email) values ('${A}', 'reply to me', 'a@example.com')`);
await as(A, `insert into public.app_errors (user_id, platform, message) values ('${A}', 'android', 'boom')`);
// Push tokens: own rows only; a device token moves to whoever registers it; rows go with the account.
await as(A, "select public.register_push_token('ExponentPushToken[aaaaaaaaaaaa]', 'android')");
await as(B, `insert into public.push_tokens (user_id, token) values ('${B}', 'ExponentPushToken[bbbbbbbbbbbb]')`);
assert.equal((await as(A, "select count(*)::int as n from public.push_tokens")).rows[0].n, 1, "learner sees only own push tokens");
await rejects(() => as(A, `insert into public.push_tokens (user_id, token) values ('${B}', 'ExponentPushToken[spoofspoof00]')`), "push token for another user");
assert.equal((await as(A, "update public.push_tokens set platform = 'web' where token = 'ExponentPushToken[bbbbbbbbbbbb]' returning id")).rows.length, 0, "cannot update another user's token");
assert.equal((await as(A, "delete from public.push_tokens where token = 'ExponentPushToken[bbbbbbbbbbbb]' returning id")).rows.length, 0, "cannot delete another user's token");
await rejects(() => asAnon("select public.register_push_token('ExponentPushToken[anonanonanon]', 'android')"), "anonymous register_push_token()");
await rejects(() => asAnon("select * from public.push_tokens"), "anonymous push token read");
await as(B, "select public.register_push_token('ExponentPushToken[aaaaaaaaaaaa]', 'android')");
assert.equal((await one("select user_id::text as u from public.push_tokens where token = 'ExponentPushToken[aaaaaaaaaaaa]'")).u, B, "re-registering a device token moves it to the new user");
await as(A, "select public.register_push_token('ExponentPushToken[aaaaaaaaaaaa]', 'android')");
await rejects(() => asAnon("select public.delete_my_account()"), "anonymous delete_my_account()");
await as(A, "select public.delete_my_account()");
for (const t of ["notes", "bookmarks", "progress", "flashcard_reviews", "quiz_attempts", "study_days", "streaks", "user_prefs"]) {
  assert.equal((await one(`select count(*)::int as n from public.${t} where user_id = '${A}'`)).n, 0, `${t}: deleted with the account`);
}
assert.equal((await one(`select count(*)::int as n from public.profiles where id = '${A}'`)).n, 0, "profile deleted");
assert.equal((await one(`select count(*)::int as n from public.push_tokens where user_id = '${A}'`)).n, 0, "push tokens deleted with the account");
assert.equal((await one(`select count(*)::int as n from auth.users where id = '${A}'`)).n, 0, "auth user deleted");
assert.equal((await one(`select count(*)::int as n from auth.users where id = '${B}'`)).n, 1, "other users untouched");
assert.equal((await one(`select count(*)::int as n from public.notes where user_id = '${B}'`)).n, 1, "other users' data untouched");
assert.equal((await one("select count(*)::int as n from public.feedback where message in ('typo', 'reply to me') and user_id is null and email is null")).n, 2, "feedback kept but anonymised");
assert.equal((await one("select count(*)::int as n from public.admins")).n, 1, "non-admin deletion leaves admins alone");

assert.equal((await one("select count(*)::int as n from public.app_errors where message = 'boom' and user_id is null")).n, 1, "error reports kept but anonymised");

// Error reports: anyone can send a bounded row; only admins read them.
await asAnon(`insert into public.app_errors (platform, message, stack, page) values ('web', 'TypeError: x', 'at y', '/samhita')`);
await rejects(() => asAnon(`insert into public.app_errors (platform, message) values ('ios', 'x')`), "unknown platform");
await rejects(() => asAnon(`insert into public.app_errors (platform, message) values ('web', repeat('x', 1001))`), "error message over 1000 chars");
await rejects(() => asAnon(`insert into public.app_errors (user_id, platform, message) values ('${B}', 'web', 'spoofed')`), "anonymous error with a user_id");
await rejects(() => asAnon("select * from public.app_errors"), "anonymous error read");
assert.equal((await as(B, "select count(*)::int as n from public.app_errors")).rows[0].n, 0, "non-admin sees no error reports");
assert.equal((await asAdmin("select count(*)::int as n from public.app_errors")).rows[0].n, 2, "admin reads error reports");

// Rate limits: 5 feedback per signed-in user per 10 minutes, 30 signed-out overall.
for (let i = 0; i < 5; i++) await as(B, `insert into public.feedback (user_id, message) values ('${B}', 'msg ${i}')`);
await rejects(() => as(B, `insert into public.feedback (user_id, message) values ('${B}', 'one too many')`), "6th feedback in 10 minutes");
const anonSoFar = (await one("select count(*)::int as n from public.feedback where user_id is null and created_at > now() - interval '10 minutes'")).n;
for (let i = anonSoFar; i < 30; i++) await asAnon(`insert into public.feedback (message) values ('anon ${i}')`);
await rejects(() => asAnon(`insert into public.feedback (message) values ('flood')`), "signed-out feedback flood");
await rejects(() => asAnon("select public.enforce_insert_rate_limit()"), "calling the limiter directly");

// Feedback per-IP limit (11 Dec 2026): 3 per IP per 10 minutes, via the request headers PostgREST sets.
await db.exec("delete from public.feedback");
async function asAnonFrom(ip, sql) {
  const headers = JSON.stringify({ "x-forwarded-for": `${ip}, 10.0.0.1` });
  await db.exec(`set role anon; select set_config('request.jwt.claim.sub', '', false); select set_config('request.jwt.claims', '', false); select set_config('request.headers', '${headers}', false);`);
  try {
    return await db.query(sql);
  } finally {
    await db.exec("reset role; select set_config('request.headers', '', false);");
  }
}
for (let i = 0; i < 3; i++) await asAnonFrom("203.0.113.7", `insert into public.feedback (message) values ('ip ${i}')`);
await rejects(() => asAnonFrom("203.0.113.7", `insert into public.feedback (message) values ('ip flood')`), "4th feedback from one IP in 10 minutes");
await asAnonFrom("198.51.100.9", `insert into public.feedback (message) values ('other ip')`);
assert.equal((await one("select count(*)::int as n from public.feedback_ip_hits")).n, 4, "IP hits are recorded (hashed)");
assert.equal((await one("select count(*)::int as n from public.feedback_ip_hits where ip_hash like '%203.0.113%'")).n, 0, "raw IPs are not stored");
await rejects(() => asAnon("select * from public.feedback_ip_hits"), "anonymous read of IP hashes");
await rejects(() => as(A, "select * from public.feedback_ip_hits"), "signed-in read of IP hashes");

// Error reports: query strings are stripped and rows older than 30 days are pruned.
await asAnon(`insert into public.app_errors (platform, message, stack, page) values ('web', 'Failed to fetch https://x.supabase.co/rest/v1/notes?select=*&token=abc', 'at https://aaptakosha.in/_next/a.js?v=1:2:3', '/search?q=vata#top')`);
const cleaned = await one("select page, message, stack from public.app_errors where message like 'Failed to fetch%'");
assert.deepEqual(cleaned, { page: "/search", message: "Failed to fetch https://x.supabase.co/rest/v1/notes", stack: "at https://aaptakosha.in/_next/a.js:2:3" }, "query strings stripped from error reports");
await db.exec("insert into public.app_errors (platform, message, created_at) values ('web', 'old one', now() - interval '31 days')");
await asAnon(`insert into public.app_errors (platform, message) values ('web', 'new one')`);
assert.equal((await one("select count(*)::int as n from public.app_errors where message = 'old one'")).n, 0, "error reports older than 30 days are pruned");

// Security-definer functions pin an empty search_path.
const loose = await db.query(`select p.proname from pg_proc p join pg_namespace n on n.oid = p.pronamespace
  where n.nspname = 'public' and p.prosecdef and not coalesce(p.proconfig @> array['search_path=""'], false)`);
assert.deepEqual(loose.rows, [], "security-definer functions must set search_path = ''");

console.log("supabase RLS checks passed");
