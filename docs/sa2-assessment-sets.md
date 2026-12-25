# SA2 practice sets: topic-level MCQ sets for Samhita Adhyayan-2

Branch: `content/sa2-assessment-sets-20261225`, cut from the public main tip `b1d512a`.
Nothing is pushed; the branch is delivered as a git bundle.

## What this is

Samhita Adhyayan-2 (AyUG-SA2) carries 54 syllabus topics and 54 study notes, but only six
assessment sets, all of them chapter-range sets sitting on a single node each:

| existing set | node | covers |
|---|---|---|
| `sa2.charaka-sutra.set-1` | y2-sa2-1 | Cha.Su.13 |
| `sa2.charaka-sutra.set-2` | y2-sa2-10 | Cha.Su.22 |
| `sa2.charaka-nidana.set-1` | y2-sa2-19 | Cha.Ni.01 |
| `sa2.charaka-vimana.set-1` | y2-sa2-27 | Cha.Vi.01 |
| `sa2.sharirasthana.set-1` | y2-sa2-35 | Cha.Sha.01 |
| `sa2.indriyasthana.set-1` | y2-sa2-43 | Cha.In.1 |

So 48 topics carried a note and no MCQ practice at all. This branch adds one set per topic,
built from that topic's own note.

## House shape

Each set follows the existing SA2 sets and the newer editorial sets
(`rs.*.aiapget.set-*`, Dec 2026):

- `mode: chapter_revision`, `status: draft` (AI-drafted from the note, expert review pending —
  the same status the other Dec 2026 editorial sets carry), `subject_id: AyUG-SA2`,
  `curriculum_refs: ["AyUG-SA2"]`.
- Four options per question, `o1`–`o4`, one keyed answer, `points: 1`.
- `refs` names the topic's note. Every question and every explanation is drawn from that note;
  the explanation cites the chapter and shloka the note gives (for example `च. सू. १४/१३`).
- Every explanation says why the key holds **and** what each distractor actually is, so a
  reader can tell a wrong option from an unmentioned one. Explanations that only restate the
  key are not written here; that is the defect the December audit found in 756 existing MCQs.
- Key position is spread (no more than half the answers in one option slot) and the key is not
  the single longest option, which the content validator checks.

## Sets on this branch

| # | topic node | code | set | questions |
|---|---|---|---|---|
| 1 | y2-sa2-2 | Cha.Su.14 | `sa2.su14-sveda-adhyaya.set-1` | 10 |
| 2 | y2-sa2-3 | Cha.Su.15 | `sa2.su15-upakalpaniya-adhyaya.set-1` | 11 |
| 3 | y2-sa2-4 | Cha.Su.16 | `sa2.su16-chikitsaprabhritiya-adhyaya.set-1` | 11 |
| 4 | y2-sa2-5 | Cha.Su.17 | `sa2.su17-kiyantahshirasiya-adhyaya.set-1` | 11 |
| 5 | y2-sa2-6 | Cha.Su.18 | `sa2.su18-trishothiya-adhyaya.set-1` | 10 |
| 6 | y2-sa2-7 | Cha.Su.19 | `sa2.su19-ashtodariya-adhyaya.set-1` | 10 |
| 7 | y2-sa2-8 | Cha.Su.20 | `sa2.su20-maharoga-adhyaya.set-1` | 10 |
| 8 | y2-sa2-9 | Cha.Su.21 | `sa2.su21-ashtauninditiya-adhyaya.set-1` | 10 |
| 9 | y2-sa2-11 | Cha.Su.23 | `sa2.su23-santarpaniya-adhyaya.set-1` | 10 |
| 10 | y2-sa2-12 | Cha.Su.24 | `sa2.su24-vidhishonitiya-adhyaya.set-1` | 10 |
| 11 | y2-sa2-13 | Cha.Su.25 | `sa2.su25-yajjahpurushiya-adhyaya.set-1` | 10 |
| 12 | y2-sa2-14 | Cha.Su.26 | `sa2.su26-atreyabhadrakapyiya-adhyaya.set-1` | 10 |
| 13 | y2-sa2-15 | Cha.Su.27 | `sa2.su27-annapanavidhi-adhyaya.set-1` | 10 |
| 14 | y2-sa2-16 | Cha.Su.28 | `sa2.su28-vividhashitapitiya-adhyaya.set-1` | 10 |
| 15 | y2-sa2-17 | Cha.Su.29 | `sa2.su29-dashapranayataniya-adhyaya.set-1` | 10 |
| 16 | y2-sa2-18 | Cha.Su.30 | `sa2.su30-arthedashamahamuliya-adhyaya.set-1` | 10 |
| 17 | y2-sa2-20 | Cha.Ni.02 | `sa2.ni02-raktapitta-nidana.set-1` | 10 |
| 18 | y2-sa2-21 | Cha.Ni.03 | `sa2.ni03-gulma-nidana.set-1` | 10 |
| 19 | y2-sa2-22 | Cha.Ni.04 | `sa2.ni04-prameha-nidana.set-1` | 10 |
| 20 | y2-sa2-23 | Cha.Ni.05 | `sa2.ni05-kushtha-nidana.set-1` | 10 |
| 21 | y2-sa2-24 | Cha.Ni.06 | `sa2.ni06-shosha-nidana.set-1` | 10 |
| 22 | y2-sa2-25 | Cha.Ni.07 | `sa2.ni07-unmada-nidana.set-1` | 11 |
| 23 | y2-sa2-26 | Cha.Ni.08 | `sa2.ni08-apasmara-nidana.set-1` | 12 |
| 24 | y2-sa2-28 | Cha.Vi.02 | `sa2.vi02-trividha-kukshiya.set-1` | 12 |
| 25 | y2-sa2-29 | Cha.Vi.03 | `sa2.vi03-janapadodhvamsaniya.set-1` | 11 |
| 26 | y2-sa2-30 | Cha.Vi.04 | `sa2.vi04-trividha-roga-vishesha-vijnaniya.set-1` | 11 |
| 27 | y2-sa2-31 | Cha.Vi.05 | `sa2.vi05-sroto-vimana.set-1` | 12 |
| 28 | y2-sa2-32 | Cha.Vi.06 | `sa2.vi06-roganika-vimana.set-1` | 11 |
| 29 | y2-sa2-33 | Cha.Vi.07 | `sa2.vi07-vyadhita-rupiya.set-1` | 11 |
| 30 | y2-sa2-34 | Cha.Vi.08 | `sa2.vi08-rogabhishagjitiya.set-1` | 12 |
| 31 | y2-sa2-36 | Cha.Sha.02 | `sa2.sha02-atulyagotriya.set-1` | 12 |
| 32 | y2-sa2-37 | Cha.Sha.03 | `sa2.sha03-khuddika-garbhavakranti.set-1` | 11 |
| 33 | y2-sa2-38 | Cha.Sha.04 | `sa2.sha04-mahati-garbhavakranti.set-1` | 11 |
| 34 | y2-sa2-39 | Cha.Sha.05 | `sa2.sha05-purushavichaya.set-1` | 11 |
| 35 | y2-sa2-40 | Cha.Sha.06 | `sa2.sha06-shariravichaya.set-1` | 11 |
| 36 | y2-sa2-41 | Cha.Sha.07 | `sa2.sha07-sharirasankhya.set-1` | 13 |
| 37 | y2-sa2-42 | Cha.Sha.08 | `sa2.sha08-jatisutriya.set-1` | 11 |
| 38 | y2-sa2-44 | Cha.In.2 | `sa2.in02-pushpitaka.set-1` | 10 |
| 39 | y2-sa2-45 | Cha.In.3 | `sa2.in03-parimarshaniya.set-1` | 9 |
| 40 | y2-sa2-46 | Cha.In.4 | `sa2.in04-indriyanika.set-1` | 9 |
| 41 | y2-sa2-47 | Cha.In.5 | `sa2.in05-purvarupiya.set-1` | 10 |
| 42 | y2-sa2-48 | Cha.In.6 | `sa2.in06-katamanishaririya.set-1` | 9 |
| 43 | y2-sa2-49 | Cha.In.7 | `sa2.in07-pannarupiya.set-1` | 10 |
| 44 | y2-sa2-50 | Cha.In.8 | `sa2.in08-avakshirasiya.set-1` | 10 |
| 45 | y2-sa2-51 | Cha.In.9 | `sa2.in09-yasyashyavanimittiya.set-1` | 9 |
| 46 | y2-sa2-52 | Cha.In.10 | `sa2.in10-sadyomaraniya.set-1` | 9 |
| 47 | y2-sa2-53 | Cha.In.11 | `sa2.in11-anujyotiya.set-1` | 9 |
| 48 | y2-sa2-54 | Cha.In.12 | `sa2.in12-gomayachurniya.set-1` | 8 |

Running count: **48 of 48 topics closed**, none remaining. All four Charaka blocks now carry a
topic-level set: Sutra 14-30 (except Su.22, which already had `sa2.charaka-sutra.set-2`), Nidana
02-08, Vimana 02-08, Sharira 02-08 and Indriyasthana 2-12. Together with the six pre-existing
sets, every one of the 54 SA2 topics now has MCQ practice built from its own note.

## Registration

Each set is added to `packages/content/data/registry.json` (kind `assessment`, `subject_ids`
`["AyUG-SA2"]`, `question_count`, `order` continuing the SA2 block from 329) and linked into
its topic node's `content_ids` in `curriculum/curriculum.ncism.bams.y2.json`, the way the six
existing sets are linked. `src/generated/loaders.ts` is regenerated to match.

## Skipped topics

None. A topic is skipped only if its note cannot support a question grounded in its own text;
the reason would be recorded here rather than padding the set. Every one of the 48 notes read
quotes its chapter's shlokas and carries enough distinct facts for eight or more defensible
questions, so no topic was skipped.

## Verification

- `python3 packages/content/scripts/validate.ts` equivalent rules are checked locally per batch;
  the full validator (`pnpm content:validate`) needs the monorepo install, which is not available
  in this sandbox. The local check covers: registry path and `question_count` agreement,
  duplicate ids, answer-position balance, the longest-option rule, unresolved `refs`,
  a non-empty explanation on every MCQ, curriculum links resolving, and `loaders.ts` freshness.
- Every explanation was written from the note named in `refs`; no question uses a fact the note
  does not state.
