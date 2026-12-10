#!/usr/bin/env python3
"""Build Madhava Nidana chapters 13-17 (samhita reader) from the saved Wikisource copy.

Usage: python3 2026-12-madhava-13-17.py <chapter_no>|rev [...]   (rev = MCQ set madhava.nidana.13-17.revision)

Sanskrit: scripts/fixes/sources/madhava.nidana.13-17.sa-wikisource-rev75848.txt (sa.wikisource
माधवनिदानम्, oldid 75848, checked identical to the live revision on 11 Dec 2026). Only spacing and
the OCR fixes listed per chapter in OCR below are applied; each is logged in the provenance file.
Editorial layers (units, tiers, पदच्छेद/अन्वय/शब्दार्थ/भावार्थ, Hindi अनुवाद, notes, 🩺 clinical) come from
madhava_13_17_data.py: AaptaKosha editorial, AI-drafted Dec 2026, expert review pending.
Idempotent: re-running replaces the chapter file, provenance, registry and curriculum links.
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(HERE))
from madhava_13_17_data import CH  # noqa: E402

SRC = HERE / "sources" / "madhava.nidana.13-17.sa-wikisource-rev75848.txt"
WS_URL = "https://sa.wikisource.org/w/index.php?title=%E0%A4%AE%E0%A4%BE%E0%A4%A7%E0%A4%B5%E0%A4%A8%E0%A4%BF%E0%A4%A6%E0%A4%BE%E0%A4%A8%E0%A4%AE%E0%A5%8D&oldid=75848"
D = "०१२३४५६७८९"
TO_ASCII = str.maketrans(D, "0123456789")
TO_DEV = str.maketrans("0123456789", D)

# Per-chapter OCR fixes (exact substring -> replacement). Spacing joins and stray marks only.
OCR = {
    13: [("अत्युच्चभाषण विषाध्यय नाभिघात", "अत्युच्चभाषणविषाध्ययनाभिघात"), ("कफरुद्धकण्ठःस्वल्पं", "कफरुद्धकण्ठः स्वल्पं"),
         ("सर्वात्मकेभवति", "सर्वात्मके भवति"), ("क्षयमाप्नुयाच्चवागेष", "क्षयमाप्नुयाच्च वागेष"),
         ("अन्तर्गतरस्वरमलक्ष्य", "अन्तर्गतस्वरमलक्ष्य")],
    14: [("चास्यमथारुचिश्चत्रिदोषजे", "चास्यमथारुचिश्च त्रिदोषजे"), ("पवनेनै", "पवनेन"),
         ("बहुलैं", "बहुलं"), ("श्लेष्मात्मकैं", "श्लेष्मात्मकं")],
    15: [("सतिक्तंधूम्रं", "सतिक्तं धूम्रं"), ("सान्द्रो ष्णरक्तं", "सान्द्रोष्णरक्तं"),
         ("क्रिमिहृद्रो गतुल्येन", "क्रिमिहृद्रोगतुल्येन"), ("हृद्रो गस्तमकश्चैव", "हृद्रोगस्तमकश्चैव"),
         ("चविभावयेच्च", "च विभावयेच्च"), ("प्रवदेदसाध्यौं", "प्रवदेदसाध्यां")],
    16: [("कासश्वा साद्युपसृष्ट", "कासश्वासाद्युपसृष्ट")],
    17: [("यथैवाद्रे र्ण! चर्मणा", "यथैवार्द्रेण चर्मणा")],
}
OCR_LOG = {
    13: ["13/1 'अत्युच्चभाषण विषाध्यय नाभिघात' → 'अत्युच्चभाषणविषाध्ययनाभिघात' (spaces inside a compound; line-end hyphen kept as in the source)",
         "13/3 'कफरुद्धकण्ठःस्वल्पं' → 'कफरुद्धकण्ठः स्वल्पं', 'सर्वात्मकेभवति' → 'सर्वात्मके भवति' (missing spaces)",
         "13/4 'क्षयमाप्नुयाच्चवागेष' → 'क्षयमाप्नुयाच्च वागेष' (missing space)",
         "13/4 'अन्तर्गतरस्वरम्' → 'अन्तर्गतस्वरम्' (stray र; the only letter-level change, see content-review.md)"],
    14: ["14/3 'चास्यमथारुचिश्चत्रिदोषजे' → '… अरुचिश्च त्रिदोषजे' (missing space)",
         "14/4 stray marks: 'पवनेनै' → 'पवनेन', 'बहुलैं' → 'बहुलं', 'श्लेष्मात्मकैं' → 'श्लेष्मात्मकं' (OCR ै/ैं for ं)"],
    15: ["15/7 'सतिक्तंधूम्रं' → 'सतिक्तं धूम्रं'; 15/9 'सान्द्रो ष्णरक्तं' → 'सान्द्रोष्णरक्तं' (spacing)",
         "15/13 'क्रिमिहृद्रो गतुल्येन', 15/15 'हृद्रो गस्तमकश्चैव' → joined (the द्रो-split seen across this OCR)",
         "15/12 'चविभावयेच्च' → 'च विभावयेच्च' (missing space)",
         "15/14 'प्रवदेदसाध्यौं' → 'प्रवदेदसाध्यां' (OCR ौं for ां)"],
    16: ["16/10 'कासश्वा साद्युपसृष्ट' → 'कासश्वासाद्युपसृष्ट' (space inside a compound)"],
    17: ["17/1 the heading line 'अथ मूर्च्छाभ्रमनिद्रा तन्द्रा संन्यासनिदानम्' that the OCR runs into verse 1 is dropped (as for every chapter)",
         "17/12 'यथैवाद्रे र्ण चर्मणा' → 'यथैवार्द्रेण चर्मणा' (reph and conjunct broken by the OCR, see content-review.md)"],
}


def clean(s: str) -> str:
    s = s.replace("!", "")
    s = re.sub(r"द्र (?=\S)", "द्र", s)
    s = re.sub(r"द्रा (?=[क-ह]्)", "द्रा", s)
    s = re.sub(r" +(?=[\u093e-\u094d\u0902\u0903])", "", s)
    s = re.sub(r" +ऽ", "ऽ", s)
    s = re.sub(r"द्रि (?=[क-ह])", "द्रि", s)
    s = s.replace("ॄ", "ृ")
    s = re.sub(r" {2,}", " ", s)
    return s.strip()


def parse(no: int):
    txt = SRC.read_text()
    heads = [m for m in re.finditer(r"^==\s*(.+?)\s*==\s*$", txt, re.M)]
    order = {13: 0, 14: 1, 15: 2, 16: 3, 17: 4}
    m = heads[order[no]]
    end = heads[order[no] + 1].start() if order[no] + 1 < len(heads) else len(txt)
    head = m.group(1).strip()  # Wikisource heading (kept in provenance)
    body = txt[m.end():end]
    for a, b in OCR[no]:
        assert a in body, (no, a)
        body = body.replace(a, b)
    blocks, cur = [], []
    for line in body.split("\n"):
        line = line.lstrip(":").rstrip()
        if not line.strip():
            if cur:
                blocks.append(cur)
                cur = []
            continue
        if line.strip().startswith("अथ") and line.strip().endswith("निदानम्"):
            continue
        cur.append(line)
    if cur:
        blocks.append(cur)
    out, main, sub = [], 0, 0
    for b in blocks:
        mm = re.search(r"\s*([" + D + r"]+)\s*$", b[-1])
        lines = [clean(x) for x in b]
        assert mm, (no, b)
        lines[-1] = clean(b[-1][: mm.start()])
        k = int(mm.group(1).translate(TO_ASCII))
        if k == main + 1:
            label, main, sub = str(k), k, 0
        else:
            sub += 1
            label = f"{main}-{sub}"
        out.append({"label": label, "sanskrit": "\n".join(lines) + f" ॥ {label.translate(TO_DEV)} ॥"})
    return head, out


def build(no: int):
    spec = CH[no]
    ws_head, raw = parse(no)
    head = ws_head.replace(" ", "")  # ch 17 heading has stray spaces in the witness
    cid = f"madhava.nidana.{no:02d}"
    labels = [r["label"] for r in raw]
    vs = spec["verses"]
    missing = [l for l in labels if l not in vs]
    extra = [l for l in vs if l not in labels]
    assert not missing and not extra, (no, missing, extra)
    verses = []
    for j, r in enumerate(raw, 1):
        d = vs[r["label"]]
        v = {"verse_id": f"{cid}.{j:02d}", "label": r["label"], "kind": "verse", "section_hi": head,
             "sanskrit": r["sanskrit"], "anuvad_hi": d["a"].strip()}
        tika = []
        if d.get("n"):
            tika.append({"commentary_id": "aaptakosha-note", "label_hi": "अध्ययन-टिप्पणी",
                         "author": "AaptaKosha editorial", "text_hi": d["n"].strip()})
        if d.get("c"):
            tika.append({"commentary_id": "aaptakosha-clinical", "label_hi": "🩺 क्लिनिकल / आधुनिक सन्दर्भ",
                         "author": "AaptaKosha editorial",
                         "text_hi": d["c"].strip() + " (सम्भावित तुलना, समानता नहीं — tentative)"})
        if tika:
            v["tika"] = tika
        v["source_locator"] = f"{head}, श्लोक {r['label']} (Wikisource rev 75848)"
        v["verification_status"] = "needs_print_collation; anuvad_ai_drafted_2026_12"
        if d.get("doubt"):
            v["quality_flags"] = ["reading_doubtful_see_review"]
        v["tier"] = "important" if d.get("t") == "i" else "unimportant"
        if v["tier"] == "important":
            v["padaccheda_sa"] = d["pc"].strip()
            v["anvaya_sa"] = d["an"].strip()
            v["shabdartha"] = [{"pada": p.split("=", 1)[0].strip(), "artha_hi": p.split("=", 1)[1].strip()}
                               for p in d["sh"].split("|")]
            v["bhavartha_hi"] = d["bh"].strip()
        verses.append(v)
    units, rn = [], []
    for k, (a, b, title, summ, note) in enumerate(spec["units"], 1):
        ids = [v["verse_id"] for v in verses if a <= int(v["label"].split("-")[0]) <= b]
        units.append({"unit_id": f"{cid}.unit-{k:02d}", "title_hi": title, "summary_hi": summ,
                      "range": f"{a}-{b}", "verse_ids": ids})
        rn.append({"range": f"{a}-{b}", "kind": "summary", "text_hi": note})
    covered = {i for u in units for i in u["verse_ids"]}
    assert covered == {v["verse_id"] for v in verses}, no
    n_imp = sum(v["tier"] == "important" for v in verses)
    doc = {
        "schema_version": 1, "content_id": cid, "kind": "samhita_chapter", "text_id": "madhava-nidana",
        "text_title_hi": "माधवनिदान", "section_id": "nidanasthana", "section_title_hi": "निदानस्थान",
        "chapter_no": no, "title_hi": head, "title_en": spec["title_en"], "completeness": "full",
        "curriculum_refs": ["AyUG-RN"],
        "sources": [{"name": "Wikisource — माधवनिदानम् (revision 75848, 2016-08-12)", "url": WS_URL,
                     "role": "primary Sanskrit transcription (CC BY-SA 4.0 transcription of the public-domain text)"}],
        "editorial_notes": [
            "मूल संस्कृत Wikisource (rev 75848) से लिया गया है; केवल रिक्त-स्थान और स्पष्ट OCR-त्रुटियाँ सुधारी गई हैं (सूची provenance फ़ाइल और content-review.md में), और प्रत्येक श्लोक के अन्त में स्रोत की श्लोक-संख्या ॥ ॥ में दी गई है। मुद्रित संस्करण से मिलान (collation) अभी शेष है।",
            "श्लोक-संख्या Wikisource के अनुसार है; जहाँ स्रोत में संख्या दोबारा 1 से आरम्भ होती है, वहाँ label \"मुख्य श्लोक-उपक्रम\" (जैसे 19-1) रखा गया है।",
            "AaptaKosha editorial, AI-drafted (Dec 2026), विशेषज्ञ समीक्षा शेष: इकाई-शीर्षक और सार, प्रत्येक श्लोक का tier (important/unimportant), important श्लोकों के पदच्छेद, अन्वय, शब्दार्थ और भावार्थ, सभी श्लोकों का हिन्दी अनुवाद, अध्ययन-टिप्पणी और 🩺 क्लिनिकल टिप्पणी। अनुवाद में अनुवादक द्वारा जोड़े गए शब्द [कोष्ठक] में हैं। आधुनिक तुलना केवल 🩺 टिप्पणी में है, अनुवाद में नहीं।",
            "यह किसी शास्त्रीय टीका (मधुकोश, आतङ्कदर्पण) का अनुवाद नहीं है; मधुकोश का पाठ अभी उपलब्ध नहीं है, इसलिए unimportant श्लोकों में केवल हिन्दी अनुवाद दिया गया है। संदिग्ध पाठ वाले श्लोक reading_doubtful_see_review से चिह्नित हैं।",
        ],
        "units": units, "verses": verses, "range_notes": rn,
    }
    path = f"samhita/madhava-nidana/{cid}.json"
    (DATA / path).write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    prov = {
        "content_id": cid,
        "built_by": "packages/content/scripts/fixes/2026-12-madhava-13-17.py (11 Dec 2026)",
        "source": {"name": "Wikisource माधवनिदानम्", "page": "https://sa.wikisource.org/wiki/माधवनिदानम्",
                   "revision_id": 75848, "revision_timestamp": "Fri 2016-08-12 9:37 AM IST (UTC+05:30)",
                   "license": "CC BY-SA 4.0 (Wikisource transcription); underlying text public domain",
                   "section_heading": ws_head,
                   "saved_copy": "scripts/fixes/sources/madhava.nidana.13-17.sa-wikisource-rev75848.txt"},
        "normalisation": ["stripped leading \":\" wiki indentation and the \"अथ … निदानम्\" opening line",
                          "joined OCR splits after द्र / द्रि / द्रा+conjunct; closed spaces before matras and avagraha",
                          "removed stray \"!\"", "appended ॥ verse-number ॥ from the source numbering"] + OCR_LOG[no],
        "verse_count": len(verses), "important_count": n_imp,
        "labels_non_sequential": [v["label"] for v in verses if "-" in v["label"]],
        "layers": {"sanskrit": "Wikisource rev 75848",
                   "units_tiers_padaccheda_anvaya_shabdartha_bhavartha_anuvad_notes_clinical":
                       "AaptaKosha editorial, AI-drafted Dec 2026, needs expert review",
                   "classical_tika": "none (Madhukosha text not in the repo)"},
    }
    (DATA / f"provenance/{cid}.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n")

    # registry: place after the previous Madhava chapter, renumber orders
    reg_p = DATA / "registry.json"
    reg = json.loads(reg_p.read_text())
    E = [e for e in reg["entries"] if e["content_id"] != cid]
    entry = {"content_id": cid, "kind": "samhita_chapter", "path": path, "title_hi": head,
             "title_en": spec["title_en"], "text_id": "madhava-nidana", "section_id": "nidanasthana",
             "chapter_no": no, "completeness": "full", "provenance_path": f"provenance/{cid}.json", "order": 0}
    mn = [i for i, e in enumerate(E) if e.get("text_id") == "madhava-nidana" and e["kind"] == "samhita_chapter"
          and e["chapter_no"] < no]
    E.insert(mn[-1] + 1, entry)
    for i, e in enumerate(E, 1):
        e["order"] = i
    reg["entries"] = E
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")

    # curriculum: Roga Nidan Paper II lists every Madhava chapter
    cur_p = DATA / "curriculum/curriculum.ncism.bams.y2.json"
    cur = json.loads(cur_p.read_text())

    def walk(n):
        if isinstance(n, dict):
            if n.get("node_id") == "y2-rn-paper2":
                ids = n["content_ids"]
                if cid not in ids:
                    prev = f"madhava.nidana.{no - 1:02d}"
                    ids.insert(ids.index(prev) + 1 if prev in ids else len(ids), cid)
                return True
            return any(walk(x) for x in n.values())
        if isinstance(n, list):
            return any(walk(x) for x in n)
        return False

    assert walk(cur)
    cur_p.write_text(json.dumps(cur, ensure_ascii=False, indent=2) + "\n")
    print(cid, head, len(verses), "verses,", n_imp, "important")



# ---------------------------------------------------------------- revision set 13-17
REV_ID = "madhava.nidana.13-17.revision"
REV_Q = [  # (prompt, [options], correct index, explanation, refs)
    ("माधवनिदान के अनुसार स्वरभेद कितने प्रकार का है?", ["पाँच", "चार", "छह", "सात"], 2,
     "श्लोक 13.1-2: वात, पित्त, कफ, सन्निपात, मेद और क्षय से — छह।", ["madhava.nidana.13.01", "madhava.nidana.13.02"]),
    ("शोक, भय, अति लोभ, क्रोध आदि से उत्पन्न अरोचक में मुख का स्वाद कैसा रहता है?", ["स्वाभाविक", "तिक्त", "मधुर", "अनेक रसों वाला"], 0,
     "श्लोक 14.2-3: ऐसे अरोचक में मुख स्वाभाविक रहता है, केवल अरुचि होती है; अनेक रस त्रिदोषज में।", ["madhava.nidana.14.02", "madhava.nidana.14.03"]),
    ("'छर्दि' नाम का आधार क्या बताया गया है?", ["दोष का अधोगमन", "दोष का वेगों से मुख को ढकना", "अन्न का अपाक", "कोष्ठ में शूल"], 1,
     "श्लोक 15.4: छादयन्नाननं वेगैः … निरुच्यते छर्दिरिति।", ["madhava.nidana.15.04"]),
    ("इनमें से कौन छर्दि का पूर्वरूप नहीं है?", ["हृल्लास", "उद्गार-रोध", "लवण और पतला प्रसेक", "रोमहर्ष"], 3,
     "श्लोक 15.5 में हृल्लास, उद्गार-रोध, लवण-तनु प्रसेक और अन्न-पान से द्वेष पूर्वरूप हैं; रोमहर्ष कफज छर्दि का रूप है (15.8)।", ["madhava.nidana.15.05", "madhava.nidana.15.08"]),
    ("मल-मूत्र के समान गन्ध और वर्ण वाली, अति वेग से होने वाली छर्दि का परिणाम क्या कहा गया है?", ["स्वतः शान्ति", "सुखसाध्य", "शीघ्र विनाश", "याप्य"], 2,
     "श्लोक 15.10-11: तयाऽर्दितश्चाशु विनाशमेति — शीघ्र मृत्यु।", ["madhava.nidana.15.10", "madhava.nidana.15.11"]),
    ("माधवनिदान के अनुसार तृष्णा कितने प्रकार की है?", ["पाँच", "सात", "छह", "आठ"], 1,
     "श्लोक 16.2: वात, पित्त, कफ (तीन), क्षतजा, क्षयजा, आमजा और भक्तोद्भवा (सातवीं)।", ["madhava.nidana.16.02"]),
    ("कौन-सी तृष्णा शीतल जल से बढ़ती है?", ["पित्तज", "कफज", "क्षयज", "वातज"], 3,
     "श्लोक 16.3: मारुतसम्भवा तृष्णा … शीताभिरद्भिश्च विवृद्धिमेति।", ["madhava.nidana.16.03"]),
    ("सभी छह मूर्च्छाओं में कौन-सा दोष प्रधान रहता है?", ["पित्त", "वात", "कफ", "रक्त"], 0,
     "श्लोक 17.5: षट्स्वप्येतासु पित्तं तु प्रभुत्वेनावतिष्ठते।", ["madhava.nidana.17.05"]),
    ("तन्द्रा किनसे उत्पन्न होती है?", ["पित्त और तम", "रज, पित्त और वात", "तम, वात और कफ", "कफ और तम"], 2,
     "श्लोक 17.19: तमोवातकफात्तन्द्रा; मूर्च्छा पित्त-तम, भ्रम रज-पित्त-वात, निद्रा कफ-तम से।", ["madhava.nidana.17.19"]),
    ("कौन-सी अवस्था औषध के बिना शान्त नहीं होती?", ["मद", "मूर्च्छा", "संन्यास", "निद्रा"], 2,
     "श्लोक 17.21: मद और मूर्च्छा दोषों के वेग पूरे होने पर स्वयं शान्त होते हैं, संन्यास औषध के बिना नहीं।", ["madhava.nidana.17.21"]),
]


def build_revision():
    qs = []
    for i, (p, opts, ci, ex, refs) in enumerate(REV_Q, 1):
        qs.append({"question_id": f"{REV_ID}.q{i:02d}", "prompt_hi": p,
                   "options": [{"option_id": f"o{k}", "text_hi": t} for k, t in enumerate(opts, 1)],
                   "correct_option_ids": [f"o{ci + 1}"], "explanation_hi": ex, "refs": refs, "points": 1})
    doc = {"schema_version": 1, "content_id": REV_ID, "kind": "assessment",
           "title_hi": "माधवनिदान १३-१७ — स्वरभेद, अरोचक, छर्दि, तृष्णा, मूर्च्छा पुनरावृत्ति", "subject_id": "AyUG-RN",
           "chapter_ref": "madhava.nidana.17", "mode": "chapter_revision", "status": "published",
           "curriculum_refs": ["AyUG-RN"], "questions": qs}
    (DATA / f"assessments/{REV_ID}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    prov = {"content_id": REV_ID, "origin": "AaptaKosha editorial, AI-drafted (Dec 2026)",
            "basis": "Each question is answered by the Madhava Nidana verse(s) in its refs (Wikisource mula, rev 75848).",
            "review_status": "needs_expert_review"}
    (DATA / f"provenance/{REV_ID}.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n")
    reg_p = DATA / "registry.json"
    reg = json.loads(reg_p.read_text())
    E = [e for e in reg["entries"] if e["content_id"] != REV_ID]
    prev = [i for i, e in enumerate(E) if e["content_id"] == "madhava.nidana.11-12.revision"][0]
    E.insert(prev + 1, {"content_id": REV_ID, "kind": "assessment", "path": f"assessments/{REV_ID}.json",
                        "title_hi": doc["title_hi"], "subject_ids": ["AyUG-RN"], "chapter_ref": "madhava.nidana.17",
                        "question_count": len(qs), "provenance_path": f"provenance/{REV_ID}.json", "order": 0})
    for i, e in enumerate(E, 1):
        e["order"] = i
    reg["entries"] = E
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
    cur_p = DATA / "curriculum/curriculum.ncism.bams.y2.json"
    s = cur_p.read_text()
    cur = json.loads(s)

    def walk(n):
        if isinstance(n, dict):
            if n.get("node_id") == "y2-rn-paper2":
                if REV_ID not in n["content_ids"]:
                    n["content_ids"].insert(n["content_ids"].index("madhava.nidana.17") + 1, REV_ID)
                return True
            return any(walk(x) for x in n.values())
        return any(walk(x) for x in n) if isinstance(n, list) else False

    assert walk(cur)
    cur_p.write_text(json.dumps(cur, ensure_ascii=False, indent=2) + "\n")
    print(REV_ID, len(qs), "questions")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        if a == "rev":
            build_revision()
        else:
            build(int(a))
