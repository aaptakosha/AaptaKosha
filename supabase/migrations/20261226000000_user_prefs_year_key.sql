-- The reader's professional year (1st / 2nd / 3rd BAMS) is a synced preference like the UI language:
-- chosen once in the app's first-run picker and kept on the account, so no device asks again.
-- core/userdata.ts PREF_KEYS and this check must list the same keys.
--
-- The original constraint is the auto-named user_prefs_key_check; drop any check on the table that
-- mentions the key column, so this migration works whether or not that name is the one in place.
do $$
declare c record;
begin
  for c in
    select conname
    from pg_constraint
    where conrelid = 'public.user_prefs'::regclass
      and contype = 'c'
      and pg_get_constraintdef(oid) ilike '%key%'
  loop
    execute format('alter table public.user_prefs drop constraint %I', c.conname);
  end loop;
end $$;

alter table public.user_prefs
  add constraint user_prefs_key_check check (key in ('reader', 'locale', 'year'));
