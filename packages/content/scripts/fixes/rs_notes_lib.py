"""Shared helpers for the AyUG-RS (Rachana Sharir) Paper I notes — see 2026-12-rs-paper1-notes.py.

Every quoted Sanskrit line is asserted to occur verbatim (spacing, danda marks, OCR line-break
hyphens and footnote markers aside) in a saved witness before a note is written.
"""
import json, os, random, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:;,\-–/()\[\]'‘’!.0-9०-९]", "", t)


def _j(p):
    return json.load(open(p, encoding="utf8"))


_SU = _j(os.path.join(SRC, "sushruta.sharira.sa-wikisource.json"))["chapters"]
_CA = _j(os.path.join(SRC, "charaka.sharira.sa-wikisource.json"))["chapters"]
_IN = _j(os.path.join(SRC, "charaka.indriya.sa-wikisource.json"))["chapters"]

_W = {f"su{k}": v for k, v in _SU.items()}
_W.update({f"ca{k}": v for k, v in _CA.items()})
_W.update({f"in{k}": v for k, v in _IN.items()})
_W["sg5"] = " ".join(v["sanskrit"] for v in _j(os.path.join(DATA, "samhita", "sarangadhara", "sarangadhara.purva.05.json"))["verses"])
_W["cs17"] = " ".join(_j(os.path.join(SRC, "charaka.sutra.17.carakasamhitaonline.json"))["lines"])
_W["cs28"] = " ".join(v["sanskrit"] for v in _j(os.path.join(SRC, "charaka.sutra.28.sa-wikisource.json"))["verses"])
_W["vi8"] = " ".join(_j(os.path.join(SRC, "charaka.vimana.08.carakasamhitaonline.json"))["lines"])
_W = {k: _norm(v) for k, v in _W.items()}


def _refp(src):
    if src.startswith("su"):
        return f"सु. शा. {src[2:]}/"
    if src.startswith("ca"):
        return f"च. शा. {src[2:]}/"
    if src.startswith("in"):
        return f"च. इ. {src[2:]}/"
    return {"sg5": "शा. सं. पू. ५/", "cs17": "च. सू. १७/", "cs28": "च. सू. २८/", "vi8": "च. वि. ८/"}[src]


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    head = f"{_refp(src)}{ref}".translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern anatomy correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-RS — Rachana Sharir (Human Anatomy) · First Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from सुश्रुत संहिता शारीरस्थान and चरक संहिता (Sanskrit Wikisource), चरक सूत्र १७ / विमान ८ (carakasamhitaonline.com) and शार्ङ्गधर संहिता (this app); verse numbers follow the witness and can differ by a verse or two from printed editions. The Hindi अनुवाद and everything else is AaptaKosha's own writing. Modern anatomy is standard textbook material (Gray's, B. D. Chaurasia, Inderbir Singh, Langman); counts that textbooks give differently are marked *disputed*. Ayurveda–modern correlations are teaching aids, not identities. For academic study only."""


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


def note(s):
    md = [f"# Rachana Sharir, Note {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
          "## 1. At a glance", "", s["glance"].strip(), "",
          "## 2. Learning objectives", "", "\n".join(f"{i}. {o}" for i, o in enumerate(s["objectives"], 1)), "",
          "## 3. Sanskrit terms", "", "| Term | Meaning | Where it is used |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in s["terms"]]
    md += ["", "## 4. Core content", "", s["core"].strip(), "",
           "## 5. Infographic", "", s["infographic"].strip(), "",
           "## 6. Modern correlation", "", box("clin", s["clinical"]), "",
           "## 7. Exam section", "", box("exam", s["exam"]["weight"]), "",
           "**Long answer**", "", "\n".join(f"- {x}" for x in s["exam"]["long"]), "",
           "**Short notes**", "", "\n".join(f"- {x}" for x in s["exam"]["short"]), "",
           "**Viva**", "", "\n".join(f"- {x}" for x in s["exam"]["viva"]), "",
           "**MCQs (with answers)**", "", mcqs(s["q"], s["n"]), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    return f"note.rs.{s['n']:02d}-{s['slug']}", "\n".join(md)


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
        out.append({
            "question_id": f"{cid}.q{i:02d}",
            "prompt_hi": q,
            "options": [{"option_id": f"o{j+1}", "text_hi": o} for j, o in enumerate(opts)],
            "correct_option_ids": [f"o{t+1}"],
            "explanation_hi": why,
            "refs": [ref],
            "points": 1,
        })
    return out
