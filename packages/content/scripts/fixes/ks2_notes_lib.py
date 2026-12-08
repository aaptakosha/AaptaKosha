"""Helpers for the AyUG-KS Paper II units 17-24 notes (2026-12-ks-paper2-units-17-24.py).

Every quoted Sanskrit line is asserted to occur verbatim (spacing, dandas, hyphens and the
witness's bracketed footnote markers aside) in a saved witness under scripts/fixes/sources/.
"""
import json, os, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")


def _norm(t):
    return re.sub(r"[\s|।॥:;,\-–/()\[\]'!0-9०-९]", "", t)


def _j(p):
    return json.load(open(p, encoding="utf8"))


def _repo(rel):
    return " ".join(v["sanskrit"] for v in _j(os.path.join(DATA, "samhita", rel + ".json"))["verses"])


def _lines(f):
    return " ".join(_j(os.path.join(SRC, f))["lines"])


def _verses(f):
    return " ".join(v["sanskrit"] for v in _j(os.path.join(SRC, f))["verses"])


_SH = _j(os.path.join(SRC, "sushruta.sharira.02-03-05-09.sa-wikisource.json"))["chapters"]
_CS = _j(os.path.join(SRC, "charaka.sharira.sa-wikisource.json"))["chapters"]
_CI = _j(os.path.join(SRC, "charaka.indriya.sa-wikisource.json"))["chapters"]

_W = {
    "ca8": _lines("charaka.sutra.08.carakasamhitaonline.json"),
    "ca11": _repo("charaka/charaka.sutra.11"),
    "ca17": _verses("charaka.sutra.17.carakasamhitaonline.json"),
    "ca21": _verses("charaka.sutra.21.carakasamhitaonline.json"),
    "ca24": _verses("charaka.sutra.24.carakasamhitaonline.json"),
    "ca28": _verses("charaka.sutra.28.carakasamhitaonline.json"),
    "ca30": _verses("charaka.sutra.30.carakasamhitaonline.json"),
    "vi5": _lines("charaka.vimana.05.carakasamhitaonline.json"),
    "ci15": _verses("charaka.chikitsa.15.carakasamhitaonline.json"),
    "csha2": _CS["2"],
    "csha7": _CS["7"],
    "cin5": _CI["5"],
    "su14": _j(os.path.join(SRC, "sushruta.sutra.14.sa-wikisource.json"))["text"],
    "su15": _j(os.path.join(SRC, "sushruta.sutra.15.sa-wikisource.json"))["text"],
    "suni3": _j(os.path.join(SRC, "sushruta.nidana.03.sa-wikisource.json"))["text"],
    "susha2": _SH["2"],
    "susha3": _SH["3"],
    "susha5": _SH["5"],
    "susha9": _SH["9"],
}
_W = {k: _norm(v) for k, v in _W.items()}
USED = []


def shloka(ref, src, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    USED.append((src, ref))
    head = ref + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation (teaching bridge, not a claim that the classics describe modern physiology)**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-KS — Kriya Sharir · First Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता (carakasamhitaonline.com; Sanskrit Wikisource; this app) and सुश्रुत संहिता (Sanskrit Wikisource); verse numbers follow the witness and can differ by a verse or two from printed editions. The Hindi अनुवाद and everything else is AaptaKosha's own writing. Modern values are standard physiology-textbook (Guyton & Hall level) reference ranges; laboratories and editions differ slightly, and figures marked *(verify)* vary between sources — check your prescribed textbook before quoting. For academic study only."""


def mcqs(items, seed=0):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        k = (i + seed) % 4
        opts = opts[k:] + opts[:k]
        ans = (ans - k) % 4
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


def note(s):
    md = [f"# Kriya Sharir, Paper II Unit {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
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
    return f"note.kriya-sharir.{s['n']:02d}-{s['slug']}", "\n".join(md)
