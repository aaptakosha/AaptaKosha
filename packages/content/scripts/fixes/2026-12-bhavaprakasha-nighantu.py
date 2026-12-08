#!/usr/bin/env python3
"""Bhavaprakasha Nighantu (Bhavamishra, 16th c.) — vargas 1-3 as samhita chapters.

Sanskrit: Sanskrit Wikisource, page "भावप्रकाशः/पूर्वखण्डे भावप्रकाशनिघण्टुः",
revision 321662, snapshot in sources/bhavaprakasha.nighantu.vargas-1-3.sa-wikisource.json.
Cross-check witness: GRETIL bhavpr_u.htm (1947 Benares edition, input O. Hellwig),
snapshot in sources/bhavaprakasha.nighantu.vargas-1-3.gretil.txt. The witnesses agree
~98%; differences are listed in review/content-review.md, never silently merged.

Only two mechanical fixes are applied to the Wikisource text (both encoding artefacts
of the ITX conversion, not readings):
  * a stray "!" (ZWJ artefact), e.g. "धात्र्! यास्" -> "धात्र्यास्";
  * a space inside a word after "द्र" (+ vowel sign), e.g. "आर्द्र कं" -> "आर्द्रकं",
    "चन्द्रि का" -> "चन्द्रिका", "हृद्रो ग" -> "हृद्रोग" (see clean()).
Every other oddity is kept and flagged (quality_flags + content-review.md).

Hindi अनुवाद, units, tiers and the important-verse layers (पदच्छेद, अन्वय, शब्दार्थ,
भावार्थ) are AaptaKosha editorial, AI-drafted Dec 2026 — files in bhavaprakasha/.

Usage: python3 packages/content/scripts/fixes/2026-12-bhavaprakasha-nighantu.py
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data")
SRC = json.load(open(os.path.join(HERE, "sources", "bhavaprakasha.nighantu.vargas-1-3.sa-wikisource.json"), encoding="utf8"))
BP = os.path.join(HERE, "bhavaprakasha")
IMPORTANT = json.load(open(os.path.join(BP, "important.json"), encoding="utf8"))
DIG = str.maketrans("०१२३४५६७८९", "0123456789")
WS_URL = "https://sa.wikisource.org/w/index.php?oldid=321662"

VARGAS = [
    {
        "key": "haritakyadi", "ws": "हरीतक्यादिवर्गः", "no": 1, "title_hi": "हरीतक्यादि वर्ग", "title_en": "Harītakyādi Varga",
        "upto": None,
        "units": [
            ("1-4", "हरीतकी-प्रश्न", "अश्विनीकुमार दक्ष प्रजापति से हरीतकी की उत्पत्ति, जाति, रस, नाम और प्रयोग पूछते हैं।"),
            ("5-18", "हरीतकी: उत्पत्ति, पर्याय और सात जातियाँ", "अमृत-बिन्दु से उत्पत्ति, पर्याय, सात जातियाँ, उनकी आकृति, प्रयोग और चेतकी का प्रभाव।"),
            ("19-35", "हरीतकी: गुण-कर्म, प्रयोग-विधि और निषेध", "पञ्चरस (अलवण), रसानुसार त्रिदोषहरत्व, अंगों में रस, प्रशस्त फल, सेवन-भेद, अनुपान, ऋतुहरीतकी और अयोग्य व्यक्ति।"),
            ("36-37", "विभीतक", "विभीतक के पर्याय और गुण-कर्म; विभीतक और धात्री की मज्जा।"),
            ("38-41", "आमलकी", "आमलकी के पर्याय, हरीतकी से तुलना, त्रिदोषहरत्व और फल-मज्जा का वीर्य-नियम।"),
            ("42-43", "त्रिफला", "त्रिफला की परिभाषा, पर्याय और गुण।"),
            ("44-52", "शुण्ठी और आर्द्रक", "शुण्ठी के पर्याय-गुण, ग्राही की परिभाषा, आर्द्रक के गुण, सेवन और निषेध।"),
            ("53-58", "पिप्पली", "पिप्पली के पर्याय, गुण-कर्म, आर्द्र-शुष्क भेद, मधु-पिप्पली और गुड़-पिप्पली।"),
            ("59-63", "मरिच और त्रिकटु", "मरिच के पर्याय-गुण, आर्द्र मरिच, त्रिकटु की परिभाषा और गुण।"),
            ("64-74", "पिप्पलीमूल, चव्य, गजपिप्पली, चित्रक, पञ्चकोल, षडूषण", "कटु-दीपन द्रव्य और उनके योग — चतुरूषण, पञ्चकोल, षडूषण।"),
            ("75-80", "यवानी, अजमोदा, पारसीक यवानी", "यवानी-वर्ग के द्रव्यों के पर्याय और गुण।"),
            ("81-92", "जीरक-त्रय, धान्यक, शतपुष्पा, मिश्रेया", "तीन जीरक, धनिया, सौंफ/सोया के पर्याय और गुण।"),
            ("93-99", "मेथिका, चन्द्रशूर, चतुर्बीज", "मेथी, चन्द्रशूर और चतुर्बीज योग।"),
            ("100-110", "हिङ्गु, वचा, हपुषा", "हिङ्गु, वचा के भेद (पारसीक, द्वीपान्तर) और हपुषा।"),
            ("111-119", "विडङ्ग, तुम्बुरु, वंशलोचन, समुद्रफेन", "कृमिघ्न विडङ्ग, तुम्बुरु, वंशरोचना और समुद्रफेन।"),
            ("120-144", "अष्टवर्ग और उसके प्रतिनिधि", "जीवक, ऋषभक, मेदा, महामेदा, काकोली, क्षीरकाकोली, ऋद्धि, वृद्धि — पहचान, गुण और अभाव में प्रतिनिधि द्रव्य।"),
            ("145-161", "यष्टीमधु से मदनफल तक", "यष्टीमधु, काम्पिल्ल, आरग्वध, कटुकी, किराततिक्त, इन्द्रयव और मदनफल।"),
            ("162-187", "रास्ना से धातकी तक", "रास्ना, नाकुली, माचिका, तेजस्विनी, ज्योतिष्मती, कुष्ठ, पुष्करमूल, स्वर्णक्षीरी, कर्कटशृङ्गी, कट्फल, भार्गी, पाषाणभेद, धातकी।"),
            ("188-205", "मञ्जिष्ठा, कुसुम्भ, लाक्षा, हरिद्रा, दारुहरिद्रा, रसाञ्जन", "रञ्जक और वर्ण्य द्रव्य; रसाञ्जन बनाने की विधि।"),
            ("206-216", "बाकुची, चक्रमर्द, अतिविषा, लोध्र", "कुष्ठघ्न बाकुची-चक्रमर्द, अतिविषा और लोध्र।"),
            ("217-240", "रसोन, पलाण्डु, भल्लातक, भङ्गा, खसखस और अहिफेन", "रसोन की उत्पत्ति, रस-विभाग, गुण और सेवन-नियम; पलाण्डु, भल्लातक, भङ्गा, पोस्त और अहिफेन।"),
            ("241-251", "लवण वर्ग", "सैन्धव, रोमक, सामुद्र, बिड, सौवर्चल, औद्भिद लवण और चणकाम्ल।"),
            ("252-261", "क्षार और चुक्र", "यवक्षार, स्वर्जिका, सुवर्चिका, टङ्कण, क्षारद्वय-त्रय-अष्टक और चुक्र।"),
        ],
        "flags": {
            9: "Wikisource lacks the verse on the regions of the seven haritaki types (GRETIL: vindhyādrau vijayā…); numbering shifts by one against GRETIL from here.",
            12: "Wikisource 'सर्वरोगृहृत्' (GRETIL sarvarogahṛt) — kept as in source.",
            44: "Wikisource 'मह्षधम्' (GRETIL mahauṣadham) — kept as in source.",
            56: "Wikisource 'आद्रार्' (after artefact removal) for आर्द्रा — kept as in source.",
            61: "Wikisource 'तदाद्र रं' (GRETIL tadārdraṃ) — kept as in source.",
            113: "Wikisource adds the नाडीहिङ्गु synonym line absent in GRETIL.",
            125: "GRETIL has an extra ऋषभक-synonym line (ṛṣabho vṛṣabho dhīro…) not in Wikisource.",
            144: "GRETIL adds a prose gloss on the अष्टवर्ग substitutes not in Wikisource.",
            194: "Wikisource repeats a भार्गी synonym line here with an artefact ('ब्रिआह्मण्य'); GRETIL lacks it — likely misplaced.",
        },
    },
    {
        "key": "karpuradi", "ws": "कर्पूरादिवर्गः", "no": 2, "title_hi": "कर्पूरादि वर्ग", "title_en": "Karpūrādi Varga",
        "upto": None,
        "units": [
            ("1-4", "कर्पूर", "कर्पूर के पर्याय, गुण, पक्व-अपक्व भेद और चीनाक कर्पूर।"),
            ("5-10", "कस्तूरी, लताकस्तूरी, गन्धमार्जार", "कस्तूरी के तीन भेद और गुण; लताकस्तूरी और जबाद।"),
            ("11-20", "चन्दन-वर्ग", "श्वेत चन्दन, कालीयक, रक्तचन्दन, पतङ्ग — पहचान और गुण।"),
            ("21-31", "अगुरु, देवदारु, सरल, तगर, पद्मक", "सुगन्धित काष्ठ-द्रव्य और उनके गुण।"),
            ("32-45", "गुग्गुलु", "गुग्गुलु के पर्याय, पाँच जातियाँ, गुण-कर्म, नव-पुराण भेद और सेवन में परहेज।"),
            ("46-53", "श्रीवास, राल, कुन्दुरु, सिह्लक", "निर्यास (राल-जाति) द्रव्य।"),
            ("54-59", "जातीफल, जातीपत्री, लवङ्ग", "जायफल, जावित्री और लौंग।"),
            ("60-73", "एला, त्वक्, पत्रक, नागकेशर, त्रिजातक-चातुर्जातक", "सुगन्धित मसाले और उनके योग।"),
            ("74-82", "कुङ्कुम, गोरोचना, नख", "केसर के तीन भेद, गोरोचन और नख।"),
            ("83-98", "बालक, वीरण-उशीर, जटामांसी, शैलेय, मुस्ता, कर्चूर, मुरा", "शीतल-सुगन्धित मूल और तृण द्रव्य।"),
            ("99-117", "शठी, प्रियङ्गु, रेणुका, ग्रन्थिपर्ण, स्थौणेयक, चोरक, तालीस, कङ्कोल, गन्धकोकिला", "अन्य सुगन्धित द्रव्य।"),
            ("118-131", "लामज्जक, एलवालुक, कुटन्नट, स्पृक्का, पर्पटी, नलिका, प्रपौण्डरीक", "वर्ग के अन्तिम सुगन्धित द्रव्य।"),
        ],
        "flags": {
            11: "Wikisource 'मलजयः' (GRETIL malayajas) — kept as in source.",
            17: "GRETIL reads netrāhitaṃ (not good for eyes) where Wikisource has नेत्रहितं — check against the printed text.",
            40: "Wikisource 'शोफार्श्गण्डमाला' (GRETIL śophārśogaṇḍamālā) — artefact kept as in source.",
            67: "Wikisource 'शुक्रलाबल्या' where GRETIL has …varṇyā — kept as in source.",
            79: "Wikisource 'वश्या' where GRETIL has varṇyā — kept as in source.",
            88: "Wikisource 'कृच्छ्र्रवणापहम्' (artefact for कृच्छ्रव्रणापहम्) — kept as in source.",
            96: "Wikisource 'हरेछ्वासं' (GRETIL hareccvāsaṃ = हरेच्छ्वासं) — kept as in source.",
            103: "Wikisource 'विआन्ति' artefact (वान्ति?) and 'रक्तातीसार' where GRETIL has raktātiyoga — kept as in source.",
        },
    },
    {
        "key": "guduchyadi", "ws": "गुडूच्यादिवर्गः", "no": 3, "title_hi": "गुडूच्यादि वर्ग", "title_en": "Guḍūcyādi Varga",
        "upto": 104,
        "units": [
            ("1-10", "गुडूची", "रामायण-कथा से गुडूची की उत्पत्ति, पर्याय और गुण-कर्म।"),
            ("11-12", "ताम्बूल", "पान के पर्याय और गुण।"),
            ("13-30", "बृहत् पञ्चमूल", "बिल्व, गम्भारी, पाटला, अग्निमन्थ, श्योनाक और बृहत् पञ्चमूल।"),
            ("31-49", "लघु पञ्चमूल और दशमूल", "शालपर्णी, पृश्निपर्णी, बृहती, कण्टकारी, गोक्षुर, लघु पञ्चमूल और दशमूल।"),
            ("50-59", "जीवनीय गण", "जीवन्ती, मुद्गपर्णी, माषपर्णी और जीवनीय गण।"),
            ("60-66", "एरण्ड", "दो एरण्ड, पत्र, फल और मज्जा के गुण।"),
            ("67-77", "अर्क और स्नुही", "श्वेत-रक्त अर्क, पुष्प, क्षीर; स्नुही और उसका क्षीर।"),
            ("78-87", "सप्तला, कलिहारी, करवीर, धत्तूर", "विषाक्त/तीक्ष्ण द्रव्य।"),
            ("88-104", "वासा, पर्पट, निम्ब, महानिम्ब, पारिभद्र, काञ्चनार", "तिक्त द्रव्य और उनके भाग।"),
        ],
        "flags": {
            2: "Wikisource 'वलवान्' (= बलवान्) — kept as in source.",
            10: "Wikisource 'प्रिमेह' (= प्रमेह) — kept as in source.",
            30: "Wikisource 'कषायँ' — kept as in source.",
            57: "Wikisource 'गणोऽय' (= गणोऽयं) — kept as in source.",
            63: "Wikisource 'शौथ', 'कुष्ठाप्तमारुतान्' (likely कुष्ठाममारुतान्) — kept as in source.",
        },
    },
]


def clean(text):
    t = re.sub(r"!\s*", "", text)
    t = re.sub(r"द्र(ू?) (?=\S)", r"द्र\1", t)
    # same artefact with a vowel sign after द्र; only where the next piece cannot start a word
    t = re.sub(r"द्रि (?=का|याणां)", "द्रि", t)
    t = re.sub(r"द्रो (?=ग)", "द्रो", t)
    t = re.sub(r"द्रा (?=विड|वक|णां|न्ता|क्षसै)", "द्रा", t)
    t = re.sub(r"द्रै (?=ला)", "द्रै", t)
    t = re.sub(r"द्रे (?=का)", "द्रे", t)
    return t


def parse(body):
    out, colophon = [], None
    for b in [b for b in re.split(r"\n\s*\n", body) if b.strip()]:
        lines = [l.lstrip(":").strip() for l in b.strip().split("\n")]
        txt = "\n".join(l for l in lines if l)
        m = re.search(r"\s([०-९0-9][०-९0-9.]*)\s*$", txt)
        if txt.startswith("इति "):
            colophon = re.sub(r"\s*[०-९0-9.]+\s*$", "", txt)
            continue
        if not m:
            continue  # "अथ … वर्गः" heading
        num = int(m.group(1).translate(DIG).split(".")[-1])
        out.append((num, txt[: m.start()].strip()))
    return out, colophon


def load_tsv(name):
    d = {}
    for line in open(os.path.join(BP, name), encoding="utf8"):
        if line.strip():
            k, v = line.rstrip("\n").split("\t")
            d[int(k)] = v
    return d


def build(vg):
    verses_raw, colophon = parse(SRC["vargas"][vg["ws"]])
    anuvad = load_tsv(vg["key"] + ".anuvad.tsv")
    cid = f"bhavaprakasha.nighantu.{vg['no']:02d}"
    seen, verses = set(), []
    section_of = {}
    for rng, title, _ in vg["units"]:
        a, b = map(int, rng.split("-"))
        for n in range(a, b + 1):
            section_of[n] = title
    for num, sa in verses_raw:
        if num in seen:
            break  # trailing re-numbered block after the varga's last verse
        if vg["upto"] and num > vg["upto"]:
            break
        seen.add(num)
        v = {
            "verse_id": f"{cid}.{num:03d}",
            "label": str(num),
            "kind": "verse",
            "section_hi": section_of[num],
            "sanskrit": clean(sa),
            "anuvad_hi": anuvad[num],
            "source_locator": f"भावप्रकाश निघण्टु, {vg['title_hi']}, श्लोक {num} (Sanskrit Wikisource rev. 321662)",
            "verification_status": "sanskrit_source_verified_sa_wikisource_rev321662; anuvad_ai_drafted_2026_12",
        }
        imp = IMPORTANT.get(f"{vg['key']}:{num}")
        if imp:
            v["tier"] = "important"
            v["padaccheda_sa"] = imp["padaccheda_sa"]
            v["anvaya_sa"] = imp["anvaya_sa"]
            v["shabdartha"] = [{"pada": p, "artha_hi": a} for p, a in imp["shabdartha"]]
            v["bhavartha_hi"] = imp["bhavartha_hi"]
            v["tika"] = [{"commentary_id": "aaptakosha-note", "label_hi": "परीक्षा-संकेत", "author": "AaptaKosha editorial", "text_hi": imp["pyq"]}]
        else:
            v["tier"] = "unimportant"
        if num in vg["flags"]:
            v["quality_flags"] = ["reading_doubtful_see_review"]
        verses.append(v)
    labels = [int(v["label"]) for v in verses]
    assert labels == list(range(1, len(labels) + 1)), (vg["key"], labels[:5])
    assert set(anuvad) == set(labels), (vg["key"], set(anuvad) ^ set(labels))
    units = []
    for i, (rng, title, summary) in enumerate(vg["units"], 1):
        a, b = map(int, rng.split("-"))
        units.append({"unit_id": f"{cid}.unit-{i:02d}", "title_hi": title, "summary_hi": summary, "range": rng,
                      "verse_ids": [f"{cid}.{n:03d}" for n in range(a, b + 1)]})
    total = {"haritakyadi": 261, "karpuradi": 131, "guduchyadi": 309}[vg["key"]]
    full = len(verses) == total
    notes = [
        "Sanskrit verbatim from Sanskrit Wikisource rev. 321662 (भावप्रकाशः/पूर्वखण्डे भावप्रकाशनिघण्टुः); only two encoding artefacts fixed (stray '!' and a space after 'द्र'). Cross-checked against GRETIL (1947 Benares ed., input O. Hellwig); differences are on the expert review list.",
        "Verse numbers follow Wikisource; printed editions (e.g. Chunekar, Chaukhambha) number some verses differently. Varga numbering in AaptaKosha follows the textbook order (हरीतक्यादि = 1); the source colophons count मिश्रप्रकरण first.",
        "Hindi अनुवाद, units, tiers, padaccheda/anvaya/shabdartha/bhavartha and exam cues: AaptaKosha editorial, AI-drafted Dec 2026, expert review pending. Not a substitute for the prescribed textbook.",
    ]
    if not full:
        notes.append(f"Partial: verses 1-{len(verses)} of {total} in this varga are included (गुडूची to काञ्चनार); शिग्रु onward to follow.")
    doc = {
        "schema_version": 1, "content_id": cid, "kind": "samhita_chapter", "text_id": "bhavaprakasha",
        "text_title_hi": "भावप्रकाश", "section_id": "nighantu", "section_title_hi": "भावप्रकाश निघण्टु (पूर्वखण्ड)",
        "chapter_no": vg["no"], "title_hi": vg["title_hi"], "title_sa": vg["ws"], "title_en": vg["title_en"],
        "completeness": "full" if full else "partial", "academic_only": True,
        "curriculum_refs": ["AyUG-DG"],
        "sources": [
            {"name": "Sanskrit Wikisource — भावप्रकाशः/पूर्वखण्डे भावप्रकाशनिघण्टुः (rev. 321662)", "url": WS_URL, "role": "Sanskrit text (primary witness)"},
            {"name": "GRETIL — Bhavamisra: Bhavaprakasa (three chapters), Benares 1947, input O. Hellwig", "url": "http://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/7_ayur/bhavpr_u.htm", "role": "cross-check witness"},
        ],
        "editorial_notes": notes, "units": units, "verses": verses,
    }
    if colophon and full:
        doc["colophon"] = clean(colophon)
    path = os.path.join(DATA, "samhita", "bhavaprakasha", cid + ".json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return cid, doc


def register(docs):
    rp = os.path.join(DATA, "registry.json")
    reg = json.load(open(rp, encoding="utf8"))
    ents = [e for e in reg["entries"] if not e["content_id"].startswith("bhavaprakasha.nighantu.")]
    base = 9000  # fixed block for Bhavaprakasha content (orders only sort within a kind/text)
    new = []
    for i, (cid, d) in enumerate(docs, 1):
        new.append({"content_id": cid, "kind": "samhita_chapter", "path": f"samhita/bhavaprakasha/{cid}.json",
                    "title_hi": d["title_hi"], "title_en": d["title_en"], "text_id": "bhavaprakasha", "section_id": "nighantu",
                    "chapter_no": d["chapter_no"], "completeness": d["completeness"], "subject_ids": ["AyUG-DG"], "order": base + i})
    # keep samhita chapters together: insert after the last samhita entry
    idx = max(i for i, e in enumerate(ents) if e["kind"] == "samhita_chapter") + 1
    reg["entries"] = ents[:idx] + new + ents[idx:]
    for cat in reg["library_sources"]["categories"]:
        for b in cat["books"]:
            if b["id"] == "bhavaprakasha-nighantu":
                b["status"] = "partial"
    with open(rp, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    docs = [build(vg) for vg in VARGAS]
    register(docs)
    for cid, d in docs:
        print(cid, d["completeness"], len(d["verses"]), "verses,", sum(v.get("tier") == "important" for v in d["verses"]), "important")
