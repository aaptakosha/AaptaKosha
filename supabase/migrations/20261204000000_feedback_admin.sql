-- AaptaKosha — feedback inbox and admin access.
-- Anyone (signed out or signed in) can send feedback; only admins can read it
-- or change its status. Admins are listed by email in public.admins, which is
-- not readable through the API. Safe to run more than once.

-- ---------------------------------------------------------------- feedback

create table if not exists public.feedback (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  user_id uuid null references auth.users (id) on delete set null,
  kind text not null default 'general' check (kind in ('general', 'content_error', 'bug')),
  rating int null check (rating between 1 and 5),
  message text not null check (length(message) between 1 and 2000),
  email text null check (length(email) <= 254),
  page text null check (length(page) <= 500),
  content_ref text null check (length(content_ref) <= 200),
  status text not null default 'new' check (status in ('new', 'seen', 'done'))
);

create index if not exists feedback_created_at_idx on public.feedback (created_at desc);

alter table public.feedback enable row level security;

-- ---------------------------------------------------------------- admins

create table if not exists public.admins (
  email text primary key
);

-- RLS on with no policies: nobody can read or write it through the API.
alter table public.admins enable row level security;
revoke all on public.admins from anon, authenticated;

insert into public.admins (email) values ('aaptakosha@gmail.com') on conflict (email) do nothing;

-- True when the signed-in user's email is in public.admins.
create or replace function public.is_admin()
returns boolean
language sql
stable
security definer
set search_path = public
as $$
  select exists (
    select 1 from public.admins where lower(email) = lower(auth.jwt() ->> 'email')
  );
$$;

revoke execute on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;

-- ---------------------------------------------------------------- policies

drop policy if exists "feedback: anyone can send" on public.feedback;
create policy "feedback: anyone can send" on public.feedback
  for insert to anon, authenticated
  with check (user_id is null or user_id = (select auth.uid()));

drop policy if exists "feedback: admins read" on public.feedback;
create policy "feedback: admins read" on public.feedback
  for select to authenticated using (public.is_admin());

drop policy if exists "feedback: admins update" on public.feedback;
create policy "feedback: admins update" on public.feedback
  for update to authenticated using (public.is_admin()) with check (public.is_admin());

-- Table privileges: senders may only insert; admins may only change the status.
revoke all on public.feedback from anon, authenticated;
grant insert (user_id, kind, rating, message, email, page, content_ref) on public.feedback to anon, authenticated;
grant select on public.feedback to authenticated;
grant update (status) on public.feedback to authenticated;
