#!/usr/bin/env python3
"""AyUG-DG (Dravyaguna Vijnana) Paper I study notes 01-12 + 2 MCQ sets.

Follows docs/CONTENT_RULES.md: English explanations, Sanskrit terms in
Devanagari with the meaning in brackets on first use, Hindi अनुवाद for shlokas.

Shloka sources (verbatim, whitespace only):
  * चरक सूत्र १, ४, ९ and शार्ङ्गधर पूर्व १, ४, मध्यम २ — the samhita files in this repo;
  * चरक सूत्र २६ (आत्रेयभद्रकाप्यीय) — Sanskrit Wikisource snapshot kept in
    scripts/fixes/sources/charaka.sutra.26.sa-wikisource.json (revision 398649).
Prose passages (च. सू. २६/४३ etc.) are quoted as whole sentences, marked अंश.
The Hindi अनुवाद of every Charaka verse quoted here is new (the repo's Su 1 anuvad
for vv. 67-73 does not match the verses; see content-review.md).
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-dg-notes.py
"""
import json, os, random

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SAM = os.path.join(DATA, "samhita")
FILES = {
    "ca1": os.path.join(SAM, "charaka", "charaka.sutra.01.json"),
    "ca4": os.path.join(SAM, "charaka", "charaka.sutra.04.json"),
    "ca9": os.path.join(SAM, "charaka", "charaka.sutra.09.json"),
    "ca26": os.path.join(HERE, "sources", "charaka.sutra.26.sa-wikisource.json"),
    "sp1": os.path.join(SAM, "sarangadhara", "sarangadhara.purva.01.json"),
    "sp4": os.path.join(SAM, "sarangadhara", "sarangadhara.purva.04.json"),
    "sm2": os.path.join(SAM, "sarangadhara", "sarangadhara.madhyama.02.json"),
}
REFP = {"ca1": "च. सू. १", "ca4": "च. सू. ४", "ca9": "च. सू. ९", "ca26": "च. सू. २६",
        "sp1": "शा. सं. पू. ख. १", "sp4": "शा. सं. पू. ख. ४", "sm2": "शा. सं. म. ख. २"}
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
_cache = {}


def verse(src, label):
    if src not in _cache:
        _cache[src] = {v["label"]: v for v in json.load(open(FILES[src], encoding="utf8"))["verses"]}
    v = _cache[src][str(label)]
    return " ".join(v["sanskrit"].split()), v.get("anuvad_hi")


def shloka(src, labels, anuvad=None, part=None, rng=None, strip=None):
    """📜 SHLOKA box. part: (start_text, end_text) to quote whole sentences of a prose passage."""
    labels = labels if isinstance(labels, list) else [labels]
    texts, anus = [], []
    for l in labels:
        t, a = verse(src, l)
        if strip and t.startswith(strip):
            t = t[len(strip):].strip()
        if part:
            i = t.index(part[0]); j = t.index(part[1], i) + len(part[1])
            t = t[i:j]
        texts.append(t)
        anus.append(a)
    if rng is None:
        nums = [str(l).split(".")[-1].rstrip("abcd") for l in labels]
        rng = nums[0] if len(set(nums)) == 1 else f"{nums[0]}–{nums[-1]}"
    ref = f"{REFP[src]}/{rng}".translate(DIGITS) + (" (अंश)" if part else "")
    hindi = anuvad or " ".join(a for a in anus if a)
    assert hindi, (src, labels)
    out = [f"> 📜 **SHLOKA** — {ref}", ">"] + [f"> {t}" for t in texts] + [">", f"> **अनुवाद:** {hindi}"]
    return "\n".join(out)


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-DG — Dravyaguna Vijnana · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता and शार्ङ्गधर संहिता (texts in this app and Sanskrit Wikisource); the Hindi अनुवाद and everything else is AaptaKosha's own writing. For academic study only, not self-treatment."""


def mcqs(items):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


def note(s):
    md = [f"# Dravyaguna, Note {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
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
           "**MCQs (with answers)**", "", mcqs(s["q"]), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    return f"note.dg.{s['n']:02d}-{s['slug']}", "\n".join(md)


NOTES = []

# ------------------------------------------------------------ 01 paribhasha
NOTES.append(dict(
    n=1, slug="dravyaguna-paribhasha-sapta-padartha", samhita="charaka.sutra.01", dravya=False,
    title="द्रव्यगुण परिभाषा और सप्त पदार्थ (definition and the seven basic entities)",
    unit="Paper I · Unit 1 — Dravyaguna Vigyana · term 1",
    glance="""
द्रव्यगुण विज्ञान (the science of drugs and their properties) studies a drug's identity, its गुण (properties), its कर्म (actions) and its प्रयोग (therapeutic use).
The subject rests on seven पदार्थ (basic entities): द्रव्य, गुण, रस, विपाक, वीर्य, प्रभाव and कर्म.
द्रव्य is the substratum; the other six live in it and explain how it acts.
चरक sees the philosophical six (सामान्य, विशेष, गुण, द्रव्य, कर्म, समवाय) as the starting point, and सामान्य–विशेष as the logic of every treatment.
चरक सू. २६/१३ gives the cleanest working definitions: what a drug does is कर्म, that by which it does it is वीर्य.""",
    objectives=[
        "Define द्रव्यगुण विज्ञान and state its scope (नाम, रूप, गुण, कर्म, प्रयोग).",
        "List the सप्त पदार्थ of द्रव्यगुण and say how each is perceived.",
        "Relate them to the षट् पदार्थ of चरक सू. १ and explain सामान्य–विशेष सिद्धान्त.",
        "Explain कर्म, वीर्य, अधिकरण, काल, उपाय, फल from च. सू. २६/१३.",
    ],
    terms=[
        ("द्रव्यगुण", "drug and its properties (pharmacology of Ayurveda)", "subject name"),
        ("पदार्थ", "category / basic entity", "philosophy, DG"),
        ("द्रव्य", "substance, drug; substratum of गुण and कर्म", "च. सू. १/५१"),
        ("गुण", "property, quality", "च. सू. १/४९"),
        ("रस", "taste perceived by the tongue", "च. सू. १/६४"),
        ("विपाक", "post-digestive transformation of taste", "च. सू. २६/५८"),
        ("वीर्य", "potency — that by which a drug acts", "च. सू. २६/१३"),
        ("प्रभाव", "specific action not explained by रस etc.", "च. सू. २६/६७"),
        ("कर्म", "action", "च. सू. १/५२, २६/१३"),
        ("सामान्य", "similarity — cause of increase", "च. सू. १/४४"),
        ("विशेष", "dissimilarity — cause of decrease", "च. सू. १/४४"),
        ("समवाय", "inseparable relation", "च. सू. १/५०"),
    ],
    core=f"""
### 4.1 What the subject covers

The textbook definition (प्रियव्रत शर्मा) says द्रव्यगुण is the शास्त्र in which the गुण, कर्म and varied प्रयोग of द्रव्य are described in full. In practice it has three parts: **नाम-रूप** (identification, nomenclature, pharmacognosy), **गुण-कर्म** (the सप्त पदार्थ — this Paper I) and **प्रयोग** (the individual drugs — Paper II).

{shloka("ca1", [124, 125], anuvad="जैसे विष, शस्त्र, अग्नि और वज्र [घातक हैं], वैसे ही अनजाना औषध है; और भली-भाँति जाना हुआ औषध अमृत के समान है। नाम, रूप और गुण — इन तीनों से न जाना हुआ औषध, अथवा जाना हुआ पर अनुचित रूप से प्रयुक्त औषध, अनर्थ [हानि] का कारण बनता है।")}

### 4.2 The philosophical base — षट् पदार्थ

{shloka("ca1", [28, 29], anuvad="उन महर्षियों ने ज्ञान-चक्षु से सामान्य, विशेष, गुण, द्रव्य और कर्म को यथार्थ रूप में देखा, और समवाय को भी जानकर शास्त्रोक्त विधि का पालन किया; इससे उन्होंने परम सुख और दीर्घ जीवन प्राप्त किया।")}

{shloka("ca1", 44, anuvad="सभी भावों [पदार्थों] की वृद्धि का कारण सदा सामान्य है और ह्रास का कारण विशेष है; प्रवृत्ति [प्रयोग] दोनों की होती है।")}

{box("key", "सामान्य–विशेष is the logic of every prescription: a drug with गुण similar to a धातु increases it (मांस builds मांस), a drug with opposite गुण reduces it (रूक्ष reduces स्निग्ध कफ). This is why DG studies गुण first.")}

### 4.3 The सप्त पदार्थ of द्रव्यगुण

| पदार्थ | One-line meaning | How it is known |
|---|---|---|
| द्रव्य | substratum, the drug itself | sense perception, नाम-रूप |
| गुण | properties (गुर्वादि etc.) | touch, inference |
| रस | taste | tongue, on contact (निपात) |
| विपाक | taste after digestion | from the end result (कर्मनिष्ठा) |
| वीर्य | potency (शीत / उष्ण) | from contact and stay in the body |
| प्रभाव | specific action | only from the result; अचिन्त्य |
| कर्म | action | from the result |

{shloka("ca26", 13, anuvad="द्रव्य केवल गुण-प्रभाव से ही कार्मुक [कर्म करने वाले] नहीं होते; द्रव्य द्रव्य-प्रभाव, गुण-प्रभाव और द्रव्य-गुण-प्रभाव से, उस-उस काल में, उस-उस अधिकरण को पाकर, उस-उस युक्ति और प्रयोजन को ध्यान में रखकर जो करते हैं वह कर्म है; जिससे करते हैं वह वीर्य है; जहाँ करते हैं वह अधिकरण है; जब करते हैं वह काल है; जैसे करते हैं वह उपाय है; और जो सिद्ध करते हैं वह फल है।")}

{box("mem", "**द्र-गु-र-वि-वी-प्र-क** — द्रव्य, गुण, रस, विपाक, वीर्य, प्रभाव, कर्म. The first is the house; the next five are the tenants; the last is what they do.")}

### 4.4 द्रव्य, गुण, कर्म and समवाय (चरक's definitions)

{shloka("ca1", [51, 52], anuvad="जिसमें कर्म और गुण आश्रित रहते हैं और जो समवायी कारण है, वह द्रव्य है; गुण समवायी, निश्चेष्ट [क्रियारहित] कारण है। संयोग और विभाग में [द्रव्य में] आश्रित कारण कर्म है; करने योग्य की क्रिया कर्म है, और कर्म किसी अन्य की अपेक्षा नहीं करता।")}

{shloka("ca1", 50, anuvad="पृथ्वी आदि का अपने गुणों के साथ अपृथग्भाव [अलग न होना] समवाय माना गया है; वह नित्य है, क्योंकि जहाँ द्रव्य है वहाँ गुण अनियत नहीं होता।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **द्रव्य** (आश्रय) → holds → गुण · रस · विपाक · वीर्य · प्रभाव → produce → **कर्म** → seen as → **फल**
>
> च. सू. २६/१३: कर्म (what) · वीर्य (by what) · अधिकरण (where) · काल (when) · उपाय (how) · फल (result)""",
    clinical="""
Modern pharmacology splits the same ground into pharmacognosy (identity — नाम-रूप), pharmacodynamics (what the drug does — कर्म) and pharmacokinetics (what the body does to the drug — loosely विपाक). वीर्य is closest to "the active principle and its mechanism", but it is a classical concept, not a chemical one; use the comparison only to explain, not to equate.""",
    exam=dict(
        weight="Unit 1 carries little direct weight (≈1 mark), but सप्त पदार्थ and the च. सू. २६/१३ definitions are asked in viva and as 2-mark questions every year.",
        long=["Define द्रव्यगुण विज्ञान. Describe the सप्त पदार्थ with their mutual relation."],
        short=["सप्त पदार्थ of द्रव्यगुण", "सामान्य–विशेष सिद्धान्त", "कर्म–वीर्य–अधिकरण–काल–उपाय–फल (च. सू. २६/१३)"],
        viva=["Which पदार्थ is the आश्रय of the rest?", "Which is the cause of increase — सामान्य or विशेष?", "Define वीर्य as per च. सू. २६/१३.", "Which पदार्थ is called अचिन्त्य?"],
    ),
    mistakes=[
        "Listing the philosophical six (सामान्य, विशेष, गुण, द्रव्य, कर्म, समवाय) when asked for the सप्त पदार्थ of द्रव्यगुण — they are द्रव्य, गुण, रस, विपाक, वीर्य, प्रभाव, कर्म.",
        "Defining वीर्य as 'hot or cold' only. च. सू. २६/१३ defines it as येन कुर्वन्ति — the means by which a drug acts; शीत-उष्ण is its classification.",
    ],
    q=[
        ("Which is NOT among the सप्त पदार्थ of द्रव्यगुण?", ["विपाक", "प्रभाव", "समवाय", "कर्म"], 2, "समवाय is a philosophical पदार्थ, not one of the DG seven"),
        ("'येन कुर्वन्ति' defines", ["कर्म", "वीर्य", "उपाय", "अधिकरण"], 1, "च. सू. २६/१३"),
        ("Cause of increase of all भाव", ["विशेष", "सामान्य", "समवाय", "गुण"], 1, "च. सू. १/४४"),
        ("The substratum of गुण and कर्म", ["द्रव्य", "रस", "वीर्य", "प्रभाव"], 0, "च. सू. १/५१"),
    ],
))

# ------------------------------------------------------------ 02 dravya
NOTES.append(dict(
    n=2, slug="dravya-panchabhautika-vargikarana", samhita="charaka.sutra.01", dravya=True,
    title="द्रव्य — पाञ्चभौतिकत्व और वर्गीकरण (substance: five-element make-up and classification)",
    unit="Paper I · Unit 2 — Dravya · 6 marks · term 1",
    glance="""
Every द्रव्य (substance) is पाञ्चभौतिक (made of the five महाभूत) — चरक सू. २६/१०.
The dominant भूत decides its गुण and कर्म: पार्थिव drugs build and stabilise, आप्य drugs moisten and bind, आग्नेय drugs burn and digest, वायव्य drugs dry and lighten, आकाशीय drugs create space.
चरक classifies द्रव्य by origin (जाङ्गम, औद्भिद, पार्थिव), by action (दोषप्रशमन, धातुप्रदूषण, स्वस्थवृत्तिकर) and by life (चेतन, अचेतन).
Plants (औद्भिद) are of four kinds: वनस्पति, वानस्पत्य, वीरुध्, ओषधि.
चरक's conclusion: there is nothing in the world that is not a medicine, used with the right युक्ति.""",
    objectives=[
        "Define द्रव्य and state its पाञ्चभौतिक composition with the गुण and कर्म of each भौतिक type.",
        "Classify द्रव्य as per चरक by origin, action and चेतना.",
        "Explain the four kinds of औद्भिद द्रव्य with examples.",
        "Explain नानौषधिभूतं जगति किंचित् द्रव्यम्.",
    ],
    terms=[
        ("पाञ्चभौतिक", "made of the five महाभूत", "च. सू. २६/१०"),
        ("पार्थिव", "earth-dominant", "च. सू. २६/११"),
        ("आप्य", "water-dominant", "च. सू. २६/११"),
        ("आग्नेय", "fire-dominant", "च. सू. २६/११"),
        ("वायव्य", "air-dominant", "च. सू. २६/११"),
        ("आकाशीय / नाभस", "space-dominant", "च. सू. २६/११"),
        ("जाङ्गम", "of animal origin", "च. सू. १/६८"),
        ("औद्भिद", "of plant origin", "च. सू. १/६८, ७१"),
        ("पार्थिव (भौम)", "of mineral origin", "च. सू. १/७०–७१"),
        ("वनस्पति", "tree bearing fruit without visible flowers", "च. सू. १/७२"),
        ("वानस्पत्य", "tree bearing flowers and fruit", "च. सू. १/७२"),
        ("वीरुध्", "creeper / spreading plant", "च. सू. १/७२"),
        ("ओषधि", "plant that dies after fruiting", "च. सू. १/७२"),
    ],
    core=f"""
### 4.1 Every द्रव्य is पाञ्चभौतिक

{shloka("ca26", 10, anuvad="पहले द्रव्य-भेद को ध्यान में रखकर कुछ कहेंगे। इस प्रसंग में सब द्रव्य पाञ्चभौतिक है; वह चेतन और अचेतन [दो प्रकार का] है; उसके गुण शब्द आदि [अर्थ] तथा गुरु आदि से लेकर द्रव तक हैं; और कर्म वमन आदि पाँच प्रकार का कहा गया है।")}

### 4.2 The five भौतिक types (च. सू. २६/११)

| Type | Dominant गुण | कर्म (actions) |
|---|---|---|
| पार्थिव | गुरु, खर, कठिन, मन्द, स्थिर, विशद, सान्द्र, स्थूल, गन्ध | उपचय (building), संघात (compactness), गौरव, स्थैर्य |
| आप्य | द्रव, स्निग्ध, शीत, मन्द, मृदु, पिच्छिल, रस | उपक्लेद (moistening), स्नेह, बन्ध (binding), विष्यन्द, मार्दव, प्रह्लाद |
| आग्नेय | उष्ण, तीक्ष्ण, सूक्ष्म, लघु, रूक्ष, विशद, रूप | दाह, पाक, प्रभा, प्रकाश, वर्ण |
| वायव्य | लघु, शीत, रूक्ष, खर, विशद, सूक्ष्म, स्पर्श | रौक्ष्य, ग्लानि, विचार (movement), वैशद्य, लाघव |
| आकाशीय | मृदु, लघु, सूक्ष्म, श्लक्ष्ण, शब्द | मार्दव, सौषिर्य (porosity), लाघव |

{shloka("ca26", 11, part=("तत्र द्रव्याणि", "स्थैर्यकराणि"), anuvad="उनमें जो द्रव्य गुरु, खर, कठिन, मन्द, स्थिर, विशद, सान्द्र, स्थूल और गन्ध गुण की अधिकता वाले हैं, वे पार्थिव हैं; वे उपचय, संघात, गौरव और स्थैर्य करते हैं। [शेष चार भूतों का वर्णन ऊपर की तालिका में है।]")}

### 4.3 Everything is a medicine

{shloka("ca26", 12, anuvad="इस उपदेश के अनुसार जगत में कोई भी द्रव्य ऐसा नहीं मिलता जो औषध न हो — उस-उस युक्ति और उस-उस प्रयोजन को ध्यान में रखकर।")}

### 4.4 चरक's classifications

{shloka("ca1", 67, anuvad="कोई द्रव्य दोषों का प्रशमन करता है, कोई धातुओं को दूषित करता है, और कोई स्वस्थवृत्त [स्वास्थ्य-रक्षा] में हितकर माना गया है — इस प्रकार द्रव्य तीन प्रकार का कहा जाता है।")}

{shloka("ca1", 68, anuvad="वह फिर [उत्पत्ति से] तीन प्रकार का कहा गया है — जाङ्गम, औद्भिद और पार्थिव। मधु, गोरस [दूध आदि], पित्त, वसा, मज्जा, रक्त, मांस [आदि जाङ्गम द्रव्य हैं]।")}

{shloka("ca1", [70, 71], anuvad="सुवर्ण, पाँच [धातु] अपने मलों सहित, बालू, सुधा [चूना], मनःशिला, हरताल, मणि, लवण, गैरिक और अञ्जन — यह भौम [पार्थिव] औषध कहा गया है। औद्भिद चार प्रकार का है — वनस्पति, वीरुध्, वानस्पत्य और ओषधि।")}

{shloka("ca1", 72, anuvad="जिनमें [बिना प्रकट पुष्प के] फल लगते हैं वे वनस्पति; जिनमें पुष्प और फल दोनों लगते हैं वे वानस्पत्य; जो फल पकने पर नष्ट हो जाते हैं वे ओषधि; और जो प्रतान [फैलने वाली शाखाओं/लताओं] वाले हैं वे वीरुध् कहे गए हैं।")}

{shloka("ca1", 48, anuvad="आकाश आदि [पाँच भूत], आत्मा, मन, काल और दिशा — यह द्रव्य-संग्रह है। इन्द्रिय-युक्त द्रव्य चेतन है और इन्द्रिय-रहित अचेतन।")}

| Basis | Classes (चरक) | Examples |
|---|---|---|
| Origin (योनि) | जाङ्गम · औद्भिद · पार्थिव | मधु, घृत · गुडूची · गैरिक |
| Action (कर्म) | दोषप्रशमन · धातुप्रदूषण · स्वस्थवृत्तिकर | त्रिफला · विरुद्ध आहार · रक्तशालि, जल |
| चेतना | चेतन · अचेतन | animals · minerals |
| औद्भिद form | वनस्पति · वानस्पत्य · वीरुध् · ओषधि | उदुम्बर · आम्र · गुडूची · शालि, यव |

Later classifications to know by name: सुश्रुत's कारण-कार्य and स्थावर-जङ्गम; the nighantu वर्ग (e.g. गुडूच्यादि, कर्पूरादि in भावप्रकाश); and modern botanical families (see Note 11).

{box("key", "Open the **Dravya cards** (button below) and check the `rasa / guna / virya / vipaka` of आमलकी, गुडूची and शुण्ठी — each is an औद्भिद द्रव्य; try to guess its dominant भूत from its गुण.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **द्रव्य** → by योनि: जाङ्गम | औद्भिद (वनस्पति · वानस्पत्य · वीरुध् · ओषधि) | पार्थिव
> → by कर्म: दोषप्रशमन | धातुप्रदूषण | स्वस्थवृत्तिकर
> → by भूत: पार्थिव · आप्य · आग्नेय · वायव्य · आकाशीय""",
    clinical="""
The पाञ्चभौतिक reading of a drug is a way of predicting its action from its sensory and physical properties. Modern pharmacognosy classifies the same drugs by taxonomy (family, genus), by chemical constituents (alkaloids, glycosides, tannins…) and by pharmacological action. A useful bridge: astringent (कषाय, पार्थिव-वायव्य) drugs are often tannin-rich; bitter (तिक्त) drugs are often alkaloid- or glycoside-rich.""",
    exam=dict(
        weight="Unit 2 (Dravya) carries about 6 marks in Paper I. पाञ्चभौतिक गुण-कर्म and चरक's classifications are frequent 5-mark short notes.",
        long=["Define द्रव्य. Describe its पाञ्चभौतिक constitution and classification according to चरक."],
        short=["पार्थिव द्रव्य — गुण and कर्म", "औद्भिद द्रव्य के चार भेद", "त्रिविध द्रव्य (च. सू. १/६७)", "नानौषधिभूतं जगति किंचित् द्रव्यम्"],
        viva=["Which भूत gives सौषिर्य?", "What is the difference between वनस्पति and वानस्पत्य?", "Name four पार्थिव (भौम) औषध.", "Is कर्म वमन आदि five-fold or six-fold in च. सू. २६/१०?"],
    ),
    mistakes=[
        "Swapping वनस्पति and वानस्पत्य: वनस्पति = फलैः (fruit without visible flowers), वानस्पत्य = पुष्पैः फलैः अपि (flowers and fruit).",
        "Writing 'पार्थिव' only for minerals. In च. सू. २६/११ पार्थिव is a भौतिक type of any द्रव्य; in च. सू. १/६८ it is a source class. Say which one you mean.",
    ],
    q=[
        ("ओषधि is a plant that", ["bears fruit without flowers", "dies after fruiting", "is a creeper", "is a tall tree"], 1, "फलपाकान्ताः — च. सू. १/७२"),
        ("सौषिर्य (porosity) is a कर्म of", ["पार्थिव", "आप्य", "आकाशीय", "आग्नेय"], 2, "च. सू. २६/११"),
        ("Which is NOT a source class in च. सू. १/६८?", ["जाङ्गम", "औद्भिद", "पार्थिव", "आग्नेय"], 3, "जाङ्गमौद्भिदपार्थिवम्"),
        ("दाह, पाक, प्रभा are कर्म of", ["आग्नेय", "वायव्य", "आप्य", "पार्थिव"], 0, "च. सू. २६/११"),
    ],
))

# ------------------------------------------------------------ 03 rasa I
NOTES.append(dict(
    n=3, slug="rasa-utpatti-shad-rasa", samhita="charaka.sutra.01", dravya=True,
    title="रस — परिभाषा, षड् रस और उत्पत्ति (taste: definition, six tastes and origin)",
    unit="Paper I · Unit 4 — Rasa · 11 marks · term 1",
    glance="""
रस (taste) is the object of the tongue; its material base is जल and पृथ्वी, and the other three भूत shape its variety (चरक सू. १/६४).
There are exactly six रस: मधुर, अम्ल, लवण, कटु, तिक्त, कषाय (च. सू. १/६५, २६/९).
आत्रेय settles a debate of sages who counted one to countless रस; he rejects क्षार and अव्यक्त as रस.
Each रस comes from two dominant भूत (च. सू. २६/४०); अनुरस is the faint secondary taste.
मधुर, अम्ल, लवण pacify वात; कषाय, मधुर, तिक्त pacify पित्त; कषाय, कटु, तिक्त pacify कफ.""",
    objectives=[
        "Define रस and state its आश्रय (substratum) and निर्वृत्ति (formation).",
        "Explain the रस-संख्या debate of च. सू. २६ and आत्रेय's conclusion.",
        "Give the पाञ्चभौतिक composition of each रस (चरक vs सुश्रुत).",
        "Define अनुरस and state the दोष effect of each रस.",
    ],
    terms=[
        ("रस", "taste", "च. सू. १/६४"),
        ("रसना", "tongue (organ of taste)", "च. सू. १/६४"),
        ("मधुर / स्वादु", "sweet", "च. सू. १/६५"),
        ("अम्ल", "sour", "च. सू. १/६५"),
        ("लवण", "salty", "च. सू. १/६५"),
        ("कटु", "pungent", "च. सू. १/६५"),
        ("तिक्त", "bitter", "च. सू. १/६५"),
        ("कषाय", "astringent", "च. सू. १/६५"),
        ("अनुरस", "secondary, faint taste", "च. सू. २६/२८"),
        ("अव्यक्त", "unmanifest (taste)", "च. सू. २६/८–९"),
        ("क्षार", "alkali — a द्रव्य, not a रस", "च. सू. २६/९"),
        ("योनि", "source", "च. सू. २६/९"),
    ],
    core=f"""
### 4.1 Definition

{shloka("ca1", 64, anuvad="रसना [जिह्वा] का विषय रस है; उसका द्रव्य [आश्रय] जल और पृथ्वी है; उसकी उत्पत्ति और विशेषता में आकाश आदि तीन [भूत] कारण होते हैं।")}

{shloka("ca1", 65, anuvad="मधुर, अम्ल, लवण, कटु, तिक्त और कषाय — यह छह रसों का संग्रह कहा गया है।")}

### 4.2 The रस debate (आत्रेयभद्रकाप्यीय)

In the चैत्ररथ forest the sages argued about the number of रस: भद्रकाप्य said one (it is not different from water), शाकुन्तेय two (छेदनीय, उपशमनीय), पूर्णाक्ष three (adding साधारण), हिरण्याक्ष four, कुमारशिरा भरद्वाज five (भौम, औदक, आग्नेय, वायव्य, आन्तरिक्ष), वायोर्विद six (गुरु, लघु…), निमि seven (adding क्षार), बडिश eight (adding अव्यक्त) and काङ्कायन countless.

{shloka("ca26", 9, part=("षडेव रसा", "द्रव्यसंज्ञकेषु गुणा गुरुलघुशीतोष्णस्निग्धरूक्षाद्याः"), anuvad="भगवान आत्रेय पुनर्वसु ने कहा — रस छह ही हैं: मधुर, अम्ल, लवण, कटु, तिक्त, कषाय। इन छह रसों की योनि [उत्पत्ति-स्थान] जल है; छेदन और उपशमन — दो कर्म हैं; उन दोनों के मिश्रण से साधारणत्व है; स्वादु-अस्वादुता रुचि है; हित-अहित प्रभाव हैं; पञ्चमहाभूत के विकार [द्रव्य] आश्रय हैं, जो प्रकृति, विकृति, विचार, देश और काल के वश में हैं; उन द्रव्य-संज्ञक आश्रयों में गुरु, लघु, शीत, उष्ण, स्निग्ध, रूक्ष आदि गुण रहते हैं।")}

{shloka("ca26", 9, part=("क्षरणात् क्षारः", "करणाभिनिर्वृत्तम्"), anuvad="क्षरण के कारण क्षार [कहलाता] है; वह रस नहीं, द्रव्य है — अनेक रसों से उत्पन्न, अनेक रस वाला, कटु-लवण प्रधान, अनेक इन्द्रिय-विषयों से युक्त, और [पकाने आदि] क्रिया से बनाया हुआ।")}

{box("key", "आत्रेय's three rejections: **क्षार** is a द्रव्य (made by processing, many रस); **अव्यक्त** is only the latent state of रस in water or in an अनुरस; **अपरिसंख्येय** confuses the countless आश्रय with the six रस themselves.")}

### 4.3 पाञ्चभौतिक origin of the six रस

{shloka("ca26", 40, part=("तेषां षण्णां", "कषाय इति ।"), anuvad="उन छह रसों में सोम [जल] गुण की अधिकता से मधुर रस, पृथ्वी और अग्नि की अधिकता से अम्ल, जल और अग्नि की अधिकता से लवण, वायु और अग्नि की अधिकता से कटु, वायु और आकाश की अधिकता से तिक्त, तथा वायु और पृथ्वी की अधिकता से कषाय रस [बनता] है।")}

| रस | चरक (च. सू. २६/४०) | सुश्रुत (textbook) |
|---|---|---|
| मधुर | जल (सोम) | पृथ्वी + जल |
| अम्ल | पृथ्वी + अग्नि | जल + अग्नि |
| लवण | जल + अग्नि | पृथ्वी + अग्नि |
| कटु | वायु + अग्नि | वायु + अग्नि |
| तिक्त | वायु + आकाश | वायु + आकाश |
| कषाय | वायु + पृथ्वी | पृथ्वी + वायु |

{shloka("ca26", 41, anuvad="उनमें अग्नि और वायु प्रधान रस प्रायः ऊर्ध्वभागी [ऊपर की ओर जाने वाले] होते हैं — वायु के लघु और ऊपर उठने के स्वभाव तथा अग्नि के ऊपर जलने के स्वभाव से; जल और पृथ्वी प्रधान रस प्रायः अधोभागी होते हैं — पृथ्वी के गुरु और जल के नीचे बहने के स्वभाव से; और मिश्रित स्वभाव वाले उभयभागी होते हैं।")}

### 4.4 रस and अनुरस

{shloka("ca26", 28, anuvad="सूखे द्रव्य में और [चखने के] आरम्भ में जो रस स्पष्ट दिखाई देता है वह रस है; इसके विपरीत [अस्पष्ट, बाद में या गीले में दिखने वाला] अनुरस है। सातवाँ रस नहीं है।")}

### 4.5 रस and दोष

{shloka("ca1", 66, anuvad="मधुर, अम्ल और लवण वायु को जीतते हैं; कषाय, मधुर और तिक्त पित्त को; और कषाय, कटु तथा तिक्त कफ को जीतते हैं।")}

{box("mem", "**वात — म-अ-ल** · **पित्त — क-म-ति** · **कफ — क-क-ति**. मधुर appears in two (वात, पित्त), कषाय and तिक्त in two (पित्त, कफ). Each दोष is *increased* by the remaining three.")}

Dravya cards example: आमलकी has five रस (लवण-वर्जित) with अम्ल प्रधान — open its card to see the अनुरस pattern.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> मधुर (जल) · अम्ल (पृथ्वी+अग्नि) · लवण (जल+अग्नि) · कटु (वायु+अग्नि) · तिक्त (वायु+आकाश) · कषाय (वायु+पृथ्वी)
>
> ऊर्ध्वभागी: अग्नि-वायु रस · अधोभागी: जल-पृथ्वी रस
> Colour key: वात-शामक (blue) म-अ-ल · पित्त-शामक (red) क-म-ति · कफ-शामक (green) क-क-ति""",
    clinical="""
Modern physiology recognises five basic tastes (sweet, sour, salty, bitter, umami) sensed by taste receptor cells; pungency (कटु) is a chemesthetic sensation (e.g. TRPV1 for capsaicin, piperine), and astringency (कषाय) is a tactile drying sensation from tannins binding salivary proteins. So the six रस map well onto taste + mouth-feel, which is why रस is classically perceived on contact (निपात).""",
    exam=dict(
        weight="Unit 4 (Rasa) is one of the heaviest in Paper I (≈11 marks). The रस debate, पाञ्चभौतिक origin and रस–दोष relation are near-certain questions.",
        long=["Define रस. Describe the रस-संख्या debate of च. सू. २६ and the पाञ्चभौतिक composition of the six रस."],
        short=["Why क्षार is not a रस", "रस and अनुरस", "रस–दोष सम्बन्ध", "ऊर्ध्वभागी and अधोभागी रस"],
        viva=["Who proposed eight रस?", "Which भूत are the आश्रय of रस?", "Which रस is formed from वायु + आकाश?", "Which रस pacify both वात and पित्त?"],
    ),
    mistakes=[
        "Mixing the चरक and सुश्रुत compositions of मधुर, अम्ल and लवण — in चरक मधुर is सोम/जल-dominant, अम्ल is पृथ्वी+अग्नि and लवण is जल+अग्नि.",
        "Calling क्षार the seventh रस. आत्रेय (च. सू. २६/९) says it is a द्रव्य made by processing.",
    ],
    q=[
        ("Number of रस according to आत्रेय", ["5", "6", "7", "8"], 1, "षडेव रसाः — च. सू. २६/९"),
        ("तिक्त रस is dominant in", ["वायु + आकाश", "वायु + अग्नि", "पृथ्वी + अग्नि", "जल + अग्नि"], 0, "च. सू. २६/४०"),
        ("Who held रस to be countless?", ["भद्रकाप्य", "निमि", "बडिश", "काङ्कायन"], 3, "च. सू. २६/८"),
        ("रस pacifying कफ", ["मधुर, अम्ल, लवण", "कषाय, मधुर, तिक्त", "कषाय, कटु, तिक्त", "अम्ल, लवण, कटु"], 2, "च. सू. १/६६"),
    ],
))

# ------------------------------------------------------------ 04 rasa II
NOTES.append(dict(
    n=4, slug="rasa-upalabdhi-gunakarma", samhita="charaka.sutra.01", dravya=True,
    title="रस उपलब्धि, गुण-कर्म और अतियोग (perceiving each taste, its actions and its overuse)",
    unit="Paper I · Unit 4 — Rasa · 11 marks · term 1",
    glance="""
Each रस has a typical feel in the mouth by which it is identified (रस उपलब्धि / रस लक्षण, च. सू. २६/७४–७९).
Each रस has a set of गुण and कर्म, and causes predictable disease when overused (अतियोग, च. सू. २६/४३).
मधुर builds all धातु; अम्ल kindles अग्नि; लवण liquefies and clears channels; कटु cleans the mouth and reduces कफ; तिक्त cures fever, itching and कृमि; कषाय heals and binds.
रस also carry गुण in graded strength (रूक्ष, स्निग्ध, उष्ण, शीत, गुरु, लघु — च. सू. २६/५३–५६).
रस-स्कन्ध (groups of drugs by रस) are taught in चरक विमान ८ — key members are listed below.""",
    objectives=[
        "Identify each रस by its mouth-feel (रस उपलब्धि).",
        "State the गुण, कर्म and अतियोग-जन्य विकार of each रस.",
        "Rank रस by रूक्ष, स्निग्ध, उष्ण, शीत, गुरु and लघु (प्रवर-मध्य-अवर).",
        "Give two drugs of each रस-स्कन्ध.",
    ],
    terms=[
        ("रस उपलब्धि", "how a रस is recognised in the mouth", "च. सू. २६/७४–७९"),
        ("निपात", "first contact with the tongue", "च. सू. २६/६६, ७७"),
        ("अतियोग", "excessive use", "च. सू. २६/४३"),
        ("प्रह्लाद", "pleasant, gladdening feel", "च. सू. २६/७४, ७८"),
        ("वैशद्य", "clearness, non-sliminess", "च. सू. २६/७८–७९"),
        ("दन्तहर्ष", "teeth set on edge", "च. सू. २६/७५"),
        ("विष्यन्द", "flowing, liquefying", "च. सू. २६/७६"),
        ("जाड्य", "numbness, stiffness of tongue", "च. सू. २६/७९"),
        ("लेखन", "scraping (fat, tissues)", "च. सू. २६/४३"),
        ("रस-स्कन्ध", "group of drugs of one रस", "च. वि. ८"),
    ],
    core=f"""
### 4.1 रस उपलब्धि — identifying each रस

{shloka("ca26", 74, anuvad="मुख में रखा मधुर रस स्नेहन, प्रीणन, आह्लाद और मृदुता से पहचाना जाता है; वह मुख में फैलकर मानो लेप-सा कर देता है।")}

{shloka("ca26", 75, anuvad="दाँतों के खट्टे होने, मुख से स्राव, पसीना आने, मुख के जाग उठने और मुख-कण्ठ में विदाह [जलन] से — चखते ही उसे अम्ल रस कहना चाहिए।")}

{shloka("ca26", 76, anuvad="जो मुख में घुलकर क्लेद, विष्यन्द और मृदुता शीघ्र उत्पन्न करे, और मुख में विदाह करे, उसे लवण जानना चाहिए।")}

{shloka("ca26", 77, anuvad="जो लगते ही [जिह्वा को] उत्तेजित करे, मानो चुभे, मुख-नाक-आँख में जलन करे और स्राव कराए, वह कटु कहा गया है।")}

{shloka("ca26", 78, anuvad="जो लगते ही रसना [की ग्रहण-शक्ति] को रोक दे, स्वादिष्ट न लगे, और मुख में विशदता, शोष [सूखापन] तथा प्रह्लाद उत्पन्न करे, वह तिक्त है।")}

{shloka("ca26", 79, anuvad="जो रस विशदता, स्तम्भ और जड़ता से रसना को युक्त करे और मानो कण्ठ को बाँध दे, वह कषाय है; वह विकासी भी है।")}

### 4.2 गुण, कर्म and अतियोग (च. सू. २६/४३)

| रस | गुण | Key कर्म | अतियोग causes |
|---|---|---|---|
| मधुर | स्निग्ध, शीत, गुरु | सप्तधातु-ओज-शुक्र वर्धन, आयुष्य, बल-वर्ण, पित्त-विष-वात हर, सन्धानकर | स्थौल्य, आलस्य, अग्निमान्द्य, प्रमेह-type कफ रोग, गलगण्ड |
| अम्ल | लघु, उष्ण, स्निग्ध | रोचन, दीपन, बृंहण, वातानुलोमन, हृद्य | दन्तहर्ष, पित्तवृद्धि, रक्तदुष्टि, शोथ, व्रण-पाक |
| लवण | (नात्यर्थ) गुरु, स्निग्ध, उष्ण | पाचन, क्लेदन, दीपन, छेदन, भेदन, मार्ग-विशोधन | पित्तकोप, रक्तवृद्धि, वलि-पलित-खालित्य, अम्लपित्त, वातरक्त |
| कटु | लघु, उष्ण, रूक्ष | मुख-शोधन, दीपन, कृमिघ्न, कण्डूघ्न, लेखन, श्लेष्म-शमन | पुंस्त्वहानि, भ्रम, तृष्णा, वातज विकार |
| तिक्त | रूक्ष, शीत, लघु | अरोचकघ्न, विषघ्न, कृमिघ्न, ज्वरघ्न, कुष्ठ-कण्डू-दाह शमन, लेखन | धातु-शोष, कार्श्य, वातज विकार |
| कषाय | रूक्ष, शीत, अलघु (गुरु) | संशमन, संग्राही, सन्धानकर, रोपण, स्तम्भन, कफ-रक्त-पित्त शमन | आस्यशोष, आध्मान, विबन्ध, पक्षवध, आक्षेपक |

{shloka("ca26", 43, part=("तत्र मधुरो रसः", "स्निग्धः शीतो गुरुश्च ।"), anuvad="उनमें मधुर रस शरीर के लिए सात्म्य होने से रस, रक्त, मांस, मेद, अस्थि, मज्जा, ओज और शुक्र को बढ़ाता है; आयुष्य है; छह इन्द्रियों को प्रसन्न करता है; बल और वर्ण देता है; पित्त, विष और वात को नष्ट करता है; तृष्णा और दाह को शान्त करता है; त्वचा, केश और कण्ठ के लिए हितकर, बल्य, प्रीणन, जीवन, तर्पण, बृंहण और स्थैर्यकर है; क्षीण और क्षत को जोड़ता है; नाक, मुख, कण्ठ, ओठ और जीभ को प्रसन्न करता है; दाह और मूर्छा को शान्त करता है; भौंरों और चींटियों को सबसे प्रिय है; और स्निग्ध, शीत तथा गुरु है।")}

{shloka("ca26", 43, part=("तिक्तो रसः स्वयमरोचिष्णुर्", "रूक्षः शीतो लघुश्च ।"), anuvad="तिक्त रस स्वयं अरुचिकर होते हुए भी अरोचक को नष्ट करता है; विषघ्न, कृमिघ्न है; मूर्छा, दाह, कण्डू, कुष्ठ और तृष्णा को शान्त करता है; त्वचा और मांस को स्थिर करता है; ज्वरघ्न, दीपन, पाचन, स्तन्य-शोधन और लेखन है; क्लेद, मेद, वसा, मज्जा, लसीका, पूय, स्वेद, मूत्र, पुरीष, पित्त और श्लेष्मा को सुखाता है; और रूक्ष, शीत तथा लघु है।")}

{shloka("ca26", 44, anuvad="ये छह रस अलग-अलग या मिलाकर उचित मात्रा में भली-भाँति प्रयुक्त होने पर सब प्राणियों का उपकार करते हैं; और इसके विपरीत प्रयुक्त होने पर अपकार करते हैं; इसलिए विद्वान उपकार के लिए ही इन्हें उचित मात्रा में प्रयोग करे।")}

### 4.3 Grading of गुण among रस (च. सू. २६/५३–५६)

{shloka("ca26", [53, 54, 55, 56], anuvad="रूक्षता के कारण रूक्ष रसों में कषाय उत्तम, कटु मध्यम और तिक्त अवर है; उष्णता के कारण उष्ण रसों में लवण श्रेष्ठ, अम्ल मध्यम और कटु अन्तिम है; स्नेह के कारण स्निग्ध रसों में मधुर श्रेष्ठ, अम्ल मध्यम और लवण अन्तिम कहा जाता है। शीतता में कषाय मध्यम, मधुर उत्कृष्ट और तिक्त अवर है; गुरुता में मधुर अधिक, कषाय [मध्यम] और लवण अवर है। लघुता में अम्ल से कटु और उससे तिक्त उत्तरोत्तर उत्तम है; कुछ आचार्य लघु रसों में लवण को अवर मानते हैं।")}

| गुण | Highest → lowest |
|---|---|
| रूक्ष | कषाय → कटु → तिक्त |
| उष्ण | लवण → अम्ल → कटु |
| स्निग्ध | मधुर → अम्ल → लवण |
| शीत | मधुर → कषाय → तिक्त |
| गुरु | मधुर → कषाय → लवण |
| लघु | तिक्त → कटु → अम्ल |

### 4.4 रस-स्कन्ध (textbook summary, चरक विमान ८)

चरक विमान ८ groups drugs by their dominant रस (मधुर स्कन्ध, अम्ल स्कन्ध …) for quick selection. Exam-level members: **मधुर** — यष्टीमधु, शतावरी, विदारी, द्राक्षा; **अम्ल** — आमलक, दाडिम, वृक्षाम्ल; **लवण** — सैन्धव, सौवर्चल, विड; **कटु** — पिप्पली, मरिच, शुण्ठी, चित्रक; **तिक्त** — निम्ब, गुडूची, कटुकी, किराततिक्त; **कषाय** — हरीतकी, लोध्र, खदिर, अर्जुन. (विमान ८ verses are not yet in the app — see review list.)

{box("mem", "Mouth-feel shortcut: मधुर **coats**, अम्ल **sets teeth on edge**, लवण **makes saliva flow**, कटु **stings**, तिक्त **blanks the tongue**, कषाय **ties the throat**.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> रूक्ष ↑: कषाय > कटु > तिक्त · स्निग्ध ↑: मधुर > अम्ल > लवण
> उष्ण ↑: लवण > अम्ल > कटु · शीत ↑: मधुर > कषाय > तिक्त
> गुरु ↑: मधुर > कषाय > लवण · लघु ↑: तिक्त > कटु > अम्ल""",
    clinical="""
Several classical रस actions have modern parallels: bitter (तिक्त) drugs such as Andrographis (किराततिक्त/कालमेघ) and Neem are studied for antipyretic, antimicrobial and hepatoprotective effects; astringent (कषाय) tannin-rich drugs (हरीतकी, लोध्र) are used for diarrhoea and wound healing; excess salt (लवण अतियोग) links to hypertension and fluid retention; excess sugar (मधुर अतियोग) to obesity and diabetes.""",
    exam=dict(
        weight="रस-लक्षण and the गुण-कर्म of individual रस are asked as 5-mark short notes; the गुण gradation table is a favourite MCQ source (AIAPGET too).",
        long=["Describe the लक्षण, गुण, कर्म and अतियोग-जन्य विकार of the six रस according to च. सू. २६."],
        short=["रस उपलब्धि", "तिक्त रस — गुण-कर्म", "कषाय रस अतियोग", "रसों में गुण का तारतम्य"],
        viva=["Which रस is most रूक्ष?", "Which रस is most उष्ण?", "Which रस 'ties' the throat?", "Name two drugs of the तिक्त स्कन्ध."],
    ),
    mistakes=[
        "Calling कषाय लघु. च. सू. २६/४३ reads शीतोऽलघुश्च — कषाय is guru (अलघु).",
        "Ranking कटु as the most उष्ण. In च. सू. २६/५३–५४ लवण is the most उष्ण, अम्ल middle, कटु last.",
    ],
    q=[
        ("Most रूक्ष रस", ["तिक्त", "कटु", "कषाय", "लवण"], 2, "च. सू. २६/५३"),
        ("Most उष्ण रस", ["कटु", "अम्ल", "लवण", "तिक्त"], 2, "च. सू. २६/५३–५४"),
        ("'दन्तहर्ष' identifies", ["अम्ल", "लवण", "कटु", "कषाय"], 0, "च. सू. २६/७५"),
        ("Which रस is guru (अलघु)?", ["कटु", "तिक्त", "अम्ल", "कषाय"], 3, "च. सू. २६/४३"),
    ],
))

# ------------------------------------------------------------ 05 guna
NOTES.append(dict(
    n=5, slug="guna-gurvadi-paradi", samhita="charaka.sutra.01", dravya=False,
    title="गुण — गुर्वादि और परादि गुण (properties: the twenty physical and ten therapeutic properties)",
    unit="Paper I · Unit 3 — Guna · 11 marks · term 1",
    glance="""
गुण (property) lives in द्रव्य, is itself inactive, and is the commonest reason a drug acts (च. सू. १/५१).
चरक counts 41 गुण: ५ सार्थ (sense objects), २० गुर्वादि (physical), ६ आध्यात्मिक (बुद्धि to प्रयत्न) and १० परादि (therapeutic tools).
The 20 गुर्वादि form 10 opposite pairs — the core of दोष treatment by विपरीत गुण.
The 10 परादि (पर, अपर, युक्ति, संख्या, संयोग, विभाग, पृथक्त्व, परिमाण, संस्कार, अभ्यास) are what a physician uses to make treatment work (च. सू. २६/२९–३५).
शार्ङ्गधर (पू. ४) shows how combinations of गुर्वादि make a drug लङ्घन, बृंहण, स्नेहन, रूक्षण or स्वेदन.""",
    objectives=[
        "Define गुण and list the 41 गुण of चरक.",
        "Write the 20 गुर्वादि गुण as 10 pairs with their पाञ्चभौतिक basis and कर्म.",
        "Define the 10 परादि गुण with a clinical example of each.",
        "Explain how groups of गुण make a drug बृंहण, लङ्घन, स्नेहन, रूक्षण, स्वेदन.",
    ],
    terms=[
        ("गुर्वादि गुण", "the 20 physical properties beginning with गुरु", "च. सू. १/४९"),
        ("परादि गुण", "the 10 therapeutic properties beginning with पर", "च. सू. २६/२९–३०"),
        ("सार्थ", "the five sense objects (शब्द, स्पर्श, रूप, रस, गन्ध)", "च. सू. १/४९"),
        ("आध्यात्मिक गुण", "बुद्धि, इच्छा, द्वेष, सुख, दुःख, प्रयत्न", "च. सू. १/४९"),
        ("पर / अपर", "superior / inferior; suitable / unsuitable", "च. सू. २६/३१"),
        ("युक्ति", "rational planning", "च. सू. २६/३१"),
        ("संस्कार", "processing that changes गुण", "च. सू. २६/३४"),
        ("अभ्यास", "repeated use", "च. सू. २६/३४"),
        ("पिच्छिल", "slimy", "शा. पू. ४/३२"),
        ("विशद", "clear, non-slimy", "शा. पू. ४/३३"),
        ("सान्द्र", "dense, solid", "शा. पू. ४/३३"),
        ("श्लक्ष्ण", "smooth", "शा. पू. ४/३१"),
    ],
    core=f"""
### 4.1 चरक's 41 गुण

{shloka("ca1", 49, anuvad="इन्द्रियों के विषय [शब्द आदि], गुरु आदि [बीस], बुद्धि, और प्रयत्न तक के [इच्छा, द्वेष, सुख, दुःख, प्रयत्न], तथा पर आदि [दस] — ये गुण कहे गए हैं; प्रयत्न आदि [से होने वाली] चेष्टा कर्म कहलाती है।")}

| Group | Count | Members |
|---|---|---|
| सार्थ (वैशेषिक) | 5 | शब्द, स्पर्श, रूप, रस, गन्ध |
| गुर्वादि (शारीरिक) | 20 | see 4.2 |
| आध्यात्मिक | 6 | बुद्धि, इच्छा, द्वेष, सुख, दुःख, प्रयत्न |
| परादि (चिकित्सीय) | 10 | पर, अपर, युक्ति, संख्या, संयोग, विभाग, पृथक्त्व, परिमाण, संस्कार, अभ्यास |
| **Total** | **41** | |

### 4.2 The 20 गुर्वादि गुण (10 pairs)

| Pair | Dominant भूत | कर्म of the first | कर्म of the second |
|---|---|---|---|
| गुरु – लघु | पृथ्वी-जल / अग्नि-वायु-आकाश | बृंहण, कफवर्धन | लङ्घन, कफहर |
| शीत – उष्ण | जल / अग्नि | स्तम्भन, पित्तशामक | स्वेदन, पाचन |
| स्निग्ध – रूक्ष | जल / वायु, अग्नि | स्नेहन, वातहर | शोषण, कफहर |
| मन्द – तीक्ष्ण | पृथ्वी-जल / अग्नि | शमन, slow action | शोधन, quick action |
| स्थिर – सर | पृथ्वी / जल-वायु | धारण (holds वात, मल) | प्रेरण (moves them) |
| मृदु – कठिन | जल-आकाश / पृथ्वी | शिथिलता | दृढ़ता |
| विशद – पिच्छिल | पृथ्वी-वायु-अग्नि / जल | क्लेद-छेदन, व्रणरोपण | लेपन, सन्धान, बल्य |
| श्लक्ष्ण – खर | अग्नि-आकाश / पृथ्वी-वायु | रोपण | लेखन |
| सूक्ष्म – स्थूल | अग्नि-वायु-आकाश / पृथ्वी | स्रोतस् में प्रवेश | स्रोतोरोध, स्थौल्य |
| सान्द्र – द्रव | पृथ्वी / जल | प्रसादन, बन्ध | क्लेदन, विलोडन |

{shloka("sp4", [32, 33], anuvad="स्थिर [गुण] वात और मल को रोकता है, सर उन्हें प्रवृत्त करता है; पिच्छिल तन्तु-युक्त, बल्य, सन्धानकर, श्लेष्मल और गुरु है। विशद क्लेद का छेदन करता है और व्रण का रोपण; स्थूल देह में स्थौल्य करता है और स्रोतों का अवरोध; द्रव क्लेद करने वाला और व्यापी है, सान्द्र उसके विपरीत है।")}

{shloka("sp4", 34, anuvad="तीक्ष्ण [द्रव्य] देह में शीघ्र कार्य करता है, जल में तेल की भाँति फैलता है; मन्द सब कार्य शिथिलता [धीरे-धीरे] से करता है।")}

### 4.3 Groups of गुण → therapeutic class (शार्ङ्गधर)

{shloka("sp4", 27, anuvad="गुरु, शीत, मृदु, स्निग्ध, बहल, स्थूल, पिच्छिल, प्रायः मन्द, स्थिर और श्लक्ष्ण द्रव्य बृंहण कहलाता है।")}

{shloka("sp4", 28, anuvad="रूक्ष, लघु, खर, तीक्ष्ण, उष्ण, स्थिर, अपिच्छिल और प्रायः कठिन जो द्रव्य हो, उसे रूक्षण जानें।")}

{shloka("sp4", 30, anuvad="उष्ण, तीक्ष्ण, सर, स्निग्ध, रूक्ष, सूक्ष्म, द्रव, स्थिर और गुरु — ऐसा जो द्रव्य प्रायः हो, वह स्वेदन कहा जाता है।")}

### 4.4 The 10 परादि गुण

{shloka("ca26", [29, 30], anuvad="परत्व-अपरत्व, युक्ति, संख्या, संयोग, विभाग, पृथक्त्व, परिमाण, संस्कार और अभ्यास — ये पर आदि गुण जानने चाहिए; ये चिकित्सा की सिद्धि के उपाय हैं; इनके लक्षणों से हम इन्हें बताते हैं।")}

{shloka("ca26", [31, 32, 33, 34], anuvad="देश, काल, वय, मान, पाक, वीर्य, रस आदि में परत्व-अपरत्व [श्रेष्ठता-हीनता] है; जो योजना उचित रूप से जोड़ी जाए वह युक्ति है। संख्या गणना है; साथ होना संयोग कहलाता है — द्रव्यों का द्वन्द्व, सर्व या एक के कर्म से उत्पन्न, और अनित्य। विभाग विभक्ति [अलग करना], वियोग और भाग-भाग में ग्रहण है; पृथक्त्व असंयोग, विलक्षणता और अनेकता है। परिमाण मान है; संस्कार करण [गुणान्तर उत्पन्न करना] माना गया है; भाव का बार-बार अभ्यास — शीलन, निरन्तर क्रिया — अभ्यास है।")}

{shloka("ca26", 35, anuvad="इस प्रकार अपने-अपने लक्षणों सहित सब पर आदि गुण कहे गए, जिन्हें न जानने से चिकित्सा यथावत् प्रवृत्त नहीं होती।")}

{box("key", "युक्ति is called the most important परादि गुण in textbooks — the right drug in the wrong dose, time or combination fails. संस्कार explains why processing changes a drug: shodhana, bhavana and अग्नि-संयोग alter गुण (e.g. raw vs cooked rice).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 41 गुण = 5 सार्थ + 20 गुर्वादि + 6 आध्यात्मिक + 10 परादि
>
> वात ↔ रूक्ष-शीत-लघु-सूक्ष्म-चल-विशद-खर · पित्त ↔ स्निग्ध-उष्ण-तीक्ष्ण-द्रव-सर · कफ ↔ गुरु-शीत-मृदु-स्निग्ध-स्थिर-पिच्छिल (blue / red / green)""",
    clinical="""
Several गुर्वादि गुण map onto measurable physical properties: स्निग्ध–रूक्ष ≈ lipid content / hydrophobicity, गुरु–लघु ≈ digestibility and caloric load, पिच्छिल ≈ mucilage (e.g. Isabgol, Yashtimadhu), सूक्ष्म ≈ small particle size and high permeability (e.g. alcohol-based आसव, very fine भस्म). The परादि गुण correspond to good clinical practice: dosing (परिमाण), combination therapy (संयोग), drug processing (संस्कार) and adherence (अभ्यास).""",
    exam=dict(
        weight="Unit 3 (Guna) carries about 11 marks. गुर्वादि with कर्म and the परादि list are asked almost every year; 'युक्ति' and 'संस्कार' are favourite short notes.",
        long=["Define गुण. Describe the गुर्वादि and परादि गुण with their कर्म and clinical importance."],
        short=["परादि गुण", "संस्कार", "युक्ति", "स्थिर and सर गुण", "41 गुण of चरक"],
        viva=["How many गुर्वादि गुण are there?", "Which गुण is the opposite of पिच्छिल?", "Define संयोग as per च. सू. २६.", "Which परादि गुण means processing?"],
    ),
    mistakes=[
        "Pairing विशद with श्लक्ष्ण. The pairs are विशद–पिच्छिल and श्लक्ष्ण–खर.",
        "Counting 20 गुर्वादि + 10 परादि = 30 as the full list. चरक's total is 41 (adds 5 सार्थ and 6 आध्यात्मिक).",
    ],
    q=[
        ("Total गुण according to चरक", ["20", "30", "41", "24"], 2, "5 + 20 + 6 + 10"),
        ("Opposite of पिच्छिल", ["खर", "विशद", "रूक्ष", "तीक्ष्ण"], 1, "विशद–पिच्छिल pair"),
        ("'करणं' defines which परादि गुण?", ["युक्ति", "संस्कार", "अभ्यास", "संयोग"], 1, "संस्कारः करणं मतम् — च. सू. २६/३४"),
        ("स्थिर गुण", ["moves वात and मल", "holds back वात and मल", "liquefies", "scrapes"], 1, "शा. पू. ४/३२"),
    ],
))

# ------------------------------------------------------------ 06 virya
NOTES.append(dict(
    n=6, slug="virya-dvividha-ashtavidha", samhita=None, dravya=True,
    title="वीर्य — द्विविध और अष्टविध (potency: two-fold and eight-fold)",
    unit="Paper I · Unit 6 — Virya · 6 marks · term 1",
    glance="""
वीर्य (potency) is that by which a drug acts — no action happens without it (च. सू. २६/१३, ६५).
Some count eight वीर्य (मृदु, तीक्ष्ण, गुरु, लघु, स्निग्ध, रूक्ष, उष्ण, शीत); others two (शीत, उष्ण) — च. सू. २६/६४.
रस is known on contact, विपाक from the end result, and वीर्य from contact and from its stay in the body (च. सू. २६/६६).
As a rule, मधुर रस-विपाक → शीत वीर्य; अम्ल and कटु → उष्ण (च. सू. २६/४५) — but there are exceptions (महत् पञ्चमूल, सैन्धव, आमलक, गुडूची).
वीर्य overrides रस and विपाक when they conflict (च. सू. २६/७२).""",
    objectives=[
        "Define वीर्य and give the द्विविध and अष्टविध views.",
        "Explain how वीर्य is perceived and how it differs from रस and विपाक.",
        "State the रस–वीर्य rule and its classical exceptions.",
        "Describe the कर्म of शीत and उष्ण वीर्य.",
    ],
    terms=[
        ("वीर्य", "potency", "च. सू. २६/१३, ६४–६५"),
        ("द्विविध वीर्य", "two-fold — शीत, उष्ण", "च. सू. २६/६४–६५"),
        ("अष्टविध वीर्य", "eight-fold", "च. सू. २६/६४"),
        ("अधिवास", "stay (of the drug) in the body", "च. सू. २६/६६"),
        ("निपात", "contact with the tongue/body", "च. सू. २६/६६"),
        ("शीत वीर्य", "cold potency", "च. सू. २६/४५"),
        ("उष्ण वीर्य", "hot potency", "च. सू. २६/४५"),
        ("महत् पञ्चमूल", "the five big roots (बिल्व, अग्निमन्थ, श्योनाक, पाटला, गम्भारी)", "च. सू. २६/४८"),
    ],
    core=f"""
### 4.1 Definition and the two views

{shloka("ca26", [64, 65], anuvad="मृदु, तीक्ष्ण, गुरु, लघु, स्निग्ध, रूक्ष, उष्ण और शीतल — कुछ आचार्य वीर्य को आठ प्रकार का मानते हैं, कुछ दो प्रकार का। शीत और उष्ण — यह वीर्य है, जिसके द्वारा जो क्रिया की जाती है; बिना वीर्य के कुछ भी नहीं किया जाता, सब क्रिया वीर्यकृत है।")}

{box("key", "चरक's definition (२६/१३) — येन कुर्वन्ति तद्वीर्यम्: वीर्य is the means of action. Textbooks (प्रियव्रत शर्मा) describe it as the शक्ति of a द्रव्य; the active principle is a modern analogy, not an equation.")}

### 4.2 How रस, विपाक and वीर्य are known

{shloka("ca26", 66, anuvad="द्रव्यों का रस निपात [जीभ से सम्पर्क] पर, विपाक कर्म की परिणति [अन्तिम परिणाम] से, और वीर्य शरीर में रहने [अधिवास] तक तथा निपात से भी जाना जाता है।")}

### 4.3 रस → वीर्य rule and exceptions

{shloka("ca26", 45, anuvad="जो द्रव्य रस और पाक [विपाक] दोनों में मधुर है वह वीर्य से शीत है; उन दोनों में जो अम्ल है वह उष्ण है; और जो द्रव्य उन दोनों में कटु है [वह भी उष्ण है]।")}

{shloka("ca26", [48, 49], anuvad="कोई मधुर द्रव्य उष्ण होता है, और कोई कषाय तथा तिक्त भी — जैसे महत् पञ्चमूल, और जैसे जलचर तथा आनूप मांस। लवण सैन्धव उष्ण नहीं है, अम्ल आमलक भी [उष्ण नहीं]; अर्क, अगुरु और गुडूची — इन तिक्त द्रव्यों को उष्ण कहा गया है।")}

{shloka("ca26", [50, 51, 52], anuvad="कोई अम्ल संग्राही होता है और कोई अम्ल भेदन करता है — जैसे कपित्थ संग्राही और आमलक भेदी। पिप्पली और नागर [शुण्ठी] कटु होते हुए भी वृष्य हैं, जबकि कटु [सामान्यतः] अवृष्य कहा जाता है; कषाय स्तम्भन और शीत होता है, पर अभया [हरीतकी] में इसके विपरीत है। इसलिए केवल रस के उपदेश से सब द्रव्यों का [गुण] न बताएँ; समान रस वाले द्रव्यों में भी द्रव्य-द्रव्य में गुण-भेद देखा गया है।")}

| Rule says | Exception | Actual वीर्य |
|---|---|---|
| मधुर → शीत | महत् पञ्चमूल, आनूप-औदक मांस | उष्ण |
| लवण → उष्ण | सैन्धव | not उष्ण (अनुष्ण) |
| अम्ल → उष्ण | आमलक | शीत |
| तिक्त → शीत | अर्क, अगुरु, गुडूची | उष्ण |
| कषाय → शीत, स्तम्भन | हरीतकी (अभया) | उष्ण, अनुलोमन |

Check the Dravya cards: आमलकी (अम्ल प्रधान, **शीत**) and गुडूची (तिक्त, **उष्ण**) show the exceptions directly.

### 4.4 कर्म of शीत and उष्ण वीर्य (textbook summary)

| शीत वीर्य | उष्ण वीर्य |
|---|---|
| ह्लादन (cooling), स्तम्भन, जीवन, प्रसादन | दाह, पाचन, स्वेदन, वमन-विरेचन |
| पित्त-शामक, रक्त-प्रसादक | वात-कफ शामक, पित्त-वर्धक |
| e.g. चन्दन, उशीर, आमलकी, यष्टीमधु | e.g. चित्रक, मरिच, भल्लातक, शुण्ठी |

{box("mem", "Exceptions in one breath: **म-हत् पञ्चमूल गरम, सैन्धव ठण्डा, आँवला ठण्डा, गुडूची-अर्क-अगुरु गरम, हरीतकी गरम**.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> रस (निपात) → वीर्य (निपात + अधिवास) → विपाक (कर्मनिष्ठा)
>
> मधुर-मधुर → शीत · अम्ल-अम्ल → उष्ण · कटु-कटु → उष्ण — with exceptions (see table)""",
    clinical="""
'Hot' (उष्ण) drugs such as मरिच (piperine), शुण्ठी (gingerols) and चित्रक (plumbagin) are thermogenic and irritant in modern terms and raise local blood flow and digestive secretions; 'cold' (शीत) drugs such as चन्दन, उशीर and यष्टीमधु are demulcent or soothing. These parallels help explain, but वीर्य remains a classical clinical judgement, not a measured temperature effect.""",
    exam=dict(
        weight="Unit 6 (Virya) carries about 6 marks. द्विविध vs अष्टविध वीर्य and the exceptions of च. सू. २६/४८–५१ are classic MCQ and short-note material.",
        long=["Define वीर्य. Describe द्विविध and अष्टविध वीर्य and the relation of रस, विपाक and वीर्य with exceptions."],
        short=["अष्टविध वीर्य", "वीर्य उपलब्धि", "Exceptions to the रस–वीर्य rule", "शीत and उष्ण वीर्य कर्म"],
        viva=["Name a तिक्त drug with उष्ण वीर्य.", "Which लवण is not उष्ण?", "How is वीर्य perceived?", "Which कषाय drug is not स्तम्भन?"],
    ),
    mistakes=[
        "Saying चरक rejects अष्टविध वीर्य. He reports both views (केचित्…केचित्) and then explains वीर्य as शीत–उष्ण (२६/६४–६५).",
        "Writing आमलकी as उष्ण because it is अम्ल. It is the classic exception — शीत वीर्य.",
    ],
    q=[
        ("A तिक्त drug with उष्ण वीर्य", ["निम्ब", "गुडूची", "पटोल", "कटुकी"], 1, "अर्कागुरुगुडूचीनां तिक्तानामुष्णमुच्यते — च. सू. २६/४९"),
        ("वीर्य is perceived by", ["निपात only", "कर्मनिष्ठा only", "अधिवास and निपात", "अनुमान only"], 2, "च. सू. २६/६६"),
        ("अष्टविध वीर्य does NOT include", ["मृदु", "तीक्ष्ण", "सूक्ष्म", "स्निग्ध"], 2, "च. सू. २६/६४"),
        ("A मधुर group with उष्ण वीर्य", ["महत् पञ्चमूल", "द्राक्षा", "यष्टीमधु", "शतावरी"], 0, "च. सू. २६/४८"),
    ],
))

# ------------------------------------------------------------ 07 vipaka
NOTES.append(dict(
    n=7, slug="vipaka", samhita=None, dravya=True,
    title="विपाक (post-digestive taste)",
    unit="Paper I · Unit 5 — Vipaka · 6 marks · term 1",
    glance="""
विपाक is the रस that results after digestion is complete; it is known only from its end effects (कर्मनिष्ठा).
चरक gives three विपाक: कटु, तिक्त and कषाय → कटु; अम्ल → अम्ल; मधुर and लवण → मधुर (च. सू. २६/५८).
Each विपाक acts on मल, शुक्र and दोष: मधुर releases मल and builds कफ-शुक्र; अम्ल releases मल but harms शुक्र and raises पित्त; कटु binds मल, harms शुक्र and raises वात.
मधुर विपाक is गुरु; कटु and अम्ल are लघु (च. सू. २६/६२).
सुश्रुत accepts only two (गुरु, लघु); exceptions such as पिप्पली (कटु रस, मधुर विपाक) prove विपाक must be learnt drug by drug.""",
    objectives=[
        "Define विपाक and explain how it is known.",
        "State the त्रिविध विपाक of चरक and the रस → विपाक rule.",
        "Describe the कर्म of each विपाक on मल, शुक्र and दोष.",
        "Compare चरक's three and सुश्रुत's two विपाक.",
    ],
    terms=[
        ("विपाक", "post-digestive transformation of taste", "च. सू. २६/५७–६३"),
        ("कर्मनिष्ठा", "end result of action", "च. सू. २६/६६"),
        ("मधुर विपाक", "sweet post-digestive effect", "च. सू. २६/५८, ६१"),
        ("अम्ल विपाक", "sour post-digestive effect", "च. सू. २६/५८, ६२"),
        ("कटु विपाक", "pungent post-digestive effect", "च. सू. २६/५८, ६१"),
        ("सृष्टविण्मूत्र", "releases faeces and urine", "च. सू. २६/६१–६२"),
        ("बद्धविण्मूत्र", "binds faeces and urine", "च. सू. २६/६१"),
        ("शुक्रल", "increases semen", "च. सू. २६/६१"),
    ],
    core=f"""
### 4.1 त्रिविध विपाक (चरक)

{shloka("ca26", [57, 58], anuvad="इसके बाद विपाकों का लक्षण कहा जाता है। कटु, तिक्त और कषाय रसों का विपाक प्रायः कटु होता है; अम्ल अम्ल रूप में पचता है; और मधुर तथा लवण मधुर रूप में।")}

| रस | विपाक |
|---|---|
| मधुर, लवण | मधुर |
| अम्ल | अम्ल |
| कटु, तिक्त, कषाय | कटु |

### 4.2 कर्म of the three विपाक

{shloka("ca26", [61, 62], anuvad="कटु विपाक शुक्र को नष्ट करता है, मल-मूत्र को बाँधता है और वातकारक है; मधुर विपाक मल-मूत्र को सरलता से निकालता है और कफ तथा शुक्र को बढ़ाता है। अम्ल पाक पित्त बढ़ाता है, मल-मूत्र को निकालता है और शुक्र का नाश करता है; इनमें मधुर गुरु है, कटु और अम्ल इसके विपरीत [लघु] हैं।")}

| विपाक | मल-मूत्र | शुक्र | दोष | गुण |
|---|---|---|---|---|
| मधुर | सृष्ट (released) | वर्धक | कफ ↑ | गुरु |
| अम्ल | सृष्ट | नाशक | पित्त ↑ | लघु |
| कटु | बद्ध (bound) | नाशक | वात ↑ | लघु |

{shloka("ca26", [59, 60], anuvad="मधुर, लवण और अम्ल — ये तीन रस स्निग्ध होने से प्रायः वात, मूत्र और पुरीष के निकलने में सुखकर माने गए हैं; कटु, तिक्त और कषाय — ये तीन रस रूक्ष होने से वात, मल, मूत्र और शुक्र के निकलने में कष्टकर देखे जाते हैं।")}

### 4.3 Degree of विपाक

{shloka("ca26", 63, anuvad="विपाक के लक्षण की अल्पता, मध्यता और अधिकता को द्रव्यों के गुण-वैशेष्य के अनुसार वहाँ-वहाँ देखना चाहिए।")}

### 4.4 Other views and exceptions (textbook summary)

- **सुश्रुत** — two विपाक: गुरु (पृथ्वी-जल dominant; = मधुर) and लघु (अग्नि-वायु-आकाश dominant; = कटु). He treats अम्ल विपाक as part of the पित्त's own विदाह.
- **नागार्जुन (रसवैशेषिक)** — speaks of पञ्चविध / षड्विध (each रस its own विपाक); not accepted in practice.
- **Exceptions** (from the Dravya cards): पिप्पली and शुण्ठी are कटु in रस but **मधुर** in विपाक; आमलकी is अम्ल-प्रधान but **मधुर** विपाक; हरीतकी is कषाय-प्रधान but **मधुर** विपाक.

{box("mem", "**'म-ल → मधुर, अम्ल → अम्ल, बाकी तीन → कटु'.** Then remember the shunthi–pippali–amalaki–haritaki exceptions: all मधुर विपाक, which is why they are रसायन/वृष्य.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> मधुर + लवण ─► **मधुर विपाक** (गुरु · सृष्ट मल · शुक्रल · कफ↑)
> अम्ल ─► **अम्ल विपाक** (लघु · सृष्ट मल · शुक्रहर · पित्त↑)
> कटु + तिक्त + कषाय ─► **कटु विपाक** (लघु · बद्ध मल · शुक्रहर · वात↑)""",
    clinical="""
विपाक is often compared with the metabolic fate of a drug or food after digestion and absorption (pharmacokinetics and the systemic effect that follows). The comparison is loose: विपाक is judged from clinical end effects (stool, urine, semen, दोष), not from metabolites.""",
    exam=dict(
        weight="Unit 5 (Vipaka) carries about 6 marks. त्रिविध विपाक with कर्म and the चरक–सुश्रुत difference are frequent short notes.",
        long=["Define विपाक. Describe its types and कर्म according to चरक, with सुश्रुत's view."],
        short=["त्रिविध विपाक", "कटु विपाक के कर्म", "विपाक उपलब्धि", "चरक vs सुश्रुत on विपाक"],
        viva=["What is the विपाक of लवण रस?", "Which विपाक is गुरु?", "Which विपाक binds faeces?", "Name a कटु रस drug with मधुर विपाक."],
    ),
    mistakes=[
        "Writing लवण → अम्ल विपाक. चरक: मधुरं लवणस्तथा — लवण gives मधुर विपाक.",
        "Saying अम्ल विपाक is शुक्रल. It is शुक्रनाशन (च. सू. २६/६२).",
    ],
    q=[
        ("विपाक of लवण रस (चरक)", ["अम्ल", "मधुर", "कटु", "लवण"], 1, "च. सू. २६/५८"),
        ("Which विपाक binds faeces and urine?", ["मधुर", "अम्ल", "कटु", "none"], 2, "बद्धविण्मूत्रो विपाको वातलः कटुः — च. सू. २६/६१"),
        ("सुश्रुत's number of विपाक", ["1", "2", "3", "6"], 1, "गुरु and लघु"),
        ("विपाक is known by", ["निपात", "कर्मनिष्ठा", "अधिवास", "गन्ध"], 1, "च. सू. २६/६६"),
    ],
))

# ------------------------------------------------------------ 08 prabhava
NOTES.append(dict(
    n=8, slug="prabhava-rasadi-sambandha", samhita=None, dravya=True,
    title="प्रभाव और रसादि का परस्पर सम्बन्ध (specific action and how रस, गुण, वीर्य, विपाक, प्रभाव interact)",
    unit="Paper I · Units 7–8 — Prabhava; interrelation of Rasa-Guna-Virya-Vipaka-Prabhava · 6 marks",
    glance="""
प्रभाव is the specific action seen when two drugs share रस, वीर्य and विपाक but act differently (च. सू. २६/६७).
The textbook example: चित्रक and दन्ती are both कटु, कटु-विपाक, उष्ण — yet only दन्ती purges.
Antidotal poisons, upward/downward action of emetics and purgatives, and the effect of worn gems are प्रभाव — it is अचिन्त्य (beyond reasoning).
A drug may act by रस, वीर्य, गुण, विपाक or प्रभाव (च. सू. २६/७१–७२).
When of equal strength, विपाक overrides रस, वीर्य overrides both, and प्रभाव overrides all.""",
    objectives=[
        "Define प्रभाव with चरक's examples.",
        "Explain the स्वाभाविक बलाबल of रस, विपाक, वीर्य and प्रभाव.",
        "Describe समान-प्रत्यारब्ध and विचित्र-प्रत्यारब्ध द्रव्य (textbook).",
        "Apply the hierarchy to known drugs from the Dravya cards.",
    ],
    terms=[
        ("प्रभाव", "specific, inexplicable action", "च. सू. २६/६७–७०"),
        ("अचिन्त्य", "beyond reasoning", "च. सू. २६/७०"),
        ("ऊर्ध्वानुलोमिक", "acting upward (emesis) or downward (purgation)", "च. सू. २६/६९"),
        ("मणि धारण", "wearing of gems", "च. सू. २६/७०"),
        ("बलाबल", "relative strength", "च. सू. २६/७२"),
        ("समान-प्रत्यारब्ध", "drug whose रस-गुण-वीर्य-विपाक all follow its भूत pattern", "textbook (चक्रपाणि)"),
        ("विचित्र-प्रत्यारब्ध", "drug whose properties do not follow that pattern", "textbook (चक्रपाणि)"),
    ],
    core=f"""
### 4.1 Definition and examples

{shloka("ca26", [67, 68], anuvad="जहाँ रस, वीर्य और विपाक की समानता दिखाई दे, पर कर्म में भेद हो, वह उस [द्रव्य] का प्रभाव कहा गया है। चित्रक रस में कटु, पाक में कटु और उष्ण वीर्य वाला माना गया है; दन्ती भी वैसी ही है, पर प्रभाव से वह मनुष्य का विरेचन कराती है।")}

{shloka("ca26", [69, 70], anuvad="जो विष विषघ्न [विष-नाशक] कहा गया है, उसमें प्रभाव ही कारण है; और जो ऊर्ध्व [वमन] या अनुलोम [विरेचन] कर्म करता है, वह भी प्रभाव से प्रभावित है। धारण की जाने वाली मणियों का जो विविध कर्म है, वह उनके प्रभाव से होता है; प्रभाव अचिन्त्य कहा जाता है।")}

{box("key", "प्रभाव = same रस, वीर्य, विपाक → different कर्म. Exam examples: दन्ती (purges) vs चित्रक; विष as an antidote (विषं विषघ्नम्); मदनफल vomits, त्रिवृत् purges; मणि-धारण. Textbook examples often added: गुडूची (ज्वरघ्न), कपिकच्छु (वृष्य), हरिद्रा (प्रमेहघ्न).")}

### 4.2 How the five act together

{shloka("ca26", [71, 72], anuvad="विपाक, वीर्य और प्रभाव भली-भाँति बताए गए। कोई द्रव्य रस से कर्म करता है, कोई वीर्य से, कोई गुण से, कोई विपाक से और कोई प्रभाव से। [बल समान होने पर] विपाक रस को दबा देता है, वीर्य उन दोनों को, और प्रभाव उन सबको।")}

| Level | Overrides | Example (textbook) |
|---|---|---|
| रस | — | मधुर रस of यष्टीमधु explains its पित्त-शमन |
| विपाक | रस | पिप्पली: कटु रस, but मधुर विपाक makes it वृष्य, not शुक्रहर |
| वीर्य | रस, विपाक | महत् पञ्चमूल: मधुर-कषाय रस, but उष्ण वीर्य makes it वातकफहर |
| प्रभाव | all | दन्ती purges where चित्रक, of the same रस-वीर्य-विपाक, does not |

### 4.3 समान-प्रत्यारब्ध and विचित्र-प्रत्यारब्ध (textbook summary)

चक्रपाणि's commentary explains that a द्रव्य whose रस, गुण, वीर्य and विपाक all arise from the same dominant भूत is **समान-प्रत्यारब्ध** — its action can be predicted from रस alone (e.g. दुग्ध, घृत: मधुर, शीत, मधुर विपाक; च. सू. २६/४७ names पयः, सर्पिः, चव्य, चित्रक). A द्रव्य whose properties do not follow is **विचित्र-प्रत्यारब्ध** — e.g. यव (मधुर but रूक्ष, not बृंहण) or the exceptions in Note 6. For these, रस alone misleads (च. सू. २६/५२).

{shloka("ca26", [46, 47], anuvad="उन [रस-पाक-वीर्य में एकरूप] द्रव्यों का गुण-संग्रह रस के उपदेश से बताया जा सकता है; जो वीर्य में विपरीत नहीं हैं उनका [संग्रह] पाक से भी बताया जाएगा — जैसे दूध, जैसे घृत, या जैसे चव्य और चित्रक; ऐसे अन्य द्रव्यों का निर्देश वैद्य रस से कर सकता है।")}

{box("mem", "Strength ladder: **रस < विपाक < वीर्य < प्रभाव** — 'रसं विपाकस्तौ वीर्यं प्रभावस्तानपोहति'. It applies only when the forces are of equal बल.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> रस ──overridden by──► विपाक ──► वीर्य ──► **प्रभाव** (अचिन्त्य)
>
> चित्रक: कटु · कटु · उष्ण → दीपन-पाचन | दन्ती: कटु · कटु · उष्ण → **विरेचन** (प्रभाव)""",
    clinical="""
प्रभाव is often compared with a drug's specific pharmacological action that is not predictable from its broad physicochemical properties — for example, a specific receptor-mediated effect. Classical examples like विष as an antidote resemble the modern idea of antidotes and of dose-dependent toxicity (a poison used correctly as medicine; च. सू. १/१२६).""",
    exam=dict(
        weight="Units 7–8 carry about 6 marks together. Definition of प्रभाव with the चित्रक–दन्ती example and 'रसं विपाकस्तौ वीर्यं…' are among the most-quoted lines in DG exams.",
        long=["Define प्रभाव. Discuss the inter-relation and relative strength of रस, गुण, वीर्य, विपाक and प्रभाव."],
        short=["प्रभाव", "समान-प्रत्यारब्ध and विचित्र-प्रत्यारब्ध द्रव्य", "रसादि बलाबल"],
        viva=["Give चरक's example of प्रभाव.", "Which overrides वीर्य?", "Why is प्रभाव called अचिन्त्य?", "Name a समान-प्रत्यारब्ध द्रव्य."],
    ),
    mistakes=[
        "Reversing the ladder. प्रभाव overrides वीर्य, वीर्य overrides विपाक, विपाक overrides रस — not the other way.",
        "Using प्रभाव to explain any unexplained effect. It applies when रस, वीर्य, विपाक are the same and the action still differs.",
    ],
    q=[
        ("चरक's example of प्रभाव", ["चित्रक–दन्ती", "आमलकी–हरीतकी", "पिप्पली–मरिच", "शुण्ठी–मरिच"], 0, "च. सू. २६/६८"),
        ("'प्रभावस्तानपोहति' means प्रभाव overrides", ["only रस", "only वीर्य", "रस, विपाक and वीर्य", "nothing"], 2, "च. सू. २६/७२"),
        ("प्रभाव is called", ["अचिन्त्य", "अव्यक्त", "अनुरस", "अधिवास"], 0, "च. सू. २६/७०"),
        ("Which overrides रस (equal बल)?", ["विपाक", "अनुरस", "गन्ध", "none"], 0, "रसं विपाकः — च. सू. २६/७२"),
    ],
))

# ------------------------------------------------------------ 09 karma
NOTES.append(dict(
    n=9, slug="karma-dipanadi", samhita="sarangadhara.purva.04", dravya=True,
    title="कर्म — दीपन, पाचन, रसायन, वाजीकरण आदि (actions of drugs)",
    unit="Paper I · Unit 9 — Karma · 11 marks · term 1",
    glance="""
कर्म is what a drug does (च. सू. २६/१३); चरक calls it the cause of संयोग and विभाग that needs nothing else (च. सू. १/५२).
शार्ङ्गधर पूर्व खण्ड ४ gives crisp definitions with one example each — the standard exam source.
Digestive group: दीपन (मिशि), पाचन (नागकेशर), दीपन-पाचन (चित्रक), ग्राही (शुण्ठी), स्तम्भन (कुटज).
Elimination group: अनुलोमन (हरीतकी), स्रंसन (आरग्वध), भेदन (कटुकी), रेचन (त्रिवृत्), वमन (मदनफल), संशोधन (देवदाली), छेदन (क्षार, मरिच), लेखन (मधु, उष्ण जल, वचा, यव).
Tonic group: शमन (गुडूची), रसायन (गुडूची, रुदन्ती, गुग्गुलु, हरीतकी), वाजीकरण (नागबला, कपिकच्छु), शुक्रल (अश्वगन्धा, मुसली, शतावरी).""",
    objectives=[
        "Define the major कर्म of शार्ङ्गधर पू. ४ with their classical examples.",
        "Distinguish closely related pairs: दीपन/पाचन, अनुलोमन/स्रंसन, भेदन/रेचन, ग्राही/स्तम्भन, छेदन/लेखन.",
        "Explain रसायन, वाजीकरण and शुक्रल with examples.",
        "Describe the special कर्म: सूक्ष्म, व्यवायी, विकाशी, मदकारी, प्रमाथी, अभिष्यन्दी.",
    ],
    terms=[
        ("दीपन", "kindles अग्नि without digesting आम", "शा. पू. ४/१"),
        ("पाचन", "digests आम without kindling अग्नि", "शा. पू. ४/१"),
        ("शमन", "brings vitiated दोष to balance without elimination", "शा. पू. ४/२"),
        ("अनुलोमन", "digests मल, breaks its बन्ध and moves it down", "शा. पू. ४/३"),
        ("स्रंसन", "moves unripe, sticky मल down without digesting it", "शा. पू. ४/४"),
        ("भेदन", "breaks hard / lumped मल and expels it", "शा. पू. ४/५"),
        ("रेचन", "liquefies मल and purges", "शा. पू. ४/६"),
        ("छेदन", "forcibly uproots adhered कफ etc.", "शा. पू. ४/९"),
        ("लेखन", "dries and scrapes धातु / मल", "शा. पू. ४/१०"),
        ("ग्राही", "दीपन-पाचन that dries excess fluid", "शा. पू. ४/११"),
        ("स्तम्भन", "binds (रूक्ष, शीत, कषाय, लघुपाक)", "शा. पू. ४/१२"),
        ("रसायन", "destroys जरा and व्याधि", "शा. पू. ४/१३"),
        ("वाजीकरण", "aphrodisiac", "शा. पू. ४/१४"),
        ("व्यवायी", "spreads through the body before digestion", "शा. पू. ४/१९"),
        ("विकाशी", "loosens joints, separates ओज", "शा. पू. ४/२०"),
    ],
    core=f"""
### 4.1 कर्म — definition

{shloka("ca1", 52, anuvad="संयोग और विभाग में [द्रव्य में] आश्रित कारण कर्म है; करने योग्य की क्रिया कर्म है, और कर्म किसी अन्य की अपेक्षा नहीं करता।")}

### 4.2 Digestive कर्म

{shloka("sp4", 1)}

{shloka("sp4", 11)}

{shloka("sp4", 12)}

{box("key", "दीपन = अग्नि ↑, आम not digested (मिशि). पाचन = आम digested, अग्नि not raised (नागकेशर). चित्रक does both. ग्राही = दीपन + पाचन + dries fluid (शुण्ठी). स्तम्भन = binds by रूक्ष-शीत-कषाय (कुटज), may not be दीपन.")}

### 4.3 Eliminating कर्म

{shloka("sp4", [3, 4])}

{shloka("sp4", [5, 6])}

{shloka("sp4", [7, 8])}

{shloka("sp4", [9, 10])}

| कर्म | What it does to मल | Example |
|---|---|---|
| अनुलोमन | digests, breaks बन्ध, moves down | हरीतकी |
| स्रंसन | moves down without digesting | कृतमाल (आरग्वध) |
| भेदन | breaks hard or lumped मल | कटुकी |
| रेचन | liquefies and purges | त्रिवृत् |
| वमन | throws up unripe पित्त-कफ | मदनफल |
| संशोधन | expels up or down | देवदाली फल |

### 4.4 Tonic and other कर्म

{shloka("sp4", 2)}

{shloka("sp4", [13, 14, 15])}

{shloka("sp4", [18, 19, 20])}

{shloka("sp4", [21, 23, 24])}

{box("mem", "Purgative ladder from mild to strong: **अनुलोमन (हरीतकी) → स्रंसन (आरग्वध) → भेदन (कटुकी) → रेचन (त्रिवृत्)**. Check each on the Dravya cards (हरीतकी, आरग्वध, कटुकी, त्रिवृत् are all there).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> अग्नि: दीपन (मिशि) · पाचन (नागकेशर) · दीपन-पाचन (चित्रक) · ग्राही (शुण्ठी) · स्तम्भन (कुटज)
> मल ↓: अनुलोमन (हरीतकी) → स्रंसन (आरग्वध) → भेदन (कटुकी) → रेचन (त्रिवृत्) · ↑ वमन (मदनफल)
> बल: शमन (गुडूची) · रसायन (गुडूची, हरीतकी, गुग्गुलु) · वाजीकरण (कपिकच्छु) · शुक्रल (अश्वगन्धा, शतावरी)""",
    clinical="""
Rough modern parallels: दीपन ≈ appetite/digestive stimulants, अनुलोमन ≈ carminatives and mild laxatives, स्रंसन ≈ bulk/stimulant laxatives, रेचन ≈ purgatives, ग्राही/स्तम्भन ≈ antidiarrhoeals and astringents, लेखन ≈ hypolipidaemic/anti-obesity agents, रसायन ≈ adaptogens/antioxidants, वाजीकरण ≈ aphrodisiacs (कपिकच्छु contains L-DOPA). व्यवायी-विकाशी-मदकारी drugs (भङ्गा, अहिफेन, मद्य) are psychoactive and legally controlled today (NDPS Act).""",
    exam=dict(
        weight="Unit 9 (Karma) carries about 11 marks. Definitions with examples from शार्ङ्गधर पू. ४ are asked every year; pairs like दीपन/पाचन and ग्राही/स्तम्भन are favourite MCQs.",
        long=["Define कर्म. Describe दीपन, पाचन, अनुलोमन, स्रंसन, भेदन, रेचन, ग्राही, स्तम्भन, रसायन and वाजीकरण with examples."],
        short=["दीपन and पाचन", "ग्राही and स्तम्भन", "रसायन", "व्यवायी and विकाशी", "छेदन and लेखन"],
        viva=["Example of दीपन?", "Example of भेदन?", "Which drug is अनुलोमन?", "Define प्रमाथी.", "What is the example of स्रंसन?"],
    ),
    mistakes=[
        "Giving चित्रक as the example of दीपन alone. शार्ङ्गधर's दीपन example is मिशि; चित्रक is दीपन-पाचन.",
        "Mixing स्रंसन and अनुलोमन. अनुलोमन first digests (पाक) मल; स्रंसन moves it without digesting.",
    ],
    q=[
        ("शार्ङ्गधर's example of पाचन", ["मिशि", "नागकेशर", "चित्रक", "शुण्ठी"], 1, "शा. पू. ४/१"),
        ("Example of भेदन", ["त्रिवृत्", "कटुकी", "हरीतकी", "आरग्वध"], 1, "भेदनं कटुकी यथा — शा. पू. ४/५"),
        ("ग्राही example", ["कुटज", "शुण्ठी", "मदनफल", "त्रिवृत्"], 1, "शा. पू. ४/११"),
        ("Example of अभिष्यन्दी", ["दधि", "मरिच", "मधु", "वचा"], 0, "शा. पू. ४/२४"),
    ],
))

# ------------------------------------------------------------ 10 gana
NOTES.append(dict(
    n=10, slug="dashemani-mishraka-gana", samhita="charaka.sutra.04", dravya=True,
    title="दशेमानि गण और मिश्रक गण (Charaka's groups of ten and compound drug groups)",
    unit="Paper I · Units 10 and 12 — Karmas of Dashemani Gana (5 marks) · Mishraka Gana (6 marks)",
    glance="""
चरक सू. ४ lists 50 महाकषाय, each a group of ten drugs ("दशेमानि") named by its कर्म — 500 drugs in all.
They are arranged in वर्ग of 6, 4, 6, 4, … (जीवनीय, बृंहणीय, लेखनीय, भेदनीय, सन्धानीय, दीपनीय …).
The purpose: to teach the dull and to sharpen the wise — not a closed list (च. सू. ४/२८–२९).
मिश्रक गण are fixed compound groups used as single units: त्रिफला, त्रिकटु, पञ्चकोल, दशमूल, पञ्चवल्कल, चातुर्जात, अष्टवर्ग, पञ्चतिक्त.
दशमूल itself appears in चरक's शोथहर group and in शार्ङ्गधर's क्वाथ chapter.""",
    objectives=[
        "State the plan of the 50 महाकषाय and name the first वर्ग.",
        "List the members of जीवनीय, लेखनीय, दीपनीय and शोथहर दशेमानि.",
        "List the main मिश्रक गण with members.",
        "Explain the purpose of गण-based classification.",
    ],
    terms=[
        ("महाकषाय", "great group (of ten drugs)", "च. सू. ४/३, ८"),
        ("दशेमानि", "'these ten' — the closing word of each group", "च. सू. ४/९–२२"),
        ("जीवनीय", "life-promoting", "च. सू. ४/९"),
        ("लेखनीय", "scraping / reducing", "च. सू. ४/११"),
        ("दीपनीय", "appetiser", "च. सू. ४/१४"),
        ("शोथहर", "anti-inflammatory / anti-oedema", "च. सू. ४/२१"),
        ("मिश्रक गण", "compound groups", "nighantu"),
        ("दशमूल", "ten roots", "शा. म. २/३०–३१"),
        ("पञ्चवल्कल", "five barks", "शा. म. २/१५१"),
        ("अष्टवर्ग", "eight rare tonic drugs", "भावप्रकाश (textbook)"),
    ],
    core=f"""
### 4.1 The plan of the 50 महाकषाय

{shloka("ca4", 8, part=("पञ्चाशन्महाकषाया इति", "शुक्रशोधन इति"), anuvad="पचास महाकषाय जो कहे गए हैं, उनकी व्याख्या करेंगे — जीवनीय, बृंहणीय, लेखनीय, भेदनीय, सन्धानीय, दीपनीय — यह छह का कषाय-वर्ग है; बल्य, वर्ण्य, कण्ठ्य, हृद्य — यह चार का वर्ग; तृप्तिघ्न, अर्शोघ्न, कुष्ठघ्न, कण्डूघ्न, क्रिमिघ्न, विषघ्न — यह छह का वर्ग; स्तन्यजनन, स्तन्यशोधन, शुक्रजनन, शुक्रशोधन — [यह चार का वर्ग]।")}

### 4.2 Key दशेमानि (members)

{shloka("ca4", 9, anuvad="जीवक, ऋषभक, मेदा, महामेदा, काकोली, क्षीरकाकोली, मुद्गपर्णी, माषपर्णी, जीवन्ती और मधुक — ये दस जीवनीय हैं।")}

{shloka("ca4", 11, anuvad="मुस्त, कुष्ठ, हरिद्रा, दारुहरिद्रा, वचा, अतिविषा, कटुरोहिणी, चित्रक, चिरबिल्व और हैमवती — ये दस लेखनीय हैं।")}

{shloka("ca4", 14, anuvad="पिप्पली, पिप्पलीमूल, चव्य, चित्रक, शृङ्गवेर, अम्लवेतस, मरिच, अजमोदा, भल्लातकास्थि और हिङ्गुनिर्यास — ये दस दीपनीय हैं।")}

{shloka("ca4", 21, part=("पातलाग्निमन्थ", "शोथहराणि"), anuvad="पाटला, अग्निमन्थ, श्योनाक, बिल्व, काश्मर्य, कण्टकारिका, बृहती, शालपर्णी, पृश्निपर्णी और गोक्षुरक — ये दस शोथहर हैं।")}

{box("key", "शोथहर दशेमानि = **दशमूल**. Five of these are on the Dravya cards with their own गुण (बिल्व, अग्निमन्थ, श्योनाक, पाटला, गम्भारी = बृहत् पञ्चमूल; शालपर्णी, पृश्निपर्णी, बृहती, कण्टकारी, गोक्षुर = लघु पञ्चमूल).")}

{shloka("ca4", [28, 29], anuvad="मन्द बुद्धि वालों के व्यवहार के लिए और बुद्धिमानों की बुद्धि-वृद्धि के लिए यह पचास का कषाय-वर्ग बताया गया है। जो इनके बाह्य और आभ्यन्तर कर्मों में योग, संयोग और प्रयोग को जानता है, वह श्रेष्ठ वैद्य है।")}

### 4.3 मिश्रक गण (compound groups)

{shloka("sm2", [30, 31], strip="अथ सन्निपातज्वरे क्वाथाः तत्र दशमूलक्वाथः", anuvad="शालपर्णी, पृश्निपर्णी, दोनों बृहती [बृहती, कण्टकारी], गोक्षुर, बिल्व, अग्निमन्थ, श्योनाक, काश्मरी [गम्भारी] और पाटला से युक्त — यह दशमूल कहलाता है; इसका क्वाथ बनाकर पिएँ।")}

{shloka("sm2", 151, strip="व्रणक्षालनादौ पञ्चवल्कलक्वाथः", anuvad="अश्वत्थ, उदुम्बर, प्लक्ष, वट और वेतस से बना क्वाथ धोने [प्रक्षालन] से व्रण, शोथ और उपदंश का नाश करता है।")}

| मिश्रक गण | Members |
|---|---|
| त्रिफला | हरीतकी, बिभीतकी, आमलकी |
| त्रिकटु (त्र्यूषण, व्योष) | शुण्ठी, मरिच, पिप्पली |
| पञ्चकोल | पिप्पली, पिप्पलीमूल, चव्य, चित्रक, शुण्ठी |
| त्रिमद | विडङ्ग, मुस्ता, चित्रक |
| त्रिजात / चातुर्जात | त्वक्, एला, पत्र (+ नागकेशर) |
| लघु पञ्चमूल | शालपर्णी, पृश्निपर्णी, बृहती, कण्टकारी, गोक्षुर |
| बृहत् पञ्चमूल | बिल्व, अग्निमन्थ, श्योनाक, पाटला, गम्भारी |
| दशमूल | लघु + बृहत् पञ्चमूल |
| पञ्चवल्कल | वट, उदुम्बर, अश्वत्थ, प्लक्ष, वेतस (some texts: पारीश) |
| पञ्चतिक्त | निम्ब, गुडूची, वासा, पटोल, कण्टकारी |
| अष्टवर्ग | जीवक, ऋषभक, मेदा, महामेदा, काकोली, क्षीरकाकोली, ऋद्धि, वृद्धि |

(Members of त्रिफला, त्रिकटु, पञ्चकोल, त्रिमद, त्रिजात/चातुर्जात, पञ्चतिक्त and अष्टवर्ग follow standard nighantu/textbook lists; the भावप्रकाश verses are not yet in the app.)

{box("mem", "अष्टवर्ग = **जीवनीय's first six + ऋद्धि, वृद्धि**. Most अष्टवर्ग drugs are rare today — see Note 12 for their अभाव-प्रतिनिधि.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 50 महाकषाय × 10 = 500 · वर्ग: 6 · 4 · 6 · 4 · 4 · 5 · 5 · 3 · 3 · 3 · 7 (= 50)
>
> दशमूल = लघु पञ्चमूल (शालपर्णी · पृश्निपर्णी · बृहती · कण्टकारी · गोक्षुर) + बृहत् पञ्चमूल (बिल्व · अग्निमन्थ · श्योनाक · पाटला · गम्भारी)""",
    clinical="""
Compound groups are early fixed-dose combinations. त्रिकटु is widely studied as a bioavailability enhancer (piperine from मरिच and पिप्पली inhibits drug metabolism and increases absorption of co-administered drugs) — a reason to watch for interactions. दशमूल and त्रिफला appear in the Ayurvedic Formulary of India as standard ingredients.""",
    exam=dict(
        weight="Unit 10 (5 marks) usually asks the कर्म of a named दशेमानि group; Unit 12 (6 marks) asks members of मिश्रक गण. Both are reliable MCQ sources.",
        long=["Describe the महाकषाय of चरक with members of any four groups. Add a note on मिश्रक गण."],
        short=["जीवनीय महाकषाय", "दीपनीय महाकषाय", "दशमूल", "पञ्चकोल and त्रिकटु", "अष्टवर्ग"],
        viva=["How many महाकषाय?", "Name the members of त्रिमद.", "Which दशेमानि equals दशमूल?", "What is the purpose of the 50 groups?"],
    ),
    mistakes=[
        "Putting गम्भारी in लघु पञ्चमूल. गम्भारी (काश्मरी) is बृहत् पञ्चमूल; गोक्षुर is लघु.",
        "Writing मरिच in पञ्चकोल. पञ्चकोल has शुण्ठी, not मरिच (पिप्पली, पिप्पलीमूल, चव्य, चित्रक, शुण्ठी).",
    ],
    q=[
        ("Number of महाकषाय in च. सू. ४", ["10", "50", "45", "100"], 1, "पञ्चाशन्महाकषायाः"),
        ("Which is NOT in दीपनीय दशेमानि?", ["पिप्पली", "चित्रक", "गुडूची", "हिङ्गु"], 2, "च. सू. ४/१४"),
        ("त्रिमद", ["विडङ्ग, मुस्ता, चित्रक", "शुण्ठी, मरिच, पिप्पली", "त्वक्, एला, पत्र", "हरीतकी, बिभीतकी, आमलकी"], 0, "textbook"),
        ("शोथहर दशेमानि is", ["पञ्चकोल", "दशमूल", "त्रिफला", "अष्टवर्ग"], 1, "च. सू. ४/२१"),
    ],
))

# ------------------------------------------------------------ 11 nighantu
NOTES.append(dict(
    n=11, slug="nighantu-namakarana", samhita="charaka.sutra.01", dravya=False,
    title="निघण्टु का इतिहास और द्रव्य नामकरण (history of nighantus and drug nomenclature)",
    unit="Paper I · Unit 13 — Nomenclature as per Nighantu, Vedic taxonomy and Botany (with nighantu history from the course)",
    glance="""
निघण्टु (drug lexicons) record a drug's पर्याय (synonyms), गुण-कर्म and uses; they fill the gap between the संहिता and later practice.
Main nighantus in rough order: धन्वन्तरि, अष्टाङ्ग, सोढल, मदनपाल, कैयदेव, भावप्रकाश, राज, शालिग्राम, and modern ones like निघण्टु आदर्श and प्रियनिघण्टु.
Classical names are built on bases such as रूढि, प्रभाव, देश, लाञ्छन (morphology), उपमा, वीर्य and इतराह्वय (raja-nighantu's list).
चरक insists that knowing the name and form is not enough — the physician must know योग (use).
Modern botany uses binomial names (Linnaeus, 1753) under the ICN; the Dravya cards give the current accepted name with the API's older name where it differs.""",
    objectives=[
        "Outline the history of major nighantus with author and approximate period.",
        "Explain the bases of classical nomenclature with examples.",
        "Relate पर्याय to binomial nomenclature; know the ICN basics.",
        "Explain चरक's view on नाम-रूप-ज्ञान vs योग-ज्ञान.",
    ],
    terms=[
        ("निघण्टु", "drug lexicon", "post-samhita period"),
        ("पर्याय", "synonym", "nighantu"),
        ("वर्ग", "chapter/group of drugs in a nighantu", "nighantu"),
        ("रूढि", "conventional name", "nomenclature"),
        ("लाञ्छन", "distinguishing mark (morphology)", "nomenclature"),
        ("उपमा", "comparison", "nomenclature"),
        ("देश्य", "regional name", "nomenclature"),
        ("द्विपद नामकरण", "binomial nomenclature", "botany"),
    ],
    core=f"""
### 4.1 Name, form and use

{shloka("ca1", [120, 121], anuvad="बकरी चराने वाले, भेड़ चराने वाले, ग्वाले और अन्य वनवासी ओषधियों को नाम और रूप से जानते हैं; पर केवल नाम-ज्ञान या रूप-ज्ञान से कोई ओषधियों के परम [तत्त्व] को जानने योग्य नहीं होता।")}

{shloka("ca1", [122, 123], anuvad="जो [ओषधियों के] रूप को न जानते हुए भी उनके योग [प्रयोग] को जानता है, वह तत्त्ववेत्ता कहलाता है; फिर जो वैद्य ओषधियों को सब प्रकार से जाने, उसका क्या कहना! जो देश-काल के अनुसार इनका योग जाने और प्रत्येक पुरुष को देखकर [प्रयोग करे], वह उत्तम वैद्य जानना चाहिए।")}

### 4.2 Major nighantus (textbook summary; dates approximate)

| Nighantu | Author | Approx. period | Note |
|---|---|---|---|
| धन्वन्तरि निघण्टु | unknown (attrib. धन्वन्तरि) | c. 10th–13th c. CE | oldest surviving; 7 वर्ग; गुडूच्यादि वर्ग begins |
| अष्टाङ्ग निघण्टु | वाहट | c. 8th c. CE | glossary to अष्टाङ्ग हृदय |
| पर्यायरत्नमाला | माधव | c. 9th c. CE | synonyms |
| सोढल निघण्टु | सोढल | c. 12th c. CE | नाम-संग्रह and गुण-संग्रह |
| मदनपाल निघण्टु | मदनपाल | 1374 CE | popular in North India |
| कैयदेव निघण्टु (पथ्यापथ्य-विबोधक) | कैयदेव | c. 15th c. CE | includes diet |
| भावप्रकाश निघण्टु | भावमिश्र | 16th c. CE | first to describe फिरङ्ग, new drugs like अहिफेन; standard textbook |
| राज निघण्टु | नरहरि पण्डित | c. 15th–17th c. CE | bases of naming; 23 वर्ग |
| शालिग्राम निघण्टु | शालिग्राम वैश्य | 19th–20th c. | many new drugs |
| निघण्टु आदर्श | बापालाल वैद्य | 20th c. | botanical identities, Gujarati |
| प्रियनिघण्टु | प्रियव्रत शर्मा | 20th c. | modern classification |

### 4.3 Bases of classical nomenclature (राज निघण्टु's seven; textbook)

| Basis | Meaning | Example |
|---|---|---|
| रूढि | traditional usage | गुडूची |
| प्रभाव | action | कुष्ठघ्न, ज्वरघ्न names; अमृता (गुडूची) |
| देश्योक्ति | place / region | मागधी (पिप्पली), कालिङ्ग (इन्द्रयव) |
| लाञ्छन | morphology / mark | चित्रक (spotted), शतावरी (many roots) |
| उपमा | resemblance | मण्डूकपर्णी (frog-like leaf), अश्वगन्धा (horse smell) |
| वीर्य | potency | उष्ण names: तीक्ष्ण, दहन (चित्रक) |
| इतराह्वय | other bases (e.g. after a person, time) | रुदन्ती, नागबला |

### 4.4 Vedic and botanical taxonomy

- **Vedic**: plants are वृक्ष, ओषधि, वीरुध्, वनस्पति, लता; चरक's four औद्भिद classes (Note 2) continue this scheme.
- **Botany**: binomial nomenclature — genus + species + author (e.g. *Phyllanthus emblica* L.), introduced by Linnaeus in *Species Plantarum* (1753), governed today by the International Code of Nomenclature for algae, fungi, and plants (ICN). Families follow APG IV on the Dravya cards.

{box("key", "On the Dravya cards, आमलकी shows *Phyllanthus emblica* L. with the API name *Emblica officinalis* Gaertn. noted — the classic example of a name change under the ICN priority rule.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> संहिता काल → निघण्टु काल: धन्वन्तरि → सोढल → मदनपाल (1374) → कैयदेव → **भावप्रकाश** (16th c.) → राज → शालिग्राम → निघण्टु आदर्श / प्रियनिघण्टु
>
> नाम-आधार: रूढि · प्रभाव · देश · लाञ्छन · उपमा · वीर्य · इतराह्वय""",
    clinical="""
Accurate identity is the first safety step: many Ayurvedic names are shared by different plants (e.g. ब्राह्मी for *Bacopa monnieri* and *Centella asiatica*; रास्ना for several species). The Ayurvedic Pharmacopoeia of India (API) fixes one botanical source per monograph — always check it before buying raw drugs.""",
    exam=dict(
        weight="Unit 13 is ≈1 mark in the paper; nighantu history and naming bases appear as 2-mark questions and MCQs (author–nighantu pairs are common in AIAPGET).",
        long=["Write the history of nighantus. Describe the bases of nomenclature of dravya."],
        short=["भावप्रकाश निघण्टु", "Bases of dravya nomenclature", "Binomial nomenclature"],
        viva=["Who wrote मदनपाल निघण्टु?", "Who wrote राज निघण्टु?", "Which is the oldest surviving nighantu?", "Give an example of लाञ्छन-based name."],
    ),
    mistakes=[
        "Treating dates as exact. Most nighantu dates are approximate and disputed; quote the century.",
        "Confusing पर्याय with a botanical synonym. पर्याय are Sanskrit names that may cover more than one plant.",
    ],
    q=[
        ("Author of राज निघण्टु", ["भावमिश्र", "नरहरि पण्डित", "मदनपाल", "सोढल"], 1, "textbook"),
        ("Binomial nomenclature was introduced by", ["Darwin", "Linnaeus", "Bentham", "Hooker"], 1, "Species Plantarum, 1753"),
        ("'मण्डूकपर्णी' is a name based on", ["उपमा", "देश", "वीर्य", "रूढि"], 0, "frog-like leaf"),
        ("Author of भावप्रकाश", ["भावमिश्र", "वाहट", "कैयदेव", "शालिग्राम"], 0, "16th c. CE"),
    ],
))

# ------------------------------------------------------------ 12 sangrahana
NOTES.append(dict(
    n=12, slug="dravya-sangrahana-apamishrana", samhita="sarangadhara.purva.01", dravya=True,
    title="प्रशस्त भेषज, द्रव्य संग्रहण, अपमिश्रण और अभाव-प्रतिनिधि (good drugs, collection, adulteration, substitutes)",
    unit="Paper I · Units 14, 15, 17 — Prashasta bheshaja; Dravyasangrahana & GFCP; Abhava pratinidhi (term 3)",
    glance="""
चरक names four qualities of a good drug: बहुता (plenty), योग्यता (suitability), अनेकविध कल्पना (many dosage forms) and सम्पत् (full potency) — च. सू. ९/७.
शार्ङ्गधर (पू. १/५५–६१) gives collection rules: clean mind, morning, facing the sun; avoid ant-hills, marshes, cremation and saline ground; collect in शरद् for general use and at the end of वसन्त for वमन-विरेचन drugs.
He also says which part to take from which group (bark of न्यग्रोधादि, heartwood of बीजकादि …).
अपमिश्रण (adulteration) may be substitution, admixture, deterioration, exhausted drug or artificial imitation; it is checked by pharmacognosy and the API.
अभाव-प्रतिनिधि (substitutes) are used when a drug is unavailable — classic example: the अष्टवर्ग.""",
    objectives=[
        "List the four qualities of प्रशस्त भेषज (च. सू. ९/७).",
        "State शार्ङ्गधर's rules of collection: season, place, part, person.",
        "Classify अपमिश्रण and name methods to detect it.",
        "Give examples of अभाव-प्रतिनिधि द्रव्य and the principle behind them.",
    ],
    terms=[
        ("प्रशस्त भेषज", "ideal drug", "च. सू. ९/७"),
        ("बहुता", "abundance", "च. सू. ९/७"),
        ("योग्यता", "suitability for the disease", "च. सू. ९/७"),
        ("सम्पत्", "full potency / quality", "च. सू. ९/७"),
        ("द्रव्य संग्रहण", "collection of drugs", "शा. पू. १/५५–६१"),
        ("अपमिश्रण", "adulteration", "textbook"),
        ("अभाव-प्रतिनिधि", "substitute when unavailable", "भावप्रकाश (textbook)"),
        ("GACP", "WHO Good Agricultural and Collection Practices", "modern"),
    ],
    core=f"""
### 4.1 प्रशस्त भेषज

{shloka("ca9", ["9.7ab", "9.7cd"], rng="७", anuvad="बहुता [पर्याप्त मात्रा में उपलब्धता], तत्र-योग्यता [रोग के लिए उपयुक्तता], अनेकविध कल्पना [अनेक रूपों में बनाया जा सकना] और सम्पत् [गुण-सम्पन्नता] — ये द्रव्य के चार गुण कहे जाते हैं।")}

### 4.2 Where and how to collect (शार्ङ्गधर)

{shloka("sp1", 55)}

{shloka("sp1", [56, 57])}

{shloka("sp1", 58)}

{shloka("sp1", 59)}

### 4.3 Which part from which plant

{shloka("sp1", [60, 61])}

{box("key", "Fresh vs dry: drugs are used fresh (नवीन) in general, but विडङ्ग, पिप्पली, गुड, धान्य, घृत and मधु are better old (शा. पू. १/४४). गुडूची, कुटज, वासा, कूष्माण्ड, शतावरी, अश्वगन्धा etc. are always used fresh and not doubled (पू. १/४५–४६).")}

### 4.4 अपमिश्रण (adulteration) — textbook summary

| Type | Meaning | Example |
|---|---|---|
| Substitution with inferior variety | a cheaper related species | different *Sida* species for बला |
| Substitution with a different plant | look-alike or same-name plant | *Centella* sold as ब्राह्मी (*Bacopa*) |
| Admixture | foreign matter, stones, other parts | sand in powders |
| Deteriorated / exhausted drug | old stock, extracted material sold again | used spices |
| Artificial imitation | manufactured look-alike | coloured gum for गुग्गुलु |

Detection: organoleptic (रूप, रस, गन्ध, स्पर्श), microscopy, physico-chemical values (ash, extractive values), TLC/HPTLC fingerprint, as specified in the API monograph. DNA barcoding is used in research.

### 4.5 अभाव-प्रतिनिधि (textbook summary)

| Unavailable | Substitute (textbook) |
|---|---|
| जीवक, ऋषभक | विदारीकन्द |
| मेदा, महामेदा | शतावरी |
| काकोली, क्षीरकाकोली | अश्वगन्धा |
| ऋद्धि, वृद्धि | वाराहीकन्द |
| पुष्करमूल | कुष्ठ |

Principle: the substitute should share रस, गुण, वीर्य, विपाक and कर्म as closely as possible. (भावप्रकाश's अभाव-वर्ग verses are not yet in the app — these pairs need expert check.)

{box("mem", "प्रशस्त भेषज = **ब-यो-अ-स**: बहुता, योग्यता, अनेकविध कल्पना, सम्पत्.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> Collector: शुचि · सुमना · प्रातः · सूर्याभिमुख · मौन
> Place: ✔ उत्तर दिशा, साधारण भूमि · ✘ वल्मीक, अनूप, श्मशान, ऊषर, मार्ग
> Season: शरद् (सर्व कार्य) · वसन्तान्त (वमन-विरेचन)
> Part: न्यग्रोधादि → त्वक् · बीजकादि → सार · तालीसादि → पत्र · त्रिफलादि → फल · धातक्यादि → पुष्प · स्नुह्यादि → क्षीर""",
    clinical="""
The WHO Guidelines on Good Agricultural and Collection Practices (GACP) for medicinal plants (2003) and India's National Medicinal Plants Board (NMPB) GACP guidelines cover the same ground as शार्ङ्गधर: correct identity, season and stage of harvest, avoiding contaminated land (heavy metals, pesticides), clean drying and storage. Adulteration and substitution are a leading cause of quality failures in herbal products.""",
    exam=dict(
        weight="Units 14, 15 and 17 are ≈1 mark each but give many MCQs and viva questions: चरक's four भेषज-गुण, collection season, and अष्टवर्ग substitutes are the favourites.",
        long=["Describe प्रशस्त भेषज and the rules of द्रव्य संग्रहण according to classics, with a note on GACP."],
        short=["प्रशस्त भेषज", "द्रव्य संग्रहण काल", "अपमिश्रण", "अभाव-प्रतिनिधि द्रव्य"],
        viva=["When are वमन-विरेचन drugs collected?", "Name the four qualities of a drug (चरक).", "Which part of न्यग्रोध is used?", "Substitute for मेदा?"],
    ),
    mistakes=[
        "Collecting वमन-विरेचन drugs in शरद्. शार्ङ्गधर says वसन्तान्त (end of spring) for them; शरद् is for all other uses.",
        "Listing 'cheapness' among चरक's भेषज-गुण. They are बहुता, योग्यता, अनेकविध कल्पना, सम्पत्.",
    ],
    q=[
        ("Season to collect वमन-विरेचन drugs", ["शरद्", "वसन्त का अन्त", "वर्षा", "हेमन्त"], 1, "शा. पू. १/५९"),
        ("Not among चरक's four भेषज-गुण", ["बहुता", "योग्यता", "सम्पत्", "अल्पमूल्य"], 3, "च. सू. ९/७"),
        ("Part taken from न्यग्रोधादि", ["त्वक्", "सार", "पत्र", "पुष्प"], 0, "शा. पू. १/६१"),
        ("Textbook substitute for मेदा, महामेदा", ["अश्वगन्धा", "शतावरी", "विदारी", "वाराही"], 1, "भावप्रकाश (textbook)"),
    ],
))


# ---------------------------------------------------------------- MCQ sets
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


SET1 = [
    ("द्रव्यगुण के सप्त पदार्थों में कौन नहीं है?", "समवाय", ["विपाक", "प्रभाव", "कर्म"], "सप्त पदार्थ: द्रव्य, गुण, रस, विपाक, वीर्य, प्रभाव, कर्म।", "note.dg.01-dravyaguna-paribhasha-sapta-padartha"),
    ("चरक के अनुसार 'येन कुर्वन्ति' किसकी परिभाषा है?", "वीर्य", ["कर्म", "उपाय", "अधिकरण"], "यत् कुर्वन्ति तत् कर्म, येन कुर्वन्ति तद्वीर्यम् — च. सू. २६/१३।", "note.dg.01-dravyaguna-paribhasha-sapta-padartha"),
    ("जो ओषधि फल पकने पर नष्ट हो जाती है", "ओषधि", ["वनस्पति", "वानस्पत्य", "वीरुध्"], "ओषध्यः फलपाकान्ताः — च. सू. १/७२।", "charaka.sutra.01"),
    ("सौषिर्य (छिद्रता) किस भौतिक द्रव्य का कर्म है?", "आकाशीय", ["पार्थिव", "आप्य", "आग्नेय"], "मार्दवसौषिर्यलाघवकराणि — च. सू. २६/११।", "note.dg.02-dravya-panchabhautika-vargikarana"),
    ("चरक के अनुसार तिक्त रस किन महाभूतों की अधिकता से बनता है?", "वायु + आकाश", ["वायु + अग्नि", "पृथ्वी + अग्नि", "जल + अग्नि"], "वाय्वाकाशातिरिक्तत्वात् तिक्तः — च. सू. २६/४०।", "note.dg.03-rasa-utpatti-shad-rasa"),
    ("रस को अपरिसंख्येय (असंख्य) किसने कहा?", "काङ्कायन", ["भद्रकाप्य", "निमि", "बडिश"], "अपरिसंख्येया रसा इति काङ्कायनो वाह्लीकभिषक् — च. सू. २६/८।", "note.dg.03-rasa-utpatti-shad-rasa"),
    ("सबसे अधिक रूक्ष रस", "कषाय", ["तिक्त", "कटु", "लवण"], "रौक्ष्यात्कषायो रूक्षाणामुत्तमः — च. सू. २६/५३।", "note.dg.04-rasa-upalabdhi-gunakarma"),
    ("दाँतों का खट्टा होना (दन्तहर्ष) किस रस का लक्षण है?", "अम्ल", ["लवण", "कटु", "कषाय"], "दन्तहर्षान् … अम्लं रसं वदेत् — च. सू. २६/७५।", "note.dg.04-rasa-upalabdhi-gunakarma"),
    ("संस्कार किस गुण-वर्ग का सदस्य है?", "परादि गुण", ["गुर्वादि गुण", "आध्यात्मिक गुण", "सार्थ गुण"], "परादि: पर, अपर, युक्ति, संख्या, संयोग, विभाग, पृथक्त्व, परिमाण, संस्कार, अभ्यास — च. सू. २६/२९–३०।", "note.dg.05-guna-gurvadi-paradi"),
    ("उष्ण वीर्य वाला तिक्त द्रव्य", "गुडूची", ["निम्ब", "पटोल", "कटुकी"], "अर्कागुरुगुडूचीनां तिक्तानामुष्णमुच्यते — च. सू. २६/४९।", "note.dg.06-virya-dvividha-ashtavidha"),
]
SET2 = [
    ("चरक के अनुसार लवण रस का विपाक", "मधुर", ["अम्ल", "कटु", "लवण"], "अम्लोऽम्लं पच्यते स्वादुर्मधुरं लवणस्तथा — च. सू. २६/५८।", "note.dg.07-vipaka"),
    ("मल-मूत्र को बाँधने वाला विपाक", "कटु", ["मधुर", "अम्ल", "कोई नहीं"], "शुक्रहा बद्धविण्मूत्रो विपाको वातलः कटुः — च. सू. २६/६१।", "note.dg.07-vipaka"),
    ("प्रभाव का चरकोक्त उदाहरण", "चित्रक और दन्ती", ["आमलकी और हरीतकी", "पिप्पली और मरिच", "शुण्ठी और मरिच"], "समान रस-वीर्य-विपाक, पर दन्ती विरेचन करती है — च. सू. २६/६८।", "note.dg.08-prabhava-rasadi-sambandha"),
    ("'रसं विपाकस्तौ वीर्यं प्रभावस्तानपोहति' के अनुसार सबसे बलवान", "प्रभाव", ["रस", "विपाक", "वीर्य"], "च. सू. २६/७२।", "note.dg.08-prabhava-rasadi-sambandha"),
    ("शार्ङ्गधर के अनुसार भेदन का उदाहरण", "कटुकी", ["त्रिवृत्", "हरीतकी", "आरग्वध"], "भेदनं कटुकी यथा — शा. पू. ४/५।", "sarangadhara.purva.04.5"),
    ("जो आम को पचाए पर अग्नि न बढ़ाए", "पाचन (नागकेशर)", ["दीपन (मिशि)", "ग्राही (शुण्ठी)", "स्तम्भन (कुटज)"], "पचत्यामं न वह्निं च कुर्याद्यत्तद्धि पाचनम् — शा. पू. ४/१।", "sarangadhara.purva.04.1"),
    ("चरक के कुल महाकषाय", "पचास", ["दस", "पैंतालीस", "सौ"], "पञ्चाशन्महाकषायाः — च. सू. ४/३, ८।", "note.dg.10-dashemani-mishraka-gana"),
    ("पञ्चकोल में कौन नहीं है?", "मरिच", ["पिप्पलीमूल", "चव्य", "चित्रक"], "पञ्चकोल: पिप्पली, पिप्पलीमूल, चव्य, चित्रक, शुण्ठी।", "note.dg.10-dashemani-mishraka-gana"),
    ("राज निघण्टु के रचयिता", "नरहरि पण्डित", ["भावमिश्र", "मदनपाल", "सोढल"], "textbook — निघण्टु इतिहास।", "note.dg.11-nighantu-namakarana"),
    ("वमन-विरेचन द्रव्यों का संग्रह-काल (शार्ङ्गधर)", "वसन्त का अन्त", ["शरद्", "वर्षा", "हेमन्त"], "विरेकवमनार्थं च वसन्तान्ते समाहरेत् — शा. पू. १/५९।", "sarangadhara.purva.01.59"),
]
SETS = [
    ("dg.fundamentals.set-1", "द्रव्यगुण — अभ्यास सेट 1: पदार्थ, द्रव्य, रस, गुण, वीर्य (AaptaKosha editorial)", SET1),
    ("dg.fundamentals.set-2", "द्रव्यगुण — अभ्यास सेट 2: विपाक, प्रभाव, कर्म, गण, निघण्टु, संग्रहण (AaptaKosha editorial)", SET2),
]

LINKS = {
    "y2-dg1-1": ["note.dg.01-dravyaguna-paribhasha-sapta-padartha"],
    "y2-dg1-2": ["note.dg.02-dravya-panchabhautika-vargikarana"],
    "y2-dg1-3": ["note.dg.05-guna-gurvadi-paradi"],
    "y2-dg1-4": ["note.dg.03-rasa-utpatti-shad-rasa", "note.dg.04-rasa-upalabdhi-gunakarma", "dg.fundamentals.set-1"],
    "y2-dg1-5": ["note.dg.07-vipaka"],
    "y2-dg1-6": ["note.dg.06-virya-dvividha-ashtavidha"],
    "y2-dg1-7": ["note.dg.08-prabhava-rasadi-sambandha"],
    "y2-dg1-8": ["note.dg.08-prabhava-rasadi-sambandha"],
    "y2-dg1-9": ["note.dg.09-karma-dipanadi", "dg.fundamentals.set-2"],
    "y2-dg1-10": ["note.dg.10-dashemani-mishraka-gana"],
    "y2-dg1-12": ["note.dg.10-dashemani-mishraka-gana"],
    "y2-dg1-13": ["note.dg.11-nighantu-namakarana"],
    "y2-dg1-14": ["note.dg.12-dravya-sangrahana-apamishrana"],
    "y2-dg1-15": ["note.dg.12-dravya-sangrahana-apamishrana"],
    "y2-dg1-17": ["note.dg.12-dravya-sangrahana-apamishrana"],
}


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        set_id = SETS[0][0] if spec["n"] <= 6 else SETS[1][0]
        related = {}
        if spec["samhita"]:
            related["samhita"] = spec["samhita"]
        related["assessment"] = set_id
        if spec["dravya"]:
            related["dravya"] = "dravya.starter"
        title = f"Dravyaguna — {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-DG",
               "title": title, "body_md": md, "related": related}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-DG"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-DG", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-DG"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-DG"], "question_count": len(qs), "order": order}
            entries.append(e)
            by_id[cid] = e

    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y2.json")
    cur = json.load(open(cur_p, encoding="utf8"))

    def walk(nodes):
        for nd in nodes:
            if nd.get("node_id") in LINKS:
                ids = nd.get("content_ids", [])
                nd["content_ids"] = ids + [x for x in LINKS[nd["node_id"]] if x not in ids]
            walk(nd.get("children", []))

    for s in cur["subjects"]:
        if s["subject_id"] == "AyUG-DG":
            walk(s["nodes"])
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets")


main()
