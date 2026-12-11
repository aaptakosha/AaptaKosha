#!/usr/bin/env python3
"""Verse integrity patch list from the 11 Dec 2026 content audit (AaptaKosha editorial).

Only structural / encoding fixes; no Sanskrit is reworded or invented. Every Sanskrit
change keeps text that is already in the repo (the same verse, the previous verse, or
the saved witnesses in scripts/fixes/sources/). See review/content-review.md
("Integrity patch list — 11 Dec 2026") for what was changed and what was left.

Idempotent: re-running makes no further change.
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "data")


def load(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return json.load(f)


def save(rel, doc):
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")


def by_label(doc):
    return {v["label"]: v for v in doc["verses"]}


def add_note(doc, note):
    notes = doc.setdefault("editorial_notes", [])
    if note not in notes:
        notes.append(note)


DIGITS = "०१२३४५६७८९"


def to_dev(n):
    return "".join(DIGITS[int(c)] for c in str(n))


# 1. Charaka Sutra 11: verses in reading order and units by verse number. The file listed the
#    39 prose passages first and appended the 66 verse halves (9ab … 65cd) at the end, all in unit 6.
#    Reading order = verse number, the prose passage of a number before its ab/cd halves
#    ("भवति चात्र", "तत्र श्लोकौ" … introduce the verses that follow).
def fix_charaka_su_11():
    rel = "samhita/charaka/charaka.sutra.11.json"
    doc = load(rel)

    def key(v):
        m = re.fullmatch(r"11\.(\d{3})(ab|cd)?", v["label"])
        assert m, v["label"]
        return (int(m.group(1)), {None: 0, "ab": 1, "cd": 2}[m.group(2)])

    doc["verses"].sort(key=key)
    starts = [1, 9, 34, 45, 50, 56]  # first verse number of units 1–6 (unchanged unit titles)
    units = doc["units"]
    assert len(units) == len(starts)
    for u in units:
        u["verse_ids"] = []
    for v in doc["verses"]:
        n = key(v)[0]
        idx = max(i for i, s in enumerate(starts) if n >= s)
        units[idx]["verse_ids"].append(v["verse_id"])
    # 11/6: SARIT quotation marks (` … ऽ) came through as a backtick and an avagraha.
    v6 = by_label(doc)["11.006"]
    v6["sanskrit"] = v6["sanskrit"].replace("--- `मातरं", "--- ‘मातरं").replace("इति ।ऽ अतः", "इति ।’ अतः")
    add_note(doc, "11 Dec 2026: verses put in reading order (each prose passage before the verse halves of the same number) and units regrouped by verse number; quotation marks in 11/6 normalised. No Sanskrit changed.")
    save(rel, doc)


# 2. Ashtanga Hridaya Sutra 4: the two opening prose lines were labelled "1" and "2" (same as
#    verses 1 and 2) and the colophon "39" (the witness ends at 36; there are no verses 37–38).
def fix_ah_su_4():
    rel = "samhita/ashtanga-hridaya/ashtanga.hridaya.sutra.04.json"
    doc = load(rel)
    for v in doc["verses"]:
        if v["verse_id"].endswith(".ah-s4-intro-1"):
            v["label"] = "intro-01"
        elif v["verse_id"].endswith(".ah-s4-intro-2"):
            v["label"] = "intro-02"
        elif v["verse_id"] == "ashtanga.hridaya.sutra.04.39" and v["sanskrit"].startswith("इति "):
            v["label"] = "colophon"
            v["kind"] = "colophon"
    add_note(doc, "11 Dec 2026: opening prose relabelled intro-01/intro-02 and the colophon relabelled (was 39; the Wikisource witness ends at verse 36).")
    save(rel, doc)


# 3. Sharangadhara: in five places the online witness prints the previous verse again before a
#    verse (… ॥N <next verse>). The repeat is dropped; the verse keeps only its own text.
REPEATS = [
    ("samhita/sarangadhara/sarangadhara.madhyama.06.json", ["9", "13", "66"]),
    ("samhita/sarangadhara/sarangadhara.madhyama.09.json", ["141"]),
    ("samhita/sarangadhara/sarangadhara.purva.07.json", ["111"]),
]


def norm(x):
    return re.sub(r"[\s॥।०-९]", "", x)


def fix_sharangadhara_repeats():
    for rel, labels in REPEATS:
        doc = load(rel)
        vs = doc["verses"]
        idx = {v["label"]: i for i, v in enumerate(vs)}
        done = []
        for lab in labels:
            i = idx[lab]
            v, prev = vs[i], vs[i - 1]
            m = re.search(r"॥\s*([०-९]+)\s+(?=\S)", v["sanskrit"])
            if not m or norm(v["sanskrit"][: m.start()]) != norm(prev["sanskrit"]):
                continue  # already fixed
            v["sanskrit"] = v["sanskrit"][m.end():].strip()
            flags = [f for f in v.get("quality_flags", []) if not f.startswith("repeat_of_verse_")]
            if flags:
                v["quality_flags"] = flags
            else:
                v.pop("quality_flags", None)
            if v.get("anuvad_hi"):
                v["anuvad_hi"] = re.sub(r"^\[श्लोक [०-९]+ की पुनरावृत्ति — [^\]]*\]\s*", "", v["anuvad_hi"])
            done.append(lab)
        if done:
            add_note(doc, f"11 Dec 2026: the online witness repeats the previous verse before verse(s) {', '.join(done)}; the repeat is no longer shown.")
            save(rel, doc)


# 4. Encoding / OCR junk.
def fix_encoding():
    # Charaka Sutra 3/20: an Urdu ے stood for the Devanagari vowel sign े (वाते).
    rel = "samhita/charaka/charaka.sutra.03.json"
    doc = load(rel)
    v = by_label(doc)["20"]
    if "वातے" in v["sanskrit"]:
        v["sanskrit"] = v["sanskrit"].replace("वातے", "वाते")
        save(rel, doc)
    # Sharangadhara Madhyama 6/148: OCR "व्यिआ!घ्री" for व्याघ्री, the drug named in the same verse's heading.
    rel = "samhita/sarangadhara/sarangadhara.madhyama.06.json"
    doc = load(rel)
    v = by_label(doc)["148"]
    if "व्यिआ!घ्री" in v["sanskrit"]:
        v["sanskrit"] = v["sanskrit"].replace("व्यिआ!घ्री", "व्याघ्री")
    # OCR junk with no saved witness to correct from: flagged for print collation, text left as is.
    for lab in ["65", "66"]:
        v = by_label(doc)[lab]
        if "!" in v["sanskrit"] and "reading_doubtful_see_review" not in v.get("quality_flags", []):
            v["quality_flags"] = v.get("quality_flags", []) + ["reading_doubtful_see_review"]
    save(rel, doc)
    rel = "samhita/sarangadhara/sarangadhara.madhyama.12.json"
    doc = load(rel)
    v = by_label(doc)["71"]
    if "!" in v["sanskrit"] and "reading_doubtful_see_review" not in v.get("quality_flags", []):
        v["quality_flags"] = v.get("quality_flags", []) + ["reading_doubtful_see_review"]
        save(rel, doc)
    # Curriculum AH Su 6: Cyrillic "а" in "Tilа".
    rel = "curriculum/chapters/ncism.y1.ayug-sa1.ah-su-6.json"
    path = os.path.join(ROOT, rel)
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    if "Tilа" in raw:
        with open(path, "w", encoding="utf-8") as f:
            f.write(raw.replace("Tilа", "Tila"))


if __name__ == "__main__":
    fix_charaka_su_11()
    fix_ah_su_4()
    fix_sharangadhara_repeats()
    fix_encoding()
    print("integrity fixes applied")
