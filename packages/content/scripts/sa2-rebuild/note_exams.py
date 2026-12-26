#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Refreshes src/generated/note-exams.json for the given chapters from their linked sets.

The house generator needs the monorepo install; this reproduces its arithmetic exactly
(mcq = set questions, written = every written question, mcqBlocks = 0 once migrated).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATA = ROOT / "packages/content/data"
OUT = ROOT / "packages/content/src/generated/note-exams.json"


def refresh(nid):
    head = json.loads((HERE / "parts" / nid / "00-head.json").read_text(encoding="utf-8"))
    s = json.loads((DATA / "assessments" / f"{head['set_id']}.json").read_text(encoding="utf-8"))
    data = json.loads(OUT.read_text(encoding="utf-8"))
    data[head["note_id"]] = {
        "written": sum(len(b["questions"]) for b in s.get("written", [])),
        "mcq": len(s.get("questions", [])),
        "mcqBlocks": 0,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"{nid}: note-exams {data[head['note_id']]}")


if __name__ == "__main__":
    for nid in sys.argv[1:]:
        refresh(nid)
