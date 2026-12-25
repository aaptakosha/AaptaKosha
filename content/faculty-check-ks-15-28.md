# Faculty check — Kriya Sharir chapters 15–28

Everything in this file is a claim that the notes make **without a verse or a text behind it**, or a place where the
source is thin, or a number that varies by textbook. Everything not listed here is carried from the repository's own
verse text (the notes' existing bodies and `packages/content/data/samhita/`) with wording unchanged.

**What this file is for:** it is the worklist for the faculty check of these fourteen notes, not a record of what has
been approved — nothing below is signed off until a faculty member ticks it. **Who acts on it:** the Ayurveda faculty
reviewer reads each item against the source named, marks it verify, correct or approve, and every `correct` comes back
to the content owner as one note edit.

Branch: `content/y1-ks2-rich-mcq`. Range: chapters 15–28 of AyUG-KS (Kriya Sharir, second half).
How to use: work down one chapter at a time. Each line is one thing to confirm. Tick `[x]` when you have checked it,
and write `no` beside anything you reject — the note can then be corrected against this file.

**Status key**

| Tag | Meaning |
|---|---|
| `EDITORIAL` | The note's own analysis or arrangement of cited verses. Not from a commentary; needs a scholar's eye, not a source hunt. |
| `THIN LINK` | A teaching the chapter makes where no verse could be found in the repository's sources. The most likely place for an error of substance. |
| `MODERN` | Standard textbook physiology used as a teaching bridge, never as identity. The claim is safe; the **numbers** vary by textbook and edition. |
| `NUMBERING` | A mismatch between the corpus chapter number and the NCISM syllabus topic. Recorded, not forced. |
| `FIGURE` | An original schematic drawn from the note's own text. Not a classical diagram, not a reproduction. |

---

## 0. Range-wide defect at the base commit — one item, whole range

- [ ] **0.1** `DEFECT` — At base commit `e461b76`, **six of the fourteen chapters (15, 16, 17, 26, 27, 28) had note bodies written in Hindi prose**, against the corpus convention of an English body with Devanagari terms. All six were converted to English on this branch; the other eight (18–25) were already English.
  - Detection method, for anyone repeating the audit: count prose lines (non-blockquote, non-heading, non-list, 40+ characters) containing a Hindi copula — `है।`, `हैं।`, `होता है`, `होती है`, `कहा जाता है` — and compare with lines containing `the / is / are / that / which`. **Devanagari character share does not separate the two cases**: an English body heavy with Devanagari terms scores about 72% Devanagari characters, the same as a Hindi body.
  - What to check: that the conversion did not lose or shift a teaching. Chapter 26 is the one to read closely, because its body was rewritten rather than edited.

---

## 15. आत्मा

- [ ] **15.1** `EDITORIAL` — section 7 the आत्मलिङ्ग list is the note's reading of च. शा. १/७०–७४.
- [ ] **15.2** `EDITORIAL` — section 6 the दर्पण उपमान (the mirror simile for करण) is the note's reading of the cited verses.
- [ ] **15.3** `EDITORIAL` — section 8 पञ्चत्व is the note's reading of च. शा. ६/४.
- [ ] **15.4** `EDITORIAL` — The four-fold grouping of आत्मलिङ्ग into प्राणिक, मानसिक, संज्ञानात्मक and भावात्मक is ours; the verses give a list, not these headings.
- [ ] **15.5** `MODERN` — section 9 modern correlation: the comparison with consciousness studies is a bridge only.
- [ ] **15.6** `FIGURE` — All three figures are original schematics.

## 16. निद्रा और स्वप्न

- [ ] **16.1** `EDITORIAL` — section 6 the mapping of चरक's seven निद्रा kinds onto सुश्रुत's three is ours.
- [ ] **16.2** `EDITORIAL` — section 7 the division of the दिवास्वप्न list into "may" and "must not" is ours.
- [ ] **16.3** `EDITORIAL` — section 9 the seven स्वप्न kinds are grouped by the note, following the cited verses.
- [ ] **16.4** `MODERN` — section 10 modern correlation: sleep stages, EEG and the two-process model are textbook material.
- [ ] **16.5** `FIGURE` — All three figures are original schematics.

## 17. रक्त धातु

- [ ] **17.1** `MODERN` — section 4 blood volume, cell counts and Hb ranges are textbook values, not classical ones. Check against the prescribed textbook.
- [ ] **17.2** `MODERN` — section 8 the coagulation factor list and the cascade order.
- [ ] **17.3** `MODERN` — section 9 blood-group rules and compatibility.
- [ ] **17.4** `EDITORIAL` — section 12 the two-view statement that रक्त is आग्नेय or पाञ्चभौतिक follows सुश्रुत as the note records it; the reconciliation is ours.
- [ ] **17.5** `FIGURE` — All three figures are original schematics.

## 18. व्याधिक्षमत्व, बल और ओज

- [ ] **18.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations from the verses, not a commentary.
- [ ] **18.2** `MODERN` — section 4 the classification of immunity, section 7 the five immunoglobulin classes, section 8 hypersensitivity types.
- [ ] **18.3** `EDITORIAL` — section 9–10 the arrangement of व्याधिक्षमत्व, बल and ओज into one scheme, and the three अवस्थाएँ of ओज.
- [ ] **18.4** `NUMBERING` — The syllabus topic is Paper II Topic 10, Term II; the corpus numbers the file chapter 18. The header uses the syllabus mapping.
- [ ] **18.5** `FIGURE` — All three figures are original schematics.

## 19. हृदय और रस संवहन

- [ ] **19.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **19.2** `MODERN` — section 4–6 cardiac muscle, the conducting system, the cardiac cycle and the ECG in lead II.
- [ ] **19.3** `MODERN` — section 7 blood pressure and its control. **The note deliberately gives no hypertension cut-off**, because guidelines differ; confirm that the university's own figure is taught.
- [ ] **19.4** `MODERN` — section 8 capillary exchange (Starling forces).
- [ ] **19.5** `NUMBERING` — The syllabus correspondence sits within Paper II Topic 2, Term I; the corpus numbers the file chapter 19.
- [ ] **19.6** `FIGURE` — All three figures are original schematics.

## 20. मांस धातु

- [ ] **20.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **20.2** `MODERN` — section 4–8 muscle types, sarcomere, neuromuscular junction, excitation-contraction coupling, cross-bridge cycle, force grading, energy systems.
- [ ] **20.3** `MODERN` — Rigor mortis timing is given as a range because it varies with ambient temperature; confirm against forensic teaching rather than quoting it as fixed.
- [ ] **20.4** `NUMBERING` — The syllabus topic is Paper II Topic 4, Term I; the corpus numbers the file chapter 20.
- [ ] **20.5** `FIGURE` — All three figures are original schematics.

## 21. मेद धातु

- [ ] **21.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **21.2** `MODERN` — section 4–6 adipose types, lipogenesis, lipolysis, adipokines.
- [ ] **21.3** `MODERN` — section 7 body-fat percentages and obesity cut-offs are given as **Asian-Indian consensus teaching values**; they vary by method and guideline. Confirm against the prescribed textbook.
- [ ] **21.4** `NUMBERING` — The syllabus correspondence spans Topics 5–6 across Term I and Term II; the corpus numbers the file chapter 21.
- [ ] **21.5** `FIGURE` — All three figures are original schematics.

## 22. शुक्र and आर्तव

- [ ] **22.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **22.2** `MODERN` — section 4–7 spermatogenesis, semen analysis, erectile physiology, ovarian and uterine cycles, fertilisation, lactation.
- [ ] **22.3** `MODERN` — **WHO semen reference limits differ between the fifth and sixth editions**; the note gives both caveats and asks for the prescribed edition. Indian menopause-age teaching also varies.
- [ ] **22.4** `NUMBERING` — The syllabus topic is Paper II Topic 8, Term II; the corpus numbers the file chapter 22.
- [ ] **22.5** `FIGURE` — All three figures are original schematics.

## 23. मूत्र, स्वेद और पुरीष

- [ ] **23.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **23.2** `MODERN` — section 4–7 nephron, filtration, tubular handling, countercurrent mechanism, clearance, normal urine.
- [ ] **23.3** `MODERN` — Laboratory reference ranges (serum creatinine, blood urea, urine protein) vary by laboratory; the note gives teaching ranges only.
- [ ] **23.4** `NUMBERING` — The syllabus correspondence is Term III teaching; the corpus numbers the file chapter 23.
- [ ] **23.5** `FIGURE` — All three figures are original schematics.

## 24. विशेष इन्द्रियाँ, निद्रा और स्वप्न

- [ ] **24.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **24.2** `MODERN` — section 4–7 optics, retina and phototransduction, visual pathway, hearing and equilibrium, taste, smell, cutaneous sensation, sleep stages, dream physiology. **Values marked "to verify" in the text must be checked against the prescribed textbook.**
- [ ] **24.3** `EDITORIAL` — section 8–10 the arrangement of इन्द्रिय पञ्चपञ्चक, मनस्, निद्रा and स्वप्न in one scheme.
- [ ] **24.4** `THIN LINK` — Charaka Sharira and Sushruta Sharira are not in this branch's samhita data; where a Sharira teaching is mentioned it is by reference only, with no verse quoted.
- [ ] **24.5** `NUMBERING` — The file is numbered chapter 24 and its header names Unit 24, while the official correspondence overlaps Topics 13 and 16 of Term III.
- [ ] **24.6** `FIGURE` — All three figures are original schematics.

## 25. वात दोष

- [ ] **25.1** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **25.2** `EDITORIAL` — section 10 the classical-to-modern table is a teaching bridge, not identity.
- [ ] **25.3** `THIN LINK` — चरक संहिता शारीरस्थान and सुश्रुत संहिता शारीरस्थान are not in the branch's samhita data; any Sharira teaching is by reference only.
- [ ] **25.4** `MODERN` — section 11 modern correlation: motor and sensory control, respiration, phonation, circulation, gut motility, sacral autonomic function.
- [ ] **25.5** `NUMBERING` — The note is numbered chapter 25 in the corpus while its syllabus correspondence is Unit 4 of Paper I.
- [ ] **25.6** `FIGURE` — All three figures are original schematics.

## 26. कफ दोष

- [ ] **26.1** `DEFECT` — The body was in Hindi prose at `e461b76` and was rewritten into English this week. Read it against the old body (`git show a6a5eb0:packages/content/data/notes/note.kriya-sharir.26-kapha-dosha.json`) to confirm nothing was lost.
- [ ] **26.2** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations.
- [ ] **26.3** `THIN LINK` — **No separate श्लोक list exists in the repository sources for the प्राकृत कर्म of कफ**; the कर्म are therefore given भेद by भेद instead of quoted from a verse.
- [ ] **26.4** `EDITORIAL` — section 7 the भेद table follows the repository's Dosha Bheda note rearranged.
- [ ] **26.5** `EDITORIAL` — The identity of **क्लोम** is debated in the sources. The note states it as uncertain rather than resolving it; confirm that this is acceptable for teaching.
- [ ] **26.6** `MODERN` — section 12 the classical-to-modern table and the CLINICAL box.
- [ ] **26.7** `FIGURE` — All three figures are original schematics.

## 27. अस्थि धातु

- [ ] **27.1** `THIN LINK` — **No separate परिभाषा verse for अस्थि could be found.** चरक सूत्रस्थान २८ is not in the repository's samhita data, so the chapter defines अस्थि from the chain and the कर्म rather than from a definition verse. This is the item most likely to need a faculty addition.
- [ ] **27.2** `EDITORIAL` — The पदच्छेद, अन्वय and शब्दार्थ of **अ. हृ. सू. ११/११ are wholly new**, because the repository copy of that verse carries only the हिन्दी अनुवाद and the English line. Check this verse's analysis first; it is the only fully derived one in the chapter.
- [ ] **27.3** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ elsewhere are AaptaKosha derivations.
- [ ] **27.4** `EDITORIAL` — section 3–4 श्रेष्ठ कर्म, उपधातु and मल are taken from the repository's Dhatu note sub-sections, not from a verse.
- [ ] **27.5** `EDITORIAL` — section 5–6 the आश्रय material is rearranged from the repository's Ashraya-Ashrayi note; the statement that अस्थि-वात is the one inverted pair is that note's reading, with its cause given as तर्पण at अ. हृ. सू. ११/२७.
- [ ] **27.6** `MODERN` — section 11 the classical-to-modern table and the CLINICAL box; अध्यस्थि against exostosis, सौषिर्य against osteoporotic porosity, सौषिर्य with भ्रम and तिमिर-दर्शन against marrow failure with anaemia.
- [ ] **27.7** `THIN LINK` — Charaka Sharira and Sushruta Sharira are not in the branch's samhita data.
- [ ] **27.8** `FIGURE` — All three figures are original schematics. The ११/२७ citation on the अपवाद figure was checked against the repository verse and carries नैवं (U+0928 U+0948), not एवं.

## 28. मज्जा धातु

- [ ] **28.1** `THIN LINK` — **No separate परिभाषा verse for मज्जा could be found**, and in addition **मज्जा has no principal उपधातु recorded in the sources at all**. The note states the absence rather than inventing one; confirm that the absence is the correct teaching.
- [ ] **28.2** `EDITORIAL` — पदच्छेद, अन्वय and शब्दार्थ throughout are AaptaKosha derivations (the repository copy of each verse carried all its parts here, so only the analysis is ours).
- [ ] **28.3** `EDITORIAL` — section 4 the reading of पूरण as "filling the cavity the frame leaves" is the note's argument from अ. हृ. सू. ११/४ read against ११/१९.
- [ ] **28.4** `EDITORIAL` — section 7 वृद्धि also records **स्नेह and बल की वृद्धि**, which comes from the repository's Dhatu note, not from अ. हृ. सू. ११/११ (that verse gives नेत्राङ्गगौरव only).
- [ ] **28.5** `EDITORIAL` — section 12 the reading of **नेत्र-विट्** as the classical statement that मज्जा's economy reaches the eye, while modern anatomy keeps the eye's oil in the ocular glands. Two objects, one classical word; the note says so rather than collapsing them.
- [ ] **28.6** `MODERN` — section 11–12 the two tables and the CLINICAL box.
- [ ] **28.7** `THIN LINK` — Charaka Sharira and Sushruta Sharira are not in the branch's samhita data.
- [ ] **28.8** `FIGURE` — All three figures are original schematics.

---

## Cross-chapter items

### A. Verse analysis that is ours, not a commentary's

- [ ] **A.1** पदच्छेद, अन्वय and शब्दार्थ lines appear in chapters **18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28** (and in 15–17 as recorded in their own Sources). All are AaptaKosha editorial derivations from the verses themselves. The one to check first is 27's अ. हृ. सू. ११/११ (item 27.2), which is wholly derived.

### B. Thin links — a teaching with no verse behind it

- [ ] **B.1** 26 — no श्लोक list for the प्राकृत कर्म of कफ (item 26.3).
- [ ] **B.2** 27 — no परिभाषा verse for अस्थि (item 27.1).
- [ ] **B.3** 28 — no परिभाषा verse for मज्जा, and no principal उपधातु for मज्जा (item 28.1).
- [ ] **B.4** 24, 25, 27, 28 — Charaka Sharira and Sushruta Sharira absent from the branch's samhita data; those teachings are by reference only.

### C. Modern material whose numbers vary — check against the prescribed textbook

- [ ] **C.1** 17 — blood volume, counts, Hb ranges, coagulation factors, blood groups.
- [ ] **C.2** 18 — immunoglobulin classes, hypersensitivity types, immune-cell classification.
- [ ] **C.3** 19 — ECG, pressure regulation; **no hypertension cut-off is given on purpose**.
- [ ] **C.4** 20 — rigor mortis timing given as a range.
- [ ] **C.5** 21 — body-fat percentages and obesity cut-offs (Asian-Indian consensus values).
- [ ] **C.6** 22 — WHO semen limits (fifth against sixth edition); Indian menopause age.
- [ ] **C.7** 23 — serum creatinine, blood urea, urine protein ranges.
- [ ] **C.8** 24 — optics, retina, hearing, taste, smell, sleep stages; values flagged in the text as to-verify.
- [ ] **C.9** 25 — motor and sensory control, respiration, phonation, gut motility, sacral autonomic function.
- [ ] **C.10** 26, 27, 28 — the classical-to-modern tables and CLINICAL boxes, all labelled as teaching bridges.

### D. NCISM numbering mismatches — recorded in each chapter's Sources, not forced

| Chapter | Corpus number | Syllabus correspondence |
|---|---|---|
| 15 | 15 | Paper II Unit 15, Term III |
| 16 | 16 | Paper II Unit 16, Term III |
| 17 | 17 | Paper II Unit 3, Term I |
| 18 | 18 | Paper II Topic 10, Term II |
| 19 | 19 | within Paper II Topic 2, Term I |
| 20 | 20 | Paper II Topic 4, Term I |
| 21 | 21 | Paper II Topics 5–6, Term I–II |
| 22 | 22 | Paper II Topic 8, Term II |
| 23 | 23 | Term III teaching (Unit 9 मल-विसर्जन) |
| 24 | 24 | overlaps Topics 13 and 16, Term III |
| 25 | 25 | Unit 4, Paper I |
| 26 | 26 | Paper I Part-A Unit 6, Term II |
| 27 | 27 | Paper II Part-A Unit 6, Term 2 |
| 28 | 28 | Paper II Part-A Unit 7, Term 2 |

- [ ] **D.1** Confirm which numbering the site should display — the corpus chapter or the syllabus topic. The notes currently use the syllabus mapping in the header and record the difference in Sources.

### E. Figures

- [ ] **E.1** Every figure in 15–28 is an original schematic drawn from the note's own text: teaching aids, not classical diagrams, and not reproductions of any published artwork.

---

## Sign-off

- [ ] Chapters 15–28 read against this list.
- [ ] Items rejected by faculty recorded, with the note path and section, so the correction can be made in one pass.
- [ ] Thin links (section B) either sourced or accepted as teaching material with the gap stated in the note.

*Compiled from each chapter's own Sources section. Where this file and a chapter's Sources disagree, the chapter is the record of what the note claims and this file is the list to check it against.*
