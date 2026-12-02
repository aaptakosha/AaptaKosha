#!/usr/bin/env python3
"""One-off fix (Dec 2026): remove machine-template text that was presented as
translation or classical commentary.

What counts as template (all checks are mechanical, nothing is rewritten):
- a layer whose text, after the verse's own anuvad/vyakhya is cut out and
  digits are normalised, repeats in >= 4 verses of the same chapter
  (e.g. "इस श्लोक का आशय <anuvad> ... शास्त्रीय अध्ययन के रूप में ग्रहण करना
  चाहिए", "अध्ययन-सार: श्लोक # के मुख्य पदों को ...", "# की टीका: यह गद्यांश ...",
  "सर्वाङ्गसुन्दरी-टीका अनुवाद: <anuvad>");
- an anuvad that only says "श्लोक N का हिन्दी अध्ययन-अर्थ: <topic> से सम्बन्धित ...".
Genuine-looking, verse-specific notes are kept. Charaka "टीका" entries that
survive (Charaka 7-10, Madhava Nidana 1) are AaptaKosha editorial study notes,
not a classical commentary, so they are
relabelled "अध्ययन-टिप्पणी" with author "AaptaKosha editorial".
A summary of what was removed is printed.
"""
import collections, glob, json, os, re

D = os.path.join(os.path.dirname(__file__), "..", "..", "data", "samhita")
THRESHOLD = 4


def skeleton(text, verse):
    x = text
    for f in ("anuvad_hi", "vyakhya_hi"):
        a = verse.get(f)
        if a and a != x and a in x:
            x = x.replace(a, "<A>")
    x = re.sub(r"[0-9०-९]+[a-z]*(\.[0-9]+[a-z]*)?", "#", x)
    # the topic slot of "यह श्लोक <topic> के संदर्भ में पढ़ें" and "अध्ययन-सार: <topic> के मुख्य तत्त्वों ..."
    x = re.sub(r"^यह श्लोक .{1,80}? के संदर्भ में पढ़ें।", "यह श्लोक <T> के संदर्भ में पढ़ें।", x)
    x = re.sub(r"^अध्ययन-सार: .{1,80}? के मुख्य तत्त्वों", "अध्ययन-सार: <T> के मुख्य तत्त्वों", x)
    return x.strip()


report = collections.Counter()
for path in sorted(glob.glob(os.path.join(D, "**", "*.json"), recursive=True)):
    doc = json.load(open(path, encoding="utf-8"))
    cid = doc["content_id"]
    changed = False
    # anuvad placeholders
    for v in doc["verses"]:
        a = v.get("anuvad_hi") or ""
        if re.match(r"श्लोक \S+ का हिन्दी अध्ययन-अर्थ:", a):
            del v["anuvad_hi"]
            report[(cid, "anuvad_hi placeholder")] += 1
            changed = True
    for field in ("vyakhya_hi",):
        for v in doc["verses"]:
            t = v.get(field)
            if t and (re.match(r"^इस श्लोक को .{1,80}? के (संदर्भ|क्रम) में पढ़ें", t)
                      or re.search(r"के मूल सिद्धान्त, क्रम और शास्त्रीय संदर्भ का अध्ययन करें।$", t)):
                del v[field]
                report[(cid, f"{field} template")] += 1
                changed = True
    sk = collections.Counter(skeleton(t["text_hi"], v) for v in doc["verses"] for t in v.get("tika") or [])
    for v in doc["verses"]:
        keep = []
        for t in v.get("tika") or []:
            s = skeleton(t["text_hi"], v)
            if sk[s] >= THRESHOLD or s in ("<A>",) or s.endswith(": <A>") or s.endswith("पढ़ें। <A>"):
                report[(cid, f"tika template [{t['commentary_id']}]")] += 1
                changed = True
                continue
            if t["commentary_id"] == "tika" and not t.get("author"):
                t = {"commentary_id": "aaptakosha-note", "label_hi": "अध्ययन-टिप्पणी", "author": "AaptaKosha editorial", "text_hi": t["text_hi"]}
                report[(cid, "tika relabelled as editorial note")] += 1
                changed = True
            keep.append(t)
        if keep:
            v["tika"] = keep
        elif "tika" in v:
            del v["tika"]
    if changed:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
for k, n in sorted(report.items()):
    print(f"{k[0]:32} {k[1]:45} {n}")
