"""Helpers for the AyUG-RB study notes 13+ (scripts/fixes/2026-12-rb-notes-13-37.py).

Every quoted Sanskrit line is asserted to occur verbatim (spacing, dandas and verse
numbers aside) in a saved witness before a note is written:
  * शार्ङ्गधर संहिता — the samhita files in this repo (Sanskrit Wikisource witness)
  * चरक संहिता सूत्र १, ९ — the samhita files in this repo
  * रसरत्नसमुच्चय — GRETIL e-text, saved at sources/rasaratnasamuccaya.gretil.json
    (Devanagari transliterated mechanically from GRETIL's IAST; GRETIL verse numbers)
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.
"""
import json, os, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:\-–0-9०-९!/ऽ'’.]", "", t)


def _sg(part, ch):
    d = json.load(open(os.path.join(DATA, "samhita", "sarangadhara", f"sarangadhara.{part}.{ch:02d}.json"), encoding="utf8"))
    return " ".join(v.get("sanskrit", "") for v in d["verses"])


def _ca(ch):
    d = json.load(open(os.path.join(DATA, "samhita", "charaka", f"charaka.sutra.{ch:02d}.json"), encoding="utf8"))
    return " ".join(v.get("sanskrit", "") for v in d["verses"])


RRS = json.load(open(os.path.join(SRC, "rasaratnasamuccaya.gretil.json"), encoding="utf8"))
_W = {"rrs": " ".join(v["dev"] for v in RRS["verses"]), "ca1": _ca(1), "ca9": _ca(9)}
for _p, _chs in (("purva", (1, 2)), ("madhyama", (1, 6, 7, 11, 12)), ("uttara", (11,))):
    for _c in _chs:
        _W[f"sg-{_p[0]}{_c}"] = _sg(_p, _c)
_W = {k: _norm(v) for k, v in _W.items()}


def _refhead(src, ref):
    if src == "rrs":
        return f"र. र. स. {ref} (GRETIL)"
    if src.startswith("ca"):
        return f"च. सू. {src[2:]}/{ref}"
    part = {"p": "पू. ख.", "m": "म. ख.", "u": "उ. ख."}[src[3]]
    return f"शा. सं. {part} {src[4:]}/{ref}"


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    head = _refhead(src, ref).translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**", "info": "🔑 **KEY** — text infographic (drawn version pending)"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def mcqs(items, seed=0):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        k = (i + seed) % 4  # rotate so the answer letter varies across notes
        opts = opts[k:] + opts[:k]
        ans = (ans - k) % 4
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


SOURCES_LINE = {
    "sg": "Shlokas are quoted verbatim from the शार्ङ्गधर संहिता text in this app (Sanskrit Wikisource witness)",
    "rrs": "रसरत्नसमुच्चय shlokas are quoted from the GRETIL e-text (Ānandāśrama 1890 edition; Devanagari transliterated from GRETIL's IAST, GRETIL verse numbers — these can differ from printed editions)",
    "ca": "चरक shlokas are quoted from the चरक संहिता text in this app",
    "none": "No shloka is quoted in this note: the topic is modern/regulatory, or its classical verses (रसतरङ्गिणी, रसेन्द्रसारसंग्रह, आयुर्वेद प्रकाश) are not available from a citable public source yet, so the content is given as summary tables",
}


def header(unit, srcs):
    s = "; ".join(SOURCES_LINE[x] for x in srcs)
    return (f"**NCISM subject:** AyUG-RB — Rasashastra evam Bhaishajya Kalpana · Second Professional BAMS\n"
            f"**Syllabus unit:** {unit}\n\n"
            f"> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. {s}; the Hindi अनुवाद and everything else is AaptaKosha's own writing. "
            f"Classical formulations are for academic study only, not self-treatment — mineral and metal preparations in particular must only be taken under a qualified physician.")


def note(s):
    md = [f"# Rasashastra & Bhaishajya Kalpana, Note {s['n']}: {s['title']}", "", header(s["unit"], s["srcs"]), "",
          "## 1. At a glance", "", s["glance"].strip(), "",
          "## 2. Learning objectives", "", "\n".join(f"{i}. {o}" for i, o in enumerate(s["objectives"], 1)), "",
          "## 3. Sanskrit terms", "", "| Term | Meaning | Where it is used |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in s["terms"]]
    md += ["", "## 4. Core content", "", s["core"].strip(), "",
           "## 5. Infographic", "", box("info", s["infographic"]), "",
           "## 6. Modern correlation", "", box("clin", s["clinical"]), "",
           "## 7. Exam section", "", box("exam", s["exam"]["weight"]), "",
           "**Long answer**", "", "\n".join(f"- {x}" for x in s["exam"]["long"]), "",
           "**Short notes**", "", "\n".join(f"- {x}" for x in s["exam"]["short"]), "",
           "**Viva**", "", "\n".join(f"- {x}" for x in s["exam"]["viva"]), "",
           "**MCQs (with answers)**", "", mcqs(s["q"], s["n"]), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    return f"note.rb.{s['n']:02d}-{s['slug']}", "\n".join(md)
