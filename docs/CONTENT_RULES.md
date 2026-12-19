# AaptaKosha Content Rules

These rules apply to **all** AaptaKosha content. New content follows them from 7 Dec 2026. Older content is brought up to them later, chapter by chapter.

**Study-note syntax and the per-note checklist** (boxes, highlights, images, collapsible sections, Must know / Good to know, PYQ lines): see [NOTE_FORMAT.md](NOTE_FORMAT.md).

## 0. Flexibility (owner, 13 Dec 2026)
- Rules serve the chapter, not the other way round. Add, drop, merge or reorder sections, boxes, examples, infographics and exam items according to each chapter's need (e.g. no infographic for a list-only chapter; extra tables for a classification-heavy one).
- Fixed in every chapter: no invented academic content; shloka text from sources, never reworded; Devanagari Sanskrit; dosha colours; honest trust labels; doubtful readings go to the review list.
- Note any deliberate departure in one line at the top of the chapter's source file or commit message.

## 1. Language
- Sanskrit terms in **Devanagari only**. No transliteration (no IAST/Roman).
- Give the meaning in brackets the **first time** a term appears in a chapter, e.g. स्रोतस् (channels). Skip it when the term repeats.
- Explanations and notes are in **English**. Shloka अनुवाद (translation) is in **Hindi**.

## 2. Section order (notes and chapters)
1. **Title**: subject, chapter number, topic. e.g. *Kriya Sharir, Chapter 5: पित्त दोष*
2. **At a glance**: a 4 to 5 line summary of the chapter.
3. **Learning objectives**, matched to the NCISM syllabus.
4. **Sanskrit terms**: term (Devanagari), meaning, where it is used.
5. **Core content**: derivation (निरुक्ति), sites, गुण, functions, types, वृद्धि and क्षय signs.
6. **Infographics**: original diagrams (SVG on web, PNG on mobile).
7. **Modern correlation**: in a labelled 🩺 box, kept separate from the classical text.
8. **Exam practice (separate)**: long and short questions and viva in the note's `exam_md`; MCQs in a linked assessment set. Legacy `body_md` exam sections are dual-read until migrated.
9. **Common mistakes**.

## 3. Shlokas in notes
- Every key point gets its shloka in a 📜 SHLOKA box, with the reference, e.g. अ. हृ. सू. १२/१०.
- Add parallel shlokas from other samhitas when they exist (Charaka, Sushruta, Ashtanga Hridaya, Sharangadhara).
- Verse text is checked against Wikisource and carakasamhitaonline. **Only spacing fixes, never rewording.**
- Doubtful or unverified readings go on the expert review list (`packages/content/review/content-review.md`).

## 4. Colour boxes
| Box | Use |
|---|---|
| 🟨 ==highlight== | must-remember words |
| 📜 **SHLOKA** | verse and reference |
| 🔑 **KEY** | core concept |
| 🧠 **MEMORY** | memory aid |
| ⚠️ **MISTAKE** | common error |
| 📝 **EXAM** | how it gets asked, plus marks weightage |
| 🩺 **CLINICAL** | practical relevance / modern correlation |

**Infographic colours:** वात blue, पित्त red, कफ green.

## 5. Classical samhitas, major and minor (non-negotiable)
Every chapter's shlokas are tagged **important** or **unimportant**. Importance is judged by the NCISM syllabus and past-paper (PYQ) frequency.

**Important shlokas get all of:**
1. **पदच्छेद + अन्वय**: sandhi-split words, then prose order, shown above the Hindi.
2. **शब्दार्थ**: word-by-word meaning; each word is tappable to show its meaning (tap-to-expand fallback).
3. **भावार्थ + विस्तार**: a one-line gist first; the full अनुवाद on tap.
4. **Faithful vs added**: the translator's additions in [square brackets], so the अनुवाद stays true to the text.
5. **Separate 🩺 clinical box**: modern correlation kept out of the translation.
6. **Parallel verses**: links to the same idea in Ashtanga Hridaya, Sushruta, etc.

**Unimportant shlokas get only:** Hindi meaning + Hindi translation of the classical टीका (e.g. चक्रपाणि for Charaka, डल्हण for Sushruta, अरुणदत्त for Ashtanga Hridaya). This covers more content in less time.

## 6. One glossary for the whole app
- Every technical term (दोष, धातु, स्रोतस्…) has **one** Hindi meaning and **one** English gloss, used everywhere.
- Highlighted terms are tappable and show the glossary entry.
- New terms are added to the glossary as each chapter is written.

## 7. Trust and exam signals
- **Status badge on every verse**: Verified source · AI-drafted · Expert-reviewed.
- **PYQ tag** on shlokas asked in exams, e.g. "AIAPGET 2024".
- Own-written text is labelled **AaptaKosha editorial**; Sanskrit only from citable sources.

## 8. Revision mode
A toggle that shows only भावार्थ, highlights and 🔑 KEY boxes, for quick chapter revision.

## 9. Examples
- Add a short, concrete example wherever it makes a concept easier to grasp: after a definition, a गुण or कर्म list, a type/भेद, a वृद्धि-क्षय sign, or a calculation.
- Kinds of example: everyday-life (e.g. रूक्ष गुण — dry skin and cracked lips in winter), dietary (e.g. घृत raises digestion yet calms पित्त), clinical vignette (a 2–3 line patient picture), and exam-style (how a viva question uses it).
- Keep each example to 1–3 lines, label it **Example:** (or put it inside the matching 🔑 KEY / 🩺 CLINICAL box), and never present an example as a classical quote.
- Examples are AaptaKosha editorial; clinical examples stay in the 🩺 CLINICAL box and are marked tentative.

## 10. Build rules (to save effort)
- **One structured format per shloka**: fields for पदच्छेद, अन्वय, शब्दार्थ, भावार्थ, अनुवाद, टीका, tier, reference, status, PYQ tags, parallels. Web and mobile render boxes from this single source.
- **Automatic rule checker in CI**: fails on transliteration in Sanskrit fields, a missing reference, or an important shloka missing any required field.
