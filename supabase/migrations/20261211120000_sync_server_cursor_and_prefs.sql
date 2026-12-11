-- Cross-device sync fix (11 Dec 2026): progress made in the Android app did not
-- reliably show on the website and vice versa.
--
-- 1. Server-side sync cursor. Clients used to pull "rows with updated_at newer
--    than the newest one I have seen", but updated_at is written by the client
--    (the moment of the edit on that device). A change made on the phone at
--    10:00 and uploaded at 10:05 was never pulled by a browser that had already
--    seen a 10:02 row, and any clock difference between devices lost rows the
--    same way. Each learner table now gets synced_at, stamped by the server on
--    every insert/update, and clients pull by synced_at instead.
-- 2. Last write wins on the server too: an upload carrying an older updated_at
--    than the stored row no longer overwrites it (study days keep the larger
--    counts), and an identical re-upload is a no-op (no synced_at bump).
-- 3. user_prefs: per-account preferences that exist on both clients (reader
--    settings, UI language), one row per key, last write wins.
--
-- Additive only: no data is deleted or rewritten. Safe to run more than once.

-- ---------------------------------------------------------------- synced_at

alter table public.progress          add column if not exists synced_at timestamptz not null default now();
alter table public.bookmarks         add column if not exists synced_at timestamptz not null default now();
alter table public.notes             add column if not exists synced_at timestamptz not null default now();
alter table public.flashcard_reviews add column if not exists synced_at timestamptz not null default now();
alter table public.quiz_attempts     add column if not exists synced_at timestamptz not null default now();
alter table public.study_days        add column if not exists synced_at timestamptz not null default now();

create index if not exists progress_synced_idx          on public.progress (user_id, synced_at);
create index if not exists bookmarks_synced_idx         on public.bookmarks (user_id, synced_at);
create index if not exists notes_synced_idx             on public.notes (user_id, synced_at);
create index if not exists flashcard_reviews_synced_idx on public.flashcard_reviews (user_id, synced_at);
create index if not exists quiz_attempts_synced_idx     on public.quiz_attempts (user_id, synced_at);
create index if not exists study_days_synced_idx        on public.study_days (user_id, synced_at);

-- Stamp synced_at with the server clock; on update keep the newer write
-- (by the client's updated_at, or completed_at for quiz attempts).
create or replace function public.sync_stamp()
returns trigger
language plpgsql
set search_path = ''
as $$
declare
  new_stamp timestamptz;
  old_stamp timestamptz;
begin
  if tg_op = 'UPDATE' then
    if tg_table_name = 'study_days' then
      -- Two devices counted the same day: keep the larger counts.
      new.minutes := greatest(new.minutes, old.minutes);
      new.activities := greatest(new.activities, old.activities);
      new.updated_at := greatest(new.updated_at, old.updated_at);
    else
      new_stamp := case when tg_table_name = 'quiz_attempts' then (to_jsonb(new) ->> 'completed_at')::timestamptz
                        else (to_jsonb(new) ->> 'updated_at')::timestamptz end;
      old_stamp := case when tg_table_name = 'quiz_attempts' then (to_jsonb(old) ->> 'completed_at')::timestamptz
                        else (to_jsonb(old) ->> 'updated_at')::timestamptz end;
      if new_stamp < old_stamp then
        return null; -- an older write arriving late: keep what is stored
      end if;
    end if;
    new.synced_at := old.synced_at;
    if new is not distinct from old then
      return null; -- nothing changed: do not wake other devices
    end if;
  end if;
  new.synced_at := clock_timestamp();
  return new;
end;
$$;
revoke execute on function public.sync_stamp() from public, anon, authenticated;

do $$
declare
  t text;
begin
  foreach t in array array['progress', 'bookmarks', 'notes', 'flashcard_reviews', 'quiz_attempts', 'study_days']
  loop
    execute format('drop trigger if exists %1$s_sync_stamp on public.%1$I', t);
    execute format('create trigger %1$s_sync_stamp before insert or update on public.%1$I for each row execute function public.sync_stamp()', t);
  end loop;
end;
$$;

-- ---------------------------------------------------------------- user_prefs

create table if not exists public.user_prefs (
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  key text not null check (key in ('reader', 'locale')),
  value jsonb not null check (pg_column_size(value) <= 2000),
  updated_at timestamptz not null default now(),
  synced_at timestamptz not null default now(),
  primary key (user_id, key)
);
create index if not exists user_prefs_synced_idx on public.user_prefs (user_id, synced_at);

drop trigger if exists user_prefs_sync_stamp on public.user_prefs;
create trigger user_prefs_sync_stamp before insert or update on public.user_prefs
  for each row execute function public.sync_stamp();

alter table public.user_prefs enable row level security;
drop policy if exists "user_prefs: select own" on public.user_prefs;
drop policy if exists "user_prefs: insert own" on public.user_prefs;
drop policy if exists "user_prefs: update own" on public.user_prefs;
drop policy if exists "user_prefs: delete own" on public.user_prefs;
create policy "user_prefs: select own" on public.user_prefs
  for select to authenticated using ((select auth.uid()) = user_id);
create policy "user_prefs: insert own" on public.user_prefs
  for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "user_prefs: update own" on public.user_prefs
  for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "user_prefs: delete own" on public.user_prefs
  for delete to authenticated using ((select auth.uid()) = user_id);
revoke all on public.user_prefs from anon;
grant select, insert, update, delete on public.user_prefs to authenticated;
