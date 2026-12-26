-- Exam countdown (Dec 2026): the learner's exam dates are per-account preferences like the reader
-- settings, so one date set on the website is the same date in the app. The table's key check has
-- to accept the new 'exam' key; everything else about user_prefs (RLS, size limit, sync stamp)
-- stays as it is. Values are small: {"year:2":{"date":"2027-03-20","set_at":"..."}}, one entry
-- per scope, well under the 2000-byte limit.

alter table public.user_prefs drop constraint if exists user_prefs_key_check;
alter table public.user_prefs
  add constraint user_prefs_key_check check (key in ('reader', 'locale', 'year', 'exam'));
