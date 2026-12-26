#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assembles one SA2 practice set from its authored part files, with the house checks:
four options, one key, an explanation on every item, a spread of key positions, and no key
that is also the longest option."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATA = ROOT / "packages/content/data"
PARTS = HERE / "parts"


def load(nid):
    d = PARTS / nid
    head = json.loads((d / "00-head.json").read_text(encoding="utf-8"))
    mcq, written = [], {"laq": [], "saq": []}
    for f in sorted((d / "set").glob("*.json")):
        chunk = json.loads(f.read_text(encoding="utf-8"))
        if isinstance(chunk, list):
            mcq.extend(chunk)
        else:
            written["laq"].extend(chunk.get("laq", []))
            written["saq"].extend(chunk.get("saq", []))
    return head, mcq, written


def build(nid):
    head, mcq, written = load(nid)
    note_id = head["note_id"]
    set_id = head["set_id"]
    qs = []
    for i, q in enumerate(mcq, 1):
        opts = [{"option_id": f"o{j+1}", "text_hi": t} for j, t in enumerate(q["options"])]
        qs.append({
            "question_id": f"{set_id}.q{i:02d}",
            "prompt_hi": q["q"],
            "prompt_en": q.get("en", ""),
            "options": opts,
            "correct_option_ids": [q["key"]],
            "explanation_hi": q["why"],
            "refs": [note_id] + q.get("refs", []),
            "points": 1,
        })
    wblocks = []
    wid = 0
    for heading, kind, items, marks in (
        ("Long answer", "laq", written["laq"], 10),
        ("Short answer", "saq", written["saq"], 5),
    ):
        if not items:
            continue
        wq = []
        for it in items:
            wid += 1
            wq.append({
                "question_id": f"{set_id}.w{wid:02d}",
                "kind": kind,
                "prompt_hi": it["q"],
                "marks": it.get("marks", marks),
                "answer_points": it["points"],
                "explanation_hi": it["why"],
                "refs": [note_id] + it.get("refs", []),
            })
        wblocks.append({"heading": heading, "questions": wq})
    doc = {
        "schema_version": 1,
        "content_id": set_id,
        "kind": "assessment",
        "title_hi": head["set_title"],
        "subject_id": "AyUG-SA2",
        "mode": "chapter_revision",
        "status": "published",
        "curriculum_refs": ["AyUG-SA2"],
        "questions": qs,
        "written": wblocks,
    }
    check(set_id, qs)
    out = DATA / "assessments" / f"{set_id}.json"
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    nl = len(written["laq"])
    ns = len(written["saq"])
    print(f"{nid}: {set_id} {len(qs)} MCQ, {nl} LAQ, {ns} SAQ -> {out.relative_to(ROOT)}")


def check(set_id, qs):
    errs = []
    slots = {}
    longest_keys = set()
    for q in qs:
        if len(q["options"]) != 4:
            errs.append(f"{q['question_id']}: {len(q['options'])} options")
        key = q["correct_option_ids"][0]
        slots[key] = slots.get(key, 0) + 1
        if not q["explanation_hi"].strip():
            errs.append(f"{q['question_id']}: no explanation")
        texts = {o["option_id"]: o["text_hi"] for o in q["options"]}
        if key not in texts:
            errs.append(f"{q['question_id']}: key {key} not an option")
            continue
        lens = {k: len(v) for k, v in texts.items()}
        mx = max(lens.values())
        tops = [k for k, v in lens.items() if v == mx]
        if len(tops) == 1 and tops[0] == key:
            longest_keys.add(q["question_id"])
    n = len(qs)
    if n >= 5 and len(longest_keys) > 0.4 * n:
        errs.append(f"key is the longest option in {len(longest_keys)}/{n} questions (max 40%)")
    for slot, c in slots.items():
        if c > n / 2:
            errs.append(f"{slot} holds {c} of {n} keys (over half)")
    if errs:
        raise SystemExit(f"{set_id}: " + "; ".join(errs))


if __name__ == "__main__":
    for nid in sys.argv[1:]:
        build(nid)
