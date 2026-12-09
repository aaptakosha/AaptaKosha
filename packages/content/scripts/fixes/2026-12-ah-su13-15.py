"""AH Sutrasthana 13 (Doshopakramaniya), 14 (Dvividhopakramaniya), 15 (Shodhanadiganasangraha) into the samhita reader,
plus Su 4 text fixes (v7, v16, v32, v34) and importance tiers for Su 1-4.

Sanskrit: Sanskrit Wikisource revs 70766 (Su 4), 70946 (13), 70948 (14), 70949 (15) — the Das–Emmerick transcription —
saved under sources/ashtanga.hridaya.sutra.NN.sa-wikisource.json. Wikisource mixes variant-reading lines (and their
continuation lines) into the text and prints Su 15/43, 45 as four numbered quarter-lines, so verse boundaries follow
GRETIL (same Das–Emmerick transcription, excerpt saved as sources/ashtanga.hridaya.sutra.04-13-15.gretil.txt).
sources/ashtanga.hridaya.sutra.04-13-15.verses.json holds the GRETIL verses in Devanagari; this script asserts that
every verse (each quarter-line, for 15/43 and 45) occurs letter-for-letter (ignoring spaces, hyphens, dandas, avagraha) in the Wikisource main text, then
applies spacing-only normalisation (compound hyphens and split-sandhi gaps closed).
Rebuild that file (needs `pip install indic_transliteration`): python3 scripts/fixes/2026-12-ah-su13-15.py --rebuild-verses

Hindi anuvad / vyakhya / important-shloka layers / English meanings: AaptaKosha editorial, AI-drafted Dec 2026
(ah_su13_data.py, ah_su14_data.py, ah_su15_data.py, ah_su01_04_tiers.py).
Run from packages/content: python3 scripts/fixes/2026-12-ah-su13-15.py
"""
import importlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
DATA = HERE.parents[1] / "data"
SRC = HERE / "sources"
GRETIL = SRC / "ashtanga.hridaya.sutra.04-13-15.gretil.txt"
VERSES = SRC / "ashtanga.hridaya.sutra.04-13-15.verses.json"
DEV = "०१२३४५६७८९"
A2D = str.maketrans("0123456789", DEV)
MAT = {"अ": "", "आ": "ा", "इ": "ि", "ई": "ी", "उ": "ु", "ऊ": "ू", "ऋ": "ृ", "ॠ": "ॄ", "ए": "े", "ऐ": "ै", "ओ": "ो", "औ": "ौ"}
CH = {4: "४", 13: "१३", 14: "१४", 15: "१५"}


def close(s):
    """Spacing-only normalisation of the Das–Emmerick text."""
    s = re.sub(r"-\s+-", "", s)  # compound running across a quarter-line break
    s = s.replace("-", "")
    s = re.sub(r"्\s+(?=[^\s।॥])", "्", s)
    s = re.sub(r"\s+ऽ", "ऽ", s)
    s = re.sub("्([अआइईउऊऋॠएऐओऔ])", lambda m: MAT[m.group(1)], s)
    s = re.sub(r"\s*।\s*", " । ", s)
    s = re.sub(r"\s*॥\s*", " ॥ ", s)
    return re.sub(r"\s+", " ", s).strip()


def letters(t):
    return re.sub(r"[^\u0900-\u0963\u0970-\u097f]|[।॥]", "", t).replace("ऽ", "")


def rebuild_verses():
    from indic_transliteration import sanscript
    text = GRETIL.read_text()
    out = {}
    for n in CH:
        part = text.split(f"===== Sūtrasthāna adhyāya {n} =====", 1)[1].split("=====", 1)[0]
        main = [l.strip() for l in part.split("\n") if l.strip() and not l[0].isspace() and not re.match(r"^\d+\.\d", l) and "|" in l]
        vs = []
        for m in re.finditer(r"(.*?)\|\|\s*([0-9]+(?:\.[0-9]+)?(?:\+[0-9]+)?[a-f]?)\s*\|\|", " ".join(main)):
            lab, iast = m.group(2), m.group(1).strip()
            q = re.match(r"^(\d+)([a-f])$", lab)
            if q and vs and vs[-1]["label"] == q.group(1):
                vs[-1]["gretil_iast"].append(iast); continue
            vs.append({"label": q.group(1) if q else lab, "gretil_iast": [iast]})
        for v in vs:
            v["devanagari"] = [sanscript.transliterate(p, sanscript.IAST, sanscript.DEVANAGARI).replace("|", "।") for p in v["gretil_iast"]]
        out[str(n)] = vs
    doc = {"source": "GRETIL Das–Emmerick transcription (sources/ashtanga.hridaya.sutra.04-13-15.gretil.txt), main-text verses only; "
                     "Su 15/43 and 45 are printed as quarter-lines a-d and are joined here. Devanagari by indic_transliteration (IAST→Devanagari).",
           "chapters": out}
    VERSES.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")


def witness(n):
    w = json.loads((SRC / f"ashtanga.hridaya.sutra.{n:02d}.sa-wikisource.json").read_text())
    body = w["text"].split("}}", 1)[1]
    body = re.sub(r"[०-९]+\.[०-९+.]+[a-f]*[a-z]v?\s[^\n]*", "", body)  # variant-reading lines
    return w, letters(body)


def sanskrit(parts):
    if len(parts) == 4:
        parts = [parts[0] + " " + parts[1], parts[2] + " " + parts[3]]
    return close(" । ".join(parts))


def chapter_verses(n):
    w, wl = witness(n)
    vs = json.loads(VERSES.read_text())["chapters"][str(n)]
    out = []
    for v in vs:
        sa = sanskrit(v["devanagari"])
        assert all(letters(p) in wl for p in v["devanagari"]), (n, v["label"], "not in the Wikisource witness")
        out.append((v["label"], sa))
    return w["revision"], out


def dlab(lab):
    return lab.translate(A2D)


def vid(cid, lab):
    m = re.fullmatch(r"(\d+)(?:\.1)?\+(\d+)", lab)
    if m:
        return f"{cid}.{int(m.group(1)):02d}-x{m.group(2)}"
    return f"{cid}.{int(lab):02d}"


def tika_layers(d):
    return [{"commentary_id": "aaptakosha-note", "label_hi": "परीक्षा-संकेत", "author": "AaptaKosha editorial", "text_hi": d["n"]},
            {"commentary_id": "clinical", "label_hi": "🩺 क्लिनिकल संकेत (आधुनिक तुलना)", "author": "AaptaKosha editorial", "text_hi": d["c"]}]


def apply_layers(v, d):
    if d.get("a"):
        v["anuvad_hi"] = d["a"]
    v.update(tier="important", padaccheda_sa=d["p"], anvaya_sa=d["an"], shabdartha=[{"pada": p, "artha_hi": a} for p, a in d["s"]], bhavartha_hi=d["b"])
    v["tika"] = [t for t in v.get("tika", []) if t["commentary_id"] not in ("aaptakosha-note", "clinical")] + tika_layers(d)


GRETIL_NAME = "GRETIL — Vāgbhaṭa: Aṣṭāṅgahṛdayasūtra (R. P. Das & R. E. Emmerick)"
GRETIL_URL = "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_vAgbhaTa-aSTAGgahRdayasUtra.txt"


def build(n):
    D = importlib.import_module(f"ah_su{n}_data")
    cid = f"ashtanga.hridaya.sutra.{n}"
    rev, vs = chapter_verses(n)
    labels = [l for l, _ in vs]
    assert set(D.A) == set(labels), set(D.A) ^ set(labels)
    assert set(D.I) <= set(labels)
    verses = []
    for lab, sa in vs:
        an, vy = D.A[lab]
        supp = "+" in lab
        v = {"verse_id": vid(cid, lab), "label": lab, "kind": "supplementary" if supp else "verse",
             "sanskrit": f"{sa} ॥ {dlab(lab)} ॥", "anuvad_hi": an, "vyakhya_hi": vy,
             "source_locator": f"Sanskrit Wikisource rev. {rev}, अष्टाङ्गहृदय सूत्रस्थान {CH[n]}, श्लोक {dlab(lab)}; GRETIL Das–Emmerick {n}.{lab}",
             "verification_status": f"sanskrit_source_verified_sa_wikisource_rev{rev}_gretil; anuvad_ai_drafted_2026_12",
             "tier": "unimportant"}
        if lab in D.I:
            apply_layers(v, D.I[lab])
        verses.append(v)
    units = []
    for i, (t, a, b) in enumerate(D.UNITS, 1):
        ia, ib = labels.index(a), labels.index(b)
        ids = [verses[k]["verse_id"] for k in range(ia, ib + 1)]
        for k in range(ia, ib + 1):
            verses[k]["section_hi"] = t
        units.append({"unit_id": f"{cid}.unit-{i:02d}", "title_hi": t, "range": f"{a}–{b}", "verse_ids": ids})
    assert [x for u in units for x in u["verse_ids"]] == [v["verse_id"] for v in verses], "units must cover every verse once, in order"
    verses = [{k: v[k] for k in ["verse_id", "label", "kind", "section_hi"] + [k for k in v if k not in ("verse_id", "label", "kind", "section_hi")]} for v in verses]
    imp = sum(v["tier"] == "important" for v in verses)
    sup = [v["label"] for v in verses if v["kind"] == "supplementary"]
    doc = {"schema_version": 1, "content_id": cid, "kind": "samhita_chapter", "text_id": "ashtanga-hridaya", "text_title_hi": "अष्टाङ्गहृदय",
           "section_id": "sutrasthana", "section_title_hi": "सूत्रस्थान", "chapter_no": n, "title_hi": D.TITLE_HI, "title_sa": D.TITLE_SA, "title_en": D.TITLE_EN,
           "completeness": "full", "curriculum_refs": ["AyUG-SA1"],
           "sources": [{"name": f"Sanskrit Wikisource — अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः {CH[n]} (rev. {rev})", "url": f"https://sa.wikisource.org/w/index.php?oldid={rev}",
                        "role": "Sanskrit text (primary witness; Das–Emmerick transcription)"},
                       {"name": GRETIL_NAME, "url": GRETIL_URL, "role": "verse boundaries and cross-check witness (letter-identical to the Wikisource main text)"}],
           "editorial_notes": [
               f"Sanskrit from Sanskrit Wikisource rev. {rev}; spacing-only normalisation (compound hyphens and split-sandhi gaps closed). Verse boundaries follow GRETIL (same Das–Emmerick transcription) because the Wikisource page mixes variant-reading lines into the text; every verse is checked to occur letter-for-letter in the Wikisource main text. Variant-reading lines (…v) are not shown; they stay in the saved source copy. Opening/closing prose formulae (अथातो… / इति…) are absent in this witness and are not supplied.",
               ("Verse numbers follow the Das–Emmerick edition; verses marked '+' (" + ", ".join(sup) + ") are extra readings of that edition, shown as supplementary — printed Hindi editions usually do not number them separately.") if sup
               else "Verse numbers follow the Das–Emmerick edition; printed Hindi editions may number some verses differently.",
               f"Hindi अनुवाद and व्याख्या, units, importance tiers ({imp} important shlokas with पदच्छेद, अन्वय, शब्दार्थ, भावार्थ, परीक्षा-संकेत and a separate 🩺 clinical box): AaptaKosha editorial, AI-drafted Dec 2026, expert review pending. Not a classical टीका (अरुणदत्त/हेमाद्रि not yet translated). Words in [ ] are the translator's additions. Classical therapeutic statements are for academic study only, not self-treatment advice."]
           + (["Drug identities in [brackets] follow common teaching usage; several are disputed (see content-review.md)."] if n == 15 else []),
           "units": units, "verses": verses}
    (DATA / "samhita/ashtanga-hridaya" / f"{cid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    prov = {"content_id": cid, "created": "2026-12-09",
            "sanskrit_source": {"witness": doc["sources"][0]["name"], "url": doc["sources"][0]["url"],
                                "saved_copy": f"packages/content/scripts/fixes/sources/{cid}.sa-wikisource.json",
                                "normalisation": "spacing only: '-' removed, gap after virama closed, virama+independent vowel rejoined as vowel sign, ' ऽ' joined; dandas spaced uniformly",
                                "verse_boundaries": {"witness": GRETIL_NAME, "saved_copy": "packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.04-13-15.gretil.txt",
                                                     "devanagari": "packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.04-13-15.verses.json",
                                                     "result": "every verse occurs letter-for-letter in the Wikisource main text"}},
            "verse_count": len(verses), "numbered_verses": len(verses) - len(sup), "supplementary_verses": sup,
            "important_verses": [v["label"] for v in verses if v["tier"] == "important"],
            "editorial_layers": {"author": "AaptaKosha editorial", "method": "AI-drafted from the Sanskrit, Dec 2026", "status": "expert review pending",
                                 "data_files": [f"packages/content/scripts/fixes/ah_su{n}_data.py"]},
            "curriculum_chapter": f"ncism.y1.ayug-sa1.ah-su-{n}", "review_log": "packages/content/review/content-review.md (AH Su 13–15 section)",
            "build_script": "packages/content/scripts/fixes/2026-12-ah-su13-15.py"}
    (DATA / "provenance" / f"{cid}.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n")
    return doc, D


def curriculum(n, doc, D):
    p = DATA / f"curriculum/chapters/ncism.y1.ayug-sa1.ah-su-{n}.json"
    d = json.loads(p.read_text())
    sa = {v["label"]: re.sub(r"\s*॥\s*[०-९+.]+\s*॥\s*$", "", v["sanskrit"]) for v in doc["verses"]}
    changed = []
    for cv in d["verses"]:
        lab = cv["label"]
        new = f"{sa[lab]} ॥{dlab(lab)}॥"
        if cv.get("sanskrit") != new:
            changed.append(lab)
        cv["sanskrit"] = new
        if hasattr(D, "M"):
            cv["meaning_en"] = D.M[lab]
        elif lab in getattr(D, "M_FIX", {}):
            cv["meaning_en"] = D.M_FIX[lab]
    assert {cv["label"] for cv in d["verses"]} == {v["label"] for v in doc["verses"] if v["kind"] == "verse"}
    d["samhita_ref"] = doc["content_id"]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    return changed


def registry(docs):
    p = DATA / "registry.json"
    r = json.loads(p.read_text())
    for doc in docs:
        cid, n = doc["content_id"], doc["chapter_no"]
        e = {"content_id": cid, "kind": "samhita_chapter", "path": f"samhita/ashtanga-hridaya/{cid}.json", "title_hi": doc["title_hi"], "title_en": doc["title_en"],
             "text_id": "ashtanga-hridaya", "section_id": "sutrasthana", "chapter_no": n, "subject_ids": ["AyUG-SA1"], "completeness": "full",
             "provenance_path": f"provenance/{cid}.json", "order": n}
        if any(x["content_id"] == cid for x in r["entries"]):
            r["entries"] = [e if x["content_id"] == cid else x for x in r["entries"]]
        else:
            idx = max(i for i, x in enumerate(r["entries"]) if x["kind"] == "samhita_chapter" and x["content_id"].startswith("ashtanga.hridaya.sutra.") and x.get("chapter_no", 0) < n)
            r["entries"].insert(idx + 1, e)
    p.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")


SU4_FIX = ["7", "16", "32", "34"]


def su4_fixes():
    rev, vs = chapter_verses(4)
    W = dict(vs)
    p = DATA / "samhita/ashtanga-hridaya/ashtanga.hridaya.sutra.04.json"
    d = json.loads(p.read_text())
    for v in d["verses"]:
        if v["kind"] == "verse" and v["label"] in SU4_FIX:
            v["sanskrit"] = f"{W[v['label']]} ॥ {dlab(v['label'])} ॥"
            v["source_locator"] = f"Sanskrit Wikisource rev. {rev}, अष्टाङ्गहृदय सूत्रस्थान ४, श्लोक {dlab(v['label'])}; GRETIL Das–Emmerick 4.{v['label']}"
            v["verification_status"] = f"sanskrit_corrected_against_sa_wikisource_rev{rev}_gretil_2026_12"
    src = {"name": f"Sanskrit Wikisource — अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः ४ (rev. {rev})", "url": f"https://sa.wikisource.org/w/index.php?oldid={rev}",
           "role": "witness used to correct verses 7, 16, 32, 34 (Dec 2026); cross-checked with GRETIL Das–Emmerick"}
    d["sources"] = [s for s in d.get("sources", []) if "अध्यायः ४ (rev." not in s.get("name", "")] + [src]
    note = f"Verses 7, 16, 32 and 34 corrected against Sanskrit Wikisource rev. {rev} and GRETIL (Das–Emmerick), Dec 2026: v7 lacked 'योजनाद्वयम्', v16 read 'हृद्रुनन्यास्तम्भा रुचि-' for 'हृद्रुङ्मन्यास्तम्भारुचि-', v32 'इन्द्रियौपशमः' for 'इन्द्रियोपशमः', v34 'विधिरेषः' for 'विधिरेष'. Other verses agree with the witness except the ब/व spelling of बस्ति (kept)."
    d["editorial_notes"] = [x for x in d.get("editorial_notes", []) if not x.startswith("Verses 7, 16, 32 and 34 corrected")] + [note]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    c = DATA / "curriculum/chapters/ncism.y1.ayug-sa1.ah-su-4.json"
    cd = json.loads(c.read_text())
    for cv in cd["verses"]:
        if cv["label"] in SU4_FIX:
            cv["sanskrit"] = f"{W[cv['label']]} ॥{dlab(cv['label'])}॥"
    c.write_text(json.dumps(cd, ensure_ascii=False, indent=2) + "\n")
    pp = DATA / "provenance/ashtanga.hridaya.sutra.04.json"
    pv = json.loads(pp.read_text())
    pv["sanskrit_corrections_2026_12"] = {"verses": SU4_FIX, "witness": src["url"],
                                          "saved_copy": "packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.04.sa-wikisource.json",
                                          "cross_check": "packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.04-13-15.gretil.txt",
                                          "build_script": "packages/content/scripts/fixes/2026-12-ah-su13-15.py"}
    pp.write_text(json.dumps(pv, ensure_ascii=False, indent=2) + "\n")


def tiers_1_4():
    from ah_su01_04_tiers import IMPORTANT
    for ch, imp in IMPORTANT.items():
        p = DATA / f"samhita/ashtanga-hridaya/ashtanga.hridaya.sutra.{ch}.json"
        raw = p.read_text()
        indent = 1 if raw.startswith("{\n \"") and not raw.startswith("{\n  ") else 2
        d = json.loads(raw)
        seen = set()
        for v in d["verses"]:
            if v["kind"] not in ("verse", "half_verse", "supplementary"):
                continue
            if v["label"] in imp:
                apply_layers(v, imp[v["label"]]); seen.add(v["label"])
            else:
                v["tier"] = "unimportant"
                assert v.get("anuvad_hi"), (ch, v["label"])
        assert seen == set(imp), (ch, set(imp) - seen)
        note = f"Importance tiers (Dec 2026): {len(imp)} important shlokas carry पदच्छेद, अन्वय, शब्दार्थ, भावार्थ, परीक्षा-संकेत and a separate 🩺 clinical box; tiering by NCISM weight and PYQ frequency is an editorial judgement (AaptaKosha editorial, AI-drafted, expert review pending). Parallel references in those notes were checked against saved witnesses."
        d["editorial_notes"] = [x for x in d.get("editorial_notes", []) if not x.startswith("Importance tiers (Dec 2026)")] + [note]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=indent) + "\n")
        pp = DATA / f"provenance/ashtanga.hridaya.sutra.{ch}.json"
        pv = json.loads(pp.read_text())
        pv["importance_tiers_2026_12"] = {"important_verses": sorted(imp, key=lambda x: int(re.match(r"\d+", x).group())),
                                          "data_file": "packages/content/scripts/fixes/ah_su01_04_tiers.py",
                                          "build_script": "packages/content/scripts/fixes/2026-12-ah-su13-15.py",
                                          "author": "AaptaKosha editorial, AI-drafted Dec 2026, expert review pending"}
        pp.write_text(json.dumps(pv, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    if "--rebuild-verses" in sys.argv:
        rebuild_verses()
    docs = []
    for n in (13, 14, 15):
        doc, D = build(n)
        ch = curriculum(n, doc, D)
        docs.append(doc)
        print(doc["content_id"], "verses", len(doc["verses"]), "important", sum(v["tier"] == "important" for v in doc["verses"]), "curriculum sanskrit replaced:", ch)
    registry(docs)
    su4_fixes()
    tiers_1_4()
    print("Su 4 fixed:", SU4_FIX, "; tiers merged into Su 1-4")
