#!/usr/bin/env python3
"""Rebalance MCQ answer positions in data/assessments/*.json.

The migrated question bank had the correct answer in position 1 for 272 of
295 questions. This script reorders each question's options so that, within
an assessment, the correct answer lands evenly across positions, then
relabels option ids by position (keeping the file's own id scheme: a-d or
o1-o4) and rewrites correct_option_ids to match. Option *texts* are never
changed. Deterministic: seeded by content_id, so re-running is a no-op for
an already balanced file only if you pass --check.

Usage: python3 scripts/rebalance_answers.py [--check]
"""
import glob, json, random, sys, collections, os

ROOT = os.path.join(os.path.dirname(__file__), "..", "data", "assessments")


def positions(doc):
    c = collections.Counter()
    for q in doc["questions"]:
        ids = [o["option_id"] for o in q["options"]]
        for a in q["correct_option_ids"]:
            c[ids.index(a)] += 1
    return c


def imbalanced(doc):
    c = positions(doc)
    n = len(doc["questions"])
    return n >= 4 and max(c.values()) > 0.5 * n


def rebalance(doc):
    rnd = random.Random("rebalance:" + doc["content_id"])
    qs = doc["questions"]
    targets = []
    while len(targets) < len(qs):
        block = [0, 1, 2, 3]
        rnd.shuffle(block)
        targets += block
    for q, target in zip(qs, targets):
        opts = q["options"]
        if len(q["correct_option_ids"]) != 1 or len(opts) < 2:
            continue
        scheme = [o["option_id"] for o in opts]
        correct = next(o for o in opts if o["option_id"] == q["correct_option_ids"][0])
        others = [o for o in opts if o is not correct]
        rnd.shuffle(others)
        t = min(target, len(opts) - 1)
        new = others[:t] + [correct] + others[t:]
        relabeled = [dict(o, option_id=scheme[i]) for i, o in enumerate(new)]
        q["options"] = relabeled
        q["correct_option_ids"] = [scheme[t]]
    return doc


def main():
    check = "--check" in sys.argv
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, "*.json"))):
        doc = json.load(open(f, encoding="utf-8"))
        if not imbalanced(doc):
            continue
        if check:
            bad.append(os.path.basename(f))
            continue
        rebalance(doc)
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print(os.path.basename(f), dict(sorted(positions(doc).items())))
    if bad:
        print("imbalanced:", ", ".join(bad))
        sys.exit(1)


if __name__ == "__main__":
    main()
