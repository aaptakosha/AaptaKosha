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
