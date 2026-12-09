#!/usr/bin/env python3
"""Ashtanga Hridaya Sutrasthana 9-12 into the samhita reader (8 Dec 2026).

Sanskrit: verbatim from the saved Sanskrit Wikisource witnesses
(scripts/fixes/sources/ashtanga.hridaya.sutra.NN.sa-wikisource.json, revs 70940/70942/70943/70945),
cross-checked verse by verse against GRETIL (Das & Emmerick; sources/ashtanga.hridaya.sutra.09-12.gretil.txt).
The witness prints compounds with hyphens and split sandhi; we only close those gaps (spacing-only:
hyphen removed, a space after a virama closed, a virama + independent vowel written as the matra,
a space before avagraha closed). Variant-reading lines are kept in the source file, not in the reader.
One encoding artefact is repaired: 12.62 'ताō̃ ' (= tāṃl) -> 'तांल्' (see content-review.md).

Hindi anuvad, tiers and study layers: scripts/fixes/ah_su_09_12_data_{1..4}.py (AaptaKosha editorial, AI-drafted).
Also rewrites the curriculum layer's meaning_en for AH Su 9, 10, 12 (template text before) and registers the
chapters + provenance. Re-run safe: rebuilds the four chapter files and their registry entries.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ah_su_09_12_data_1 import CH9  # noqa: E402
from ah_su_09_12_data_2 import CH10  # noqa: E402
from ah_su_09_12_data_3 import CH11  # noqa: E402
from ah_su_09_12_data_4 import CH12, MEANING_EN  # noqa: E402

PKG = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(PKG, "data")
SRC = os.path.join(HERE, "sources")
CHAPTERS = {9: CH9, 10: CH10, 11: CH11, 12: CH12}

D2A = str.maketrans("०१२३४५६७८९", "0123456789")
A2D = str.maketrans("0123456789", "०१२३४५६७८९")
VM = {"अ": "", "आ": "ा", "इ": "ि", "ई": "ी", "उ": "ु", "ऊ": "ू", "ऋ": "ृ", "ॠ": "ॄ", "ए": "े", "ऐ": "ै", "ओ": "ो", "औ": "ौ"}
IV = "[अआइईउऊऋॠएऐओऔ]"
# Witness labels mangled by its own transliteration (GRETIL 28ū̆ = "28½", 78ab/c/d/e/f).
LABEL_FIX = {"28ऊ̆": "28-1/2", "78अब्": "78ab", "78च्": "78c", "78द्": "78d", "78ए": "78e", "78f": "78f"}
SUPPLEMENTARY = {"26+1", "39.1+1", "39.1+2", "39.1+3", "40+1", "31+1"}  # Das-Emmerick extra verses, absent from the 1939 Nirnayasagar text
DOUBTFUL = {(9, "8"), (10, "24"), (11, "12"), (12, "11"), (12, "50"), (12, "62")}


def close_gaps(t):
    t = t.replace("ताō̃ ", "तांल्")  # 12.62 encoding repair (tāṃl lakṣayed)
    t = t.replace("-", "")
    t = re.sub(r"(?<!म)्\s+", "्", t)
    t = re.sub(r"म्\s+(?=" + IV + ")", "म्", t)
    t = re.sub(r"्(" + IV + ")", lambda m: VM[m.group(1)], t)
    t = re.sub(r"\s+ऽ", "ऽ", t)
    return re.sub(r"[ \t]+", " ", t).strip()


def parse_witness(n):
    w = json.load(open(os.path.join(SRC, f"ashtanga.hridaya.sutra.{n:02d}.sa-wikisource.json"), encoding="utf8"))
    verses, cur, pend = [], [], False
    for line in w["text"].split("\n"):
        line = line.strip()
        if pend and line and "<br>" not in line:  # a variant line broken over two lines (11.41dv)
            pend = False
            continue
        pend = False
        if not line or line.startswith(("{{", "|", "}}", "अध्यायः")):
            continue
        if re.match(r"^[०-९]+\.\S*v ", line):
            pend = line.endswith("v")
            continue
        line = line.replace("<br>", "").strip()
        m = re.search(r"॥ ([^॥]+) ॥$", line)
        if m:
            cur.append(line[: m.start()].strip())
            lab = m.group(1).translate(D2A)
            verses.append({"label": LABEL_FIX.get(lab, lab), "src_label": m.group(1), "lines": cur})
            cur = []
        else:
            cur.append(line)
    assert not cur, (n, cur)
    out = []
    for v in verses:
        lines = [re.sub(r"\s*।\s*$", " ।", close_gaps(x)) for x in v["lines"]]
        v["lines"] = lines
        out.append(v)
    if n == 12:  # 78ab is the half-line closing the count; 78c-f is one four-pada closing verse
        tail = [v for v in out if v["label"] in ("78c", "78d", "78e", "78f")]
        out = [v for v in out if v not in tail]
        out[-1]["label"] = "78"
        out.append({"label": "78-1/2", "src_label": "७८c–f", "lines": [x for v in tail for x in v["lines"]]})
    return w, out


def slug(label):
    if label == "28-1/2":
        return "28-half"
    if label == "78-1/2":
        return "78-half"
    parts = re.split(r"[.+]", label)
    return "-".join([parts[0].zfill(2)] + parts[1:])


def build(n):
    ch = CHAPTERS[n]
    w, vs = parse_witness(n)
    cid = f"ashtanga.hridaya.sutra.{n:02d}"
    rev = w["revision"]
    labels = [v["label"] for v in vs]
    assert set(labels) == set(ch["anuvad"]), (n, set(labels) ^ set(ch["anuvad"]))
    unit_of = {}
    for i, (t, s, ls) in enumerate(ch["units"], 1):
        for lab in ls:
            assert lab not in unit_of, (n, lab)
            unit_of[lab] = (i, t)
    assert set(unit_of) == set(labels), (n, set(unit_of) ^ set(labels))
    verses = []
    for v in vs:
        lab = v["label"]
        num = lab if re.fullmatch(r"\d+", lab) else v["src_label"]
        num = num.translate(A2D) if re.fullmatch(r"\d+", num) else num
        num = {"28-1/2": "२८½", "78-1/2": "७८½"}.get(lab, num)
        text = "\n".join(v["lines"]) + f" ॥ {num} ॥"
        kind = "supplementary" if lab in SUPPLEMENTARY else ("half_verse" if lab in ("28-1/2", "78") else "verse")
        rec = {
            "verse_id": f"{cid}.{slug(lab)}",
            "label": lab,
            "kind": kind,
            "section_hi": unit_of[lab][1],
            "sanskrit": text,
            "anuvad_hi": ch["anuvad"][lab],
            "source_locator": f"अष्टाङ्गहृदय, सूत्रस्थान {n}, श्लोक {lab} (Sanskrit Wikisource rev. {rev}; GRETIL Das–Emmerick cross-checked)",
            "verification_status": f"sanskrit_source_verified_sa_wikisource_rev{rev}_gretil; anuvad_ai_drafted_2026_12",
        }
        flags = []
        if lab in SUPPLEMENTARY:
            flags.append("extra_verse_not_in_1939_edition_see_review")
        if (n, lab) in DOUBTFUL:
            flags.append("reading_doubtful_see_review")
        if flags:
            rec["quality_flags"] = flags
        imp = ch["important"].get(lab)
        if imp:
            rec.update({
                "tier": "important",
                "padaccheda_sa": imp["pc"],
                "anvaya_sa": imp["an"],
                "shabdartha": [{"pada": p, "artha_hi": a} for p, a in imp["sa"]],
                "bhavartha_hi": imp["bh"],
                "tika": [
                    {"commentary_id": "aaptakosha-note", "label_hi": "अध्ययन-टिप्पणी", "author": "AaptaKosha editorial", "text_hi": imp["note"]},
                    {"commentary_id": "aaptakosha-clinical", "label_hi": "🩺 क्लिनिकल / आधुनिक सन्दर्भ", "author": "AaptaKosha editorial", "text_hi": imp["clin"]},
                ],
            })
        else:
            rec["tier"] = "unimportant"
        verses.append(rec)
    units = []
    for i, (t, s, ls) in enumerate(ch["units"], 1):
        units.append({
            "unit_id": f"{cid}.unit-{i:02d}",
            "title_hi": t,
            "summary_hi": s,
            "range": f"{ls[0]}–{ls[-1]}" if len(ls) > 1 else ls[0],
            "verse_ids": [f"{cid}.{slug(lab)}" for lab in ls],
        })
    notes = [
        f"Sanskrit verbatim from Sanskrit Wikisource rev. {rev} (Das–Emmerick text with hyphenated compounds); only spacing closed up (hyphens, split sandhi, virama + vowel written as matra). Cross-checked verse by verse against GRETIL (Das & Emmerick): no textual difference. Doubtful readings are flagged and listed in content-review.md with the 1939 Nirṇayasāgara (e-Vāgbhaṭa) reading.",
        "Verse numbers follow the witness. Verses labelled like 26+1 or 39.1+1 are extra verses of the Das–Emmerick text that are absent from the 1939 Nirṇayasāgara edition; they are kept, marked 'supplementary'. The adhyāya-opening prose line and colophon are not in the witness and are not added.",
        "Hindi अनुवाद, units, tiers, पदच्छेद/अन्वय/शब्दार्थ/भावार्थ, अध्ययन-टिप्पणी and 🩺 clinical notes: AaptaKosha editorial, AI-drafted Dec 2026, expert review pending. Translator's additions are in [square brackets]. Sarvāṅgasundarī/Āyurvedarasāyana translation for unimportant verses is not yet added.",
    ]
    if n == 12:
        notes.append("The curriculum layer (ncism.y1.ayug-sa1.ah-su-12) groups and numbers lines differently (pitta/kapha subtypes split, 74-77 missing, +4 offset from 44); this file follows the witness numbering.")
    doc = {
        "schema_version": 1,
        "content_id": cid,
        "kind": "samhita_chapter",
        "text_id": "ashtanga-hridaya",
        "text_title_hi": "अष्टाङ्गहृदय",
        "section_id": "sutrasthana",
        "section_title_hi": "सूत्रस्थान",
        "chapter_no": n,
        "title_hi": ch["title_hi"],
        "title_sa": ch["title_sa"],
        "title_en": ch["title_en"],
        "completeness": "full",
        "curriculum_refs": ["AyUG-SA1"],
        "sources": [
            {"name": f"Sanskrit Wikisource — अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः {str(n).translate(A2D)} (rev. {rev})", "url": f"https://sa.wikisource.org/w/index.php?oldid={rev}", "role": "Sanskrit text (primary witness)"},
            {"name": "GRETIL — Vāgbhaṭa: Aṣṭāṅgahṛdayasūtra (R. P. Das & R. E. Emmerick)", "url": "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_vAgbhaTa-aSTAGgahRdayasUtra.txt", "role": "cross-check witness"},
            {"name": "e-Vāgbhaṭa — 1939 Nirṇayasāgara edition with Sarvāṅgasundarī and Āyurvedarasāyana", "url": "https://sushrutaproject.github.io/eTexts/eHrdaya/sutrasthana/", "role": "second witness for doubtful readings only"},
        ],
        "editorial_notes": notes,
        "units": units,
        "verses": verses,
    }
    path = os.path.join(DATA, "samhita", "ashtanga-hridaya", f"{cid}.json")
    with open(path, "w", encoding="utf8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")
    prov = {
        "content_id": cid,
        "built_by": "packages/content/scripts/fixes/2026-12-ah-su-09-12.py (8 Dec 2026)",
        "sanskrit_witness": {"name": "Sanskrit Wikisource", "page": w["url"], "revision": rev, "revision_timestamp": w.get("revision_timestamp"), "saved_copy": f"scripts/fixes/sources/ashtanga.hridaya.sutra.{n:02d}.sa-wikisource.json"},
        "cross_checks": [
            {"witness": "GRETIL Das & Emmerick", "saved_copy": "scripts/fixes/sources/ashtanga.hridaya.sutra.09-12.gretil.txt", "result": "identical verse text (ignoring hyphens/spaces); only GRETIL line-wrapping artefacts at 11.41dv and 12.78"},
            {"witness": "e-Vāgbhaṭa (1939 Nirṇayasāgara)", "saved_copy": "scripts/fixes/sources/ashtanga.hridaya.sutra.09-12.e-vagbhata.txt", "result": "used for doubtful readings only; see review/content-review.md"},
        ],
        "normalisation": "spacing only: hyphens removed, gaps after virama and before avagraha closed, virama + independent vowel written as matra; 12.62 'ताō̃' encoding artefact repaired to 'तांल्'",
        "curriculum_comparison": f"compared with data/curriculum/chapters/ncism.y1.ayug-sa1.ah-su-{n}.json (unsourced); differences in review/content-review.md",
        "verse_count": len(verses),
        "important_count": sum(v["tier"] == "important" for v in verses),
        "editorial": "Hindi anuvad and study layers: AaptaKosha editorial, AI-drafted Dec 2026, expert review pending",
    }
    with open(os.path.join(DATA, "provenance", f"{cid}.json"), "w", encoding="utf8") as f:
        json.dump(prov, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return cid, doc


def register(docs):
    rp = os.path.join(DATA, "registry.json")
    reg = json.load(open(rp, encoding="utf8"))
    new_ids = {cid for cid, _ in docs}
    ents = [e for e in reg["entries"] if e["content_id"] not in new_ids]
    new = [{
        "content_id": cid, "kind": "samhita_chapter", "path": f"samhita/ashtanga-hridaya/{cid}.json",
        "title_hi": d["title_hi"], "title_en": d["title_en"], "text_id": "ashtanga-hridaya", "section_id": "sutrasthana",
        "chapter_no": d["chapter_no"], "subject_ids": ["AyUG-SA1"], "completeness": d["completeness"],
        "provenance_path": f"provenance/{cid}.json", "order": d["chapter_no"],
    } for cid, d in docs]
    # keep Ashtanga Hridaya chapters together, in chapter order
    ah = [i for i, e in enumerate(ents) if e["kind"] == "samhita_chapter" and e.get("text_id") == "ashtanga-hridaya"]
    idx = max(ah) + 1
    ents = ents[:idx] + new + ents[idx:]
    reg["entries"] = ents
    with open(rp, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")


def curriculum():
    for n, means in MEANING_EN.items():
        p = os.path.join(DATA, "curriculum", "chapters", f"ncism.y1.ayug-sa1.ah-su-{n}.json")
        d = json.load(open(p, encoding="utf8"))
        allv = d["verses"] + d.get("supplementary_verses", [])
        labs = [v["label"] for v in allv]
        assert set(labs) == set(means), (n, set(labs) ^ set(means))
        for v in allv:
            v["meaning_en"] = means[v["label"]]
        d["samhita_ref"] = f"ashtanga.hridaya.sutra.{n:02d}"
        with open(p, "w", encoding="utf8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")


if __name__ == "__main__":
    docs = [build(n) for n in CHAPTERS]
    register(docs)
    curriculum()
    for cid, d in docs:
        print(cid, d["completeness"], len(d["verses"]), "verses,", sum(v["tier"] == "important" for v in d["verses"]), "important")
