#!/usr/bin/env python3
"""One-off fix (Dec 2026): realign Charaka Sutrasthana 1, verses 1-15.

The migrated file merged source verses 1 ("अथातो ...") and 2 ("इति ह स्माह
भगवानात्रेयः") into one entry, which shifted verses 2-14 down by one; verse
15 was then a verbatim duplicate of 14. Numbering below follows the primary
transcription (vedicreserve.miu.edu/charaka/charaka_sutra_new.html), where
16 onward already matched.

- 001 keeps line 1, new 002 gets line 2 (their existing Hindi sentences are
  split, nothing new is written);
- old 002..014 move to 003..015 with their Sanskrit and Hindi unchanged;
- the duplicate old 015 is dropped; its NCISM recitation flag stays on 015
  (सुखोपविष्टास्ते ... आरोग्यं मूलमुत्तमम्, verse 15 in the source);
- units 01/02 are re-cut to 1-6 / 7-15 so they keep the same passages.
Idempotent: does nothing once 002 is the "इति ह स्माह" line.
"""
import json, os, copy

P = os.path.join(os.path.dirname(__file__), "..", "..", "data", "samhita", "charaka", "charaka.sutra.01.json")
doc = json.load(open(P, encoding="utf-8"))
V = doc["verses"]
vid = lambda n: f"charaka.sutra.01.{n:03d}"
if V[1]["sanskrit"].startswith("इति ह स्माह"):
    print("already realigned")
    raise SystemExit(0)

assert V[14]["sanskrit"] == V[13]["sanskrit"], "expected 015 to duplicate 014"
first = V[0]
l1, l2 = first["sanskrit"].split("\n")
an1, an2 = "अब दीर्घञ्जीवितीय अध्याय का विवेचन प्रारम्भ करते हैं।", "भगवान् आत्रेय ने ऐसा कहा।"
assert first["anuvad_hi"] == f"{an1} {an2}"

v1 = dict(first, sanskrit=l1, anuvad_hi=an1)
v1.pop("tika", None)
v2 = {
    "verse_id": vid(2), "label": "2", "kind": "prose", "section_hi": first["section_hi"],
    "sanskrit": l2, "anuvad_hi": an2,
    "source_locator": "Charaka Samhita, Sutrasthana 1, verse 2",
}
shifted = []
for n, old in enumerate(V[1:14], start=3):
    nv = copy.deepcopy(old)
    nv["verse_id"], nv["label"] = vid(n), str(n)
    nv["source_locator"] = f"Charaka Samhita, Sutrasthana 1, verse {n}"
    shifted.append(nv)
shifted[-1]["recitation"] = "ncism_explicit"  # 015 सुखोपविष्टास्ते…
doc["verses"] = [v1, v2] + shifted + V[15:]

for u in doc["units"]:
    if u["unit_id"].endswith("unit-01"):
        u["verse_ids"], u["range"] = [vid(n) for n in range(1, 7)], "1-6"
    elif u["unit_id"].endswith("unit-02"):
        u["verse_ids"], u["range"] = [vid(n) for n in range(7, 16)], "7-15"

ids = [v["verse_id"] for v in doc["verses"]]
assert len(ids) == len(set(ids)) == 140, len(ids)
with open(P, "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=2)
    fh.write("\n")
print("realigned charaka.sutra.01 verses 1-15")
