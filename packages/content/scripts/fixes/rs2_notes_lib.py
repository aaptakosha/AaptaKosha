"""Shared helpers for the AyUG-RS (Rachana Sharira) Paper II notes (note.rs.10–18).

Every shloka line is asserted to occur verbatim (spacing, dandas, verse numbers and the
witness's line-break hyphens / stray OCR marks aside) in a saved witness under sources/:
  * सुश्रुत शारीरस्थान ४–१० — Sanskrit Wikisource rev 398183 (sushruta.sharira.sa-wikisource.json)
  * सुश्रुत सूत्रस्थान ३५ — Sanskrit Wikisource rev 75785 (sushruta.sutra.35.sa-wikisource.json)
  * चरक शारीर ७ — Sanskrit Wikisource rev 332687 (charaka.sharira.sa-wikisource.json) and
    carakasamhitaonline.com (charaka.sharira.07.carakasamhitaonline.json, the अञ्जलि list 7/15)
  * चरक विमान ५ / ८, सूत्र ८ / ३० — carakasamhitaonline.com (charaka.*.carakasamhitaonline.json)
  * अष्टाङ्गहृदय शारीर ३–४ — Sanskrit Wikisource rev 71385 / 71386
    (ashtanga.hridaya.sharira.0N.sa-wikisource.json; printed with padaccheda hyphens, quoted as printed)
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.
"""
import ast, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:\-–—0-9०-९!,;.‘’'“”()\[\]]", "", t)


def _lines(f):
    d = json.load(open(os.path.join(SRC, f), encoding="utf8"))
    l = d["lines"]
    return " ".join(l if isinstance(l, list) else ast.literal_eval(l))


W = {}
_su = json.load(open(os.path.join(SRC, "sushruta.sharira.sa-wikisource.json"), encoding="utf8"))["chapters"]
for k in ("4", "5", "6", "7", "8", "9"):
    W[f"su{k}"] = _norm(_su[k])
W["susu35"] = _norm(json.load(open(os.path.join(SRC, "sushruta.sutra.35.sa-wikisource.json"), encoding="utf8"))["text"])
W["chsha7"] = _norm(json.load(open(os.path.join(SRC, "charaka.sharira.sa-wikisource.json"), encoding="utf8"))["chapters"]["7"]) \
    + "#" + _norm(_lines("charaka.sharira.07.carakasamhitaonline.json"))
W["chvi5"] = _norm(_lines("charaka.vimana.05.carakasamhitaonline.json"))
W["chvi8"] = _norm(_lines("charaka.vimana.08.carakasamhitaonline.json"))
W["chsu8"] = _norm(_lines("charaka.sutra.08.carakasamhitaonline.json"))
W["chsu30"] = _norm(_lines("charaka.sutra.30.carakasamhitaonline.json"))
for n in (3, 4):
    W[f"ah{n}"] = _norm(json.load(open(os.path.join(SRC, f"ashtanga.hridaya.sharira.0{n}.sa-wikisource.json"), encoding="utf8"))["text"])

BOOK = {"su": "सु. शा.", "susu": "सु. सू.", "chsha": "च. शा.", "chvi": "च. वि.", "chsu": "च. सू.", "ah": "अ. हृ. शा."}


def ref(src, num):
    book = BOOK[re.sub(r"\d", "", src)]
    ch = re.sub(r"\D", "", src)
    return f"{book} {ch}/{num}".translate(DIGITS)


def shloka(src, num, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in W[src], (src, num, l)
    head = ref(src, num) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)
