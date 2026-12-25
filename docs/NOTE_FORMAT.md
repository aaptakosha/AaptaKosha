# AaptaKosha Note Format (study notes, v2)

How a study note (`kind: "study_note"`, field `body_md`) is written so that web and mobile render it the same way.
The parser is `packages/core/src/markdown.ts`; web renders it in `apps/web/components/markdown.tsx`, mobile in
`apps/mobile/src/components/markdown.tsx`. Content rules (language, shloka sources, review) are in
[CONTENT_RULES.md](CONTENT_RULES.md); this file is the syntax and the checklist for every converted note.

Reference notes in this format: `note.kriya-sharir.02-tridosha` (Chapter 3, त्रिदोष) and
`note.kriya-sharir.03-vata-pitta-kapha-bheda` (Chapter 5, पित्त दोष).

## 1. Syntax

| Write | Shows as |
|---|---|
| `# Title` | Note title (one per note, first line) |
| `## 4. Section title · Must know` | Collapsible section with a **Must know** badge |
| `## 11. Modern correlation · Good to know` | Collapsible section with a **Good to know** badge |
| `### 4.1 Sub-heading` (optional ` · Must know` / ` · Good to know`) | Sub-heading inside the section (with badge) |
| `==must-remember words==` | Yellow highlight. Needs no space just inside the markers, so `a == b` stays plain |
| `**bold**`, `*italic*`, `` `code` `` | As usual |
| `> [!KIND] optional title` + more `> ` lines | Coloured box (below) |
| `> plain quote` | Plain quote (a blockquote whose first line is not `[!KIND]`) |
| `![caption](/notes/img/name.svg)` alone on a line | Infographic with caption |
| GFM tables, `-`/`1.` lists, ```` ``` ```` code blocks (flow charts), `---` | As usual |

### Boxes — `> [!KIND]`

`KIND` is one of `SHLOKA`, `KEY`, `MEMORY`, `MISTAKE`, `EXAM`, `CLINICAL` (case-insensitive). Any other word makes a plain quote.

```
> [!SHLOKA] अ. हृ. सू. १२/२ · Important
> नाभिरामाशयः स्वेदो लसीका रुधिरं रसः।
> दृक्स्पर्शनं च पित्तस्य नाभिरत्र विशेषतः॥
> **पदच्छेद:** नाभिः आमाशयः स्वेदः लसीका रुधिरं रसः । दृक् स्पर्शनं च पित्तस्य नाभिः अत्र विशेषतः ॥
> **अन्वय:** नाभिः … स्पर्शनं च पित्तस्य (स्थानानि); अत्र विशेषतः नाभिः ॥
> **हिन्दी अनुवाद** (AaptaKosha editorial): नाभि, आमाशय, … पित्त के स्थान हैं; इनमें विशेष स्थान नाभि है।
> *English:* पित्त lives in the navel region, the stomach, …
```

- The box title is the reference (Devanagari, e.g. `अ. हृ. सू. १२/१०–१४`, `च. सू. १२/११`, `सु. सू. २१/५`). Add ` · Important` for important shlokas.
- Verse lines come first and are shown in the verse style. Lines that start with a **bold** or *italic* label, or with `(`, are glosses
  and use body text (`isShlokaGlossLine`).
- Verse text is copied from a saved source (see CONTENT_RULES section 3); only spacing may change. An extract marked `…` must be checked against
  the source like a full line, or dropped.

| Box | Use |
|---|---|
| SHLOKA | verse + reference, then पदच्छेद / अन्वय (important ones), हिन्दी अनुवाद, English |
| KEY | the "In one look" summary and core concepts |
| MEMORY | mnemonic / memory aid |
| MISTAKE | common errors (❌ wrong ✔ right) |
| EXAM | how it is asked, MCQ traps, MCQs with answers |
| CLINICAL | modern correlation, always labelled "correlation (not identity)" |

### Infographics

- `![caption](/notes/img/<name>.svg)` on its own line. The SVG lives in `apps/web/public/notes/img/` with a 2x PNG twin `<name>.png`
  (the mobile app loads the PNG). Validation fails if either file is missing or the line uses any other image syntax.
- Build them with `packages/content/scripts/note-images/build.py` (add a function and an entry in `FIGS`, then
  `python3 packages/content/scripts/note-images/build.py <name>`). Open the PNG and check it before committing.
- **Colour rule:** वात blue, पित्त red, कफ green — everywhere. Subtypes of one दोष use shades of that दोष's colour only
  (e.g. the five पित्त types in reds and oranges, never blue/green/purple).
- At most **about 3 infographics per note**.

### Collapsible sections

- Every `## ` heading starts a section. When a note has **3 or more** `## ` sections, web shows each as a `<details>` and mobile as a
  tappable header; the first section ("In one look") — and any section titled "In one look" / "At a glance" — opens by default, the
  rest start closed, and an **Expand all sections** button opens them all. The `# ` title and anything before the first `## ` always show.
- Notes with fewer than 3 sections render flat, exactly as before (all older notes keep working).
- `---` lines between sections are dropped when collapsing; keep using them, they still separate sections in the flat view.

## 2. Section order

From CONTENT_RULES section 2, written as `## ` sections (numbered), each ending with ` · Must know` or ` · Good to know`:

1. `# ` Title — subject, chapter number, topic (e.g. `# क्रियाशारीर — Chapter 5: पित्त दोष`), then the NCISM scope quote, the
   "AaptaKosha editorial … Expert review pending" line, the exam-pattern line and the PYQ line (if any).
2. **In one look** (the "At a glance"): a `> [!KEY]` box of 4–7 lines, a `> [!MEMORY]` mnemonic, and the key shloka.
3. **Learning objectives** matched to the NCISM syllabus.
4. **Key Sanskrit terms** table (term, simple meaning).
5. **Core content** — derivation (निरुक्ति), sites, गुण, functions, types, वृद्धि and क्षय — one `## ` per topic, shlokas in boxes.
6. **Infographics** placed where they explain the text (max ~3).
7. **Modern correlation** in a `> [!CLINICAL]` box, separate from the classical text.
8. **Exam practice (separate from the note body)** — SAQ / LAQ (or "practice only" when NCISM sets none) and viva live in the note's `exam_md` field; MCQs live in a linked assessment set (`related.assessment`). Legacy notes keep exam material in `body_md` until migrated — readers dual-read `exam_md ?? body_md`.
9. **Common mistakes** (`> [!MISTAKE]`).
10. **One-minute revision** — 6–9 numbered lines.
11. **हिन्दी सार** — one Hindi paragraph.
12. **Read in the app** (links by content id) and **References / source basis** (sources and what is editorial).

## 3. Checklist for every converted note

- [ ] Every `## ` heading ends with ` · Must know` or ` · Good to know`.
- [ ] **PYQ:** one `**PYQ:** …` line per topic where a question in the repo's saved AIAPGET data
      (`packages/content/data/assessments/aiapget.*.json`) matches — say the year, the gist and the question id. Never invent one; if
      nothing matches, leave the line out.
- [ ] At least one `> [!MEMORY]` mnemonic line (in "In one look").
- [ ] **हिन्दी अनुवाद** (AaptaKosha editorial) on its own line inside **every** SHLOKA box.
- [ ] **पदच्छेद** and **अन्वय** for the important shlokas (NCISM "recite and explain" verses, PYQ verses, sites/types/गुण verses).
- [ ] Sanskrit terms in Devanagari, glossed in brackets **on first use only**.
- [ ] Every verse line and `…` extract checked against a saved source in `packages/content/scripts/fixes/sources/`; doubtful readings
      and editorial choices logged in `packages/content/review/content-review.md`.
- [ ] **One-minute revision** and **हिन्दी सार** at the end.
- [ ] Max ~3 infographics, colour rule followed, PNG twin present.
- [ ] `pnpm content:validate`, `pnpm test`, `pnpm lint`, `pnpm typecheck`, web build and smoke test pass.
