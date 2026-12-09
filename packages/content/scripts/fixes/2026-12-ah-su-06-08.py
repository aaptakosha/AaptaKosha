#!/usr/bin/env python3
"""Ashtanga Hridaya Sutrasthana 6 (अन्नस्वरूपविज्ञानीय) and 8 (मात्राशितीय) as samhita chapters.

Sanskrit: Sanskrit Wikisource, अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः ६ (rev 70935) and ८ (rev 70939),
snapshots in sources/ashtanga.hridaya.sutra.06|08.sa-wikisource.json (Das–Emmerick text).
Cross-check witnesses: GRETIL Aṣṭāṅgahṛdayasūtra (Das & Emmerick; excerpt in
sources/ashtanga.hridaya.sutra.06-08.gretil.txt) — identical to Wikisource after normalisation —
and e-Vāgbhaṭa (sources/ashtanga.hridaya.sutra.06-08.e-vagbhata.json).

Changes to the witness text:
  * spacing only: compound hyphens and sandhi word-gaps closed up (close());
  * 6.42: encoding artefact "एकयोनीō̃ लघून्" (also in GRETIL) -> "एकयोनींल्लघून्" (e-Vāgbhaṭa ekayonīṃl laghūn);
  * 8.55: the witness numbers the closing stanza 55ab / 55c / 55d / 55e / 55f ('55अब्' etc. are a
    transliteration artefact); kept as 55ab (half verse) + 55 (c–f).
Every other oddity is kept and listed in review/content-review.md.

Hindi अनुवाद (every verse, incl. the witness's '+' supplementary lines), units, tiers, the
important-verse layers (पदच्छेद, अन्वय, शब्दार्थ, भावार्थ, 🩺 box, exam cue) and the curriculum
meaning_en lines are AaptaKosha editorial, AI-drafted Dec 2026 — ah_su6_data.py, ah_su8_data.py.

The curriculum chapters ncism.y1.ayug-sa1.ah-su-6/-8 are realigned to this text (the old
unsourced Su 6 text had slipped by half a verse from v26); '+' lines go to supplementary_verses.

Usage: python3 packages/content/scripts/fixes/2026-12-ah-su-06-08.py
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data")
sys.path.insert(0, HERE)
import ah_su6_data, ah_su8_data  # noqa: E402

D2A = str.maketrans("०१२३४५६७८९", "0123456789")
A2D = str.maketrans("0123456789", "०१२३४५६७८९")
VOW = {"अ": "", "आ": "ा", "इ": "ि", "ई": "ी", "उ": "ु", "ऊ": "ू", "ऋ": "ृ", "ॠ": "ॄ", "ऌ": "ॢ", "ए": "े", "ऐ": "ै", "ओ": "ो", "औ": "ौ"}
LABEL_FIX = {"55अब्": "55ab", "55च्": "55c", "55द्": "55d", "55ए": "55e"}
ENCODING_FIX = {"एकयोनीō̃ लघून्": "एकयोनींल्लघून्"}

CHAPTERS = [
    dict(no=6, rev="70935", data=ah_su6_data, sec_name="अन्नस्वरूपविज्ञानीय", cur="ncism.y1.ayug-sa1.ah-su-6"),
    dict(no=8, rev="70939", data=ah_su8_data, sec_name="मात्राशितीय", cur="ncism.y1.ayug-sa1.ah-su-8"),
]


def close(s):
    """Spacing-only normalisation of the Das–Emmerick hyphenated text."""
    s = re.sub("\u094d[\\s-]*([" + "".join(VOW) + "])", lambda m: VOW[m.group(1)], s)
    s = re.sub("\u094d[\\s-]+", "\u094d", s)
    s = re.sub(r"\s+ऽ", "ऽ", s)
    s = s.replace("-", "")
    return re.sub(r"\s+", " ", s).strip()


def parse(wikitext):
    body = wikitext.split("}}", 1)[1]
    out, cur = [], []
    for line in body.split("\n"):
        if "<br>" not in line:
            continue
        s = line.replace("<br>", "").strip()
        if not s:
            continue
        cur.append(s)
        m = re.search(r"॥\s*([^॥]+?)\s*॥\s*$", s)
        if m:
            lab = m.group(1).translate(D2A)
            lab = LABEL_FIX.get(lab, lab)
            out.append((lab, [re.sub(r"\s*॥[^॥]+॥\s*$", "", x).rstrip(" ।") for x in cur]))
            cur = []
    assert not cur, cur
    return out


def fix(s):
    for a, b in ENCODING_FIX.items():
        s = s.replace(a, b)
    return s


def verses_of(ch):
    src = json.load(open(os.path.join(HERE, "sources", f"ashtanga.hridaya.sutra.{ch['no']:02d}.sa-wikisource.json"), encoding="utf8"))
    raw = parse(src["text"])
    out = []
    for lab, lines in raw:
        if lab in ("55c", "55d", "55e", "55f"):
            if out[-1][0] != "55":
                out.append(("55", []))
            out[-1] = ("55", out[-1][1] + lines)
        else:
            out.append((lab, lines))
    return [(lab, [fix(close(x)) for x in lines]) for lab, lines in out]


def vid(cid, lab):
    m = re.fullmatch(r"(\d+)(?:\.(\d+))?\+(\d+)", lab)
    if m:
        mid = f"-{m.group(2)}" if m.group(2) else ""
        return f"{cid}.{int(m.group(1)):03d}{mid}-p{m.group(3)}"
    m = re.fullmatch(r"(\d+)(ab)?", lab)
    return f"{cid}.{int(m.group(1)):03d}" + ("-ab" if m.group(2) else "")


def build(ch):
    d = ch["data"]
    cid = f"ashtanga.hridaya.sutra.{ch['no']:02d}"
    rev = ch["rev"]
    raw = verses_of(ch)
    labels = [l for l, _ in raw]
    assert set(labels) == set(d.ANUVAD), (cid, set(labels) ^ set(d.ANUVAD))
    unit_of = {}
    for title, _, labs in d.UNITS:
        for l in labs:
            assert l not in unit_of, l
            unit_of[l] = title
    assert set(unit_of) == set(labels), (cid, set(unit_of) ^ set(labels))
    verses = []
    for lab, lines in raw:
        supp = "+" in lab
        kind = "supplementary" if supp else ("half_verse" if lab.endswith("ab") else "verse")
        sa = " । ".join(lines) + (" ।" if lab.endswith("ab") else f" ॥ {lab.translate(A2D)} ॥")
        v = {
            "verse_id": vid(cid, lab), "label": lab, "kind": kind, "section_hi": unit_of[lab], "sanskrit": sa,
            "anuvad_hi": d.ANUVAD[lab],
            "source_locator": f"अ. हृ. सू. {ch['no']}/{lab} (Sanskrit Wikisource rev. {rev}; GRETIL Das–Emmerick)",
            "verification_status": f"sanskrit_source_verified_sa_wikisource_rev{rev}_gretil_match; anuvad_ai_drafted_2026_12",
        }
        imp = d.IMPORTANT.get(lab)
        if imp:
            v["tier"] = "important"
            v["padaccheda_sa"] = imp["pc"]
            v["anvaya_sa"] = imp["an"]
            v["shabdartha"] = [{"pada": p, "artha_hi": a} for p, a in imp["sh"]]
            v["bhavartha_hi"] = imp["bh"]
            v["tika"] = [
                {"commentary_id": "aaptakosha-clinical", "label_hi": "🩺 आधुनिक सहसम्बन्ध (CLINICAL)", "author": "AaptaKosha editorial", "text_hi": imp["clin"]},
                {"commentary_id": "aaptakosha-note", "label_hi": "परीक्षा-संकेत", "author": "AaptaKosha editorial", "text_hi": imp["exam"]},
            ]
        else:
            v["tier"] = "unimportant"
        if ch["no"] == 6 and lab in ("13", "16+1", "42"):
            v["quality_flags"] = ["reading_doubtful_see_review"] if lab != "42" else ["encoding_artefact_repaired_see_review"]
        verses.append(v)
    ids = {v["label"]: v["verse_id"] for v in verses}
    units = []
    for i, (title, summary, labs) in enumerate(d.UNITS, 1):
        units.append({"unit_id": f"{cid}.unit-{i:02d}", "title_hi": title, "summary_hi": summary,
                      "range": f"{labs[0]}–{labs[-1]}", "verse_ids": [ids[l] for l in labs]})
    numbered = [l for l in labels if "+" not in l]
    notes = [
        f"Sanskrit verbatim from Sanskrit Wikisource rev. {rev} (अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः {str(ch['no']).translate(A2D)}, Das–Emmerick text); only compound hyphens and sandhi word-gaps closed up"
        + (" and one encoding artefact repaired (6.42)." if ch["no"] == 6 else "; the closing stanza (witness 55ab–55f) is kept as 55ab + 55.")
        + " GRETIL (Das & Emmerick) matches the Wikisource text; e-Vāgbhaṭa consulted for doubtful readings (see the expert review list).",
        f"{len(numbered)} numbered verse units plus {len(labels) - len(numbered)} supplementary ('+') lines of the witness, all with Hindi अनुवाद. Printed editions may number verses differently.",
        "Hindi अनुवाद, units, tiers, padaccheda/anvaya/shabdartha/bhavartha, 🩺 clinical boxes and exam cues: AaptaKosha editorial, AI-drafted Dec 2026, expert review pending. Classical dietetic/therapeutic statements are academic content, not self-treatment advice.",
    ]
    doc = {
        "schema_version": 1, "content_id": cid, "kind": "samhita_chapter", "text_id": "ashtanga-hridaya",
        "text_title_hi": "अष्टाङ्गहृदय", "section_id": "sutrasthana", "section_title_hi": "सूत्रस्थान",
        "chapter_no": ch["no"], "title_hi": d.TITLE_HI, "title_sa": d.TITLE_SA, "title_en": d.TITLE_EN,
        "completeness": "full", "academic_only": True, "curriculum_refs": ["AyUG-SA1"],
        "sources": [
            {"name": f"Sanskrit Wikisource — अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः {str(ch['no']).translate(A2D)} (rev. {rev})",
             "url": f"https://sa.wikisource.org/w/index.php?oldid={rev}", "role": "Sanskrit text (primary witness)"},
            {"name": "GRETIL — Vāgbhaṭa: Aṣṭāṅgahṛdayasūtra (R. P. Das & R. E. Emmerick)",
             "url": "http://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_vAgbhaTa-aSTAGgahRdayasUtra.xml", "role": "cross-check witness"},
            {"name": "e-Vāgbhaṭa (Sushruta Project eTexts)",
             "url": {6: "https://sushrutaproject.github.io/eTexts/eHrdaya/sutrasthana/06-annasvarupavijnaniyadhyayah/",
                     8: "https://sushrutaproject.github.io/eTexts/eHrdaya/sutrasthana/08-matrasitiyadhyayo-stamah/"}[ch["no"]],
             "role": "cross-check witness for doubtful readings"},
        ],
        "editorial_notes": notes, "units": units, "verses": verses, "study_aids": d.STUDY_AIDS,
    }
    path = os.path.join(DATA, "samhita", "ashtanga-hridaya", cid + ".json")
    dump(path, doc)
    prov = {
        "content_id": cid,
        "build_script": "packages/content/scripts/fixes/2026-12-ah-su-06-08.py",
        "editorial_data": f"packages/content/scripts/fixes/ah_su{ch['no']}_data.py",
        "source_snapshots": [
            f"packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.{ch['no']:02d}.sa-wikisource.json",
            "packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.06-08.gretil.txt",
            "packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.06-08.e-vagbhata.json",
        ],
        "sanskrit_policy": "verbatim from the primary witness; spacing-only normalisation plus the documented encoding repair",
        "verse_count": {"numbered": len(numbered), "supplementary": len(labels) - len(numbered), "entries": len(verses)},
        "important_verses": sum(v["tier"] == "important" for v in verses),
        "editorial_layers": "AaptaKosha editorial, AI-drafted Dec 2026, expert review pending",
        "review_log": "packages/content/review/content-review.md",
    }
    dump(os.path.join(DATA, "provenance", cid + ".json"), prov)
    realign_curriculum(ch, raw, d)
    return cid, doc


def realign_curriculum(ch, raw, d):
    path = os.path.join(DATA, "curriculum", "chapters", ch["cur"] + ".json")
    cur = json.load(open(path, encoding="utf8"))
    text = {}
    for lab, lines in raw:
        key = "55" if lab in ("55ab", "55") and ch["no"] == 8 else lab
        text[key] = (text[key] + " । " if key in text else "") + " । ".join(lines)
    old = {v["label"]: v for v in cur["verses"]}
    verses, supp, last = [], [], None
    for lab, _ in raw:
        if ch["no"] == 8 and lab == "55ab":
            continue
        if "+" in lab:
            after = lab.split("+")[0].split(".")[0]
            supp.append({"verse_id": f"{ch['cur']}.s{lab.replace('.', '-').replace('+', '-')}", "label": lab, "after_label": after,
                         "sanskrit": text[lab],
                         "note": "Wikisource-पाठ में यह पूरक पंक्ति मिलती है; हिन्दी अनुवाद संहिता-पाठ (reader) में है।"})
            continue
        assert lab in old, (ch["cur"], lab)
        verses.append({"verse_id": old[lab]["verse_id"], "label": lab, "sanskrit": text[lab], "meaning_en": d.MEANING_EN[lab]})
        last = lab
    assert len(verses) == len(cur["verses"]), (len(verses), len(cur["verses"]))
    cur["verses"] = verses
    if supp:
        cur["supplementary_verses"] = supp
    cur["samhita_ref"] = f"ashtanga.hridaya.sutra.{ch['no']:02d}"
    cur["source_basis"] = {
        "sanskrit": f"Sanskrit Wikisource rev. {ch['rev']} (Das–Emmerick), via the samhita file ashtanga.hridaya.sutra.{ch['no']:02d}; realigned 9 Dec 2026",
        "meaning_en": "AaptaKosha editorial, AI-drafted Dec 2026",
    }
    dump(path, cur)


def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def register(docs):
    rp = os.path.join(DATA, "registry.json")
    reg = json.load(open(rp, encoding="utf8"))
    mine = {cid for cid, _ in docs}
    ents = [e for e in reg["entries"] if e["content_id"] not in mine]
    for cid, d in docs:
        new = {"content_id": cid, "kind": "samhita_chapter", "path": f"samhita/ashtanga-hridaya/{cid}.json",
               "title_hi": d["title_hi"], "title_en": d["title_en"], "text_id": "ashtanga-hridaya", "section_id": "sutrasthana",
               "chapter_no": d["chapter_no"], "subject_ids": ["AyUG-SA1"], "completeness": d["completeness"],
               "provenance_path": f"provenance/{cid}.json", "order": d["chapter_no"]}
        ah = [i for i, e in enumerate(ents) if e["kind"] == "samhita_chapter" and e.get("text_id") == "ashtanga-hridaya"
              and e.get("section_id") == "sutrasthana" and e.get("chapter_no", 0) < d["chapter_no"]]
        ents.insert(max(ah) + 1, new)
    reg["entries"] = ents
    with open(rp, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    docs = [build(ch) for ch in CHAPTERS]
    register(docs)
    for cid, d in docs:
        print(cid, d["completeness"], len(d["verses"]), "verses,", sum(v.get("tier") == "important" for v in d["verses"]), "important")
