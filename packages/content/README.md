# @aaptakosha/content

All study content in one consistent JSON schema (v1, defined with zod in
`packages/core/src/schema.ts`) and **one registry**: `data/registry.json`.
Every entry has a `content_id`, a `kind` and a `path`.

| kind | folder | what |
|---|---|---|
| `samhita_chapter` | `data/samhita/<text>/` | Charaka, Sushruta, Ashtanga Hridaya, Madhava Nidana, Sharangadhara chapters. Verses keep the reading order **श्लोक → हिन्दी अनुवाद → व्याख्या → टीका**. |
| `curriculum` | `data/curriculum/` | NCISM BAMS structure, years 1–3 (year 1 linked to study material). |
| `curriculum_chapter` | `data/curriculum/chapters/` | AyUG-SA1 Ashtanga Hridaya Sutrasthana 1–15 student study layers (English). |
| `assessment` | `data/assessments/` | MCQs with a single correct option, optional explanation and `refs` to verses. |
| `flashcard_deck` | `data/flashcards/` | Question/answer cards (Kriya Sharir, Sharangadhara study prompts). |
| `study_note` | `data/notes/` | Markdown notes (Padartha Vijnanam, Sanskrit, Kriya Sharir…) kept byte-for-byte in `body_md`. |
| `study_module` | `data/modules/` | Structured Kriya Sharir chapter (tables, quick revision, exam zone). |
| `dravya_set` | `data/dravya/` | 65 dravya cards (paryaya, rasa-panchaka, dosha karma, gana, indications, dose, kalpa) compiled from API Part I + Bhavaprakasha Nighantu — `review_status: needs_expert_review`. |
| `daily_shloka_set` | `data/daily/` | Rotation used for "shloka of the day". |

`redirects.json` (package root, outside `data/` because it is not content) records the ids that were
renamed after their pages had been published. `apps/web/next.config.ts` turns each pair into permanent
redirects for every route shape that served the old id, so a rename never breaks a shared link. Add a pair
when an id is renamed; never remove one. A pair may point at an id that was renamed again later: the config
follows the chain and redirects straight to the id that is live now, in one hop. If a correction gives an id
back a name it held before, replace that pair instead of keeping it, because the old name is the live page
again and a redirect for it would point at itself.

`data/provenance/` keeps legacy fields that are not shown in the apps (quality
gates, source reconciliation, alternate transcriptions) so nothing from the old
repository was lost. It is not bundled into the apps.

## Rules

- Sanskrit and Hindi text is preserved exactly. The migration's preservation
  check confirmed every Devanagari string from the legacy `content/` folder
  appears verbatim in `data/` (only literal `\n` escapes were turned into newlines).
- Suspected web-scrape text inside a Sanskrit field is kept but flagged with
  `quality_flags: ["scrape_artifact_suspected"]` for an editor to fix.
- Classical formulations are for academic study only, not self-treatment advice
  (`academic_only: true` on Sharangadhara chapters; the apps show a notice).

## Commands

```bash
pnpm content:validate   # schema + registry + cross-reference checks (CI)
pnpm content:generate   # regenerate src/generated/loaders.ts after editing registry.json
python3 packages/content/scripts/migrate_legacy.py /path/to/old-repo   # re-run the one-off migration
```
