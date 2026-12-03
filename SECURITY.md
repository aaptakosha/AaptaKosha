# Security

## Reporting a vulnerability

Please do not open a public issue. Report it privately through GitHub's
**Security → Report a vulnerability** on this repository, or email
aaptakosha@gmail.com. Include steps to reproduce and the impact. We aim to reply
within a few days.

## How the project handles secrets

- No secrets are committed. Only `*.env.example` files (with empty values) are
  tracked; `.env`, `.env.*`, keystores, service-account JSON and keys are git-ignored.
- The apps only ever use the Supabase project URL and the **anon / publishable**
  key, which are public by design. The `service_role` key, database password and
  any `DATABASE_URL` must never be placed in the apps, in Vercel/EAS public
  variables, or in this repository.
- Production values live in Vercel and EAS environment settings.

## Data access

Every learner table in `supabase/migrations` has **row-level security** enabled,
with policies that limit each row to its owner (`auth.uid()`). `pnpm db:test`
applies the migrations to an in-memory Postgres and checks that one learner cannot
read or write another's data; it runs in CI.
