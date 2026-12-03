#!/usr/bin/env python3
"""One-off fix (Dec 2026): undo legacy-font conversion artifacts in the
Sarangadhara Sanskrit, only where the correction is unambiguous.

Rules (Sanskrit field of sarangadhara.* chapters only):
 1. A token that begins with something no Sanskrit word can begin with
    (a vowel sign, anusvara, visarga, virama, or ण) is glued back onto the
    previous token: "तद्र सः"→"तद्रसः" is NOT covered by this rule, but
    "क्षौद्रे ण"→"क्षौद्रेण", "मुद्रा ं!"→"मुद्रां!" are.
 2. A conjunct split after bare द्र/ह्र/न्द्रि (no vowel sign, so it cannot end a
    word here) is joined when the next token starts with a consonant:
    "मलद्र वः"→"मलद्रवः", "द्र व्यं"→"द्रव्यं", "कर्मेन्द्रि यं"→"कर्मेन्द्रियं".
    A token that is only "द्र", "द्रा" or "द्रो" (never a word) is joined to the next.
    "हृद्रो ग…"→"हृद्रोग…", "द्रो ण…"→"द्रोण…".
 3. Stray "!" from the font mapping: after ं/ः ("मुद्रां!"→"मुद्रां"), inside
    "्! य" ("त्र्! यूषण"→"त्र्यूषण"), and the reph-shift tokens
    "चतुद्रो र्णे!"→"चतुर्द्रोणे", "…भिद्रो र्ण!नीरेण"→"…भिर्द्रोणनीरेण",
    "जैद्रा र्वैः!"→"जैर्द्रवैः", "आद्रो र्!"→"आर्द्रो", "चर्माद्र रं!"→"चर्मार्द्रं".
 4. Doubled र in "ह्र्रसेत्"→"ह्रसेत्"; OCR "स्थिरा भयेत्"→"स्थिरा भवेत्".
Everything else that still looks wrong (any "!" left, ambiguous द्रा/द्रे/द्रो
splits) is printed for content-review.md, not changed. Idempotent.
"""
import glob, json, os, re, collections

D = os.path.join(os.path.dirname(__file__), "..", "..", "data", "samhita", "sarangadhara")
SIGN = "\u093e-\u094d\u0902\u0903\u0962\u0963"  # vowel signs, virama, anusvara, visarga
CONS = "\u0915-\u0939"

RULES = [
    ("reph", re.compile(r"चतुद्रो र्णे!"), "चतुर्द्रोणे"),
    ("reph", re.compile(r"भिद्रो र्ण!नीरेण"), "भिर्द्रोणनीरेण"),
    ("reph", re.compile(r"जैद्रा र्वैः!"), "जैर्द्रवैः"),
    ("reph", re.compile(r"आद्रो र्!"), "आर्द्रो"),
    ("reph", re.compile(r"चर्माद्र रं!"), "चर्मार्द्रं"),
    ("bang", re.compile(r"्! ?य"), "्य"),
    ("glue", re.compile(rf"(?<=[\u0900-\u097f]) (?=[{SIGN}ण])"), ""),
    ("bang", re.compile(r"(?<=[ंः])!"), ""),
    ("split", re.compile(rf"(?<=[द|ह]्र) (?=[{CONS}])"), ""),
    ("split", re.compile(rf"(?<=न्द्रि) (?=य)"), ""),
    ("split", re.compile(rf"(?:(?<=^)|(?<=\s))(द्र|द्रा|द्रो) (?=[{CONS}])"), r"\1"),
    ("split", re.compile(r"हृद्रो (?=ग)"), "हृद्रो"),
    ("split", re.compile(r"द्रो (?=ण)"), "द्रो"),
    ("ocr", re.compile(r"ह्र्र"), "ह्र"),
    ("ocr", re.compile(r"स्थिरा भयेत्"), "स्थिरा भवेत्"),
]

counts = collections.Counter()
left = []
for path in sorted(glob.glob(os.path.join(D, "*.json"))):
    doc = json.load(open(path, encoding="utf-8"))
    changed = False
    for v in doc["verses"]:
        s = v["sanskrit"]
        for name, rx, rep in RULES:
            s, n = rx.subn(rep, s)
            counts[name] += n
        if s != v["sanskrit"]:
            v["sanskrit"] = s
            changed = True
        for m in re.finditer(r"\S*!\S*", s):
            left.append((v["verse_id"], m.group(0)))
        for m in re.finditer(r"\S*(?:द्रा|द्रे|द्रो|द्रै) [\u0915-\u0939]\S*", s):
            left.append((v["verse_id"], m.group(0)))
    if changed:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
print(dict(counts))
print(len(left), "left for review")
for vid, tok in left:
    print(f"{vid}\t{tok}")
