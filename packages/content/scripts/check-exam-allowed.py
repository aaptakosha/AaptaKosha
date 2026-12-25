#!/usr/bin/env python3
"""Check every written question against the NCISM Table 6 F grid on its topic nodes.

A node's `exam_allowed` {mcq, saq, laq} comes from Table 6 F of the subject's syllabus.
A set is linked to topics through `content_refs` then `content_ids`. A written question is
reported only when EVERY topic the set is linked to marks that type No, so a set that spans
several topics is judged by whether any of them allows the type.

    python3 scripts/check-exam-allowed.py          # report violations, exit 1 if any
    python3 scripts/check-exam-allowed.py --list   # also print every set's resolved topics
"""
import collections
import glob
import json
import os
import sys

DATA = os.path.join(os.path.dirname(__file__), "..", "data")


def load_curriculum():
    grid, links = {}, collections.defaultdict(list)
    for path in sorted(glob.glob(os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y*.json"))):
        doc = json.load(open(path))
        for subject in doc["subjects"]:
            stack = list(subject["nodes"])
            while stack:
                node = stack.pop()
                stack.extend(node.get("children") or [])
                if "exam_allowed" in node:
                    grid[node["node_id"]] = node["exam_allowed"]
                for ref in node.get("content_refs") or []:
                    links[ref["id"]].append(node["node_id"])
                for cid in node.get("content_ids") or []:
                    links[cid].append(node["node_id"])
    return grid, links


def main():
    grid, links = load_curriculum()
    verbose = "--list" in sys.argv
    violations, unchecked = [], 0
    for path in sorted(glob.glob(os.path.join(DATA, "assessments", "*.json"))):
        doc = json.load(open(path))
        if doc.get("kind") != "assessment":
            continue
        nodes = [n for n in links.get(doc["content_id"], []) if n in grid]
        written = [q for b in doc.get("written") or [] for q in b.get("questions") or []]
        if not nodes:
            unchecked += sum(1 for q in written if q.get("kind") in ("saq", "laq"))
            continue
        if verbose:
            print(f"{doc['content_id']}: {', '.join(nodes)}")
        for q in written:
            kind = q.get("kind")
            if kind not in ("saq", "laq"):
                continue
            if not any(grid[n][kind] for n in nodes):
                violations.append((doc["subject_id"], doc["content_id"], q["question_id"], kind, nodes))
    for subj, set_id, qid, kind, nodes in violations:
        print(f"{subj}  {set_id}  {qid}  {kind} not allowed on {', '.join(nodes)}")
    print(f"\n{len(violations)} violations; {unchecked} written questions on sets with no flagged topic")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
