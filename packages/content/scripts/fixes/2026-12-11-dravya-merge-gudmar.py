#!/usr/bin/env python3
"""Merge the duplicate dravya card "gudmar" (supplementary) into "meshshrungi" (NCISM-97 #64).

Both cards are Gymnema sylvestre and both came from the author's Dravyaguna 97 project. The
NCISM card is kept; the supplementary card only fills gaps (an extra paryaya, uses and the root
doses it lists). Nothing new is written. /dravya/gudmar redirects to /dravya/meshshrungi
(apps/web/next.config.ts). Idempotent. Audit, 11 Dec 2026.
"""
import json
import os

PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "dravya", "dravya.starter.json")

with open(PATH, encoding="utf-8") as f:
    doc = json.load(f)
items = doc["items"]
ids = [x["dravya_id"] for x in items]
if "gudmar" in ids:
    keep = items[ids.index("meshshrungi")]
    dup = items[ids.index("gudmar")]
    assert keep["botanical_name"] == dup["botanical_name"]

    def add(field, values):
        have = keep.setdefault(field, [])
        low = {v.lower() for v in have}
        for v in values:
            if v.lower() not in low:
                have.append(v)
                low.add(v.lower())

    add("paryaya", [p for p in dup.get("paryaya", []) if p not in ("Meshashringi", "Ajashringi")])  # same names as Meshashrungi / Ajasringi
    add("amayika_prayoga", [p[:1].upper() + p[1:] for p in dup.get("amayika_prayoga", [])])
    if dup.get("matra") and keep.get("matra") == ["Leaf churna 3–6 g"]:
        keep["matra"] = dup["matra"]  # same leaf dose, plus the root doses
    keep["source"] = keep["source"] + " — merged with the duplicate supplementary card “Gudmar” (data/plants/gudmar.json) on 11 Dec 2026."
    items.pop(ids.index("gudmar"))
    with open(PATH, "w", encoding="utf-8") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    print("merged gudmar into meshshrungi")
else:
    print("already merged")
