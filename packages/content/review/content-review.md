# Content items for expert review

Items found while fixing the content in Dec 2026 that need a subject expert
(Sanskrit / Ayurveda) before they can be changed. Nothing listed here was
altered in the data unless it says "fixed".

## Charaka Samhita, Sutrasthana 1
- fixed: verses 1-15 realigned (1 and 2 had been merged; 15 duplicated 14).
- 1.6 `विघ्नमूता यदारोगाः` — the transcription reads विघ्नमूता; standard
  editions read `विघ्नभूता यदा रोगाः`. Left as transcribed; confirm against a print.
- 1.14 `दयमस्य` — standard editions read `दमस्य`. Left as transcribed.
- 140 per-verse "टीका" entries were template filler, not a commentary (removed;
  see below). The chapter has no classical commentary layer until a real,
  attributed one (e.g. Chakrapāṇi, Āyurveda-Dīpikā, with edition) is added.

## Sarangadhara Purva 6 (आहारादिगतिकथनम्)
- fixed: scraped TransLiteral page text removed from 6.1; units rebuilt from the
  verse headings (vv 1-28); the four empty units for vv 30-78 dropped.
- vyakhya: only two notes could be placed with confidence (now on v1 and v2).
  Removed notes that match no verse in this file — an expert may re-place them
  if the witness has these verses:
  - "आहार तृप्ति, तत्काल बल, शरीरधारण तथा आयु, तेज, उत्साह, स्मृति, ओज और अग्नि की वृद्धि से सम्बद्ध बताया गया है।"
  - "आहार के छह प्रकार—भोज्य, भक्ष्य, चर्व्य, लेह्य, चोष्य और पेय—बताये गये हैं।"
  - "ग्रहणी को छठी पित्तधरा कला तथा आमाशय-पक्वाशय के मध्य स्थित बताया गया है।"
- Is the chapter complete at 28 verses (colophon present)? Marked "partial" until checked.
- Every Sanskrit field starts with the TransLiteral section heading
  (e.g. "आहारस्याम्लभाव ग्रहणीनयन कटुभावानां निर्देशः"). These are editorial
  headings, not mūla; consider moving them to `section_hi`.

## Sarangadhara Purva 7
- fixed: scraped page text removed from 7.1; 7 English notes moved from
  vyakhya_hi to vyakhya_en (7.1, 7.65, 7.66, 7.83, 7.164, 7.180, 7.204). They
  still need a Hindi vyakhya.

## Template text removed (Dec 2026) — needs real content
Placeholder text was being shown as translation or classical commentary.
It was removed mechanically by scripts/fixes/2026-12-remove-template-layers.py;
nothing new was written in its place. The reader hides a layer that is absent.
- Charaka Sū 1-6, 11, 12: every "टीका" entry was template filler (e.g. "इस श्लोक का
  आशय <anuvad> … शास्त्रीय अध्ययन के रूप में ग्रहण करना चाहिए", "यह श्लोक <topic> के
  संदर्भ में पढ़ें। <anuvad>", "अध्ययन-सार: श्लोक # …", "# की टीका: …"). These chapters
  now have no commentary layer.
- Charaka Sū 5 (111 verses) and Sū 6 (51 verses): anuvad and vyakhya were
  placeholders ("श्लोक N का हिन्दी अध्ययन-अर्थ: …", "इस श्लोक को … के संदर्भ में पढ़ें").
  **These two chapters now show Sanskrit only and need a real Hindi anuvad.**
- Charaka Sū 7-10 and Madhava Nidana 1: the verse-specific notes labelled "टीका"
  are AaptaKosha's own study notes, so they are now labelled "अध्ययन-टिप्पणी ·
  AaptaKosha editorial". An expert should check them before they are relied on.
- Ashtanga Hridaya Sū 1: 39 "सर्वाङ्गसुन्दरी (सार)" entries only repeated the anuvad
  under the commentary's name; removed. The remaining Sarvāṅgasundarī /
  Āyurvedarasāyana renderings should be checked against the I-AIM e-Hṛdayam text
  and given an `edition`.
- Real commentaries to add later, each with `author` and `edition`: Chakrapāṇidatta
  (Āyurveda-Dīpikā) for Charaka; Dalhaṇa for Suśruta; Aruṇadatta / Hemādri for AH;
  Madhukośa for Mādhava Nidāna; Āḍhamalla's Dīpikā / Kāśīrāma's Gūḍhārthadīpikā for
  Śārṅgadhara — subject to reuse terms (see CONTENT_NOTICE.md).

## Śārṅgadhara Saṃhitā — Sanskrit left after the Dec 2026 normalisation

`packages/content/scripts/fixes/2026-12-sarangadhara-normalise.py` fixed the unambiguous
legacy-font artifacts (glued vowel signs, split conjuncts, stray "!"). The 100 tokens
below are ambiguous (a "!" left, or a द्रा/द्रे/द्रो/द्रै split that may be a real word
boundary) and need a reader to check them against a printed edition.

| verse_id | token |
|---|---|
| sarangadhara.madhyama.02.10 | `क्षुद्रा दिक्वाथः` |
| sarangadhara.madhyama.02.10 | `क्षुद्रा किराततिक्तं` |
| sarangadhara.madhyama.02.13 | `काश्मरीसारिवाद्रा क्षात्रायमाणाऽमृताभवः` |
| sarangadhara.madhyama.02.23 | `लघुक्षुद्रा दिक्वाथः` |
| sarangadhara.madhyama.02.23 | `क्षुद्रा शुण्ठीगुडूचीनां` |
| sarangadhara.madhyama.02.33 | `हृत्कण्ठग्रहपार्श्वार्त्तितन्द्रा मस्तकशूलहृत्` |
| sarangadhara.madhyama.02.36 | `प्रलापश्वासतन्द्रा घ्नं` |
| sarangadhara.madhyama.02.44 | `कासश्वासवमीहिक्कातन्द्रा हृद्ग्रहनाशनः` |
| sarangadhara.madhyama.02.52 | `बृहत्क्षुद्रा दिक्वाथः` |
| sarangadhara.madhyama.02.52 | `क्षुद्रा धान्यकशुण्ठीभिर्गुडूचीमुस्तपद्मकैः` |
| sarangadhara.madhyama.02.53 | `कटुकेन्द्रा यवारिष्टभार्ङ्गीपर्पटकैः` |
| sarangadhara.madhyama.02.54 | `मुस्ताक्षुद्रा मृताशुण्ठीधात्रीक्वाथः` |
| sarangadhara.madhyama.02.57 | `पटोलत्रिफलानिम्बद्रा क्षाशम्याकवासकैः` |
| sarangadhara.madhyama.02.80 | `वासाद्रा क्षाऽभयाक्वाथः` |
| sarangadhara.madhyama.02.82 | `क्षुद्रा शृतस्तथा` |
| sarangadhara.madhyama.02.83 | `क्षुद्रा दिक्वाथः` |
| sarangadhara.madhyama.02.83 | `क्षुद्रा कुलत्थवासाभिर्नागरेण` |
| sarangadhara.madhyama.02.104 | `गुन्द्रा बकपुष्पोऽग्निमन्थकः` |
| sarangadhara.madhyama.02.139 | `भार्ङ्गीक्षुद्रा वचानिम्बनिशाद्वयफलत्रिकैः` |
| sarangadhara.madhyama.03.6 | `सक्षौद्रो ज्वरनाशनः` |
| sarangadhara.madhyama.06.42 | `आर्द्रकस्वरसक्षौद्रै र्लिह्यात्कफविनाशनम्` |
| sarangadhara.madhyama.06.65 | `इ!पिप्पली` |
| sarangadhara.madhyama.06.66 | `इ!पिप्पली` |
| sarangadhara.madhyama.06.66 | `हितमि!` |
| sarangadhara.madhyama.06.78 | `भद्रै ला` |
| sarangadhara.madhyama.06.148 | `व्यिआ!घ्रीजीरकधात्रीणां` |
| sarangadhara.madhyama.08.3 | `मुद्रा गन्धवर्णरसोद्भवः` |
| sarangadhara.madhyama.09.72 | `हरिद्रे स्थिरा` |
| sarangadhara.madhyama.09.88 | `हरिद्रे द्वे` |
| sarangadhara.madhyama.09.99 | `हरिद्रे द्वे` |
| sarangadhara.madhyama.09.125 | `क्षुद्रा मर्कटी` |
| sarangadhara.madhyama.09.148 | `हरिद्रा कल्कसंयुतम्` |
| sarangadhara.madhyama.09.183 | `कुष्ठंबिल्वकणाशुण्ठीद्रा क्षाकल्ककषायवत्` |
| sarangadhara.madhyama.09.192 | `हरिद्रा सारिवा` |
| sarangadhara.madhyama.09.195 | `हरिद्रे द्वे` |
| sarangadhara.madhyama.09.202 | `हरिद्रे द्वे` |
| sarangadhara.madhyama.10.9 | `गुडशुक्तेक्षुशुक्तद्रा क्षाशुक्तानां` |
| sarangadhara.madhyama.10.28 | `हरिद्रा चित्रको` |
| sarangadhara.madhyama.10.83 | `हरिद्रा शतपुष्पा` |
| sarangadhara.madhyama.11.102 | `धारयेद्रा त्रौ` |
| sarangadhara.madhyama.12.26 | `भस्ममुद्रा प्रदापयेत्` |
| sarangadhara.madhyama.12.31 | `मुद्रा दत्त्वा` |
| sarangadhara.madhyama.12.36 | `मुद्रा प्रदीयते` |
| sarangadhara.madhyama.12.37 | `मुद्रा दत्त्वा` |
| sarangadhara.madhyama.12.70 | `त्यजेदयुक्तनिद्रा च` |
| sarangadhara.madhyama.12.71 | `लोकनाथेऽस्तुऐ!` |
| sarangadhara.madhyama.12.77 | `निद्रा नाशेऽतिसारे` |
| sarangadhara.madhyama.12.85 | `मण्डलाद्रा जयक्ष्मनुत्` |
| sarangadhara.madhyama.12.122 | `उद्घाटयेन्मुद्रा मुपरिस्थां` |
| sarangadhara.madhyama.12.130 | `धूर्त्तजद्रा वैर्दिनमेकं` |
| sarangadhara.madhyama.12.144 | `हरिद्रा वारिणा` |
| sarangadhara.madhyama.12.151 | `दशपिप्पलिकाक्षौद्रै रेकोनत्रिंशदूषणैः` |
| sarangadhara.madhyama.12.156 | `भावयेत्कन्यकाद्रा वैः` |
| sarangadhara.madhyama.12.157 | `पृथग्द्रा वैर्भाव्यं` |
| sarangadhara.madhyama.12.161 | `लेहयेत्क्षौद्रै र्भक्ष्यं` |
| sarangadhara.madhyama.12.167 | `मुण्डीद्रा वैर्दिनैकं` |
| sarangadhara.madhyama.12.213 | `भक्षयेत्क्षौद्रै र्गुल्मप्लीहादिकं` |
| sarangadhara.madhyama.12.215 | `दिनैकमार्द्रकद्रा वैर्मर्द्यं` |
| sarangadhara.madhyama.12.227 | `तिक्तकोशातकीद्रा वैर्दिनैकं` |
| sarangadhara.madhyama.12.228 | `लिहेत्क्षौद्रै रसं` |
| sarangadhara.madhyama.12.231 | `माषैकमार्द्रकद्रा वैर्लेहयेद्वातनाशनम्` |
| sarangadhara.madhyama.12.237 | `जयेद्रो गहरो` |
| sarangadhara.madhyama.12.245 | `बीजपूरार्द्रकद्रा वैर्मरिचैः` |
| sarangadhara.madhyama.12.253 | `जयन्तीजम्बीरभृङ्गद्रा वैर्विमर्दयेत्` |
| sarangadhara.madhyama.12.255 | `कपित्थविजयाद्रा वैर्भावयेत्सप्तधा` |
| sarangadhara.madhyama.12.260 | `कन्यकाद्रा वैर्न्यसेत्काचमये` |
| sarangadhara.madhyama.12.281 | `पलाशकदलीद्रा वैर्बीजकस्य` |
| sarangadhara.madhyama.12.282 | `नीलिकाऽलम्बुषाद्रा वैर्बब्बूलफलिकारसैः` |
| sarangadhara.purva.01.46 | `सदैवार्द्रा द्विगुणा` |
| sarangadhara.purva.06.24 | `निद्रा मूर्च्छाभ्रान्तितन्द्रा` |
| sarangadhara.purva.06.24 | `निद्रा स्यान्मूर्च्छा` |
| sarangadhara.purva.06.24 | `पित्तानिलैर्भ्रान्तिस्तन्द्रा श्लेष्मतमोऽनिलैः` |
| sarangadhara.purva.07.31 | `मूर्च्छाभ्रमनिद्रा तन्द्रा` |
| sarangadhara.purva.07.32 | `निद्रा तन्द्रा` |
| sarangadhara.purva.07.46 | `निद्रा घातात्तृतीयः` |
| sarangadhara.purva.07.61 | `हरिद्रा ख्यो` |
| sarangadhara.purva.07.62 | `हरिद्रा ख्यो` |
| sarangadhara.purva.07.112 | `निद्रा नाशः` |
| sarangadhara.uttara.01.7 | `शोफार्शस्तन्द्रा निद्रा` |
| sarangadhara.uttara.03.26 | `तिलद्रा क्षाकल्कं` |
| sarangadhara.uttara.03.32 | `तन्द्रा निद्रा` |
| sarangadhara.uttara.03.34 | `तन्द्रा निद्रा` |
| sarangadhara.uttara.09.18 | `छिद्रे नेत्रं` |
| sarangadhara.uttara.10.9 | `सक्षौद्रो हनुवक्त्रस्थो` |
| sarangadhara.uttara.11.2 | `आर्द्रो व्याधिहरः` |
| sarangadhara.uttara.11.13 | `अर्कक्षीरहरिद्रा भ्यां` |
| sarangadhara.uttara.11.72 | `आर्द्रो घनस्तथोष्णः` |
| sarangadhara.uttara.11.116 | `योनिद्रा वकरो` |
| sarangadhara.uttara.11.116 | `तल्लिप्तलिङ्गसंयोगाद्योनिद्रा वोऽभिजायते` |
| sarangadhara.uttara.12.6 | `निद्रा मदो` |
| sarangadhara.uttara.12.27 | `मूर्च्छाऽतिनिद्रा भीतिमदश्रमैः` |
| sarangadhara.uttara.13.34 | `वचाहरिद्रा निम्बैर्वा` |
| sarangadhara.uttara.13.75 | `चन्द्रो दया` |
| sarangadhara.uttara.13.77 | `वर्त्तिश्चन्द्रो दया` |
| sarangadhara.uttara.13.81 | `तन्द्रा नाशिनी` |
| sarangadhara.uttara.13.85 | `हरिद्रे द्वे` |
| sarangadhara.uttara.13.90 | `अतिनिद्रा हरमञ्जनम्` |
| sarangadhara.uttara.13.90 | `क्षौद्रा श्वलालासंघृष्टैर्मरिचैर्नेत्रमञ्जयेत्` |
| sarangadhara.uttara.13.90 | `अतिनिद्रा शमं` |
| sarangadhara.uttara.13.91 | `तन्द्रा घ्नमञ्जनम्` |

## Mādhava Nidāna ch. 2, 4-12 and Roga Nidan Paper I notes (added Dec 2026)

Added as `completeness: partial`: Sanskrit mūla + unit titles/summaries + range
summaries. Per-verse Hindi anuvad added later in Dec 2026 (chapters then marked `full`).

- **Hindi anuvad + अध्ययन-टिप्पणी (Dec 2026):** every verse's `anuvad_hi` and every
  `aaptakosha-note` tika ("अध्ययन-टिप्पणी · AaptaKosha editorial") in `madhava.nidana.02`,
  `04`-`12` are **AI-drafted AaptaKosha editorial**, written from the Wikisource mūla —
  not Madhukośa, Ātaṅkadarpaṇa or any printed translation. Needs expert review for
  accuracy of terms, lakṣaṇa lists and sādhyāsādhyatā. Verses with doubtful readings were
  translated in the standard sense and carry `quality_flags: reading_doubtful_see_review`
  (reader shows a warning pill); the assumed reading is stated in that verse's note.
  Merge script: `packages/content/scripts/fixes/2026-12-madhava-anuvad.py`.

- **Source:** sa.wikisource `माधवनिदानम्`, revision 75848 (2016-08-12). Only mechanical
  OCR fixes were applied (split `द्र `/`द्रि `, stray `!`, `ॄ`→`ृ`) plus four line-initial
  fixes: `सिप्तमे`→`सप्तमे` (2.24-1), `त्रियः`→`त्रयः` (2.25-1), `रिसरक्ताश्रितः`→`रसरक्ताश्रितः`
  (2.54-1), `स्विपतः`→`स्वपतः` (4.17-4). All verses carry
  `verification_status: needs_print_collation` — collate with a printed edition
  (e.g. Chaukhambha Madhukosha edition) before marking verified.
- Remaining transcription doubts seen while checking (left as transcribed):
  2.32 `धातुमन्यमतं` (read `धातुमन्यतमं`?), 2.10 `स्वदेश्च` (read `स्वेदश्च`?),
  5.37 `जायन्तेऽशासि` and `बलिम्` (read `जायन्तेऽर्शांसि`, `वलिम्`?), 2.33-34 `सन्तत्यायोऽविसर्गीस्यात्`.
- **Numbering:** labels follow the source. Where Wikisource restarts numbering or
  uses `17-1` style sub-numbers, the label is `<main>-<n>` (e.g. 2.24-1, 2.25-1…5,
  2.54-1, 4.17-1…4, 4.19-1, 8.23-1, 12.15-1). 2.33-34 is one block in the source. An
  expert should confirm which of these are prakṣipta/quoted passages.
- **Editorial layers to review:** all unit titles, `summary_hi` and `range_notes` in
  `madhava.nidana.02`, `04`-`12` are AaptaKosha editorial, written from the mūla; not
  Madhukośa or Ātaṅkadarpaṇa.
- **Roga Nidan Paper I notes** (`note.roga-nidan.01`…`14`, units 1-16, 19, 24, 25, 27):
  AaptaKosha editorial study notes. Check especially: 62 dosha-bheda breakdown
  (note 04), rogamārga lists (note 05), dhātu kṣaya/vṛddhi table (note 09), the
  18 upaśaya examples (note 03) and the arishta classification (note 14).
- **MCQs:** `madhava.nidana.01-02.revision`, `03-05`, `06-08`, `09-10`, `11-12`
  (10 questions each, AaptaKosha editorial); every answer cites the verse in `refs`.

## Charaka Samhita, Sutrasthana 6 and 7 (Dec 2026)
- Per-verse Hindi anuvad for Su 6 (all 51) and Su 7 vv 1, 2, 33.1, 35.1, 35.2, plus 16 "अध्ययन-टिप्पणी", are AaptaKosha editorial (AI-drafted from the Sanskrit) — expert review pending.
- 7.35.2 `बालवृद्धप्रवाताश्च`: "प्रवाताः" unclear; translated as वात-प्रधान. Confirm against a print.
- 7.33.1, 7.35.1, 7.35.2 are bracketed/later additions in some editions.

## Charaka Samhita, Sutrasthana 5 (Dec 2026)
- Per-verse Hindi anuvad (all 111) and 37 "अध्ययन-टिप्पणी" are AaptaKosha editorial (AI-drafted from the Sanskrit) — expert review pending.
- 5.77: six lines, "तथा तथा" repeated — possibly two verses merged or a variant reading.
- 5.108 `भक्षयेदन्तपवनं` reads as दन्तपवनं.
- 5.111 `पादत्रच्छरधारणे` — likely पादत्रच्छत्रधारणे (translated as छत्र).

## Roga Nidan Paper I — units 17, 18, 20-23, 26, 28 (Dec 2026)
- `note.roga-nidan.15`…`22` (8 notes: Ashtanindita, Janapadodhwamsa, Vyadhikshamatva, Rogi bala pareeksha, Dhatu paka, Infection & nutritional disorders, Vyadhi bala pareeksha, Digital health & AI) are AaptaKosha editorial, AI-drafted, Hindi-first — expert review pending. No Sanskrit quoted.
- Check especially: endocrine correlations of the eight nindita (note 15, editorial, not classical); dhatu-paka lakshana list and its source (note 19); 20 krimi grouping (note 20); NAMASTE / ICD-11 TM2 / ABDM facts current (note 22).
- MCQ `roga-nidan.paper1.units-17-28.revision` (10 Q, AaptaKosha editorial, AI-drafted); refs point to the notes.

## Sushruta Samhita, Sutrasthana 1 (Dec 2026)
- Hindi anuvad for all 10 passages in the file (1-10) and 7 "अध्ययन-टिप्पणी" are AaptaKosha editorial (AI-drafted from the Sanskrit) — expert review pending. Not Dalhana.
- Doubtful readings, translated in the standard sense and flagged `reading_doubtful_see_review`: 1.6 `अनुत्पाद्यैवपरजाः` (read `अनुत्पाद्यैव प्रजाः`), `अल्पमेध स्त्वं` (read `अल्पमेधस्त्वं`); 1.8 `लोहलोष्टासथि` (read `लोहलोष्टास्थि`).
- Completeness stays `partial`: the file holds only passages 1-10; the rest of the chapter is not yet transcribed.

## Kriya Sharir notes (Dec 2026)
- `note.kriya-sharir.02`…`09` (8 notes: Tridosha; Vata-Pitta-Kapha five types; Dosha vriddhi-kshaya + Kriyakala; Prakriti; Ahara + Agni; Sapta dhatu; Ojas; Mala) are AaptaKosha editorial, AI-drafted, Hindi-first — expert review pending. No Sanskrit verses quoted; read the verses in the source texts.
- Check especially: dosha guna lists and subtype seats (ranjaka pitta seat differs by text), vriddhi-kshaya lakshana (note 04), dhatu upadhatu/mala table (note 07), ojas quantity (para 8 bindu / apara ardha anjali per Chakrapani) and the three ojas-vikriti stages (note 08), all modern correlations (editorial, not classical).

## Sarangadhara Purva Khanda — Hindi anuvad (Dec 2026)
- Per-verse Hindi anuvad added for Purva 1 (62 incl. heading), 2 (50), 4 (35) and 6 (28 = all verses in the file) — 175 verses; plus 75 "अध्ययन-टिप्पणी". All AaptaKosha editorial, AI-drafted from the Sanskrit — expert review pending. Not Āḍhamalla's Dīpikā, Kāśīrāma's Gūḍhārthadīpikā or any other classical ṭīkā.
- Completeness set to `full` for Purva 1, 2, 4 (every verse has anuvad; colophon/printed ending confirmed by the listed witnesses). Purva 6 stays `partial` (witness has only vv 1-28 of ~78).
- Purva 3 and 5 have no Sanskrit in the data (outline only) — no anuvad possible until the mūla is sourced.
- Doubtful readings, translated in the standard sense and flagged `reading_doubtful_see_review`:
  - 1.31 `द्विसहस्त्रं` → द्विसहस्रं; 1.33 `गुज्जाऽदिमान` → गुञ्जादिमान।
  - 2.23 rasa-bhūta line garbled (`धराम्बुक्ष्मानलजलज्वलनैनाकाशमारुतैः। वावग्नि…`) — translated per the standard pairs; 2.43 `च्चयमेव` unclear (स्वयमेव?) and the praśama seasons need checking; 2.48 `जीर्यत्यत्रे` → जीर्यत्यन्ने। Note 2.25-27 lack the snigdha/rūkṣa lines.
  - 4.16 `मज्जामलानि` split as मज्जा + आमलानि; 4.25/4.26 share one pāda (probably one verse split); 4.28 `तद्विद् रूक्षणम्` → तद्धि रूक्षणम्; 4.34 "जल पर तेल की भाँति" is normally the āśukārī lakṣaṇa.
  - 6.2 `कोष्ठवह्विना` → कोष्ठवह्निना; 6.5 `मन्दबह्नि` → मन्दवह्नि।
- Modern unit equivalents in notes (e.g. karṣa ≈ 12 g) are indicative only; confirm against the Ayurvedic Pharmacopoeia of India.

## AIAPGET PYQ — 2024 Ayurveda (added Dec 2026)
Files: `assessments/aiapget.2024.ayurveda.01.json` (34 Q, paper Q1–60) and
`assessments/aiapget.2024.ayurveda.02.json` (40 Q, paper Q61–120); provenance in
`provenance/aiapget.2024.ayurveda.0{1,2}.json`.
- Source: NTA AIAPGET 2024 Ayurveda question paper (06 Jul 2024, shift 1), final
  answer key (Ayurveda page). Questions transcribed from the paper's English-medium
  question images (two OCR passes that had to agree); answers mapped by NTA
  Question Id. No question text or answer was written by AaptaKosha.
- 74 of 120 included. Left out (46): 3 dropped by NTA (Q17, Q67, Q68); 43 not
  extracted reliably — match-the-list / roman-numeral options, Devanagari quotes
  inside English text, tables, OCR disagreement (Q2, 5, 6, 12, 14, 15, 19, 20, 21,
  22, 23, 24, 28, 32, 33, 34, 35, 36, 38, 39, 51, 53, 55, 56, 59, 65, 66, 69, 71,
  73, 79, 84, 85, 86, 88, 89, 90, 91, 95, 96, 97, 106, 107).
- Q8 and Q37 have two accepted answers in the NTA key (1,4 and 2,3).
- To check: proofread question text against the paper (OCR transcription, typos
  in the original such as "Graghani", "fasle", "Klinfelter" are kept as printed).
- AaptaKosha editorial: the subject tags on each question (Kayachikitsa,
  Shalakya Tantra, …) and source tags (Charaka Samhita, …). No explanations added.
- Not added: 2025 and 2023 papers. Only low-resolution, watermarked page scans
  were reachable; a trial OCR showed recurring errors in Sanskrit terms
  (e.g. "Vaatavyadni", "Sarnudbhoota"), so nothing was added rather than guess.
  NTA final keys for both years were found (2025: homeopathy360 copy of the NTA
  key; 2023: nta.ac.in Notice_20230823175324.pdf).
