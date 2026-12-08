"""AH Sutrasthana 5 (Dravadravyavijnaniya) and 7 (Annaraksha) into the samhita reader.

Sanskrit: verbatim from the saved Sanskrit Wikisource witnesses (sources/ashtanga.hridaya.sutra.0{5,7}.sa-wikisource.json),
spacing-only normalisation (hyphens and split-sandhi gaps closed). Cross-checked against GRETIL (sources/ashtanga.hridaya.sutra.05-07.gretil.txt).
Hindi anuvad / vyakhya / important-shloka layers / English meanings: AaptaKosha editorial, AI-drafted Dec 2026 (ah_su57_*.py).
Run from packages/content: python3 scripts/fixes/2026-12-ah-su5-su7.py
"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ah_su57_text5 import T as T5
from ah_su57_text7 import T as T7
from ah_su57_important import I5, I7

DATA = HERE.parents[1] / "data"
SRC = HERE / "sources"
DIG = str.maketrans("०१२३४५६७८९", "0123456789")
MAT = {"अ": "", "आ": "ा", "इ": "ि", "ई": "ी", "उ": "ु", "ऊ": "ू", "ऋ": "ृ", "ए": "े", "ऐ": "ै", "ओ": "ो", "औ": "ौ"}

def close(s):
    s = s.replace("-", "")
    s = re.sub(r"्\s+", "्", s)
    s = re.sub(r"\s+ऽ", "ऽ", s)
    s = re.sub("्([अआइईउऊऋएऐओऔ])", lambda m: MAT[m.group(1)], s)
    s = re.sub(r"\s*।\s*", " । ", s)
    s = re.sub(r"\s*॥\s*", " ॥ ", s)
    return re.sub(r"\s+", " ", s).strip()

def parse(n):
    w = json.loads((SRC / f"ashtanga.hridaya.sutra.0{n}.sa-wikisource.json").read_text())
    body = w["text"].split("}}", 1)[1]
    dn = {"5": "५", "7": "७"}[n]
    out, buf, lastvar = [], [], False
    for l in (x.replace("<br>", "").strip() for x in body.split("\n")):
        if not l or l.startswith("अध्यायः"):
            continue
        if re.match(dn + r"\s*\.", l):
            lastvar = True; continue
        if lastvar and not buf and not re.search("[।॥]", l):
            continue
        lastvar = False
        buf.append(l)
        m = re.search(r"॥\s*([०-९.+]+(?:अब्)?)\s*॥\s*$", l)
        if m:
            lab = m.group(1).translate(DIG).replace("अब्", "ab")
            out.append((lab, close(" ".join(buf)))); buf = []
    assert not buf, buf
    return w["revision"], out

def vid(cid, lab):
    m = re.fullmatch(r"(\d+)(?:\.1)?\+(\d+)(?:ab)?", lab)
    if m: return f"{cid}.{int(m.group(1)):02d}-x{m.group(2)}"
    return f"{cid}.{int(lab):02d}"

def num(lab):  # verse number a supplementary verse sits after
    return int(re.match(r"\d+", lab).group())

UNITS = {
 "5": [("तोयवर्ग — जल के भेद, पेय-अपेय और जलपान-विधि", 1, 19), ("क्षीरवर्ग — दुग्ध के सामान्य गुण और प्राणि-भेद", 20, 28),
       ("दधि, तक्र, मस्तु और नवनीत", 29, 36), ("घृत, क्षीरविकार और क्षीरवर्ग-निष्कर्ष", 37, 42), ("इक्षुवर्ग — इक्षुरस, गुड़ और शर्करा", 43, 50),
       ("मधुवर्ग — मधु के गुण और उष्ण-मधु निषेध", 51, 54), ("तैलवर्ग — तिल, एरण्ड, सर्षप आदि तैल; वसा-मज्जा", 55, 61),
       ("मद्यवर्ग — मद्य के सामान्य गुण, सुरा, अरिष्ट, आसव", 62, 75), ("शुक्त, धान्याम्ल, सौवीरक और तुषोदक", 76, 81), ("मूत्रवर्ग और उपसंहार", 82, 84)],
 "7": [("प्राणाचार्य और अन्नरक्षा का प्रयोजन", 1, 2), ("विषयुक्त अन्न-पान और वस्तुओं के लक्षण", 3, 12), ("विषदाता, अग्नि और पशु-पक्षियों द्वारा विष-परीक्षा", 13, 18),
       ("स्पर्श, मुख, आमाशय और पक्वाशय में विष — लक्षण और चिकित्सा", 19, 28), ("विरुद्ध आहार", 29, 45), ("विरुद्धाहार-चिकित्सा, सात्म्य और पादांश क्रम", 46, 51),
       ("त्रय उपस्तम्भ और निद्रा", 52, 68), ("मैथुन-विधि और ब्रह्मचर्य", 69, 76), ("उपसंहार — योग्य वैद्य", 77, 77)],
}
META = {
 "5": dict(title_hi="द्रवद्रव्यविज्ञानीयाध्यायः", title_en="Dravadravyavijñānīya Adhyāya", rev=None),
 "7": dict(title_hi="अन्नरक्षाध्यायः", title_en="Annarakṣā Adhyāya", rev=None),
}
EXTRA_NOTE = "पाठ-टिप्पणी: यह श्लोक Das–Emmerick संस्करण (Wikisource/GRETIL) में '+' संख्या के साथ अतिरिक्त पाठ के रूप में है; सामान्य मुद्रित संस्करणों की क्रम-संख्या में प्रायः नहीं गिना जाता।"

def build(n):
    T, I = (T5, I5) if n == "5" else (T7, I7)
    cid = f"ashtanga.hridaya.sutra.0{n}"
    rev, vs = parse(n)
    assert set(T) == {l for l, _ in vs}, (set(T) ^ {l for l, _ in vs})
    verses = []
    for lab, sa in vs:
        an, vy, _ = T[lab]
        supp = "+" in lab
        v = {"verse_id": vid(cid, lab), "label": lab, "kind": "half_verse" if lab.endswith("ab") or (supp and sa.count("।") == 0) else ("supplementary" if supp else "verse"),
             "section_hi": None, "sanskrit": sa, "anuvad_hi": an, "vyakhya_hi": vy,
             "source_locator": f"Sanskrit Wikisource rev. {rev}, अष्टाङ्गहृदय सूत्रस्थान {n}, श्लोक {lab}; GRETIL Das–Emmerick {n}.{lab}",
             "verification_status": f"sanskrit_source_verified_sa_wikisource_rev{rev}_gretil; anuvad_ai_drafted_2026_12",
             "tier": "important" if lab in I else "unimportant"}
        if supp and v["kind"] == "half_verse" and not lab.endswith("ab"):
            v["kind"] = "supplementary"
        if lab in I:
            pc, av, sh, bh, note, clin = I[lab]
            v.update(padaccheda_sa=pc, anvaya_sa=av, shabdartha=[{"pada": p, "artha_hi": a} for p, a in sh], bhavartha_hi=bh)
            v["tika"] = [{"commentary_id": "aaptakosha-note", "label_hi": "परीक्षा-संकेत", "author": "AaptaKosha editorial", "text_hi": note},
                         {"commentary_id": "clinical", "label_hi": "🩺 क्लिनिकल संकेत (आधुनिक तुलना)", "author": "AaptaKosha editorial", "text_hi": clin}]
        verses.append(v)
    units = []
    for i, (t, a, b) in enumerate(UNITS[n], 1):
        ids = [v["verse_id"] for v in verses if a <= num(v["label"]) <= b]
        for v in verses:
            if v["verse_id"] in ids: v["section_hi"] = t
        units.append({"unit_id": f"{cid}.unit-{i:02d}", "title_hi": t, "range": f"{a}–{b}", "verse_ids": ids})
    assert sum(len(u["verse_ids"]) for u in units) == len(verses)
    imp = sum(v["tier"] == "important" for v in verses)
    m = META[n]
    doc = {"schema_version": 1, "content_id": cid, "kind": "samhita_chapter", "text_id": "ashtanga-hridaya", "text_title_hi": "अष्टाङ्गहृदय",
           "section_id": "sutrasthana", "section_title_hi": "सूत्रस्थान", "chapter_no": int(n), "title_hi": m["title_hi"], "title_sa": m["title_hi"], "title_en": m["title_en"],
           "completeness": "full", "curriculum_refs": ["AyUG-SA1"],
           "sources": [{"name": f"Sanskrit Wikisource — अष्टाङ्गहृदयम्/सूत्रस्थानम्/अध्यायः {'५' if n=='5' else '७'} (rev. {rev})", "url": f"https://sa.wikisource.org/w/index.php?oldid={rev}", "role": "Sanskrit text (primary witness; Das–Emmerick transcription)"},
                       {"name": "GRETIL — Vāgbhaṭa: Aṣṭāṅgahṛdayasūtra (R. P. Das & R. E. Emmerick)", "url": "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_vAgbhaTa-aSTAGgahRdayasUtra.txt", "role": "cross-check witness (identical after normalisation)"}],
           "editorial_notes": [
               f"Sanskrit verbatim from Sanskrit Wikisource rev. {rev}; spacing-only normalisation (compound hyphens and split-sandhi gaps closed). Cross-checked verse by verse against GRETIL — no differences. Variant-reading lines (…v) of the edition are not shown; they stay in the saved source copy. Opening/closing prose formulae (अथातो… / इति…) are absent in this witness and are not supplied.",
               "Verse numbers follow the Das–Emmerick edition; verses marked '+' are extra readings of that edition and are shown as supplementary. Printed Hindi editions may number some verses differently.",
               f"Hindi अनुवाद and व्याख्या, units, importance tiers ({imp} important shlokas with पदच्छेद, अन्वय, शब्दार्थ, भावार्थ, परीक्षा-संकेत and a separate 🩺 clinical box): AaptaKosha editorial, AI-drafted Dec 2026, expert review pending. Not a classical टीका (अरुणदत्त/हेमाद्रि not yet translated). Words in [ ] are the translator's additions. Classical therapeutic statements are for academic study only, not self-treatment advice."],
           "units": units, "verses": verses}
    for v in verses:
        if v["section_hi"] is None: del v["section_hi"]
    p = DATA / "samhita/ashtanga-hridaya" / f"{cid}.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    prov = {"content_id": cid, "created": "2026-12-08",
            "sanskrit_source": {"witness": doc["sources"][0]["name"], "url": doc["sources"][0]["url"], "saved_copy": f"packages/content/scripts/fixes/sources/{cid}.sa-wikisource.json",
                                "normalisation": "spacing only: '-' removed, gap after virama closed, virama+independent vowel rejoined as vowel sign, ' ऽ' joined; dandas spaced uniformly",
                                "cross_check": {"witness": doc["sources"][1]["name"], "saved_copy": "packages/content/scripts/fixes/sources/ashtanga.hridaya.sutra.05-07.gretil.txt", "result": "identical for all verses after normalisation"}},
            "verse_count": len(verses), "numbered_verses": sum("+" not in v["label"] for v in verses), "supplementary_verses": [v["label"] for v in verses if "+" in v["label"]],
            "important_verses": [v["label"] for v in verses if v["tier"] == "important"],
            "editorial_layers": {"author": "AaptaKosha editorial", "method": "AI-drafted from the Sanskrit, Dec 2026", "status": "expert review pending",
                                 "data_files": ["packages/content/scripts/fixes/ah_su57_text%s.py" % n, "packages/content/scripts/fixes/ah_su57_important.py"]},
            "curriculum_chapter": f"ncism.y1.ayug-sa1.ah-su-{n}", "review_log": "packages/content/review/content-review.md (AH Su 5/7 section)",
            "build_script": "packages/content/scripts/fixes/2026-12-ah-su5-su7.py"}
    (DATA / "provenance" / f"{cid}.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n")
    return cid, rev, verses, doc

def curriculum(n, verses):
    T = T5 if n == "5" else T7
    p = DATA / f"curriculum/chapters/ncism.y1.ayug-sa1.ah-su-{n}.json"
    d = json.loads(p.read_text())
    sa = {v["label"]: v["sanskrit"] for v in verses}
    changed = []
    for cv in d["verses"]:
        lab = cv["label"]
        if cv.get("sanskrit") != sa[lab]: changed.append(lab)
        cv["sanskrit"] = sa[lab]
        cv["meaning_en"] = T[lab][2]
    d["samhita_ref"] = f"ashtanga.hridaya.sutra.0{n}"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    return changed

def registry(results):
    p = DATA / "registry.json"
    r = json.loads(p.read_text())
    have = {e["content_id"] for e in r["entries"]}
    for cid, n, doc in results:
        e = {"content_id": cid, "kind": "samhita_chapter", "path": f"samhita/ashtanga-hridaya/{cid}.json", "title_hi": doc["title_hi"], "title_en": doc["title_en"],
             "text_id": "ashtanga-hridaya", "section_id": "sutrasthana", "chapter_no": int(n), "subject_ids": ["AyUG-SA1"], "completeness": "full",
             "provenance_path": f"provenance/{cid}.json", "order": int(n)}
        if cid in have:
            r["entries"] = [e if x["content_id"] == cid else x for x in r["entries"]]
        else:
            idx = max(i for i, x in enumerate(r["entries"]) if x["content_id"].startswith("ashtanga.hridaya.sutra.") and x["kind"] == "samhita_chapter" and x.get("chapter_no", 0) < int(n))
            r["entries"].insert(idx + 1, e)
    p.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")

if __name__ == "__main__":
    res = []
    for n in "57":
        cid, rev, verses, doc = build(n)
        ch = curriculum(n, verses)
        print(cid, "rev", rev, "verses", len(verses), "important", sum(v["tier"] == "important" for v in verses), "curriculum sanskrit replaced:", len(ch))
        res.append((cid, n, doc))
    registry(res)
