#!/usr/bin/env python3
"""AyUG-RB (Rasashastra evam Bhaishajya Kalpana) — finish the subject so every y2 unit has content.

1. Links the existing notes note.rb.01-12 to every unit they actually cover.
2. Writes notes note.rb.13-37 (data in rb_notes_data_*.py) and links each from its unit(s).
3. Writes MCQ sets rb.rasashastra.set-3 and rb.aushadhi-prayoga.set-4 (10 Q each, answers spread a-d).

Shloka sources and the verbatim check: see rb_notes_lib.py.
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-rb-notes-13-37.py
"""
import importlib, json, os, random, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(__file__))
from rb_notes_lib import DATA, note  # noqa: E402

NOTES = []
for mod in ("rb_notes_data_1", "rb_notes_data_2", "rb_notes_data_3", "rb_notes_data_4"):
    try:
        NOTES += importlib.import_module(mod).NOTES
    except ModuleNotFoundError as e:
        if e.name != mod:
            raise
N = {s["n"]: f"note.rb.{s['n']:02d}-{s['slug']}" for s in NOTES}
SET_IDS = ("rb.rasashastra.set-3", "rb.aushadhi-prayoga.set-4")

# unit -> existing notes that genuinely cover part of it
EXISTING = {
    "y2-rb1-2": ["note.rb.11-rasa-paribhasha-parada", "note.rb.12-dhatu-shodhana-marana-bhasma-pariksha"],
    "y2-rb1-3": ["note.rb.01-mana-paribhasha"],
    "y2-rb1-4": ["note.rb.11-rasa-paribhasha-parada"],
    "y2-rb1-5": ["note.rb.12-dhatu-shodhana-marana-bhasma-pariksha"],
    "y2-rb2-8": ["note.rb.06-churna-kalpana"],
}


def set_for(n):
    return SET_IDS[0] if n <= 25 else SET_IDS[1]


def balanced(qs, cid):
    rnd = random.Random(cid)
    targets = []
    while len(targets) < len(qs):
        b = [0, 1, 2, 3]
        rnd.shuffle(b)
        targets += b
    out = []
    for i, ((q, correct, wrongs, why, ref), t) in enumerate(zip(qs, targets), 1):
        opts = list(wrongs)
        opts.insert(t, correct)
        out.append({"question_id": f"{cid}.q{i:02d}", "prompt_hi": q,
                    "options": [{"option_id": f"o{j+1}", "text_hi": o} for j, o in enumerate(opts)],
                    "correct_option_ids": [f"o{t+1}"], "explanation_hi": why, "refs": [ref], "points": 1})
    return out


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    links = {k: list(v) for k, v in EXISTING.items()}
    for spec in NOTES:
        cid, md = note(spec)
        title = f"Rasashastra & Bhaishajya Kalpana — {spec['title']}"
        related = {"assessment": set_for(spec["n"])}
        if spec.get("samhita"):
            related["samhita"] = spec["samhita"]
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-RB",
               "title": title, "body_md": md, "related": related}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-RB"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title
        for u in spec["units"]:
            links.setdefault(u, []).append(cid)

    sets = []
    try:
        sets = importlib.import_module("rb_notes_sets").sets(N)
    except ModuleNotFoundError as e:
        if e.name != "rb_notes_sets":
            raise
    for cid, title, qs, units in sets:
        assert len(qs) == 10, cid
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-RB", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-RB"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-RB"], "question_count": len(qs), "order": order}
            entries.append(e)
            by_id[cid] = e
        for u in units:
            links.setdefault(u, []).append(cid)

    # notes point at a set only once it exists
    have = set(by_id)
    for spec in NOTES:
        cid = N[spec["n"]]
        p = os.path.join(DATA, "notes", f"{cid}.json")
        d = json.load(open(p, encoding="utf8"))
        if d["related"].get("assessment") not in have:
            d["related"].pop("assessment")
            if not d["related"]:
                d.pop("related")
            with open(p, "w", encoding="utf8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
                f.write("\n")

    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y2.json")
    cur = json.load(open(cur_p, encoding="utf8"))
    seen, empty = set(), []

    def walk(nodes):
        for nd in nodes:
            if nd.get("node_id") in links:
                ids = nd.get("content_ids", [])
                nd["content_ids"] = ids + [x for x in links[nd["node_id"]] if x not in ids]
                seen.add(nd["node_id"])
            if nd.get("node_type") == "unit" and not nd.get("content_ids"):
                empty.append(nd["node_id"])
            walk(nd.get("children", []))

    for s in cur["subjects"]:
        if s["subject_id"] == "AyUG-RB":
            walk(s["nodes"])
    assert seen == set(links), set(links) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(sets), "sets; RB units still without content:", empty or "none")


main()
