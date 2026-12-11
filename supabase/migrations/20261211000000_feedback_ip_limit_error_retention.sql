-- AaptaKosha — feedback per-IP limit, error-log privacy and retention (audit, 11 Dec 2026).
--
-- 1. Feedback per-IP rate limit. The form is open to signed-out visitors and
--    posts straight to the API, so the limit lives in the database: a trigger
--    reads the caller's IP from the request headers PostgREST passes in
--    (cf-connecting-ip, then x-real-ip, then the first x-forwarded-for hop),
--    keeps only a salted one-way hash of it in public.feedback_ip_hits, and
--    allows 3 messages per IP per 10 minutes and 20 per day. Hashes older
--    than a day are deleted on the next insert. Inserts with no request
--    headers (SQL editor, migrations, tests) are not IP-limited; the existing
--    per-user / overall limits from 20261206000000 still apply.
-- 2. public.app_errors no longer keeps query strings: the page column is cut
--    at "?" / "#", and URLs inside the message and stack lose their query
--    strings (a stack frame's :line:column is kept), before the row is
--    written (the website and app also strip them).
-- 3. Retention: error reports older than 30 days are deleted automatically
--    whenever a new one is written (no scheduler needed).
-- 4. Streaks: the server-side streak counted "today" by the database's UTC
--    date; it now uses the learners' day (Asia/Kolkata), like the apps.
--
-- RLS is on for the new table and it has no policies: nothing can read or
-- write it through the API. Safe to run more than once.

-- ------------------------------------------------------- 1. feedback per IP

create table if not exists public.feedback_ip_hits (
  ip_hash text not null,
  created_at timestamptz not null default now()
);

create index if not exists feedback_ip_hits_hash_idx on public.feedback_ip_hits (ip_hash, created_at desc);
create index if not exists feedback_ip_hits_created_idx on public.feedback_ip_hits (created_at);

alter table public.feedback_ip_hits enable row level security;
revoke all on public.feedback_ip_hits from anon, authenticated;

-- The caller's IP as the API gateway reports it, or null outside an API request.
create or replace function public.request_ip()
returns text
language plpgsql
stable
set search_path = ''
as $$
declare
  h json;
  ip text;
begin
  begin
    h := nullif(current_setting('request.headers', true), '')::json;
  exception when others then
    return null;
  end;
  if h is null then
    return null;
  end if;
  ip := coalesce(nullif(h ->> 'cf-connecting-ip', ''), nullif(h ->> 'x-real-ip', ''), split_part(coalesce(h ->> 'x-forwarded-for', ''), ',', 1));
  ip := nullif(trim(ip), '');
  return left(ip, 64);
end;
$$;

revoke execute on function public.request_ip() from public, anon, authenticated;

create or replace function public.enforce_feedback_ip_limit()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  ip text := public.request_ip();
  h text;
  recent int;
  today int;
begin
  if ip is null then
    return new;
  end if;
  h := md5('aaptakosha-feedback-v1:' || ip);
  delete from public.feedback_ip_hits where created_at < now() - interval '1 day';
  select count(*) filter (where created_at > now() - interval '10 minutes'), count(*)
    into recent, today
    from public.feedback_ip_hits where ip_hash = h;
  if recent >= 3 or today >= 20 then
    raise exception 'rate limit: please try again in a few minutes' using errcode = 'P0429';
  end if;
  insert into public.feedback_ip_hits (ip_hash) values (h);
  return new;
end;
$$;

revoke execute on function public.enforce_feedback_ip_limit() from public, anon, authenticated;

drop trigger if exists feedback_ip_limit on public.feedback;
create trigger feedback_ip_limit
  before insert on public.feedback
  for each row execute function public.enforce_feedback_ip_limit();

-- ------------------------------------------------- 2. no query strings in errors

create or replace function public.strip_query_strings(t text)
returns text
language sql
immutable
set search_path = ''
as $$
  select case when t is null then null
    else regexp_replace(t, '((?:https?://|/)[^\s?#''"()<>]*)[?#][^\s''"()<>:]*', '\1', 'g') end;
$$;

create or replace function public.clean_app_error()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  new.page := nullif(split_part(split_part(coalesce(new.page, ''), '#', 1), '?', 1), '');
  new.message := coalesce(nullif(public.strip_query_strings(new.message), ''), 'Unknown error');
  new.stack := public.strip_query_strings(new.stack);
  return new;
end;
$$;

drop trigger if exists app_errors_clean on public.app_errors;
create trigger app_errors_clean
  before insert or update on public.app_errors
  for each row execute function public.clean_app_error();

-- Existing rows: drop the query strings they already hold.
update public.app_errors
   set page = nullif(split_part(split_part(coalesce(page, ''), '#', 1), '?', 1), ''),
       message = coalesce(nullif(public.strip_query_strings(message), ''), 'Unknown error'),
       stack = public.strip_query_strings(stack)
 where page ~ '[?#]' or message ~ '[?#]' or stack ~ '[?#]';

-- ------------------------------------------------------- 3. 30-day retention

create or replace function public.prune_app_errors()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  delete from public.app_errors where created_at < now() - interval '30 days';
  return null;
end;
$$;

revoke execute on function public.prune_app_errors() from public, anon, authenticated;

drop trigger if exists app_errors_prune on public.app_errors;
create trigger app_errors_prune
  after insert on public.app_errors
  for each statement execute function public.prune_app_errors();

delete from public.app_errors where created_at < now() - interval '30 days';

-- ------------------------------------------------------- 4. streak day (IST)

create or replace function public.refresh_streak()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  uid uuid := coalesce(new.user_id, old.user_id);
  today date := (now() at time zone 'Asia/Kolkata')::date;
  v_current integer;
  v_longest integer;
  v_last date;
begin
  with d as (
    select day, day - (row_number() over (order by day))::integer as grp
    from public.study_days
    where user_id = uid
  ), runs as (
    select min(day) as start_day, max(day) as end_day, count(*)::integer as len
    from d group by grp
  )
  select
    coalesce(max(len), 0),
    max(end_day),
    coalesce(max(len) filter (where end_day >= today - 1), 0)
  into v_longest, v_last, v_current
  from runs;

  insert into public.streaks as s (user_id, current_streak, longest_streak, last_study_day, updated_at)
  values (uid, v_current, v_longest, v_last, now())
  on conflict (user_id) do update
    set current_streak = excluded.current_streak,
        longest_streak = excluded.longest_streak,
        last_study_day = excluded.last_study_day,
        updated_at = now();
  return null;
end;
$$;
