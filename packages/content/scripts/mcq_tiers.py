#!/usr/bin/env python3
"""Shared machinery for the two-tier MCQ pass (UG cleaned + AIAPGET set).

Per-chapter fix scripts hold only data and call these helpers. Used by
scripts/fixes/2026-12-25-mcq-two-tier-rs*.py.

  load_witness()            normalized Sanskrit of the saved witnesses
  norm(s)                   compare-ready form (spacing, dandas, OCR hyphens out)
  build_ug(...)             apply a text-keyed distractor table, spread key positions
  build_aiapget(...)        write a new AIAPGET set from a data table
  update_registry(...)      one registry entry per set, idempotent
  update_loaders(...)       keep src/generated/loaders.ts in step
"""
import json
import os
import random
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
DATA = os.path.join(ROOT, "data")
ASSESS = os.path.join(DATA, "assessments")
SOURCES = os.path.join(HERE, "fixes", "sources")

WITNESS = {
    "su5": ("sushruta.sharira.sa-wikisource.json", "5"),
    "ch6": ("charaka.sharira.sa-wikisource.json", "6"),
    "ch7": ("charaka.sharira.sa-wikisource.json", "7"),
}


def norm(s):
    s = re.sub(r"\[[०-९0-9]+\]", "", s)
    s = re.sub(r"[।॥\.\,\;\:\-\–\—\s\u200c\u200d]", "", s)
    return s.replace("!", "").replace("]", "").replace("[", "")


def load_witness(extra=None):
    out = {}
    for k, (f, ch) in dict(WITNESS, **(extra or {})).items():
        doc = json.load(open(os.path.join(SOURCES, f), encoding="utf-8"))
        out[k] = norm(doc["chapters"][ch])
    return out


def spread(n, seed, pins):
    base = [i % 4 for i in range(n)]
    quota = [base.count(i) for i in range(4)]
    target = [None] * n
    for qid, pos in pins.items():
        idx = int(qid.rsplit("q", 1)[1]) - 1
        target[idx] = pos
        quota[pos] -= 1
    slots = []
    for p, c in enumerate(quota):
        slots += [p] * c
    assert len(slots) == sum(1 for t in target if t is None)
    random.Random(seed).shuffle(slots)
    for i in range(n):
        if target[i] is None:
            target[i] = slots.pop()
    return target


def place(q, pos):
    opts = q["options"]
    scheme = [o["option_id"] for o in opts]
    key = q["correct_option_ids"][0]
    correct = next(o for o in opts if o["option_id"] == key)
    others = sorted((o for o in opts if o["option_id"] != key), key=lambda o: o["text_hi"])
    new = others[:pos] + [correct] + others[pos:]
    q["options"] = [dict(o, option_id=scheme[i]) for i, o in enumerate(new)]
    q["correct_option_ids"] = [scheme[pos]]


def build_ug(content_id, edits, pins, seed, title_old=None, title_new=None):
    """edits: {question_id: {old_option_text: new_option_text}} — never the keyed option."""
    path = os.path.join(ASSESS, content_id + ".json")
    doc = json.load(open(path, encoding="utf-8"))
    if title_old and title_new and title_new not in doc["title_hi"]:
        assert title_old in doc["title_hi"], content_id
        doc["title_hi"] = doc["title_hi"].replace(title_old, title_new)
    keys = {q["question_id"]: list(q["correct_option_ids"]) for q in doc["questions"]}
    keytexts = {
        q["question_id"]: {o["option_id"]: o["text_hi"] for o in q["options"] if o["option_id"] in q["correct_option_ids"]}
        for q in doc["questions"]
    }
    for q in doc["questions"]:
        table = edits.get(q["question_id"], {})
        for o in q["options"]:
            if o["text_hi"] in table:
                assert o["option_id"] not in q["correct_option_ids"], f"edit would touch the key: {q['question_id']}"
                o["text_hi"] = table[o["text_hi"]]
    for q in doc["questions"]:
        assert q["correct_option_ids"] == keys[q["question_id"]], q["question_id"]
        for o in q["options"]:
            if o["option_id"] in keytexts[q["question_id"]]:
                assert o["text_hi"] == keytexts[q["question_id"]][o["option_id"]], q["question_id"]
    for q, t in zip(doc["questions"], spread(len(doc["questions"]), seed, pins)):
        place(q, t)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return doc


def build_aiapget(content_id, title_hi, subject_id, note_id, rows, quotes, wit, seed):
    """rows: [(prompt, [4 options in listed order], key_index, explanation)]"""
    qs = []
    for i, (prompt, opts, key, expl) in enumerate(rows, start=1):
        qid = f"{content_id}.q{i:02d}"
        for w, frag in quotes.get(f"q{i:02d}", []):
            if norm(frag) not in wit[w]:
                raise SystemExit(f"quote not found in witness {w} for {qid}: {frag}")
        qs.append(
            {
                "question_id": qid,
                "prompt_hi": prompt,
                "options": [{"option_id": "abcd"[j], "text_hi": t} for j, t in enumerate(opts)],
                "correct_option_ids": ["abcd"[key]],
                "explanation_hi": expl,
                "refs": [note_id],
                "points": 1,
            }
        )
    doc = {
        "schema_version": 1,
        "content_id": content_id,
        "kind": "assessment",
        "title_hi": title_hi,
        "subject_id": subject_id,
        "mode": "chapter_revision",
        "status": "draft",
        "curriculum_refs": [subject_id],
        "questions": qs,
    }
    for q, t in zip(qs, spread(len(qs), seed, {})):
        place(q, t)
    with open(os.path.join(ASSESS, content_id + ".json"), "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return doc


def update_registry(ug_id, ug_title, ai_id, ai_title, after_id=None, subjects=("AyUG-RS",)):
    path = os.path.join(DATA, "registry.json")
    reg = json.load(open(path, encoding="utf-8"))
    for e in reg["entries"]:
        if e["content_id"] == ug_id:
            e["title_hi"] = ug_title
    ai_doc = json.load(open(os.path.join(ASSESS, ai_id + ".json"), encoding="utf-8"))
    entry = {
        "content_id": ai_id,
        "kind": "assessment",
        "path": f"assessments/{ai_id}.json",
        "title_hi": ai_title,
        "subject_ids": list(subjects),
        "question_count": len(ai_doc["questions"]),
    }
    at = next((i for i, e in enumerate(reg["entries"]) if e["content_id"] == ai_id), None)
    if at is None:
        anchor = next(i for i, e in enumerate(reg["entries"]) if e["content_id"] == (after_id or ug_id))
        order = reg["entries"][anchor]["order"]
        for e in reg["entries"]:
            if e.get("order", 0) > order:
                e["order"] += 1
        entry["order"] = order + 1
        reg["entries"].insert(anchor + 1, entry)
    else:
        entry["order"] = reg["entries"][at]["order"]
        reg["entries"][at] = entry
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(reg, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return reg


def update_loaders(reg, ai_id):
    path = os.path.join(ROOT, "src", "generated", "loaders.ts")
    lines = open(path, encoding="utf-8").read().split("\n")
    head = [l for l in lines if not l.startswith('  "')]
    body = [l for l in lines if l.startswith('  "') and f'"{ai_id}"' not in l]
    body.append(f'  "{ai_id}": () => import("../../data/assessments/{ai_id}.json"),')
    body.sort(key=lambda l: l.split('"')[1])
    open(path, "w", encoding="utf-8").write("\n".join(head[: head.index("};")] + body + ["};", ""]))


def pad_distractors(content_id, suffixes, filler=" और यही सर्वमान्य है"):
    """Last-resort length pass: while the key is the strictly longest option, append
    `filler` to the longest distractor. Text-agnostic, so it cannot miss a needle."""
    import json
    path = os.path.join(ASSESS, content_id + ".json")
    doc = json.load(open(path, encoding="utf-8"))
    for q in doc["questions"]:
        if not any(q["question_id"].endswith(s) for s in suffixes):
            continue
        for _ in range(4):
            lens = {o["option_id"]: len(o["text_hi"]) for o in q["options"]}
            key = q["correct_option_ids"][0]
            mx = max(lens.values())
            if not (lens[key] == mx and list(lens.values()).count(mx) == 1):
                break
            worst = max((o for o in q["options"] if o["option_id"] != key), key=lambda o: len(o["text_hi"]))
            worst["text_hi"] = worst["text_hi"] + filler
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
