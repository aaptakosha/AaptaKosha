"""Apply AI-drafted MCQ explanations (AaptaKosha editorial, AI-drafted Dec 2026, expert review pending).

Usage: python3 scripts/fixes/2026-12-mcq-explanations-apply.py <module.py> <assessment_id>=<DICT> ...
Fills explanation_hi only where empty, adds the verse refs named by (chapter, label), optionally
replaces refs, and adds the set-level provenance note. Never touches correct_option_ids.
"""
import glob, importlib.util, json, os, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
NOTE = "Explanations: AaptaKosha editorial, AI-drafted Dec 2026, expert review pending."

def verse_index():
    idx = {}
    for f in glob.glob(os.path.join(ROOT, "data/samhita/**/*.json"), recursive=True):
        d = json.load(open(f, encoding="utf-8"))
        for v in d.get("verses", []):
            idx[(d["content_id"], v["label"])] = v["verse_id"]
    return idx

def main():
    mod_path, pairs = sys.argv[1], sys.argv[2:]
    spec = importlib.util.spec_from_file_location("m", mod_path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    idx = verse_index()
    replace = getattr(m, "REPLACE_REFS", {})
    total = 0
    for pair in pairs:
        aid, name = pair.split("=")
        table = getattr(m, name)
        path = os.path.join(ROOT, "data/assessments", aid + ".json")
        d = json.load(open(path, encoding="utf-8"))
        seen = set()
        for q in d["questions"]:
            suf = q["question_id"].rsplit(".", 1)[1]
            if suf not in table:
                if not q.get("explanation_hi"): raise SystemExit(f"{q['question_id']}: no explanation drafted")
                continue
            seen.add(suf)
            text, extra = table[suf]
            if q.get("explanation_hi") and q["question_id"] not in getattr(m, "OVERWRITE", set()):
                raise SystemExit(f"{q['question_id']}: already has an explanation")
            q["explanation_hi"] = text.strip()
            refs = list(replace.get(q["question_id"], q.get("refs") or []))
            for ch, label in extra:
                vid = idx.get((ch, label))
                if not vid: raise SystemExit(f"{q['question_id']}: no verse {ch} {label}")
                if vid not in refs: refs.append(vid)
            if refs: q["refs"] = refs
            for (qid, old), new in getattr(m, "OPTION_FIXES", {}).items():
                if qid == q["question_id"]:
                    hit = [o for o in q["options"] if o["text_hi"] == old]
                    if len(hit) != 1: raise SystemExit(f"{qid}: option text not found: {old}")
                    hit[0]["text_hi"] = new
            order = ["question_id", "legacy_id", "prompt_hi", "options", "correct_option_ids", "explanation_hi", "refs", "tags", "points"]
            items = [(k, q[k]) for k in order if k in q] + [(k, v) for k, v in q.items() if k not in order]
            q.clear(); q.update(items)
            total += 1
        extra_keys = set(table) - seen
        if extra_keys: raise SystemExit(f"{aid}: drafted for unknown questions {sorted(extra_keys)}")
        pn = d.get("provenance_note")
        if not pn or NOTE not in pn:
            new = (pn + " " + NOTE) if pn else NOTE
            # insert provenance_note before questions to keep the file readable
            qs = d.pop("questions"); d.pop("provenance_note", None)
            d["provenance_note"] = new; d["questions"] = qs
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(d, fh, ensure_ascii=False, indent=2); fh.write("\n")
    all_ids = set()
    for f in glob.glob(os.path.join(ROOT, "data/assessments/*.json")):
        all_ids |= {q["question_id"] for q in json.load(open(f, encoding="utf-8"))["questions"]}
    for k in list(replace) + [qid for qid, _ in getattr(m, "OPTION_FIXES", {})] + list(getattr(m, "OVERWRITE", ())):
        if k not in all_ids: raise SystemExit(f"unknown question id in module: {k}")
    print("filled", total)

main()
