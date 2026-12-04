#!/usr/bin/env python3
"""Merge AaptaKosha editorial Hindi anuvad + study notes into Madhava Nidana chapters.

Usage: python3 2026-12-madhava-anuvad.py <chapter_no> <data.json>
data.json: {"<label>": {"a": "<anuvad_hi>", "n": "<note or null>", "doubt": bool}}
Every verse must be covered; completeness becomes "full" only then.
"""
import json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ch = int(sys.argv[1])
cid = f"madhava.nidana.{ch:02d}"
path = ROOT / "data/samhita/madhava-nidana" / f"{cid}.json"
reg_path = ROOT / "data/registry.json"
data = json.loads(pathlib.Path(sys.argv[2]).read_text())

doc = json.loads(path.read_text())
labels = [v["label"] for v in doc["verses"]]
missing = [l for l in labels if l not in data]
extra = [l for l in data if l not in labels]
if missing or extra:
    sys.exit(f"{cid}: missing {missing} extra {extra}")

notes = 0
for v in doc["verses"]:
    d = data[v["label"]]
    v["anuvad_hi"] = d["a"].strip()
    tika = [t for t in v.get("tika", []) if t.get("commentary_id") != "aaptakosha-note"]
    if d.get("n"):
        tika.append({"commentary_id": "aaptakosha-note", "label_hi": "अध्ययन-टिप्पणी",
                     "author": "AaptaKosha editorial", "text_hi": d["n"].strip()})
        notes += 1
    if tika:
        v["tika"] = tika
    else:
        v.pop("tika", None)
    if d.get("doubt"):
        flags = set(v.get("quality_flags", []))
        flags.add("reading_doubtful_see_review")
        v["quality_flags"] = sorted(flags)
    # keep key order: put anuvad/tika after sanskrit
    order = ["verse_id", "legacy_id", "label", "kind", "section_hi", "sanskrit", "anuvad_hi", "vyakhya_hi",
             "vyakhya_en", "tika", "tika_block_ids", "recitation", "source_locator", "verification_status", "quality_flags"]
    items = {k: v[k] for k in order if k in v}
    v.clear(); v.update(items)

full = all(v.get("anuvad_hi") and v.get("sanskrit") for v in doc["verses"])
doc["completeness"] = "full" if full else "partial"
old = "प्रति-श्लोक हिन्दी अनुवाद अभी नहीं जोड़ा गया है।"
new = ("प्रति-श्लोक हिन्दी अनुवाद और चुनिन्दा श्लोकों की \"अध्ययन-टिप्पणी\" AaptaKosha editorial हैं "
       "(AI-सहायता से मूल संस्कृत से लिखे गए) — विशेषज्ञ समीक्षा शेष। संदिग्ध पाठ वाले श्लोकों में मानक अर्थ लिया गया है और उन्हें समीक्षा हेतु चिह्नित किया गया है।")
doc["editorial_notes"] = [n.replace(old, new) for n in doc["editorial_notes"]]
if not any(new in n for n in doc["editorial_notes"]):
    sys.exit(f"{cid}: source note text not found")
path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")

reg = json.loads(reg_path.read_text())
for e in reg["entries"] if isinstance(reg, dict) and "entries" in reg else reg:
    if e.get("content_id") == cid:
        e["completeness"] = doc["completeness"]
reg_path.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"{cid}: {len(labels)} verses, {notes} notes, completeness={doc['completeness']}")
