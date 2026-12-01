-- Run after `supabase db push` (SQL editor or psql) to confirm RLS is on for every public table.
-- Expect zero rows.
select c.relname as table_without_rls
from pg_class c
join pg_namespace n on n.oid = c.relnamespace
where n.nspname = 'public' and c.relkind = 'r' and not c.relrowsecurity;
