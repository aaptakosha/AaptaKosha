#!/usr/bin/env python3
"""Resync registry question_count from the assessment files, and strip QA markers from titles.

reconcile-registry.py rebuilds the union of entries but does not carry these two
idempotent steps, so run this after it:

  * question_count := len(file["questions"]) for every assessment entry;
  * remove the internal "; draft" QA marker from registry titles.

Prints what changed. Exits non-zero if an assessment entry has no readable file.
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
REG = os.path.join(ROOT, "registry.json")


def clean_title(t):
    return t.replace("; draft)", " )").replace("; draft", "").replace(" )", ")").strip()


def main():
    reg = json.load(open(REG, encoding="utf-8"))
    counts = titles = missing = 0
    for e in reg["entries"]:
        path = e.get("path") or ""
        if path.startswith("assessments/"):
            f = os.path.join(ROOT, path)
            if not os.path.exists(f):
                print("missing file for %s: %s" % (e.get("content_id"), path), file=sys.stderr)
                missing += 1
                continue
            doc = json.load(open(f, encoding="utf-8"))
            n = len(doc.get("questions") or [])
            if e.get("question_count") != n:
                e["question_count"] = n
                counts += 1
        # both title fields can carry the marker: notes and samhita entries use
        # title_hi, assessment entries use title
        for field in ("title_hi", "title"):
            t = e.get(field) or ""
            t2 = clean_title(t)
            if t2 != t:
                e[field] = t2
                titles += 1
    json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("question_count updated: %d\ntitles cleaned: %d\nmissing files: %d" % (counts, titles, missing))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
