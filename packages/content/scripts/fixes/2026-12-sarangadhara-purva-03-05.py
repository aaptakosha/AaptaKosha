#!/usr/bin/env python3
"""Sharangadhara Purva Khanda 3 (नाडीपरीक्षादिविधिः) and 5 (कलादिकाख्यानम्):
add the Sanskrit from Sanskrit Wikisource (they were outline-only).

Source: https://sa.wikisource.org/wiki/शार्ङ्गधरसंहिता/पूर्वखण्डम् (raw wikitext,
fetched 7 Dec 2026). Pass the saved raw wikitext as the first argument.

Only spacing fixes are made to the verse text: the witness splits the
द्र ligature with a stray space (रसाद्र क्तं → रसाद्रक्तं). The witness's
editorial section headings go to `section_hi`, not into `sanskrit`; two
garbled headings are dropped or normalised. Verse numbers follow the witness.

Purva 3 also gets per-verse Hindi anuvad (AaptaKosha editorial, AI-drafted),
with ★ important tier and study layers for the नाडी verses 1–5.
Purva 5 gets Sanskrit only (anuvad pending).

Usage: python3 .../2026-12-sarangadhara-purva-03-05.py /path/to/purva-raw.txt
"""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "data", "samhita", "sarangadhara")
RAW = open(sys.argv[1], encoding="utf8").read().split("\n")
DIG = "०१२३४५६७८९"
WS_URL = "https://sa.wikisource.org/wiki/शार्ङ्गधरसंहिता/पूर्वखण्डम्"
HEAD = re.compile(r"(लक्षणम्|लक्षणानि|विवरणम्|विवरणं कर्माणि च|वर्णनम्|वर्णनञ्च|निर्देशः|नामानि$|नामानि च|विधिः$|परीक्षा$|^अन्यच्च$|कथनम्|शकुनानि|अथोपधातवः|^अथ |क्रमश्च|^तत्र |^सृष्टिक्रमः|विशेषाः$|विषयाः$|बन्धनानि$|पञ्चविधत्वम्|धातुमलाः|!|विशेषाशयाः|^कलादिकाख्यानम्$|स्वरूपम्$|कार्याणि$|फलम्$)")
NUM = re.compile(r"\s*([०-९]+)\s*$")


def find(title):
    s = RAW.index(f"== {title} ==")
    e = next(i for i in range(s, len(RAW)) if RAW[i].startswith(":; इति"))
    return RAW[s + 1 : e]


def spacing(t):
    return re.sub(r"द्र([ािीुूृेैोौं]?) (?=[\u0900-\u097F])", r"द्र\1", t).strip()


def parse(lines):
    groups, cur = [], []
    for l in lines:
        t = l.lstrip(":").strip()
        if not t:
            if cur:
                groups.append(cur)
                cur = []
            continue
        if t.startswith("अथ ") and "ऽध्यायः" in t:
            continue
        cur.append(t)
    if cur:
        groups.append(cur)
    out, carry = [], []
    for g in groups:
        heads, body = list(carry), []
        carry = []
        for t in g:
            if HEAD.search(t) and not NUM.search(t):
                (body if False else heads).append(t) if not body else body.append(("H", t))
            else:
                body.append(t)
        if not body:
            carry = heads
            continue
        out.append((heads, body))
    return out


def clean_head(h):
    if "शिआ!" in h:
        return None
    if "!" in h:
        return "तिलवर्णनम्"  # witness reads 'तिल क्लिओ!मइ! वर्णनम्' (markup damage)
    return spacing(h)


def build(cid, title):
    verses = []
    for heads, body in parse(find(title)):
        # a heading inside the body splits it (witness merges an unnumbered verse with the next one)
        chunks, cur, curheads = [], [], heads
        for b in body:
            if isinstance(b, tuple):
                chunks.append((curheads, cur))
                cur, curheads = [], [b[1]]
            else:
                cur.append(b)
        chunks.append((curheads, cur))
        for hs, lines in chunks:
            if not lines:
                continue
            m = NUM.search(lines[-1])
            label = str(DIG.index(m.group(1)[0])) if m and len(m.group(1)) == 1 else (
                "".join(str(DIG.index(c)) for c in m.group(1)) if m else "")
            hs = [x for x in (clean_head(h) for h in hs) if x]
            verses.append({"label": label, "section_hi": " · ".join(hs) if hs else None,
                           "sanskrit": "\n".join(spacing(l) for l in lines)})
    return verses


TR3 = {
    "1": "हाथ के अङ्गुष्ठ-मूल में जो धमनी है, वह जीवन की साक्षी है; उसकी गति से विद्वान शरीर के सुख और दुःख [स्वास्थ्य और रोग] को जानें।",
    "2": "वायु के प्रकोप में नाड़ी जलौका [जोंक] और सर्प की गति धारण करती है।",
    "3": "पित्त के प्रकोप से [नाड़ी] कुलिङ्ग [गौरैया], काक और मण्डूक [मेंढक] की गति धारण करती है।",
    "4": "कफ के प्रकोप से [नाड़ी] हंस और पारावत [कबूतर] की गति धारण करती है।",
    "5": "सन्निपात से [नाड़ी में] लाव, तित्तिर और वर्तक [बटेर] पक्षियों जैसी गति होती है।",
    "6": "कभी मन्द गति वाली और कभी वेग से बहने वाली [नाड़ी] द्विदोष-प्रकोप से जाननी चाहिए।",
    "7": "अपने स्थान से च्युत [नाड़ी] मार डालती है; जो रुक-रुककर चलती है वह प्राणनाशिनी कही गई है; अत्यन्त क्षीण और शीतल [नाड़ी] भी निःसंदेह जीवन का नाश करती है।",
    "8": "ज्वर के प्रकोप में धमनी उष्ण और वेगवती होती है।",
    "9": "काम और क्रोध में [नाड़ी] वेग से बहती है; चिन्ता और भय से व्याप्त होने पर क्षीण होती है।",
    "10": "मन्दाग्नि और क्षीणधातु वाले की नाड़ी अधिक मन्द होती है; रक्त से पूर्ण होने पर कुछ उष्ण और गुरु होती है; साम अवस्था में और भी गुरु होती है।",
    "11": "दीप्ताग्नि वाले की नाड़ी लघु और वेगवती बहती है; सुखी व्यक्ति की स्थिर और बलवती जानें; भूखे की चपल होती है और तृप्त की स्थिर बहती है।",
    "12": "[वैद्य को बुलाने आए] दूत अपनी जाति के, अङ्ग-दोष रहित, कुशल, स्वच्छ वस्त्र पहने, प्रसन्न, घोड़े या बैल पर सवार, श्वेत पुष्प-फल लिए, उत्तम कुल के, शुभ चेष्टा वाले और सजीव दिशा में स्थित हों — ऐसे दूत समय पर वैद्य के पास पहुँचें तो रोगी के सुख का कारण होते हैं।",
    "13": "रोगी के लिए वैद्य को बुलाने जाते हुए दूत के लिए सौम्य शकुन शुभ नहीं है, और प्रदीप्त शकुन सुखदायक है।",
    "14": "रोगी की चिकित्सा करने जाते हुए वैद्य के लिए इस यात्रा में सौम्य शकुन शुभ कहा गया है, प्रदीप्त शुभ नहीं।",
    "15": "अपनी प्रकृति और वर्ण से युक्त, सत्त्व से सम्पन्न, वैद्य में श्रद्धा रखने वाला और जितेन्द्रिय रोगी वैद्य द्वारा चिकित्सा के योग्य है।",
    "16": "जो स्वप्न में नग्न, मुण्डित, लाल या काले वस्त्र पहने, विकलाङ्ग, विकृत, काले, पाश और शस्त्र लिए, बाँधते या मारते हुए, दक्षिण दिशा में स्थित, भैंस, ऊँट या गधे पर सवार स्त्री-पुरुषों को देखता है — वह स्वस्थ हो तो रोग पाता है और रोगी हो तो मृत्यु को प्राप्त होता है।",
    "17": "जो [स्वप्न में] ऊँचे से नीचे गिरता है, जल या अग्नि में विलीन हो जाता है, हिंस्र पशुओं से मारा जाता है या मछली आदि द्वारा निगल लिया जाता है,",
    "18": "जिसके नेत्र विलीन हो जाते हैं, दीपक बुझ जाता है, जो तैल या सुरा पीता है, अथवा लोहा या तिल पाता है,",
    "19": "जो पका अन्न पाता या खाता है, कुएँ या रसातल में प्रवेश करता है — वह स्वस्थ हो तो रोग पाता है और रोगी हो तो मृत्यु को प्राप्त होता है।",
    "20": "ऐसे दुःस्वप्न देखकर किसी से न कहें; प्रातःकाल ही स्नान करें और सोना, तिल और लोहा दान करें।",
    "21": "देवताओं के स्तोत्र पढ़ें और रात्रि में देवालय में रहें; तीन दिन ऐसा करने से मनुष्य दुःस्वप्न [के फल] से मुक्त हो जाता है।",
    "22": "जो स्वप्न में देवताओं, राजाओं, जीवित मित्रों, ब्राह्मणों, गौ, प्रज्वलित अग्नि और तीर्थों को देखता है, वह सुख पाता है।",
    "23": "[स्वप्न में] मलिन जल को पार करके, शत्रु-समूह को जीतकर, महल, गौ, पर्वत, हाथी या वाहन पर चढ़कर [व्यक्ति] सुखी होता है।",
    "24": "[स्वप्न में] श्वेत पुष्प, वस्त्र, मांस, मत्स्य और फल पाकर रोगी सुखी हो और स्वस्थ व्यक्ति धन पाए।",
    "25": "स्वप्न में अगम्यागमन, विष्ठा का लेप, रोना, मरना और कच्चा मांस खाना — [विद्वान इन्हें] धन और आरोग्य की प्राप्ति का सूचक मानते हैं।",
    "26": "[स्वप्न में] जिसे जलौका, भ्रमरी, सर्प या मक्षिका डँसे — वह रोगी हो तो स्वस्थ हो जाए और स्वस्थ हो तो धन पाए।",
}
STRAY3 = "जिसमें प्राणवायु बहती है, वह नाड़ी जीवन से युक्त है। [यह पंक्ति स्रोत-पाठ में श्लोक १३ से पहले अलग से छपी है; स्थान संदिग्ध।]"
IMP3 = {
    "1": ("करस्य अङ्गुष्ठमूले या धमनी जीवसाक्षिणी तत् चेष्टया सुखम् दुःखम् ज्ञेयम् कायस्य पण्डितैः",
          "करस्य अङ्गुष्ठमूले या जीवसाक्षिणी धमनी, तच्चेष्टया पण्डितैः कायस्य सुखं दुःखं च ज्ञेयम्",
          [("करस्य", "हाथ के"), ("अङ्गुष्ठमूले", "अँगूठे की जड़ में"), ("धमनी", "नाड़ी"), ("जीवसाक्षिणी", "जीवन की साक्षी"), ("तच्चेष्टया", "उसकी गति से"), ("कायस्य", "शरीर के")],
          "अङ्गुष्ठमूल की नाड़ी जीवन की साक्षी है; उसकी गति से स्वास्थ्य और रोग जाने जाते हैं।",
          "नाडी परीक्षा का क्रमबद्ध वर्णन बृहत्त्रयी में नहीं, शार्ङ्गधर संहिता में मिलता है — बार-बार पूछा जाने वाला तथ्य। स्थान: अङ्गुष्ठमूल (कलाई पर अँगूठे की ओर)।"),
    "2": ("नाडी धत्ते मरुत्कोपे जलौका सर्पयोः गतिम्",
          "मरुत्कोपे नाडी जलौकासर्पयोः गतिं धत्ते",
          [("मरुत्कोपे", "वात-प्रकोप में"), ("धत्ते", "धारण करती है"), ("जलौका", "जोंक"), ("सर्पयोः", "सर्प की"), ("गतिम्", "चाल")],
          "वात-प्रकोप में नाड़ी सर्प और जलौका जैसी (टेढ़ी, लहरदार) चलती है।",
          "वात = सर्प/जलौका गति। स्मरण-सूत्र: 'वात-सर्प, पित्त-मण्डूक, कफ-हंस'।"),
    "3": ("कुलिङ्ग काक मण्डूक गतिम् पित्तस्य कोपतः",
          "पित्तस्य कोपतः नाडी कुलिङ्गकाकमण्डूकगतिं धत्ते",
          [("कुलिङ्ग", "गौरैया"), ("काक", "कौआ"), ("मण्डूक", "मेंढक"), ("कोपतः", "प्रकोप से")],
          "पित्त-प्रकोप में नाड़ी कुलिङ्ग, काक और मण्डूक जैसी (उछलती) चलती है।",
          "पित्त = मण्डूक (उछलती) गति।"),
    "4": ("हंस पारावत गतिम् धत्ते श्लेष्म प्रकोपतः",
          "श्लेष्मप्रकोपतः नाडी हंसपारावतगतिं धत्ते",
          [("हंस", "हंस"), ("पारावत", "कबूतर"), ("श्लेष्म", "कफ"), ("प्रकोपतः", "प्रकोप से")],
          "कफ-प्रकोप में नाड़ी हंस और कबूतर जैसी (मन्द, स्थिर) चलती है।",
          "कफ = हंस (मन्द, गम्भीर) गति।"),
    "5": ("लाव तित्तिर वर्त्तीनाम् गमनम् सन्निपाततः",
          "सन्निपाततः नाडी लावतित्तिरवर्त्तीनां गमनं धत्ते",
          [("लाव", "लवा पक्षी"), ("तित्तिर", "तीतर"), ("वर्त्ती", "बटेर"), ("सन्निपाततः", "त्रिदोष-प्रकोप से")],
          "सन्निपात में नाड़ी लाव, तित्तिर और बटेर जैसी चलती है।",
          "सन्निपात = लाव-तित्तिर-वर्तक गति।"),
}


def apply(n, title, verses, translate):
    path = os.path.join(ROOT, f"sarangadhara.purva.{n}.json")
    d = json.load(open(path, encoding="utf8"))
    cid = d["content_id"]
    out, stray = [], 0
    for i, v in enumerate(verses):
        missing = False
        if not v["label"] and 0 < i < len(verses) - 1 and verses[i - 1]["label"] and verses[i + 1]["label"] \
                and int(verses[i + 1]["label"]) - int(verses[i - 1]["label"]) == 2:
            v["label"] = str(int(verses[i - 1]["label"]) + 1)
            missing = True
        if not v["label"]:
            stray += 1
            vid = f"{cid}.s{stray}"
        else:
            vid = f"{cid}.{v['label']}"
        e = {"verse_id": vid, "label": v["label"], "kind": "verse" if v["label"] else "supplementary"}
        if v["section_hi"]:
            e["section_hi"] = v["section_hi"]
        e["sanskrit"] = v["sanskrit"]
        e["source_locator"] = "sa.wikisource शार्ङ्गधरसंहिता/पूर्वखण्डम् (Dec 2026)"
        if not v["label"]:
            e["quality_flags"] = ["misplaced_line_in_witness"]
        if missing:
            e["quality_flags"] = ["verse_number_missing_in_witness"]
        if cid.endswith("purva.05") and v["label"] == "32":
            e["quality_flags"] = ["verse_31_merged_in_witness"]
        if translate:
            e["anuvad_hi"] = STRAY3 if not v["label"] else TR3[v["label"]]
            e["verification_status"] = "ai_drafted_2026_12"
            if v["label"] in IMP3:
                pc, an, sh, bh, note = IMP3[v["label"]]
                e.update({"tier": "important", "padaccheda_sa": pc, "anvaya_sa": an,
                          "shabdartha": [{"pada": a, "artha_hi": b} for a, b in sh], "bhavartha_hi": bh,
                          "tika": [{"commentary_id": "aaptakosha-note", "label_hi": "अध्ययन-टिप्पणी", "author": "AaptaKosha editorial", "text_hi": note}]})
            else:
                e["tier"] = "unimportant"
        out.append(e)
    d["verses"] = out
    d["completeness"] = "partial"
    srcs = [s for s in d["sources"] if "Wikisource" not in s["name"]]
    d["sources"] = [{"name": "Sanskrit Wikisource — Pūrva Khaṇḍa", "url": WS_URL,
                     "role": f"Sanskrit text of this chapter ({len([x for x in out if x['label']])} numbered verses; the witness is shorter than the printed edition)"}] + srcs
    note = ("संस्कृत पाठ sa.wikisource से (दिसम्बर 2026), केवल अक्षर-विभाजन (रिक्त स्थान) सुधार के साथ; खण्ड-शीर्षक स्रोत के सम्पादकीय शीर्षक हैं। "
            "यह स्रोत मुद्रित संस्करण से छोटा है — कई श्लोक इसमें नहीं हैं, इसलिए श्लोक-संख्या मुद्रित संस्करण से मेल नहीं खाती।")
    if translate:
        note += " प्रति-श्लोक हिन्दी अनुवाद और ★ श्लोकों के पदच्छेद-अन्वय-शब्दार्थ-भावार्थ AaptaKosha editorial हैं (AI-सहायता से, विशेषज्ञ समीक्षा शेष)।"
    d["editorial_notes"] = [x for x in d.get("editorial_notes", []) if "sa.wikisource से" not in x] + [note]
    return d, out


def write(n, d):
    order = ["schema_version", "content_id", "kind", "text_id", "text_title_hi", "section_id", "section_title_hi", "chapter_no",
             "title_hi", "title_sa", "title_en", "completeness", "academic_only", "curriculum_refs", "sources", "editorial_notes",
             "units", "verses", "tika_blocks", "study_aids", "range_notes", "colophon", "study_prompts"]
    d = {k: d[k] for k in order if k in d} | {k: v for k, v in d.items() if k not in order}
    with open(os.path.join(ROOT, f"sarangadhara.purva.{n}.json"), "w", encoding="utf8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")


def ids(out, lo, hi):
    res = []
    for i, v in enumerate(out):
        lab = v["label"] or next((w["label"] for w in out[i:] if w["label"]), "0")
        if lo <= int(lab) <= hi:
            res.append(v["verse_id"])
    return res


# ---- Purva 3
d, out = apply("03", "नाडीपरीक्षादिविधिः", build("sarangadhara.purva.03", "नाडीपरीक्षादिविधिः"), True)
u = d["units"]
spec3 = [(0, "नाड़ी के मूल लक्षण और दोषानुसार गतियाँ", 1, 11), (1, "दूत-परीक्षा और शकुन-विचार", 12, 14),
         (2, "चिकित्स्य रोगी", 15, 15), (3, "दुःस्वप्न और पारम्परिक शान्तिकर्म", 16, 21), (4, "शुभस्वप्न और अध्याय-समापन", 22, 26)]
d["units"] = [{**u[i], "title_hi": t, "range": f"{lo}-{hi}" if lo != hi else str(lo), "verse_ids": ids(out, lo, hi)} for i, t, lo, hi in spec3]
d["range_notes"] = [
    {"range": "1-11", "kind": "summary", "text_hi": "नाड़ी के स्पर्श और गति को वात-पित्त-कफ तथा अन्य शारीरिक अवस्थाओं से जोड़कर वर्णित किया गया है।"},
    {"range": "12-15", "kind": "summary", "text_hi": "दूत और वैद्य के शकुन तथा चिकित्स्य रोगी के लक्षण।"},
    {"range": "16-26", "kind": "summary", "text_hi": "स्वप्नों को शुभ-अशुभ संकेतों के रूप में वर्गीकृत किया गया है और दुःस्वप्न के बाद बताए गए पारम्परिक उपाय दिए गए हैं।"},
]
write("03", d)
print("purva 3:", len(out), "entries")

# ---- Purva 5
d, out = apply("05", "कलादिकाख्यानम्", build("sarangadhara.purva.05", "कलादिकाख्यानम्"), False)
u = d["units"]
spec5 = [(0, "शरीर की संख्यात्मक संरचना", 1, 5), (1, "कला, आशय, धातु, मल, उपधातु, ओज", 6, 18), (2, "त्वचा और दोष", 19, 35),
         (3, "स्नायु, सन्धि, अस्थि, मर्म, शिरा, धमनी, अङ्ग", 36, 52), (4, "आयु, रोग-निवारण और सृष्टिक्रम", 53, 69), (5, "जीव, बन्धन-मोक्ष, व्याधि और आरोग्य", 70, 73)]
d["units"] = [{**u[i], "title_hi": t, "range": f"{lo}-{hi}", "verse_ids": ids(out, lo, hi)} for i, t, lo, hi in spec5]
write("05", d)
print("purva 5:", len(out), "entries", [v["label"] for v in out])
