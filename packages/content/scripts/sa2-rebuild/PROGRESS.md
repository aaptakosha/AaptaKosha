# SA2 rebuild — progress ledger

Branch `content/sa2-pilot-standard`, cut from main `0ed444e`. Nothing pushed, nothing merged.

## The pipeline (per chapter, in this order)

1. `parts/<nid>/00-head.json` — ids, heading, scope, credit, set title, figure spec, `node_id`.
2. `parts/<nid>/note/NN.json` — lists of sections (`h`, `label`, `blocks`), in reading order.
3. `parts/<nid>/set/NN.json` — MCQ lists (`q`, `en`, `options[4]`, `key`, `why`, `refs`) and one
   `{laq:[], saq:[]}` file.
4. `python3 packages/content/scripts/sa2-rebuild/build_set.py <nid>` — writes the assessment set.
5. `python3 packages/content/scripts/sa2-rebuild/figs.py <nid>` — writes the SVG + PNG twin.
6. `python3 packages/content/scripts/sa2-rebuild/build.py <nid>` — writes the note; fails if any
   quoted verse line, पदच्छेद or अन्वय is not in the saved samhita text.
7. `python3 packages/content/scripts/sa2-rebuild/register.py <nid>` — registry + curriculum content_ids.
8. `python3 packages/content/scripts/sa2-rebuild/note_exams.py <nid>` — generated counts.
9. `tsx packages/content/scripts/generate-loaders.ts` and `generate-chapter-links.ts`.
10. `python3 packages/content/scripts/sa2-rebuild/check.py` — independent audit: re-reads each note and
    re-checks every quoted verse line against the saved text, plus badges, figure files and the last line.
11. Commit `content(sa2): rebuild topic N <name> to the pilot standard, with its own set`.

Two traps already hit, worth remembering: the note must contain its `image` block or build.py refuses
(it wants exactly one figure), and the MCQ checker fails a set when the key is the single longest option
in more than 40% of items or when one option slot holds more than half the keys.

## Chapter status (54 topics, syllabus order)

| # | node | code | note id | status |
|---|---|---|---|---|
| 1 | y2-sa2-1 | Cha.Su.13 | note.sa2.su13-sneha-adhyaya | done — 8.4k words, 22 shlokas, new set, figure |
| 2 | y2-sa2-2 | Cha.Su.14 | note.sa2.su14-sveda-adhyaya | done — 9.8k words, 17 shlokas, set rebuilt, figure |
| 3 | y2-sa2-3 | Cha.Su.15 | note.sa2.su15-upakalpaniya-adhyaya | done — 11.4k words, 10 shlokas, set rebuilt, figure |
| 4 | y2-sa2-4 | Cha.Su.16 | note.sa2.su16-chikitsaprabhritiya-adhyaya | done — 8.1k words, 12 shlokas, set rebuilt, figure |
| 5 | y2-sa2-5 | Cha.Su.17 | note.sa2.su17-kiyantahshirasiya-adhyaya | done — 11.1k words, 14 shlokas, set rebuilt, figure |
| 6 | y2-sa2-6 | Cha.Su.18 | note.sa2.su18-trishothiya-adhyaya | done — 10.0k words, 12 shlokas, set rebuilt, figure |
| 7 | y2-sa2-7 | Cha.Su.19 | note.sa2.su19-ashtodariya-adhyaya | done |
| 8 | y2-sa2-8 | Cha.Su.20 | note.sa2.su20-maharoga-adhyaya | done — 13.7k words, 12 shlokas, set rebuilt, figure |
| 9 | y2-sa2-9 | Cha.Su.21 | note.sa2.su21-ashtauninditiya-adhyaya | done — 15.3k words, 19 shlokas, set rebuilt, figure |
| 10 | y2-sa2-10 | Cha.Su.22 | note.sa2.su22-langhanabrimhaniya-adhyaya | done — 9.6k words, 11 shlokas, new set, figure |
| 11 | y2-sa2-11 | Cha.Su.23 | note.sa2.su23-santarpaniya-adhyaya | done — 8.7k words, 6 shlokas, set rebuilt, figure |
| 12 | y2-sa2-12 | Cha.Su.24 | note.sa2.su24-vidhishonitiya-adhyaya | done — 12.4k words, 14 shlokas, set rebuilt, figure |
| 13 | y2-sa2-13 | Cha.Su.25 | note.sa2.su25-yajjahpurushiya-adhyaya | done — 17.8k words, 18 shlokas, set rebuilt, figure |
| 14 | y2-sa2-14 | Cha.Su.26 | note.sa2.su26-atreyabhadrakapyiya-adhyaya | done — 13.2k words, 20 shlokas, set rebuilt, figure |
| 15 | y2-sa2-15 | Cha.Su.27 | note.sa2.su27-annapanavidhi-adhyaya | done — 11.2k words, 16 shlokas, set rebuilt, figure |
| 16 | y2-sa2-16 | Cha.Su.28 | note.sa2.su28-vividhashitapitiya-adhyaya | done — 8.4k words, 9 shlokas, set rebuilt, figure |
| 17 | y2-sa2-17 | Cha.Su.29 | note.sa2.su29-dashapranayataniya-adhyaya | done — 8.5k words, 6 shlokas (verse 1-2 quoted without anvaya, source has none), set rebuilt, figure |
| 18 | y2-sa2-18 | Cha.Su.30 | note.sa2.su30-arthedashamahamuliya-adhyaya | done — 9.4k words, 16 shlokas, set rebuilt, figure |

Sutra Sthana (topics 1-18) complete. Nidana Sthana begins at topic 19 (Cha.Ni.01).
| 19 | y2-sa2-19 | Cha.Ni.01 | note.sa2.ni01-jvara-nidana | done — 10.5k words, 16 shlokas, new set, figure |
| 20 | y2-sa2-20 | Cha.Ni.02 | note.sa2.ni02-raktapitta-nidana | done — 15.1k words, 13 shlokas, set rebuilt, figure |
| 21 | y2-sa2-21 | Cha.Ni.03 | note.sa2.ni03-gulma-nidana | done — 16.3k words, 11 shlokas, set rebuilt (MCQ + SAQ, no LAQ per syllabus), figure |
| 22 | y2-sa2-22 | Cha.Ni.04 | note.sa2.ni04-prameha-nidana | done — 18.0k words, 16 shlokas, set rebuilt, figure |
| 23 | y2-sa2-23 | Cha.Ni.05 | note.sa2.ni05-kushtha-nidana | done — 14.2k words, 9 shlokas, set rebuilt, figure |
| 24 | y2-sa2-24 | Cha.Ni.06 | note.sa2.ni06-shosha-nidana | done — 16.4k words, 11 shlokas, set rebuilt, figure |
| 25 | y2-sa2-25 | Cha.Ni.07 | note.sa2.ni07-unmada-nidana | done — 16.6k words, 14 shlokas, set rebuilt, figure |
| 26 | y2-sa2-26 | Cha.Ni.08 | note.sa2.ni08-apasmara-nidana | done — 13.0k words, 16 shlokas, set rebuilt, figure |

Nidana Sthana (topics 19-26) complete. Vimana Sthana began at topic 27 (Cha.Vi.01 Rasa vimana);
29 (Cha.Vi.03) is the last chapter of this build — the user parked SA2 on 26 Dec 2026 ("leave SA2 for now,
we will do it later"). Branch content/sa2-pilot-standard is left as is at that commit: not pushed, not merged,
no OTA. Resume at topic 30 (Cha.Vi.04) when he asks.

| 27 | y2-sa2-27 | Cha.Vi.01 | note.sa2.vi01-rasa-vimana | done — 13.9k words, 19 shlokas, new per-topic set (shared sa2.charaka-vimana.set-1 kept), figure |
| 28 | y2-sa2-28 | Cha.Vi.02 | note.sa2.vi02-trividha-kukshiya | done — 12.4k words, 8 shlokas, set rebuilt, figure |
| 29 | y2-sa2-29 | Cha.Vi.03 | note.sa2.vi03-janapadodhvamsaniya | done — 18.7k words, 14 shlokas, set rebuilt in place, figure |
| 29–34 | y2-sa2-29…34 | Cha.Vi.03–08 | see curriculum file | pending |
| 27–34 | y2-sa2-27…34 | Cha.Vi.01–08 | see curriculum file | pending (27 needs a new set) |
| 35–42 | y2-sa2-35…42 | Cha.Sha.01–08 | see curriculum file | pending (35 needs a new set) |
| 43–54 | y2-sa2-43…54 | Cha.In.1–12 | see curriculum file | pending (43 needs a new set) |

Set ids: topics 2–9, 11–18, 20–26, 28–34, 36–42, 44–54 rebuild their existing
`sa2.<chapter>.set-1` in place. Topics 1, 10, 19, 27, 35, 43 need a new per-topic set
(topic 1 and 10 done / to do respectively): `sa2.<chapter-slug>.set-1`, published, linked from the
note's `related.assessment` and added to the node's `content_ids`; the chapter-range set stays linked.

## Conventions fixed by the two chapters already built

- Heading: `संहिता अध्ययन-२ · चरक <section> <no>: <title_hi> (<English name>) · NCISM Topic N`.
- Section badges: ` · Must know` / ` · Good to know` on every `## `.
- Shloka box: `> [!SHLOKA] <abbr>/<label> · Must know|Important`, verse lines from the saved text,
  then `**पदच्छेद:**`, `**अन्वय:**`, `**हिन्दी अनुवाद** (AaptaKosha editorial):`, `*English:*`.
- Boxes used: KEY, MEMORY, MISTAKE, CLINICAL. No EXAM box; no MCQ text in the body.
- Last line: the generated `> **Practice:**` pointer to the set.
- `review_status` stays `source_checked` (these notes were already source-checked).
- Set: 4 options, one key, explanation naming what each distractor is, `prompt_en`, LAQ+SAQ with
  answer points; key not the single longest option in more than 40% of items; ≤50% keys per slot.
- Figure: one per chapter, `sa2-<code>-<slug>`, bands/flow/rows layout from the head spec.

## Open items to log

- `charaka.sutra.13` padaccheda for verse 9–11 reads `सौम्यैः` where the verse has the vocative
  `सौम्य`; kept as the saved text has it, to be listed in `packages/content/review/content-review.md`
  with the other doubtful readings at the end of the subject.
