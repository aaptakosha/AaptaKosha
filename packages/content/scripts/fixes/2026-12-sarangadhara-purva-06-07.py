#!/usr/bin/env python3
"""One-off fix (Dec 2026): Sarangadhara Purva 6 and 7.

Purva 6
- 6.1 Sanskrit began with scraped TransLiteral page text (site name, menu,
  Marathi blurb, tags). Everything before "तत्र" is removed; the verse text
  itself is untouched.
- The vyakhya notes were shifted against the verses (they were written
  for a witness with extra opening verses). Only two can be placed with
  confidence: the note on v4 paraphrases v1 (यात्यामाशयमाहारः पूर्वं
  प्राणानिलेरितः) and the note on v5 (stages of digestion) describes v2.
  Those two move; the other three (food benefits, six food types, grahani
  as the sixth kala) describe no verse in this file and are removed. They
  are listed in research/content-review.md for an expert to re-place.
- Units are rebuilt from the verse headings actually present (vv 1-28);
  the four empty units claiming vv 30-78 are dropped.

Purva 7
- 7.1: same scraped prefix removed (kept from "रोगाणां").
- 7 vyakhya notes written in English sat in vyakhya_hi; moved to vyakhya_en.
Idempotent.
"""
import json, os, re

D = os.path.join(os.path.dirname(__file__), "..", "..", "data", "samhita", "sarangadhara")


def load(n):
    return json.load(open(os.path.join(D, f"sarangadhara.purva.{n:02d}.json"), encoding="utf-8"))


def save(n, doc):
    with open(os.path.join(D, f"sarangadhara.purva.{n:02d}.json"), "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def strip_scrape(v, marker):
    s = v["sanskrit"]
    if "TransLiteral" in s:
        i = s.index(marker)
        v["sanskrit"] = s[i:].strip()
        v["quality_flags"] = [f for f in v.get("quality_flags", []) if f != "scrape_artifact_suspected"] or None
        if v["quality_flags"] is None:
            del v["quality_flags"]
        v["verification_status"] = "scrape_text_removed_2026_12"


# ---- Purva 6
p6 = load(6)
V = {v["label"]: v for v in p6["verses"]}
strip_scrape(V["1"], "तत्र")
moves = {"1": "4", "2": "5"}  # target verse <- note currently on
notes = {k: v.get("vyakhya_hi") for k, v in V.items()}
if notes.get("4", "").startswith("आहार प्राणवायु"):
    for v in p6["verses"]:
        v.pop("vyakhya_hi", None)
    for tgt, src in moves.items():
        V[tgt]["vyakhya_hi"] = notes[src]
vid = lambda n: f"sarangadhara.purva.06.{n}"
units = [
    ("आहार का पाक-क्रम, सार और मल", 1, 7),
    ("रस से रक्त और धातुओं का पाक-क्रम", 8, 10),
    ("गर्भोत्पत्ति", 11, 12),
    ("बालक की औषध-मात्रा और वयोनुसार कर्म", 13, 18),
    ("बाल्य आदि का दशक-क्रम से ह्रास", 19, 19),
    ("प्रकृति-लक्षण", 20, 23),
    ("निद्रा, मूर्च्छा, ग्लानि, जृम्भा, क्षुत और उद्गार", 24, 28),
]
p6["units"] = [
    {"unit_id": f"sarangadhara.purva.06.unit-{i:02d}", "title_hi": t, "range": f"{a}-{b}" if a != b else str(a),
     "verse_ids": [vid(n) for n in range(a, b + 1)]}
    for i, (t, a, b) in enumerate(units, start=1)
]
note = ("Dec 2026: units rebuilt from the verse headings present in this witness (vv 1-28); "
        "misaligned vyakhya notes removed except two re-placed by hand (v1, v2); scraped page text removed from v1.")
p6["editorial_notes"] = [n for n in (p6.get("editorial_notes") or []) if not n.startswith("Dec 2026")] + [note]
save(6, p6)

# ---- Purva 7
p7 = load(7)
for v in p7["verses"]:
    if v["label"] == "1":
        strip_scrape(v, "रोगाणां")
    t = v.get("vyakhya_hi") or ""
    if t and len(re.findall("[A-Za-z]", t)) > len(re.findall("[\u0900-\u097f]", t)):
        v["vyakhya_en"] = v.pop("vyakhya_hi")
save(7, p7)
print("purva 6/7 fixed")
