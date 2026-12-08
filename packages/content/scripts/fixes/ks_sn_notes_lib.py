"""Helpers for 2026-12-ks-sanskrit-y1-notes.py (Kriya Sharir + Sanskrit/Itihas, Year 1).

Every quoted Sanskrit line is asserted to occur verbatim (spacing, dandas, hyphens and verse
numbers aside) in a saved witness before it is written. Witnesses:
  repo samhita data: Charaka Sutra 1, 11; Ashtanga Hridaya Sutra 1; Sharangadhara Purva 5, 6
  carakasamhitaonline.com: Charaka Sutra 8, 21, 26 (scripts/fixes/sources/charaka.sutra.NN.carakasamhitaonline.json)
  Sanskrit Wikisource: Charaka Sharira 1-8, Indriya 1-12, Sushruta Sutra 1, 14, 15, Sushruta Sharira 4,
                       Ashtanga Hridaya Sutra 11 (scripts/fixes/sources/*.sa-wikisource.json)
"""
import json, os, re, random

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:\-–—0-9०-९!,;.‘’'“”()\[\]<>/=a-z]", "", t)


def _load(p):
    return json.load(open(os.path.join(p), encoding="utf8"))


_W = {}


def _repo(key, rel):
    d = _load(os.path.join(DATA, "samhita", rel))
    _W[key] = _norm(" ".join(v.get("sanskrit", "") for v in d["verses"]))


_repo("cs1", "charaka/charaka.sutra.01.json")
_repo("cs11", "charaka/charaka.sutra.11.json")
_repo("ah1", "ashtanga-hridaya/ashtanga.hridaya.sutra.01.json")
_repo("sgp5", "sarangadhara/sarangadhara.purva.05.json")
_repo("sgp6", "sarangadhara/sarangadhara.purva.06.json")
for n in ("08", "21", "26"):
    _W[f"cs{int(n)}"] = _norm(" ".join(_load(os.path.join(SRC, f"charaka.sutra.{n}.carakasamhitaonline.json"))["lines"]))
for k, v in _load(os.path.join(SRC, "charaka.sharira.sa-wikisource.json"))["chapters"].items():
    _W[f"csha{k}"] = _norm(v)
for k, v in _load(os.path.join(SRC, "charaka.indriya.sa-wikisource.json"))["chapters"].items():
    _W[f"ci{k}"] = _norm(v)
for key, fn in (("ss1", "sushruta.sutra.01"), ("ss14", "sushruta.sutra.14"), ("ss15", "sushruta.sutra.15"),
                ("ssha4", "sushruta.sharira.04"), ("ah11", "ashtanga.hridaya.sutra.11")):
    _W[key] = _norm(_load(os.path.join(SRC, f"{fn}.sa-wikisource.json"))["text"])


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness `src`."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    head = ref.translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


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


def render(s, header):
    md = [f"# {s['title']}", "", header, "",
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
           "**MCQs (with answers)**", "", mcqs(s["q"], s.get("seed", 0)), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    return "\n".join(md)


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
