# AaptaKosha

Site: **https://aaptakosha.in** — the web app, live now. Android app on Google Play.

A study app for BAMS (Ayurveda) students: classical saṃhitā chapters with Sanskrit,
Hindi anuvād and study notes, curriculum maps, flashcards with spaced repetition,
practice questions and mock tests, a dravya reference, a daily śloka, bookmarks,
notes and progress tracking. It works offline; signing in (Supabase) syncs a
learner's data across devices.

## Structure

```
apps/web          Next.js website (deployed on Vercel)
apps/mobile       Expo (React Native) Android app
packages/core     shared logic: types, scheduling, progress, sync (vitest tests)
packages/content  study content (JSON under data/), registry, validator, loaders
supabase/         database migrations (tables + row-level security) and RLS tests
```

pnpm workspace, Node 22 (`.nvmrc`), pnpm 10 (`packageManager` in `package.json`).

## Local development

```bash
corepack enable                 # provides the pinned pnpm
pnpm install --frozen-lockfile
cp apps/web/.env.example apps/web/.env.local   # optional — see below
pnpm dev:web                    # http://localhost:3000
```

Checks (the same ones CI runs):

```bash
pnpm typecheck
pnpm lint
pnpm test                # packages/core unit tests
pnpm db:test             # applies migrations to in-memory Postgres, checks RLS
pnpm content:validate    # schema + id checks over all content
pnpm build:web
```

After adding or renaming content files, run `pnpm content:generate` to refresh the loaders.

## Environment variables

Listed in `.env.example` (root) and `apps/web/.env.example`. All are public, client-side values:

| Variable | Purpose |
|---|---|
| `NEXT_PUBLIC_SUPABASE_URL` | Supabase project URL |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Supabase anon / publishable key (never the service_role key) |
| `NEXT_PUBLIC_GOOGLE_AUTH_DISABLED` | `"true"` to hide "Continue with Google" (shown by default; the Google provider is enabled in Supabase) |
| `EXPO_PUBLIC_SUPABASE_URL`, `EXPO_PUBLIC_SUPABASE_ANON_KEY` | same values for the mobile app |

Without the Supabase variables the site still builds and runs offline-only (no accounts or sync).

## Deploy

**Website (Vercel)**

1. Import `aaptakosha/AaptaKosha` in Vercel and set **Root Directory** to `apps/web`.
   `apps/web/vercel.json` installs from the monorepo root (`pnpm install --frozen-lockfile`)
   and builds with `pnpm --filter @aaptakosha/web build`.
2. Add the `NEXT_PUBLIC_*` variables above under Project → Settings → Environment Variables.

**Android app (Expo / EAS)**

The app lives in `apps/mobile` (Expo SDK 58, expo-router). Tabs: Practice, Curriculum, Me. All study
content is bundled from `packages/content`, so reading, MCQs, flashcards and dravya work offline;
sign-in and sync use Supabase when the two `EXPO_PUBLIC_*` variables are set at build time.

- Android package `com.aaptakosha.app`, URL scheme `aaptakosha` (auth returns to `aaptakosha://auth/callback`).
- `eas.json` profiles: `preview` (installable APK) and `production` (Play-ready AAB, versionCode auto-incremented remotely).
- Local: `cp apps/mobile/.env.example apps/mobile/.env`, fill the two values, then `pnpm dev:mobile`.
  JS bundle check: `pnpm --filter @aaptakosha/mobile export:android`.

First build (from `apps/mobile`, with an Expo account):

```sh
npm i -g eas-cli && eas login
eas init                      # links the project, writes extra.eas.projectId into app.json — commit it
eas env:create --environment production --name EXPO_PUBLIC_SUPABASE_URL --value <url> --visibility plaintext
eas env:create --environment production --name EXPO_PUBLIC_SUPABASE_ANON_KEY --value <publishable key> --visibility plaintext
# (repeat both for --environment preview if you build the APK profile)
eas build --platform android --profile production
```

Upload the first AAB by hand in Play Console (Testing → Closed testing). Later builds can use
`eas submit --platform android --profile production` with a Play service-account JSON saved as
`apps/mobile/play-store-service-account.json` (git-ignored); it uploads to the closed-testing (`alpha`) track as a draft.

**Database (Supabase)**

1. Apply `supabase/migrations/*.sql` to the project, either with the Supabase CLI
   (`supabase link --project-ref <ref>` then `supabase db push`) or by running the SQL in the dashboard's SQL editor.
2. In Authentication → URL Configuration, set the Site URL to the deployed domain and add
   `https://<domain>/auth/callback`, `https://<domain>/auth/reset` and `aaptakosha://auth/callback` (Android app) to the redirect URLs.

## Licence

Code is MIT (see `LICENSE`). The classical texts, translations and commentary in
`packages/content` are **not** covered by the MIT licence — see [`CONTENT_NOTICE.md`](CONTENT_NOTICE.md).
Security reports: see [`SECURITY.md`](SECURITY.md).
