#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent audit of the SA2 notes: re-reads each note's SHLOKA boxes and checks every quoted
verse line against the saved samhita text, then reports the per-chapter state.

This does not trust build.py: it parses the committed note JSON the way the app does.
    python3 packages/content/scripts/sa2-rebuild/check.py            # all rebuilt notes
    python3 packages/content/scripts/sa2-rebuild/check.py su13 su14
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATA = ROOT / "packages/content/data"
IMG = ROOT / "apps/web/public/notes/img"


def norm(s):
    return re.sub(r"\s+", "", s)


def corpus_index():
    idx = {}
    for text_dir in (DATA / "samhita").iterdir():
        if not text_dir.is_dir():
            continue
        for f in text_dir.glob("*.json"):
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            for v in d.get("verses", []):
                idx[v["verse_id"]] = (d["content_id"], v)
    return idx


def audit(nid, idx):
    head = json.loads((HERE / "parts" / nid / "00-head.json").read_text(encoding="utf-8"))
    note = json.loads((DATA / "notes" / f"{head['note_id']}.json").read_text(encoding="utf-8"))
    body = note["body_md"]
    src = json.loads((DATA / "samhita" / head["source"].split(".")[0] / f"{head['source']}.json").read_text(encoding="utf-8"))
    verses = {v["verse_id"]: v for v in src["verses"]}
    out = {"nid": nid, "words": len(body.split()), "shlokas": 0, "bad_lines": [], "no_pada": [], "no_anvaya": [],
           "figures": [], "sections": len(re.findall(r"^## ", body, re.M)), "badges": 0, "last": body.strip().splitlines()[-1][:40]}
    for m in re.finditer(r"> \[!SHLOKA\] ([^\n]+?) · [^\n]*\n((?:> [^\n]*\n)+)", body):
        out["shlokas"] += 1
        ref, block = m.group(1), m.group(2)
        for ln in block.splitlines():
            t = ln[2:].strip()
            if not t or t.startswith("**") or t.startswith("*"):
                continue
            key = norm(t)
            if not any(key in norm(v["sanskrit"]) for v in verses.values()):
                out["bad_lines"].append(f"{ref}: {t[:30]}")
        if "**पदच्छेद:**" not in block:
            out["no_pada"].append(ref)
        if "**अन्वय:**" not in block:
            out["no_anvaya"].append(ref)
    out["figures"] = re.findall(r"!\[[^\]]*\]\(/notes/img/([^)]+)\)", body)
    out["badges"] = len(re.findall(r"^## .+ · (Must know|Good to know)$", body, re.M))
    return out


def main(argv):
    idx = corpus_index()
    nids = argv or sorted(p.name for p in (HERE / "parts").iterdir() if p.is_dir())
    bad = 0
    print(f"{'topic':6s} {'words':>6s} {'shl':>4s} {'sec':>4s} {'badge':>5s} {'fig':>3s}  state")
    for nid in nids:
        a = audit(nid, idx)
        ok = not a["bad_lines"] and not a["no_pada"] and a["figures"] and a["badges"] == a["sections"] and a["last"].startswith("> **Practice:**")
        bad += 0 if ok else 1
        print(f"{nid:6s} {a['words']:6d} {a['shlokas']:4d} {a['sections']:4d} {a['badges']:5d} {len(a['figures']):3d}  {'OK' if ok else 'CHECK'}")
        if a["bad_lines"]:
            print("   unwitnessed:", "; ".join(a["bad_lines"][:3]))
        if a["no_pada"]:
            print("   no pada:", ", ".join(a["no_pada"][:3]))
        if a["no_anvaya"]:
            print("   no anvaya:", ", ".join(a["no_anvaya"][:3]))
        if not a["figures"]:
            print("   no figure")
        if a["badges"] != a["sections"]:
            print(f"   {a['sections'] - a['badges']} heading(s) without a badge")
        for f in a["figures"]:
            for ext in (".svg", ".png"):
                if not (IMG / (f[:-4] + ext)).exists():
                    print(f"   missing file {f[:-4]}{ext}")
    print(f"\n{bad} of {len(nids)} need attention")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
