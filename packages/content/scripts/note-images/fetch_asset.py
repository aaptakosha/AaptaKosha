#!/usr/bin/env python3
"""Fetch the licensed base art a figure needs, one declared asset at a time.

Each chapter keeps its own directory under packages/content/assets/figures/<chapter>/<group>/
holding the image files and a SOURCES.json that records, per asset: the page it came from,
the direct file URL, the licence and its URL, the attribution string the licensor asks for,
what we changed, and when we took it.

SOURCES.json is both the record and the manifest: this script reads it and downloads only
the files that are missing. Nothing is crawled and no library is vendored.

    python3 packages/content/scripts/note-images/fetch_asset.py rs17      # one chapter
    python3 packages/content/scripts/note-images/fetch_asset.py --check   # report only
"""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
ASSETS = ROOT / "packages/content/assets/figures"


def manifests(chapter=None):
    pats = [chapter] if chapter else [p.name for p in sorted(ASSETS.iterdir()) if p.is_dir()]
    for name in pats:
        for src in sorted((ASSETS / name).glob("*/SOURCES.json")):
            yield src, json.loads(src.read_text(encoding="utf-8"))


def main(argv):
    check = "--check" in argv
    chapter = next((a for a in argv if not a.startswith("-")), None)
    todo = 0
    for src, doc in manifests(chapter):
        for asset in doc.get("assets", []):
            dest = src.parent / asset["file"]
            if dest.exists():
                print(f"have  {dest.relative_to(ROOT)}  {dest.stat().st_size} bytes")
                continue
            todo += 1
            if check:
                print(f"miss  {dest.relative_to(ROOT)}  <- {asset['url']}")
                continue
            print(f"get   {asset['url']}")
            req = urllib.request.Request(asset["url"], headers={"User-Agent": "AaptaKosha-content/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                blob = r.read()
            if len(blob) < 2000:
                raise SystemExit(f"refusing tiny download for {asset['url']}")
            dest.write_bytes(blob)
            print(f"      saved {dest.relative_to(ROOT)}  {len(blob)} bytes  licence {asset['licence']}")
    print(f"{todo} asset(s) {'missing' if check else 'fetched'}")


if __name__ == "__main__":
    main(sys.argv[1:])
