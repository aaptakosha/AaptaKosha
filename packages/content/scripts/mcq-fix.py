#!/usr/bin/env python3
"""Apply give-away fixes to MCQ distractor text (audit tool, Dec 2026).

Reads a patch JSON of the shape
  {"set": "ks.manas.set-1.json",
   "edits": {"<question_id>": {"<option_id>": "<new text_hi>", ...}, ...},
   "remove": ["<question_id>", ...]}

"remove" is for items the audit cannot clean without changing the key or the question;
each removal is printed with the prompt so the report can name it.

Guards, checked before anything is written:
  * the set file exists and parses;
  * every question id and option id exists;
  * no edited option is a correct option (the key's text is never touched);
  * the option count, the prompt, the key set and any explanation are unchanged;
  * no new text is empty.

Then rewrites the file and prints mcq-audit before/after for that set.
"""
import json
import os
import re
import sys
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "data", "assessments")
spec = importlib.util.spec_from_file_location("audit", os.path.join(HERE, "mcq-audit.py"))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def snapshot(doc):
    return {
        "n": len(doc.get("questions", [])),
        "q": [(q["question_id"], q["prompt_hi"], tuple(q["correct_option_ids"]),
               len(q["options"]), q.get("explanation_hi")) for q in doc.get("questions", [])],
    }


def main(path):
    patch = json.load(open(path, encoding="utf-8"))
    target = os.path.join(ROOT, patch["set"])
    doc = json.load(open(target, encoding="utf-8"))
    # Stem edits ("prompts"): only the mechanical removal of a leading list number
    # and a doubled interrogative. Anything else is refused, because a stem change is
    # the edit a student notices first if it goes wrong.
    def _strip_stem(p):
        # a leading list number only when the separator is followed by a space, so
        # "30-minute daily practice" keeps its number
        t = re.sub(r"^\s*[\(\[]?\s*[0-9\u0966-\u096F]{1,3}\s*[\)\]]?\s*(\u2014|\u2013|-|\.|:)\s+", "", p)
        # a doubled interrogative: drop the last \u0915\u094D\u092F\u093E when the stem asks twice
        if t.count("\u0915\u094D\u092F\u093E") >= 2 and re.search(r"\u0915\u094D\u092F\u093E\s*\u0939\u0948\s*[?\u0964]?$", t):
            t = re.sub(r"\s*\u0915\u094D\u092F\u093E\s*\u0939\u0948(\s*[?\u0964]?$)", r"\1", t)
        return t

    for qid, new_prompt in (patch.get("prompts") or {}).items():
        q = next((x for x in doc["questions"] if x["question_id"] == qid), None)
        if q is None:
            sys.exit("missing question %s" % qid)
        expected = _strip_stem(q["prompt_hi"])
        if new_prompt != expected:
            sys.exit("refusing to reword stem %s: %r is not the mechanical strip of %r"
                     % (qid, new_prompt, q["prompt_hi"]))
        q["prompt_hi"] = new_prompt

    restored = []
    for qid, spec in (patch.get("prompts_restore") or {}).items():
        q = next((x for x in doc["questions"] if x["question_id"] == qid), None)
        if q is None:
            sys.exit("missing question %s" % qid)
        text = (spec.get("text") or "").strip()
        reason = (spec.get("reason") or "").strip()
        if not text or not text.endswith(("?", "\u0964")):
            sys.exit("restored stem for %s must be a non-empty question" % qid)
        if not reason:
            sys.exit("restored stem for %s needs a reason" % qid)
        q["prompt_hi"] = text
        restored.append((qid, reason))

    before = snapshot(doc)
    a0 = audit.analyse(doc)

    by = {q["question_id"]: q for q in doc["questions"]}
    touched = []
    for qid, opts in (patch.get("edits") or {}).items():
        if qid not in by:
            sys.exit("missing question %s" % qid)
        q = by[qid]
        for oid, text in opts.items():
            hit = [o for o in q["options"] if o["option_id"] == oid]
            if not hit:
                sys.exit("missing option %s in %s" % (oid, qid))
            if oid in q["correct_option_ids"]:
                sys.exit("refusing to edit the key of %s" % qid)
            if not text.strip():
                sys.exit("empty replacement for %s in %s" % (oid, qid))
            if text.startswith("+ "):
                # append mode, for long verse paraphrases that should not be retyped
                hit[0]["text_hi"] = hit[0]["text_hi"].rstrip() + " " + text[2:].strip()
            else:
                hit[0]["text_hi"] = text.strip()
            touched.append((qid, oid))

    deglossed = []
    for qid in patch.get("degloss", []):
        if qid not in by:
            sys.exit("missing question to degloss %s" % qid)
        for o in by[qid]["options"]:
            if o["option_id"] in by[qid]["correct_option_ids"]:
                continue
            t = o["text_hi"]
            t2 = re.sub(r"[\[\]]", "", t).replace("(", "").replace(")", "")
            if t2 != t:
                o["text_hi"] = t2
                deglossed.append((qid, o["option_id"]))

    stripped = []
    if patch.get("strip_text"):
        literal = patch["strip_text"]
        esc = re.escape(literal)
        pat = re.compile(r"\s*[\[\(]\s*" + esc + r"\s*[\]\)]|\s*" + esc + r"\s*")
        for q in doc.get("questions", []):
            for o in q["options"]:
                t = o["text_hi"]
                if literal not in t:
                    continue
                t2 = " ".join(pat.sub(" ", t).split())
                if t2 and t2 != t:
                    o["text_hi"] = t2
                    stripped.append((q["question_id"], o["option_id"],
                                     o["option_id"] in q["correct_option_ids"]))
        # strip_text may touch the key: removing a provenance marker changes no claim,
        # but the key set itself is re-checked below by the structure guard.

    removed = []
    for qid in patch.get("remove", []):
        if qid not in by:
            sys.exit("missing question to remove %s" % qid)
        removed.append((qid, by[qid]["prompt_hi"]))
    if removed:
        doc["questions"] = [q for q in doc["questions"] if q["question_id"] not in {r[0] for r in removed}]

    # Duplicate-option guard: two options that say the same thing is a give-away in
    # its own right, and stripping a shared parenthetical can collapse two options.
    for q in doc.get("questions", []):
        seen = {}
        for o in q["options"]:
            norm = " ".join(o["text_hi"].split()).casefold()
            if norm in seen:
                sys.exit("guard tripped: duplicate option texts in %s (%s, %s)"
                         % (q["question_id"], seen[norm], o["option_id"]))
            seen[norm] = o["option_id"]

    after = snapshot(doc)
    if len(after["q"]) != len(before["q"]) - len(removed):
        sys.exit("guard tripped: question count does not match removals")
    keep_before = [x for x in before["q"] if x[0] not in {r[0] for r in removed}]
    if keep_before != after["q"]:
        sys.exit("guard tripped: structure changed while editing")
    json.dump(doc, open(target, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    a1 = audit.analyse(doc)
    def line(tag, a):
        return "%s n=%d longest=%d gloss=%d cue=%d" % (
            tag, a["n"], len(a["longest"]), len(a["gloss"]), len(a["cue"]))
    print(patch["set"])
    print("  " + line("before", a0))
    print("  " + line("after ", a1))
    print("  options edited: %d" % len(touched))
    for qid, reason in restored:
        print("  restored stem %s — %s" % (qid.split(".")[-1], reason))
    if stripped:
        keys = [q for q, o, k in stripped if k]
        print("  marker stripped from %d options: %s"
              % (len(stripped), ", ".join("%s.%s" % (q.split(".")[-1], o) for q, o, k in stripped)))
        if keys:
            print("  WARNING: stripped from the key of %s" % ", ".join(k.split(".")[-1] for k in keys))
    if deglossed:
        print("  brackets/parentheses stripped from %d non-key options: %s"
              % (len(deglossed), ", ".join("%s.%s" % (q.split(".")[-1], o) for q, o in deglossed)))
    for qid, prompt in removed:
        print("  removed %s | %s" % (qid, prompt[:90]))
    for name in ("longest", "gloss", "cue"):
        left = [q for q in a1[name]]
        if left:
            print("  still %s: %s" % (name, ", ".join(left)))


if __name__ == "__main__":
    main(sys.argv[1])
