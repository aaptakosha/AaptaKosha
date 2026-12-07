#!/usr/bin/env python3
"""AyUG-RB (Rasashastra evam Bhaishajya Kalpana) study notes 01-12 + 2 MCQ sets.

Follows docs/CONTENT_RULES.md: English explanations, Sanskrit terms in
Devanagari with the meaning in brackets on first use, Hindi अनुवाद for shlokas.
Every shloka is copied verbatim from the Sharangadhara chapter files in this
repo (Sanskrit Wikisource witness); only an editorial section heading that the
witness prints inside the verse field is cut off. AaptaKosha editorial,
AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-rb-notes.py
"""
import json, os

DATA = os.path.join(os.path.dirname(__file__), "..", "..", "data")
SAR = os.path.join(DATA, "samhita", "sarangadhara")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
_cache = {}


def verse(sec, ch, label, strip=None):
    key = f"{sec}.{ch:02d}"
    if key not in _cache:
        _cache[key] = json.load(open(os.path.join(SAR, f"sarangadhara.{key}.json"), encoding="utf8"))
    for v in _cache[key]["verses"]:
        if v["label"] == str(label):
            t = v["sanskrit"].replace("\n", " ").strip()
            if strip:
                assert t.startswith(strip), (key, label, t[:40])
                t = t[len(strip):].strip()
            return t, v.get("anuvad_hi")
    raise KeyError((key, label))


def shloka(sec, ch, labels, anuvad=None, strip=None):
    """📜 SHLOKA box. labels: int or list of ints; strip: {label: heading}."""
    labels = labels if isinstance(labels, list) else [labels]
    strip = strip or {}
    texts, anus = [], []
    for l in labels:
        t, a = verse(sec, ch, l, strip.get(l))
        texts.append(t)
        anus.append(a)
    khanda = {"purva": "पू. ख.", "madhyama": "म. ख."}[sec]
    rng = str(labels[0]) if len(labels) == 1 else f"{labels[0]}–{labels[-1]}"
    ref = f"शा. सं. {khanda} {ch}/{rng}".translate(DIGITS)
    hindi = anuvad or " ".join(a for a in anus if a)
    assert hindi, (sec, ch, labels)
    lines = [f"> 📜 **SHLOKA** — {ref}", ">"] + [f"> {t}" for t in texts] + [">", f"> **अनुवाद:** {hindi}"]
    return "\n".join(lines)


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**", "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-RB — Rasashastra evam Bhaishajya Kalpana · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from the शार्ङ्गधर संहिता text in this app (Sanskrit Wikisource witness); the Hindi अनुवाद and everything else is AaptaKosha's own writing. Classical formulations are for academic study only, not self-treatment."""


def mcqs(items):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


def note(n, slug, title, unit, glance, objectives, terms, core, infographic, clinical, exam, mistakes, q):
    md = [f"# Bhaishajya Kalpana, Note {n}: {title}", "", HEADER.format(unit=unit), "",
          "## 1. At a glance", "", glance.strip(), "",
          "## 2. Learning objectives", "", "\n".join(f"{i}. {o}" for i, o in enumerate(objectives, 1)), "",
          "## 3. Sanskrit terms", "", "| Term | Meaning | Where it is used |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in terms]
    md += ["", "## 4. Core content", "", core.strip(), "",
           "## 5. Infographic", "", infographic.strip(), "",
           "## 6. Modern correlation", "", box("clin", clinical), "",
           "## 7. Exam section", "", box("exam", exam["weight"]), "",
           "**Long answer**", "", "\n".join(f"- {x}" for x in exam["long"]), "",
           "**Short notes**", "", "\n".join(f"- {x}" for x in exam["short"]), "",
           "**Viva**", "", "\n".join(f"- {x}" for x in exam["viva"]), "",
           "**MCQs (with answers)**", "", mcqs(q), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in mistakes), ""]
    return f"note.rb.{n:02d}-{slug}", "\n".join(md)


NOTES = []

# ---------------------------------------------------------------- 01 mana
NOTES.append(dict(
    n=1, slug="mana-paribhasha", samhita="sarangadhara.purva.01",
    title="मान परिभाषा (weights and measures)",
    unit="Paper I · Unit 2 — परिभाषा (terminology) · 10 marks",
    glance="""
मान (measurement) is the first परिभाषा (technical rule) of भैषज्य कल्पना (pharmaceutics): शार्ङ्गधर says no formulation can be planned without it.
The मागध मान (Magadha system) is preferred over the कालिङ्ग मान (Kalinga system).
The core ladder is ४ कर्ष = १ पल, ४ पल = १ कुडव, ४ कुडव = १ प्रस्थ, ४ प्रस्थ = १ आढक, ४ आढक = १ द्रोण, and १०० पल = १ तुला.
Liquid (द्रव) and fresh (आर्द्र) drugs are taken double from प्रस्थ upward, but तुला is never doubled.
A set of "default" rules (अनुक्त परिभाषा) fills in what a recipe leaves unsaid.""",
    objectives=[
        "Recite the मागध मान ladder from गुञ्जा to भार and give the metric equivalents used in the Ayurvedic Formulary of India (AFI).",
        "Explain the द्विगुण rule for द्रव and आर्द्र drugs and its exceptions.",
        "State the अनुक्त परिभाषा (defaults when a recipe is silent) and the classical सवीर्यता अवधि (shelf life).",
        "Convert a classical recipe quantity into grams/millilitres.",
    ],
    terms=[
        ("मान", "measurement", "every recipe"),
        ("परिभाषा", "technical rule / convention", "पूर्व खण्ड १"),
        ("मागध मान", "Magadha system of measures (preferred)", "Sharangadhara, AFI"),
        ("कालिङ्ग मान", "Kalinga system of measures", "Sharangadhara पू. १/४३"),
        ("गुञ्जा / रत्ती", "seed of Abrus; smallest practical weight", "bhasma doses"),
        ("कर्ष", "unit of ≈ 12 g; dose of कल्क, चूर्ण", "Sharangadhara, AFI"),
        ("पल", "४ कर्ष ≈ 48 g; dose of क्वाथ (२ पल)", "everywhere"),
        ("कुडव", "४ पल ≈ 192 g", "liquids"),
        ("प्रस्थ", "४ कुडव ≈ 768 g", "स्नेह recipes"),
        ("तुला", "१०० पल ≈ 4.8 kg", "अवलेह, अरिष्ट"),
        ("द्विगुण", "double", "द्रव / आर्द्र rule"),
        ("अनुक्त", "not stated", "default rules"),
    ],
    core=f"""
### 4.1 Why मान comes first

{shloka("purva", 1, 14, anuvad="मान के बिना द्रव्यों की युक्ति [योजना] कहीं भी सम्भव नहीं होती; इसलिए प्रयोग-कार्य के लिए मैं यहाँ मान बताता हूँ।")}

### 4.2 The मागध ladder (with AFI metric values)

| Unit | Equals | Metric (AFI) |
|---|---|---|
| गुञ्जा / रत्ती | — | 125 mg |
| माष | ८ गुञ्जा | 1 g |
| शाण | ¼ कर्ष | ≈ 3 g (derived) |
| कोल | ½ कर्ष | ≈ 6 g (derived) |
| कर्ष (तोला, अक्ष, पिचु…) | — | 12 g |
| शुक्ति | २ कर्ष | 24 g |
| पल (मुष्टि, बिल्व…) | ४ कर्ष | 48 g |
| प्रसृति | २ पल | 96 g |
| कुडव (अञ्जलि) | ४ पल | 192 g |
| शराव (मानिका) | ८ पल | 384 g |
| प्रस्थ | ४ कुडव | 768 g |
| आढक (पात्र) | ४ प्रस्थ | 3.072 kg |
| द्रोण (कलश, घट…) | ४ आढक | 12.288 kg |
| तुला | १०० पल | 4.8 kg |

शार्ङ्गधर gives two माष values: ६ रत्ती in the first ladder (पू. १/१९) and ८ (or ७) गुञ्जा in the later one (पू. १/४०). The AFI uses माष = 1 g; the ×4 steps below follow the first ladder, so शाण and कोल are derived from कर्ष, not from माष.

{shloka("purva", 1, 32, anuvad="माष, टङ्क, अक्ष, बिल्व, कुडव, प्रस्थ, आढक, राशि, गोणी और खारी — ये उत्तरोत्तर चार-चार गुने हैं।")}

{shloka("purva", 1, 31, anuvad="दो हज़ार पल का एक भार कहा गया है; सौ पल की तुला जाननी चाहिए — यह सर्वत्र निश्चय है।")}

{box("mem", "**मा-ट-अ-बि-कु-प्र-आ** — every step is ×4 (माष → टङ्क → अक्ष/कर्ष → बिल्व/पल → कुडव → प्रस्थ → आढक). Only तुला (१०० पल) and भार (२००० पल) break the ×4 pattern.")}

### 4.3 Two systems

{shloka("purva", 1, 43, anuvad="कालिङ्ग और मागध — दो प्रकार का मान कहा जाता है; मान को जानने वाले कालिङ्ग से मागध मान को श्रेष्ठ मानते हैं।")}

### 4.4 The द्विगुण (doubling) rule

{shloka("purva", 1, [33, 34], anuvad="गुञ्जा आदि मान से लेकर कुडव तक द्रव, आर्द्र और शुष्क द्रव्यों का मान समान माना गया है। प्रस्थ आदि मान से आगे द्रव और आर्द्र द्रव्यों का मान दुगुना होता है; परन्तु तुला का मान कहीं भी दुगुना नहीं कहा गया।")}

{shloka("purva", 1, 47, anuvad="सूखा और नया द्रव्य सब कार्यों में प्रयोग करें; आर्द्र [गीला] द्रव्य दुगुना लें — यह सर्वत्र निश्चय है।")}

{box("key", "Exceptions — always used fresh and **not** doubled: गुडूची, कुटज, वासा, कूष्माण्ड, शतावरी, अश्वगन्धा, सहचरी, शतपुष्पा, प्रसारिणी (पू. १/४५–४६).")}

### 4.5 अनुक्त परिभाषा (defaults)

{shloka("purva", 1, 48, anuvad="समय न कहा हो तो प्रातःकाल; अङ्ग न कहा हो तो मूल; भाग न कहा हो तो समान भाग; पात्र न कहा हो तो मिट्टी का; द्रव न कहा हो तो जल; और तैल न कहा हो तो तिल-तैल लें।")}

### 4.6 सवीर्यता अवधि (classical shelf life)

{shloka("purva", 1, [51, 52, 53], anuvad="रूप वैसा ही रहने पर भी औषध एक वर्ष के बाद गुणहीन हो जाती है; चूर्ण दो मास के बाद हीनवीर्य हो जाता है। गुटिका और लेह एक वर्ष के बाद, तथा घृत-तैल आदि चार मास से अधिक होने पर हीन हो जाते हैं। ओषधियाँ एक वर्ष बाद लघुपाक और निर्वीर्य हो जाती हैं; परन्तु आसव, धातु [भस्म] और रस पुराने होने पर गुणयुक्त होते हैं।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> माष ×4 → शाण/टङ्क ×2 → कोल ×2 → **कर्ष (12 g)** ×4 → **पल (48 g)** ×4 → **कुडव (192 g)** ×4 → **प्रस्थ (768 g)** ×4 → आढक ×4 → द्रोण
>
> Side branch: **१०० पल = तुला (4.8 kg)** · २००० पल = भार""",
    clinical="""
The AFI and API publish fixed metric equivalents so that classical recipes can be manufactured reproducibly; labels on Ayurvedic medicines use these metric values.
Classical shelf-life verses are replaced in law by the shelf-life schedule under the Drugs Rules, 1945 (Rule 161B) — check the current notification for numbers; do not quote the classical periods as legal shelf life.""",
    exam=dict(
        weight="Unit 2 (परिभाषा) carries 10 marks in Paper I. मान conversions and the द्विगुण rule are frequent 2–5 mark questions; अनुक्त परिभाषा is a favourite viva question.",
        long=["Describe मान परिभाषा according to शार्ङ्गधर with metric equivalents, the द्विगुण rule and its exceptions."],
        short=["मागध and कालिङ्ग मान", "द्विगुण परिभाषा", "अनुक्त परिभाषा", "सवीर्यता अवधि of churna, gutika, sneha and asava"],
        viva=["How many पल in one तुला?", "What is taken when the part of the plant is not stated?", "Name three drugs always used fresh without doubling.", "From which unit does doubling for liquids begin?"],
    ),
    mistakes=[
        "Doubling तुला for liquids — शार्ङ्गधर says तुला is never doubled.",
        "Doubling below प्रस्थ — up to कुडव, द्रव, आर्द्र and शुष्क are taken equal.",
        "Writing कर्ष = 10 g. The AFI value used in exams is 12 g; पल = 48 g.",
    ],
    q=[
        ("One तुला equals", ["50 पल", "100 पल", "200 पल", "1000 पल"], 1, "पू. १/३१"),
        ("Doubling of liquids begins from", ["कर्ष", "पल", "कुडव", "प्रस्थ"], 3, "पू. १/३४"),
        ("If the container is not stated, use a vessel of", ["iron", "copper", "earth", "glass"], 2, "पात्रेऽनुक्ते च मृण्मयम्"),
        ("Which is used fresh and not doubled?", ["हरीतकी", "गुडूची", "पिप्पली", "शुण्ठी"], 1, "पू. १/४५–४६"),
        ("Classical potency period of चूर्ण", ["2 months", "4 months", "1 year", "never lost"], 0, "पू. १/५१"),
    ],
))

# ---------------------------------------------------------------- 02 panchavidha + swarasa
NOTES.append(dict(
    n=2, slug="panchavidha-kashaya-swarasa", samhita="sarangadhara.madhyama.01",
    title="पञ्चविध कषाय कल्पना and स्वरस (five primary dosage forms; fresh juice)",
    unit="Paper I · Unit 6 — कल्पना निर्माण I (primary & secondary dosage forms) · 10 marks",
    glance="""
पञ्चविध कषाय कल्पना (the five basic dosage forms) are स्वरस (fresh juice), कल्क (paste), क्वाथ (decoction), हिम (cold infusion) and फाण्ट (hot infusion).
They become progressively lighter (लघु) in that order, so the dose rises from ½ पल of स्वरस to 2 पल of क्वाथ/हिम/फाण्ट.
स्वरस is the juice of a fresh drug, crushed and squeezed through cloth; two substitutes exist when fresh drug is not available.
पुटपाक (juice extraction by roasting in a sealed coating) is a special स्वरस method for hard or less juicy drugs.""",
    objectives=[
        "List the पञ्चविध कषाय कल्पना in order with their relative लघुत्व and doses.",
        "Define स्वरस and describe its two substitutes (शीत and अग्नि-सिद्ध methods).",
        "State the dose and प्रक्षेप (additive) quantities for स्वरस.",
        "Describe पुटपाक, its सिद्धि लक्षण (sign of completion) and dose.",
    ],
    terms=[
        ("कषाय कल्पना", "basic liquid/semi-solid dosage form", "चरक सू. ४, शार्ङ्गधर म. १"),
        ("स्वरस", "expressed juice of a fresh drug", "म. १/२"),
        ("क्षुण्ण", "crushed / pounded", "स्वरस, क्वाथ"),
        ("वस्त्रनिष्पीडित", "squeezed through cloth", "स्वरस"),
        ("अहोरात्र", "day and night (24 h)", "स्वरस substitute"),
        ("पादशेष", "reduced to one quarter", "स्वरस substitute, स्नेह"),
        ("प्रक्षेप", "additive mixed in after preparation", "all कल्पना"),
        ("कोल", "½ कर्ष (≈ 6 g)", "प्रक्षेप in स्वरस"),
        ("पुटपाक", "roasting a drug sealed in leaves and clay/dough to obtain juice", "म. १/२१–३७"),
        ("अङ्गारवर्णता", "glowing-coal colour", "पुटपाक सिद्धि"),
    ],
    core=f"""
### 4.1 The five forms

{shloka("madhyama", 1, 1)}

| कल्पना | Ratio / method | Dose (शार्ङ्गधर) |
|---|---|---|
| स्वरस | fresh juice | ½ पल |
| कल्क | wet grinding | १ कर्ष |
| क्वाथ | १ : १६ → ⅛ | २ पल |
| हिम | १ : ६, overnight, cold | २ पल |
| फाण्ट | १ : ४, hot water | २ पल |

{box("key", "The forms are **लघु यथोत्तरम्** — each is lighter than the one before. The heavier the form, the smaller the dose.")}

### 4.2 स्वरस — definition

{shloka("madhyama", 1, 2)}

### 4.3 Substitutes when fresh drug is not available

{shloka("madhyama", 1, [3, 4])}

### 4.4 Dose and additives

{shloka("madhyama", 1, 5)}

{shloka("madhyama", 1, 6)}

{box("mem", "स्वरस: **½ पल** fresh · **१ पल** substitute · प्रक्षेप **१ कोल**.")}

### 4.5 पुटपाक

{shloka("madhyama", 1, [21, 22])}

{shloka("madhyama", 1, 23)}

The drug paste is wrapped in leaves (काश्मरी, वट, जम्बू), tied, covered with a 2-अङ्गुल layer of clay or wheat dough and roasted in embers until the outer coat glows like coal; the juice is then squeezed out. Examples in the chapter: कुटज पुटपाक in आमातिसार, शुण्ठी–एरण्डमूल in आमवात, वासा पुटपाक in रक्तपित्त.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> Fresh drug → कूटना (crush) → वस्त्र से निचोड़ना (squeeze) → **स्वरस (½ पल)**
> No fresh drug → (a) १ कुडव चूर्ण + २× जल, 24 h → छानना · (b) शुष्क द्रव्य + ८× जल → ¼ शेष → **१ पल**
> Hard drug → पत्र-वेष्टन + मृत्तिका/गोधूम लेप → अङ्गार पर पाक → **पुटपाक स्वरस (१ पल + १ कर्ष मधु)**""",
    clinical="""
स्वरस is an expressed juice: the most concentrated, least processed form, with all water-soluble and heat-labile constituents intact — and the most perishable (microbial growth within hours), so it is prepared fresh. Modern equivalents are fresh juices and, industrially, spray-dried juice powders (e.g. घृतकुमारी, आमलकी).
पुटपाक works like a closed-vessel steam/pressure extraction: the moisture trapped inside the coat softens tissue so juice can be expressed from hard drugs.""",
    exam=dict(
        weight="Unit 6 carries 10 marks. पञ्चविध कषाय with doses is among the most repeated questions in Paper I; पुटपाक is a common short note.",
        long=["Describe पञ्चविध कषाय कल्पना with methods, doses and their relative लघुत्व.", "Define स्वरस. Describe its methods of preparation, dose, प्रक्षेप and पुटपाक."],
        short=["स्वरस substitutes", "पुटपाक", "लघवः स्युर्यथोत्तरम्"],
        viva=["Which कषाय कल्पना is the heaviest?", "Dose of स्वरस?", "What is the sign that पुटपाक is complete?", "Name three leaves used to wrap पुटपाक."],
    ),
    mistakes=[
        "Writing the order as स्वरस, क्वाथ, कल्क… — the verse order is स्वरस, कल्क, क्वाथ, हिम, फाण्ट.",
        "Giving the substitute स्वरस the same ½-पल dose — it is १ पल.",
        "Treating पुटपाक as a कल्क method: शार्ङ्गधर teaches it under स्वरस because juice is what is taken.",
    ],
    q=[
        ("Which of the पञ्चविध कषाय is the lightest?", ["स्वरस", "कल्क", "क्वाथ", "फाण्ट"], 3, "लघवः स्युर्यथोत्तरम्"),
        ("Dose of fresh स्वरस", ["½ पल", "१ पल", "२ पल", "१ कर्ष"], 0, "म. १/५"),
        ("Water for the अग्नि-सिद्ध स्वरस substitute", ["2 times", "4 times", "8 times", "16 times"], 2, "म. १/४"),
        ("पुटपाक is complete when the coating", ["cracks", "turns coal-red", "smokes", "turns white"], 1, "लेपस्याङ्गारवर्णता"),
        ("प्रक्षेप quantity in स्वरस", ["१ कोल", "१ कर्ष", "१ पल", "१ शाण"], 0, "म. १/६"),
    ],
))

# ---------------------------------------------------------------- 03 kalka
NOTES.append(dict(
    n=3, slug="kalka-kalpana", samhita="sarangadhara.madhyama.05",
    title="कल्क कल्पना (paste)",
    unit="Paper I · Unit 6 — कल्पना निर्माण I · 10 marks",
    glance="""
कल्क (paste) is a fresh drug ground on a stone, or a dry drug ground with water.
Its synonyms are प्रक्षेप and आवाप, and its dose is १ कर्ष.
Additives follow a fixed rule: मधु, घृत, तैल double; सिता and गुड equal; liquids four times.
कल्क is also the drug-paste component of स्नेह कल्पना, and the base of वर्धमान पिप्पली and रसोन कल्क.""",
    objectives=[
        "Define कल्क and give its synonyms and dose.",
        "State the प्रक्षेप rule for कल्क.",
        "Describe वर्धमान पिप्पली and रसोन कल्क as classical examples.",
        "Explain the role of कल्क in स्नेह and लेप.",
    ],
    terms=[
        ("कल्क", "paste made by wet grinding", "म. ५"),
        ("आर्द्र", "fresh / wet", "कल्क, मान"),
        ("शिलापिष्ट", "ground on a stone slab", "कल्क"),
        ("प्रक्षेप / आवाप", "synonyms of कल्क (also 'additive')", "म. ५/१"),
        ("वर्धमान", "increasing step by step", "पिप्पली रसायन"),
        ("अनुपान", "vehicle taken after a medicine", "रसोन कल्क"),
    ],
    core=f"""
### 4.1 Definition, synonyms, dose

{shloka("madhyama", 5, 1)}

### 4.2 Additives

{shloka("madhyama", 5, 2)}

{box("mem", "कल्क: **मधु-घृत-तैल ×2 · सिता-गुड ×1 · द्रव ×4**.")}

### 4.3 वर्धमान पिप्पली

{shloka("madhyama", 5, [3, 4])}

### 4.4 रसोन कल्क (summary)

Fresh garlic cloves are peeled, the central sprout removed, soaked overnight in तक्र (buttermilk) to remove the strong smell, ground, and mixed with ⅕ part of a powder of सौवर्चल, यवानी, roasted हिङ्गु, सैन्धव, त्रिकटु and जीरा. Dose: १ कर्ष, with एरण्ड decoction as अनुपान, in वातव्याधि such as अर्दित, गृध्रसी, ऊरुस्तम्भ (म. ५/८–१५). The patient avoids अजीर्ण, sun, anger, excess water, milk and jaggery.

{box("key", "In स्नेह कल्पना, कल्क : स्नेह : द्रव = १ : ४ : १६ — so the same कल्क concept carries into Note 9.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> आर्द्र द्रव्य → शिला पर पेषण → **कल्क** ← शुष्क द्रव्य + जल → पेषण
> **Dose १ कर्ष** · + मधु/घृत/तैल ×2 · + सिता/गुड ×1 · + द्रव ×4""",
    clinical="""
कल्क is a wet-milled paste: the whole drug (fibre included) is taken, so it retains both water- and fat-soluble constituents. Modern counterparts are pastes for topical use and wet-granulation masses. Freshly ground पेस्ट spoil quickly and should be used the same day.""",
    exam=dict(
        weight="कल्क appears as a 2–5 mark short note in Unit 6; वर्धमान पिप्पली is a classic viva and MCQ point.",
        long=["Describe कल्क कल्पना with definition, synonyms, dose, प्रक्षेप rules and two examples."],
        short=["वर्धमान पिप्पली", "रसोन कल्क", "Synonyms of कल्क"],
        viva=["Dose of कल्क?", "Synonyms of कल्क?", "How long is the वर्धमान पिप्पली course?"],
    ),
    mistakes=[
        "Mixing the कल्क rule (गुड equal) with the अवलेह rule (गुड double).",
        "Calling प्रक्षेप only an 'additive' — in शार्ङ्गधर म. ५/१ it is also a synonym of कल्क.",
    ],
    q=[
        ("Dose of कल्क", ["½ पल", "१ कर्ष", "२ पल", "१ पल"], 1, "म. ५/१"),
        ("Synonym of कल्क", ["फाण्ट", "आवाप", "निर्यूह", "रज"], 1, "प्रक्षेपावापकल्काः"),
        ("In कल्क, मधु is added", ["equal", "double", "four times", "half"], 1, "म. ५/२"),
        ("वर्धमान पिप्पली course lasts", ["10 days", "14 days", "20 days", "30 days"], 2, "विंशद्दिनैः"),
    ],
))

# ---------------------------------------------------------------- 04 kwatha
NOTES.append(dict(
    n=4, slug="kwatha-kalpana", samhita="sarangadhara.madhyama.02",
    title="क्वाथ कल्पना (decoction)",
    unit="Paper I · Unit 6 — कल्पना निर्माण I · 10 marks",
    glance="""
क्वाथ (decoction) is made by boiling १ पल of coarsely crushed drug in १६ parts water in an earthen pot on mild fire until ⅛ remains.
Its synonyms are शृत, कषाय and निर्यूह; the dose is २ पल, taken lukewarm after the previous meal is digested.
Sugar and honey are added by दोष: सिता ¼, ⅛, ¹⁄₁₆ for वात, पित्त, कफ — honey the reverse.
The vessel is kept uncovered, otherwise the decoction becomes heavy to digest.""",
    objectives=[
        "Describe the method of क्वाथ with ratio, reduction, vessel and fire.",
        "List the synonyms and dose of क्वाथ.",
        "State the प्रक्षेप rules for सिता, मधु, चूर्ण and द्रव by दोष.",
        "Explain why the vessel is not covered.",
    ],
    terms=[
        ("क्वाथ", "decoction", "म. २"),
        ("शृत / कषाय / निर्यूह", "synonyms of क्वाथ", "म. २/२"),
        ("अष्टमांशावशेष", "reduced to one-eighth", "क्वाथ"),
        ("मृद्वग्नि", "mild fire", "क्वाथ, स्नेहपाक"),
        ("कोष्ण", "lukewarm", "taking क्वाथ"),
        ("सिता", "sugar candy", "प्रक्षेप"),
        ("दुर्जर", "hard to digest", "covered vessel"),
    ],
    core=f"""
### 4.1 Method

{shloka("madhyama", 2, 1, anuvad="एक पल कूटे हुए द्रव्य में सोलह गुना जल डालें, मिट्टी के पात्र में क्वाथ करें और अष्टमांश शेष रहने पर ग्रहण करें; बुद्धिमान वैद्य मन्द अग्नि पर सिद्ध उस जल को कुनकुना पिलाए।")}

### 4.2 Synonyms and time of taking

{shloka("madhyama", 2, [2, 3], strip={2: "क्वाथपर्यायनामानि", 3: "क्वाथपानसमयः"}, anuvad="वह [क्वाथ] शृत, क्वाथ, कषाय और निर्यूह कहलाता है। आहार-रस का पाक हो जाने पर, वृद्ध वैद्य के उपदेश से, भली-भाँति पका दो पल क्वाथ पिएँ।")}

### 4.3 Additives by दोष

{shloka("madhyama", 2, 4, strip={4: "क्वाथे सितामधुनोः प्रक्षेपपरिमाणम्"}, anuvad="क्वाथ में वात, पित्त और कफ रोग में मिश्री क्रमशः चौथाई, आठवाँ और सोलहवाँ अंश मिलाएँ; मधु इसके विपरीत माना गया है।")}

| दोष | सिता | मधु |
|---|---|---|
| वात | ¼ | ¹⁄₁₆ |
| पित्त | ⅛ | ⅛ |
| कफ | ¹⁄₁₆ | ¼ |

Powders such as जीरक, गुग्गुलु, क्षार, लवण, शिलाजतु, हिङ्गु, त्रिकटु are added १ शाण; liquids and pastes (क्षीर, घृत, गुड, तैल, मूत्र, कल्क, चूर्ण) १ कर्ष (म. २/५–६).

### 4.4 Do not cover the vessel

{shloka("madhyama", 2, 7, strip={7: "पाकसमये क्वाथपात्रपिधाननिषेधः"}, anuvad="ढक्कन लगे मुख वाले पात्र में [पकाया] जल दुर्जर [कठिनता से पचने वाला] हो जाता है; इसलिए क्वाथ आदि ढक्कन हटाकर बनाने का निश्चय है।")}

{box("mem", "क्वाथ = **१ : १६ → ⅛ · २ पल · खुला मिट्टी का पात्र · मृदु अग्नि · कोष्ण**. Honey is the mirror image of sugar.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> १ पल यवकुट द्रव्य + १६ पल जल → मृत्पात्र, खुला मुख, मृदु अग्नि → ⅛ शेष (२ पल) → छानना → कोष्ण सेवन
> प्रक्षेप: सिता (वा ¼ · पि ⅛ · क ¹⁄₁₆) · मधु उल्टा · चूर्ण १ शाण · द्रव/कल्क १ कर्ष""",
    clinical="""
क्वाथ is an aqueous decoction — the standard method for hard, woody drugs whose water-soluble constituents need prolonged boiling. Volatile oils are lost, which is why aromatic drugs are better given as फाण्ट or हिम. Industrially, क्वाथ is supplied as क्वाथ चूर्ण (coarse powder for home decoction) or concentrated into tablets (घन वटी) and syrups.""",
    exam=dict(
        weight="क्वाथ is asked almost every year in Unit 6 (10 marks) — method, synonyms and the सिता/मधु table.",
        long=["Describe क्वाथ कल्पना with method, synonyms, dose, time of administration and प्रक्षेप rules."],
        short=["Synonyms of क्वाथ", "Why the क्वाथ vessel is kept open", "प्रक्षेप in क्वाथ by दोष"],
        viva=["Ratio of water in क्वाथ?", "How much remains?", "How much honey in a कफज disease?"],
    ),
    mistakes=[
        "Writing reduction to ¼ for medicinal क्वाथ — ¼ is for स्नेह-पाक क्वाथ and the स्वरस substitute; शार्ङ्गधर's oral क्वाथ is ⅛.",
        "Giving the same honey proportion as sugar — honey is reversed (most in कफ).",
    ],
    q=[
        ("Water used for क्वाथ (शार्ङ्गधर)", ["4 times", "8 times", "16 times", "6 times"], 2, "पानीयं षोडशगुणम्"),
        ("Which is NOT a synonym of क्वाथ?", ["शृत", "निर्यूह", "कषाय", "आवाप"], 3, "आवाप is कल्क"),
        ("Sugar in a वात disease decoction", ["¼", "⅛", "¹⁄₁₆", "equal"], 0, "म. २/४"),
        ("Covering the vessel makes the decoction", ["stronger", "दुर्जर (hard to digest)", "sour", "cold"], 1, "म. २/७"),
    ],
))

# ---------------------------------------------------------------- 05 hima, phanta, mantha
NOTES.append(dict(
    n=5, slug="hima-phanta-mantha", samhita="sarangadhara.madhyama.03",
    title="हिम, फाण्ट and मन्थ (cold infusion, hot infusion, churned drink)",
    unit="Paper I · Unit 6 — कल्पना निर्माण I · 10 marks",
    glance="""
फाण्ट (hot infusion): १ पल crushed drug + ४ पल hot water in an earthen pot, filtered through cloth; dose २ पल.
हिम or शीतकषाय (cold infusion): १ पल drug soaked overnight in ६ पल water; dose like फाण्ट (२ पल).
मन्थ (churned drink) is a type of फाण्ट: १ पल drug + ४ पल cold water, churned; dose २ पल.
These are the lightest कषाय forms, used for aromatic, delicate and पित्त-pacifying drugs.""",
    objectives=[
        "Give the ratios, method and dose of फाण्ट, हिम and मन्थ.",
        "Distinguish the three from क्वाथ.",
        "Name two classical examples of each (म. ३ and म. ४).",
    ],
    terms=[
        ("फाण्ट", "hot infusion", "म. ३"),
        ("हिम / शीतकषाय", "cold infusion (overnight)", "म. ४"),
        ("मन्थ", "drink made by churning drug in cold water", "म. ३/९"),
        ("निशोषित", "kept overnight", "हिम"),
        ("चूर्णद्रव", "liquid made from a powder", "फाण्ट"),
    ],
    core=f"""
### 4.1 फाण्ट

{shloka("madhyama", 3, [1, 2])}

### 4.2 मन्थ — a variety of फाण्ट

{shloka("madhyama", 3, 9)}

### 4.3 हिम

{shloka("madhyama", 4, 1)}

| | फाण्ट | हिम | मन्थ | क्वाथ (for contrast) |
|---|---|---|---|---|
| Drug : water | १ : ४ | १ : ६ | १ : ४ | १ : १६ |
| Water | hot | cold, overnight | cold, churned | boiled to ⅛ |
| Dose | २ पल | २ पल | २ पल | २ पल |

Examples: धान्यक हिम with sugar in अन्तर्दाह and तृष्णा (म. ४/७); गुडूची हिम in जीर्णज्वर (म. ४/६); खर्जूर-दाडिम-द्राक्षा मन्थ in मद्य-विकार (म. ३/१०).

{box("mem", "**फा-४-गर्म, हि-६-रात, म-४-मथ** — फाण्ट 4 hot, हिम 6 overnight, मन्थ 4 churned. All three: २ पल.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> १ पल द्रव्य → + ४ पल उष्ण जल → छानना → **फाण्ट**
> १ पल द्रव्य → + ६ पल जल → रात भर → छानना → **हिम**
> १ पल द्रव्य → + ४ पल शीत जल → मन्थन → **मन्थ**""",
    clinical="""
फाण्ट corresponds to an infusion (like tea): short contact with hot water extracts aromatic and readily soluble constituents without long boiling. हिम is a cold maceration, suited to heat-sensitive constituents and to cooling, पित्त-pacifying use. Both spoil quickly and should be prepared fresh.""",
    exam=dict(
        weight="Comparison tables of फाण्ट, हिम, मन्थ and क्वाथ are favourite 5-mark questions in Unit 6.",
        long=["Compare स्वरस, कल्क, क्वाथ, हिम and फाण्ट in a table with method and dose."],
        short=["हिम कल्पना", "फाण्ट कल्पना", "मन्थ"],
        viva=["Synonym of हिम?", "Water ratio in फाण्ट?", "Is मन्थ a type of फाण्ट or of हिम according to शार्ङ्गधर?"],
    ),
    mistakes=[
        "Saying हिम uses ४ parts water — that is फाण्ट/मन्थ; हिम uses ६.",
        "Listing मन्थ as a sixth कषाय — शार्ङ्गधर calls it a फाण्ट-भेद.",
    ],
    q=[
        ("Water used for हिम", ["4 parts", "6 parts", "8 parts", "16 parts"], 1, "षड्भिर्नीरपलैः"),
        ("Synonym of हिम", ["शीतकषाय", "निर्यूह", "आवाप", "शृत"], 0, "म. ४/१"),
        ("मन्थ is a variety of", ["क्वाथ", "हिम", "फाण्ट", "कल्क"], 2, "मन्थोऽपि फाण्टभेदः"),
        ("Dose of फाण्ट", ["½ पल", "१ पल", "२ पल", "४ पल"], 2, "द्विपलोन्मितम्"),
    ],
))

# ---------------------------------------------------------------- 06 churna
NOTES.append(dict(
    n=6, slug="churna-kalpana", samhita="sarangadhara.madhyama.06",
    title="चूर्ण कल्पना (powder)",
    unit="Paper I · Unit 6 — कल्पना निर्माण I · 10 marks",
    glance="""
चूर्ण (powder) is a completely dry drug, finely powdered and sieved through cloth; synonyms रज and क्षोद; dose १ कर्ष.
गुड is added equal, शर्करा double; हिङ्गु is roasted first so it does not cause nausea.
For licking, liquids are double; for drinking, four times.
अनुपान is ३, २, १ पल in वात, पित्त, कफ, and भावना (trituration) uses just enough liquid to soak the powder.""",
    objectives=[
        "Define चूर्ण with synonyms, dose and particle-size test.",
        "State the rules for गुड, शर्करा, हिङ्गु and अनुपान.",
        "Explain भावना and its quantity.",
    ],
    terms=[
        ("चूर्ण / रज / क्षोद", "powder and its synonyms", "म. ६/१"),
        ("वस्त्रगालित", "sieved through cloth", "चूर्ण"),
        ("भावना", "trituration/levigation of a powder with a liquid", "म. ६/६"),
        ("अनुपान", "vehicle taken with or after a medicine", "म. ६/४–५"),
        ("उत्क्लेद", "nausea", "raw हिङ्गु"),
    ],
    core=f"""
### 4.1 Definition and dose

{shloka("madhyama", 6, 1, anuvad="अत्यन्त सूखे द्रव्य को भली-भाँति पीसकर कपड़े से छाना जाए, वह चूर्ण है; उसे रज और क्षोद भी कहते हैं; उसकी मात्रा एक कर्ष है।")}

### 4.2 Additives

{shloka("madhyama", 6, 2, strip={2: "चूर्णे गुडादिमानकल्पना"}, anuvad="चूर्ण में गुड़ समान मात्रा में और शर्करा दुगुनी देनी चाहिए; चूर्णों में भुनी हुई हिङ्गु दें, जिससे वह उत्क्लेद [मिचली] न करे।")}

{shloka("madhyama", 6, 3, strip={3: "चूर्णानुपानमानव्यवस्था"}, anuvad="घृत आदि सब द्रवों के साथ चूर्ण को दुगुने द्रव में मिलाकर चाटें; और चार गुने द्रव में घोलकर पिएँ।")}

### 4.3 अनुपान

{shloka("madhyama", 6, [4, 5], strip={4: "चूर्णादीनां दोषानुसारेणानुपानमानकल्पना", 5: "अनुपानस्यावश्यकता"}, anuvad="चूर्ण, अवलेह, गुटिका और कल्क का अनुपान वात, पित्त और कफ रोग में क्रमशः तीन, दो और एक पल लें। जैसे जल में डाला तैल क्षण भर में फैल जाता है, वैसे ही अनुपान के बल से औषध शरीर में फैल जाती है।")}

### 4.4 भावना

{shloka("madhyama", 6, 6, strip={6: "चूर्णार्थे भावनापरिमाणनिर्देशः"}, anuvad="जितने द्रव से सारा चूर्ण भली-भाँति भीग जाए, वैद्यों ने चूर्ण में भावना का वही प्रमाण कहा है।")}

{box("mem", "चूर्ण: **१ कर्ष · गुड ×1 · शर्करा ×2 · लेह में द्रव ×2 · पान में ×4 · अनुपान ३-२-१ पल (वा-पि-क)**.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> अत्यन्त शुष्क द्रव्य → कूटना/पीसना → वस्त्रगालन → **चूर्ण (१ कर्ष)** → भावना (optional) → सेवन with अनुपान""",
    clinical="""
चूर्ण is a powder dosage form. Modern quality checks (API) include particle size (sieve number), loss on drying, total ash, acid-insoluble ash, extractives and microbial limits. Fine powder has a large surface area, which explains its quick loss of potency in the classical text (२ months).""",
    exam=dict(
        weight="चूर्ण is a frequent 5-mark short note in Unit 6; अनुपान quantities and भावना are MCQ favourites.",
        long=["Describe चूर्ण कल्पना with definition, dose, additives, अनुपान and भावना; add two examples."],
        short=["भावना", "अनुपान according to दोष", "Synonyms of चूर्ण"],
        viva=["Why is हिङ्गु roasted before adding to चूर्ण?", "How much liquid for भावना?", "Anupana quantity in कफज disease?"],
    ),
    mistakes=[
        "Saying शर्करा equal and गुड double — it is the opposite (गुड sam, शर्करा double).",
        "Forgetting that the ३-२-१ पल अनुपान rule covers चूर्ण, अवलेह, गुटिका and कल्क.",
    ],
    q=[
        ("Synonym of चूर्ण", ["क्षोद", "निर्यूह", "आवाप", "मन्थ"], 0, "म. ६/१"),
        ("शर्करा in चूर्ण", ["equal", "double", "four times", "half"], 1, "शर्करा द्विगुणा"),
        ("अनुपान quantity in वातज disease", ["1 पल", "2 पल", "3 पल", "4 पल"], 2, "त्रि-द्वि-एक पल"),
        ("Liquid for भावना", ["equal to powder", "double", "just enough to soak", "16 times"], 2, "म. ६/६"),
    ],
))

# ---------------------------------------------------------------- 07 vati
NOTES.append(dict(
    n=7, slug="vati-gutika-kalpana", samhita="sarangadhara.madhyama.07",
    title="वटी / गुटिका कल्पना (pills and tablets)",
    unit="Paper I · Unit 7 — कल्पना निर्माण II · 10 marks",
    glance="""
वटक (pill) has seven names: गुटिका, वटी, मोदक, वटिका, पिण्डी, गुड, वर्ति.
It is made either with heat (गुड or शर्करा cooked like a लेह, or गुग्गुलु, then powder mixed in) or without heat (गुग्गुलु, a liquid or honey as binder).
Binder ratios: सिता ×4, गुड ×2, गुग्गुलु equal, मधु equal, and liquid ×2 for मोदक.
Dose is १ कर्ष, adjusted to strength; वटी keeps its potency for a year.""",
    objectives=[
        "List the synonyms of वटी and the two methods (साग्नि, निरग्नि).",
        "State the binder ratios and dose.",
        "Describe the general process of making वटी and quality checks.",
    ],
    terms=[
        ("वटक / वटी / गुटिका", "pill", "म. ७"),
        ("मोदक", "large sweet bolus", "म. ७/१, ४"),
        ("वर्ति", "elongated pill / suppository-like stick", "म. ७/१"),
        ("साग्नि", "with heat", "गुड-पाक वटी"),
        ("निरग्नि", "without heat", "गुग्गुलु, मधु वटी"),
        ("गुग्गुलु", "oleo-gum-resin, also a binder", "गुग्गुलु कल्प"),
    ],
    core=f"""
### 4.1 Names

{shloka("madhyama", 7, 1, anuvad="अब वटक कहे जाते हैं; उनके नाम हैं — गुटिका, वटी, मोदक, वटिका, पिण्डी, गुड और वर्ति।")}

### 4.2 Two methods

{shloka("madhyama", 7, [2, 3], anuvad="गुड़ या शर्करा को अग्नि पर लेह की भाँति पकाएँ, अथवा गुग्गुलु लें, और उसमें चूर्ण डालें — उससे बनी वटी होती है। कहीं-कहीं बिना अग्नि के सिद्ध गुग्गुलु से वटी बनाएँ; अथवा द्रव या मधु से भी बुद्धिमान गुटिका बनवाए।")}

### 4.3 Ratios and dose

{shloka("madhyama", 7, [4, 5], anuvad="वटियों में मिश्री चार गुनी और गुड़ दुगुना दें; गुग्गुलु चूर्ण के समान और मधु भी उतना ही; मोदकों में द्रव दुगुना देना चाहिए। उसकी मात्रा एक कर्ष है; बल देखकर प्रयोग करें।")}

{box("mem", "वटी binders: **सिता ×4 · गुड ×2 · गुग्गुलु ×1 · मधु ×1 · (मोदक) द्रव ×2 · dose १ कर्ष**.")}

### 4.4 General process (textbook)

Powder the ingredients → (साग्नि) prepare गुड/शर्करा पाक to a soft thread consistency, or soften गुग्गुलु → add powder off the fire and mix → triturate (मर्दन) with the stated liquid → roll pills of the stated weight → dry in shade → store airtight. Examples in म. ७: चन्द्रप्रभा वटी, योगराज and कैशोर गुग्गुलु, मण्डूर वटक.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> साग्नि: गुड/शर्करा पाक (लेहवत्) → चूर्ण मिलाना → गोली → छाया-शोषण
> निरग्नि: चूर्ण + गुग्गुलु/मधु/द्रव → मर्दन → गोली → छाया-शोषण""",
    clinical="""
वटी corresponds to pills and tablets. Modern checks: uniformity of weight, disintegration time, hardness and friability (for compressed tablets), moisture content and microbial limits. Many classical वटी are now made by granulation and compression rather than hand-rolling.""",
    exam=dict(
        weight="Unit 7 carries 10 marks; वटी is a common 5-mark question with synonyms and binder ratios.",
        long=["Describe वटी कल्पना with synonyms, methods, ratios of binders, dose and quality control."],
        short=["Synonyms of वटी", "साग्नि and निरग्नि वटी", "गुग्गुलु as a binder"],
        viva=["How much सिता in a वटी?", "Name a निरग्नि वटी.", "Dose of वटी?"],
    ),
    mistakes=[
        "Writing गुड ×4 in वटी — सिता is ×4, गुड ×2.",
        "Applying the अवलेह ratio (द्रव ×4) to मोदक — मोदक takes द्रव ×2.",
    ],
    q=[
        ("Which is NOT a synonym of वटक?", ["वर्ति", "पिण्डी", "मोदक", "निर्यूह"], 3, "निर्यूह is क्वाथ"),
        ("सिता in वटी", ["equal", "double", "four times", "half"], 2, "सिता चतुर्गुणा"),
        ("गुग्गुलु in वटी is taken", ["equal to powder", "double", "half", "four times"], 0, "चूर्णसमः"),
        ("Dose of वटी", ["१ कर्ष", "१ पल", "½ पल", "२ पल"], 0, "म. ७/५"),
    ],
))

# ---------------------------------------------------------------- 08 avaleha
NOTES.append(dict(
    n=8, slug="avaleha-kalpana", samhita="sarangadhara.madhyama.08",
    title="अवलेह कल्पना (semi-solid confection)",
    unit="Paper I · Unit 7 — कल्पना निर्माण II · 10 marks",
    glance="""
अवलेह (confection) is a क्वाथ or similar liquid re-cooked until thick; synonyms रसक्रिया and लेह; dose १ पल.
When not stated, सिता is ×4 of the powder, गुड ×2, and liquid ×4.
सिद्धि लक्षण: it forms threads, sinks in water, holds a finger-print when pressed, and develops its own smell, colour and taste.
अनुपान: milk, sugar-cane juice, यूष, पञ्चमूल or वासा decoction. च्यवनप्राश is the classic example.""",
    objectives=[
        "Define अवलेह with synonyms and dose.",
        "State the standard ratios and the सिद्धि लक्षण.",
        "Describe the general method with च्यवनप्राश as an example.",
    ],
    terms=[
        ("अवलेह / लेह / रसक्रिया", "semi-solid confection", "म. ८/१"),
        ("तन्तुमत्त्व", "forming threads", "सिद्धि लक्षण"),
        ("अप्सु मज्जति", "sinks in water", "सिद्धि लक्षण"),
        ("मुद्रा", "impression when pressed", "सिद्धि लक्षण"),
        ("प्रक्षेप", "powders, honey etc. added after cooling", "च्यवनप्राश"),
    ],
    core=f"""
### 4.1 Definition and ratios

{shloka("madhyama", 8, [1, 2])}

### 4.2 सिद्धि लक्षण

{shloka("madhyama", 8, 3, anuvad="अवलेह भली-भाँति पक जाने पर उसमें तार बनते हैं, वह जल में डूब जाता है, दबाने पर उसमें कठोरता और [अङ्गुली की] मुद्रा बनती है, तथा उसकी अपनी गन्ध, वर्ण और रस उत्पन्न होते हैं।")}

### 4.3 अनुपान

{shloka("madhyama", 8, 4)}

{box("mem", "**तन्तु · मज्जन · मुद्रा · गन्ध-वर्ण-रस** — four signs of a cooked अवलेह.")}

### 4.4 General method (textbook)

Prepare the क्वाथ → strain → add गुड/शर्करा and cook on mild fire → when it starts forming threads, add घृत/तैल if any → remove from fire, add the प्रक्षेप powders → add मधु only after it cools → store in glass or glazed jars. च्यवनप्राश (म. ८/१०–२१) is the standard example.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> क्वाथ → छानना → + गुड/शर्करा → मृदु अग्नि पर पाक → तन्तु/मज्जन लक्षण → अग्नि से उतारना → प्रक्षेप चूर्ण → शीत होने पर मधु → **अवलेह (१ पल)**""",
    clinical="""
अवलेह is a semi-solid preparation where the high sugar concentration lowers water activity and acts as a preservative. Modern checks include moisture, total sugars, pH and microbial load; adding honey only after cooling avoids heating honey, which the classics forbid.""",
    exam=dict(
        weight="अवलेह with सिद्धि लक्षण is a regular 5-mark question in Unit 7; च्यवनप्राश is asked under Paper II formulations.",
        long=["Describe अवलेह कल्पना with definition, ratios, सिद्धि लक्षण, अनुपान and च्यवनप्राश as an example."],
        short=["सिद्धि लक्षण of अवलेह", "रसक्रिया"],
        viva=["Dose of अवलेह?", "When is honey added?", "Give two सिद्धि लक्षण."],
    ),
    mistakes=[
        "Adding honey during cooking — it is added after the अवलेह cools.",
        "Confusing the अवलेह ratio (गुड ×2 of powder) with चूर्ण (गुड equal).",
    ],
    q=[
        ("Synonym of अवलेह", ["रसक्रिया", "निर्यूह", "आवाप", "रज"], 0, "म. ८/१"),
        ("Dose of अवलेह", ["१ कर्ष", "१ पल", "२ पल", "½ पल"], 1, "पलोन्मिता"),
        ("A cooked अवलेह in water", ["floats", "sinks", "dissolves", "foams"], 1, "अवलेहोऽप्सु मज्जति"),
        ("सिता to powder in अवलेह", ["equal", "double", "four times", "eight times"], 2, "सिता चतुर्गुणा"),
    ],
))

# ---------------------------------------------------------------- 09 sneha
NOTES.append(dict(
    n=9, slug="sneha-kalpana", samhita="sarangadhara.madhyama.09",
    title="स्नेह कल्पना (medicated ghee and oil)",
    unit="Paper I · Unit 7 — कल्पना निर्माण II · 10 marks",
    glance="""
स्नेह कल्पना (medicated ghee/oil): कल्क : स्नेह : द्रव = १ : ४ : १६; dose १ पल.
Water to make the क्वाथ depends on the hardness of the drug (मृदु ×4, कठिन/मध्यम ×8, अत्यन्त कठिन ×16), reduced to ¼.
सिद्धि लक्षण: कल्क rolls into a वर्ति, no crackle in fire, foam rises in oil and subsides in ghee, smell-colour-taste appear.
Three पाक: मृदु (for नस्य), मध्य (for all uses), खर (for अभ्यङ्ग); beyond that दग्ध पाक is useless.""",
    objectives=[
        "State the general ratio of कल्क, स्नेह and द्रव and the dose.",
        "Explain the water ratios for क्वाथ by hardness of drug.",
        "List the स्नेहसिद्धि लक्षण and the three पाक with their uses.",
    ],
    terms=[
        ("स्नेह", "fat — घृत (ghee) or तैल (oil)", "म. ९"),
        ("स्नेहपाक", "cooking a fat with drug paste and liquid", "म. ९"),
        ("कल्क", "drug paste", "१ part"),
        ("द्रव", "liquid (water, क्वाथ, स्वरस, milk…)", "४ parts of स्नेह"),
        ("वर्ति", "roll / wick", "सिद्धि लक्षण"),
        ("मृदु / मध्य / खर पाक", "soft / medium / hard stage", "म. ९/१५–१८"),
        ("दग्ध पाक", "burnt stage", "rejected"),
        ("आमपाक", "under-cooked stage", "म. ९/१७"),
    ],
    core=f"""
### 4.1 General rule

{shloka("madhyama", 9, 1, strip={1: "घृततैलकल्पना"}, anuvad="कल्क से चार गुना घृत या तैल लेकर, [स्नेह से] चार गुने द्रव में सिद्ध करें; उसकी मात्रा एक पल है।")}

{shloka("madhyama", 9, [2, 3], strip={2: "स्नेहसाधनार्थं क्वाथपरिभाषा", 3: "मृदुद्रव्यादौ क्वथने जलप्रमाणम्"}, anuvad="क्वाथ्य द्रव्य से चार गुना जल डालकर क्वाथ करें, चतुर्थांश शेष लेकर उसी से स्नेह सिद्ध करें। मृदु द्रव्य में चार गुना, कठिन में आठ गुना, मध्यम द्रव्य में भी आठ गुना और अत्यन्त कठिन द्रव्य में सोलह गुना जल माना गया है।")}

### 4.2 सिद्धि लक्षण

{shloka("madhyama", 9, [13, 14], strip={13: "स्नेहसिद्धलक्षणम्", 14: "घृततैलपाकयोः सिद्धौ स्वरूपनिर्देशः"}, anuvad="जब अङ्गुली से मसलने पर स्नेह-कल्क वर्ति [बत्ती] जैसा बन जाए और अग्नि में डालने पर स्नेह शब्द न करे, तब स्नेह सिद्ध होता है। जब तैल में फेन उठे और घृत में फेन शान्त हो जाए, तथा गन्ध, वर्ण और रस उत्पन्न हों, तब स्नेह सिद्ध होता है।")}

### 4.3 Three पाक and their uses

{shloka("madhyama", 9, [15, 16], strip={15: "स्नेहपाकस्य भेदास्तल्लक्षणानि च", 16: "मध्यपाकस्य सिद्धिश्च"}, anuvad="स्नेहपाक तीन प्रकार का कहा गया है — मृदु, मध्य और खर; जिसमें कल्क थोड़ा सरस रहे वह मृदु पाक है। कल्क नीरस और कोमल हो तो मध्य पाक; कल्क कुछ कठोर हो तो खर पाक; उसके बाद दग्ध पाक होता है जो दाहकारक और निष्प्रयोजन है।")}

{shloka("madhyama", 9, 18, strip={18: "मृद्वादिपाकस्नेहानां नियमाः"}, anuvad="नस्य के लिए मृदु पाक, सब कर्मों के लिए मध्यम और अभ्यङ्ग के लिए खर पाक कहा गया है; इस प्रकार यथोचित प्रयोग करें।")}

| पाक | कल्क | Use |
|---|---|---|
| मृदु | slightly moist | नस्य |
| मध्य | dry, soft | पान, बस्ति — all uses |
| खर | slightly hard | अभ्यङ्ग |
| दग्ध | burnt | useless, causes burning |

{box("mem", "**१ : ४ : १६** · फेन: तैल में उठे, घृत में बैठे · **नस्य-मृदु, सब-मध्य, अभ्यङ्ग-खर**.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> क्वाथ्य द्रव्य + जल (४/८/१६×) → ¼ शेष = द्रव
> स्नेह (४) + कल्क (१) + द्रव (१६) → मृदु अग्नि → मृदु → मध्य → खर → (दग्ध ✗) → छानना → **स्नेह (१ पल)**""",
    clinical="""
स्नेह कल्पना is a lipid-based extraction: fat-soluble constituents move into the ghee or oil while the water evaporates. The end-point signs (no crackle = no residual water) prevent rancidity from leftover moisture. Modern checks: moisture, acid value, peroxide value, saponification value and refractive index.""",
    exam=dict(
        weight="स्नेह कल्पना is one of the most repeated 10-mark long questions in Unit 7.",
        long=["Describe स्नेह कल्पना with general ratio, water by hardness of drug, सिद्धि लक्षण and the three पाक with uses."],
        short=["स्नेहपाक भेद", "स्नेहसिद्धि लक्षण", "आमपाक and दग्ध पाक"],
        viva=["Ratio of कल्क : स्नेह : द्रव?", "Which पाक for नस्य?", "What happens to foam in ghee at the end-point?"],
    ),
    mistakes=[
        "Saying foam appears in ghee — in ghee foam subsides; in oil it appears.",
        "Mixing up uses: खर is for अभ्यङ्ग, मृदु for नस्य.",
    ],
    q=[
        ("General ratio कल्क : स्नेह : द्रव", ["1:2:4", "1:4:16", "1:4:8", "1:8:16"], 1, "म. ९/१"),
        ("मृदु पाक is used for", ["अभ्यङ्ग", "नस्य", "पान", "बस्ति"], 1, "नस्यार्थं स्यान्मृदुः"),
        ("At the end-point, in ghee the foam", ["rises", "subsides", "turns red", "does not change"], 1, "फेनशान्तिश्च सर्पिषि"),
        ("Water for अत्यन्त कठिन drugs", ["4×", "8×", "16×", "32×"], 2, "म. ९/३"),
    ],
))

# ---------------------------------------------------------------- 10 sandhana
NOTES.append(dict(
    n=10, slug="sandhana-kalpana", samhita="sarangadhara.madhyama.10",
    title="सन्धान कल्पना (fermented preparations: आसव, अरिष्ट)",
    unit="Paper I · Unit 7 — कल्पना निर्माण II · 10 marks",
    glance="""
सन्धान (fermentation): drugs kept for a long time in liquid until they ferment.
आसव is made from raw drugs and water; अरिष्ट from a क्वाथ. Dose of both: १ पल.
When quantities are not stated: १ द्रोण liquid, १ तुला गुड, honey half of गुड, प्रक्षेप one-tenth.
The chapter also defines सीधु, सुरा, वारुणी, शुक्त, चुक्र, काञ्जिक and related fermented liquids.""",
    objectives=[
        "Define सन्धान and distinguish आसव from अरिष्ट.",
        "State the अनुक्तमान (default) quantities for अरिष्ट.",
        "Describe the general method and सिद्धि लक्षण (textbook).",
        "Define शुक्त, चुक्र, काञ्जिक, सुरा and वारुणी.",
    ],
    terms=[
        ("सन्धान", "fermentation / fermented preparation", "म. १०"),
        ("आसव", "fermented preparation from raw drugs", "म. १०/२"),
        ("अरिष्ट", "fermented preparation from a decoction", "म. १०/२"),
        ("प्रक्षेप", "powders added for flavour and fermentation", "अरिष्ट"),
        ("धातकी पुष्प", "flowers used as a fermentation starter", "आसव-अरिष्ट"),
        ("सन्धान पात्र", "fermentation vessel", "general method"),
        ("शुक्त / चुक्र", "sour fermented liquids (vinegar-like)", "म. १०/७–८"),
    ],
    core=f"""
### 4.1 Definition

{shloka("madhyama", 10, 1, anuvad="द्रवों में लम्बे समय तक रखा गया जो द्रव्य सन्धित [किण्वित] होता है, वह आसव-अरिष्ट भेदों से औषध-योग्य कहा जाता है।")}

### 4.2 आसव and अरिष्ट

{shloka("madhyama", 10, 2, strip={2: "आसवारिष्टयोर्भेदः"}, anuvad="जो मद्य अपक्व [बिना उबाले] औषध और जल से सिद्ध हो वह आसव है; अरिष्ट क्वाथ से सिद्ध होता है; दोनों की मात्रा एक पल है।")}

### 4.3 Default quantities

{shloka("madhyama", 10, 3, strip={3: "अनुक्तमानारिष्टेषु जलादिमानव्यवस्था"}, anuvad="जिन अरिष्टों में मान नहीं कहा गया, उनमें एक द्रोण द्रव में एक तुला गुड़, गुड़ का आधा मधु और गुड़ का दशमांश प्रक्षेप डालें।")}

{box("mem", "**आसव = कच्चा, अरिष्ट = काढ़ा**. Defaults: द्रव १ द्रोण · गुड १ तुला · मधु ½ गुड · प्रक्षेप ¹⁄₁₀ गुड.")}

### 4.4 General method (textbook)

Prepare क्वाथ (अरिष्ट) or take raw drug with water (आसव) → dissolve गुड/शर्करा → add प्रक्षेप and धातकी पुष्प → fill a clean vessel smeared with घृत, fumigated (धूपन) → seal (सन्धि-बन्धन) → keep in a still, warm place (often a month) → सिद्धि लक्षण: fermentation noise stops, a lit match does not go out near the mouth, the drug settles, characteristic smell and taste → filter, store.

{box("key", "शार्ङ्गधर also defines सुरा (from cooked grains), सीधु (from sweet liquids, cooked or raw), वारुणी (from palm/date juice), शुक्त (sour, with roots/fruits, salt and oil) and चुक्र (sour-turned wine or sweet liquid) — म. १०/४–८.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> अरिष्ट: द्रव्य → क्वाथ → + गुड + प्रक्षेप + धातकी → सन्धान पात्र (sealed) → ~1 month → छानना
> आसव: द्रव्य (कच्चा) + जल → + गुड + प्रक्षेप + धातकी → सन्धान पात्र → ~1 month → छानना""",
    clinical="""
आसव and अरिष्ट are self-fermented liquids: yeast in धातकी flowers and the environment turns sugar into alcohol, which then extracts and preserves the drug. The self-generated alcohol content is a regulated quality parameter, and these products keep longest of all dosage forms. Fermentation in unclean vessels risks contamination and souring (चुक्र).""",
    exam=dict(
        weight="आसव–अरिष्ट difference and general method are asked every year in Unit 7; दशमूलारिष्ट and कुमार्यासव come under Paper II formulations.",
        long=["Describe सन्धान कल्पना: definition, difference between आसव and अरिष्ट, general method, सिद्धि लक्षण and advantages."],
        short=["Difference between आसव and अरिष्ट", "Role of धातकी पुष्प", "शुक्त and चुक्र"],
        viva=["Dose of अरिष्ट?", "Default गुड in an अरिष्ट?", "What is सुरा made from?"],
    ),
    mistakes=[
        "Reversing आसव and अरिष्ट — अरिष्ट uses a decoction (क्वाथसाध्य).",
        "Writing honey equal to गुड — it is half.",
    ],
    q=[
        ("अरिष्ट is prepared from", ["raw drug + water", "क्वाथ", "स्वरस only", "milk"], 1, "अरिष्टः क्वाथसाध्यः"),
        ("Dose of आसव / अरिष्ट", ["१ कर्ष", "१ पल", "२ पल", "½ पल"], 1, "मानं पलोन्मितम्"),
        ("Default प्रक्षेप in an अरिष्ट", ["¼ of गुड", "½ of गुड", "¹⁄₁₀ of गुड", "equal to गुड"], 2, "दशमांशिकम्"),
        ("Common fermentation starter", ["धातकी पुष्प", "हिङ्गु", "सैन्धव", "गुग्गुलु"], 0, "textbook"),
    ],
))

# ---------------------------------------------------------------- 11 rasa paribhasha + parada
NOTES.append(dict(
    n=11, slug="rasa-paribhasha-parada", samhita="sarangadhara.madhyama.12",
    title="रस परिभाषा and पारद संस्कार (mercury: terms and purification)",
    unit="Paper I · Unit 8 — रस द्रव्य परिचय I · 10 marks",
    glance="""
In रसशास्त्र (Ayurvedic iatrochemistry), रस primarily means पारद (mercury); synonyms रसेन्द्र, सूत, हरज, सूतक, मिश्रक.
Mercury is credited with both देह सिद्धि (therapeutic) and लोह सिद्धि (metal transformation) when properly processed.
Raw पारद carries दोष (impurities and toxicity), so it is used only after शोधन (purification) and संस्कार (processing).
शार्ङ्गधर gives a शोधन sequence (दोला-स्वेदन, मर्दन, ऊर्ध्वपातन); later texts expand this into the अष्टसंस्कार (eight processes).""",
    objectives=[
        "Define रस and list the synonyms of पारद.",
        "Outline the अष्टसंस्कार of पारद (later रस texts) and शार्ङ्गधर's शोधन steps.",
        "Describe गन्धक शोधन and हिङ्गुल शोधन from शार्ङ्गधर.",
        "Explain the safety and regulatory status of mercurial preparations.",
    ],
    terms=[
        ("रस / पारद", "mercury", "म. १२"),
        ("शोधन", "purification / detoxification", "all रस द्रव्य"),
        ("संस्कार", "processing that changes properties", "पारद"),
        ("दोलायन्त्र", "swinging-pouch apparatus for boiling in a liquid", "पारद शोधन"),
        ("स्वेदन", "boiling/steaming the drug in a liquid", "first संस्कार"),
        ("मर्दन", "trituration", "second संस्कार"),
        ("ऊर्ध्वपातन", "upward sublimation/distillation", "पारद शोधन"),
        ("कज्जली", "black sulphide of mercury (पारद + गन्धक triturated)", "रस योग"),
        ("गन्धक", "sulphur", "म. १२/१३–१४"),
        ("हिङ्गुल", "cinnabar (mercuric sulphide ore)", "म. १२/१६–१७"),
    ],
    core=f"""
### 4.1 पारद — praise and synonyms

{shloka("madhyama", 12, 1, anuvad="पारद सब रोगों को जीतने वाला और पुष्टिकारक कहा गया है; ज्ञानी द्वारा सिद्ध किया गया यह देह और लोह — दोनों की सिद्धि करता है।")}

{shloka("madhyama", 12, 2, strip={2: "रसनामानि"}, anuvad="रसेन्द्र, पारद, सूत, हरज, सूतक, रस और मिश्रक — रस-कर्म में ये [पारद के] नाम जानने चाहिए।")}

### 4.2 शोधन in शार्ङ्गधर (outline)

{shloka("madhyama", 12, 4, strip={4: "पारदशोधनविधिः"}, anuvad="राई और लहसुन [के कल्क] की मूषा में पारद रखकर वस्त्र में बाँधें और दोलायन्त्र में काञ्जी से तीन दिन स्वेदन करें।")}

Then: मर्दन for a day each with कुमारी, चित्रक क्वाथ, काकमाची and त्रिफला क्वाथ → wash with काञ्जी → मर्दन with half its weight of सैन्धव and निम्बुक रस → मर्दन with राजी, रसोन, नवसादर → ऊर्ध्वपातन in a two-pot सम्पुट for three प्रहर (म. १२/५–११).

{shloka("madhyama", 12, 12, anuvad="इस प्रकार [ऊर्ध्वपातन से] दोषरहित पारद ऊपर उड़ाकर प्राप्त करें; ऊपर की हाँडी में चिपका पारद उत्तम होता है।")}

### 4.3 अष्टसंस्कार (later रस texts, outline)

| # | संस्कार | Aim (simplified) |
|---|---|---|
| 1 | स्वेदन | loosen impurities by boiling in liquids |
| 2 | मर्दन | remove external impurities by trituration |
| 3 | मूर्च्छन | make it lose its form, remove नैसर्गिक दोष |
| 4 | उत्थापन | recover mercury after मूर्च्छन |
| 5 | पातन | sublimation/distillation (ऊर्ध्व, अधः, तिर्यक्) |
| 6 | रोधन / बोधन | restore potency |
| 7 | नियमन | control its mobility |
| 8 | दीपन | increase its "appetite" for metals (ग्रासार्थी) |

{box("key", "The first eight संस्कार are needed for therapeutic (देह) use; the remaining संस्कार (to १८) belong to metal transformation (लोहवेध). Verse source for the eight: रसरत्नसमुच्चय / रसतरङ्गिणी — not yet in this app, so no shloka is quoted here.")}

### 4.4 गन्धक शोधन

{shloka("madhyama", 12, [13, 14], strip={13: "गन्धकशोधनविधिः"}, anuvad="लोहे के पात्र में घृत डालकर अग्नि पर तपाएँ; तपे घृत में उसके बराबर गन्धक-चूर्ण डालें। गन्धक को पिघला हुआ जानकर दूध में डाल दें; इस प्रकार गन्धक की शुद्धि होती है, फिर उसे सब कार्यों में प्रयोग करें।")}

हिङ्गुल शोधन: भावना seven times with sheep's milk and अम्ल वर्ग; mercury can be extracted from हिङ्गुल by ऊर्ध्वपातन after grinding with निम्बू रस (म. १२/१६–१७).
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> अशुद्ध पारद → दोला-स्वेदन (काञ्जी, ३ दिन) → मर्दन (कुमारी · चित्रक · काकमाची · त्रिफला) → काञ्जी से प्रक्षालन → मर्दन (सैन्धव + निम्बू) → मर्दन (राजी · रसोन · नवसादर) → ऊर्ध्वपातन → **शुद्ध पारद**""",
    clinical="""
Elemental mercury and its salts are toxic to the kidney and nervous system. Classical mercurials (कज्जली-based रस योग, रससिन्दूर) are converted mostly to mercuric sulphide, which is far less absorbed, but safety still depends on correct processing and dose. Products containing mercury are sold with a label to be taken under medical supervision (Schedule E(1) in the Drugs Rules), and heavy-metal limits apply to most other Ayurvedic products. Never handle mercury without fume control.""",
    exam=dict(
        weight="Unit 8 carries 10 marks; पारद synonyms, अष्टसंस्कार and गन्धक शोधन are regular questions.",
        long=["Describe the अष्टसंस्कार of पारद with the aim of each.", "Describe पारद शोधन according to शार्ङ्गधर."],
        short=["गन्धक शोधन", "दोलायन्त्र", "ऊर्ध्वपातन", "Synonyms of पारद"],
        viva=["What does रस mean in रसशास्त्र?", "First संस्कार of पारद?", "In what liquid is गन्धक poured during शोधन?"],
    ),
    mistakes=[
        "Writing that गन्धक is poured into water — in शार्ङ्गधर it is poured into milk after melting in ghee.",
        "Listing the अष्टसंस्कार as a शार्ङ्गधर verse — the eight are from later रस texts.",
    ],
    q=[
        ("Which is a synonym of पारद?", ["सूत", "ताल", "दरद", "शिला"], 0, "म. १२/२"),
        ("गन्धक is melted in", ["oil", "ghee", "water", "milk"], 1, "घृत में तपाकर, then poured into milk"),
        ("First of the अष्टसंस्कार", ["मर्दन", "स्वेदन", "पातन", "दीपन"], 1, "later रस texts"),
        ("Apparatus for boiling पारद in काञ्जी", ["दोलायन्त्र", "खल्व", "मूषा", "पुट"], 0, "म. १२/४"),
    ],
))

# ---------------------------------------------------------------- 12 shodhana marana bhasma pariksha
NOTES.append(dict(
    n=12, slug="dhatu-shodhana-marana-bhasma-pariksha", samhita="sarangadhara.madhyama.11",
    title="धातु शोधन, मारण and भस्म परीक्षा (purification, incineration and tests of भस्म)",
    unit="Paper II · Unit 3 — एकल द्रव्य (भस्म, शुद्ध, पिष्टी) · 15 marks",
    glance="""
शोधन (purification) removes impurities and toxicity; मारण (incineration) turns a purified metal into भस्म (fine calcined ash).
शार्ङ्गधर names seven धातु: स्वर्ण, तार, आर, ताम्र, नाग, वङ्ग, तीक्ष्ण.
सामान्य शोधन: heat the thin sheets red-hot and quench three times each in तैल, तक्र, काञ्जी, गोमूत्र and कुलत्थ क्वाथ.
मारण uses repeated पुट (heating cycles) until the भस्म is निरुत्थ (does not revert to metal); भस्म परीक्षा checks this.""",
    objectives=[
        "List the सप्त धातु of शार्ङ्गधर and describe सामान्य शोधन.",
        "Describe विशेष शोधन of नाग and वङ्ग.",
        "Explain मारण with पुट and the meaning of निरुत्थ भस्म.",
        "Describe the भस्म परीक्षा (classical tests).",
    ],
    terms=[
        ("धातु", "metal", "म. ११/१"),
        ("शोधन", "purification", "म. ११/२–४"),
        ("निर्वाप / निषेचन", "quenching a red-hot metal in a liquid", "सामान्य शोधन"),
        ("ढालन", "pouring a molten metal into a liquid", "नाग, वङ्ग"),
        ("मारण", "incineration into भस्म", "म. ११"),
        ("पुट", "one heating cycle in a measured fire", "मारण"),
        ("वनोपल / गोमयोपल", "dried cow-dung cakes used as fuel", "पुट"),
        ("शराव सम्पुट", "two earthen saucers sealed together", "मारण"),
        ("निरुत्थ", "not reverting to metal", "भस्म परीक्षा"),
        ("अपुनर्भव", "not regenerating with मित्रपञ्चक", "भस्म परीक्षा"),
        ("रेखापूर्ण", "fills the lines of the fingers", "भस्म परीक्षा"),
        ("वारितर", "floats on water", "भस्म परीक्षा"),
    ],
    core=f"""
### 4.1 सप्त धातु

{shloka("madhyama", 11, 1, anuvad="स्वर्ण, तार [चाँदी], आर [पीतल], ताम्र, नाग [सीसा], वङ्ग [राँगा] और तीक्ष्ण [लौह] — ये सात धातुएँ जाननी चाहिए; बुद्धिमान इनका शोधन करे।")}

### 4.2 सामान्य शोधन

{shloka("madhyama", 11, [2, 3], anuvad="स्वर्ण, तार, आर, ताम्र और लौह के पत्रों को अग्नि में तपाएँ, और तपे-तपे पत्रों को तैल, तक्र और काञ्जी में, तथा गोमूत्र और कुलत्थ के कषाय में — प्रत्येक में तीन-तीन बार बुझाएँ; इस प्रकार स्वर्ण आदि लोहों की शुद्धि होती है।")}

### 4.3 नाग and वङ्ग

{shloka("madhyama", 11, 4, anuvad="नाग और वङ्ग को तपाकर पिघलाएँ और [उन्हीं द्रवों में] तीन-तीन बार ढालें; तथा रवि [अर्क] दुग्ध में भी तीन बार — इससे शुद्धि होती है।")}

{box("mem", "सामान्य शोधन liquids: **तैल · तक्र · काञ्जी · गोमूत्र · कुलत्थ** — ×3 each. नाग-वङ्ग: melt and pour, + अर्कदुग्ध ×3.")}

### 4.4 मारण and निरुत्थ भस्म

{shloka("madhyama", 11, 6, anuvad="फिर उस गोले को शराव के दृढ़ सम्पुट में बन्द करें; तीस वनोपलों से पुट दें — इस प्रकार चौदह पुट दें; बार-बार गन्धक मिलाते रहें — तब निरुत्थ भस्म बनती है।")}

### 4.5 भस्म परीक्षा (textbook; verses from later रस texts not yet in this app)

| Test | What is checked |
|---|---|
| रेखापूर्णता | rubbed between fingers, the भस्म fills the finger lines (fineness) |
| वारितर | sprinkled on still water, it floats (lightness, fineness) |
| उत्तम (वारितर) | a grain placed on the floating layer still floats |
| निश्चन्द्र | no metallic lustre (especially अभ्रक) |
| निरुत्थ | heated with silver, it does not revert to metal (silver weight unchanged) |
| अपुनर्भव | heated with मित्रपञ्चक (गुड, गुञ्जा, मधु, घृत, टङ्कण) it does not regenerate metal |
| वर्ण | expected colour for that भस्म |
| निःस्वाद / अम्ल परीक्षा | no metallic taste; no reaction with sour curd/lemon |

{box("key", "शार्ङ्गधर uses the word **निरुत्थ** repeatedly in म. ११ — the classical end-point of मारण. The other tests come from रसरत्नसमुच्चय and रसतरङ्गिणी.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> धातु पत्र → तपाना → निर्वाप (तैल → तक्र → काञ्जी → गोमूत्र → कुलत्थ, ×3) → **शुद्ध धातु**
> → मर्दन (+ पारद/गन्धक/वनस्पति रस) → गोला → शराव सम्पुट → पुट (×n) → **निरुत्थ भस्म** → भस्म परीक्षा""",
    clinical="""
Modern studies describe well-made भस्म as mostly metal oxides or sulphides with very small particle size, which may explain the classical emphasis on fineness (रेखापूर्ण, वारितर). Analytical checks used today: XRD, SEM/particle size, elemental analysis (ICP), and heavy-metal limits. Improperly made भस्म can contain free metal and is toxic — which is exactly what the निरुत्थ and अपुनर्भव tests try to rule out.""",
    exam=dict(
        weight="Paper II Unit 3 (भस्म, शुद्ध, पिष्टी) carries 15 marks; भस्म परीक्षा and सामान्य शोधन are near-certain questions.",
        long=["Describe सामान्य and विशेष शोधन of धातु with मारण and भस्म परीक्षा."],
        short=["भस्म परीक्षा", "निरुत्थ and अपुनर्भव", "सामान्य शोधन", "पुट"],
        viva=["Name the five liquids of सामान्य शोधन.", "What is मित्रपञ्चक?", "What is वारितर?", "How many धातु does शार्ङ्गधर list?"],
    ),
    mistakes=[
        "Including गोदुग्ध among the five सामान्य शोधन liquids — they are तैल, तक्र, काञ्जी, गोमूत्र, कुलत्थ क्वाथ.",
        "Confusing निरुत्थ (no revival with silver) and अपुनर्भव (no revival with मित्रपञ्चक).",
    ],
    q=[
        ("Which is NOT a सामान्य शोधन liquid?", ["तक्र", "काञ्जी", "गोमूत्र", "गोदुग्ध"], 3, "म. ११/२–३"),
        ("शार्ङ्गधर's count of धातु", ["5", "7", "8", "9"], 1, "धातवः सप्त"),
        ("भस्म floating on water is", ["रेखापूर्ण", "वारितर", "निश्चन्द्र", "अपुनर्भव"], 1, "textbook"),
        ("Test with silver for revival", ["निरुत्थ", "निश्चन्द्र", "वारितर", "अम्ल"], 0, "textbook"),
    ],
))


# ---------------------------------------------------------------- MCQ sets
def balanced(qs, cid):
    """Place each correct option at a planned position (0-3 rotation shuffled per block)."""
    import random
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
    ("पञ्चविध कषाय कल्पना में सबसे लघु कौन है?", "फाण्ट", ["स्वरस", "कल्क", "क्वाथ"], "लघवः स्युर्यथोत्तरम् — शा. सं. म. ख. १/१।", "sarangadhara.madhyama.01.1"),
    ("शार्ङ्गधर के अनुसार ताज़े स्वरस की मात्रा", "अर्ध पल", ["एक पल", "दो पल", "एक कर्ष"], "स्वरसस्य गुरुत्वाच्च पलमर्धं प्रयोजयेत् — म. ख. १/५।", "sarangadhara.madhyama.01.5"),
    ("पुटपाक की सिद्धि का लक्षण", "लेप का अङ्गारवर्ण होना", ["लेप का फटना", "धुआँ निकलना", "लेप का श्वेत होना"], "लेपस्याङ्गारवर्णता — म. ख. १/२२।", "sarangadhara.madhyama.01.22"),
    ("कल्क का पर्याय", "आवाप", ["निर्यूह", "क्षोद", "शृत"], "प्रक्षेपावापकल्काः — म. ख. ५/१।", "sarangadhara.madhyama.05.1"),
    ("कल्क में गुड़ की मात्रा", "समान", ["दुगुनी", "चार गुनी", "आधी"], "सिता गुडं समं दद्यात् — म. ख. ५/२।", "sarangadhara.madhyama.05.2"),
    ("क्वाथ बनाने में जल की मात्रा (शार्ङ्गधर)", "सोलह गुना", ["चार गुना", "आठ गुना", "छह गुना"], "पानीयं षोडशगुणं … अष्टमांशावशेषितम् — म. ख. २/१।", "note.rb.04-kwatha-kalpana"),
    ("कफज रोग में क्वाथ में मधु की मात्रा", "चतुर्थांश", ["अष्टमांश", "षोडशांश", "समान"], "मधु सिता के विपरीत — कफ में सबसे अधिक (¼)।", "note.rb.04-kwatha-kalpana"),
    ("हिम बनाने में जल", "छह पल (१ : ६)", ["चार पल (१ : ४)", "आठ पल (१ : ८)", "सोलह पल (१ : १६)"], "षड्भिर्नीरपलैः प्लुतम् — म. ख. ४/१।", "sarangadhara.madhyama.04.1"),
    ("शार्ङ्गधर के अनुसार मन्थ किसका भेद है?", "फाण्ट", ["हिम", "क्वाथ", "कल्क"], "मन्थोऽपि फाण्टभेदः स्यात् — म. ख. ३/९।", "sarangadhara.madhyama.03.9"),
    ("चूर्ण में शर्करा की मात्रा", "दुगुनी", ["समान", "चार गुनी", "आधी"], "चूर्णे गुडः समो देयः शर्कराद्विगुणा — म. ख. ६/२।", "note.rb.06-churna-kalpana"),
]
SET2 = [
    ("वटी में सिता की मात्रा", "चार गुनी", ["समान", "दुगुनी", "आधी"], "सिता चतुर्गुणा देया वटीषु — म. ख. ७/४।", "note.rb.07-vati-gutika-kalpana"),
    ("अवलेह का पर्याय", "रसक्रिया", ["निर्यूह", "आवाप", "क्षोद"], "सा रसक्रिया, सोऽवलेहश्च लेहः — म. ख. ८/१।", "sarangadhara.madhyama.08.1"),
    ("ठीक पका अवलेह जल में", "डूब जाता है", ["तैरता है", "घुल जाता है", "फेन देता है"], "अवलेहोऽप्सु मज्जति — म. ख. ८/३।", "sarangadhara.madhyama.08.3"),
    ("स्नेह कल्पना में कल्क : स्नेह : द्रव", "१ : ४ : १६", ["१ : २ : ४", "१ : ४ : ८", "१ : ८ : १६"], "कल्काच्चतुर्गुणं स्नेह, स्नेह से चतुर्गुण द्रव — म. ख. ९/१।", "note.rb.09-sneha-kalpana"),
    ("नस्य के लिए स्नेहपाक", "मृदु पाक", ["मध्य पाक", "खर पाक", "दग्ध पाक"], "नस्यार्थं स्यान्मृदुः पाकः — म. ख. ९/१८।", "note.rb.09-sneha-kalpana"),
    ("अरिष्ट किससे सिद्ध होता है?", "क्वाथ से", ["कच्चे द्रव्य और जल से", "केवल स्वरस से", "दूध से"], "अरिष्टः क्वाथसाध्यः — म. ख. १०/२।", "note.rb.10-sandhana-kalpana"),
    ("अनुक्तमान अरिष्ट में मधु", "गुड़ का आधा", ["गुड़ के समान", "गुड़ का दशमांश", "गुड़ का दुगुना"], "क्षौद्रं क्षिपेद् गुडादर्द्धम् — म. ख. १०/३।", "note.rb.10-sandhana-kalpana"),
    ("पारद का पर्याय", "सूत", ["ताल", "शिला", "दरद"], "रसेन्द्रः पारदः सूतो हरजः… — म. ख. १२/२।", "note.rb.11-rasa-paribhasha-parada"),
    ("सामान्य धातु शोधन का द्रव नहीं है", "गोदुग्ध", ["तक्र", "काञ्जी", "कुलत्थ क्वाथ"], "तैल, तक्र, काञ्जी, गोमूत्र, कुलत्थ कषाय — म. ख. ११/२–३।", "note.rb.12-dhatu-shodhana-marana-bhasma-pariksha"),
    ("जल पर तैरने वाली भस्म का परीक्षण", "वारितर", ["रेखापूर्ण", "निरुत्थ", "अपुनर्भव"], "वारितर — भस्म की सूक्ष्मता और लघुता की परीक्षा।", "note.rb.12-dhatu-shodhana-marana-bhasma-pariksha"),
]
SETS = [
    ("rb.bhaishajya-kalpana.set-1", "भैषज्य कल्पना — अभ्यास सेट 1: पञ्चविध कषाय, कल्क, चूर्ण (AaptaKosha editorial)", SET1),
    ("rb.bhaishajya-kalpana.set-2", "भैषज्य कल्पना — अभ्यास सेट 2: वटी, अवलेह, स्नेह, सन्धान, रस (AaptaKosha editorial)", SET2),
]

LINKS = {  # curriculum node -> content ids
    "y2-rb1-2": ["note.rb.01-mana-paribhasha"],
    "y2-rb1-6": ["note.rb.02-panchavidha-kashaya-swarasa", "note.rb.03-kalka-kalpana", "note.rb.04-kwatha-kalpana",
                 "note.rb.05-hima-phanta-mantha", "note.rb.06-churna-kalpana", "rb.bhaishajya-kalpana.set-1"],
    "y2-rb1-7": ["note.rb.07-vati-gutika-kalpana", "note.rb.08-avaleha-kalpana", "note.rb.09-sneha-kalpana",
                 "note.rb.10-sandhana-kalpana", "rb.bhaishajya-kalpana.set-2"],
    "y2-rb1-8": ["note.rb.11-rasa-paribhasha-parada", "note.rb.12-dhatu-shodhana-marana-bhasma-pariksha"],
    "y2-rb2-3": ["note.rb.12-dhatu-shodhana-marana-bhasma-pariksha"],
}


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec["n"], spec["slug"], spec["title"], spec["unit"], spec["glance"], spec["objectives"],
                       spec["terms"], spec["core"], spec["infographic"], spec["clinical"], spec["exam"],
                       spec["mistakes"], spec["q"])
        set_id = SETS[0][0] if spec["n"] <= 6 else SETS[1][0]
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-RB",
               "title": f"Bhaishajya Kalpana — {spec['title']}", "body_md": md,
               "related": {"samhita": spec["samhita"], "assessment": set_id}}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": doc["title"],
                 "subject_ids": ["AyUG-RB"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = doc["title"]

    for cid, title, qs in SETS:
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-RB", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-RB"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-RB"], "question_count": len(qs), "order": order}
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
        if s["subject_id"] == "AyUG-RB":
            walk(s["nodes"])
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets")


main()
