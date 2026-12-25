# -*- coding: utf-8 -*-
"""Reconcile registry.json after a content merge: union of both sides by content_id,
keep only entries whose file exists in the merged tree, and report every drop and
every data file that has no entry. There is no generator for registry.json, so this
is the step that replaces 'regenerate' for it."""
import json, subprocess, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))          # packages/content/scripts
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, '../../..'))
DATA = os.path.join(REPO, 'packages/content/data')
BASE = 'origin/main'
Y1 = 'origin/content/y1-full-updation'

def git_reg(rev):
    out = subprocess.run(['git', '-C', REPO, 'show', f'{rev}:packages/content/data/registry.json'],
                         capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f'cannot read registry from {rev}: {out.stderr.strip()[:200]}')
    return json.loads(out.stdout)

main = git_reg(BASE); y1 = git_reg(Y1)
cur = json.load(open(os.path.join(DATA, 'registry.json'), encoding='utf-8'))

y1_by = {e['content_id']: e for e in y1['entries']}
main_by = {e['content_id']: e for e in main['entries']}

merged = {}
dropped = []
for cid, e in main_by.items():
    e2 = y1_by.get(cid, e)          # y1 is the newer manifest for the subjects it carries
    merged[cid] = e2
for cid, e in y1_by.items():
    merged.setdefault(cid, e)
# entries that arrived with a merged branch (a set the branch added) must survive the reconcile
for e in cur.get('entries', []):
    merged.setdefault(e['content_id'], e)

keep, missing = {}, []
for cid, e in merged.items():
    if os.path.exists(os.path.join(DATA, e['path'])):
        keep[cid] = e
    else:
        missing.append((cid, e['path']))

# data files with no registry entry
have = {e['path'] for e in keep.values()}
orphans = []
for sub in ('notes', 'assessments', 'samhita', 'curriculum', 'dravya', 'flashcards', 'modules', 'daily'):
    d = os.path.join(DATA, sub)
    if not os.path.isdir(d):
        continue
    for dirpath, _, files in os.walk(d):
        for f in files:
            if not f.endswith('.json'):
                continue
            p = os.path.relpath(os.path.join(dirpath, f), DATA)
            if p not in have:
                orphans.append(p)

order = {'samhita_chapter': 0, 'curriculum_chapter': 1, 'study_note': 2, 'study_module': 3,
         'assessment': 4, 'dravya_set': 5, 'flashcard_deck': 6}
entries = sorted(keep.values(), key=lambda e: (order.get(e['kind'], 9), e.get('order', 0), e['content_id']))
out = dict(cur)
out['entries'] = entries
target = os.path.join(DATA, 'registry.json')
payload = json.dumps(out, ensure_ascii=False, indent=1)
# Refuse to write something the next reader cannot parse (conflict markers, truncation).
try:
    parsed = json.loads(payload)
    assert len(parsed.get('entries', [])) == len(entries)
except Exception as exc:                                  # noqa: BLE001
    sys.exit('refusing to write registry.json: it would not parse back (%s)' % exc)
open(target, 'w', encoding='utf-8').write(payload)

print('entries: main %d, y1 %d, union %d, kept %d' % (len(main_by), len(y1_by), len(merged), len(entries)))
print('dropped (file absent): %d' % len(missing))
for cid, p in missing[:20]:
    print('   -', cid, p)
print('data files with no entry: %d' % len(orphans))
for p in orphans[:20]:
    print('   +', p)
sys.exit(1 if orphans else 0)
