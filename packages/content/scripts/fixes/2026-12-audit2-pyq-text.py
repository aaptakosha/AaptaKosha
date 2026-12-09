"""Audit 2 (Dec 2026): AIAPGET PYQ text clean-up. Idempotent.

1. Obvious misspellings that are in NTA's own paper are kept verbatim and marked "[sic]" right after the word.
   Meaning, keys, option order and ids are untouched.
2. Tesseract read the Hindi instruction block as Latin letters in twelve 2022 prompts ("Ae at ees feu mee :").
   That garbage is an extraction artefact, not paper text: it is cut from the end of the prompt, and three
   garbled Devanagari glosses in 2022 P1 q045 ("(afeacard)" etc.) are removed.
3. "eastem" (2022 P1 q054, in the prompt or an option) is the classic OCR rn→m misread of "eastern"; corrected, not [sic].

Usage: python3 packages/content/scripts/fixes/2026-12-audit2-pyq-text.py
"""
import glob, json, os, re

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")

# word as it stands in the paper (case-sensitive regex, whole word) -> files it is expected in
SIC = [
    "approrpriate", "Ashantga", "admistered", "accomodative", "Adepocere", "adepocere", "commense",
    "depect", "Erruption", "Gynacium", "Homoepathy", "Milliare", "Motling", "Oxydation",
    "persistantly", "Premordial", "augustifolia",
]

GARBLED_TAIL = {
    "aiapget.2022.ayurveda.01": ["q004", "q008", "q045", "q059"],
    "aiapget.2022.ayurveda.02": ["q064", "q066", "q069", "q075", "q087", "q102", "q108", "q115"],
}
GARBLED_GLOSS = {"aiapget.2022.ayurveda.01.q045": [" (afeacard)", " (fawafeacaie)", " (HeT@4ed)"]}
OCR_FIX = {"eastem": "eastern"}


def sic(text: str, counts: dict) -> str:
    for w in SIC:
        pat = re.compile(r"\b" + re.escape(w) + r"\b(?! \[sic\])")
        text, n = pat.subn(w + " [sic]", text)
        counts[w] = counts.get(w, 0) + n
    return text


def main():
    counts, cut, ocr = {}, [], 0
    for path in sorted(glob.glob(os.path.join(ROOT, "data/assessments/aiapget.*.json"))):
        raw = open(path, encoding="utf-8").read()
        d = json.loads(raw)
        aid = d["content_id"]
        for q in d["questions"]:
            short = q["question_id"].rsplit(".", 1)[1]
            p = q["prompt_hi"]
            if short in GARBLED_TAIL.get(aid, []):
                m = list(re.finditer(r"given below\s*[:.]", p))
                if m and p[m[-1].end():].strip():
                    p = p[: m[-1].end()].rstrip()
                    cut.append(q["question_id"])
            for g in GARBLED_GLOSS.get(q["question_id"], []):
                p = p.replace(g, "")
            for bad, good in OCR_FIX.items():
                p, n = re.subn(r"\b" + bad + r"\b", good, p)
                ocr += n
            q["prompt_hi"] = sic(p, counts)
            for o in q["options"]:
                t = o["text_hi"]
                for bad, good in OCR_FIX.items():
                    t, n = re.subn(r"\b" + bad + r"\b", good, t)
                    ocr += n
                o["text_hi"] = sic(t, counts)
        out = json.dumps(d, ensure_ascii=False, indent=2) + ("\n" if raw.endswith("\n") else "")
        if out != raw:
            open(path, "w", encoding="utf-8").write(out)
    print("sic:", {k: v for k, v in counts.items() if v})
    print("garbled tail cut:", cut)
    print("ocr fixes:", ocr)


if __name__ == "__main__":
    main()
