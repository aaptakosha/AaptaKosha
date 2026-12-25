#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write section references as words: § / §§ → "section" / "sections".

Runs over the content JSON so that text authored after a section-sign branch (written
questions, explanations) gets the same treatment as the text those branches converted.
Prints the count and exits non-zero if any sign is left."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

def convert(s):
    s = re.sub(r'§§\s*(\d)', r'sections \1', s)
    s = re.sub(r'§\s*(\d)', r'section \1', s)
    return s.replace('§', 'section')

total = 0
for dirpath, _, files in os.walk(DATA):
    for f in files:
        if not f.endswith('.json'):
            continue
        p = os.path.join(dirpath, f)
        t = open(p, encoding='utf-8').read()
        if '§' not in t:
            continue
        n = t.count('§')
        open(p, 'w', encoding='utf-8').write(convert(t))
        total += n
print('converted %d occurrences' % total)
left = 0
for dirpath, _, files in os.walk(DATA):
    for f in files:
        if f.endswith('.json'):
            left += open(os.path.join(dirpath, f), encoding='utf-8').read().count('§')
print('signs left: %d' % left)
sys.exit(1 if left else 0)
