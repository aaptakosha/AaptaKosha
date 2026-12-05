-- AaptaKosha — self-service account deletion (Google Play requirement).
--
-- public.delete_my_account() lets a signed-in learner delete their own account
-- from the app or website, without any service-role key in a client. It runs
-- as the function owner (security definer) but only ever touches the rows of
-- the caller, auth.uid().
--
-- What happens:
--   * Deleted: profile, progress, bookmarks, notes, flashcard reviews, quiz
--     attempts, study days, streaks, an admins entry for the caller's email,
--     and the auth.users row (Supabase cascades sessions, identities and
--     refresh tokens from it).
--   * Feedback is anonymised, not deleted: user_id and the optional reply
--     email are set to null so the message can no longer be linked to the
--     person, while content-error reports stay useful for fixing the texts.
--     (The feedback.user_id foreign key is already "on delete set null".)
--
-- Safe to run more than once.

create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = public, auth
as $$
declare
  uid uuid := auth.uid();
  uemail text := auth.jwt() ->> 'email';
begin
  if uid is null then
    raise exception 'not signed in' using errcode = '42501';
  end if;

  update public.feedback set user_id = null, email = null where user_id = uid;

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

revoke execute on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
