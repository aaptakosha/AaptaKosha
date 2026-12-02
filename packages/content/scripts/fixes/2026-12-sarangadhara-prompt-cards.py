#!/usr/bin/env python3
"""One-off fix (Dec 2026): 19 Sarangadhara Madhyama "flashcards" had the type
label ("short_answer" / "source_criticism") as the front and the question as
the back. They are unanswered study prompts (migrate_legacy.py mis-read 2-item
[type, question] lists). Move them back to their chapter's study_prompts,
exactly as the fixed migration produces them. Idempotent.
"""
import json, os, re

D = os.path.join(os.path.dirname(__file__), "..", "..", "data")
deck_path = os.path.join(D, "flashcards", "deck.sarangadhara.madhyama.json")
deck = json.load(open(deck_path, encoding="utf-8"))
moved = {}
keep = []
for c in deck["cards"]:
    if re.fullmatch(r"[a-z_]+", c["front"]):
        moved.setdefault(c["source_ref"], []).append({"type": c["front"], "prompt_hi": c["back"]})
    else:
        keep.append(c)
deck["cards"] = keep
for ref, prompts in moved.items():
    chap_path = os.path.join(D, "samhita", "sarangadhara", f"{ref}.json")
    chap = json.load(open(chap_path, encoding="utf-8"))
    existing = chap.get("study_prompts") or []
    have = {p["prompt_hi"] for p in existing}
    chap["study_prompts"] = existing + [p for p in prompts if p["prompt_hi"] not in have]
    json.dump(chap, open(chap_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(chap_path, "a", encoding="utf-8").write("\n")
json.dump(deck, open(deck_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(deck_path, "a", encoding="utf-8").write("\n")
print("moved", sum(len(v) for v in moved.values()), "prompts back to", sorted(moved))
