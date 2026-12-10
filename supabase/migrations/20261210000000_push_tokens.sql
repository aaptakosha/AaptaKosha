-- AaptaKosha — Expo push tokens for the Android app.
--
-- One row per device token. A learner can read, add, change and delete only
-- their own rows (RLS). Rows go with the account (on delete cascade), and the
-- app deletes its token on sign-out.
--
-- A token belongs to a device, not a person: if someone else signs in on the
-- same phone before the old token row was removed (e.g. sign-out offline),
-- public.register_push_token() moves the token to the caller. It runs as
-- security definer only to remove that stale row and never reads other rows.
--
-- Safe to run more than once.

create table if not exists public.push_tokens (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users (id) on delete cascade,
  token text not null unique check (char_length(token) between 10 and 300),
  platform text not null default 'android' check (platform in ('android', 'ios', 'web')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists push_tokens_user_idx on public.push_tokens (user_id);

drop trigger if exists push_tokens_updated_at on public.push_tokens;
create trigger push_tokens_updated_at before update on public.push_tokens
  for each row execute function public.set_updated_at();

alter table public.push_tokens enable row level security;

drop policy if exists "push_tokens: own select" on public.push_tokens;
drop policy if exists "push_tokens: own insert" on public.push_tokens;
drop policy if exists "push_tokens: own update" on public.push_tokens;
drop policy if exists "push_tokens: own delete" on public.push_tokens;
create policy "push_tokens: own select" on public.push_tokens for select to authenticated using (user_id = (select auth.uid()));
create policy "push_tokens: own insert" on public.push_tokens for insert to authenticated with check (user_id = (select auth.uid()));
create policy "push_tokens: own update" on public.push_tokens for update to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "push_tokens: own delete" on public.push_tokens for delete to authenticated using (user_id = (select auth.uid()));

revoke all on public.push_tokens from anon;
grant select, insert, update, delete on public.push_tokens to authenticated;

create or replace function public.register_push_token(p_token text, p_platform text default 'android')
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
  uid uuid := auth.uid();
begin
  if uid is null then
    raise exception 'not signed in' using errcode = '42501';
  end if;
  delete from public.push_tokens where token = p_token and user_id <> uid;
  insert into public.push_tokens as t (user_id, token, platform)
    values (uid, p_token, coalesce(p_platform, 'android'))
    on conflict (token) do update set platform = excluded.platform, updated_at = now();
end;
$$;

revoke all on function public.register_push_token(text, text) from public, anon;
grant execute on function public.register_push_token(text, text) to authenticated;
