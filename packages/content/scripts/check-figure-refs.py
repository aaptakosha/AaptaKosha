# -*- coding: utf-8 -*-
"""Figure reference gate for the landing branch.

Fails (exit 1) if any figure reference in the content data does not resolve to a file,
or if any plate in apps/web/public/notes/img is referenced by nothing. A .svg counts as
referenced when its .png twin is, and vice versa, because the site serves one and the
source tree keeps both."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))          # packages/content/scripts
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, '../../..'))
DATA = os.path.join(ROOT, 'packages/content/data')
IMG = os.path.join(ROOT, 'apps/web/public/notes/img')
pat = re.compile(r'/notes/img/([A-Za-z0-9._\-]+)')

refs = {}
for dirpath, _, files in os.walk(DATA):
    for f in files:
        if not f.endswith('.json'):
            continue
        p = os.path.join(dirpath, f)
        try:
            txt = open(p, encoding='utf-8').read()
        except UnicodeDecodeError:
            continue
        for m in pat.finditer(txt):
            refs.setdefault(m.group(1), set()).add(os.path.relpath(p, ROOT))

on_disk = set(os.listdir(IMG)) if os.path.isdir(IMG) else set()

def twin(n):
    base, ext = os.path.splitext(n)
    if ext.lower() in ('.jpg', '.jpeg'):
        # a raster plate is its own file: it has no svg/png twin, and the site
        # serves the jpg directly (see IMAGE_LINE_RE in packages/core/src/markdown.ts)
        return {n}
    return {base + '.png', base + '.svg'}

missing = sorted(n for n in refs if n not in on_disk)
referenced = set()
for n in refs:
    referenced |= twin(n) & on_disk
orphans = sorted(n for n in on_disk if n not in referenced)

print('references %d, distinct plates %d, files on disk %d' % (sum(len(v) for v in refs.values()), len(refs), len(on_disk)))
print('MISSING (referenced, no file): %d' % len(missing))
for n in missing[:25]:
    print('   -', n, '<-', sorted(refs[n])[:2])
print('ORPHANS (file present, nothing references it): %d' % len(orphans))
for n in orphans[:40]:
    print('   +', n)
sys.exit(1 if (missing or orphans) else 0)
