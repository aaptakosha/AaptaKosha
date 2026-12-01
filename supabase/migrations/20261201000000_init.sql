-- AaptaKosha — learner data schema.
-- Every table holds data owned by exactly one auth user and has row-level
-- security enabled with policies that only allow access to that user's rows.
-- Content (texts, questions, cards) is bundled with the apps, not stored here.
-- gen_random_uuid() is built into PostgreSQL 13+, no extension needed.


-- ---------------------------------------------------------------- helpers

create or replace function public.set_updated_at()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  new.updated_at := now();
  return new;
end;
$$;

-- ---------------------------------------------------------------- profiles

create table public.profiles (
  id uuid primary key references auth.users (id) on delete cascade,
  display_name text check (char_length(display_name) <= 80),
  locale text not null default 'hi' check (locale in ('hi', 'en')),
  professional_year smallint check (professional_year between 1 and 4),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create trigger profiles_updated_at before update on public.profiles
  for each row execute function public.set_updated_at();

-- Create a profile row automatically when a user signs up.
-- No email or other personal data is copied: only the user id and locale default.
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (id) values (new.id) on conflict (id) do nothing;
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- ---------------------------------------------------------------- progress

create table public.progress (
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  content_id text not null check (char_length(content_id) <= 200),
  status text not null default 'started' check (status in ('started', 'completed')),
  percent smallint not null default 0 check (percent between 0 and 100),
  last_verse_id text check (char_length(last_verse_id) <= 200),
  updated_at timestamptz not null default now(),
  primary key (user_id, content_id)
);

-- ---------------------------------------------------------------- bookmarks

create table public.bookmarks (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  content_id text not null check (char_length(content_id) <= 200),
  verse_id text check (char_length(verse_id) <= 200),
  label text check (char_length(label) <= 200),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  deleted_at timestamptz
);
create index bookmarks_user_idx on public.bookmarks (user_id, created_at desc);

-- ---------------------------------------------------------------- notes

create table public.notes (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  content_id text not null check (char_length(content_id) <= 200),
  verse_id text check (char_length(verse_id) <= 200),
  body text not null default '' check (char_length(body) <= 20000),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  deleted_at timestamptz
);
create index notes_user_idx on public.notes (user_id, updated_at desc);

-- ---------------------------------------------------------------- flashcards (SM-2 state)

create table public.flashcard_reviews (
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  card_id text not null check (char_length(card_id) <= 200),
  ease numeric(5, 3) not null default 2.5 check (ease >= 1.3),
  interval_days integer not null default 0 check (interval_days >= 0),
  repetitions integer not null default 0 check (repetitions >= 0),
  lapses integer not null default 0 check (lapses >= 0),
  due_at timestamptz not null default now(),
  last_reviewed_at timestamptz,
  updated_at timestamptz not null default now(),
  primary key (user_id, card_id)
);
create index flashcard_reviews_due_idx on public.flashcard_reviews (user_id, due_at);

-- ---------------------------------------------------------------- quiz attempts

create table public.quiz_attempts (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  mode text not null check (mode in ('practice', 'mock')),
  assessment_id text check (char_length(assessment_id) <= 200),
  subject_ids text[] not null default '{}',
  total integer not null check (total >= 0),
  correct integer not null check (correct >= 0 and correct <= total),
  score numeric(8, 2) not null,
  max_score numeric(8, 2) not null check (max_score >= 0),
  duration_seconds integer not null default 0 check (duration_seconds >= 0),
  answers jsonb not null default '{}'::jsonb,
  started_at timestamptz not null,
  completed_at timestamptz not null default now()
);
create index quiz_attempts_user_idx on public.quiz_attempts (user_id, completed_at desc);

-- ---------------------------------------------------------------- study days & streaks

create table public.study_days (
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  day date not null,
  minutes integer not null default 0 check (minutes >= 0),
  activities integer not null default 0 check (activities >= 0),
  updated_at timestamptz not null default now(),
  primary key (user_id, day)
);

-- Cached streak per user, maintained by a trigger on study_days.
create table public.streaks (
  user_id uuid primary key references auth.users (id) on delete cascade,
  current_streak integer not null default 0,
  longest_streak integer not null default 0,
  last_study_day date,
  updated_at timestamptz not null default now()
);

create or replace function public.refresh_streak()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  uid uuid := coalesce(new.user_id, old.user_id);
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
    coalesce(max(len) filter (where end_day >= current_date - 1), 0)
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

create trigger study_days_refresh_streak
  after insert or update or delete on public.study_days
  for each row execute function public.refresh_streak();

-- ---------------------------------------------------------------- row-level security

alter table public.profiles enable row level security;
alter table public.progress enable row level security;
alter table public.bookmarks enable row level security;
alter table public.notes enable row level security;
alter table public.flashcard_reviews enable row level security;
alter table public.quiz_attempts enable row level security;
alter table public.study_days enable row level security;
alter table public.streaks enable row level security;

-- profiles: a user can read and update only their own row (rows are created by the trigger).
create policy "profiles: select own" on public.profiles
  for select to authenticated using ((select auth.uid()) = id);
create policy "profiles: insert own" on public.profiles
  for insert to authenticated with check ((select auth.uid()) = id);
create policy "profiles: update own" on public.profiles
  for update to authenticated using ((select auth.uid()) = id) with check ((select auth.uid()) = id);

-- Generic owner policies for the per-user tables.
do $$
declare
  t text;
begin
  foreach t in array array['progress', 'bookmarks', 'notes', 'flashcard_reviews', 'quiz_attempts', 'study_days']
  loop
    execute format('create policy "%1$s: select own" on public.%1$I for select to authenticated using ((select auth.uid()) = user_id)', t);
    execute format('create policy "%1$s: insert own" on public.%1$I for insert to authenticated with check ((select auth.uid()) = user_id)', t);
    execute format('create policy "%1$s: update own" on public.%1$I for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id)', t);
    execute format('create policy "%1$s: delete own" on public.%1$I for delete to authenticated using ((select auth.uid()) = user_id)', t);
  end loop;
end;
$$;

-- streaks are written only by the trigger (security definer); users can read their own.
create policy "streaks: select own" on public.streaks
  for select to authenticated using ((select auth.uid()) = user_id);

-- Anonymous visitors get no access to learner data at all.
revoke all on public.profiles, public.progress, public.bookmarks, public.notes,
  public.flashcard_reviews, public.quiz_attempts, public.study_days, public.streaks from anon;
grant select, insert, update on public.profiles to authenticated;
grant select, insert, update, delete on public.progress, public.bookmarks, public.notes,
  public.flashcard_reviews, public.quiz_attempts, public.study_days to authenticated;
grant select on public.streaks to authenticated;

-- The trigger functions must not be callable directly through the API.
revoke execute on function public.handle_new_user() from public, anon, authenticated;
revoke execute on function public.refresh_streak() from public, anon, authenticated;
