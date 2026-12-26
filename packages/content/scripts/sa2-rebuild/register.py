#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registers a chapter's note and set, links them into its curriculum node, and prints what changed.

Idempotent: an existing entry keeps its order and only its counts and title are refreshed.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATA = ROOT / "packages/content/data"
REG = DATA / "registry.json"
CURR = DATA / "curriculum/curriculum.ncism.bams.y2.json"


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, d):
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def register(nid):
    head = load(HERE / "parts" / nid / "00-head.json")
    reg = load(REG)
    by_id = {e["content_id"]: e for e in reg["entries"]}
    set_doc = load(DATA / "assessments" / f"{head['set_id']}.json")
    node_id = head["node_id"]
    changed = []

    e = by_id.get(head["set_id"])
    if e is None:
        order = max(x["order"] for x in reg["entries"] if x["kind"] == "assessment" and "AyUG-SA2" in x.get("subject_ids", [])) + 1
        e = {
            "content_id": head["set_id"],
            "kind": "assessment",
            "path": f"assessments/{head['set_id']}.json",
            "title_hi": set_doc["title_hi"],
            "subject_ids": ["AyUG-SA2"],
            "question_count": len(set_doc["questions"]),
            "order": order,
        }
        reg["entries"].append(e)
        changed.append(f"registry + {head['set_id']}")
    else:
        if e.get("question_count") != len(set_doc["questions"]):
            e["question_count"] = len(set_doc["questions"])
            changed.append("registry count")
        e["title_hi"] = set_doc["title_hi"]
    if head["note_id"] not in by_id:
        raise SystemExit(f"note {head['note_id']} missing from the registry; add it before registering")

    curr = load(CURR)
    for subj in curr["subjects"]:
        if subj["subject_id"] != "AyUG-SA2":
            continue
        stack = list(subj["nodes"])
        found = False
        while stack:
            n = stack.pop()
            if n.get("node_id") == node_id:
                found = True
                ids = n.setdefault("content_ids", [])
                for cid in (head["note_id"], head["set_id"]):
                    if cid not in ids:
                        ids.insert(0 if cid == head["note_id"] else 1, cid)
                        changed.append(f"{node_id} + {cid}")
                break
            stack.extend(n.get("children", []))
        if not found:
            raise SystemExit(f"node {node_id} not found")
    save(REG, reg)
    save(CURR, curr)
    print(f"{nid}: " + (", ".join(changed) if changed else "already registered"))


if __name__ == "__main__":
    for nid in sys.argv[1:]:
        register(nid)
