#!/usr/bin/env python3
"""Read-only audit: every MCQ item must carry a reference or an explanation.

Author's rule (25 Dec 2026): "no MCQ answer without a reference or an explanation
... one is enough." An item with neither is not finished.

Classification per item:
  explained - explanation_hi says why the key is right (>= 40 chars)
  cited     - a shorter explanation_hi still names a source (text abbreviation,
              verse number, or a `refs` entry), so it carries a reference
  neither   - no usable explanation and no citation: a defect

Usage: python3 scripts/mcq-ref-audit.py [files...]   (default: every rs.* set)
"""
import glob
import json
import os
import re
import sys

CITE_RE = re.compile(r"(च\.|सु\.|अ\.हृ\.|अष्टाङ्ग|शा\.|सू\.|वि\.|नि\.|॥|चरक|सुश्रुत|वाग्भट)")


def classify(q):
    text = (q.get("explanation_hi") or "").strip()
    refs = [r for r in (q.get("refs") or []) if r]
    if len(text) >= 40:
        return "explained"
    if refs or CITE_RE.search(text):
        return "cited"
    return "neither"


def audit(path):
    doc = json.load(open(path, encoding="utf-8"))
    counts = {"explained": 0, "cited": 0, "neither": 0}
    bad = []
    for q in doc.get("questions", []):
        kind = classify(q)
        counts[kind] += 1
        if kind == "neither":
            bad.append(q.get("question_id", "?"))
    return counts, bad


def main(argv):
    paths = argv[1:] or sorted(
        glob.glob(os.path.join("data", "assessments", "rs.*.json"))
    )
    total = {"explained": 0, "cited": 0, "neither": 0}
    failures = []
    for path in paths:
        counts, bad = audit(path)
        for k in total:
            total[k] += counts[k]
        print(
            "%-58s explained=%3d cited=%3d neither=%d"
            % (os.path.basename(path), counts["explained"], counts["cited"], counts["neither"])
        )
        failures.extend(bad)
    print(
        "\nTOTAL files=%d explained=%d cited=%d neither=%d"
        % (len(paths), total["explained"], total["cited"], total["neither"])
    )
    if failures:
        print("items with neither a reference nor an explanation:")
        for qid in failures:
            print("  " + qid)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
