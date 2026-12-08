"""Shared writer for Sharangadhara per-verse anuvad fixes (Dec 2026).

run(chapter, anuvad, important, quality, section="madhyama") sets anuvad_hi,
verification_status, tier and — for important shlokas — padaccheda_sa,
anvaya_sa, shabdartha, bhavartha_hi and an AaptaKosha study note. The Sanskrit
field is never touched. Every verse of the chapter must have an anuvad.
"""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "data", "samhita", "sarangadhara")
EDITORIAL = (
    "प्रति-श्लोक हिन्दी अनुवाद, महत्त्वपूर्ण श्लोकों के पदच्छेद-अन्वय-शब्दार्थ-भावार्थ और अध्ययन-टिप्पणियाँ "
    "AaptaKosha editorial हैं (AI-सहायता से मूल संस्कृत से लिखे गए, दिसम्बर 2026) — विशेषज्ञ समीक्षा शेष। "
    "यह कोई शास्त्रीय टीका (आढमल्ल, काशीराम आदि) नहीं है। कोष्ठक [ ] में दिए शब्द अनुवादक के जोड़े हुए हैं। "
    "महत्त्व (★) NCISM पाठ्यक्रम और परीक्षा-आवृत्ति के आधार पर तय किया गया है।"
)


def run(ch, anuvad, important, quality=None, section="madhyama", subject="AyUG-RB", completeness="full"):
    quality = quality or {}
    path = os.path.join(ROOT, f"sarangadhara.{section}.{ch}.json")
    d = json.load(open(path, encoding="utf8"))
    done = 0
    for v in d["verses"]:
        lab = v["label"]
        assert lab in anuvad, (ch, lab)
        v["anuvad_hi"] = anuvad[lab]
        v["verification_status"] = "ai_drafted_2026_12"
        if lab in important:
            pc, an, sh, bh, note = important[lab]
            v["tier"] = "important"
            v["padaccheda_sa"] = pc
            v["anvaya_sa"] = an
            v["shabdartha"] = [{"pada": p, "artha_hi": a} for p, a in sh]
            v["bhavartha_hi"] = bh
            v["tika"] = [t for t in v.get("tika", []) if t["commentary_id"] != "aaptakosha-note"] + [
                {"commentary_id": "aaptakosha-note", "label_hi": "अध्ययन-टिप्पणी", "author": "AaptaKosha editorial", "text_hi": note}
            ]
        else:
            v["tier"] = "unimportant"
        if lab in quality:
            v["quality_flags"] = sorted(set(v.get("quality_flags", []) + quality[lab]))
        done += 1
    extra = set(anuvad) - {v["label"] for v in d["verses"]}
    assert not extra, (ch, sorted(extra))
    d["completeness"] = completeness
    d["editorial_notes"] = [n for n in d.get("editorial_notes", []) if "AaptaKosha editorial" not in n] + [EDITORIAL]
    refs = d.get("curriculum_refs", [])
    if subject and subject not in refs:
        d["curriculum_refs"] = refs + [subject]
    if refs or subject:
        d.setdefault("curriculum_refs", refs)
    order = [k for k in d.keys() if k not in ("editorial_notes", "curriculum_refs")]
    i = order.index("sources")
    if "curriculum_refs" in d:
        order[i:i] = ["curriculum_refs"]
    order.insert(order.index("sources") + 1, "editorial_notes")
    d = {k: d[k] for k in order}
    with open(path, "w", encoding="utf8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    reg_p = os.path.join(ROOT, "..", "..", "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    for e in reg["entries"]:
        if e["content_id"] == d["content_id"]:
            e["completeness"] = completeness
    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(section, ch, done, "verses,", len(important), "important")
