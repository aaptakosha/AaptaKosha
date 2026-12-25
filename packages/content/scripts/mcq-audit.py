#!/usr/bin/env python3
"""Audit MCQ sets for answer give-aways (audit tool, Dec 2026).

Two defects the Dec 2026 audit measured by hand, plus two cue classes found in the
same pass:

  1. LONGEST   the correct option is the single strictly longest option.
  2. POSITION  the correct answer clusters in one option position.
  3. GLOSS     only the correct option (or only the distractors) carries a
               parenthetical gloss / English translation, so the gloss marks the key.
  4. CUE       only the distractors (or only the key) carry an absolute cue word
               (केवल / only / सभी / कोई नहीं …), so the cue marks the key.

Read-only. Prints a table per file and a corpus total; exits 1 if --check and any
written set breaks the repo gates (longest > 40% or one position > 50%).

Usage:
  python3 scripts/mcq-audit.py [data/assessments/rs.*.json ...] [--check] [--quiet]
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "data", "assessments")

CUE_WORDS = ("केवल", "मात्र", "सभी", "कोई नहीं", "only", "always", "never", "all of")

# A cue word must stand as a word. Plain substring matching made "मात्र" fire inside
# "मात्रा" (quantity), which inflated the cue class across the corpus.
_DEVA = "\u0900-\u097F"
CUE_RE = re.compile(
    "|".join(
        r"(?<![%s\w])%s(?![%s\w])" % (_DEVA, re.escape(w), _DEVA)
        for w in sorted(CUE_WORDS, key=len, reverse=True)
    )
)
GLOSS_RE = re.compile(r"[(\[]|[A-Za-z]{3,}")


def nchars(s: str) -> int:
    return len(s.strip())


def analyse(doc):
    qs = doc.get("questions", [])
    pos = collections.Counter()
    longest, gloss, cue = [], [], []
    for q in qs:
        opts = q["options"]
        key = set(q["correct_option_ids"])
        ids = [o["option_id"] for o in opts]
        for c in key:
            pos[ids.index(c)] += 1
        lens = [nchars(o["text_hi"]) for o in opts]
        top = max(lens)
        top_ids = [o["option_id"] for o, l in zip(opts, lens) if l == top]
        if len(top_ids) == 1 and top_ids[0] in key:
            longest.append(q["question_id"])
        g = [bool(GLOSS_RE.search(o["text_hi"])) for o in opts]
        gk = [gi for gi, o in zip(g, opts) if o["option_id"] in key]
        gd = [gi for gi, o in zip(g, opts) if o["option_id"] not in key]
        if gk and all(gk) and gd and not any(gd):
            gloss.append(q["question_id"])
        if gd and any(gd) and gk and not any(gk):
            gloss.append(q["question_id"])
        cu = [bool(CUE_RE.search(o["text_hi"].lower())) for o in opts]
        ck = [ci for ci, o in zip(cu, opts) if o["option_id"] in key]
        cd = [ci for ci, o in zip(cu, opts) if o["option_id"] not in key]
        if cd and all(cd) and ck and not any(ck):
            cue.append(q["question_id"])
        if ck and any(ck) and cd and not any(cd):
            cue.append(q["question_id"])
    return {
        "n": len(qs),
        "pos": dict(sorted(pos.items())),
        "top_share": (max(pos.values()) / len(qs)) if qs else 0,
        "longest": longest,
        "gloss": sorted(set(gloss)),
        "cue": sorted(set(cue)),
        "pyq": bool(doc.get("paper")) or doc.get("mode") == "pyq",
    }


def main(argv):
    check = "--check" in argv
    quiet = "--quiet" in argv
    paths = [a for a in argv[1:] if not a.startswith("--")] or sorted(glob.glob(os.path.join(ROOT, "*.json")))
    bad = []
    tot = collections.Counter()
    for p in paths:
        doc = json.load(open(p, encoding="utf-8"))
        a = analyse(doc)
        tot["n"] += a["n"]
        tot["longest"] += len(a["longest"])
        tot["gloss"] += len(a["gloss"])
        tot["cue"] += len(a["cue"])
        flag = ""
        if not a["pyq"] and a["n"] >= 5 and len(a["longest"]) > 0.4 * a["n"]:
            flag += " LONGEST>40%"
            bad.append(os.path.basename(p))
        if not a["pyq"] and a["n"] >= 8 and a["top_share"] > 0.5:
            flag += " POSITION>50%"
            bad.append(os.path.basename(p))
        if not quiet or flag:
            print(
                f"{os.path.basename(p):55s} n={a['n']:3d} pos={a['pos']} "
                f"longest={len(a['longest']):2d} gloss={len(a['gloss']):2d} cue={len(a['cue']):2d}{flag}"
            )
        if (a["longest"] or a["gloss"] or a["cue"]) and not quiet:
            for qid in a["longest"]:
                print(f"    longest  {qid}")
            for qid in a["gloss"]:
                print(f"    gloss    {qid}")
            for qid in a["cue"]:
                print(f"    cue      {qid}")
    print(f"\nTOTAL files={len(paths)} questions={tot['n']} longest={tot['longest']} gloss={tot['gloss']} cue={tot['cue']}")
    if check and bad:
        print("gates broken:", ", ".join(sorted(set(bad))))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
