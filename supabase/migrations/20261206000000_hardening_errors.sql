-- AaptaKosha — hardening and self-hosted error reporting (6 Dec 2026).
--
-- 1. Security-definer functions pin search_path to '' and use fully
--    qualified names (Supabase linter: function_search_path_mutable).
-- 2. Feedback spam guard: a trigger rate-limits inserts (per signed-in user,
--    and overall for signed-out senders), so the open form cannot be flooded.
-- 3. public.app_errors: the website and the Android app report crashes here
--    (no third-party crash service). Anyone can insert a size-limited row;
--    only admins can read or delete. Rate-limited the same way.
--
-- Safe to run more than once.

-- ------------------------------------------------------------ 1. search_path

create or replace function public.is_admin()
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1 from public.admins where lower(email) = lower(auth.jwt() ->> 'email')
  );
$$;

revoke execute on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;

create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
  uid uuid := auth.uid();
  uemail text := auth.jwt() ->> 'email';
begin
  if uid is null then
    raise exception 'not signed in' using errcode = '42501';
  end if;

  update public.feedback set user_id = null, email = null where user_id = uid;
  update public.app_errors set user_id = null where user_id = uid;

  delete from public.progress where user_id = uid;
  delete from public.bookmarks where user_id = uid;
  delete from public.notes where user_id = uid;
  delete from public.flashcard_reviews where user_id = uid;
  delete from public.quiz_attempts where user_id = uid;
  -- study_days first: its trigger rewrites the streak row, which is deleted next.
  delete from public.study_days where user_id = uid;
  delete from public.streaks where user_id = uid;
  delete from public.profiles where id = uid;
  if uemail is not null and uemail <> '' then
    delete from public.admins where lower(email) = lower(uemail);
  end if;

  delete from auth.users where id = uid;
end;
$$;

-- ------------------------------------------------------------ 3. app_errors
-- (created before the delete function is first called; the function body is
-- only resolved at call time, so order within this file is fine)

create table if not exists public.app_errors (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  user_id uuid null references auth.users (id) on delete set null,
  platform text not null check (platform in ('web', 'android')),
  app_version text null check (length(app_version) <= 40),
  message text not null check (length(message) between 1 and 1000),
  stack text null check (length(stack) <= 4000),
  page text null check (length(page) <= 500),
  fatal boolean not null default false
);

create index if not exists app_errors_created_at_idx on public.app_errors (created_at desc);

alter table public.app_errors enable row level security;

drop policy if exists "app_errors: anyone can report" on public.app_errors;
create policy "app_errors: anyone can report" on public.app_errors
  for insert to anon, authenticated
  with check (user_id is null or user_id = (select auth.uid()));

drop policy if exists "app_errors: admins read" on public.app_errors;
create policy "app_errors: admins read" on public.app_errors
  for select to authenticated using ((select public.is_admin()));

drop policy if exists "app_errors: admins delete" on public.app_errors;
create policy "app_errors: admins delete" on public.app_errors
  for delete to authenticated using ((select public.is_admin()));

revoke all on public.app_errors from anon, authenticated;
grant insert (user_id, platform, app_version, message, stack, page, fatal) on public.app_errors to anon, authenticated;
grant select, delete on public.app_errors to authenticated;

revoke execute on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;

-- ------------------------------------------------------------ 2. rate limits

-- Generic insert limiter: per signed-in user (per_user rows / window) and,
-- for signed-out inserts, overall (anon_total rows / window).
create or replace function public.enforce_insert_rate_limit()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  per_user int := tg_argv[0]::int;
  anon_total int := tg_argv[1]::int;
  win interval := tg_argv[2]::interval;
  n int;
begin
  if new.user_id is not null then
    execute format('select count(*) from %I.%I where user_id = $1 and created_at > now() - $2',
                   tg_table_schema, tg_table_name)
      into n using new.user_id, win;
    if n >= per_user then
      raise exception 'rate limit: please try again in a few minutes' using errcode = 'P0429';
    end if;
  else
    execute format('select count(*) from %I.%I where user_id is null and created_at > now() - $1',
                   tg_table_schema, tg_table_name)
      into n using win;
    if n >= anon_total then
      raise exception 'rate limit: please try again in a few minutes' using errcode = 'P0429';
    end if;
  end if;
  return new;
end;
$$;

revoke execute on function public.enforce_insert_rate_limit() from public, anon, authenticated;

-- Feedback: 5 per signed-in user, 30 signed-out overall, per 10 minutes.
drop trigger if exists feedback_rate_limit on public.feedback;
create trigger feedback_rate_limit
  before insert on public.feedback
  for each row execute function public.enforce_insert_rate_limit('5', '30', '10 minutes');

-- Errors: 20 per signed-in user, 200 signed-out overall, per 10 minutes.
drop trigger if exists app_errors_rate_limit on public.app_errors;
create trigger app_errors_rate_limit
  before insert on public.app_errors
  for each row execute function public.enforce_insert_rate_limit('20', '200', '10 minutes');
