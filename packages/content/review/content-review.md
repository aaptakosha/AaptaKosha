


## Two MCQ tiers per chapter — sample: rs.01 शरीरोपक्रमणीय (25 Dec 2026)
AaptaKosha editorial, AI-drafted; expert review pending. First chapter of the two-tier plan: every first-year chapter gets a **UG** set (the existing per-chapter set, cleaned of answer give-aways) and a new **AIAPGET** set (stems that need two facts). Applied by `scripts/fixes/2026-12-25-mcq-two-tier-rs01.py`; the give-away audit is `scripts/mcq-audit.py` (read-only, prints per-set counts).
- **UG tier** `rs.shariropakramaniya.set-1` (32 questions, title now says "UG स्तर"). 15 questions had distractors rewritten (lengthened, made parallel in wording, or given matching glosses) so that the correct option is never the single longest (was 11/32), no question carries a gloss or an absolute cue word (केवल, सभी …) on only one side of the key (was 6 gloss, 2 cue), and keys sit 8/8/8/8 by position (was 9/8/9/6). **No answer key, correct-option text or explanation was changed** — asserted in the script.
- **AIAPGET tier** `rs.shariropakramaniya.aiapget.set-1` (new, 25 questions, `chapter_revision`, draft). Every stem needs two facts (a text fact plus a second fact, a cross-text comparison, or an applied step); keys 7/6/6/6; no length, gloss or cue give-away.
- **Witnesses:** every Sanskrit line quoted in an AIAPGET explanation is asserted verbatim (spacing, dandas and OCR hyphens aside) against `scripts/fixes/sources/sushruta.sharira.sa-wikisource.json` (Su Sha 5) and `charaka.sharira.sa-wikisource.json` (Ch Sha 6, 7). Three sandhi-fused witness readings are quoted in पदच्छेद form in the explanation and asserted in the witness's own form: `सप्तरात्रादुशीर…`, `…वहन्त्यामापगायां…`, `…मप्रकाशे देशे…`.
- **Please check:** the AIAPGET difficulty and the applied framings (q14 शस्त्र-claim, q22 आधुनिक शव-संरक्षण); the six modern-anatomy items (q16–q21) rest on the chapter's own correlation box, which is editorial and not classical; and the rewritten UG distractors (full list in the script).
- **rs.02 परिभाषा शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs02.py`): UG set 24 questions — 8 distractor edits, longest-key 6 → 0, gloss 2 → 0, keys 6/6/6/6. New `rs.paribhasha-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways. Witness quotes: Su Sha 5/6, 5/11–5/17 and Ch Sha 7/15. Shared machinery now lives in `scripts/mcq_tiers.py`.
- **rs.03 गर्भ शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs03.py`): UG set 34 questions — 17 distractor edits, longest-key 10 → 0, gloss 3 → 0, cue 1 → 0, keys 9/9/8/8. New `rs.garbha-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6. Witness quotes: Su Sha 3/3, 3/5, 3/18, 3/30, 5/3 and Ch Sha 4/5, 4/11, 4/20. Two facts that live only in the note's month table (Charaka 4/21–23) are cited without a quoted line, as the note does.
- **rs.04 अस्थि शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs04.py`): UG set 32 questions — 22 distractor edits, longest-key 9 → 0, gloss 4 → 0, cue 5 → 0, keys 8/8/8/8. New `rs.asthi-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6. Witness quotes: Su Sha 5/18, 5/20, 5/21 and Ch Sha 7/6.
- **rs.05 सन्धि शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs05.py`): UG set 24 questions — 9 distractor edits, longest-key 7 → 0, gloss 2 → 0, keys 6/6/6/6. New `rs.sandhi-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6. Witness quotes: Su Sha 5/26–5/28. Added `pad_distractors` to `scripts/mcq_tiers.py` as a text-agnostic last-resort length pass.
- **rs.06 स्नायु शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs06.py`): UG set 26 questions — 12 distractor edits, longest-key 7 → 0, gloss 2 → 0, cue 1 → 0, keys 7/7/6/6. New `rs.snayu-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6. Witness quotes: Su Sha 5/29–5/36.
- **rs.07 पेशी शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs07.py`): UG set 26 questions — 10 distractor edits, longest-key 6 → 0, gloss 2 → 0, cue 1 → 0, keys 7/7/6/6. New `rs.peshi-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways. Witness quotes: Su Sha 5/33–5/37 (पञ्च पेशीशतानि, स्त्रीणां तु विंशतिरधिका, पेशीभिः संवृतान्यत्र). Chapter 7 keeps the classical/modern muscle-count conflict open in q18 as a reasoning item rather than resolving it.
- **rs.08 केश-दन्त-नख शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs08.py`): UG set 26 questions — 13 distractor edits, longest-key 8 → 0, gloss 1 → 0, cue 7 → 0, keys 7/7/6/6. Most cue fixes were stripping a one-sided केवल from distractors. New `rs.kesha-danta-nakha-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways. Witness quotes: Su Sha 3/33, Su Sha 5/11 (हस्तपादगतानां कण्डराणां नखा अग्रप्ररोहाः), Ch Sha 7/6 and 7/14, Ch Sha 7/16. Vimana 8/97–107, Sutra 17/67, Sutra 28/16 and Indriya 1/21–22, 8/8–9 are quoted and asserted against the repo's saved snapshots of those sthanas (`charaka.vimana.08`, `charaka.sutra.17`, `charaka.sutra.28`, `charaka.indriya`), wired in through the script's `extra_witness()` because `mcq_tiers.WITNESS` only carries the sharira-sthana files.
- **rs.10 प्रमाण शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs10.py`): redone from scratch rather than trusting the earlier branch. UG set 30 questions — 12 distractor edits, longest-key 9 → 0, gloss 2 → 0, cue 4 → 0, keys 8/8/7/7. New `rs.pramana-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways. Two facts per stem: the three total-body figures (Ch 84 अङ्गुलि-पर्व, Su 120 अङ्गुल, AH 3½ हस्त) against each other, the regional measurements of both texts kept apart, the अञ्जलि ladder in both directions, and the classical/modern pairs (आयाम = विस्तार vs arm span = height, अञ्जलि vs litres). Witnesses quoted and asserted: Ch Vi 8/117, Ch Sha 7/15, Su Su 35/12–15, AH Sha 3/80–81 and 3/106, all from the saved snapshots via the script's `extra_witness()`. The unit-difference explanation for 84 vs 120 is labelled editorial in the note and in q24 of the AIAPGET set, not attributed to either text.
- **rs.11 कोष्ठ एवं आशय शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs11.py`): redone from scratch as instructed. UG set 28 questions — 16 distractor edits, longest-key 9 → 0, gloss 9 → 0, cue 3 → 0, keys 7/7/7/7. Most gloss fixes were one-sided: the key carried a parenthesis or an English term and the distractors did not (or the reverse), so the gloss itself pointed at the key. New `rs.koshtha-ashaya-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways. Two facts per stem: Charaka's 15 कोष्ठाङ्ग against Sushruta's 7 आशय (+ गर्भाशय as the 8th in women), the आशय order and गर्भाशय's seat between पित्ताशय and पक्वाशय, each organ's उत्पत्ति material kept apart (शोणित / फेन / किट्ट / शोणित-कफ / रक्त-मेद / मांस-असृक्-कफ-मेद), the heart's shape and its waking-sleeping state, and the modern pairs. Witness quotes asserted: Ch Sha 7/10, Su Sha 4/25–32, Su Sha 5/8–9, AH Sha 3/10–12, all from saved snapshots. क्लोम is presented as disputed (pancreas the commonest reading) rather than settled.
- **rs.12 सिरा शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs12.py`): UG set 29 questions — 12 distractor edits, longest-key 10 → 0, gloss 6 → 0, cue 1 → 0, keys 8/7/7/7. New `rs.sira-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways. Two facts per stem: Su 700 सिरा with their garden-channel simile against Ch 7/14's number list; the two roots (Su नाभि, AH 10 मूल सिरा in हृदय) kept apart with their sources; the 40 मूल → 175 each → 700 arithmetic; the four दोष colours and कर्म held against each other; both reasons for सर्ववहा; the अवेध्य 98 = 16 + 32 + 50 with its regional breakdowns; and the modern echoes (hepatic portal system, median cubital venepuncture, umbilical vein, SVC/IVC). Witness quotes asserted: Su Sha 7/3–7/21, Ch Sha 7/14, AH Sha 3/18–20, from saved snapshots.
- **rs.13 धमनी शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs13.py`): UG set 26 questions — 12 distractor edits plus 3 in the last-resort pass, longest-key 9 → 0, gloss 9 → 0, cue 5 → 0, keys 7/7/6/6. New `rs.dhamani-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways. Two facts per stem: Su 24 नाभि-प्रभव धमनी (10 ऊर्ध्वगा / 10 अधोगा / 4 तिर्यग्गा) against Ch 200 with the 10 महामूल from हृदय; the four reasons सिरा-धमनी-स्रोतस् differ and the three reasons they look alike; each group's कर्म (senses-speech-sleep, रस-विवेचन at पित्ताशय, स्वेद out and अभ्यङ्ग in through रोमकूप); the निरुक्ति from √ध्मा; and the modern pairs (aortic arch branches, pulse points, umbilical arteries, transdermal absorption). Witness quotes asserted: Su Sha 9/3–9/7, Ch Sha 7/14, Ch Su 30, AH Sha 3/39–40. Su Sha 9/9–9/10 — the तिर्यग्गा रोमकूप passage and the मृणाल-बिस simile — are asserted against a second saved witness (`scripts/fixes/sources/sushruta.sharira.09-10.vedicsamhita.json`, verses 9.9 and 9.10 only) because the Wikisource snapshot of that chapter is abbreviated after verse 7; the file's own note records why it was saved.
- **Explanations (author's rule, 25 Dec 2026):** every MCQ in the rachana sets now carries a written explanation. 36 items in rs.01–rs.12 and the four combined sets carried only a citation ("द्वे धमनीशते — च. शा. ७/१४।" and the like); all 36 were rewritten to say why the right option is right and which wrong option is nearest and why it fails, with the citation kept at the end (`scripts/fixes/2026-12-25-mcq-explanations-rs.py`). No prompt, option or key was touched. rs.13 onward is written with explanations from the start.
- **rs.14 स्रोतस् शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs14.py`): UG set 32 questions — 13 distractor edits plus 5 in the post pass, longest-key 10 → 0, gloss 4 → 0, cue 3 → 0, keys 8/8/8/8. New `rs.srotas-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways, every item explained. Two facts per stem: Charaka's "as many स्रोतस् as मूर्त भाव" against his own 13-item list, Su's सिराधमनिवर्जित definition against Charaka's use of सिरा/धमनी/नाडी as synonyms, the 13 vs 11-pairs (22) counts with the three dropped and आर्तव added, बहिर्मुख 9/12, and each स्रोतस्'s मूल in both texts kept apart (मेदोवह वृक्क-वपावहन vs कटी-वृक्क, शुक्रवह वृषण-शेफ vs स्तन-वृषण, मूत्रवह वङ्क्षण vs मेढ्र), the four दुष्टि लक्षण and the आकृति. Witness quotes asserted: Ch Vi 5/3–5/25 and Su Sha 9/12–9/13.
- **rs.15 कला शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs15.py`): UG set 26 questions — 11 distractor edits, longest-key 8 → 0, gloss 1 → 0, cue 4 → 0, keys 7/7/6/6. New `rs.kala-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways, every item explained. Two facts per stem: the definition (धात्वाशयान्तरमर्यादा) against Vagbhata's क्लेद-पाक reading; the three coverings (स्नायु, जरायु, श्लेष्मा); the seven names in order and the धातु-क्रम behind that order; each कला's site and simile; वसा vs मेद; उण्डुक's role in मल-विभाजन; ग्रहणी = पित्तधरा with the अर्गला simile and the "अन्न-ग्रहण से नाम" point; and the modern correlates (fascia, endothelium, synovial, colonic mucosa, yellow marrow, genital tract). Witness quotes asserted: Su Sha 4/5–4/21 and AH Sha 3/9–10, 3/50–52.
- **rs.16 इन्द्रिय शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs16.py`): UG set 24 questions — 10 distractor edits, longest-key 7 → 0, gloss 2 → 0, cue 1 → 0, keys 6/6/6/6. New `rs.indriya-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways, every item explained. Two facts per stem: the पञ्चपञ्चक grid (इन्द्रिय, अधिष्ठान, अर्थ, बुद्धि, आत्मा) read across rows and down columns; the five भूत and what each gives to इन्द्रिय, अधिष्ठान and कर्म; इन्द्रियार्थ पाँच against the five भूत; सत्त्व-आत्मा-इन्द्रिय-अर्थ संयोग as the reason for ज्ञान and its three failures; बुद्धि क्षणिक yet निश्चयात्मिका; मन अतीन्द्रिय with its एकत्व/अणुत्व; अधिष्ठान against बुद्धीन्द्रिय (त्वक् … against स्पर्शन …); and the modern correlates (sensory pathways, cortical areas, eye layers, ear parts, taste and smell apparatus) kept labelled editorial, not classical. Witness quotes asserted: Ch Su 8/7–8/12 (पञ्चेन्द्रियाणि, मनःपुरःसराणी, अतीन्द्रियं पुनर्मनः, क्षणिका निश्चयात्मिकाश्च, तेजश्चक्षुषि, यद्यदात्मकमिन्द्रियं) from the saved `charaka.sutra.08` snapshot, and Ch Sha 7/7–7/8 (पञ्च बुद्धीन्द्रियाणि, हृदयं चेतनाधिष्ठानमेकम्). Two notes: the पञ्चपञ्चक verses sit in Charaka **Sutra** 8, not Sharira 8, so the first draft asserted against the wrong chapter and failed loudly, corrected before commit; and the witness snapshot fuses sandhi, so मनःपुरःसराणीन्द्रियाणि is asserted as the snapshot own मनःपुरःसराणी.
- **Reference-or-explanation audit (author's rule, 25 Dec 2026):** every MCQ must carry a reference or an explanation; one is enough, neither is a defect. `scripts/mcq-ref-audit.py` (read-only) classifies each item as explained (>= 40 chars of reasoning), cited (a shorter explanation that still names a source), or neither. All 36 `rs.*` sets pass: 898 items, 898 explained, 0 cited-only, 0 with neither. The audit is run per chapter from rs.16 on and reported with the give-away numbers.
- **rs.17 त्वचा शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs17.py`): UG set 24 questions — 11 distractor edits plus the length pass, longest-key 7 → 0, gloss 6 → 0, cue 4 → 0, keys 6/6/6/6; keys, correct-option texts and explanations untouched (asserted against HEAD). New `rs.twacha-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways, every item explained, reference-or-explanation audit 49/49 explained and 0 with neither. Two facts per stem: सुश्रुत's seven layers against वाग्भट's seven from पक्व रक्त (सन्तानिका उपमा in both); the व्रीहि ladder 1/18 → 2 with each layer's रोगाधिष्ठान; the मांसल-स्थान caveat applied to a surgical decision; चरक's six clinical names against सुश्रुत's anatomical ones, layer by layer (सिध्म-किलास on चरक 3 against सुश्रुत 1 and 4, विद्रधि on चरक 5 against सुश्रुत 7 — a real textual difference left standing, not flattened); the sixth layer's two cutting signs; रोमकूप as a two-way gateway (स्वेद out, रस तर्पण, अभ्यङ्ग-वीर्य in, स्पर्श ग्रहण); and the modern correlates (epidermis avascular, stratum basale melanocytes, papillary against reticular dermis, hypodermis not part of skin proper, 0.5–4 mm thickness) all labelled editorial. Witness quotes asserted: सु. शा. ४/४ (सप्त त्वचो भवन्ति, व्रीहेरष्टादशभागप्रमाणा, पञ्चभागप्रमाणा, व्रीहिद्वयप्रमाणा, मांसलेष्ववकाशेषु), सु. शा. ९/९ (रोमकूपप्रतिबद्धानि, अभ्यङ्ग…वीर्याण्यन्तः, सुखमसुखं वा गृह्णीते), च. शा. ७/४ (षट् त्वचः, त्वग्बाह्या, ताम्यत्यन्ध इव, रूंषिजायन्ते, त्वलजीविद्रधि) and अ. हृ. शा. ३/८–९ (क्षीरात् संतानिका इव). Self-caught: the first run left the generic length-pass clause on twelve distractors, which would itself have become a cue (learn the ending, spot the wrong option); each of the twelve was replaced with a question-specific clause and the audit re-run to 0/0/0.
- **rs.18 मर्म शारीर** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-two-tier-rs18.py`): UG set 40 questions — 15 distractor edits plus the length pass, longest-key 12 → 0, gloss 3 → 0, cue 1 → 0, keys 10/10/10/10; keys, correct-option texts and explanations untouched (asserted against HEAD). New `rs.marma-sharira.aiapget.set-1`, 25 questions, keys 7/6/6/6, no give-aways, every item explained, reference-or-explanation audit 65/65 explained and 0 with neither. Two facts per stem: the definition read across सुश्रुत (five components) and वाग्भट (six, धमनी added, plus विषम स्पन्दन-पीड़ा); १०७ in all three texts; the रचना numbers and their sum; वाग्भट's sixth वर्ग धमनी मर्म; the क्षेत्र arithmetic ४४ + १२ + १४ + ३७ with एतेनेतरसक्थि बाहू च व्याख्यातौ; वाग्भट's कोष्ठ ३ / उरः ९ against सुश्रुत's उदर-उरः १२; the परिणाम counts १९/३३/३/४४/८ with each list; the भूत basis of each वर्ग; the time-to-death rules; the अन्ते-विद्ध rule; the प्रमाण ladder २९/१६/४/४/५४; शल्य-विषयार्ध; सोम-मारुत-तेज with रज-सत्त्व-तम; चरक's दस प्राणायतन with the first six मर्म-संज्ञक; and the स्थान-लक्षण pairs (क्षिप्र-तलहृदय, विटप-कक्षधर, स्तनमूल-स्तनरोहित, बस्ति with its अश्मरी-व्रण exception, नीला, हृदय, शङ्ख with the pterion correlation labelled editorial). Witness quotes asserted: सु. शा. ६ (मांससिरास्नाय्वस्थिसन्धिसन्निपाताः, सप्तोत्तरं मर्मशतम्, अष्टावस्थिमर्माणि, विंशतिः सन्धिमर्माणि, शल्यमुखावरुद्धो, सप्तरात्राभ्यन्तरान्मारयन्ति, मर्मसदनं परिवर्जनीयम्, मर्माणि शल्यविषयार्धमुदाहरन्ति, सोममारुततेजांसि, स्वपाणितलकुञ्चितसंमितानि), च. शा. ७/९ (दश प्राणायतनानि, षट् पूर्वाणि मर्मसङ्ख्यातानि) and अ. हृ. शा. ४ (सप्तोत्तरं मर्मशतं, त्रीणि कोष्ठे नवोरसि, विषमं स्पन्दनं यत्र, धमनीसिरासंधिसमागमः, गुदापस्तम्भविधुरशृङ्गाटानि, सप्तत्रिंशत्सिराश्रयाः) — the AH Sharira 4 snapshot was already in the sources directory, so no fetch was needed. Two things left open rather than settled, both marked † in the note: आणि is counted in the वैकल्यकर ४४ though the verse does not name it, and the प्रमाण of स्तनमूल and of the गले १२ depends on how two compounds are split. Self-caught: the first pass left one padding clause repeated on 14 distractors, which would have become a tell; each now carries its own clause and the audit was re-run to 0/0/0.
- **rs.rachana-sharir.set-1..4 (combined revision sets)** (25 Dec 2026, `scripts/fixes/2026-12-25-mcq-giveaways-rachana-combined.py`): the four cross-chapter revision sets (10 questions each, 40 items) went through the same give-away pass as the chapter sets — 3 distractor edits per set, longest-key 10 → 0 across the four, gloss 3 → 0, cue 0 → 0; keys, correct-option texts and explanations untouched (asserted against HEAD). These sets stay single-tier revision sets: no AIAPGET tier was added to them. Reference-or-explanation audit: 40/40 covered, 0 with neither. 12 items (5 in set-1, 3 in set-2, 1 in set-3, 3 in set-4) carry the full two-part explanation written in the 25 Dec explanation pass; the other 28 carry the cited Sanskrit line with its reference, which the author's 25 Dec rule allows ("a reference or an explanation — one is enough"). If the combined sets are later wanted at the same two-part bar as the chapter AIAPGET items, the 28 are the list to raise.
- **Subject-wide audit before this change:** 158 longest-key instances across the 21 `rs.*` sets (64 gloss, 45 cue asymmetries). rs.01 now reads 0/0/0; the other 20 sets are untouched and await the same pass.

## Audit fixes — 11 Dec 2026 (MCQ option lengths, verse integrity, dravya)
AaptaKosha editorial, AI-drafted; expert review pending.
- **MCQ length giveaway:** in 308 of 645 written practice MCQs the correct answer was the single longest option. 151 distractors in 31 sets were lengthened or given a fuller wording (`scripts/fixes/2026-12-11-mcq-distractor-lengths.py` lists every change). **No answer key, correct-option text or explanation was changed**, and every rewritten distractor stays clearly wrong for its question. Now 157/645 (24%, chance level); no set is above 30%. `pnpm content:validate` now fails any written set where the correct option is the single longest in more than 40% of questions (official AIAPGET papers are exempt — their wording is NTA's). Please check the new distractors when reviewing these sets; questions where a safe longer distractor was not obvious were left as they were.
- **Verse integrity** (`scripts/fixes/2026-12-11-integrity-fixes.py`):
  - Ch Su 11: verses put in reading order (prose passage, then the ab/cd halves of the same number) and units regrouped by verse number; 11/6 SARIT quote marks (`` ` ``, `ऽ`) shown as ‘ ’. No Sanskrit changed.
  - AH Su 4: opening prose relabelled intro-01/02 (they collided with verses 1–2); colophon relabelled (was "39"; Wikisource ends at 36, there are no verses 37–38).
  - Sharangadhara Madhyama 6 v9, v13, v66, Madhyama 9 v141, Purva 7 v111: the online witness prints the previous verse again before these; the repeat is no longer shown (each verse keeps only its own text, already in the repo).
  - Ch Su 3/20: Urdu `ے` → Devanagari `े` (वाते). Sh Madhyama 6/148 `व्यिआ!घ्री` → `व्याघ्री` (the drug named in the same verse's heading). Curriculum AH Su 6 Cyrillic `а` in "Tila".
  - **Left as is, flagged for print collation:** OCR junk with no saved witness to correct from — Sh Madhyama 6/65–66 (`इ!`, `हितमि!`), Madhyama 12/71 (`लोकनाथेऽस्तुऐ!`). Please supply the printed reading.
  - **Not defects (checked against saved witnesses):** Ch Su 1/83 line 2 = 1/81 line 2 is in the carakasamhitaonline text itself (83 re-lists the vamana/asthapana subset); BP Ni 1/107 line 2 = 1/103 line 2 is in both Wikisource and GRETIL (द्वीपान्तर वचा shares the वचा properties). Kept.
  - Not done here: the 23 Charaka anuvads that summarise rather than translate (15 in Su 4) need rewriting by a translator; Sh Purva 1 `h1` and Purva 3 `s1` keep their empty labels (an unnumbered heading and a supplementary line).
- **Dravya:** see `dravya-dg97-conflicts.md` (gudmar merged into meshshrungi; kokum/palandu left empty, "Coming soon"; 26 conflicts still open).


## Dravya cards — merged with the author's Dravyaguna 97 project (Dec 9 2026)
140 cards (was 65), all still `needs_expert_review`. Source for the additions: the author's own earlier
project **Dravyaguna 97** (https://github.com/aanandkumar799/Dravyaguna-97, site
https://aanandkumar799.github.io/Dravyaguna-97/; author confirmed it is theirs and free to reuse). Applied by
`scripts/fixes/2026-12-dravya-dg97-merge.py`; every touched card has `provenance` including
`author_dravyaguna97` and the dossier says "From the author's earlier Dravyaguna project".
- 62 existing cards matched (9 by spelling alias, e.g. bibhitaki = vibhitaki); existing API/Bhavaprakasha
  values were kept on every field they had. Dravyaguna 97 only filled gaps (IAST name, prabhava, identification,
  exam/viva points, constituents, nighantu verse, photos); lists the card already had (paryaya, kalpa) were not merged because the two sources spell the same names differently.
- 75 dravyas added (41 NCISM-97 drugs the set lacked, incl. Bala; 34 marked `supplementary`, i.e. non-syllabus
  reference drugs the earlier project kept apart). shyonaka, patala and danti remain API-only.
- Rasa/guna/virya/vipaka/useful part were mapped from romanised terms to Devanagari with a closed vocabulary;
  karma, indications, formulations and some paryaya of added cards stay romanised as in the source (no machine
  transliteration). Charaka/Sushruta gana is missing for nearly all added cards ("Coming soon").
- Dosha effect kept only where stated plainly (pacified/aggravated); hedged wording dropped.
- Not imported: the earlier project's clinical sections (doctor quick reference, precautions, contraindications,
  drug interactions) — AaptaKosha is for classical study only.
- **26 disagreements** between the two sources on rasa/virya/vipaka are listed in
  `review/dravya-dg97-conflicts.md` (card value kept) — e.g. Bilva virya/vipaka, Katuki virya, Kapikacchu virya,
  Shankhapushpi and Kumari vipaka. Faculty check needed.
- Nighantu verses (58 cards) are shown with the earlier project's reference and a "verse text and numbering still
  need checking" note; none is marked verified.
- Photos: 255 photos for 95 dravyas, taken only from the earlier project's image registry entries marked
  `verified-local` with an explicit licence (CC0, public domain, CC BY / CC BY-SA with a version) and a named
  author; unversioned "CC BY"/"CC BY-SA" entries were skipped. Each photo shows author, licence (linked) and
  source page. Resized WebP copies in `apps/web/public/img/dravya/`. Species/part identification was the
  earlier project's check; a faculty glance at a few is still worthwhile.

## Dravya cards — `dravya/dravya.starter.json` (expanded Dec 2026)
65 cards (was 12), all `needs_expert_review`. AaptaKosha editorial compilation:
- Rasa, guna, virya, vipaka, karma, therapeutic uses (amayika prayoga), important
  formulations (kalpa) and dose (matra) follow the API Part I monograph named in
  each card's `source` (Vols I–VI, read from the archive.org text of the API;
  the OCR'd text was hand-checked card by card). Kalpa and prayoga lists are
  shortened selections of the API lists, in API spelling.
- Paryaya: API Sanskrit synonyms where legible, otherwise Bhavaprakasha Nighantu;
  written in Devanagari by AaptaKosha.
- Charaka gana: matched against the Charaka Sutra 4 text in this repo (50
  mahakashaya); Sushruta gana: eponymous ganas, panchamulas, Triphala/Trikatu,
  Haridradi, Brihatyadi, Guduchyadi, Shyamadi, Salasaradi (Su. Su. 38) — from
  memory of the text, please verify. Lists are not exhaustive (e.g. Haritaki is
  also in Charaka Vayahsthapana; the repo text reads अमया in Virechanopaga).
- Dosha karma: summarised from the API karma terms.
- Changed from the old starter set to match API: Guduchi guna लघु (was गुरु, स्निग्ध);
  Ashwagandha rasa तिक्त, कषाय and guna लघु (was +मधुर, +स्निग्ध); Pippali rasa
  adds तिक्त, मधुर; Brahmi/Nimba/Arjuna karma lists replaced by API karma.
- Known conflicts to check: Aragvadha virya (API text उष्ण, Bhavaprakasha शीत —
  card shows both); Daruharidra vipaka not legible in API text (कटु from
  Bhavaprakasha); Kumari card uses fresh-leaf properties from Bhavaprakasha,
  while the API monograph is Kanyasara (dried juice) — dose shows both; the
  10–20 ml fresh-juice dose is a textbook dose, not from API. Rasna is the
  API Pluchea lanceolata monograph (Alpinia galanga is the southern source).
- Not added: Bala (Sida cordifolia) — no legible API monograph in the text used.
- Botanical names are current accepted names; the API's older name is noted in
  `source` where it differs. Families follow APG IV.

## Sharangadhara Madhyama 1, 3, 4, 5 — Hindi anuvad + important-shloka layers (Dec 2026)

AaptaKosha editorial, AI-drafted from the Sanskrit already in the repo (sa.wikisource witness). Please check:
- 17 shlokas tagged ★ important (Ma. 1/1–6, 21–23; 3/1, 2, 9; 4/1; 5/1–4) with पदच्छेद, अन्वय, शब्दार्थ, भावार्थ. Tier chosen from NCISM AyUG-RB weight and common exam questions; please confirm the selection.
- Ma. 1/2 आहतात् — glossed as "लाए गए (ताज़े) द्रव्य से"; some editions read it as "कूटे गए". Confirm against Adhamalla.
- Ma. 1/26 reads ततोद्धृत्य तच्चूर्णं ग्राह्यं — the witness text of v. 25 also looks short (पुटपाकेन विपचेन्मन्दवह्निना lacks a word). Translated as "[रस/चूर्ण]"; check the printed reading.
- Ma. 1/38–42 repeat 1/25–29 in the Wikisource witness (flagged `repeat_of_verses_25_29_in_witness`); decide whether to drop them or keep as a witness duplicate.
- Unimportant shlokas have Hindi meaning only; no classical टीका translation yet (Adhamalla / Kashiram not in the repo).

## AyUG-RB study notes `note.rb.01`–`note.rb.12` + MCQ sets `rb.bhaishajya-kalpana.set-1/2` (Dec 2026)

AaptaKosha editorial, AI-drafted. Every shloka is copied from the Sharangadhara files in this repo; the Hindi अनुवाद of Madhyama 2, 6, 7, 9, 10, 11, 12 and Purva 1 verses quoted in the notes is new and unreviewed. Please check:
- Metric values follow the AFI table (कर्ष 12 g, पल 48 g, कुडव 192 g, प्रस्थ 768 g, आढक 3.072 kg, द्रोण 12.288 kg, तुला 4.8 kg; माष 1 g, रत्ती 125 mg). शाण ≈ 3 g and कोल ≈ 6 g are derived from पू. १/२०–२१, not taken from AFI.
- Ma. 9/3 reads कठिनेऽष्टगुणं and मध्यमे … अष्टगुणं (both ×8); many textbooks teach मध्यम ×8, कठिन ×16. The note follows the witness.
- Note 11: the अष्टसंस्कार table and Note 12: the भस्म परीक्षा table are textbook summaries with no shloka — verses from रसरत्नसमुच्चय / रसतरङ्गिणी are not yet in the app; add them from a citable edition.
- Note 10: the general सन्धान method and सिद्धि लक्षण are textbook summaries, not Sharangadhara verses.
- Modern-correlation boxes mention Rule 161B and Schedule E(1) of the Drugs Rules, 1945 without numbers; a reviewer may add the current figures.

## Sharangadhara Purva 3 and 5 — Sanskrit added from Sanskrit Wikisource (Dec 2026)

Source: https://sa.wikisource.org/wiki/शार्ङ्गधरसंहिता/पूर्वखण्डम् (raw wikitext). Applied by `scripts/fixes/2026-12-sarangadhara-purva-03-05.py`.
- Only spacing fixes: the witness splits the द्र ligature with a space (रसाद्र क्तं → रसाद्रक्तं, इन्द्रि याणि → इन्द्रियाणि). Witness headings moved to `section_hi`; the garbled heading "तिल क्लिओ!मइ! वर्णनम्" is shown as तिलवर्णनम्, and "शिआ!रीरम्" was dropped.
- The witness is much shorter than the printed edition (Purva 3: 26 numbered verses vs. 41 printed; Purva 5: 73 vs. 122). Verse numbers follow the witness. Check against a printed edition (e.g. Dīpikā / BharatKosha) and fill the gaps.
- Purva 3: a stray line यिस्यां प्राणमरुद्वाति सा नाडी जीवसंयुता before v. 13 kept as `purva.03.s1` (flagged); "यिस्यां" looks like a typo for यस्यां.
- Purva 3/13 says सौम्य शकुन is not good for the messenger and प्रदीप्त is; translated literally — check the reading.
- Purva 5: v. 31 is merged into v. 32, and v. 55 has no number in the witness (flagged).
- Purva 3 has Hindi anuvad (AI-drafted) and ★ tier for नाडी verses 1–5; Purva 5 has Sanskrit only — anuvad pending.

## AyUG-DG study notes `note.dg.01`–`note.dg.12` + MCQ sets `dg.fundamentals.set-1/2` (Dec 2026)

AaptaKosha editorial, AI-drafted. Applied by `scripts/fixes/2026-12-dg-notes.py`. Please check:
- **New source: चरक सूत्र २६ (आत्रेयभद्रकाप्यीय)** from Sanskrit Wikisource, `चरकसंहिता/सूत्रस्थानम्` revision 398649, mula only, kept at `scripts/fixes/sources/charaka.sutra.26.sa-wikisource.json`. Verse numbers follow the witness tags (चसं-१,२६.N), which match the usual च. सू. २६/N numbering for the verses quoted. Prose passages (२६/९, ११, ४०, ४३) are quoted as whole sentences and marked "अंश". Cross-check against carakasamhitaonline before adding the chapter as a full samhita file.
- Witness spellings kept as found: २६/६६ अधीवासान् (usual अधिवासात्), २६/७९ विकास्यपि; ४३ मोहयन्ति for कटु अतियोग (printed: मोहयति).
- **चरक सूत्र १ in the app has mismatched Hindi anuvad for vv. ६७–७३ and later** (e.g. 1/68 and 1/72 carry generic text unrelated to the verse). The notes use fresh anuvad; the chapter file itself needs re-translation.
- भावप्रकाश निघण्टु / पूर्वखण्ड is **not on Sanskrit Wikisource** (only मध्यखण्ड ज्वराधिकार) and no public-domain archive.org scan was used, so these are textbook summaries without a shloka: रस-स्कन्ध members (च. वि. ८), सुश्रुत's रस-भूत table and two विपाक, मिश्रक गण members other than दशमूल and पञ्चवल्कल, अष्टवर्ग and अभाव-प्रतिनिधि pairs (Note 12), राज निघण्टु naming bases, and the nighantu dates (Note 11 — approximate; please confirm authors/centuries).
- Note 6: the "कर्म of शीत / उष्ण वीर्य" table and Note 8 समान-/विचित्र-प्रत्यारब्ध are textbook summaries (चक्रपाणि), not quoted.
- Note 10: पञ्चवल्कल follows शा. म. २/१५१ (वेतस as fifth); many textbooks give पारीश — both mentioned.
- Notes link to `/dravya` (new `related.dravya` button on web and mobile study pages); individual cards are named in the text (आमलकी, गुडूची, हरीतकी, आरग्वध, कटुकी, त्रिवृत्, दशमूल drugs).

## Sharangadhara Madhyama 7 (वटक कल्पना) — Hindi anuvad + important-shloka layers (Dec 2026)

AaptaKosha editorial, AI-drafted from the Sanskrit in the repo (sa.wikisource witness); applied by `scripts/fixes/2026-12-sarangadhara-madhyama-07-anuvad.py`. Please check:
- 6 shlokas ★ important (Ma. 7/1–5 वटी परिभाषा, निर्माण, अनुपात, मात्रा; 7/94 भेषज-काल) with पदच्छेद, अन्वय, शब्दार्थ, भावार्थ. Confirm the selection; Chandraprabha (40–49), Yogaraja (56–69) and Kaishora (70–81) could be promoted if exam frequency warrants.
- 7/60 reads विङ्गं — taken as वङ्गं (tin) and flagged `reading_doubtful_see_review`.
- 7/7, 7/10 तेजोह्वा and 7/40 चन्द्रप्रभा (= कर्चूर per commentaries) glossed only where certain; 7/19 विष taken as शुद्ध वत्सनाभ (not stated in the verse).
- 7/81 पुरसेवकः read as "गुग्गुलु-सेवी" (पुर = गुग्गुलु). 7/85 पुटं सप्तपलं read as पुरं (गुग्गुलु) — witness reads पुटं; flag if the printed text differs.
- Headings printed inside verses 56, 70, 82, 84, 95, 101 are shown as [शीर्षक: …] in the anuvad.

## Sharangadhara Madhyama 2 (क्वाथादि कल्पना) — Hindi anuvad + important-shloka layers (Dec 2026)

AaptaKosha editorial, AI-drafted from the Sanskrit in the repo (sa.wikisource witness); applied by `scripts/fixes/2026-12-sarangadhara-madhyama-02-anuvad.py`. Please check:
- 10 shlokas ★ important (Ma. 2/1–7 क्वाथ विधि, पर्याय, काल, सिता-मधु, प्रक्षेप, पात्र; 2/152 प्रमथ्या, 2/154 यवागू, 2/156 यूष) with पदच्छेद, अन्वय, शब्दार्थ, भावार्थ. Dashamula (30–31) and the anna-prakriya verses (166–176) could be promoted.
- 2/4: anuvad takes the अंश (¼, ⅛, 1/16) as sita for वात, पित्त, कफ in that order and मधु reversed; confirm against Adhamalla.
- Witness problems flagged in `quality_flags`: 2/57 repeats 55–56 before its own ऐकाहिक verse; 2/97 (कृष्णा-त्रिवृत्-खण्ड चूर्ण) and 2/134 (तालीसादि चूर्ण) look misplaced from the चूर्ण chapter; 2/98 and 2/135 each carry two verses (97b+98, 134b+135). Headings printed inside verses are shown as [शीर्षक: …].
- Plant identities glossed only where standard (अब्द = मुस्त, विश्व = शुण्ठी, गोस्तनी = द्राक्षा, वरा = त्रिफला, कालिङ्ग = इन्द्रयव); others (तुणि, पारिस-पिप्पल, शुकनासा, बृहत् सिंही, श्रेयसी, गुन्द्रा, वृक्षवन्दा) left as in the text.

## Sharangadhara Purva 5 (कलादिकाख्यान) — Hindi anuvad + important-shloka layers (Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-sarangadhara-purva-05-anuvad.py`. The chapter stays `partial` (witness has 72 of ~122 printed verses). Please check:
- 6 shlokas ★ important (Pu. 5/1 सात-सात, 5/6 कला, 5/12 धातु-क्रम, 5/18 ओज, 5/25 पित्तं पङ्गु…, 5/28 पञ्च वायु). Year 1 (Kriya/Rachana Sharir) relevance; no curriculum link added.
- 5/2 read as स्नायु ९००, सन्धि २१० (दशाधिकं द्विशतम्), अस्थि ३००, following the printed reading; the witness line is terse.
- 5/32 contains v. 31 (यकृत्, नेत्र, हृदय पित्त) — anuvad covers both and notes it.
- 5/27–28: पञ्च वायु mapped to the स्थान list in order (अपान–मलाशय, समान–कोष्ठ/अग्नि, प्राण–हृदय, उदान–कण्ठ, व्यान–सर्वाङ्ग); 5/27 lists six places for five वायु (कोष्ठ and वह्निस्थान both for समान) — confirm.
- 5/51 विष्णुपदामृत / अम्बरपीयूष rendered literally (आकाश का अमृत).

## Charaka Sutrasthana 1 (दीर्घञ्जीवितीय) — anuvad realigned, typos corrected, tiers (8 Dec 2026)

Audit: verses 1–67 carried an anuvad of their own Sanskrit; from 68 to 133 and 136–140 the anuvad was generic filler and the vyakhya was the unit summary pasted on every verse. Applied by `scripts/fixes/2026-12-charaka-su1-anuvad-realign.py` (AaptaKosha editorial, AI-drafted). Please check:
- 71 verses re-translated (68–133, 136–140) and 11 earlier anuvad tightened (42, 44, 47, 49, 52, 54, 55, 64, 66, 67, 135). Pasted vyakhya removed for 68–140.
- **Sanskrit corrected to the carakasamhitaonline.com reading** (Deerghanjiviteeya_Adhyaya, fetched 8 Dec 2026) — these were transcription typos in the earlier witness, not rewordings: 6 विघ्नमूता यदारोगाः→विघ्नभूता यदा रोगाः; 25 त्रिस्कन्धाम्→त्रिस्कन्धम्; 37 हर्षाद्भतैः→हर्षाद्भूतैः; 42 संयोगोधारि→संयोगो धारि (spacing); 43 त्स्यायुषः→तस्यायुषः; 47 चेतमं→चेतनं; 74 कलिन्यो→फलिन्यो; 79 बिम्बी च्छर्दने→बिम्बी च च्छर्दने; 81 द्विविदं→द्विविधं; 95 मूत्र→मूत्रं; 96 कुष्टि→कुष्ठि; 100 स्निग्दंपित्ता→स्निग्धं पित्ता; 106 अष्ट्रीणाम्→उष्ट्रीणाम्; 114 त्र्यो→त्रयो; 120 ओषधिर्→ओषधीर्; 128 अपमौषधम्→अतमौषधम्; 133 वुभूषुः→बुभूषुः; 134 श्रेष्टो→श्रेष्ठो; 136 सूत्राण→सूत्रण.
- **54 second line changed**: the old file read `त्रयाणां सन्निकर्षोऽयं त्रिविधो हेतुसंग्रहः`; carakasamhitaonline (and the standard text) read `द्वयाश्रयाणां व्याधीनां त्रिविधो हेतुसंग्रहः`. Please confirm against a print (NIIMH e-Samhita).
- Readings left as they are but worth a look: 14 दयमस्य (CS online: द(य)मस्य, i.e. दमस्य with variant); 9 कपिञ्जलः, 10 कौण्डिल्यौ, 31 भेलः, 40 भवाय — CS online prints bracketed variants.
- 94 `अथोऽरूक्षं`: anuvad gives मूत्र as रूक्ष; some readers take it as अरूक्ष. Confirm with Chakrapani.
- 40 shlokas ★ important: the 33 NCISM recitation verses (15, 24, 28, 29, 31, 41, 42, 44–67, 134, 135) plus 68, 71, 72 (द्रव्य/औद्भिद भेद), 107 (क्षीर गुण), 123, 124, 126 (भिषगुत्तम, अविज्ञात औषध, योगाद् विषम्). Parallels cited in notes: अ. हृ. सू. १/११, १/१४, १/२१.

## Ashtanga Hridaya Sutrasthana 3 (ऋतुचर्या) — anuvad realigned (8 Dec 2026)

Found by the new alignment check in `validate.ts`: from about verse 19 the anuvad had become a running paraphrase of the season regimen, one or more verses off. Verses 18–58 re-translated verse by verse by `scripts/fixes/2026-12-ah-su3-anuvad-realign.py`; drifted vyakhya removed. Sanskrit untouched. No tiers added yet (chapter still to be tiered). Please check the paraphrase-heavy descriptive verses 21–24 and 33–41 (pleasure-garden imagery) and 56 (घनान्त = शरद्).

## AyUG-AT study notes `note.at.01`–`note.at.12` + MCQ sets `at.agada-tantra.set-1/2` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-at-notes.py`. Every quoted line is asserted against a saved witness in `scripts/fixes/sources/`: Charaka Chikitsa 23 (carakasamhitaonline.com, Sanskrit lines only), Sushruta Kalpa (Sanskrit Wikisource rev 75793), Sushruta Sutra 1 (rev 75779), Charaka Sutra 26 (rev 398649), Charaka Sutra 1 (repo). Please check:
- **Sushruta references use the Wikisource numbering** (e.g. अगदतन्त्र definition = सु. सू. १/६ there; printed editions number it differently). A print collation would let us switch to standard numbers.
- सु. क. २/२५ witness reads `जङ्गममकृत्रिंमं` — anuvad renders it as "[अ]कृत्रिम" and teaches the usual reading (स्थावर, जङ्गम, कृत्रिम); confirm against a print.
- Textbook statements not quoted from a verse (marked as outline): गर विष लक्षण list (note 9); अन्नपान-रक्षा tests (सु. क. १); the 16 जङ्गम आश्रय list is from सु. क. ३/४ (checked in the witness).
- Modern boxes: snake correlations (दर्वीकर ≈ cobra, मण्डली ≈ Russell's viper, राजिमान् ≈ krait) are teaching maps; first-aid statements follow WHO and India's National Snakebite Management Protocol (immobilise, no incision/suction/tight tourniquet). Antidote list in note 12 is standard; a clinician should glance at it.
- No new tiers on Charaka Chikitsa 23 or Sushruta Kalpa — those chapters are not yet in the samhita reader.

## AyUG-SA2 study notes `note.sa2.ni01`–`note.sa2.ni08` (Charaka Nidanasthana 1–8) + MCQ set `sa2.charaka-nidana.set-1` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-sa2-nidana-vimana-notes.py`. Every quoted line is asserted against the saved carakasamhitaonline.com witness `scripts/fixes/sources/charaka.nidana.0N.carakasamhitaonline.json` (Devanagari lines from the page source, fetched 8 Dec 2026). Verse numbers are the site's. Please check:
- **Spacing restored** where the site prints whole verses without spaces (प्रमेह निदान, शोष निदान, `ज्वरस्त्वेकएवसन्तापलक्षणः` in च. नि. १/३२). Word splits are ours; please confirm.
- च. नि. ७/१२ witness reads `राक्षस्त्वात्मगन्धमाघ्रापयन्तः` (probably राक्षसास्त्वात्म°) and `दर्शयन्त:` with a Latin colon — quoted as found; anuvad follows the obvious sense.
- Not quoted from the verse, taught as outline: 18-fold उपशय (चक्रपाणि's expansion, ni01); शोणित गुल्म treated after the tenth month (from च. चि. ५, ni03); seven कुष्ठ feature table paraphrases च. नि. ५/८ (ni05).
- Modern boxes are teaching correlations (रक्तपित्त ↔ bleeding disorders, कुष्ठ ↔ chronic dermatoses, राजयक्ष्मा ↔ pulmonary TB, उन्माद ↔ psychoses, अपस्मार ↔ epilepsy); a clinician should glance at them. Historical measures in उन्माद चिकित्सा (वध-बन्धन, वित्रासन) are reported as text only.
- Exam-weight line is generic: per-chapter marks for SA2 not verified.

## AyUG-SA2 study notes `note.sa2.sha01`–`sha08`, `note.sa2.in01`–`in12` + MCQ sets `sa2.sharirasthana.set-1`, `sa2.indriyasthana.set-1` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-sa2-sharira-indriya-notes.py`. Every quoted line is asserted against a saved witness: Charaka Sharirasthana 1–8 (Sanskrit Wikisource rev 332687, `sources/charaka.sharira.sa-wikisource.json` — the page interleaves चक्रपाणि's आयुर्वेददीपिका; only मूल lines are quoted) and Indriyasthana 1–12 (rev 210098, `sources/charaka.indriya.sa-wikisource.json`). Wikisource footnote markers ([६] etc.) are dropped; nothing else changed. Please check:
- **Verse numbers are Wikisource's.** They match the usual printed numbering for most Sharira verses; Indriya 1 restarts its numbering inside verse 6–7 (sub-numbers १, २), and Indriya 12 runs to ९० — a print collation (NIIMH e-Samhita / carakasamhitaonline) would let us switch to standard numbers.
- Witness typos noticed and **avoided** (not quoted): इ. ३/५ वीतमांसणोणितं, इ. ६/२० वलह्रासो, इ. ७/१७ शभाशुभोत्पत्तिं, इ. १२/४३ विनाशायु, इ. ९/२२ जिवति.
- Witness readings **quoted as they stand but doubtful**: इ. ५/४५ `स स्वपेद्यं पुनर्दृष्ट्वा` — the अनुवाद follows the usual reading न स्वपेद्यं (does not sleep again); इ. ११/५ `सं वत्सरान्ते` (spacing) ; शा. २/४४ `तत् तत् पौरुषं`; शा. ३/३ `गर्भोऽभिनिर्वतेते` (for अभिनिर्वर्तते).
- Outline statements not quoted from a verse: शा. २ अष्ट विकृति table (summarised from 2/17–21); शा. ४ सत्त्व names (from 4/37–39 prose); शा. ८ गर्भस्थापन drug names follow चक्रपाणि's glosses; शा. ७ क्लोम identity left open.
- Judgement calls: शा. १ mistake box says चरक's राशिपुरुष is 24 because अव्यक्त covers both प्रकृति and आत्मा (चक्रपाणि's reading); शा. ६ note that ऊर्ध्वशिराः describes earlier months; इ. ९ शङ्खक's modern identity marked uncertain.
- Modern boxes are teaching parallels (preconception care, embryology timeline, palliative-care signs of the last days, SPIKES) — a clinician should glance at them. No new tiers were added to any samhita reader file (Sharira/Indriya are not in the reader yet).
## AyUG-SA2 study notes `note.sa2.su13`–`note.sa2.su30` (Charaka Sutrasthana 13–30) + MCQ sets `sa2.charaka-sutra.set-1/2` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-sa2-notes.py`. Every quoted line is asserted (spacing aside) against the saved carakasamhitaonline.com witness `scripts/fixes/sources/charaka.sutra.NN.carakasamhitaonline.json` (Su 27 also cross-checked with Sanskrit Wikisource rev 398649). Linked from y2 AyUG-SA2 units y2-sa2-1 … y2-sa2-18; set-1 (Su 13–21) on y2-sa2-1, set-2 (Su 22–30) on y2-sa2-10.
- च. सू. १३/५९ witness reads `उत्केशः`; quoted as it stands, but the reading is probably `उत्क्लेशः` — the अनुवाद renders उत्क्लेश (मिचली). Please confirm against a print edition.
- च. सू. १७/६२ witness reads `कुवेते` (doubtful, probably a typo); that verse is **not quoted**, only summarised.
- च. सू. १७ — "18 क्षय": the verse (१७/६३) names the groups (दोष, धातु, मल, ओज); the count of 18 and its break-up follow the commentary / usual teaching, not the verse itself.
- च. सू. २७ — the carakasamhitaonline text runs words together; **word spacing was added by AaptaKosha** (letters asserted identical to the witness).
- च. सू. २६ — verse numbers follow carakasamhitaonline.com; printed editions may differ by a verse or two in the रस-विपाक-वीर्य section.
- च. सू. २९ — the three मर्म of मर्मत्रय (हृदय, बस्ति, शिर) come from the commentary / च. सि. ९, not the verse. २९/९–१२ (quack features and similes) are summarised, not quoted.
- च. सू. ३०/१२ witness reads `फलन्तीव(ति)` — quoted with the bracketed variant as it stands. ३०/१५, २०–२२, २४–२५, २९–३१ are summarised, not quoted.
- Modern boxes are teaching parallels (ten प्राणायतन ↔ sites of fatal injury, दश महामूल ↔ great vessels at the heart base, stress ↔ heart disease, quackery ↔ NCISM Act 2020 registration) — a clinician should glance at them. Exam-weight lines are generic; per-chapter marks not verified.


## AyUG-RB study notes `note.rb.13`–`note.rb.37` + MCQ sets `rb.rasashastra.set-3`, `rb.aushadhi-prayoga.set-4` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-rb-notes-13-37.py` (data in `rb_notes_data_1–4.py`, sets in `rb_notes_sets.py`). Please check:
- **Rasaratnasamuccaya (RRS) shlokas are machine-transliterated** into Devanagari from GRETIL's IAST e-text (saved as `scripts/fixes/sources/rasaratnasamuccaya.gretil.json`). Verse numbers are GRETIL's and may differ from printed editions; a print collation would let us switch to standard numbers. GRETIL's licence is **CC BY-NC-SA** — fine for this free, non-commercial app with attribution, but must be revisited if the app is ever monetised.
- RRS 3/120–121 (note 17/19): the line lists nine names for the "eight" साधारण रस, including the doubtful मोदारशृङ्ग (मृद्दारशृङ्ग?); the notes teach the usual textbook eight — confirm.
- RRS 3/124 गौरीपाषाण (note 22): one line in the e-text is unclear; anuvad is tentative.
- Repo Sharangadhara Uttara 11/2 reads `त्रिभागोऽधाङ्गुलोन्नतः` (quoted in note 24, लेप thickness) — likely a typo for `त्रिभागोऽर्धाङ्गुल…`; quoted as the witness has it, anuvad follows the probable reading.
- मित्रपञ्चक: notes give the textbook list (घृत, मधु, गुग्गुलु, गुञ्जा, टङ्कण) and point out that RRS 8/29 uses गुड, गुञ्जा, टङ्कण, मधु, घृत for the अपुनर्भव test (note 12 follows RRS) — decide which list to teach as primary.
- पुट temperatures, doses and D&C Act / Schedule section and rule numbers (notes 16, 26, 27, 30, 31, 36) are from standard textbooks/AI drafting, not quoted from a source; they need an expert check.


## AyUG-SA2 study notes `note.sa2.vi01`–`note.sa2.vi08` (Charaka Vimanasthana 1–8) + MCQ set `sa2.charaka-vimana.set-1` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; same script `scripts/fixes/2026-12-sa2-nidana-vimana-notes.py`. Every quoted line is asserted against the saved witness `scripts/fixes/sources/charaka.vimana.0N.carakasamhitaonline.json` (fetched 8 Dec 2026; verse numbers are the site's). Linked from y2 AyUG-SA2 units 27–34 (Cha.Vi.01–08). Please check:
- **Garbled source text, deliberately not quoted**: च. वि. २/१३ (आमप्रदोष चिकित्सा — clauses out of order on the site) and च. वि. ३/१२–१४ (verse १२ truncated to `कालान्तेषु यदा नराः`, १३–१४ run together). Both are taught as paraphrase only (vi02 section 4.5, vi03 section 4.3); please compare with a printed edition before quoting. च. वि. ३/२० also has dropped syllables on the site (`देवो र्षति`, `तिर्व्यापद्यते`, `लिलान्युपशुष्यन्ति`) — only its clean first sentence is quoted.
- **Spacing restored** throughout च. वि. ८ (the site prints most of the chapter with no spaces). Word splits are ours.
- Witness typos left out of quotes: च. वि. १/६ `एनच्छ्मयन्ति` (only the first clause is quoted, rest given as a table); च. वि. ३/१८ `त्येतद्भेषजं`.
- Taught as outline, not quoted: मात्रावत् आहार signs (वि. २/६), signs of vitiated वायु-जल-देश-काल (वि. ३/७), axle simile (वि. ३/३८), क्रिमि tables (वि. ७/१०–१३, names as on the site), क्रिमि treatment sequence (वि. ७/१६–२६), शास्त्र/आचार्य/शिष्य qualities and the 44 वादमार्ग पद list (वि. ८/३–२७), दशविध आतुर परीक्षा table (वि. ८/९५–१२२).
- Judgement calls: वि. ६/१३ explained as Charaka's argument that single-दोष 'प्रकृति' persons are वातल/पित्तल/श्लेष्मल (अप्रकृतिस्थ), reconciled with वि. ८/९५ दोष प्रकृति; 'नाडी is not in दशविध आतुर परीक्षा' flagged as a common mistake; वि. ४ note says युक्ति as fourth प्रमाण is from च. सू. ११.
- Modern boxes are teaching correlations (जनपदोद्ध्वंस ↔ epidemics, स्रोतस् ↔ organ systems, विसूचिका ↔ gastroenteritis/cholera, अलसक ↔ obstruction, क्रिमि ↔ lice/pinworm/roundworm, आतुर परीक्षा ↔ frailty/functional reserve); a clinician should glance at them.


## AyUG-AT study notes `note.at.13`–`note.at.30` + MCQ sets `at.agada-tantra.set-3/4` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-at-notes-2.py`. Links every remaining AyUG-AT unit (y2-at1-5…8, 11…20). Shlokas asserted against saved witnesses: Charaka Chikitsa 23 and **Chikitsa 24 (मदात्यय, new: `sources/charaka.chikitsa.24.carakasamhitaonline.json`)**, Sushruta Kalpa (Wikisource numbering), Charaka Sutra 1/4/9 (repo). Please check:
- **Law (notes 17, 19–30).** BNS / BNSS / BSA numbers are given first with IPC / CrPC / IEA in brackets; every pair used was checked against the official correspondence tables (saved list: `sources/law-section-map.2026-12-08.json`). Still marked *(verify)* in the notes: exhumation subsection (BNSS 196); THOTA brain-death test interval (6 h); medical-record copy within 72 h for ISM practitioners; surrogacy age limits; ESI wage ceiling ₹21,000; IPC 377 having no BNS counterpart. NDPS s. 64A and Motor Vehicles Act s. 185 (30 mg/100 mL) are from general knowledge — confirm.
- **Curriculum mapping.** The y2 file's 20 AT units come from Table 6-F and merge NCISM topics (e.g. unit 14 = Legal procedures + Injury, unit 16 = Environmental toxicology + Personal identity). Notes follow NCISM topic content; unit 6 (Asphyxial deaths) and unit 9 (metallic poisons) keep the y2 file's names.
- **Note 16 (agada yoga):** बिल्वादि (अ. हृ. उ. ३६), दशाङ्ग (अ. हृ. उ. ३७) and मूर्वादि अगद are outline only — no witness saved for them; compositions deliberately not listed. सु. क. ५/८६ word `भूमी` left unglossed ([?]) in the anuvad; सु. क. २/५१ drug identities (शावर = लोध्र, तोय = सुगन्धबाला) follow Dalhana as usually taught — confirm.
- **Note 17:** मद्य↔ओज guna pairing follows च. चि. २४/३२–३४ as read; मद stage ↔ blood-alcohol bands are a teaching map.
- **Note 29:** fatal doses / periods given only where standard (aconite root ~1 g); physostigmine for severe dhatura delirium and digoxin-Fab for oleander are standard but should be glanced at by a clinician.
- **Clinical / forensic numbers** (bruise colours, rigor timings, algor ~1 °C/h, rule of nines, Parkland) are textbook averages; Indian-climate variation noted in text.
- Box style: legal boxes use `🔑 **KEY — LAW (India, current)**` (no new box type).

## AyUG-DG study notes `note.dg.13`–`note.dg.20` + MCQ set `dg.fundamentals.set-3` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-dg-notes-2.py`. Links y2 AyUG-DG Paper I units 11 (two notes), 16, 18, 19, 20, 21, 22; units 16 and 21 also link `dravya.starter`. Shlokas quoted verbatim from repo samhita files (च. सू. १, शा. सं. म. ख. १) with the repo's realigned anuvad. Please check:
- **IUCN categories (note 15).** Red List categories are named in general; the category for any individual RET plant is deliberately not fixed in the note (assessments change). If an expert wants plant-wise categories / CITES appendices listed, they need a current Red List check.
- **Rule 170 (Drugs & Cosmetics Rules, ASU advertisement) — notes 17/18.** Status has been litigated (omitted by notification, stayed, reinstated); the note only says "verify current position". Needs a current-status line from someone tracking it.
- **PCIM&H (note 18).** Set up 2010; merger with PLIM and HPL given as "2020–21" — confirm exact notification date. PvPI launch year (2010) and NCC at IPC Ghaziabad are standard.
- **Guduchi liver injury (note 17).** Stated as reported in a small number of patients (2020–21), "debated", with autoimmune predisposition — Ministry of Ayush disputed attribution. A clinician should check the wording is balanced.
- Notes 13–14 (general/systemic pharmacology) are modern-pharmacology outlines with classical parallels (e.g. hepatoprotective, प्रमेहघ्न dravya) — teaching maps, not equivalences.
- Infographics are text placeholders (drawn version pending).

## AyUG-RN Paper II overview `note.roga-nidan.23-paper2-vyadhi-vigyan-overview` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-rn-paper2-overview.py`. Linked from `y2-rn-paper2` (the y2 file has no Paper II unit children) together with `madhava.nidana.02`–`12`. Topic list, terms and hours from the NCISM AyUG-RN curriculum PDF, Table 2 (topics 29–88). Shlokas quoted verbatim from the repo's माधवनिदान files (मा. नि. २/२, ३/४, ६/२, ८/२, ८/१६, ९/२, १०/२, ११/२, १२/१७) with the repo anuvad; no new Sanskrit. Please check:
- **Marks blocks.** Table 2 prints 43 / 25 / 32 against topics 29, 49 and 64; the note reads these as blocks 29–48, 49–63, 64–88. Confirm against the NCISM paper pattern / MSE.
- **Srotas map is a teaching judgement**, not a classical list — especially उदर (उदकवह + स्वेदवह), प्रमेह (मेदोवह + मूत्रवह), खालित्य–पालित्य (अस्थिवह, केश as अस्थि-मल), फिरङ्ग / उपदंश (शुक्रवह by entry route), श्लीपद, हृद्रोग (रसवह vs प्राणवह), गलगण्ड. Also the dushti-type labels: कास as विमार्गगमन of प्राणवह, अतिसार as अतिप्रवृत्ति.
- Modern correlation pairs (तमक श्वास ↔ asthma/COPD, ग्रहणी ↔ malabsorption/IBS/IBD, परिणाम शूल ↔ duodenal-ulcer pattern, आमवात ↔ RA, वातरक्त ↔ gout) are teaching correlations.
- माधवनिदान verses quoted still carry `needs_print_collation` in the samhita files (Wikisource rev 75848).

## Sharangadhara Madhyama 6 (चूर्ण कल्पना) — Hindi anuvad + important-shloka layers (8 Dec 2026)

AaptaKosha editorial, AI-drafted from the Sanskrit in the repo (sa.wikisource witness); applied by `scripts/fixes/2026-12-sarangadhara-madhyama-06-anuvad.py`. Sanskrit untouched. Chapter marked `full` (witness has all 166 verses through the colophon) — confirm against a print. Please check:
- 17 shlokas ★ important (Ma. 6/1–6 चूर्ण लक्षण, गुड-शर्करा-हिंगु, लेहन ×२ / पान ×४, अनुपान ३-२-१ पल, तैल-जल उपमा, भावना प्रमाण; 6/9 त्रिफला १:२:४; 6/12 त्रिकटु; 6/13 पञ्चकोल; 6/15 त्रिगन्ध-चतुर्जात; 6/17 जीवनीय गण; 6/20 अष्टवर्ग; 6/22 लवणपञ्चक; 6/25 क्षारद्वय; 6/32 & 6/37 सुदर्शन; 6/136 सितोपलादि). लवणभास्कर (139), हिङ्ग्वादि (121–123), तालीसादि (132) could be promoted.
- Witness problems in `quality_flags`: 6/9, 6/13, 6/66 repeat the previous verse before their own text; 6/48 opens with the last half-line of 47; 6/158 `सप्तमुष्टिक इत्येष …` looks like a line from another yoga dropped into अश्वगन्धादि चूर्ण, and 6/159 carries 158's phala-shruti plus मुसल्यादि चूर्ण.
- 6/15 calls त्रिगन्ध `पित्तकृत्` yet ends `पित्तश्लेष्मामयाञ्जयेत्` — contradictory; check the printed reading (वातश्लेष्मा…?).
- 6/22 fifth salt reads `गुडम्`; 6/23 says the pentad ends with रोमक, so the anuvad gives रोमक as probable.
- Typos left in the witness Sanskrit (not edited): 6/45 `यिवक्षार`, 6/65 `इ!पिप्पली`, 6/66 `हितमि!`, 6/148 `व्यिआ!घ्री`, 6/22 `सामुद्रि कं`.
- Plant identities glossed only where standard (विश्वा/विश्वाह्व = शुण्ठी, अरुणा/विषा = अतिविषा, धन्वयासक = दुरालभा, वत्सक = कुटज, सुराष्ट्रजा = सौराष्ट्री, अरलुक = श्योनाक, जलधर = मुस्त, कुस्तुम्बुरु = धान्यक, कृतमाल = आरग्वध, वानरी = कपिकच्छु, आकारकरभ = अकरकरा). 6/74 भङ्गा (cannabis) and 6/164 अहिफेन (opium) are translated literally; both are Schedule E(1)/NDPS-controlled today — academic only.

## Samhita introduction notes `note.intro.*` — 8 texts (8 Dec 2026)
AaptaKosha editorial, AI-drafted from standard histories of Ayurveda (no new Sanskrit; the only shlokas are opening verses re-used from the repo's own chapter data with their stored अनुवाद — Charaka Su 1/1–2, Sushruta Su 1/1–2, AH Su 1/1, Madhava 1/1–2, Sharangadhara Pu 1/1–2). Texts: Charaka, Sushruta, Ashtanga Hridaya, Ashtanga Sangraha, Bhela, Kashyapa, Madhava Nidana, Sharangadhara (Bhavaprakasha left to its own batch; Harita and other compendia not in the library list). Please check:
- **Dates (all estimates):** Agnivesha tantra (no firm date); Charaka redaction 2nd c. BCE–2nd c. CE and the Kanishka link (legend only); Dridhabala 4th–5th c. CE; Chakrapani ~11th c.; Sushruta core text and Nagarjuna's redaction (3rd c. BCE–4th/5th c. CE; which Nagarjuna); Chandrata ~10th c.; Dalhana ~12th c.; Vagbhata 6th–7th c. CE (I-tsing argument); Arunadatta 12th–13th c., Hemadri 13th c.; Indu (7th to 10th/11th c. — wide range given); Madhava 7th–8th c. and the 8th-c. Arabic translation claim; Vijayarakshita/Shrikanthadatta 12th–13th c.; Sharangadhara 13th–14th c.; Adhamalla ~13th–14th c., Kashiram ~16th c.; Vatsya ~6th–7th c. CE; Kashyapa teaching "6th c. BCE" (journal claim).
- **Dridhabala's 17 Chikitsa chapters:** note gives only the count (17 + Kalpa 12 + Siddhi 12 = 41) because the list differs between Chakrapani and Gangadhara.
- **Madhukosha split:** note says Shrikanthadatta continued from about the Ashmari chapter (≈ ch. 32/33); sources differ (Meulenbeld: Vijayarakshita to ch. 32).
- **Madhava Nidana chapter count:** 69 given as usual count; some editions 70 (e-Madhava, 1955 Yadavji ed.).
- **Bhela:** single Thanjavur manuscript, Calcutta University edition 1921 — edition details from memory; seat of मन "between शिरस् and तालु" as commonly cited — verify against the Bhela text.
- **AH:** teacher "Avalokita" (later accounts); Tibetan translation; Indu's AH commentary name (Shashilekha vs Indumati) — sources differ.
- **AS:** author's grandfather Vagbhata / father Simhagupta as stated in the text — verify against the AS colophon; Harishchandra's AS commentary reported only.
- **Sushruta:** fellow disciples list read from Su. Su. 1/3 in the repo (औपधेनव, वैतरण, औरभ्र, पौष्कलावत, करवीर्य, गोपुररक्षित); Haranachandra's bhashya; Gayadasa (Nidana only) and Chakrapani's Bhanumati (Sutra only) survivals.
- **Kashyapa:** contributions list (लेहन, दन्तजन्मिक, वेदनाध्याय, धात्री परीक्षा, रेवती कल्प, जातहारिणी, फक्क) — confirm chapter placement; suvarnaprashana link is described as "the basis cited", not a classical claim.
- **Madhava originality claims** (first separate आमवात, separate अम्लपित्त chapter) and **Sharangadhara first नाडी परीक्षा** — standard textbook claims, confirm.
- Exam-weight lines say "follow your university's blueprint"; SA1 unit 1 = 15 lecture hours is from the repo's y1 curriculum JSON.
- The "traditional sayings" (Charaka best for treatment, Madhava for diagnosis) are given in English only, not quoted in Sanskrit, because no verified source text is saved.

## AyUG-SW study notes `note.sw.01`–`note.sw.25` + MCQ sets `sw.swasthavritta.set-1/2/3` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-sw-notes.py`. One note per y2 unit (Paper I 1–10, Paper II 11–25), linked from `y2-sw1-topic-01…10` and `y2-sw2-topic-11…25` together with the matching set (set-1 units 1–8, set-2 9–17, set-3 18–25). Every quoted line is asserted to occur verbatim (spacing and dandas aside) in a saved witness: repo Charaka Sutra 1, 5, 6, 9, 11 and AH Sutra 2–4; carakasamhitaonline.com Charaka Sutra 7, 8, 21, 25, Vimana 1, 3, 8, Chikitsa 1; Sanskrit Wikisource Charaka Sutra 26–28, Sushruta Sutra 1 and 15, Yogasutra 1–3, Hathayogapradipika 2. Please check:
- **AH Su 2/3** (repo) reads `दन्तमांसान्यवाधयन्` — standard reading is अबाधयन् (व/ब); quoted as found, anuvad follows अबाधयन्.
- **AH Su 2/9** (repo) has a stray halant: `कफग्रस्तकृतसंशुद्ध्य्जीर्णिभिः` (= °संशुद्ध्यजीर्णिभिः); quoted as found.
- **AH Su 2/31** (repo) has OCR slips (`निर्मलाङिघ्र मलायनः` for निर्मलाङ्घ्रिमलायनः); the note paraphrases this verse instead of boxing it.
- **Su Su 15/40** Wikisource witness prints `स्विस्थस्य` (twice) for स्वस्थस्य; not quoted, but the witness should not be used for that line without a print check.
- **Ch Vi 1/25** carakasamhitaonline witness has `परिह्राससयति` (for परिह्रासयति) in the उष्णमश्नीयात् passage; quoted lines avoid it.
- **Repo Charaka Sutra 7** has transcription typos, so वेग/व्यायाम shlokas were quoted from carakasamhitaonline.com instead (`sources/charaka.sutra.07.carakasamhitaonline.json`); the repo chapter needs a typo pass like Sutra 1.
- **Wikisource Charaka Sutra 28** numbers verses sequentially, which can differ by a verse or two from printed editions; references in the āhāra note follow the witness.
- Sushruta Sutra 1 references (कौमारभृत्य = १/७, प्रयोजन = १/१४) use the Wikisource prose numbering.
- Paper II notes (11–25) are mostly modern public health written from standard textbook / WHO / MoHFW knowledge; every figure that changes (IPHS norms, UIP additions such as fIPV-3, NTEP/malaria targets, Ni-kshay amounts, ESI ceilings, NHP 2017 progress, current WHO DG) is marked "verify" in the text. A community-medicine reviewer should check the immunisation table (note 18), contraceptive Pearl-index ranges (note 19) and programme regimens (note 24).
- Classical parallels in Paper II (e.g. चतुष्पाद ↔ PHC team, च. वि. ३/४ ↔ programme preparedness, च. सू. ८/२२ ↔ reproductive hygiene) are teaching correlations, not claims that the texts describe the modern system.

## Bhavaprakasha Nighantu — हरीतक्यादि (full), कर्पूरादि (full), गुडूच्यादि 1–104 (partial) + note `note.dg.bp-01-bhavaprakasha-nighantu-parichaya` + MCQ set `dg.bhavaprakasha-nighantu.set-1` (8 Dec 2026)

New text `bhavaprakasha` (section `nighantu`), chapters `bhavaprakasha.nighantu.01–03`, built by `scripts/fixes/2026-12-bhavaprakasha-nighantu.py` and `2026-12-bhavaprakasha-note-mcq.py`. Sanskrit verbatim from **Sanskrit Wikisource rev. 321662** (भावप्रकाशः/पूर्वखण्डे भावप्रकाशनिघण्टुः; snapshot in `scripts/fixes/sources/bhavaprakasha.nighantu.vargas-1-3.sa-wikisource.json`). Cross-check witness: **GRETIL** `bhavpr_u.htm` (Benares 1947 ed., input O. Hellwig, vargas 1–3 only, Guduchyadi incomplete there; snapshot `…vargas-1-3.gretil.txt`). Character-level agreement ≈ 97.6% (Haritakyadi) / 98.1% (Karpuradi); most differences are orthography (र्द्ध/र्ध, त्र/त्त्र, ब/व) or GRETIL typos (e.g. GRETIL v1 `vastham` for स्वस्थम्). Hindi अनुवाद (all 496 verses), units, tiers and the 20 important-verse layers are AaptaKosha editorial, AI-drafted. Please check:
- **Only two mechanical fixes were made** to the Wikisource text: stray `!` removed (ZWJ artefact, e.g. `धात्र्! यास्`) and a space inside a word after `द्र` removed (`आर्द्र कं`, `चन्द्रि का`, `हृद्रो ग`, `द्रा विड` …; exact patterns in `clean()`). Nothing else was changed.
- **Flagged readings kept as found** (`reading_doubtful_see_review`): हरीतक्यादि 9 (Wikisource lacks the verse on the regions of the seven जाति — GRETIL `vindhyādrau vijayā …` — so verse numbers run one behind GRETIL from here), 12 `सर्वरोगृहृत्`, 44 `मह्षधम्`, 56 `आद्रा र्कफप्रदा` (= आर्द्रा), 61 `तदाद्र रं` (= तदार्द्रं), 113 (extra नाडीहिङ्गु line, not in GRETIL), 125 (GRETIL has an extra ऋषभक-synonym line), 144 (GRETIL adds prose on अष्टवर्ग substitutes), 194 (`ब्रिआह्मण्य…` — a भार्गी synonym line repeated inside the लाक्षा passage; anuvad marks it); कर्पूरादि 11 `मलजयः` (मलयज), 17 नेत्रहितं vs GRETIL `netrāhitaṃ` (opposite meaning — please confirm in print), 40 `शोफार्श्गण्डमाला`, 67 `शुक्रलाबल्या` vs GRETIL `varṇyā`, 79 `वश्या` vs `varṇyā`, 88 `कृच्छ्र्रवणापहम्`, 96 `हरेछ्वासं`, 103 `विआन्ति` and `रक्तातीसार` vs GRETIL `raktātiyoga`; गुडूच्यादि 2 `वलवान्`, 10 `प्रिमेह`, 30 `कषायँ`, 57 `गणोऽय`, 63 `शौथ`, `कुष्ठाप्तमारुतान्`.
- **Numbering:** Wikisource verse numbers are used. Chunekar/Chaukhambha prints number differently; varga numbering in the app follows the textbook (हरीतक्यादि = 1) while the colophons count मिश्रप्रकरण first (हरीतक्यादि = द्वितीय).
- **Anuvad judgement calls:** synonym verses are rendered as name lists with the drug in brackets; 24–25 (हरीतकी रस-logic question/answer) and 48 (ग्राही vs विबन्धभेदी) given as प्रश्न/उत्तर; 34 ऋतु order taken as वर्षा→शरद्→हेमन्त→शिशिर→वसन्त→ग्रीष्म; 144 substitutes mapped in order (मेदा→वरी, जीवक→विदारी, काकोली→अश्वगन्धा, ऋद्धि→वाराही); गुडूच्यादि 64–65 (एरण्ड अग्रदल) split across the two verses as in source.
- **Important tier (20 verses)** chosen by Paper II/MCQ frequency, not a verified PYQ list: हरीतक्यादि 5, 6, 8, 19, 23, 30, 33, 34, 35, 40, 42, 62, 72; कर्पूरादि 41, 72; गुडूच्यादि 8, 29, 47, 49, 57. The "परीक्षा-संकेत" on each is an editorial cue, not a cited paper.
- **Not done yet:** गुडूच्यादि 105–309 (शिग्रु onward), पुष्प, वटादि, आम्रादिफल, धातु वर्गs — Wikisource has them (same page), so they can follow with the same script.
- Note `note.dg.bp-01-…`: author/period (भावमिश्र, son of लटकन मिश्र — from the colophons; 16th c. from textbooks), the 23-वर्ग table (from the Wikisource headings), Latin names (from the Dravya cards), and the modern box (piperine bio-enhancer, NDPS for अहिफेन/भङ्गा) need a faculty glance.

## AyUG-RS Paper I study notes `note.rs.01`–`note.rs.08` + MCQ sets `rs.rachana-sharir.set-1/2` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-rs-paper1-notes.py` (data in `rs_notes_data_1.py`, `rs_notes_data_2.py`, helpers in `rs_notes_lib.py`). One note per y1 Paper I unit (शरीरोपक्रमणीय, परिभाषा, गर्भ, अस्थि, सन्धि, स्नायु, पेशी, केश-दन्त-नख), linked from `y1-rs-1…8` with set-1 (units 1–4) or set-2 (units 5–8). The repo y1 curriculum has no separate nodes for the NCISM Paper I modern units (Embryology, Osteology, Arthrology, Myology), so their essentials sit in the 🩺 box of the matching note; Nervous system, Endocrinology and Lymphatics are not covered. Every quoted line is asserted to occur verbatim (spacing, dandas, OCR line-break hyphens and footnote markers aside) in a saved witness: **Sanskrit Wikisource सुश्रुतसंहिता/शारीरस्थानम् rev 398183** (new snapshot `sources/sushruta.sharira.sa-wikisource.json`, chapters 1–10, wiki markup stripped only), Wikisource Charaka Sharira rev 332687 (ch. 3, 4, 6, 7), Wikisource Charaka Indriya (1, 8) and Sutra 28, carakasamhitaonline Charaka Sutra 17 and Vimana 8, repo Sharangadhara Purva 5. Please check:
- **Witness typos quoted as found** (only spacing / OCR hyphens closed): सु. शा. ५/३ `हस्तपादजिह्वघ्राण…` (= जिह्वा°); ५/१९ `एकस्मिन् सन्क्थि` (= सक्थ्नि); ५/२० `पाश्वर्पृष्ठोरःसु` (= पार्श्व°); ५/२७ `वायस्तुण्डाः` (= वायसतुण्डाः); ५/२८ `अन्स्थां` (= अस्थ्नां, also at the end of ५/१८, not quoted). Lines with other OCR damage were not quoted: ३/३ `पिरस्पर…`, ३/१८ `पिणडका`, ३/३० `निरोजस्त्वात्ननैरृत…`, ३/३२ `सूक्ष्मत्वाव्ननोप…`, ३/३३ `हृथ्ननाभि`, ५/११ `वक्षॐऽस…`, ५/२६ `त्र्! यशीतिः`. The Wikisource page should be print-checked (Yadavji / Ambikadatta Shastri) before these verses get chapter pages.
- **Numbering:** Sushruta references follow the Wikisource prose/verse numbers (e.g. पेशी = ५/३७, स्नायु = ५/२९–३६, सन्धि = ५/२४–२८), which can differ by one or two from printed editions; Charaka Sharira numbers are the page's own (some printed as ५.४.१० etc.).
- **Counts** stated as the sources give them and marked disputed where textbooks differ: अस्थि 300 (सुश्रुत) / 360 (चरक; अष्टाङ्गहृदय said to follow चरक — not verified from text) / 206; newborn ~270–300; सन्धि 210 / 200; पेशी 500 / 400 / modern "600+"; स्नायु 900 (both); केश-श्मश्रु-लोम 29,956 (च. शा. ७/१४). Region-wise tables of सुश्रुत's 300 अस्थि, 210 सन्धि (part), 900 स्नायु and 500 पेशी were added up by script/hand from ५/१९, २६, २९, ३७ — please check the ऊर्ध्वजत्रु sandhi split (only totals 68/59/83 asserted).
- **Correlations are editorial and several are disputed** — कूर्च, रज्जु, जाल, सीमन्त (note 2); सामुद्ग, मण्डल, शङ्खावर्त (note 5); शुषिर स्नायु as sphincters (note 6); बीजभाग ↔ gene (note 3). Notes say "may be correlated with".
- **Upadhatu / mala:** note 8 follows शार्ङ्गधर (दन्त, केश = उपधातु; नख-रोम = अस्थि-मल) and says other texts differ. The कफ-प्रकृति hair line in the प्रकृति table is a textbook inference (no कफ hair line quoted).
- **सन्धि-रोग table** (सन्धिगत वात, आमवात, वातरक्त, क्रोष्टुकशीर्ष, सन्धिमुक्त six types) is given without verse because the निदान/चिकित्सा chapters are not saved yet.
- **Modern figures** (eruption ages, hair/nail growth, placenta/cord sizes, implantation days, muscle "records", yoga-posture muscles) are standard textbook values; an anatomy teacher should glance at the yoga table (note 7) and dentition table (note 8).
- Anuvad judgement calls: सु. शा. ५/३ `आत्मप्रकृतिविकारसंमूर्च्छितं` rendered "आत्मा, प्रकृति और विकारों से मिश्रित"; सु. शा. ५/४१ (`लक्षणमुष्कजाः … फलमन्तर्गतं`) is a hard verse — rendered as "male external genital पेशी correspond in women to those surrounding the internal फल (uterus/ovary)"; please confirm with Dalhana.
## Year 1 notes: Kriya Sharir `note.kriya-sharir.10`–`16` + Sanskrit `note.sanskrit.13-visheshana-visheshya`, `note.sanskrit.paper-2.part-b.01-ayurveda-itihas` + MCQ set `ks.mool-siddhanta-indriya-manas.set-1` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-ks-sanskrit-y1-notes.py` (data in `ks_notes_data.py`, `sn_notes_data.py`, helpers in `ks_sn_notes_lib.py`). Linked from y1 units `y1-ks-2` (with existing note 01 and the set), `y1-ks2-9`, `y1-ks2-11` (with existing note 07), `y1-ks2-13`…`16`, `y1-snai1-11`, `y1-snai2-b`. Existing Kriya notes 02–09 were checked first: none covers these units (note 07 only tabulates उपधातु, note 01 covers पञ्चमहाभूत–त्रिदोष–त्रिगुण links), so new notes were written. Every quoted line is asserted verbatim (spacing/dandas aside) against: repo Charaka Sutra 1 and 11, AH Sutra 1, Sharangadhara Purva 5–6; carakasamhitaonline.com Charaka Sutra 8, 21, 26; Sanskrit Wikisource Charaka Sharira 1, 4, 5, 7, 8, Indriya 5, Sushruta Sutra 1, 15 and — new snapshots this batch — Sushruta Sutra 14 (rev 75779), Sushruta Sharira 4 (rev 398183) and AH Sutra 11 (rev 70943) in `scripts/fixes/sources/`. Please check:
- **Curriculum placement:** units 9, 11, 13–16 sit under Paper II in the repo's y1 curriculum JSON although the batch brief called them Paper I; links follow the JSON.
- **AH Su 11/26–28** quoted exactly as the Wikisource edition prints it (hyphenated compounds, split sandhi: `स्वेद-रक्तयोः`, `तेनैषाम् आश्रयाश्रयिणां`, `यद् एकस्य`); a print check against the usual joined reading is welcome.
- **Su Su 15/12** witness reads `स्तनक्षये स्तनयोर्म्लानता…` where printed editions usually have स्तन्यक्षये; quoted as found, anuvad reads स्तन्य.
- **Su Su 15/5, 15/16** are prose passages split across OCR lines in the witness; quoted as single lines (spacing only).
- **Su Su 1/6** witness has `अनुत्पाद्यैवप्रजाः श्लोकशत सहस्र-मध्यायसहस्रं`; quoted with spacing normalised (`अनुत्पाद्यैव प्रजाः श्लोकशतसहस्रमध्यायसहस्रं`). **Su Su 1/20** witness `अश्विभ्या / मिन्द्र ः! इन्द्रा दहं` quoted as `अश्विभ्यामिन्द्रः इन्द्रादहं`.
- **Su Sha 4/34** witness reads `तमोभिभूते` (no avagraha; = तमोऽभिभूते); quoted as found.
- **Charaka Chikitsa 15/17 (उपधातु list)** and **भेल on the seat of मन** are given in English only — neither source is saved yet. Add the verses when a witness is fetched (carakasamhitaonline.com was unreachable from the build sandbox on 8 Dec).
- **Grammar maxim** for विशेषण agreement (यल्लिङ्गं… type) deliberately not quoted (no saved source); faculty may add it from the prescribed textbook.
- **Verse numbers** follow each witness (Wikisource Charaka Sharira numbering; carakasamhitaonline Sutra 21 numbering; Wikisource Sushruta prose numbering, e.g. Su Sha 4/4 for the seven skin layers, Su Su 14/6 for रज 12–50 years).
- **Judgement calls:** ओज listed as उपधातु only for शार्ङ्गधर; चरक's 7 निद्रा counted with मनःश्रम and शरीरश्रम separate; सुश्रुत's three निद्रा named तामसी/स्वाभाविकी/वैकारिकी from the 4/33 prose (textbook naming); "उभयात्मक मन" given as a textbook term, not a quote; च. सू. १/१०७ `स्तन्यं` read as galactagogue (per the repo anuvad), not breast milk.
- **Itihas dates:** Vedic, samhita and sangraha dates are given as approximate ranges and marked disputed. Modern dates checked on 8 Dec 2026 against ayush.gov.in (ISM&H Mar 1995, AYUSH Nov 2003, Ministry 9 Nov 2014, renamed 13 Apr 2021), ncismindia.org (NCISM in force 11 Jun 2021; Act notified 21 Sep 2020), the CCRAS annual report (registered 30 Mar 1978; renamed 2011) and PIB (Ayurveda Day fixed on 23 Sep from 2025). Founding years of NIA Jaipur (1976), GAU (1967), ITRA (2020), AIIA (2017), WHO-GCTM (2022) and the Chopra Committee (1946) are from general knowledge — please verify.
- Modern-correlation boxes (homeostasis, osteoporosis, lactation hormones, menstrual ranges, sensory pathways, attention, GCS, NREM/REM, nap studies) are teaching parallels, not equivalences.
## AyUG-KS Paper II units 17–24 — notes `note.kriya-sharir.17`–`24` + MCQ sets `ks.kriya-sharir.p2-units-17-20`, `ks.kriya-sharir.p2-units-21-24` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-ks-paper2-units-17-24.py` (content in `ks2_notes_data_1…4.py`, helpers in `ks2_notes_lib.py`). One note per y1 Paper II unit (17 haemopoietic system, 18 immunity, 19 CVS, 20 muscle, 21 adipose tissue, 22 reproductive physiology, 23 excretion, 24 special senses/sleep/dreams), each = modern physiology (Guyton-level values) + आयुर्वेदीय correlation; linked from `y1-ks2-17…24` with the matching set. The older classical notes that overlap (07 dhatu → units 17, 20, 21, 22; 08 ojas → 18; 09 mala → 23; and the concurrent Paper I-batch notes 12 upadhatu → 22, 13 indriya and 16 nidra-swapna → 24) are linked as a second item rather than rewritten. Note ids are numbered by Paper II unit, leaving 10–16 free. Every quoted line is asserted verbatim (spacing aside) against a saved witness: carakasamhitaonline Ch Su 8, 17, 21, 24, 28, 30, Vi 5, **Chi 15 (new: `sources/charaka.chikitsa.15.carakasamhitaonline.json`)**; repo Ch Su 11; Wikisource Ch Sha 2, 7, Ch In 5; Wikisource **Su Su 14 (new)**, Su Su 15, **Su Ni 3 (new)**, **Su Sha 2, 3, 5, 9 (new: `sources/sushruta.sharira.02-03-05-09.sa-wikisource.json`)**. Please check:
- **Su Su 15 numbering:** the Wikisource prose numbering restarts inside the chapter, so धातुकर्म, मलकर्म, क्षय and वृद्धि lines are cited as "सु. सू. १५ (… प्रकरण)" without a verse number; ओज = बल and बल-लक्षण keep the witness labels १५/१९, १५/२०. Printed numbering should be added after a print check.
- **Su Su 15/23 (ओज-क्षय हेतु)**: the witness is garbled (`…शोकाद्ध्य्नाआ!च्छ्रमात्क्षुधः`), so the line is given in prose (अभिघात, क्षय, कोप, शोक, ध्यान, श्रम, क्षुधा), not boxed.
- **Su Su 14** quoted with the page's OCR spaces closed (`द्र व` → द्रव, `दशा धोगामिन्य` → दशाधोगामिन्य); references 14/3, 4–5, 6, 7, 9, 10, 16, 22, 44 follow the page.
- **Su Ni 3/23** witness prints `निः स्यन्देन` (space closed to निःस्यन्देन).
- **Su Sha 9/12** witness prints `आर्तवहे` for आर्तववहे; the quote starts after that word (`तयोर्मूलं गर्भाशय…`). शुक्रवह मूल (स्तनौ वृषणौ) stated in prose from the same passage.
- **Su Sha 2/11–12** (शुद्ध शुक्र): the half-verse स्फटिकाभं… is numbered ११ and शुक्रमिच्छन्ति… १२ on the page; cited as २/११–१२.
- **Ch Sha 7/14–15** (पेशी ४००, अञ्जलि प्रमाण): Wikisource page carries bracketed footnote numbers (`[२२]`, `[२६]`) inside the mula; dropped in the quote.
- **Chakrapani on व्याधिक्षमत्व** (व्याधिबल-विरोधित्व / व्याधि-उत्पाद-प्रतिबन्धकत्व) is paraphrased in English only — no commentary witness is saved.
- **Ch Vi 8 सार** (रक्त, मांस, मेद, शुक्र) is summarised in English with references, not boxed — the carakasamhitaonline witness has the spaces stripped.
- **Judgement calls (teaching bridges, please confirm wording):** यकृत्-प्लीहा as रक्त-मूल vs adult marrow haemopoiesis; वपावहन = omentum and वृक्क-मेद ↔ perirenal/visceral fat; सुश्रुत's शब्द-अर्चि-जल सन्तान गति; रस-क्षय ↔ hypovolaemia; आर्तव as बहिःपुष्प/अन्तःपुष्प; सहज/कालज/युक्तिकृत बल ↔ innate/age-season/acquired immunity; नातिप्रसुप्त dreams ↔ REM; स्वप्न भेद ↔ memory replay; मूत्र from पक्वाशय-gata नाडी vs nephron.
- **Modern figures marked *(verify)* in the text:** ESR ranges; body-fat %; Asian-Indian BMI/waist cut-offs; WHO semen limits (2010 vs 2021 editions); Indian menopause age; middle-ear pressure gain; number of olfactory receptor genes; bladder volumes for urge/fullness; rigor-mortis timing; hypertension thresholds (JNC-7 vs ACC/AHA 2017). A physiology faculty member should check the normal-value tables in notes 17, 19, 22 and 23.
- MCQ sets: 10 questions each, answers spread a–d (set 1: a2 b2 c3 d3; set 2: a3 b2 c2 d3).
## AyUG-RS Paper II study notes `note.rs.10`–`note.rs.18` + MCQ sets `rs.rachana-sharir.set-3/4` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-rs-paper2-notes.py` (data in `rs2_notes_data_1.py`, `rs2_notes_data_2.py`, helpers `rs2_notes_lib.py`). One note per y1 Paper II unit (`y1-rs2-1` … `y1-rs2-9`: प्रमाण, कोष्ठ-आशय, सिरा, धमनी, स्रोतस्, कला, इन्द्रिय, त्वचा, मर्म), each linked from its unit with set-3 (units 1–5) or set-4 (units 6–9). Every quoted line is asserted to occur verbatim (spacing, dandas, the witness's line-break hyphens and stray `!` aside) in a saved witness: **Sanskrit Wikisource** सुश्रुत शारीरस्थान (rev 398183, `sources/sushruta.sharira.sa-wikisource.json` — the snapshot shared with the Paper I notes; my independently fetched copy matched it character-for-character after normalisation), सुश्रुत सूत्र ३५ (rev 75785, new), अष्टाङ्गहृदय शारीर ३–४ (rev 71385/71386, new), चरक शारीर (rev 332687); **carakasamhitaonline.com** चरक शारीर ७ (new, for the अञ्जलि list), विमान ५, ८, सूत्र ८, ३०. Please check:
- **Su Sha 6/16** witness reads `तावज्जवीति` (= तावज्जीवति) and `स्थिरत्वाच्छत्याच्च` (= स्थिरत्वाच्छैत्याच्च); quoted as found, अनुवाद follows the standard reading, and the note says so.
- **Su Sha 6/7** witness has OCR damage in the स्नायु-मर्म list (`आणीइ!णिइ!`) and `…शङ्खास्त्वस्थिमर्माण` (= °मर्माणि); only the अस्थि and सन्धि lines are quoted.
- **आणि (4) as वैकल्यकर**: Su Sha 6/12–13 as printed does not name आणि, but the total of ४४ needs it; the 107-table marks it †. Please confirm against Dalhana / a print.
- **मर्म प्रमाण (Su Sha 6/28–29)**: read as स्वपाणितल २९ (incl. 'गले दश यानि च द्वे' = मातृका ८ + नीला २ + मन्या २), एक अङ्गुल १६ (incl. 'स्तनपूर्वमूलम्' = स्तनमूल), २ अङ्गुल ४, ३ अङ्गुल ४, अर्धाङ्गुल ५४ (by subtraction). Both readings are marked †; the witness also prints `विद्ध्य्ङ्गुलद्वयमितं` (= विद्ध्यङ्गुल°).
- **वाग्भट रचना groups** (अ. हृ. शा. ४/४०–४४) counted as मांस १०, अस्थि ८, स्नायु २३, धमनी ९, सिरा ३७, सन्धि २०; वाग्भट puts अपाङ्ग under स्नायु (सुश्रुत: सिरा) — please confirm.
- **Ch Vi 8/117** witness (spaces stripped on the source page) prints `चतुर्विशत्यङ्गुलविशालं` (= चतुर्विंशत्य°) and a stray `]` after `द्व्यङ्गुलं`; quoted as found with spacing restored.
- **Ch Sha 7/15** अञ्जलि list is quoted from carakasamhitaonline because the Wikisource rev 332687 page omits the list (it jumps from `तर्क्यमेव` to `एतच्छरीरतत्त्वमुक्तम्`).
- **Sira avedhya table** (Su Sha 7/22): regional totals above the clavicle as printed (ग्रीवा ५६, हनु १६, जिह्वा ३६, नासा २४, नेत्र ३८, कर्ण १०, ललाट ६० 'नासा-नेत्रगत', शङ्ख १०, मूर्धा १२) do not add to the stated १६४; the अवेध्य counts do add to ५० (जिह्वा ४ = रसवहा २ + वाग्वहा २; पार्श्व २ for both sides). Table column labelled "as listed".
- **Editorial correlations** to verify by a Rachana faculty: चरक ८४ vs सुश्रुत १२० explained as a unit difference; कोष्ठाङ्ग table (नाभि = mesentery?, क्लोम disputed, वपावहन = omentum), आशय locations, कला ↔ membranes, त्वचा layers ↔ epidermal strata/dermis (layer-to-disease equations are literature proposals), धमनी (incl. sense/sleep functions) vs arteries, मर्म ↔ modern structures.
- Su Sha verse numbers are the Wikisource page's own sequential numbers (e.g. kalā 4/5–21, marma 6/3–43); some printed editions differ by one or two.
- MCQ answers in set-3/4 are spread a–d by seeded shuffle; one set-4 item ("जिह्वा counted twice") is an editorial inference from च. शा. ७/७ rather than a direct quote.

## Ashtanga Hridaya Sutrasthana 5 (द्रवद्रव्यविज्ञानीय) and 7 (अन्नरक्षा) — samhita reader chapters `ashtanga.hridaya.sutra.05/07` (8 Dec 2026)

AaptaKosha editorial, AI-drafted; built by `scripts/fixes/2026-12-ah-su5-su7.py` (layers in `ah_su57_text5.py`, `ah_su57_text7.py`, `ah_su57_important.py`). Sanskrit verbatim from **Sanskrit Wikisource** अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः ५ (rev 70767) and ७ (rev 70937), saved as `sources/ashtanga.hridaya.sutra.05.sa-wikisource.json` / `.07.…`; spacing-only normalisation (compound hyphens and split-sandhi gaps closed, virama + independent vowel rejoined as the vowel sign). Cross-checked against **GRETIL** Das–Emmerick (`sources/ashtanga.hridaya.sutra.05-07.gretil.txt`): identical for every verse after normalisation (same transcription). Su 5 = 84 numbered + 6 '+' verses (12+1, 28+1ab, 53.1+1, 61.1+1, 65.1+1, 80.1+1), Su 7 = 77 numbered + 3 (64+1, 64+2, 64+3ab); '+' verses shown as supplementary. Hindi अनुवाद + व्याख्या on every verse; 22 (Su 5) and 20 (Su 7) important shlokas carry पदच्छेद, अन्वय, शब्दार्थ, भावार्थ, परीक्षा-संकेत and a separate 🩺 clinical box. Curriculum chapters `ncism.y1.ayug-sa1.ah-su-5/7`: Sanskrit replaced by the sourced text (labels align 1:1), `meaning_en` rewritten as one English line per verse (Su 5 had Hindi text in `meaning_en` that drifted from v. ~78 onward; Su 7 English lines were generic and partly shifted). Please check:
- **Witness readings kept as found, अनुवाद follows the sense**: Su 5/10 `कण्थ` (= कण्ठ); 5/25 `औष्ट्राकम्दीपनं` (usual `औष्ट्रकं दीपनं`); 5/40 `मूर्छाय` (usual `मूर्च्छा`, compound reading unclear); 5/42 `इक्षोः सरो गुरुः` (usual `इक्षो रसो गुरुः` — अनुवाद gives both 'रस' and 'सर'); **5/62 `मध्यं` (= मद्यं — the मद्यवर्ग opening; अनुवाद notes this)**; 7/39 `द्विशश्त्रिशः` (= द्विशस्त्रिशः); 7/40 hiatus `भिन्नांशे अपि`; 7/6 `विरसाः रागाः`.
- **7/52 `आहारशयनाब्रह्मचर्यैः`** — witness reads अब्रह्मचर्य (regulated married sexual life, अरुणदत्त's sense); Charaka's त्रय उपस्तम्भ has ब्रह्मचर्य. Translated as found; please confirm wording of the exam note.
- **Chapter opening/closing prose** (अथातो… व्याख्यास्यामः / इति… अध्यायः) is not in the witness and was not supplied.
- **Importance tiers** chosen from NCISM AyUG-SA1 focus and PYQ frequency (Su 5: 1, 3, 6, 7, 14, 15, 16, 18, 19, 21, 29, 31, 32, 33, 39, 40, 52, 53, 54, 56, 57, 82; Su 7: 1, 2, 29, 30, 31, 39, 45, 46, 47, 48, 49, 52, 53, 55, 56, 57, 61, 65, 66, 73) — editorial judgement.
- **Clinical boxes** are editorial comparisons (e.g. first-flush rainwater, fluid restriction in ascites vs ORS in diarrhoea, honey HMF on heating, castor oil ricinoleic acid, circadian disruption); 7/27–28 (ताम्र/हेम चूर्ण) and पशु-मूत्र are presented as classical text only, not self-treatment.
- Differences between the earlier unsourced curriculum Sanskrit and the sourced witness (normalised, spaces/punctuation removed; mostly orthography — anusvāra vs class nasal, avagraha, `मूर्च्छा`/`मूर्छा`, `ब`/`व`; substantive ones in bold above or: 5/15 भक्त→भुक्त, 5/38 °अपहृत्→°अपहम्, 5/59 कोष→कोठ, 5/65 त्रिदोष→तद्दोष, 5/67, 7/1 प्रतिजागृतिः→प्रतिजागृविः, 7/5 श्याम°→ध्याम°, 7/25 सिन्दु°→सिन्धु°, 7/32 वरक→चणक, 7/68 स्वकालं):

```
Su 5.3: ेनाऽभिव → ेनाभिव; ाजतस्थ → ाजतेस्थ; ्गम्अन्य → ्गमन्य
Su 5.10: दहृद्कण → दहृत्कण; कण्ठशिर → कण्थशिर
Su 5.15: शाभक्त → शाभुक्त; ूर्च्छाच → ूर्छाछ; ्छाच्छर् → ्छाछर्
Su 5.16: ्णंबस्त → ्णंवस्त
Su 5.17: ्धिर्नवज → ्धिनवज
Su 5.19: िकेरोदक → िकेलोदक; पनंबस्त → पनंवस्त
Su 5.21: ःपयः,अत्र → ःपयोऽत्र
Su 5.25: ट्रकंद → ट्राकम्; ्रकंदीप → राकम्दीप
Su 5.26: श्चोतन → श्च्योतन
Su 5.27: ंहिमाश → ंहिध्माश
Su 5.32: ंनोऽमन् → ंनोमन्
Su 5.34: रहाऽरुच → रहारुच; मयान्जय → मयाञ्जय
Su 5.36: सङ्ग्र → संग्र; तुसङ्ग्र → तुसंग्र
Su 5.38: ापहृत् → ापहम्
Su 5.39: िभिःघृत → िभिर्घृत
Su 5.40: मूर्च्छा → मूर्छा
Su 5.42: विसम्भवे → विसंभवे; ्षोरसॊ → ्षोःसरोग; षोरसॊगुर → ःसरोगुर
Su 5.44: मलसङ्करा → मलसंकरा
Su 5.50: ूर्च्छास → ूर्छास
Su 5.52: धनसन्धान → धनसंधान
Su 5.58: ुक्षोफौ → ुक्शोफौ
Su 5.59: ्कोषकुष → ्कोठकुष
Su 5.62: नंमद्यं → नंमध्यं
Su 5.64: ्राऽतिन → ्रातिन
Su 5.65: रुत्रि → रुतद्दो; ुत्रिदोष → तद्दोष
Su 5.66: ्पसम्भार → ्पसंभार
Su 5.67: दराग्र → दरार्शोग्र; ेहनोगुर → ेहनीगुर; ुराऽनिल → ुरानिल; ृक्तन् → ृक्स्तन्
Su 5.69: ्याबैभी → ्यावैभी
Su 5.73: ादुर्हृद → ादुहृद
Su 5.77: द्यामार → द्यमार; द्विकशु → द्वीकशु
Su 5.78: ्यंतद् → ्यंचतद्
Su 5.79: पनंबस्त → पनंवस्त
Su 7.1: ागृतिः → ागृविः
Su 7.4: मूर्च्छा → मूर्छा
Su 7.5: ्तिश्या → ्तिध्या; ीनाऽतिर → ीनातिर
Su 7.6: राजीसीम → राजिसीम; ुदसम्भवः → ुदसंभवः; रसाराग → रसाःराग
Su 7.7: ीयसन्निभ → ीयसंनिभ
Su 7.12: ुमृण्मय → ुमृन्मय
Su 7.20: ालीसपत् → ालीशपत्; ीसपत्र → ीशपत्त्र
Su 7.21: ह्वोष्ठ → ह्वौष्ठ; ड्यंमूष → ड्यमूष
Su 7.22: ूर्च्छाध → ूर्छाध
Su 7.24: बलसङ्क्ष → बलसंक्ष
Su 7.25: िन्दुवा → िन्धुवा
Su 7.28: पत्रेऽ → पत्त्रेऽ
Su 7.32: त्थवरककङ → त्थचणककङ
Su 7.38: ितःएकध् → ितःऐकध्
Su 7.39: विशस्त् → विशश्त्
Su 7.40: ंशेऽपिम → ंशेअपिम
Su 7.41: दकाऽतिस → दकातिस
Su 7.43: रिपत्र → रिपत्त्र; लाःएरण् → लाःऐरण्; ूर्च्छित → ूर्छित
Su 7.45: पांशुपर → पांसुपर
Su 7.49: हसाऽन्य → हसान्य
Su 7.51: ्तसन्निध → ्तसंनिध
Su 7.63: तिसङ्क्ष → तिसंक्ष
Su 7.68: रासन्तोष → रासंतोष; कालेनात → कालंनात
Su 7.69: ्टसङ्कीर → ्टसंकीर
Su 7.70: ृशांसूत → ृशाम्सूत
Su 7.73: ृतांहिम → ृताम्हिम
```

## Ashtanga Hridaya Sutrasthana 9–12 in the samhita reader — `ashtanga.hridaya.sutra.09`–`12` (8–9 Dec 2026)

Sanskrit verbatim from Sanskrit Wikisource (revs 70940 / 70942 / 70943 / 70945 — the Das–Emmerick text with hyphenated compounds), spacing closed up only; cross-checked verse by verse against GRETIL (Das & Emmerick): no textual difference. The 1939 Nirṇayasāgara text (e-Vāgbhaṭa, Sushruta Project) was used as a second witness for doubtful readings only. Saved copies under `scripts/fixes/sources/`; built by `scripts/fixes/2026-12-ah-su-09-12.py` (+ `ah_su_09_12_data_1..4.py`). Hindi अनुवाद under every verse, units, tiers (8 / 9 / 9 / 13 ★ important) with पदच्छेद/अन्वय/शब्दार्थ/भावार्थ + 🩺 clinical box: AaptaKosha editorial, AI-drafted. All four chapters `full` (29 / 49 / 46 / 79 verses). Curriculum layer (`ncism.y1.ayug-sa1.ah-su-9/10/12`): templated `meaning_en` replaced by a one-line meaning per verse and `samhita_ref` pointed at the new files (Su 11 already had real lines). Please check:
- **Doubtful readings (flagged `reading_doubtful_see_review`; reader keeps the witness, anuvad follows the 1939 reading and gives the witness in [स्रोत-पाठ …]):**
  - 9/8 witness `…प्रकाशपवनात्मकम्`; 1939 `pacanātmakam` (and Aruṇadatta quotes it so) — पचन fits आग्नेय; पवन looks like a slip.
  - 10/24 witness `तुकाक्षीरी`; 1939 and the curriculum `तुगाक्षीरी` (vaṃśalocana).
  - 11/12 witness `वृद्धं शुक्तं`; 1939 and the curriculum `वृद्धं शुक्रं` — context is शुक्र-वृद्धि.
  - 12/11 witness `त्यक्तद्रव्यत्वं`; 1939 and the curriculum `त्यक्तद्रवत्वं` — पाचक पित्त loses its fluidity (द्रवत्व).
  - 12/50 witness `…हर्षणतर्पणम्`; 1939 `harṣaṇatarṣaṇam` — तर्षण (thirst) belongs to the वात-लक्षण list.
- **12/62 encoding repair:** the witness has a broken character `ताō̃ लक्षयेद्…` (= tāṃl lakṣayed); written as `तांल्लक्षयेद्…`, the only non-spacing change to the witness. Confirm against a print.
- **6 extra verses** of the Das–Emmerick text that are absent from the 1939 Nirṇayasāgara edition, kept and marked `supplementary` (`extra_verse_not_in_1939_edition_see_review`): 10/26+1 (वृक्षाम्ल… अम्ल-गण), 10/39.1+1, +2, +3 (रस-क्रम for वात / पित्त / कफ), 10/40+1 (द्विक रस-संयोग = १५ की गणना), 11/31+1 (मज्ज-शुक्र रोग चिकित्सा). Decide whether students should see them.
- **Curriculum file vs witness (curriculum Sanskrit is unsourced, not edited):**
  - Su 9: 9/7 curriculum drops `सूक्ष्म` (`…विशदरूपगुणोल्बणम्`); 9/10 `जगत्येवनौषधम्` (lost म्); 9/11 `ऊर्ध्वगतं` for `ऊर्ध्वगमं`; 9/13 `तद्वदेवाष्टधा मतम्` for `तदेवं मतमष्टधा`; 9/16 `सम्भवन्त्यपि` for `संभवत्यपि`.
  - Su 10: 10/13 `वलिम्` for `वलीम्`; 10/21 drops `सः` (`शीलितोऽति` for `शीलितः सोऽति`); 10/22 `अक्षोड` for `अक्षोट`; 10/24 see above; 10/26 `राजतं` for `रजतं`; 10/27 `बिडं … शीसं` for `विडं … सीसं`; the 5 extra verses are not in the curriculum file. Also anusvāra/ṅ-ñ spellings and verse-line breaks (not listed).
  - Su 11: 11/6 `कामित्व` (= the witness's own variant 11.6av) for `कामत्व`; 11/12 see above; 11/13, 11/31 `बस्ति` for `वस्ति`; 11/19 `अस्थनि … अस्थनं` for `अस्थ्नि … अस्थ्नां`; 11/22 `सास्त्रम्` for `सास्रम्`; 11/40 `दुःच्छायो` for `दुश्छायो`; stray commas in 11/2, 5, 26, 27, 29, 32, 36, 44; 11/31+1 not in the curriculum file.
  - **Su 12 restructured:** the curriculum file regroups 10–31 (पाचक pitta and the five pitta / five kapha subtypes split into one line each, e.g. its 13 `आमाशयस्थं तु रञ्जकम्…`, 19 `रसनास्थायी … बोधकः`, 20 `शिरस्थ… तर्पकः`, which are prose paraphrases rather than the verse text), runs about +1 to +4 ahead of the witness from 44 onwards, and lacks witness 74–77. The samhita file follows the witness numbering; the curriculum file keeps its own numbering and only its `meaning_en` was rewritten. A later pass should re-align or retire the curriculum Sanskrit for Su 12.
- Internal cross-references in the study notes are AH-only and checked against the witness: a Su 10 clinical box → सू. १२/७८ (द्विषष्टि भेद + त्रिषष्टि स्वास्थ्य), 12/12 clinical → सू. ११/३४ (कायाग्नि-अंश in धातु). No Charaka/Sushruta parallels quoted.
- Sarvāṅgasundarī / Āyurvedarasāyana translation for unimportant verses not added.

## Ashtanga Hridaya Sutrasthana 6 (अन्नस्वरूपविज्ञानीय) and 8 (मात्राशितीय) — samhita reader + curriculum realignment (9 Dec 2026)

Built by `scripts/fixes/2026-12-ah-su-06-08.py` (editorial layers in `ah_su6_data.py`, `ah_su8_data.py`). Sanskrit verbatim from **Sanskrit Wikisource** rev 70935 (Su 6) / 70939 (Su 8), Das–Emmerick text, snapshots in `sources/ashtanga.hridaya.sutra.06|08.sa-wikisource.json`; **GRETIL** Das–Emmerick (excerpt `sources/ashtanga.hridaya.sutra.06-08.gretil.txt`) matches it character-for-character after normalisation; **e-Vāgbhaṭa** (`sources/ashtanga.hridaya.sutra.06-08.e-vagbhata.json`) consulted for doubtful places. Only hyphens/word-gaps closed up. Su 6: 172 numbered + 14 supplementary ('+') lines, 26 important; Su 8: 54 + 55ab + 55 + 1 supplementary, 24 important. Hindi अनुवाद on every entry, पदच्छेद/अन्वय/शब्दार्थ/भावार्थ/🩺/exam cue on important verses, curriculum meaning_en — all AaptaKosha editorial, AI-drafted. Please check:
- **Su 6/13** witness (Wikisource and GRETIL alike) reads `स्पर्शो शीतो` — grammatically स्पर्शे शीतः ("cold to touch") is expected; kept as found, पदच्छेद gives स्पर्शे with the witness reading in brackets. e-Vāgbhaṭa shows that half-line only as a dash, so no third reading is available.
- **Su 6/42 encoding**: Wikisource and GRETIL both print `एकयोनीō̃ लघून्` (a Latin ō + combining tilde, conversion artefact); repaired to `एकयोनींल्लघून्` following e-Vāgbhaṭa `ekayonīṃl laghūn`. This is the only non-spacing change to the Sanskrit (flagged on the verse).
- **Su 6/16+1 `जूर्णाध्मानकरा`**: meaning of जूर्णा uncertain (commonly taken as a millet, ज्वार); the अनुवाद says so in brackets. Please confirm against Aruṇadatta/Hemādri.
- **Su 6 curriculum half-verse shift**: the old unsourced Sanskrit in `ncism.y1.ayug-sa1.ah-su-6` ran half a verse behind the witness from v26 (e.g. its v26 began `मण्डपेयाविलेपीनामोदनस्य…`, which is the second half of witness 26); 86 of 172 verses disagreed. The curriculum Sanskrit is now realigned verse by verse to the witness (owner-approved), the 14 '+' lines are listed as `supplementary_verses`, and every filler meaning_en is replaced by a one-line English meaning. Su 8 curriculum text realigned likewise (v55 = witness 55ab + 55c–f; 16.1+1 supplementary).
- **Su 8/55 numbering**: the witness numbers the closing stanza 55ab, 55c, 55d, 55e, 55f (Wikisource shows `५५अब्` etc., a transliteration artefact); the reader keeps 55ab (half verse) and 55 (c–f, the शिखरिणी stanza on आहार-काल).
- **Parallel reference** in the 6/5 exam cue (च. सू. २७ शूकधान्य वर्ग) checked against the saved Ch Su 27 Wikisource snapshot; no other cross-text references are asserted.
- **Editorial 🩺 correlations** (pigmented rice, barley β-glucan, pulses and flatulence, overeating/dyspepsia, hunger-cue eating, etc.) are comparisons, not translations; a Swasthavritta/Dravyaguna faculty member should check wording.

## Ashtanga Hridaya Sutrasthana 13–15 in the samhita reader + Su 4 text fixes + importance tiers for Su 1–4 (9 Dec 2026)
AaptaKosha editorial, AI-drafted; applied by `scripts/fixes/2026-12-ah-su13-15.py` (layers in `ah_su13_data.py`, `ah_su14_data.py`, `ah_su15_data.py`, `ah_su01_04_tiers.py`). Sanskrit from **Sanskrit Wikisource** revs 70946 (Su 13), 70948 (14), 70949 (15), 70766 (4) — saved as `sources/ashtanga.hridaya.sutra.NN.sa-wikisource.json`; verse boundaries from **GRETIL** Das–Emmerick (excerpt `sources/ashtanga.hridaya.sutra.04-13-15.gretil.txt`, Devanagari in `…04-13-15.verses.json`) because the Wikisource pages mix variant-reading lines (and their run-on continuation lines) into the text and print Su 15/43, 45 as quarter-lines. Every verse is asserted to occur letter-for-letter in the Wikisource main text; spacing-only normalisation (hyphens and split-sandhi gaps closed, so word-final consonants join the next word: `दोषान्पञ्चधा`). Su 13: 41 numbered + 13 supplementary ('+') verses, 14 ★; Su 14: 37, 12 ★; Su 15: 47, 13 ★. All marked `full`. Please check:
- **Old curriculum Sanskrit (unsourced) vs witness** — replaced in `ncism.y1.ayug-sa1.ah-su-13/14/15.json`. Real reading differences: **Su 13** v3 (old text dropped a `न` and had द for ग), v11, v12, v26, v29 (old `…ः` / missing `र्`/`स्तां`); **Su 14** v2 `बृहत्त्वाय` (old `गुरुत्वाय`), v3–4 were split one half-line off (old v3 began `स्नेहनं…`; witness v3 = `देहस्य भवतः प्रायो भौमापम्…`), v9/v30 वस्ति (old बस्ति), v14 `बलाधिकान्` (old `बलादिकान्`), v15 `अल्पबलैर्नरान्` and `बृंहयेत्` (old `बृहयेत्`), v29 `अतिकार्श्यं भ्रमः` (old `अतिकायभ्रमः`), v31, v33; **Su 15** v4/v45/v46 were split off by a quarter-line (old v4 began with the end of v3; old v45 lacked its last quarter). English meanings rewritten for those verses; Su 13's 41 identical filler meanings ("This verse presents a classical principle…") replaced by one real line per verse. Supplementary '+' verses are in the reader only, not added to the curriculum chapter.
- **Su 4 fixes** (reader + curriculum): v7 lacked `योजनाद्वयम्`; v16 read `हृद्रुनन्यास्तम्भा रुचिभ्रमाः` for `हृद्रुङ्मन्यास्तम्भारुचिभ्रमाः` (anuvad already had अरुचि); v32 `इन्द्रियौपशमः` → `इन्द्रियोपशमः`; v34 `विधिरेषः` → `विधिरेष` (curriculum too). Not changed: बस्ति in v4, v5, v21 (witness वस्ति — spelling only). The witness's supplementary verse **4/2+1** is not in the Su 4 reader file (legacy file kept as is) — add if wanted.
- **Su 15/45** GRETIL reads `कुटरणा`; the Wikisource line next to it carries the variant `कुटरणी`. Reader follows the main text (`कुटरणा`).
- **Drug identities** in [brackets] in Su 15 (e.g. मिशि, कृतवेधन, तार्क्ष्यशैल = रसाञ्जन, त्रुटि = एला, पृथ्वीका, चण्डा) follow common teaching usage; several are disputed — please verify against a dravyaguna reference.
- **Importance tiers** (Su 1: 12, Su 2: 8, Su 3: 10, Su 4: 8; Su 13–15 as above) are an editorial judgement from NCISM syllabus weight and PYQ frequency; a few Su 1–4 anuvad lines were replaced by more literal ones (`a=` in the tiers file).
- **Parallel references** in the परीक्षा-संकेत boxes were checked against saved witnesses and given exact locators: च. सू. १/४४, १/५४, १/५७, १/५९–६१, ५/८५–८९, ७/३–४ (13 वेग, no कास, with उद्गार), ७/२६–२७, ९/३, ९/४, १६/२०, २०/१३, १६, २०, २१/३, २२/४, २२/९–१०, २२/१८, २२/३४–३५, २५/४० (`बस्तिर्वातहराणां`), च. सू. ४ जीवनीय (10 drugs); च. नि. ८/२३; च. वि. ८/९५–१००; च. शा. २/४६ (Wikisource rev 332687); सु. सू. १/७, १४/१०; internal अ. हृ. सू. १/१४, १/२०, २/१९, ४/३५, १३/३३–३५, १९/४५, २०/१ (GRETIL). **Dropped** (no saved witness): सुश्रुत ऋतु-क्रम (Su 3/1 note), सु. सू. २१ (क्रियाकाल), सु. सू. ३८ (आरग्वधादि/सालसारादि/वरुणादि, three notes), च. क. १ (मदनकल्प), भावप्रकाश अभाव-वर्ग, and "चरक के पञ्चकर्म में अनुवासन…(और सुश्रुत)" — the Su 14/5 note now just lists वाग्भट's पञ्चविध शोधन from the verse itself.
- Clinical (🩺) boxes are comparisons for study, not treatment advice; the obesity/leanness and meat-as-brimhana boxes in Su 14 especially should get a clinician's read.

## Kriya Sharir Paper I ch 5 — पित्त दोष, folded into `note.kriya-sharir.03-vata-pitta-kapha-bheda` (format v2, PR #1, 9 Dec 2026)

AI-drafted study note, first shown as the format sample `…05-pitta-dosha.sample-format` (now removed). The full पित्त chapter
replaces the body of `note.kriya-sharir.03-vata-pitta-kapha-bheda`; the वात and कफ five-type tables of the earlier version are
kept (translated to English) as section 12 until their own chapters are written. Infographics
`ks-05-pitta-types` (redrawn in `scripts/note-images/build.py`, all five types in red/orange shades), `ks-05-pitta-gunas`
(redrawn, red/orange) and `ks-05-agni-pitta` (unchanged). Needs expert review.

श्लोक quoted, by source (all re-checked line by line on 9 Dec 2026 against saved copies; extracts marked … checked too):
- sa.wikisource (saved: `scripts/fixes/sources/ashtanga.hridaya.sutra.01|12.sa-wikisource.json`, `ashtanga.hridaya.sutra.11.sa-wikisource.json`,
  `sushruta.sutra.16-30.sa-wikisource.json`): अ. हृ. सू. १/११ पित्त line, ११/२–३ (पित्त part), ११/७, ११/१६, १२/२, १२/१०–१४;
  सु. सू. २१/५, २१/६–७ extracts, २१/९ extract, २१/१० extracts, २१/११.
- carakasamhitaonline.com (saved: `charaka.sutra.01|12.carakasamhitaonline.json`, existing `charaka.sutra.18|20…`): च. सू. १/६०,
  १२/११ (full), १८/५०, २०/१५ extracts; च. सू. २०/१४ and २०/१६ used in prose only.
- Mechanical cleanup only (spacing): Wikisource sandhi gaps/hyphens closed up; Suśruta OCR hyphens closed (`य-कृत्प्लीहानौ`,
  `द्र वं`, `अभ्यङ्ग-परिषेक`, `क्रियाद्र व्याणां`); missing word spaces added in carakasamhitaonline text. One stray comma removed in
  the अ. हृ. सू. ११/२ box (`…अविकृतः, पित्तं…` → no comma, as in the source).
- New in v2: हिन्दी अनुवाद in every SHLOKA box; पदच्छेद + अन्वय for the important verses (सु. सू. २१/५, अ. हृ. सू. १२/२, ११/२–३,
  च. सू. १२/११, अ. हृ. सू. १२/१०–१२, १२/१३–१४). पदच्छेद follows the Wikisource sandhi split; अन्वय and अनुवाद are AaptaKosha
  editorial (AI-drafted) — please check. In ११/२–३ the word अविकृतः grammatically qualifies वात of v.1–2; the अन्वय reads it with पित्त
  (noted in the box).

Open items (carried over):
- **App AH Su 12 vv 10–16 (`ncism.y1.ayug-sa1.ah-su-12`) do not match the standard text** of the five-पित्त passage (half-line
  `पित्तं पञ्चात्मकं तत्र` missing; रञ्जक/साधक/आलोचक/भ्राजक lines reworded and split). The note quotes Wikisource (12/10–14).
  App numbering after v9 also runs ahead of Wikisource.
- अ. हृ. सू. १२/११: Wikisource (and the reader) read `त्यक्तद्रव्यत्वं`; the 1939 Nirnayasagara print and the curriculum have `त्यक्तद्रवत्वं`
  (see the AH Su 9–12 entry above), used in the note because the gloss "gives up liquidity" depends on it.
- `charaka.sutra.12` v12.011 is truncated with "…" and reads `मरीचिरूवाच` (should be `मरीचिरुवाच`); the note quotes carakasamhitaonline.
- Suśruta Sū 21/9–10 on Wikisource has OCR errors; only clean extracts are quoted.
- Teaching lines cited without a verse: निरुक्ति `तपति इति पित्तम्`; पित्त = अग्नि + जल; आधार–आधेय reading of च. सू. १२/११; the घृत
  example; per-type specific गुण of रञ्जक/साधक/आलोचक/भ्राजक; reconciliation of रञ्जक site.
- Exam marks: topics 4–8 share 26 marks (merged cell in NCISM Table 2) — confirm against the official PDF.
- Section 12 (वात/कफ types): sites and actions from अ. हृ. सू. १२/४–९, १२/१५–१८ as in the earlier note; the gloss of त्रिक and the
  modern comparisons are editorial.
- PYQ: no question in the saved AIAPGET 2024 sets matches पित्त दोष, so the note carries no PYQ line.

## Kriya Sharir Paper I ch 3 — त्रिदोष, now the body of `note.kriya-sharir.02-tridosha` (format v2, PR #1, 9 Dec 2026)

Restyled (style v2) Tridosha note from branch content/bams-notes (d0f6d3f), first shown as `…03-tridosha.sample-format` (now
removed); it replaces the earlier short body of `note.kriya-sharir.02-tridosha`. Infographics `ks-03-tridosha-zones` and
`ks-03-ritu-dosha-cycle` (colours checked: वात blue, पित्त red, कफ green).

- श्लोक re-checked line by line on 9 Dec 2026: अ. हृ. सू. १/७–११, १/१५, ३/४, १२/१–३, १२/२५–२७ (app numbering; Wikisource २५–२८),
  १३/२३–२४, १३/२७ against sa.wikisource (saved `ashtanga.hridaya.sutra.01|03|12|13.sa-wikisource.json`) and the app data;
  अ. हृ. सू. ११/२४ (Wikisource); च. सू. १/४४, १/५९–६१ (carakasamhitaonline + app), च. सू. १७/११७, च. चि. १५/९–११ (carakasamhitaonline).
- अ. हृ. सू. १२/२५–२८: quoted from the Wikisource witness now in the reader (`ashtanga.hridaya.sutra.12`, `ओषधिभिः`/`ओषधिभिश्च`, numbering
  २५–२८); the older curriculum text (`ncism.y1.ayug-sa1.ah-su-12`) reads `ओषधीभिः` and numbers it २५–२७.
- अ. हृ. सू. १३/२७: Wikisource `संपृक्ता`, note (app) `सम्पृक्ता` — anusvāra spelling only.
- New in v2: हिन्दी अनुवाद in every SHLOKA box; पदच्छेद + अन्वय for अ. हृ. सू. १/७, १/८, १/११, १/१५, १२/१–३, च. सू. १/४४
  (AaptaKosha editorial, AI-drafted).
- PYQ line: AIAPGET 2024 Q46 (`aiapget.2024.ayurveda.01.q046`, वात प्रकोप in वर्षा ऋतु) — from the repo's saved paper only.
- Clock-hour दोष timings (6–10/10–2/2–6) are flagged in the note as a modern approximation, not a classical quote.

## MCQ explanations — AIAPGET, AH Su 1–3 revision, Charaka Su 2–12 revision (Dec 2026)

AaptaKosha editorial, AI-drafted Dec 2026, expert review pending. 329 questions had no `explanation_hi`; each now has a 1–3
sentence English explanation (Sanskrit terms in Devanagari, content rules) that justifies the keyed answer and cites the
Samhita/sthana/chapter; where the verse is in the repo it is quoted and added to `refs`. No answer key was changed.
The schema has only `explanation_hi` and no per-question review field, so keys in doubt say so inside the explanation
("on the review list") and are listed here. Drafting tables: `scripts/fixes/2026-12-mcq-explanations-*.py`.

### Keys in doubt (key kept)

| question_id | keyed answer | suspected answer | reason |
|---|---|---|---|
| `aiapget.2024.ayurveda.01.q057` | Durva | ambiguous (Durva is arguably in the gana) | च. सू. ४ प्रजास्थापन names शतवीर्या, सहस्रवीर्या, which Chakrapani reads as white/blue दूर्वा. NTA final key kept. |
| `aiapget.2024.ayurveda.02.q061` | Affliction of Revatigraha | Tridosha vitiated breast milk | Standard teaching explains क्षीरालसक by milk vitiated by all three दोष; check the Kashyapa passage NTA relied on. |
| `aiapget.2024.ayurveda.02.q082` | Amla Vipaka | ambiguous (Katu also) | च. सू. २६/६१–६२: कटु विपाक "शुक्रहा", अम्ल विपाक "शुक्रनाशन" — both reduce शुक्र; the key matches the literal word. |
| `aiapget.2024.ayurveda.02.q101` | Proximal part | Antrum / pylorus | Standard surgery texts give the distal stomach (antrum/pylorus) as the commonest site; proximal rise is a Western trend. |
| `aiapget.2024.ayurveda.01.q044` | (A), (B) and (C) only | check statement B | B says commonest age 3–5 years; Park gives preschool / 6 months–3 years. NTA final key kept. |

### AIAPGET explanations whose classical citation is not in the repo (please check the chapter/verse)
q004 (Kashyapa राजस सत्त्व incl. यक्ष), q009 (क्षिप्र मर्म as quick-killing), q010 (प्रतिमर्श times, अ. हृ. सू. २०),
q027 (Rasa Tarangini 49 : 24), q030 (Chakradatta सिंहनाद गुग्गुलु — which statement is false), q041 (Bhavaprakasha season fish),
q050 (Kashyapa स्तनकीलक / लेहन), q058 (Kashyapa क्रिमि आशय), q062 (अरिकीलक), q076 (सु. चि. ४ षड्धरण), q078 (च. चि. ५ तैल पञ्चक),
q083 (एकायाम = अर्दित, अ. हृ. नि. १५), q087 (शिरोविरेचन अतियोग list, च. सि.), q103 (पुष्पकासीस अञ्जन, अ. हृ. उ.),
q109 (बला तैल in नासानाह, सु. उ.). Modern-science items cite standard textbooks (Park, Khurana, Harrison) by name only.

### AH Su 1–3 revision sets (56 explanations)
All keyed answers match the repo verses; no key in doubt. Refs that pointed at a neighbouring verse were corrected so the
source preview matches the explanation: AH2 q18 (२/३४ → २/३५ सन्दिग्धनाव), AH3 q2 (→ ३/२), q4 (→ ३/७), q5 (→ ३/८, १०, १२),
q6 (→ ३/१८), q7 (→ ३/१९), q10 (→ ३/४२, ४४), q11 (→ ३/४५, ४७); extra verses added to AH2 q2, q14 and AH3 q1, q9, q14.
Wording to check: AH3 q15's keyed option adds "देश/प्रकृति" to ३/५७, which speaks only of ऋतु; AH3 q7's option names धूम,
which ३/१९ covers only under "वमननस्याद्यैः".

### Charaka Su 2–12 revision sets (201 explanations)
All keyed answers are supported by the repo verses; no key in doubt. Ch. Su. 12/8 and 12/13 are truncated ("…") in the repo
witness, so those explanations quote carakasamhitaonline.com (checked 9 Dec 2026). Please check:
- Option wording (key unchanged): Ch5 q17 keyed option glosses `अनृजु` as "अनृजु नहीं"; the text (च. सू. ५/७५) means tongue
  scrapers should be blunt **and curved** — the option should read "अतीक्ष्ण और अनृजु (मुड़े हुए)". Ch12 q04's keyed list omits
  `शुषिर` from १२/७. Ch3 q11's keyed triad प्रलेप/प्रदेह/आलेप is Sushruta's (सु. सू. १८), not Charaka's own wording.
- Questions that test the app rather than the text (suggest rewriting): Ch3 q14 (self-treatment policy), Ch3 q15 (content id
  `charaka.sutra.03`), Ch12 q20 (prose vs verse), and the "which verse number" items Ch5 q09, q11, q13, q15, q20 and Ch4 q12.
- Fixed stray characters in option text (no key change): Ch3 q11 `प्रलেপ` (Bengali) → `प्रलेप`; Ch5 q14 `בלבד` (Hebrew) → `मात्र`.
- Refs: Ch5 q10 pointed at ५/३८ (excess smoking); now ५/३७ (सम्यक् धूमपान). Extra verses added where the explanation cites them.
- Question ids in Ch 2, 3, 4, 11 and 12 sets lack the `.revision` segment (`charaka.sutra.03.q11`); left as is.

## MCQ explanations — AIAPGET 2022 and 2025 papers + six new 2024 questions (PR #2, Dec 2026)

AaptaKosha editorial, AI-drafted Dec 2026, expert review pending. Merging main into PR #2 brought in the rule that every MCQ
needs `explanation_hi`; the PR's 149 new questions had none (2022: 31 + 34, 2024: 2 + 4 incl. the two NTA-dropped Qs,
2025: 37 + 41). Each now has a 1–3 sentence explanation in the same style as the 2024 set. No answer key was changed; the two
dropped questions (`aiapget.2024.ayurveda.02.q067`, `q068`) say they are not scored and quote Charaka for reference.
Drafting table: `scripts/fixes/2026-12-mcq-explanations-aiapget-2022-2025.py` (applied with `2026-12-mcq-explanations-apply.py`).
Verses quoted from the repo and added to `refs`: अ. हृ. सू. २/७, ३/२६, ४/२, ७/६०, १३/१७–१८; च. सू. २/१८, ५/५७, ५/६७–६८;
शा. पू. १/२८–२९; शा. म. १/३७, ९/१७४, १०/३, १२/१६४–१६५; शा. उ. ६/२३–२४.

### Keys in doubt (key kept)

| question_id | keyed answer | concern |
|---|---|---|
| `aiapget.2022.ayurveda.02.q119` | 2020 | The NCISM Act is of 2020, but the commission was notified in 2021. |
| `aiapget.2022.ayurveda.02.q095` | Pelvic | "Most dangerous" appendix position is taught both ways (pelvic vs retrocaecal/retroileal). |
| `aiapget.2022.ayurveda.02.q115` | R explains A | R lists t-test conditions; whether that "explains" a paired-t assertion is arguable. |
| `aiapget.2022.ayurveda.02.q066` | R explains A | The reason's wording (श्रमज ज्वर, कटि दौर्बल्य) was not found in a checked passage. |

### Explanations resting on NTA's key, citation not checked against a saved text (please verify chapter/verse)
2022 P1: q012 (तन्त्रशील as अर्थाश्रय), q019 (गरागरी = जीमूतक, फल–पुष्प), q031 (आमलकी in प्रदर), q033 (पक्व मूषा),
q044, q056, q058 (असृजा = अप्रजा), q060. 2022 P2: q065 (Kashyapa अरिकिलिका क्षारसूत्र), q072, q084 (शुक्ति मात्रा),
q087, q089, q090, q097, q102, q104, q107. 2025 P1: q007, q013, q014, q027 (सुधानिधि = रसपुष्प), q031 (RRS storage line),
q035, q049, q051, q054 (Bhela कलल), q059, q060 (कोलास्थि). 2025 P2: q061, q064, q069, q074, q084, q086, q088 (बस्तिदाता दोष
count), q096, q097, q101, q103 (18 अङ्गुल), q104, q108, q111. Modern-science items cite standard textbooks by name only.

### Not fixed here: garbled OCR of the Hindi instruction line left inside English prompts
`aiapget.2022.ayurveda.01` q004, q008, q045, q059 and `aiapget.2022.ayurveda.02` q064, q066, q069, q087, q102, q108, q115
carry a line like "Ae at ees feu mee :" (Tesseract reading the Hindi block as Latin). It should be removed from `prompt_hi`.

## Audit 2 fixes — AIAPGET text, AH Su 4 title, Kriya Sharir titles (PR fix/audit-2, 9 Dec 2026)

Script: `scripts/fixes/2026-12-audit2-pyq-text.py` (idempotent). No answer key, option order, option id or question id changed.

### NTA misspellings kept verbatim, marked [sic]
The paper's own spelling is kept and "[sic]" is added right after the word, in `prompt_hi` / option `text_hi` only:
approrpriate (2025 P1 ×2, incl. q004), Ashantga (2025 P1), admistered (2025 P1), Gynacium (2025 P1), Oxydation (2025 P1),
Premordial (2025 P1), augustifolia (*Curcuma angustifolia*, 2025 P1 q015), commense (2025 P2), Adepocere / adepocere (2024 P1),
Motling (2024 P1), accomodative, depect, Erruption, Homoepathy, persistantly (2024 P2), Milliare (*Panicum miliare*, 2022 P1).
Found by a dictionary pass over all six AIAPGET files; Sanskrit transliterations were not touched.
To check against the page images: whether "tunial layer" (2025 P2) and "ttest" (2022 P2 q115) are NTA's spelling or OCR;
both left as they are.

### OCR artefacts removed (not paper text)
- The garbled Hindi instruction line ("Ae at ees feu mee :", Tesseract reading the Hindi block as Latin) cut from the end of
  12 prompts: 2022 P1 q004, q008, q045, q059; 2022 P2 q064, q066, q069, q075, q087, q102, q108, q115. This closes the
  "Not fixed here" item of the PR #2 section above (q075 was missing from that list).
- 2022 P1 q045: three garbled Devanagari glosses "(afeacard)", "(fawafeacaie)", "(HeT@4ed)" removed (they stood for the
  Sanskrit terms already given in Latin just before them).
- 2022 P1 q054 option: "eastem" → "eastern" (OCR rn→m).

### Key kept, for faculty check: `aiapget.2025.ayurveda.01.q004` (Sushruta, ओज)
NTA final key: **B / o2 — both statements incorrect**. Kept. Concern: Statement I reads "Ojas is the सार of शुक्र".
Sushruta (सु. सू. १५) defines ओज as "रसादीनां शुक्रान्तानां धातूनां यत् परं तेजः" — the essence of all dhatus from रस
*to* शुक्र — so on Sushruta's wording Statement I is incomplete rather than plainly wrong, and an external reviewer flagged
that a student could reasonably mark it correct (verse number not re-checked against a saved Sushruta text). Statement II (सन्धिविश्लेष as a sign of ओजःक्षय) is
wrong for Sushruta, who lists सन्धिविश्लेष under ओजोविस्रंस. If faculty read Statement I as acceptable, the answer would be
C (I correct, II incorrect). The app follows NTA's final key; the explanation already states the reasoning.

### Titles
- `ashtanga.hridaya.sutra.04`: title was a Hindi paraphrase ("रोगों की उत्पत्ति को रोकने वाला अध्याय"); now the chapter's own name
  like the other 14 AH chapters: title_hi "रोगानुत्पादनीय अध्याय", title_sa "रोगानुत्पादनीयोऽध्यायः", title_en
  "Rogānutpādanīya Adhyāya" (the colophon in the file reads "रोगानुत्पादनीयो नाम चतुर्थोऽध्यायः"). Registry updated.
- `note.kriya-sharir.03-vata-pitta-kapha-bheda` was titled "Chapter 5: Pitta Dosha" under a URL numbered 03: "Chapter 5" was the
  NCISM topic number, "03" the app's file order. The body (पित्त in full + five types of वात and कफ) matches the slug, so the
  content_id/URL is kept (bookmarks and progress depend on it) and the title now says "Dosha Bheda: Pitta Dosha … (NCISM Topic 5)".
  Same for `note.kriya-sharir.02-tridosha` ("Chapter 3" → "NCISM Topic 3"). H1s in the bodies changed to match.

## `note.kriya-sharir.25-vata-dosha` — Kriya Sharir, Chapter 4: वात दोष (added 11 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending.
NCISM node `y1-ks-4` now lists this note first; the older combined note `note.kriya-sharir.03-vata-pitta-kapha-bheda` stays linked.

- **Verses quoted (13 boxes)**, each line checked against saved copies in `packages/content/scripts/fixes/sources/` (spacing,
  hyphens and Wikisource's split sandhi closed up only): सु. सू. २१/५; अ. हृ. सू. १२/१, १/११ (अंश), ११/१–२ (अंश), १२/४–५,
  १२/६–७, १२/८, १२/९, ११/५–६, ११/१५ (sa.wikisource); च. सू. १/५९, च. सू. १२/४ (parallel), च. सू. १२/८ (अंश) (carakasamhitaonline.com).
- **For the reviewer:**
  - अ. हृ. सू. १२/५ — Wikisource gives a variant reading "नासा-नाभि-गलांश् चरन्" (१२.५dv); the note uses the main text "चरेत्".
  - अ. हृ. सू. ११/५ — the first one and a half lines are मल functions, not वात वृद्धि; the note says so in the अनुवाद. Check the split.
  - अ. हृ. सू. ११/१–२ is quoted as an extract ending "अनुगृह्णात्यविकृतः …" (the rest of ११/२ is about पित्त).
  - च. सू. १२/८ is quoted only up to "भवत्यकुपितः" (normal कर्म); the कुपित part is left out.
  - Hindi अनुवाद of च. सू. १२/८ ("स्थूलाणुस्रोतसां भेत्ता" as "making the channels") and of "गन्धन" (सु. सू. २१/५) are editorial readings.
- **Not added (unverified, no saved source):** सुश्रुत's five वायु, सु. नि. १ (प्राण, उदान, समान, व्यान, अपान per सुश्रुत, with
  differences in sites). Add once a Wikisource/verified copy of सुश्रुत निदानस्थान 1 is saved.
- **Editorial, not classical:** "directions of movement" KEY box, mnemonics, the गुण → function table, MCQs, and the 🩺 modern
  correlations (marked tentative). No AIAPGET PYQ in the repo's saved papers matched this topic, so no PYQ line.
- **Infographic:** `apps/web/public/notes/img/ks-04-vata-types.svg` + `.png` (built by `note-images/build.py`, वात in blue shades).

## Madhava Nidana 13–17 in the samhita reader — `madhava.nidana.13`–`17` (11 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted**, expert review pending. Sanskrit from Sanskrit Wikisource माधवनिदानम् rev 75848
(saved copy `scripts/fixes/sources/madhava.nidana.13-17.sa-wikisource-rev75848.txt`, checked identical to the live revision on
11 Dec 2026); built by `scripts/fixes/2026-12-madhava-13-17.py` + `madhava_13_17_data.py`. Spacing and the obvious OCR fixes
listed below only (each also in the chapter's provenance file); no rewording. Hindi अनुवाद under every verse; tiers, and for
important verses पदच्छेद / अन्वय / शब्दार्थ / भावार्थ; अध्ययन-टिप्पणी; 🩺 clinical notes marked tentative. No मधुकोश text is in the
repo, so unimportant verses carry the Hindi अनुवाद only and no classical टीका is attributed. Parallels are given at chapter level
only (no verse numbers). Linked from `y2-rn-paper2`. Please check:

### Ch 13 स्वरभेदनिदानम् — 5 verses (5 important)
- **OCR fixes:** 13/1 `अत्युच्चभाषण विषाध्यय नाभिघात` joined; 13/3 `कफरुद्धकण्ठःस्वल्पं`, `सर्वात्मकेभवति` spaced; 13/4
  `क्षयमाप्नुयाच्चवागेष` spaced; **13/4 `अन्तर्गतरस्वरम्` → `अन्तर्गतस्वरम्`** (stray र removed — the only letter-level change; confirm in print).
- 13/1 `विषाध्ययन` is read as विष + अध्ययन (poison; [loud] recitation). Confirm the split.
- 13/4 `धूप्येत वाक्` translated "वाणी धूमायित-सी" (traditional reading) — confirm.
- 13/2 opens with the half-line listing the six types (`वातादिभिः पृथक् सर्वैर्मेदसा च क्षयेण च`); Wikisource numbers it with 2, kept.
- Parallel: सु. उ. ५३ (स्वरभेदप्रतिषेध) given as a chapter reference — confirm the chapter number.
- 🩺 tentative: dysphonia / laryngitis / vocal nodules (13/1); chronic or tubercular laryngitis, laryngeal growth (13/4).

### Ch 14 अरोचकनिदानम् — 4 verses (3 important, 1 unimportant)
- **OCR fixes:** 14/3 `अरुचिश्चत्रिदोषजे` spaced; 14/4 stray marks `पवनेनै` → `पवनेन`, `बहुलैं` → `बहुलं`, `श्लेष्मात्मकैं` → `श्लेष्मात्मकं`.
- **Possibly missing line (flagged 14/2):** printed Madhava Nidana is understood to describe the कफज अरोचक's mouth-taste (माधुर्य etc.)
  between the पित्तज line and the शोक-भय line; this Wikisource copy has no such line. Nothing added — check against a print and
  add from a citable source if present.
- 14/2 + 14/3 form one sentence (14/3 is a half-verse in the source numbering); अनुवाद is split across both.
- 14/4 (a second description of the types, marked unimportant) — parallel सु. उ. ५७ (अरोचकप्रतिषेध) given as a chapter reference; confirm.
- `मनोघ्न` (14/1) read as "मन को अप्रिय"; `परिहृष्टदन्तः` as दन्तहर्ष. 🩺 tentative: anorexia; stress/depression-related loss of appetite.

### Ch 15 छर्दिनिदानम् — 15 verses (13 important, 2 unimportant)
- **OCR fixes:** 15/7 `सतिक्तंधूम्रं` spaced; 15/9 `सान्द्रो ष्णरक्तं`, 15/13 `क्रिमिहृद्रो गतुल्येन`, 15/15 `हृद्रो गस्तमकश्चैव` joined;
  15/12 `चविभावयेच्च` spaced; 15/14 `असाध्यौं` → `असाध्यां` (OCR ौं).
- **Witness kept, editorial reading differs (flagged `reading_doubtful_see_review`):**
  - 15/11 `तयाऽदितः` — पदच्छेद/अनुवाद read `तया अर्दितः` (reph apparently lost in OCR).
  - 15/15 `कासश्वासोऽज्वरो` — the avagraha would give "अज्वर"; अनुवाद reads ज्वर (कासः श्वासो ज्वरो). Check print.
  - 15/12 `वीभत्सजा` (व) vs `बीभत्स` (ब) in 15/1, 15/4 — kept as in the witness.
  - 15/8 `विशुद्धं` translated "स्वच्छ"; other readings "श्वेत" / "unmixed". 15/14 `सचन्द्रिका` explained as peacock-feather-eye-like glistening spots (traditional reading).
- 15/9 `…प्रमोहप्रबला प्रसक्तम्` kept as is (feminine प्रबला with छर्दिः).
- Parallels at chapter level: च. चि. २० (छर्दिचिकित्सा), सु. उ. ४९ (छर्दिप्रतिषेध) — confirm chapter numbers.
- 🩺 tentative: feculent vomiting ~ intestinal obstruction (15/11); दौहृदजा ~ morning sickness / hyperemesis gravidarum (15/12);
  haematemesis / dehydration as danger signs (15/14).

### Ch 16 तृष्णानिदानम् — 10 verses (8 important, 2 unimportant)
- **OCR fix:** 16/10 `कासश्वा साद्युपसृष्ट` joined. Nothing else changed in the witness.
- **Witness kept, editorial reading differs (flagged):** 16/5 `तयाऽदितः` read `तया अर्दितः`; 16/6 `क्षयसभवा` read `क्षयसम्भवा`;
  16/7 `पेपीयतेऽम्भ स` read `…ऽम्भः स` (visarga lost); 16/8 `तथाऽम्ल लवणं` read `तथा अम्लं लवणं`. Check all four against a print.
- Count: the chapter names seven तृष्णा (वात, पित्त, कफ, क्षतजा, क्षयजा, आमजा, भक्तोद्भवा) and describes उपसर्गजा separately (16/9);
  the note says so and does not quote other samhitas' counts.
- Parallels at chapter level: च. चि. २२ (तृष्णाचिकित्सा), सु. उ. ४८ (तृष्णाप्रतिषेध) — confirm chapter numbers.
- 🩺 tentative: polydipsia / dehydration / diabetes work-up (16/1); post-haemorrhage thirst ~ early hypovolaemia (16/6);
  severe dehydration / shock (16/10).

### Ch 17 मूर्च्छाभ्रमनिद्रातन्द्रासंन्यासनिदानम् — 24 verses (19 important, 5 unimportant)
- **OCR fixes:** the heading line run into 17/1 dropped; **17/12 `यथैवाद्रे र्ण! चर्मणा` → `यथैवार्द्रेण चर्मणा`** (reph and conjunct
  broken by the OCR — confirm in print). Title written without the witness's stray spaces (`मूर्च्छाभ्रमनिद्रा तन्द्रा संन्यासनिदानम्`
  in the Wikisource heading; matches `structure/madhava-nidana.json`).
- **Witness kept:** `मूर्च्छाये` (17/8, 10, 12; flagged on 17/8) read as "मूर्च्छा में"; `अभीघात` (17/1), `बिभावयेत्` (17/6),
  `प्रबिशति` (17/7) kept as spelled.
- 17/19-1 (भ्रम लक्षण): Wikisource restarts the count at १ after 19; labelled 19-1 like 12/15-1.
- **Count of मूर्च्छा:** 17/4 says six; 17/5 names वात आदि, रक्त, मद्य, विष, and 17/13 describes सन्निपातज separately. The notes read
  the six as वात, पित्त, कफ, रक्त, मद्य, विष — confirm how the syllabus/textbook counts them.
- 17/14–18 (रक्त-गन्ध theory, रक्तज/मद्यज/विषज signs) marked unimportant; 17/23 `मुक्त्वा सद्यःफलां क्रियाम्` read "without immediate-acting treatment".
- Parallels at chapter level: सु. उ. ४६ (मूर्च्छाप्रतिषेध), च. सू. २४ (विधिशोणितीय — मद, मूर्च्छा, संन्यास) — confirm.
- 🩺 tentative: syncope vs seizure (17/13), vasovagal syncope in blood-injury phobia (17/14), vertigo (17/19-1),
  drowsiness/stupor (17/20), coma as an emergency (17/23).

### MCQ set `madhava.nidana.13-17.revision` (10 questions)
AaptaKosha editorial, AI-drafted; each question answered by the verse ids in its `refs` (13.1-2, 14.2-3, 15.4, 15.5/15.8, 15.10-11,
16.2, 16.3, 17.5, 17.19, 17.21). Q on मूर्च्छा count avoided because of the counting question above. Linked from `y2-rn-paper2`
after `madhava.nidana.17` (the 11-12 set is not linked from the curriculum; left as is).

## `note.sanskrit.01-varnamala-uccharana` — Sanskrit, Chapter 1: संस्कृतवर्णानाम् परिचयः (updated 11 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place to the content
rules (same content_id). The duplicate `note.ncism.sanskrit.chapter-01-varna-vichara` (romanised draft) was folded in and removed —
nothing in `apps/` or the curriculum referenced it (only the registry and generated loaders).

- **Quoted (16 boxes; 8 important, 8 unimportant)**, every line checked against saved copies in `scripts/fixes/sources/sanskrit.*`
  (spacing, avagraha, wiki markup/underline and line breaks only): माहेश्वरसूत्र (sa.wikisource अष्टाध्यायी rev 330300);
  ल. सि. कौ. संज्ञाप्रकरण — हलन्त्यम्, आदिरन्त्येन सहेता, पा. १/१/९ वृत्ति extracts (sa.wikisource rev 44784 = GRETIL Sansknet text);
  पाणिनीयशिक्षा ३–४, १०, १३, १६–१७, ३२–३३, ५२, ५७ (sa.wikisource, खण्ड revs 58865–58886); १८, ३८, ३९–४० from Scriptle's audited
  Ṛk-recension text (scriptle.org, audit 18 Oct 2026: sanskritdocuments.org e-text × Weber 1858), saved as
  `scripts/fixes/sources/sanskrit.paniniya-shiksha.scriptle.json` (updated 11 Dec 2026).
- **For the reviewer:**
  - "इति माहेश्वराणि सूत्राण्यणादिसंज्ञार्थानि । एषामन्त्याः इतः । हकारादिष्वकार उच्चारणार्थः । लण्मध्ये त्वित्संज्ञकः ॥" is missing from the
    Wikisource/GRETIL ल. सि. कौ.; quoted from ashtadhyayi-lite.github.io (saved). Confirm in a printed ल. सि. कौ. (e.g. Gita Press).
  - ल. सि. कौ. witness readings kept and marked in the note: **कण्ठोष्टम्** (read कण्ठोष्ठम्), **स्पृष्टं प्रयतनं** (read प्रयत्नं),
    **स्वरतिश्चेति** (read स्वरितश्च); also in the copy but not quoted: सहति (for सहितः, वृत्ति of १/१/७१), स्वरतिः (१/२/३१), संहता (१/४/१०९).
  - पाणिनीयशिक्षा ३८ now reads **नेमस्पृष्टाः** (Scriptle audited text; Wikisource had नेमस्पृषष्टाः). ३३ **पाठकाः गुणाः** (expected पाठकगुणाः) — kept as found.
  - पाणिनीयशिक्षा १८ now quoted in full from Scriptle (जिह्वामूले तु कुः प्रोक्तो …; the Wikisource copy had a corrupted character). KEY box
    updated: शिक्षा puts क-वर्ग at जिह्वामूल, कौमुदी at कण्ठ.
  - पाणिनीयशिक्षा ३९–४० (अनुप्रदान) added from Scriptle with a four-step table. Weber variants shown as पाठभेद: ३९ यमोऽनुनासिका …
    यण्जशश्च (Y 31; metre favours it), ४० व्याहृतं (Y 33). Text follows Scriptle (ञमो…यणो जशः, व्यापितं); reviewer to confirm.
    Thin witness base (no GRETIL copy).
  - Verse numbers of पाणिनीयशिक्षा follow Wikisource; other editions number differently.
  - सूत्र numbers use the standard अष्टाध्यायी numbering (तुल्यास्यप्रयत्नं सवर्णम् = १/१/९, संहिता = १/४/१०९); the GRETIL/Wikisource
    ल. सि. कौ. tags give १/१/८ and १/१/१०९ — not used.
  - Not added (no citable copy saved): the नन्दिकेश्वरकाशिका verse "नृत्तावसाने नटराजराजो…" on the origin of the सूत्र.
- **Editorial:** tables, mnemonics, the Ayurveda-word articulation examples (वात, पित्त, कफ, दोष, ऋतु, स्रोतस्; बल/बाल, दिन/दीन),
  MCQs, शिक्षा-vs-कौमुदी KEY box. No PYQ in the repo's saved papers matches this topic.
- **Infographics:** `apps/web/public/notes/img/sn-01-varna-sthana.svg` and `sn-01-pratyahara.svg` (+ PNG), built by `note-images/build.py`.
- **Glossary:** 42 terms added to `packages/content/glossary/glossary.json` (new file; outside `data/` because the registry has no glossary kind).

## `note.sanskrit.02-samjna-avyaya` — Sanskrit, Chapter 2: संज्ञा-प्रकरणम् · Chapter 4: अव्ययानि (updated 11 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id);
Part A = NCISM Topic 2, Part B = NCISM Topic 4 (the Paper I index says so).

- **Quoted (21 boxes; 11 important, 10 unimportant)**, every line checked against saved copies: ल. सि. कौ. संज्ञाप्रकरण (rev 44784),
  अच्सन्धिप्रकरण (rev 220428, new copy `sanskrit.lsk.02-ac-sandhi.sa-wikisource.json`), अव्ययप्रकरण (rev 44691); अष्टाध्यायी अध्याय १
  (rev 330300); च. सू. १/४५, १/५७ (carakasamhitaonline, existing copy).
- **For the reviewer:**
  - ऊकालोऽज्झ्रस्वदीर्घप्लुतः वृत्ति: the witness has a stray accent sign (॑) after "वः" (GRETIL has ";"); printed in the note as a comma.
  - चादयोऽसत्वे — quoted as in the ल. सि. कौ. witness (single त); standard reading असत्त्वे (the अष्टाध्यायी witness has सत्त्वे but
    in split form). Marked in the अनुवाद.
  - सदृशं त्रिषु लिङ्गेषु … — the witness has a broken "&nbsp;" between the half-lines; removed (markup only).
  - Sutras taken from the अष्टाध्यायी witness instead of the ल. सि. कौ. copy because the latter has typos: समाहारः स्वरितः (कौ.: स्वरतिः),
    परः संनिकर्षः संहिता (कौ.: संहता). Vrittis with typos not quoted: हलोऽनन्तराः संयोगः (हलिः), संहिता (विर्णानाम्), मुखनासिका (मुखसहति).
  - NCISM Table 2 list 4.2 ends with "एकथा" in the PDF text layer (font-mapped); taught as **एकदा** (once). NCISM 4.1 lists च twice.
  - NCISM marks for Topic 2: Table 2 and 6F say 5 (MCQ only); Table 3 heading says 10. The index follows Table 2/6F.
- **Editorial:** all example sentences in the अव्यय tables and the fill-in SAQ (simple Sanskrit, AI-drafted — please check grammar),
  गुण–वृद्धि table examples (विद् → वेद/वैद्य, कृ → कर्म), MCQs. No infographic (tables suffice). No PYQ data for these topics in the repo.
- **Glossary:** 23 terms added to `packages/content/glossary/glossary.json`.

## `note.sanskrit.08-upasarga-pratyaya` — Sanskrit, Chapter 3: उपसर्गाः · Chapter 10: प्रत्ययाः (updated 11–12 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id).
Part A = NCISM Topic 3 (11 Dec; worked examples added 12 Dec). Part B = NCISM Topic 10, **full rewrite 12 Dec 2026** (replaces the
interim summary).

- **Quoted (6 boxes; 3 important, 3 unimportant)**, every line checked against saved copies: उपसर्गाः क्रियायोगे + वृत्ति (ल. सि. कौ.
  अच्सन्धि, rev 220428); "उपसर्गास्त्वर्थविशेषस्य द्योतकाः …", "उपसर्गेण धात्वर्थो बलादन्यः प्रतीयते …", "संहितैकपदे नित्या …" (सिद्धान्तकौमुदी,
  Wikisource page प्रकरण४१-५०, rev 102424, new copy `sanskrit.siddhanta-kaumudi.41-50.sa-wikisource.json`); च. सू. १/२२, १/४७ (अंश)
  (carakasamhitaonline).
- **For the reviewer:**
  - "उपसर्गेण धात्वर्थो …" — सिद्धान्तकौमुदी reads **बलादन्यः प्रतीयते**; बालमनोरमा and other quotations read **बलादन्यत्र नीयते**. Note
    follows the सिद्धान्तकौमुदी witness.
  - ल. सि. कौ. वृत्ति list of प्रादि in the witness has typos (निर, दुर, पर, उपि for निर्, दुर्, परि, उप) — not quoted; the list in the
    note follows NCISM Table 2.
  - Meaning column of the 22-उपसर्ग table, verb and Ayurveda examples, and all example sentences are editorial — please check.
  - Part B प्रत्यय table (पठ्/गम्/कृ forms) is editorial; "—" left where a form was not certain (गम् + ण्वुल्, पठ् + णिनि/क्तिन्).
- No infographic (tables suffice). No PYQ data for these topics in the repo.
- **Glossary:** 12 terms added.
- **12 Dec 2026 — Part A worked examples (6.1)** and **Part B full rewrite (sections 7–9)**:
  - Quoted now **26 boxes (19 important, 7 unimportant; Chapter 10 alone: 20 boxes, 16 important)**; new: धातोः/कृदतिङ्, कर्तरि कृत् + तयोरेव कृत्यक्तखलर्थाः, क्तक्तवतू निष्ठा + निष्ठा,
    तव्यत्तव्यानीयरः, लटः शतृशानचौ… + आने मुक्, नपुंसके भावे क्तः + ल्युट् च, ण्वुल्तृचौ + युवोरनाकौ, समानकर्तृकयोः पूर्वकाले,
    समासेऽनञ्पूर्वे क्त्वो ल्यप्, सुप्यजातौ णिनिस्ताच्छील्ये, स्त्रियां क्तिन्, तुमुन्ण्वुलौ क्रियायां क्रियार्थायाम्, भावे + अकर्तरि च कारके संज्ञायाम्,
    हलश्च, एरच् + ॠदोरप् (ल. सि. कौ. कृत्यप्रक्रिया, पूर्वकृदन्त, उत्तरकृदन्त — new saved copies `sanskrit.lsk.kritya|purva-kridanta|uttara-kridanta.sa-wikisource.json`);
    च. सू. १/३९ (अंश), २२/७, २४/२३; च. शा. २/४६; अ. हृ. सू. १२/१३–१४. Every verse line checked with `check_all.py` against all saved sources.
  - Panini numbers follow the saved अष्टाध्यायी अध्याय ३ (new copy `sanskrit.ashtadhyayi.03.sa-wikisource.json`); the ल. सि. कौ. witness
    prints तव्यत्तव्यानीयरः as ३/१/९३ (अष्टाध्यायी ३/१/९६) and एरच् as ३/३/४६ (३/३/५६), तृन् as ३/२/१३४ — note uses the अष्टाध्यायी numbers.
  - अ. हृ. सू. १२/१३–१४ quoted with the Wikisource पदच्छेद spacing (…द्यैर् अभिप्रेत…, दृक्स्थम् आलोचकं …, भ्राजनात् त्वचः), hyphens removed.
  - **Please check (editorial, AI-drafted):** the 8.9 forms table (10 roots × 13 प्रत्यय; "—" where not certain: पठ् क्तिन्, दा क्तिन्, ज्ञा णिनि/क्तिन्,
    श्रु णिनि, स्था ण्वुल्, पा ल्यप् given as निपीय); every Ayurveda-word derivation in 8.1–9 (e.g. छर्दितवन्तम् = छर्द् णिच् + क्तवतु; धारि = धृ + णिनि;
    स्वेद्याः = ण्यत्; दीपनीयम् करण-sense अनीयर्; वैषम्य/साम्य/आरोग्य/स्वास्थ्य = ष्यञ्; चय = एरच्); the रोगाख्यायां ण्वुल् examples
    प्रच्छर्दिका, प्रवाहिका (customary examples, not in a saved source); the SAQ Q6 / LAQ Q4 model answers; MCQs 11–18; 6.1 उपसर्ग splits
    and the six Ayurveda sentences (e.g. "ग्रीष्मे सञ्चितः वायुः प्रावृषि प्रकुप्यति").
  - **Coming soon:** ष्यञ् सूत्र box (गुणवचनब्राह्मणादिभ्यः कर्मणि च — तद्धित section of the कौमुदी not saved); चक्रपाणि टीका gists for च. सू. १/३९, २४/२३.

## `note.sanskrit.05-karaka-vibhakti` — Sanskrit, Chapter 5: कारक-प्रकरणम् तथा वाच्यप्रयोगः (updated 12 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id);
replaces the short older note. NCISM Topic 5 (15 marks).

- **Quoted (23 boxes; 15 important, 8 unimportant)**, every line checked against saved copies: all 16 सूत्र of ल. सि. कौ. विभक्त्यर्थाः
  (कारकप्रकरणम्) with their वृत्ति and examples (new copy `sanskrit.lsk.karaka.sa-wikisource.json`), incl. the अकथितं च कारिका; भावकर्मणोः +
  सार्वधातुके यक् and the अनुभूयते example (ल. सि. कौ. भावकर्मप्रक्रिया, new copy `sanskrit.lsk.bhava-karma.sa-wikisource.json`); च. वि. ८/६९–७०
  (NCISM's करणम्–कारणम्), च. सू. १/३, २८/४१; अ. हृ. सू. १/१–२. उपपद rules (पा. २/३/४–४१) cited by number from the saved अष्टाध्यायी अध्याय २
  (new copy `sanskrit.ashtadhyayi.02.sa-wikisource.json`; it is a padapāṭha-style text with typos, so the sutras are given in table text, not quoted in boxes).
- **For the reviewer:**
  - ल. सि. कौ. witness: स्वतन्त्रः कर्ता वृत्ति has "विवक्षितोर्ऽथः" (shown as विवक्षितोऽर्थः); सप्तम्यधिकरणे च वृत्ति has an HTML-entity
    glitch for ऽ before भिव्यापक (shown as वैषयिकोऽभिव्यापक…); the witness numbers कर्तृकरणयोस्तृतीया as पा. २/३/२८ — the अष्टाध्यायी has २/३/१८ (used).
  - अ. हृ. सू. १/१ quoted with the Wikisource spacing (सततानुषक्तान् अशेषकाय… अशेषान्).
  - "उपपदविभक्तेः कारकविभक्तिर्बलीयसी" is cited as a well-known परिभाषा, not from a saved source.
  - **Please check (editorial, AI-drafted):** all example sentences (section 4 table, 5.x, 6 table, 9), the eight वाच्य conversions in 7.1
    (e.g. रोगिणा शय्यते, गुरुणा शिष्याः उपदिश्यन्ते), the कारक tables for च. सू. २८/४१ and अ. हृ. सू. १/२ (रागात्/अविज्ञानात् taken as हेतु-पञ्चमी
    under पा. २/३/२५; आदरः as उक्त कर्म of विधेयः), the solved SAQ 8.1, the 8.2 drill (भ्राजनात् as हेतु-पञ्चमी), the prescription box, MCQs.
  - चक्रपाणि / अरुणदत्त टीका gists for the unimportant verses (च. सू. १/३, अ. हृ. सू. १/१): **Coming soon** (टीका text not saved).
- No infographic (tables suffice). No PYQ data for this topic in the repo.
- **Glossary:** terms added (see glossary.json, first_note = this note).

## Sanskrit Chapters 1, 2 and 4 — worked examples added (12 Dec 2026)

`note.sanskrit.01-varnamala-uccharana` section 10.1 and `note.sanskrit.02-samjna-avyaya` section 10.1 (same content_ids). Ayurveda words/phrases are
quoted from च. सू. १/४१, १/४४, २४/२३, २८/४१, च. वि. ८/७०, अ. हृ. सू. १/४, १/२०, सु. सू. १५/४१ (saved copies). **Please check (editorial,
AI-drafted):** letter-by-letter स्थान and प्रयत्न tables (e.g. ष ईषद्विवृत, महाप्राण), प्रत्याहार answers, संयोग and गुण–वृद्धि derivations
(वैद्य, पैत्तिक, भौतिक, दैहिक, कार्य), the पद analysis of च. सू. १/४१, the अव्यय-in-context table and the five SAQ sentences
(e.g. "यथा अग्निः तथा आयुः", "यावत् ज्वरः न शाम्यति तावत् लङ्घनं कुर्यात्").

## `note.sanskrit.06-sandhi` — Sanskrit, Chapter 6: सन्धिः — अच्, हल्, विसर्ग (updated 13 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id). NCISM Topic 6 (15 marks).

- **Quoted (49 boxes; 37 important, 12 unimportant)**, every line checked against saved copies: ल. सि. कौ. अच्सन्धि, हल्सन्धि (new copy `sanskrit.lsk.03-hal-sandhi…`), विसर्गसन्धि (new copy `sanskrit.lsk.04-visarga-sandhi…`) सूत्र with वृत्ति for all सूत्र in NCISM 6.1–6.4; verses अ. हृ. सू. १/१, १/८, च. सू. १/४३–४४. Ayurveda split tables use words from च. सू. १/१–५० and अ. हृ. सू. १/१–४४ (saved copies).
- **For the reviewer:** the saved कौमुदी copy has slips — "समजुषो रुः" (for ससजुषो रुः), "सर्वत्र विभाषाः गोः", the example "शिवोर्ऽच्यः", "पदान्तसाय", "पदस्यरुः॑" in नश्छव्यप्रशान् — these सूत्र are written correctly in the box (as a bold line, not checked) and the witness spelling is not reproduced. The witness prints पा. ८/४/४१ for उदः स्थास्तम्भोः पूर्वस्य (सूत्र not used). Pāṇini numbers follow the witness (checked against अष्टाध्यायी 1–3 where possible; अष्टाध्यायी 6 and 8 are not saved, so numbers of the ६/१/ and ८/ सूत्र were not independently verified).
- **Please check (editorial, AI-drafted):** the step-by-step reading of पुमांश्चेतनम् (नश्छव्यप्रशान् → रु → अनुस्वार → श्), the तिङन्त-free rows in 5.x–7.x (e.g. भरद्वाज उपागमत्, स उच्यते as भो भगो अघो…/सोऽचि लोपे readings), the solved LAQ in 8.4, the editorial example table 8.3 and the section-4 table, hindi अनुवाद of अ. हृ. सू. १/१, १/८, च. सू. १/४३–४४, MCQs.
- **Coming soon:** टीका gists for the 12 unimportant सूत्र (वा पदान्तस्य, छे च, पदान्ताद्वा, शि तुक्, वा शरि, हलि सर्वेषाम्, रोऽसुपि, समः सुटि, अत्रानुनासिकः…, अनुनासिकात्परोऽनुस्वारः, खरवसानयोः…, कानाम्रेडिते) and the सम्पुङ्कानां सो वक्तव्यः वार्तिक.
- **Practice link (added 13 Dec 2026):** section 12.5 links the Cologne Digital Sanskrit Dictionaries sandhi quiz
  (https://sanskrit-lexicon.github.io/csl-guides/users/sandhi-quiz; 30 questions, page updated 24 Nov 2026). External, free, not copied into
  the repo. It uses IAST and Wikner's six principles, so the note tells students to add the कौमुदी सूत्र themselves. Reviewer: confirm the link
  still works before release.
- No infographic (tables suffice). No PYQ data. **Glossary:** terms added (first_note = this note).

## `note.sanskrit.07-samasa` — Sanskrit, Chapter 7: समास-प्रकरणम् (updated 13 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id). NCISM Topic 7 (15 marks).

- **Quoted (48 boxes; 29 important, 19 unimportant)** from ल. सि. कौ. केवलसमास, अव्ययीभाव, तत्पुरुष, बहुव्रीहि, द्वन्द्व (new copies `sanskrit.lsk.05-avyayibhava…` … `09-kevala-samasa…`), with वृत्ति and the कौमुदी's own examples; verses अ. हृ. सू. १/५, १/२८–२९ (saved copies).
- **For the reviewer:** the witness prints पा. २/४/५४ for तृतीयासप्तम्योर्बहुलम् (अष्टाध्यायी: २/४/८४) and २/१/६ for नञ् (२/२/६); the corrected numbers are used and the witness number shown for the first. उपपदमतिङ् is spelt "उपपदमदिङ्" in the witness (box shows the correct form, checked line skipped). The कर्मधारय सूत्र (तत्पुरुषः समानाधिकरणः कर्मधारयः) has no वृत्ति in the copy; its gist is editorial. The witness वृत्ति for स्तोकान्तिकदूरार्थकृच्छ्राणि क्तेन is empty, so that सूत्र is not boxed (only mentioned).
- **Please check (editorial, AI-drafted):** every विग्रह given for Ayurveda words (tables in 5–8 and 9.3, e.g. आयुःकामयमानेन as द्वितीया, शोकातुरम् as तृतीया, तीर्थात्तशास्त्रार्थः, मैत्रीपरः, त्रिदण्ड as द्विगु, ज्ञानचक्षुः as कर्मधारय), the editorial example table 9.5 (त्रिफला, यथाबलम् …), the solved LAQ 9.2, hindi अनुवाद of अ. हृ. सू. १/५, १/२८–२९, MCQs.
- **Coming soon:** टीका gists for the 19 unimportant सूत्र; the सूत्र of तद्धित/समासान्त (टच्, अच्, षच् …) and the गति/प्रादि sub-rules (ऊर्यादि…, प्रादयो गताद्यर्थे) are not boxed (outside the NCISM list).
- No infographic. No PYQ data. **Glossary:** terms added.

## `note.sanskrit.03-shabdarupa-sarvanama` — Sanskrit, Chapter 8: शब्दरूप-प्रकरणम् (updated 13 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id; title changed to the chapter title). NCISM Topic 8 (10 marks).

- **Quoted (87 boxes; 30 important, 57 unimportant)**, every line checked with `check_all.py`: ल. सि. कौ. अजन्त-/हलन्त- पुंलिङ्ग, स्त्रीलिङ्ग, नपुंसकलिङ्ग प्रकरण (new saved copies `sanskrit.lsk.12-ajanta-pum` … `17-halanta-napum`), 7 श्लोक of अ. हृ. सू. १/१, १/२, १/३, १/६, १/७, १/१३, च. सू. १/४२ and सु. सू. १५/४१ (saved copies).
- **For the reviewer (witness slips in the saved कौमुदी):** ऋतो ङिसर्वनामस्थानयोः printed as पा. ७/१/११० (correct ७/३/११०); युवावौ द्विवचने as ७/२/८२ (correct ७/२/९२); ङेराम्नद्याम्नीभ्यः as ७/३/११७ (correct ७/३/११६). The note shows the corrected number and the witness number. The सूत्र "ङेप्रथमयोरम्" is written as in the saved copy. The saved copies cover only part of the प्रकरण (no चन्द्रमस्, मरुत्, नृ-detail in the text), so those tables rest on the standard paradigms, not on a quoted line.
- **Syllabus misprints:** the NCISM PDF text prints जकारान्त (भिषज्, स्रज्, जलौकस्) as "िकारान्त" and similar; read here as भिषज्, स्रज्, जलौकस्, जगत्, सुमनस्.
- **Please check (editorial, AI-drafted):** every declension table (generated for regular patterns with a ण-त्व routine, hand-written for the rest) — especially नृ, शकृत् (शकन्-alternatives not shown), वर्षाभू (वधू-type), the alternatives marked " / ", the एतद्/इदम् एन-forms, अदस् feminine/neuter summary, अस्मद्/युष्मद् short forms; all पदच्छेद, अन्वय, शब्दार्थ, भावार्थ and हिन्दी अनुवाद; the Hindi lines of the unimportant सूत्र (esp. इदमो मः, अनाप्यकः); the stem/case tables in 5.1–7.3 and 9.1–9.7; the solved LAQ Q1 sentences (9.6); the editorial sentences (9.8) and 8.9; the MCQs.
- **Coming soon:** टीका gists for the 57 unimportant सूत्र.
- No infographic. No PYQ data. **Glossary:** 10 terms added.

## `note.sanskrit.04-dhaturupa` — Sanskrit, Chapter 9: धातुरूप-प्रकरणम् (updated 13 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id; title changed to the chapter title). NCISM Topic 9 (10 marks; 9.1 Must know, 9.2 Nice to know — not examined). Departure (CONTENT_RULES section 0): one compact five-लकार table per root; no infographic.

- **Quoted (72 boxes; 33 important, 39 unimportant)**, every line checked with `check_all.py`: 61 सूत्र boxes (26 important, 35 unimportant) and 11 verse boxes (7 important, 4 unimportant) from ल. सि. कौ. भ्वादि- … चुरादिप्रकरणम् (new saved copies `sanskrit.lsk.18-bhvadi` … `27-curadi`); verses च. सू. १/१–४, अ. हृ. सू. १/१, १/४–५, ४/२१–२४, ७/१४–१५, ८/१, ९/१, सु. सू. १५/४०–४१.
- **Witness slips in the saved कौमुदी:** सत्यापपाश… चुरादिभ्यो णिच् printed as पा. २/१/२५ (correct ३/१/२५); तनादिकृञ्भ्य उः (ल. सि. कौ. ६७६) printed as ६/१/७९ (correct ३/१/७९). सु. सू. १५/४० in the saved Wikisource text reads स्विस्थस्य (for स्वस्थस्य) — quoted unchanged, flagged in the note.
- **Syllabus readings (NCISM PDF Devanagari is garbled):** read as जि जये, जीव्, त्यज्, अद् भक्षणे, हन् हिंसागत्योः, वा गतिगन्धनयोः, जुहोत्यादि, दिवु क्रीडादौ, जॄ, क्षिप्, भुज्, ताड्, जनी, म्रियते (मृङ्), क्षाल्, भक्ष्. **Doubtful:** स्वादि "िु" read as **श्रु** (the कौमुदी teaches श्रु in भ्वादि with श्नु-type forms); आत्मनेपद चुरादि "र्ोष्" read as **घुष् (घोषयते)**. Please confirm both.
- **Please check (editorial, AI-drafted):** all 85 conjugation tables (5 लकार each; thematic roots generated from three stems with a ण-त्व routine, athematic लट्/लङ्/लोट् hand-written, लृट् and विधिलिङ् generated) — especially the alternatives for श्वस्/स्वप् (लङ्), हा, पॄ, रुध् (रुन्द्धः/रुन्धः), भुज्, नश्/स्निह्/कृष्/स्पृश्/कृत् (लृट्), त्रस् (श्यन् optional), मृ (लृट् परस्मैपद), विद् लाभे, and the चुरादि आत्मनेपद forms; the 9.2 tables of भू and लभ् and the one-root-per-गण table; every पदच्छेद, अन्वय, शब्दार्थ, भावार्थ, हिन्दी अनुवाद; the solved SAQ, the identify table, the वाच्य conversions and the 12 editorial sentences in section 8.11.
- **Coming soon:** Hindi टीका for the 35 unimportant सूत्र boxes and the 4 unimportant verse boxes; full टीका for 9.2. Saving ल. सि. कौ. आत्मनेपद-/परस्मैपद-/लकारार्थप्रक्रिया failed (Wikisource rate limit) — not needed for the boxes used.
- No PYQ data. **Glossary:** 12 terms added.

## `note.sanskrit.13-visheshana-visheshya` — Sanskrit, Chapter 11: विशेषण-विशेष्यम् (updated 14 Dec 2026)

Status: **AaptaKosha editorial · AI-drafted** (`review_status: ai_drafted`). Expert review pending. Rewritten in place (same content_id). NCISM Topic 11 (5 marks).

- **Quoted (17 boxes; 9 important, 8 unimportant)**, every line checked with `check_all.py`: ल. सि. कौ. ९४३, ९४७ (saved `sanskrit.lsk.06-tatpurusha`); verses च. सू. १/२४, ४२, ५९–६१, २१/३५, ५८; अ. हृ. सू. १/१, ६, ११–१३, १८; सु. सू. १५/२१, ४१. Prose च. वि. १/१५ quoted inline.
- **Correction:** the earlier version quoted "ओजः सर्वशरीरस्थं शीतं स्निग्धं स्थिरं मतम्" (शा. पू. ५/१८); no saved source contains it, so it was replaced by सु. सू. १५/२१.
- **Please check (editorial, AI-drafted):** the 11-row adjective paradigm table (4.3), the agreement drills (6.2), own-sentence table (6.4), कर्मधारय विग्रह table (6.5), all पदच्छेद, अन्वय, शब्दार्थ, भावार्थ and हिन्दी अनुवाद, the model answer and 12 MCQs.
- **Coming soon:** टीका gists for the 8 unimportant boxes. The NCISM syllabus gives no सूत्र list for this topic; only the कर्मधारय सूत्र are boxed.
- No PYQ data. **Glossary:** 5 terms added.


## `sn.speaking-writing-revision.set-1` — viva group split repaired (25 Dec 2026)

Two items removed from the viva group and merged into the question they belong to: w08 "one normal example" and w09 "one Ayurveda example" were the two examples asked for by w07 "तृतीया विभक्ति?", split off it by a list parse. w07 now asks for both examples in its prompt and its answer gives one of each (बालकः हस्तेन फलं खादति · वैद्यः औषधेन रोगिणं चिकित्सति, च. वि. ८/८४). The written count in this set therefore drops by two; nothing was lost, the three fragments are one question. w11 "pronounce common Ayurveda terms correctly;" is left bare: this note carries no pronunciation material (no उच्चारण, वर्णमाला or pronunciation section anywhere in its body), so there is nothing to answer it from.

## Agada Tantra: units 12, 10 and 25 rebuilt, and the thin units extended (25 Dec 2026, branch `at/gaps`)
AaptaKosha editorial, AI-drafted; expert review pending. Driven by the subject audit against `curriculum.ncism.bams.y2.json` @ 8663b28. Two new notes, four curriculum links re-pointed, six notes extended. Figures drawn through `packages/content/scripts/note-images/build.py` (`at-31-kritima-first-aid`, `at-32-metallic-poisons`) and checked as PNGs before commit.
- **Unit 12 was empty.** New note `note.at.31-kritima-visha-...`: acids, alkalies, asphyxiants, phosphorus and cyanide, hydrocarbons, the four agrochemical classes and household poisons, with the corrosive/non-corrosive decision as the organising rule.
- **Unit 10 was wired to the wrong note.** `at.04` (दश अधिष्ठान) moved to unit 1, where its subject belongs; new `note.at.32-sthavara-visha-metallic-...` written for arsenic, mercury, lead and copper, with the chelator table and the two dangerous chelator choices.
- **Unit 25 had no content ids.** `at.27` (which already teaches the forensic laboratory and the newer techniques in its sections 4.4 and 4.5) is now linked to unit 25 as well as unit 24. The material was not rewritten.
- **Please check (textbook-level, not yet verse-cited):** `at.01` sections 4.8 (विष वर्धक भाव), 4.9 (विष सङ्कट), 4.10 (वेगान्तर) and 4.11 (वीत and अमुक्त लक्षण) are summarised from the standard teaching of the subject. The classical passages that carry them should be quoted from the source text before this note is called source-checked. Section 4.5 (the vocabulary of विष) is editorial and deliberately refuses to present गर, दूषी विष and कृतिम as interchangeable synonyms.
- **Please check (composition not quoted):** `at.16` now gives the use and place of बिल्वादि, दशाङ्ग and मूर्वादि अगद but deliberately does not print their ingredient lists, because a formulation written from memory is a prescription error. AFI or शार्ङ्गधर must supply the composition and the dose.
- **Please check (research-update sections):** `at.08` 4.6 and `at.09` 4.5 describe the lines of work and the mechanisms, and deliberately carry no percentages or citations from memory. Add the current references at review.
- **Also extended:** `at.10` (unit 3: sources of exposure, विषाक्त आहार परीक्षा, adulteration tests, detection techniques, food poisoning, आमविष), `at.11` (unit 2: diagnosis in the living and the dead), `at.12` (unit 2: the six-step management ladder and the duties of the medical officer), `at.06` (unit 11: मूषिक विष and vector-borne diseases).
- **Deliberately untouched:** units 15 to 26, the forensic half.

## Dravyaguna Paper I: five syllabus gaps filled (25 Dec 2026)
AaptaKosha editorial, AI-drafted; expert review pending. Branch `feat/dg-paper1-gaps` off 133b81a. The fills follow the NCISM AyUG-DG PDF (Table 2, Paper I units 2, 4, 9, 10, 12) and add the research updates the syllabus asks for on units 3, 5, 6 and 7. Nothing was retitled, renumbered or restyled outside the point being filled.
- **Unit 2, seven भेद (note.dg.02).** The seven bases are taken from the syllabus wording (2.2): उत्पत्ति, योनि, प्रयोग, प्रभाव, दोषघ्न, रस, कर्म. Corrected an existing conflation: the note's classification table labelled जाङ्गम/औद्भिद/पार्थिव as "योनि", which is उत्पत्ति; योनि is now the four kinds of औद्भिद द्रव्य (च. सू. १/७२). प्रयोगभेद rests on च. सू. २६/१२ with बाह्य/आभ्यन्तर from च. सू. ४/२९. दोषघ्नभेद is reasoned from च. सू. १/६६ and २६/४३ — **please check** that the five दोषघ्न classes (वातघ्न … त्रिदोषघ्न) are the set the examiner expects, since the syllabus names the base but not its classes.
- **Unit 4, रस सेवनक्रम (note.dg.04).** Built on च. वि. १/१९ (सात्म्य क्रम, एकरस → सर्वरस) and च. सि. १२/६–८ (the graded रस order after शुद्धि), both quoted from the repo's snapshots. The note keeps a short distinction from भेषज सेवन काल, which is a different chapter and is the commonest exam confusion.
- **Unit 9, मेध्य (note.dg.09).** Defined and given a table of drugs with sources: हरीतकी (अ. हृ. सू. ६/१५४, भा. प्र. नि. १/१९), चरक's प्रजास्थापन and वयःस्थापन groups (च. सू. ४/२२), and the मेध्य drugs of ब्रह्म रसायन (च. चि. १/५७). The modern line cites one meta-analysis (Kongkeaw et al., J Ethnopharmacol 2014;151:528–535) for ब्रह्मी only, labelled correlation.
- **Unit 10, the ten दशेमानि with their कर्म (note.dg.10).** New table: each of the ten वर्ग with its कर्म, three members and दोष/उपयोग, plus the ten वर्ग that follow (तृप्तिघ्न … शुक्रशोधन). Note on the count: the twenty वर्ग names already appeared in the note, inside the quoted च. सू. ४/८; what was missing was the कर्म of each, which is now the table.
- **Unit 12, the eighteen मिश्रक गण (note.dg.10).** Table replaced with all eighteen in syllabus order, with composition, गुण-कर्म and uses. Compositions: वल्ली/कण्टक/तृण पञ्चमूल from कैयदेव निघण्टु ८ (वल्ली also सु. सू. ३८: विदारी, सारिवा, राजनी, गुडूची, अजशृङ्गी); चतुर्बीज from भा. प्र. नि. १/८८ (quoted); त्रिजातक/चतुरजातक from कै. नि. ८/१. **Open, please check:** त्रिकर्षिक and चतुर्भद्र are read two ways. धन्वन्तरि निघण्टु (मिश्र ७/७–८) makes त्रिकर्षिक the three — शुण्ठी, अतिविषा, मुस्त, one कर्ष each, hence the name — and चतुर्भद्र the same three plus गुडूची; कैयदेव निघण्टु ८/२ already puts गुडूची in त्रिकर्षिक and makes चतुर्भद्र a त्रिमधुर group. The note teaches the धन्वन्तरि reading and says so in the text. Also check the कण्टकपञ्चमूल set (सुषेणा, अभीरु, गोक्षुर, हिंस्रा, सैर्यक) and the तृण set (शालि, इक्षु, दर्भ, काण्डेक्षु, सायक) against a printed कैयदेव: both are taken from the Sanskrit e-text at vishvasa.github.io, not from a printed edition in this repo, and no second witness was compared.
- **Research updates, units 3, 5, 6, 7 (notes.dg.05, 06, 07, 08).** Each note gains a "6.1 Research updates" block under its existing modern-correlation section, four cited items each, every one labelled correlation and not identity. Citations are the papers' own titles, journals and DOIs/PMIDs as read on the publisher or PMC page; **please check** that the phrasing of each finding stays inside what the abstract claims, since the notes compress each paper to one line.
- **Figures.** Three new SVGs with 2x PNG twins in `apps/web/public/notes/img/`: `dg-02-sapta-bheda`, `dg-04-rasa-sevanakrama`, `dg-10-mishraka-ganas`, drawn through `scripts/note-images/build.py` (`FIGS` entries added). Every label on them is taken from the verse or table the note already carries; the captions in the notes carry the same facts as the alt text.

## Swasthavritta: the ten gap units filled (25 Dec 2026, branch `sw/gaps`)
AaptaKosha editorial, AI-drafted; expert review pending. Driven by the subject audit against `curriculum.ncism.bams.y2.json` @ 8663b28. Ten notes extended in the order the subject was assigned (unit 7, 11, 9, 2, 6, then 3, 1, 17, 12, 24); no note created, no content id or curriculum link changed. Two figures added through `packages/content/scripts/note-images/build.py` (`sw-09-shatchakra`, `sw-09-bandha`), inspected as PNGs before commit.
- **Unit 7 आहार (20 marks):** षड्रस table with the दोष effect of each, संतर्पण/अपतर्पण, उपवास and intermittent fasting, the twelve वर्ग, proximate principles and RDA, the balanced diet, food hygiene, the FSS Act 2006 and the Ayurveda Ahara Regulations 2022, dietary patterns, organic and GM food, nutraceuticals and nutrigenomics, द्वादशाशनप्रविचारण.
- **Unit 11 जनपदोध्वंस (15 marks):** epidemiology as a discipline, transmission dynamics, natural history with the four prevention levels, incidence and prevalence, host defence with the immunizing agents table, व्याधिक्षमत्व, the ten-step epidemic investigation, संक्रामक रोग with a twenty-disease agent/incubation/prevention table, emerging disease, the Epidemic Diseases Act 2020, lifestyle disease.
- **Unit 9 योग (18 marks):** etymology with three definitions in a table, राज/हठ/कर्म योग, प्रतिबन्धक and सिद्धि, मिताहार, पञ्चकोश, बन्ध and मुद्रा, षट्चक्र with नाडी, मोक्ष with मुक्तात्मलक्षण and मोक्षोपाय, the International Day of Yoga, and a table of the harms of unsupervised practice. Figures: the six centres with इडा/पिङ्गला/सुषुम्ना, and the three बन्ध with the breath state that goes with each.
- **Unit 2 दिनचर्या (38 marks):** the four levels of prevention with दिनचर्या placed in them, नियत/अनियत काल विहार as the frame, उषःजलापान and मलत्याग and मुखप्रक्षालन, modern oral care, अभ्यङ्ग by age and occupation and season (with सर्वाङ्ग/पाद/शिरो), उत्सादन/उद्घर्षण/अनुलेपन kept distinct from अभ्यङ्ग, present-day cosmetics with merits and demerits, tobacco in its present forms against classical धूमपान.
- **Unit 6 सद्वृत्त:** आचार रसायन against भेषज रसायन, the mentally healthy person, warning signals, types and causes of mental illness with प्रज्ञापराध as the आयुर्वेद cause, the national mental health services, सत्वावजय with the three गुण, health promotion in the present day with social media as the modern test of सद्वृत्त, and अधर्म with its prevention.
- **Unit 3 रात्रिचर्या:** the evening sequence hour by hour, निद्रा in present-day terms (physiology, hygiene, the disorder table), दिवास्वप्न allowed and forbidden, रात्रि जागरण with the modern findings it matches, ब्रह्मचर्य now, and a worked daily timetable that puts the units of the subject in the order the day runs.
- **Unit 1 स्वास्थ्य:** the classical and the WHO definitions side by side, dimensions with their आयुर्वेद counterparts, determinants, the spectrum of health, health indicators, and a table that maps each modern problem to the unit of this subject that answers it.
- **Unit 17 प्राथमिक स्वास्थ्य देखभाल (22 marks):** Health for All through the SDGs, universal health coverage and its three elements, the PHC team, referral and the levels of care, community diagnosis, and PHC in the आयुर्वेद setting.
- **Unit 12 पर्यावरण स्वास्थ्य (17 marks):** water tests with the practical line for each, the treatment sequence, excreta disposal, air pollution with source/path/receptor control, housing standards, noise and radiation, waste and vector control, climate and health.
- **Unit 24 राष्ट्रीय स्वास्थ्य कार्यक्रम (14 marks):** the reproductive, maternal, newborn, child and adolescent programmes, the National Health Mission as the umbrella, the non-communicable and mental health programmes, the two arms of Ayushman Bharat, health system strengthening, surveillance and response, and a closing table of what an AYUSH practitioner actually does inside each programme.
- **Please check (current-affairs material, not fetched live):** programme names, the Acts cited (FSS 2006, Mental Healthcare Act 2017, Epidemic Diseases Act as amended 2020), the Tele-MANAS helpline number and the Ayushman Bharat structure are written from the standard teaching of the subject. They were **not** re-verified against a live government source in this pass, and no prevalence, coverage or budget figure is stated anywhere in the new text for that reason. Confirm names and any figure before this is called source-checked.
- **Please check (editorial construction):** the daily timetable in `sw.03` 4.13 and the "modern problem → unit" table in `sw.01` 4.9 are editorial teaching aids built from the subject's own content, not classical statements.
- **No formulation, dose or composition was written from memory** in any of the ten notes. Where a drug or a procedure is named, the note gives its use and leaves the composition to the source text.
- **Not verified by render.** `next build` does not complete in this sandbox, so the two new figures and the new tables are unverified as rendered pages; the SVGs and their PNG twins were inspected as images only.
- **Deliberately untouched:** units 13, 14, 15, 16, 18, 19, 20, 21, 22, 23 and 25.

## Note figures and the mobile note renderer: three defects fixed (25 Dec 2026, branch `sw/gaps`)
AaptaKosha editorial, AI-drafted. Reported from a mobile verification of the AT delivery; the fix is shared by every note, so it lands with the SW branch.
- **Figure generator (`packages/content/scripts/note-images/svglib.py`).** The house mark was drawn at `h-16`, inside the last card's space, and sat on its bottom border. `Svg.render` now reserves a footer band (24px, 34px on a scaled canvas), draws the mark inside it and makes the canvas that much taller; `build.py` rasters at `fig.total_h`. Every figure in the registry was regenerated, 40 figures (80 files), so each carries the band.
- **Internal QA label kept out of shipped assets.** `build.py` printed "DRAFT — faculty check" on the nine draft schematics; content validate rejects that phrase in a shipped asset, so regenerating the set broke the build. The label now comes from `svglib.draft_marker`, drawn only when `NOTE_IMAGES_QA=1`.
- **Mobile figure could collapse to zero width (`apps/mobile/src/components/markdown.tsx`).** The plate was rendered inside a horizontal `ScrollView` at `width: 100%`; a horizontal ScrollView's content is shrink-to-fit, so it measured 0 and the figure drew nothing. The plate now sits in a plain `View` that carries the aspect ratio, and only a plate that would shrink past 0.45 of its design width is put in the scroll view and panned. The twin's 2x raster was also being compared against the column as if it were the design width, which would have panned an 800px figure across 1600px; `natural / 2` is now the design width. `Image.getSize` supplies the ratio on react-native-web, where `onLoad`'s `nativeEvent.source` is empty.
- **Wide tables were clipped, not scrollable.** Every cell was `flex: 1` in a container with `overflow: hidden`, so a four- or five-column table cut its last column mid-word with no way to reach the rest. Each cell now gets a readable minimum width (112 for four or more columns, 96 for three, 78 for two) and a table wider than the column pans; two- and three-column tables still share the width.
- **Verified** on react-native-web at a 430px column: both AT figures measure 430x438 and 430x481 with their captions below, 17 tables with no cell overflowing, the five-column tables panning (562 against 430) and the two- and three-column tables fitting. **Not verified on a real Android device or in a native build**; `next build` still does not complete here, so the web pages remain unverified by render.
- **Note for the RN/KS/PV branches:** `build.py` registers `rn-04-kriyakala`, `rn-04-dosha-bheda-62`, `rn-04-avarana`, `ks-02-srotas-overview` and `pv-03-mahabhuta-guna`, but their assets are absent from this branch and no note here references them. Regenerating created them as untracked files; they were left out of this commit rather than shipped unreferenced.

## Rasashastra & Bhaishajya Kalpana, Paper II units 2–5: the field set (25 Dec 2026)
AaptaKosha editorial, AI-drafted; expert review pending. Branch `feat/rb-field-set` off 133b81a. The syllabus (AyUG-RB, Table 2, Paper II units 2–5) asks every formulation for मात्रा, अनूपान, पथ्यापथ्य, सेवन काल, काल मर्यादा, side effects and research updates. The notes carried मात्रा, अनूपान and indications; the other four are added as one panel per note, so the field set sits in one block instead of seven scattered sentences.
- **note.rb.29 (unit 2, single herbal & mineral drugs).** Five panels, one per drug, rows = the formulations the syllabus names (गुडूची 8, आमलकी 8, भल्लातक 6, गन्धक 7, गैरिक 7). मात्रा by dosage form is quoted from शा. म. १/५–६ (स्वरस अर्ध पल, क्वाथ one पल, कोल measure for what is added); the स्वरस अनूपान for अमृता and धात्री is शा. म. १/७. Formulation doses are the AFI/textbook figures the note already carried.
- **note.rb.30 (unit 3, भस्म, शुद्ध and पिष्टी).** One panel for the fifteen भस्म and one for the शुद्ध द्रव्य and पिष्टी, adding सेवन काल, काल मर्यादा, पथ्यापथ्य and दुष्प्रभाव to the existing dose/अनूपान/indication tables.
- **note.rb.31 (unit 4, rasa योग).** Field panel for the twenty-four योग, from आरोग्यवर्धिनी to हेमगर्भ पोट्टली.
- **note.rb.32 (unit 5, herbal compound formulations).** Field panel for the twenty-five formulations, क्वाथ to लेप गुटी.
- **Please check, and this is the weak joint of the delivery.** मात्रा and अनूपान are sourced (शार्ङ्गधर for the dosage forms, AFI/textbook for each formulation). सेवन काल, काल मर्यादा and पथ्यापथ्य are **derived** from the dosage form and the disease, not quoted from a verse: क्वाथ/चूर्ण निरन्न, अवलेह/अरिष्ट भोजनान्ते, short courses for वत्सनाभ- and पारद-heavy योग, long for रसायन. The classical भेषज सेवन काल list is taught in unit 8 and is not restated here, so these cells are an application of it, not a citation. Each cell should be checked against the भैषज्य रत्नावली reference the syllabus gives for that formulation before expert review.
- **Side effects** are the classical warnings where the text has one (आरुष्कर शोथ for भल्लातक, मलबद्धता for लौह, सीस-भार for नाग) and the preparation-class caution otherwise (पारद, वत्सनाभ, हिङ्गुल). The research-update blocks name what the published work is about and say plainly that most formulations have no trial of their own.

## RB Paper I: मारण and शोधन (delivery 2, part 1) — 25 Dec 2026
AaptaKosha editorial, AI-drafted; expert review pending. Same branch `feat/rb-field-set`.
- **note.rb.12** gains 4.2a (the eight शोधन techniques with what each does and a drug it is used for — स्वेदन, मर्दन, ढालन, निर्वाप, निर्जलीकरण, निमज्जन, भावना, भर्जन), 4.4a (the five मारण types: अग्निपाक, पुटपाक, कूपीपक्व, भानुपाक, स्वांगशीत) and 4.4b (अमृतीकरण and लोहितीकरण). The type names and the technique names are taken from the NCISM AyUG-RB syllabus text itself (Prakriya Paribhasha, A and B). The examples attached to each technique (हिङ्गुल for स्वेदन and भावना, नाग/वङ्ग for ढालन, वत्सनाभ for निमज्जन, गैरिक for भर्जन) are the syllabus's own practical list.
- **Please check:** the definitions of अमृतीकरण and लोहितीकरण are written as process descriptions (removing residual reactivity; driving the metal to its red oxide stage) rather than as quoted lines, because the रस texts that define them are not in this repo. If an examiner expects a specific verse definition, that is the cell to correct.
- **Figures:** `rb-12-marana-types` and `rb-12-shodhana-sequence`, SVG plus 2x PNG twin, drawn from the tables in the note; captions carry the fact.
- **AFI dependency, checked 25 Dec 2026.** AFI itself is not in this repo: `note.intro.ayurvedicformularyofindia` is an introduction written by AaptaKosha and says so ("AaptaKosha does not yet hold a verified source text of this work"). What the repo does hold: the द्रव्य कार्ड (`dravya.starter`, 139 items) carry API single-drug doses — गुडूची चूर्ण 3–6 g and क्वाथ 20–30 g of drug, आमलकी चूर्ण 3–6 g, भल्लातक 1–2 g in क्षीरपाक after शुद्धि — and शार्ङ्गधर म. १/५–६ gives मात्रा by dosage form. So unit 2's मात्रा has a witness; the formulation-level मात्रा and अनूपान in units 2–5 are AFI page citations the notes already carried and are now marked in each note as a named gap waiting on AFI Parts I–III.

## Rasashastra & Bhaishajya Kalpana: pass 1 — unit 2 terminology, unit 6 उपकल्पना, unit 7 मूर्छन and the two सन्धान tests (25 Dec 2026, branch `rb/gaps`)
AaptaKosha editorial, AI-drafted; expert review pending. Driven by the RB audit against `curriculum.ncism.bams.y2.json` @ 8663b28. One new note, five notes extended, one curriculum link added. This is the first of two RB passes: it takes the audit's items 2 to 5. **The per-formulation field set (audit item 1, 75 marks) is not in this pass** and is the next one; it needs AFI for the doses and cannot be written from memory.
- **Unit 2 (10 marks), `rb.17`:** the four निरुक्ति — औषध/ओषधि (√उष्, दाहे), भेषज (√भिष्, सेवायाम्), कल्पना (√क्लृप्, कल्पने), कषाय (√कष्, कषणे) — with what each derivation means in practice, and **पञ्च कषाय योनि** as the five sources (स्वरस, कल्क, क्वाथ, हिम, फाण्ट) with the cross-link to the notes that teach each.
- **Unit 2, `rb.12`:** the five मारण विधियाँ (अग्निपाक, पुटपाक, कूपीपक्व, भानुपाक, स्वाङ्गशीत) with what each does; the four शोधन techniques the audit named (निर्जलीकरण, निमज्जन, भर्जन, भावना); and **अमृतीकरण** and **लोहितीकरण** as named संस्कार that sit between शोधन and मारण.
- **Unit 6 (10 marks), new `note.rb.38`:** प्रमथ्या (शा. म. ख. २/१५२ with its 2-पल dose, and १५३ as the मुस्तक-इन्द्रयव example), उष्णोदक (१६१ four degrees, १६२ properties), क्षीरपाक (१६३ proportions and the क्षीरावशेष end point, १६४ as the पञ्चमूली example), पान and पानीय (१५९, १६०), उदक, लाक्षारस, मांसरस, मन्थ (cross-linked to Note 5), पानक, and अर्क — then all nine in one comparison table with method, dose, सिद्धि लक्षण and shelf life. Linked into unit 6's content ids.
- **Unit 7 (10 marks), `rb.09`:** **मूर्छन** of घृत and of तैल, side by side (what is added, what it removes, what it gives, how it is judged), the classical आम reasoning and the modern reading of the same step; **आवर्तन** as the count that grades a स्नेह; the three examples the syllabus names (फल घृत, क्षीरबला तैल, बला तैल) with use only; and the research-update and market-survey frame.
- **Unit 7, `rb.10`:** the **burning-candle test** and the **lime-water test** as the two सन्धान परीक्षण, and a सिद्धि लक्षण table for a finished आसव-अरिष्ट.
- **Unit 7, `rb.08`:** **कूष्माण्ड अवलेह** as the example the syllabus names, with the order of additions and the reason for each; what decides the shelf life of each form; and the research and market-survey frame for अवलेह.
- **Please check (etymology, not quoted):** the four निरुक्ति are given as the standard शब्दकोश derivations, not from a quoted witness. Confirm the wording against शब्दकल्पद्रुम or अमरकोश before this is called source-checked.
- **Please check (classification):** the five मारण names are the standard textbook list. The fifth, **स्वाङ्गशीत**, is presented as a way of cooling that goes with the other four rather than a fifth heat source, because that is what the term says; if the printed syllabus means something else by it, this is the row to change. **अमृतीकरण** and **लोहितीकरण** are described as procedures and deliberately carry no quantities: the media and the counts must come from the source text.
- **Please check (no witness in this app):** the **अर्क कल्पना** section is the standard description of distillation and of the form, and says so in the note. Its definition श्लोक, its shelf life and its dose are not in any saved witness here and must be read from the source. **लाक्षारस** is given with its use and one quoted usage (शा. म. ख. ९/१९३); its own definition is not quoted. **मांसरस** is given with its properties and use from the मांस वर्ग; the quantities are left to the source.
- **No composition or dose was written from memory.** Every number in the new note is inside a quoted verse (2 पल, 8× जल, 1 : 8 : 32, the four reductions of उष्णोदक). The three स्नेह examples and the अवलेह are given by use and order of addition only.

## RB: merge of the two lines (25 Dec 2026)
The RB work existed on two lines off 133b81a; this is the single line. The other agent's commit 511cb936 was cherry-picked onto `feat/rb-field-set` after fetching its prerequisite d4b1110, and the conflicts were resolved as follows.
- **note.rb.12** — merged rather than kept twice. Kept mine as the structure (one table of all eight शोधन techniques, one table of the five मारण types, my two figures) and took their content where it was better: a "why it works" column on each technique, the correct reading of **स्वाङ्गशीत as a cooling step and not a heat source**, their MISTAKE box (अमृतीकरण is not a synonym for मारण), and their definition of **अमृतीकरण as the संस्कार between शोधन and मारण** — which corrects the looser definition I had written first. Dropped: their two overlapping sections (4.5 five मारण विधियाँ, 4.6 four शोधन techniques) as duplicates of mine.
- **note.rb.38 (theirs) and note.rb.39 (mine, अर्क)** — folded into one. Their rb.38 already carries अर्क as 4.10 inside the उपकल्पना note, which is where the syllabus puts it (Phanta Kalpana: Arka). So my rb.39 was deleted, and its unique material moved into their 4.10: the four parts of the अर्कपातन यन्त्र, the field set (मात्रा, अनूपान, सेवन काल, काल मर्यादा, पथ्यापथ्य, दुष्प्रभाव, shelf life), and the three अर्क-based secondary kalpanas that unit 11 needs (अर्क लवण, अर्क तैल, तुलसी अर्क शर्करा). rb.38 is now wired into **both** y2-rb1-6 and y2-rb1-11.
- **registry / curriculum** — their rb.38 entry (order 318) kept, my rb.39 entry removed; unit 6 keeps rb.38, unit 11 gains rb.38.
- The अर्क honesty note stays: no अर्क witness exists in this app, and rb.38's 4.10 says so in its own text with the API/AFI pages to check against.

## RB — Paper I units 8–10 and the four remaining holes (25 Dec 2026)

Scope: unit 8 (Rasa Dravya Parichaya-I: rb.18, rb.19, rb.20, rb.21), unit 9 (rb.22), unit 10 (rb.23) — the same field set as Paper II units 2–5 (मात्रा, अनूपान, सेवन काल, काल मर्यादा, पथ्यापथ्य, दुष्प्रभाव) plus the syllabus's "अशुद्ध / अपक्व / अविधि सेवनजन्य विकार and शान्त्युपाय" — and the four holes: रस-मण्डप, भेषजागार (unit 1, rb.13), in-vitro skin-irritation testing and case studies (units 13 / Paper II 6, rb.26).

Added, per note:
- rb.18 → 4.5 Field set — the महारस (अभ्रक, स्वर्णमाक्षिक, शिलाजतु) + one shared अशुद्ध-सेवन paragraph for the group.
- rb.19 → 4.5 Field set — the उपरस (गन्धक, गैरिक, काङ्क्षी, हरताल/मनःशिला, हिङ्गुल) + अशुद्ध-सेवन warning (arsenic and mercury drugs).
- rb.20 → 4.6 Field set — the धातु (स्वर्ण, रजत, ताम्र, लौह/मण्डूर, नाग, वङ्ग, यशद) + अशुद्ध/अपक्व/अविधि विकार and शान्त्युपाय.
- rb.21 → 4.4 Field set — सुधा वर्ग, रत्न and पिष्टी.
- rb.22 → 4.5 Field set — कासीस, सस्यक, गौरीपाषाण and the विष/उपविष, where मात्रा and शुद्धि are the whole safety rule.
- rb.23 → 4.4 Field set — रत्न and उपरत्न (its अशुद्ध/अपक्व section already stood at 4.3).
- rb.13 → new 4.3b रस-मण्डप and भेषजागार, with र. र. स. ६/१३–१४ and ६/१६ quoted from the repo text (rasaratna-samucchaya.06.json, verses 13–16) and a three-way table (रसशाला / रस-मण्डप / भेषजागार).
- rb.26 → new 4.4b Skin safety and quality-control testing (OECD 442C/D/E, 439, 492, 467, microbial limits, heavy metals, stability) and new 4.3b Case studies (कण्टकरी अवलेह → granules RCT PMC10710229; दशाङ्ग क्वाथ → घन वटी PMC3157108; नवकार्षिक कषाय / वरुणादि क्वाथ comparative pharmaceutico-analytical studies).

Labelling and limits, stated in the notes themselves:
1. Every field-set table carries a **Sourcing** line: ==the मात्रा, अनूपान, सेवन काल, काल मर्यादा, पथ्यापथ्य and दुष्प्रभाव are standard AFI/textbook figures and derived rules, not quoted verses==. Where the मात्रा figure already stands in Note 30's भस्म panel it is not repeated.
2. **भेषजागार has no quoted witness** in the repo corpus. The note says so in the table cell and in a following caveat rather than inventing a verse. रसशाला (र.र.स. ७) and रस-मण्डप (र.र.स. ६) do have witnesses.
3. The रस-मण्डप verses come from र.र.स. chapter 6, which is the रस-लिङ्ग निर्माण chapter; the note says the मण्डप there is ritual and production space at once so the architecture is not read as a modern process step.
4. The case studies are cited by identifier only (PMC IDs / DOIs). No claim is made about effect sizes beyond what each abstract states.

Still open in RB after this pass: the निरुक्ति flag (four derivations, no quoted witness — left standing at the parent's instruction); त्रिकर्षिक/चतुर्भद्र two readings; कण्टकपञ्चमूल/तृणपञ्चमूल members from कैयदेव e-text only; five दोषघ्न classes as my reading; formulation-level मात्रा/अनूपान as AFI page citations with AFI text absent from the repo; अमृतीकरण/लोहितीकरण as process descriptions; लाक्षारस use without a definition.

## SA2 rebuild — doubtful readings (opened 26 Dec 2026)

Branch `content/sa2-pilot-standard`. The notes quote every verse from the app's own chapter files
(`packages/content/data/samhita/charaka/…`); पदच्छेद and अन्वय are copied from those files unchanged,
because a split that differs from the saved text would make the note disagree with the reader it links to.
Where the saved text looks wrong, it is kept and logged here rather than silently corrected.

- **च. सू. १३/९–११ (स्नेहाध्याय), पदच्छेद.** The saved split reads `स्नेहानाम् द्विविधा सौम्यैः योनिः स्थावर-जङ्गमा`,
  where the verse has the vocative `सौम्य` and no instrumental. Kept as saved; the correct split is
  `सौम्य योनिः`. Needs a pass over the whole Charaka पदच्छेद corpus, since the same joiner produced it.
- **च. सू. १५/१७–१८ (उपकल्पनीय), verse numbering.** The saved unit for the त्रिवृत् कल्क verse carries the
  label `17-18`; the chapter's printed numbering in the editions checked gives the same passage as 17–18,
  so the label is kept.
- **च. सू. २९/१–२** — the opening verse (अथातो दशप्राणायतनीयमध्यायं व्याख्यास्यामः) is quoted in the note without अन्वय: the saved source text has पदच्छेद but no अन्वय for this verse. Quoted with `allow_missing` rather than inventing one.
