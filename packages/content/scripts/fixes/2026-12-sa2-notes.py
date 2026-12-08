#!/usr/bin/env python3
"""AyUG-SA2 (Samhita Adhyayan-2) Paper I: chapter study notes for चरक सूत्रस्थान १३–३० + 2 MCQ sets.

One study note per chapter (note.sa2.suNN-*), linked from the y2 AyUG-SA2 curriculum units
y2-sa2-1 … y2-sa2-18 (Cha.Su.13 … Cha.Su.30). Full samhita verse files for these chapters are a
later batch; these notes quote only key shlokas.

Follows docs/CONTENT_RULES.md: English explanations, Sanskrit terms in Devanagari with the meaning
in brackets on first use, Hindi अनुवाद for every shloka, 🩺 modern-correlation boxes kept apart.

Shloka sources — every SHLOKA box is taken from (or asserted verbatim against, spacing aside) a
saved witness; verse numbers are those of carakasamhitaonline.com:
  * चरक सूत्र १३–३० — carakasamhitaonline.com chapter pages (wikitext, Sanskrit lines only):
    scripts/fixes/sources/charaka.sutra.NN.carakasamhitaonline.json
  * चरक सूत्र २७ — the carakasamhitaonline text runs words together; the quoted lines were given word
    spacing by AaptaKosha (spacing only — the letters are asserted identical to that witness). Sanskrit
    Wikisource rev 398649 (sources/charaka.sutra.27.sa-wikisource.json) was used to cross-check the
    verses it carries (its Su 27 stops at the हरित वर्ग).
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-sa2-notes.py
"""
import json, os, random, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
UNDIG = str.maketrans("०१२३४५६७८९", "0123456789")


def _norm(t):
    return re.sub(r"[\s|।॥:\-–0-9०-९!()\[\]'‘’\"]|ऽ", "", t)


WIT = {}
for ch in range(13, 31):
    WIT[ch] = json.load(open(os.path.join(SRC, f"charaka.sutra.{ch}.carakasamhitaonline.json"), encoding="utf8"))
NORM = {ch: _norm(" ".join(w["lines"])) for ch, w in WIT.items()}

# spacing for Su 27 from Wikisource: map each normalised letter back to its place in the spaced text
_WS27 = " ".join(v["sanskrit"] for v in json.load(open(os.path.join(SRC, "charaka.sutra.27.sa-wikisource.json"), encoding="utf8"))["verses"])
_WS27_IDX = [i for i, c in enumerate(_WS27) if _norm(c)]
_WS27_N = "".join(_WS27[i] for i in _WS27_IDX)


def _verse(ch, label):
    lab = str(label).translate(DIGITS)
    for v in WIT[ch]["verses"]:
        if v["label"] == lab and not v["sanskrit"].lstrip().startswith("("):
            return v["sanskrit"]
    raise KeyError((ch, label))


def _clean(t):
    t = re.sub(r"\[[०-९0-9]+\]", "", t)
    t = re.sub(r"\|?\|\s*[०-९0-9\-–]+\s*\|\|?", "|", t)
    t = re.sub(r"॥\s*[०-९0-9\-–]+\s*॥", "|", t)
    return [re.sub(r"\s+", " ", x).strip(" -") for x in re.split(r"[|।॥]", t) if x.strip()]


def _spaced27(n):
    i = _WS27_N.find(n)
    assert i >= 0, ("ws27", n[:40])
    return _WS27[_WS27_IDX[i]:_WS27_IDX[i + len(n) - 1] + 1]


def sh(ch, labels, anuvad, lines=None, part=False):
    """📜 SHLOKA box. labels '29' or '39-40'. Without `lines` the whole verse(s) are quoted from the
    witness; with `lines` each line is asserted to occur verbatim (spacing aside) in the witness."""
    a, _, b = str(labels).partition("-")
    nums = list(range(int(a), int(b or a) + 1))
    if lines is None:
        lines = []
        for n in nums:
            lines += _clean(_verse(ch, n))
        if ch == 27:
            lines = [_spaced27(_norm(l)) for l in lines]
    else:
        for l in lines:
            assert _norm(l) in NORM[ch], (ch, labels, l)
    ref = f"च. सू. {ch}/{labels}".replace("-", "–").translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {ref}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-SA2 — Samhita Adhyayan-2 · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता as given on carakasamhitaonline.com (whose verse numbers are used){extra}; the Hindi अनुवाद and everything else is AaptaKosha's own writing. For academic study only."""


def mcqs(items, seed=0):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        k = (i + seed) % 4  # rotate so the answer letter varies across notes
        opts = opts[k:] + opts[:k]
        ans = (ans - k) % 4
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


def note(s):
    ch = s["ch"]
    extra = "; word spacing of the चरक सूत्र २७ lines added by AaptaKosha, letters unchanged" if ch == 27 else ""
    md = [f"# Samhita Adhyayan-2, Note {ch - 12}: चरक सूत्रस्थान {str(ch).translate(DIGITS)} — {s['title']}", "",
          HEADER.format(unit=s["unit"], extra=extra), "",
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
           "**MCQs (with answers)**", "", mcqs(s["q"], ch), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    n_sh = "\n".join(md).count("📜 **SHLOKA**")
    assert 6 <= n_sh <= 12, (ch, n_sh)
    assert len(s["q"]) == 4, ch
    return f"note.sa2.su{ch}-{s['slug']}", "\n".join(md)


NOTES = []

# ------------------------------------------------------------ Su 13 स्नेहाध्याय
NOTES.append(dict(
    ch=13, slug="sneha-adhyaya", unit="Paper I · Topic 1 — Cha.Su.13 Sneha Adhyaya · term 1",
    title="स्नेहाध्याय (oleation therapy)",
    glance="""
स्नेह (unctuous substance; oleation) is the first पूर्वकर्म (preparatory procedure) before शोधन (purification), and this chapter answers अग्निवेश's 28-odd questions on it.
स्नेह has two योनि (sources): स्थावर (plant: तिल, एरण्ड …) and जङ्गम (animal: दधि, क्षीर, घृत, वसा, मज्जा).
सर्पि (ghee), तैल, वसा and मज्जा are the four best; ghee is the best of all because it takes on the qualities of whatever it is processed with.
The chapter gives the season and time for drinking स्नेह, 24 विचारणा (ways of giving it mixed with food), three मात्रा (doses), the signs of under-, proper and over-oleation, and the complications with their treatment.
Rule of sequence: स्नेह first, then स्वेद, then शोधन.""",
    objectives=[
        "Classify स्नेह by योनि and name the four उत्तम स्नेह.",
        "Explain why सर्पि is the best स्नेह and state the गुण of घृत and तैल.",
        "State the season, time of day and अनुपान for each स्नेह.",
        "Describe the 24 विचारणा and 64 प्रविचारणा, and the three मात्रा of स्नेह.",
        "List the signs of अस्निग्ध, सम्यक् स्निग्ध and अतिस्निग्ध, and the स्नेह व्यापद्.",
        "Name the स्नेह्य and अस्नेह्य persons.",
    ],
    terms=[
        ("स्नेह", "unctuous substance; oleation", "च. सू. १३/९"),
        ("स्नेहन", "the procedure of oleating the body", "च. सू. १३/९९"),
        ("योनि", "source", "च. सू. १३/९"),
        ("सर्पि / घृत", "ghee", "च. सू. १३/१३–१४"),
        ("वसा", "muscle fat", "च. सू. १३/१३"),
        ("मज्जा", "bone marrow", "च. सू. १३/१३"),
        ("संस्कार", "processing that adds qualities", "च. सू. १३/१३"),
        ("अच्छपेय", "स्नेह drunk alone, unmixed", "च. सू. १३/२६"),
        ("विचारणा", "giving स्नेह mixed with food or another medium", "च. सू. १३/२३–२५"),
        ("मात्रा", "dose", "च. सू. १३/२९"),
        ("सद्यःस्नेहन", "quick oleation recipes", "च. सू. १३/८२–९०"),
        ("कोष्ठ (मृदु / क्रूर)", "bowel nature (soft / hard)", "च. सू. १३/६५–६८"),
    ],
    core=f"""
### 4.1 Sources (योनि) and the best स्नेह

{sh(13, "9", "तब [अग्निवेश के] संशयों को काटने वाले पुनर्वसु ने उत्तर दिया — हे सौम्य, स्नेहों की योनि दो प्रकार की है: स्थावर और जङ्गम।", part=False)}

- **स्थावर** (plant) sources: तिल, प्रियाल, अभिषुक, बिभीतक, चित्रा, अभया, एरण्ड, मधूक, सर्षप, कुसुम्भ, बिल्व, आरुक, मूलक, अतसी, निकोचक, अक्षोड, करञ्ज, शिग्रु (च. सू. १३/१०–११).
- **जङ्गम** (animal) sources: fish, animals and birds; their दधि, क्षीर, घृत, मांस, वसा and मज्जा (च. सू. १३/११).
- Of all oils तिलतैल is the best; एरण्ड तैल is best for विरेचन (च. सू. १३/१२).

{sh(13, "13", "सर्पि, तैल, वसा और मज्जा — ये सब स्नेहों में उत्तम माने गए हैं; इनमें भी सर्पि उत्तम है, क्योंकि वह संस्कार का अनुवर्तन करता है [जिन द्रव्यों के साथ पकाया जाए उनके गुण ग्रहण कर लेता है]।")}

{sh(13, "14", "घृत पित्त और वात को हरता है, रस, शुक्र और ओज के लिए हितकर है, निर्वापण [दाह-शामक] है, मृदुता लाता है और स्वर तथा वर्ण को प्रसन्न करता है।")}

{box("key", "घृत = पित्त-वात हर, शीत, ओज-वर्धक, संस्कारानुवर्ती. तैल = वातघ्न, उष्ण, does not raise कफ, त्वच्य, योनि-विशोधन (च. सू. १३/१५). वसा suits wounds, fractures and exercise (१३/१६); मज्जा nourishes bone (१३/१७).")}

### 4.2 When to drink स्नेह (काल)

{sh(13, "18", "सर्पि शरद् ऋतु में पीना चाहिए, वसा और मज्जा माधव [वसन्त / वैशाख] में, तैल प्रावृट् में; जब न अधिक गर्मी हो न अधिक ठण्ड, तब मनुष्य स्नेह पिए।")}

- वात-पित्त प्रधान person: drink at night, in the hot season; कफ प्रधान: by day, in the cold season, when the sun is clear (च. सू. १३/१९).
- Wrong time gives problems: hot day + वात-पित्त → मूर्च्छा, तृष्णा, उन्माद, कामला; cold night + कफ → आनाह, अरुचि, शूल, पाण्डु (१३/२०–२१).
- अनुपान: warm water after घृत, यूष after तैल, मण्ड after वसा and मज्जा (१३/२२).

### 4.3 विचारणा and the three doses

{sh(13, "25", "गण्डूष, कर्णतैल [कान में तेल], नस्य, कर्णतर्पण और अक्षितर्पण — [ओदन से लेकर इन तक] ये चौबीस स्नेह की प्रविचारणा [देने के प्रकार] हैं।", part=True)}

- The 24 विचारणा (१३/२३–२५): ओदन, विलेपी, रस, मांस, पय, दधि, यवागू, सूप, शाक, यूष, काम्बलिक, खड, सक्तु, तिलपिष्ट, मद्य, लेह, भक्ष्य, अभ्यञ्ज, बस्ति, उत्तरबस्ति, गण्डूष, कर्णतैल, नस्य, कर्ण-अक्षि-तर्पण.
- अच्छपेय (स्नेह drunk alone) is **not** a विचारणा — it is the main way (१३/२६).
- With the six रस, 63 combinations + अच्छपेय = **64 प्रविचारणा** (१३/२७–२८).

{sh(13, "29", "जो [स्नेह-मात्रा] पूरा दिन-रात, पूरा दिन, या आधा दिन लेकर पचती है — वह [क्रमशः] प्रधान [उत्तम], मध्यमा और ह्रस्वा स्नेह-मात्रा है, जो [उसके] जरण [पचने के समय] के अनुसार है।")}

| मात्रा | Digests in | For whom (१३/३१–४०) |
|---|---|---|
| उत्तम (प्रधान) | 24 hours | strong digestion, used to स्नेह, गुल्म, सर्पदंश, विसर्प, उन्माद, मूत्रकृच्छ्र |
| मध्यमा | 12 hours (one day) | अरुष्क, पिडका, कण्डू, कुष्ठ, प्रमेह, वातरक्त; moderate eaters, मृदु कोष्ठ — best for शोधन |
| ह्रस्वा | 6 hours (half day) | old, children, delicate, chronic ज्वर/अतिसार/कास — safe, बृंहण, वृष्य, can be used long |

### 4.4 Assessment of oleation

{sh(13, "57", "मल गाँठदार और रूखा होना, वायु का ठीक से न चलना, पाचन-शक्ति का मन्द होना, शरीर में खरत्व और रूक्षता — ये अस्निग्ध [ठीक से स्नेहन न होने] के लक्षण हैं।")}

{sh(13, "58", "वात का अनुलोमन, अग्नि का दीप्त होना, मल का स्निग्ध और असंहत [न बँधा] होना, अंगों में मृदुता और स्निग्धता — ये ठीक से स्निग्ध हुए व्यक्ति में उत्पन्न होते हैं।")}

{sh(13, "59", "पाण्डुता, गौरव, जड़ता, मल का अपक्व रहना, तन्द्रा, अरुचि और उत्क्लेश [मिचली] — ये अतिस्निग्ध के लक्षण हैं।")}

- Oleation days: मृदु कोष्ठ gets स्निग्ध in 3 days, क्रूर कोष्ठ in 7 days (१३/६५).
- Not to be oleated: those to be dried (रूक्षण) — excess कफ-मेद, मन्दाग्नि, तृष्णा, मूर्च्छा, गर्भिणी, तालुशोष, अन्नद्वेष, छर्दि, उदर, आम, गर, दुर्बल, नस्य/बस्ति in progress (१३/५३–५६).
- स्नेह व्यापद् (complications of wrong use): तन्द्रा, उत्क्लेश, आनाह, ज्वर, स्तम्भ, कुष्ठ, कण्डू, पाण्डु, शोथ, अर्श, अरुचि … treated by उल्लेखन (vomiting), स्वेद, waiting, रूक्ष diet, तक्र-अरिष्ट, त्रिफला (१३/७५–७८).
- सद्यःस्नेहन (quick oleation) recipes for those who dislike स्नेह, the old, delicate and alcoholics — e.g. पाञ्चप्रसृतिकी पेया (१३/८२–९०); लवण-युक्त स्नेह oleates fast because it is अभिष्यन्दि, सूक्ष्म and उष्ण (१३/९८).

### 4.5 The order of procedures

{sh(13, "99", "पहले स्नेह का प्रयोग करे, उसके बाद स्वेद; स्नेह और स्वेद से तैयार किए गए [रोगी] का फिर दूसरा [कर्म — संशोधन] करे।")}

{box("mem", "**स्नेह → स्वेद → शोधन** — like softening dry wood before bending it (च. सू. १४/५).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> स्नेह योनि → स्थावर (तिल, एरण्ड …) | जङ्गम (घृत, वसा, मज्जा …)
> उत्तम चतुष्क: सर्पि > तैल > वसा > मज्जा (सर्पि best — संस्कारानुवर्तन)
> मात्रा: उत्तम (24 h) · मध्यमा (12 h) · ह्रस्वा (6 h)
> प्रविचारणा: 24 विचारणा · 63 रस-योग + अच्छपेय = 64
> लक्षण: अस्निग्ध → सम्यक् स्निग्ध → अतिस्निग्ध""",
    clinical="""
स्नेहपान before शोधन loads the tissues with lipid and softens the bowel; modern work on ghee and lipid loading is limited, so these are teaching correlations, not proven mechanisms.
- **सम्यक् स्निग्ध लक्षण** (oily, unformed stool, flatus passing, good appetite) is a bedside end-point — the same signs a physician checks before Virechana in Panchakarma units today.
- **Over-oleation** signs (nausea, heaviness, anorexia, indigestion) match fat intolerance; patients with uncontrolled diabetes, obesity, gallstone disease or fatty liver need caution — the classical अस्नेह्य list (कफ-मेद excess, मन्दाग्नि) points the same way.
- Lipid profile and liver function are often checked before high-dose स्नेहपान in practice.""",
    exam=dict(
        weight="Sneha is one of the most asked Paper I topics: 10-mark long questions on स्नेह योनि, मात्रा and लक्षण; MCQs on उत्तम स्नेह, अनुपान and the number of विचारणा.",
        long=["Describe स्नेह — योनि, उत्तम स्नेह, मात्रा, काल, अनुपान, and the signs of proper and excess oleation (च. सू. १३).",
              "Explain स्नेह व्यापद् and their management."],
        short=["Why is घृत the best स्नेह?", "Three स्नेह मात्रा", "24 विचारणा and 64 प्रविचारणा", "सम्यक् स्निग्ध लक्षण", "अस्नेह्य"],
        viva=["Which oil is best for विरेचन?", "What is अच्छपेय?", "In how many days does a क्रूर कोष्ठ get oleated?", "Which अनुपान follows घृत?"],
    ),
    q=[
        ("सब स्नेहों में उत्तम स्नेह", ["सर्पि", "तैल", "वसा", "मज्जा"], 0, "एषु चैवोत्तमं सर्पिः संस्कारस्यानुवर्तनात् — च. सू. १३/१३"),
        ("ह्रस्वा स्नेह-मात्रा कितने समय में पचती है?", ["आधा दिन", "पूरा दिन", "दिन-रात", "दो दिन"], 0, "अर्धाहं — च. सू. १३/२९"),
        ("घृत के बाद का अनुपान", ["उष्ण जल", "यूष", "मण्ड", "मद्य"], 0, "जलमुष्णं घृते पेयम् — च. सू. १३/२२"),
        ("स्नेह की विचारणा की संख्या", ["२४", "६४", "६३", "१२"], 0, "चतुर्विंशतिरित्येताः — च. सू. १३/२५"),
    ],
    mistakes=["Counting अच्छपेय among the 24 विचारणा. Charaka says अच्छपेय is **not** a विचारणा; it is added to the 63 रस-combinations to make 64 प्रविचारणा.",
              "Writing तैल as the best स्नेह. तिल तैल is best among **oils**; सर्पि is best among **all** स्नेह.",
              "Mixing up the doses: उत्तम = digests in a day and night (24 h), मध्यमा = one day, ह्रस्वा = half a day."],
))

# ------------------------------------------------------------ Su 14 स्वेदाध्याय
NOTES.append(dict(
    ch=14, slug="sveda-adhyaya", unit="Paper I · Topic 2 — Cha.Su.14 Sveda Adhyaya · term 1",
    title="स्वेदाध्याय (sudation / fomentation therapy)",
    glance="""
स्वेद (sudation, inducing sweat by heat) is the second पूर्वकर्म; it relieves वात-कफ disorders and, after स्नेह, frees the flow of मल, मूत्र and शुक्र.
The dose of heat follows रोग, ऋतु and the patient: strong sweat for a strong patient in cold, mild sweat for the weak; eyes, heart and testes get little or none.
Signs of proper sweating (शीत-शूल relief, softness) and of over-sweating (पित्त प्रकोप, मूर्च्छा, thirst) are listed, with the persons not to be sweated.
Charaka describes 13 साग्नि स्वेद (with fire) — सङ्कर to होलाक — and 10 निराग्नि स्वेद (without fire) such as व्यायाम and उपनाह.
Summary classes: एकाङ्ग/सर्वाङ्ग, स्निग्ध/रूक्ष, साग्नि/निराग्नि.""",
    objectives=[
        "Define स्वेद and state its indications and the role of prior स्नेह.",
        "Explain the regulation of स्वेद by दोष, ऋतु, बल and body part, and the organs to protect.",
        "List the signs of सम्यक् स्विन्न and अतिस्विन्न, and the अस्वेद्य.",
        "Enumerate the 13 साग्नि and 10 निराग्नि स्वेद.",
        "Classify स्वेद into its pairs (एकाङ्ग-सर्वाङ्ग, स्निग्ध-रूक्ष, साग्नि-निराग्नि).",
    ],
    terms=[
        ("स्वेद", "sudation; sweat", "च. सू. १४/३"),
        ("स्वेदन", "the procedure of sweating", "च. सू. १४/३"),
        ("स्विन्न", "properly sweated", "च. सू. १४/१३"),
        ("अतिस्विन्न", "over-sweated", "च. सू. १४/१४"),
        ("अस्वेद्य", "person not fit for स्वेद", "च. सू. १४/१६–१९"),
        ("साग्नि", "with direct fire / heat", "च. सू. १४/३९–४०"),
        ("निराग्नि", "without fire", "च. सू. १४/६४–६५"),
        ("सङ्कर (पिण्ड)", "bolus fomentation", "च. सू. १४/४१"),
        ("नाडी स्वेद", "steam through a tube", "च. सू. १४/३०"),
        ("जेन्ताक", "hot-room sweat (ancient sauna)", "च. सू. १४/४६"),
        ("उपनाह", "poultice", "च. सू. १४/६४"),
    ],
    core=f"""
### 4.1 Purpose of स्वेद

{sh(14, "3", "अब स्वेदों का वर्णन किया जाएगा, जिनके ठीक से प्रयोग करने पर स्वेद-साध्य वात-कफ से होने वाले रोग शान्त हो जाते हैं।")}

{sh(14, "4", "स्नेह-पूर्वक प्रयोग किए गए स्वेद से वात के जीत लिए जाने पर मल, मूत्र और शुक्र किसी प्रकार भी रुकते नहीं।")}

{sh(14, "5", "स्नेह और स्वेद के प्रयोग से सूखी लकड़ियाँ भी ठीक प्रकार से मोड़ी जा सकती हैं, तो जीवित मनुष्यों का क्या कहना!")}

### 4.2 How much heat, and where

- Heat is matched to रोग, ऋतु and रोगी — neither too hot nor too mild (१४/६). Big disease + cold body + strong patient → महान् स्वेद; weak patient → दुर्बल स्वेद (१४/७).
- वात-कफ, वात, or कफ → स्वेद; स्निग्ध-रूक्ष, स्निग्ध or रूक्ष as needed. वात in आमाशय or कफ in पक्वाशय → रूक्ष-पूर्व स्वेद first (१४/८–९).

{sh(14, "10", "वृषण, हृदय और नेत्रों का स्वेदन मृदु करे या बिल्कुल न करे; वङ्क्षण का मध्यम, और शेष अंगों का आवश्यकता अनुसार।")}

- During स्वेद, the eyes and heart are covered with cool lotus leaves, pearls, cold vessels or wet hands (१४/११–१२).

### 4.3 Proper and excess sweating

{sh(14, "13", "शीत और शूल के शान्त होने पर, स्तम्भ और गौरव के रुक जाने पर, मृदुता आने पर और पसीना आ जाने पर स्वेदन रोक देना चाहिए।")}

{sh(14, "14", "पित्त का प्रकोप, मूर्च्छा, शरीर का अवसाद, तृष्णा, दाह, तथा स्वर और अंगों की दुर्बलता — ये अतिस्विन्न के लक्षण हैं।")}

- Treatment of अतिस्विन्न: the ग्रीष्म ऋतुचर्या of तस्याशितीय — cool, sweet, unctuous measures (१४/१५).

{sh(14, "16", "कषाय [द्रव्य] और मद्य का नित्य सेवन करने वाले, गर्भिणी, रक्तपित्त के रोगी, पित्त-प्रकृति वाले, अतिसार वाले, रूक्ष और मधुमेह के रोगी — [ये स्वेद के अयोग्य हैं]।", part=True)}

- Others not to be sweated (१४/१७–१९): विदग्ध गुद, विष/मद्य विकार, श्रान्त, नष्टसंज्ञ, स्थूल, तृषित, क्षुधित, क्रुद्ध, शोकग्रस्त, कामला, उदर, क्षत, आढ्यवात, दुर्बल, अतिशुष्क, क्षीण-ओज, तिमिर.
- Indicated (१४/२०–२४): प्रतिश्याय, कास, हिक्का, श्वास, कर्ण-मन्या-शिरःशूल, स्वरभेद, अर्दित, पक्षाघात, आनाह, विबन्ध, गृध्रसी, कटिग्रह, मूत्रकृच्छ्र, वेपथु, खल्ली, शीत, स्तम्भ, गौरव, सुप्ति.

### 4.4 Thirteen साग्नि स्वेद

{sh(14, "39-40", "सङ्कर, प्रस्तर, नाडी, परिषेक, अवगाहन, जेन्ताक, अश्मघन, कर्षू, कुटी, भू, कुम्भिका, कूप और होलाक — ये तेरह स्वेदन करते हैं; इन सबका क्रम से यथावत् वर्णन करूँगा।")}

| # | स्वेद | Method in one line |
|---|---|---|
| 1 | सङ्कर | hot boluses (पिण्ड), with or without cloth |
| 2 | प्रस्तर | lie on a bed of hot cooked grains/pulses spread with leaves |
| 3 | नाडी | steam of a decoction led through a tube |
| 4 | परिषेक | pouring warm decoction/milk/oil |
| 5 | अवगाहन | sitting in a tub of warm liquid |
| 6 | जेन्ताक | special circular hot room with a furnace |
| 7 | अश्मघन | lie on a heated stone slab |
| 8 | कर्षू | lie over a trench filled with smokeless embers |
| 9 | कुटी | thick-walled round hut heated with braziers |
| 10 | भू | lie on heated ground |
| 11 | कुम्भी | pot of hot decoction buried under the seat/bed |
| 12 | कूप | pit filled with burnt dung, bed above |
| 13 | होलाक | burning dung heap (धीतीका) under the bed |

### 4.5 Ten निराग्नि स्वेद

{sh(14, "64-65", "व्यायाम, गरम घर में रहना, भारी वस्त्र ओढ़ना, भूख, अधिक पान, भय, क्रोध, उपनाह, युद्ध और धूप — ये दस अग्नि-गुण के बिना मनुष्य को पसीना लाते हैं। इस प्रकार स्वेद दो प्रकार का कहा गया — अग्नि-गुण से युक्त और अग्नि-गुण से रहित।")}

{box("mem", "निराग्नि 10 = **व्या-उ-गु-क्षु-ब-भ-क्रो-उप-आह-आत** → व्यायाम, उष्णसदन, गुरुप्रावरण, क्षुधा, बहुपान, भय, क्रोध, उपनाह, आहव (युद्ध), आतप.")}

{box("key", "Three pairs (च. सू. १४/६६): एकाङ्ग–सर्वाङ्ग, स्निग्ध–रूक्ष, साग्नि–निराग्नि. सुश्रुत instead gives 4 kinds — ताप, ऊष्म, उपनाह, द्रव (सु. चि. ३२) — a common comparison question.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> स्नेह → **स्वेद** → शोधन
> स्वेद ─┬─ साग्नि (13): सङ्कर · प्रस्तर · नाडी · परिषेक · अवगाहन · जेन्ताक · अश्मघन · कर्षू · कुटी · भू · कुम्भी · कूप · होलाक
>        └─ निराग्नि (10): व्यायाम · उष्णसदन · गुरुप्रावरण · क्षुधा · बहुपान · भय · क्रोध · उपनाह · आहव · आतप
> Protect: वृषण · हृदय · दृष्टि (मृदु or none)""",
    clinical="""
Local heat raises tissue temperature, dilates vessels, relaxes muscle spasm and eases stiffness — the basis of hot packs, steam, hydrotherapy and sauna in physiotherapy.
- **सम्यक् स्विन्न** (pain and stiffness relieved, sweating, softness) is a clinical end-point; **अतिस्विन्न** matches heat exhaustion — dehydration, fainting, thirst, burning.
- Protecting eyes, heart and testes fits modern caution: heat can harm the lens, stress the heart (avoid in unstable cardiac disease) and lowers sperm production.
- Classical अस्वेद्य (गर्भिणी, रक्तपित्त, मधुमेह, अतिसार, very weak) overlap with modern contraindications to sauna and hot baths: pregnancy, bleeding tendency, neuropathy with poor heat sensation, dehydration.""",
    exam=dict(
        weight="13 साग्नि and 10 निराग्नि स्वेद are standard short notes and MCQs; a 10-mark question often combines स्नेह and स्वेद.",
        long=["Describe स्वेद — indications, contraindications, regulation, samyak/ati-yoga lakshana and types as per Charaka.",
              "Enumerate and describe the 13 types of साग्नि स्वेद."],
        short=["निराग्नि स्वेद", "अतिस्विन्न लक्षण and management", "जेन्ताक स्वेद", "Organs to protect during स्वेद"],
        viva=["How many साग्नि स्वेद does Charaka list?", "Why is स्नेह given before स्वेद?", "Which स्वेद uses a buried pot?", "Name two अस्वेद्य."],
    ),
    q=[
        ("चरक के अनुसार साग्नि स्वेद", ["१३", "१०", "४", "८"], 0, "स्वेदयन्ति त्रयोदश — च. सू. १४/४०"),
        ("निराग्नि स्वेद में नहीं है", ["नाडी", "व्यायाम", "उपनाह", "आतप"], 0, "नाडी साग्नि स्वेद है — च. सू. १४/३९, ६४"),
        ("स्वेदन मृदु या न करने वाले अंग", ["वृषण, हृदय, दृष्टि", "वङ्क्षण, कटि, पृष्ठ", "जानु, ऊरु, जङ्घा", "शिर, ग्रीवा, स्कन्ध"], 0, "च. सू. १४/१०"),
        ("अतिस्विन्न का लक्षण", ["पित्तप्रकोप और तृषा", "शीत-शूल शान्ति", "मार्दव", "स्तम्भ-निग्रह"], 0, "च. सू. १४/१४"),
    ],
    mistakes=["Writing सुश्रुत's four स्वेद (ताप, ऊष्म, उपनाह, द्रव) when the question asks Charaka. Charaka: 13 साग्नि + 10 निराग्नि.",
              "Listing उपनाह only as साग्नि. In च. सू. १४/६४ उपनाह is counted among the **निराग्नि** स्वेद.",
              "Forgetting the organs to protect — वृषण, हृदय, दृष्टि get mild or no स्वेद; वङ्क्षण gets मध्यम."],
))

# ------------------------------------------------------------ Su 15 उपकल्पनीय
NOTES.append(dict(
    ch=15, slug="upakalpaniya-adhyaya", unit="Paper I · Topic 3 — Cha.Su.15 Upakalpaneeya Adhyaya · term 1",
    title="उपकल्पनीयाध्याय (preparing for वमन and विरेचन)",
    glance="""
उपकल्पना (advance preparation) — before giving वमन (emesis) or विरेचन (purgation) to a king or wealthy person, the physician must collect all सम्भार (equipment, drugs, rooms, attendants) in advance, both for the procedure and for its complications.
The chapter lays out the ideal आतुरालय (treatment house), the qualities of attendants, the drugs and the whole वमन procedure with मदनफल.
It defines अयोग (inadequate), योग (proper) and अतियोग (excessive) शोधन and their उपद्रव.
It gives the पेयादि संसर्जन क्रम (graded diet after purification) and then विरेचन with त्रिवृत्.
A poor man too must take what treatment he can — no one is spared disease.""",
    objectives=[
        "Explain why सम्भार are collected before शोधन.",
        "Describe the आतुरालय, परिचारक and drugs to be kept ready.",
        "Describe the वमन procedure with मदनफल and the signs that the drug is acting.",
        "State the अयोग, योग and अतियोग लक्षण and उपद्रव of शोधन.",
        "Describe the पेयादि संसर्जन क्रम.",
    ],
    terms=[
        ("उपकल्पना", "advance preparation", "च. सू. १५/३"),
        ("सम्भार", "equipment and supplies", "च. सू. १५/३, ६"),
        ("परिचारक", "attendant", "च. सू. १५/७"),
        ("मदनफल", "emetic nut (Randia)", "च. सू. १५/९"),
        ("प्रतिग्रह", "basin to receive vomitus", "च. सू. १५/११"),
        ("अयोग / योग / अतियोग", "too little / proper / too much action", "च. सू. १५/१३"),
        ("उपद्रव", "complication", "च. सू. १५/१३"),
        ("संसर्जन क्रम", "graded diet after शोधन", "च. सू. १५/१६"),
        ("पेया, विलेपी", "thin and thick rice gruel", "च. सू. १५/१६"),
        ("अन्नकाल", "meal time (two a day)", "च. सू. १५/१६"),
    ],
    core=f"""
### 4.1 Why prepare in advance

{sh(15, "3", "राजा, राजा के समान अथवा अन्य किसी धनवान् को वमन या विरेचन पिलाने की इच्छा वाले वैद्य को औषध-पान से पहले ही सम्भार तैयार कर लेने चाहिए — औषध ठीक से काम करे तो [रोगी की] सुविधा के लिए, और औषध के बिगड़ने पर व्यापदों को गिनकर उनके प्रतिकार के लिए।", lines=["इह खलु राजानं राजमात्रमन्यं वा विपुलद्रव्यं वमनं विरेचनं वा पाययितुकामेन भिषजा प्रागेवौषधपानात् सम्भारा उपकल्पनीया भवन्ति", "सम्यक्चैव हि गच्छत्यौषधे प्रतिभोगार्थाः, व्यापन्ने चौषधे व्यापदः परिसङ्ख्याय प्रतीकारार्थाः"], part=True)}

- अग्निवेश asks: why not simply give the drug so perfectly that nothing goes wrong? आत्रेय answers that success also depends on the patient, whose condition is hard to read exactly; so the remedy for complications must be at hand (१५/४–५).
- **आतुरालय** (१५/६): strong, wind-free yet airy in one part, easy to move in, not in a valley, away from smoke, sun, water and dust and unpleasant sounds, touch, taste, sight and smell; with water, grinding stones, toilet, bath and kitchen.
- **परिचारक** (१५/७): of good conduct, clean, devoted, skilled, kind; cooks, bath attendants, masseurs, drug-grinders.
- Stores: grains, meats, fruits, milk-giving cows, drugs for वमन, विरेचन, आस्थापन, अनुवासन, धूम, नस्य and the like.

### 4.2 The वमन procedure

{sh(15, "9", "स्नेह-स्वेद से तैयार, प्रसन्न मन वाले … उस पुरुष को शुभ नक्षत्र-तिथि-करण-मुहूर्त में … मधु, मधुक, सैन्धव और फाणित मिलाकर मदनफल-कषाय की मात्रा पिलाए।", lines=["ततस्तं पुरुषं स्नेहस्वेदोपपन्नमनुपहतमनसमभिसमीक्ष्य", "मधुमधुकसैन्धवफाणितोपहितां मदनफलकषायमात्रां पाययेत्"], part=True)}

{sh(15, "10", "मदनफल-कषाय की मात्रा का प्रमाण, और सभी संशोधनों की मात्रा का प्रमाण, प्रत्येक व्यक्ति के अनुसार देखना चाहिए; जितना पिया गया संशोधन विकार-कारक दोषों को हर ले और न अतियोग करे न अयोग, उतना ही उसकी मात्रा का प्रमाण जानना चाहिए।")}

- Signs the drug is working (१५/११): sweating (दोष liquefying), horripilation (moving from its seats), distension of the abdomen (reaching the कुक्षि), nausea and salivation (turning upward). Then seat him on a knee-high seat; friends support forehead and sides, press the navel and rub the back.

### 4.3 अयोग, योग, अतियोग

{sh(15, "13", "अयोग के लक्षण — [दोष की] प्रवृत्ति न होना, या केवल औषध का निकल जाना, वेगों का रुक जाना; योग के लक्षण — समय पर प्रवृत्ति, बहुत अधिक पीड़ा न होना, क्रम से दोषों का निकलना और अपने-आप रुक जाना; अतियोग के लक्षण — झागदार, रक्त और चन्द्रिका [चमकदार धब्बे] का निकलना। अतियोग-अयोग से होने वाले उपद्रव — आध्मान, परिकर्तिका, परिस्राव, हृदयोपसरण, अङ्गग्रह, जीवादान, विभ्रंश, स्तम्भ और क्लम।", lines=["अप्रवृत्तिः कुतश्चित् केवलस्य वाऽप्यौषधस्य विभ्रंशो विबन्धो वेगानामयोगलक्षणानि भवन्ति", "काले प्रवृत्तिरनतिमहती व्यथा यथाक्रमं दोषहरणं स्वयं चावस्थानमिति योगलक्षणानि भवन्ति", "योगाधिक्येन तु फेनिलरक्तचन्द्रिकोपगमनमित्यतियोगलक्षणानि भवन्ति", "आध्मानं परिकर्तिका परिस्रावो हृदयोपसरणमङ्गग्रहो जीवादानं विभ्रंशः स्तम्भः क्लमश्चेत्युपद्रवाः"], part=True)}

{box("key", "Nine उपद्रव of शोधन (१५/१३): आध्मान, परिकर्तिका (cutting pain in anus), परिस्राव, हृदयोपसरण (cardiac distress), अङ्गग्रह, जीवादान (loss of blood/vital fluid), विभ्रंश (prolapse/displacement), स्तम्भ, क्लम. Their detailed treatment is in सिद्धिस्थान ६.")}

### 4.4 संसर्जन क्रम (पेयादि क्रम)

{sh(15, "16", "फिर उसी सायंकाल या अगले दिन … पुराने लाल शालि चावलों की अच्छी तरह पकी, मण्ड-पूर्व, गुनगुनी यवागू अग्निबल देखकर पिलाए; इसी प्रकार दूसरे और तीसरे अन्नकाल में; चौथे अन्नकाल में … विलेपी … ; सातवें अन्नकाल में … ओदन … मुद्गयूष के साथ … ; दसवें अन्नकाल में लावा, कपिञ्जल आदि के मांसरस के साथ … ; इसके बाद क्रम से अन्न-गुणों को लेते हुए सात रातों में प्रकृत भोजन पर आ जाए।", lines=["अथैनं सायाह्ने परे वाऽह्नि सुखोदकपरिषिक्तं पुराणानां लोहितशालितण्डुलानां स्ववक्लिन्नां मण्डपूर्वां सुखोष्णां यवागूं पाययेदग्निबलमभिसमीक्ष्य", "अत ऊर्ध्वमन्नगुणान् क्रमेणोपभुञ्जानः सप्तरात्रेण प्रकृतिभोजनमागच्छेत्"], part=True)}

| अन्नकाल | Diet (प्रधान शुद्धि) |
|---|---|
| 1–3 | पेया (मण्ड-पूर्व यवागू) |
| 4–6 | विलेपी |
| 7–9 | अकृत/कृत मुद्ग यूष with ओदन |
| 10–12 | मांसरस with ओदन |
| then | normal diet in 7 days (12 meals) |

- After वमन, विरेचन is given with त्रिवृत् कल्क (अक्ष मात्रा), and the same संसर्जन is followed, without धूम (१५/१७).

### 4.5 The poor patient too

{sh(15, "20-21", "सभी मनुष्यों के पास सभी साधन नहीं होते, और भयंकर रोग दरिद्रों को भी पीड़ित करते ही हैं। इसलिए आपत्ति में मनुष्य जो-जो औषध कर सके, वह-वह यथाशक्ति सेवन करे — वस्त्र और भोजन भी।")}

{sh(15, "22", "मलों को दूर करने वाला, रोगों को हरने वाला, बल और वर्ण को प्रसन्न करने वाला संशोधन ठीक से पीकर मनुष्य दीर्घ आयु से युक्त होता है।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> सम्भार (आतुरालय · परिचारक · द्रव्य) → स्नेह + स्वेद → मदनफल वमन → योग / अयोग / अतियोग → पेया ×3 → विलेपी ×3 → यूष-ओदन ×3 → मांसरस-ओदन ×3 → प्रकृति भोजन
> (प्रधान शुद्धि: 3-3-3-3 अन्नकाल; मध्यम 2-2-2-2; अवर 1-1-1-1 — textbook form)""",
    clinical="""
This chapter reads like a modern procedure protocol: pre-procedure checklist, a prepared room, trained staff, emergency drugs, consent-like counselling, monitored end-points and a step-down diet.
- **Graded diet (संसर्जन)** after emesis or purgation is like refeeding after bowel preparation or post-operative diet advancement: liquids → soft → normal.
- **अतियोग** signs (frothy or blood-stained output, prostration) match dehydration, electrolyte loss and mucosal injury; **हृदयोपसरण** and **जीवादान** need emergency care.
- The verse on the poor patient is an early statement of doing the best with available resources — still the rule in low-resource care.""",
    exam=dict(
        weight="Usually a short note (5 marks): संसर्जन क्रम, आतुरालय or योग-अयोग-अतियोग of शोधन; MCQs on मदनफल and the number of अन्नकाल.",
        long=["Describe the preparation (उपकल्पना) and procedure of वमन as per च. सू. १५, with संसर्जन क्रम."],
        short=["पेयादि संसर्जन क्रम", "Qualities of an आतुरालय and परिचारक", "योग, अयोग, अतियोग of शोधन", "उपद्रव of शोधन"],
        viva=["Which drug is used for वमन in this chapter?", "What is given in the first three अन्नकाल?", "In how many nights does the patient return to normal diet?", "Name two उपद्रव of शोधन."],
    ),
    q=[
        ("च. सू. १५ में वमन हेतु प्रयुक्त द्रव्य", ["मदनफल", "त्रिवृत्", "एरण्ड", "दन्ती"], 0, "मदनफलकषायमात्रां पाययेत् — च. सू. १५/९"),
        ("संसर्जन क्रम में पहला आहार", ["पेया (यवागू)", "विलेपी", "मांसरस", "ओदन"], 0, "मण्डपूर्वां सुखोष्णां यवागूम् — च. सू. १५/१६"),
        ("अतियोग का लक्षण", ["फेनिल, रक्त, चन्द्रिका का आना", "केवल औषध का निकलना", "वेगों का विबन्ध", "समय पर प्रवृत्ति"], 0, "च. सू. १५/१३"),
        ("प्रकृति भोजन पर लौटने का समय", ["सात रात", "तीन रात", "पाँच रात", "दस रात"], 0, "सप्तरात्रेण प्रकृतिभोजनमागच्छेत् — च. सू. १५/१६"),
    ],
    mistakes=["Starting संसर्जन with विलेपी. The order is पेया → विलेपी → यूष-ओदन → मांसरस-ओदन.",
              "Treating केवल औषध-विभ्रंश (only the drug coming out) as success — it is an **अयोग** sign.",
              "Saying सम्भार are only for the procedure. Charaka says they are equally for treating complications (प्रतीकारार्थ)."],
))

# ------------------------------------------------------------ Su 16 चिकित्साप्राभृतीय
NOTES.append(dict(
    ch=16, slug="chikitsaprabhritiya-adhyaya", unit="Paper I · Topic 4 — Cha.Su.16 Chikitsaprabhritiya Adhyaya · term 1",
    title="चिकित्साप्राभृतीयाध्याय (the skilled physician, signs of purgation, and स्वभावोपरमवाद)",
    glance="""
चिकित्साप्राभृत (a physician skilled in treatment) gives virechana that brings ease; a pretender (वैद्यमानी) causes अतियोग or अयोग and harm.
The chapter lists सम्यक् विरिक्त, अविरिक्त and अतिविरिक्त लक्षण, and the signs of बहुदोष (heavy morbidity) that call for संशोधन.
Doshas subdued by लङ्घन and पाचन may flare again; those removed by संशोधन do not return — like a tree whose root is cut.
It closes with the philosophical स्वभावोपरमवाद (natural cessation): things arise from causes, but cease by their own nature — and defines चिकित्सा as the actions that bring धातुसाम्य.""",
    objectives=[
        "Describe the qualities of a चिकित्साप्राभृत and the danger of a वैद्यमानी.",
        "List सम्यक् विरिक्त, अविरिक्त and अतिविरिक्त लक्षण.",
        "List the signs of बहुदोष and the benefits of संशोधन.",
        "Explain why संशोधन is superior to संशमन for a heavy दोष load.",
        "Explain स्वभावोपरमवाद and Charaka's definition of चिकित्सा.",
    ],
    terms=[
        ("चिकित्साप्राभृत", "expert in treatment", "च. सू. १६/३"),
        ("वैद्यमानी", "one who only thinks himself a physician", "च. सू. १६/४"),
        ("सम्यक् विरिक्त", "properly purged", "च. सू. १६/५–६"),
        ("अविरिक्त", "inadequately purged", "च. सू. १६/७–८"),
        ("बहुदोष", "heavy load of vitiated दोष", "च. सू. १६/१३–१६"),
        ("संशोधन", "eliminative purification", "च. सू. १६/२०"),
        ("संशमन", "palliative pacification", "च. सू. १६/२०"),
        ("स्वभावोपरम", "natural cessation (of things)", "च. सू. १६/२७"),
        ("धातुसाम्य", "balance of body elements", "च. सू. १६/३४"),
    ],
    core=f"""
### 4.1 The skilled physician

{sh(16, "3", "चिकित्सा में निपुण, बुद्धिमान्, शास्त्र को जानने वाला और कर्म में तत्पर [वैद्य] जिस मनुष्य को विरेचन देता है, वह [विरेचन के] सम्यक् योग से सुख पाता है।")}

- The वैद्यमानी who purges without knowledge causes अतियोग or अयोग and the patient suffers (१६/४).

### 4.2 Signs of purgation

{sh(16, "5-6", "दौर्बल्य, लाघव, ग्लानि, रोगों का घटना, रुचि, हृदय और वर्ण की शुद्धि, समय पर भूख-प्यास और वेगों का आना, बुद्धि-इन्द्रिय-मन की शुद्धि, वात का अनुलोमन और कायाग्नि का ठीक रहना — ये सम्यक् विरिक्त के लक्षण हैं।")}

{sh(16, "7-8", "थूकना, हृदय की अशुद्धि, कफ-पित्त का उत्क्लेश, आध्मान, अरुचि, छर्दि, दुर्बलता न आना, हल्कापन न आना, जाँघों और ऊरुओं का अवसाद, तन्द्रा, स्तैमित्य, पीनस का आना और वात का रुकना — ये अविरिक्त के लक्षण हैं।")}

- अतिविरिक्त (१६/९–१०): after मल, पित्त, कफ and वात come out in order, watery fluid then blood flows — free of कफ and पित्त, red or dark — with thirst, giddiness from वात, fainting. The same signs follow excess वमन, with ऊर्ध्वग वात disorders and loss of voice (१६/११).

### 4.3 When to purify — बहुदोष

{sh(16, "13", "अविपाक, अरुचि, स्थूलता, पाण्डुता, गौरव, क्लम, पिडका, कोठ और कण्डू का होना, और अरति …", part=True)}

{sh(16, "16", "… ये बहुदोष के लक्षण हैं; उसके लिए दोष और बल के अनुसार ऊर्ध्व [वमन] और अनुलोम [विरेचन] संशोधन हितकर है।")}

{sh(16, "17-19", "इस प्रकार शुद्ध कोष्ठ वाले की कायाग्नि बढ़ती है, रोग शान्त होते हैं और प्रकृति लौट आती है। उसकी इन्द्रियाँ, मन, बुद्धि और वर्ण प्रसन्न होते हैं; बल, पुष्टि, सन्तान और वृषता उत्पन्न होती है। वह कठिनाई से बुढ़ापा पाता है और निरोग होकर दीर्घकाल जीता है; इसलिए मनुष्य उचित समय पर युक्ति-पूर्वक संशोधन पिए।")}

### 4.4 संशोधन is radical

{sh(16, "20-21", "लङ्घन और पाचन से जीते गए दोष कभी फिर कुपित हो जाते हैं, परन्तु जो संशोधन से जीते गए हैं उनकी फिर उत्पत्ति नहीं होती। दोषों और वृक्षों की जड़ नष्ट न होने पर, गए हुए रोगों और फूल-फलों का फिर आना निश्चित है।")}

{box("mem", "**Tree analogy:** संशमन = pruning (it grows back); संशोधन = uprooting. Asked very often.")}

- After शोधन, nourish with diet: घृत, मांसरस, क्षीर, हृद्य यूष; अभ्यङ्ग, उत्सादन, स्नान, निरूह and अनुवासन (१६/२२–२३).

### 4.5 स्वभावोपरमवाद and the definition of चिकित्सा

{sh(16, "27-28", "हेतुओं की विषमता से शरीर की धातुएँ विषम होती हैं, हेतुओं की समता से सम; उनका स्वभाव से उपरम [नाश] सदा होता है। भावों की प्रवृत्ति [उत्पत्ति] का हेतु होता है, निरोध [नाश] में कोई कारण नहीं है; कुछ लोग वहाँ भी हेतु का न रहना ही [नाश का] हेतु मानते हैं।")}

- अग्निवेश asks: if things end by their own nature, what does the physician do? (१६/२९–३०). आत्रेय: destruction has no cause because existence is momentary, like a swiftly moving thing; the physician acts on the **causes of arising** (१६/३१–३३).

{sh(16, "34", "जिन क्रियाओं से शरीर में धातुएँ सम उत्पन्न होती हैं, वही विकारों की चिकित्सा है — वही वैद्यों का कर्म कहा गया है।")}

{sh(16, "36", "विषम [धातु] के हेतुओं के त्याग और सम के हेतुओं के सेवन से विषम धातुएँ आगे नहीं बढ़तीं और सम धातुएँ उत्पन्न होती हैं।")}

{box("key", "चिकित्सा = actions that produce धातुसाम्य (१६/३४); its aim is that वैषम्य does not arise and साम्य continues (१६/३५).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> बहुदोष लक्षण → संशोधन (ऊर्ध्व / अनुलोम) → सम्यक् विरिक्त ✓ | अविरिक्त ✗ | अतिविरिक्त ✗
> लङ्घन-पाचन = pruning (दोष may return) · संशोधन = uprooting (no return)
> विषम हेतु → विषम धातु; सम हेतु → सम धातु; नाश = स्वभाव (no cause)""",
    clinical="""
- **Signs of adequate purgation** (lightness, appetite, clear senses, passing flatus) resemble the clinical end-points used after bowel preparation; **अतिविरिक्त** (watery then blood-tinged stool, thirst, giddiness, fainting) is dehydration with possible mucosal bleeding — needs fluids and monitoring.
- बहुदोष signs (indigestion, obesity, heaviness, skin eruptions) cluster with today's metabolic syndrome and allergic skin disease, where lifestyle "uprooting" of causes beats symptomatic control.
- स्वभावोपरमवाद is a philosophical position, not a clinical claim; the take-home for practice is "treat the cause" (हेतु-परित्याग), the first step in every modern prevention programme.""",
    exam=dict(
        weight="Frequent short notes: सम्यक् विरिक्त लक्षण, बहुदोष लक्षण, संशोधन vs संशमन, स्वभावोपरमवाद (5 marks). MCQ: tree analogy and the definition of चिकित्सा.",
        long=["Describe सम्यक्, अ- and अति-विरेचन लक्षण, बहुदोष लक्षण and the benefits of संशोधन (च. सू. १६).",
              "Explain स्वभावोपरमवाद and Charaka's definition of चिकित्सा."],
        short=["बहुदोष लक्षण", "Why संशोधन is superior to संशमन", "स्वभावोपरमवाद", "चिकित्साप्राभृत vs वैद्यमानी"],
        viva=["Which दोष-jaya does not recur?", "Define चिकित्सा per च. सू. १६/३४.", "Name three सम्यक् विरिक्त लक्षण.", "Does destruction have a cause per this chapter?"],
    ),
    q=[
        ("जिन दोषों की पुनः उत्पत्ति नहीं होती, वे किससे जीते गए?", ["संशोधन", "लङ्घन", "पाचन", "व्यायाम"], 0, "जिताः संशोधनैर्ये तु न तेषां पुनरुद्भवः — च. सू. १६/२०"),
        ("'याभिः क्रियाभिर्जायन्ते शरीरे धातवः समाः' — यह परिभाषा है", ["चिकित्सा", "स्वास्थ्य", "आयुर्वेद", "रोग"], 0, "च. सू. १६/३४"),
        ("अविरिक्त का लक्षण", ["पीनसागम", "लाघव", "रुचि", "वातानुलोमन"], 0, "च. सू. १६/८"),
        ("स्वभावोपरमवाद के अनुसार नाश का कारण", ["स्वभाव (कोई कारण नहीं)", "हेतु-वैषम्य", "दोष-प्रकोप", "काल"], 0, "न निरोधेऽस्ति कारणम् — च. सू. १६/२७–२८"),
    ],
    mistakes=["Listing दौर्बल्य as a sign of failed purgation. Mild दौर्बल्य and लाघव are listed among **सम्यक्** विरिक्त signs (१६/५); अदौर्बल्य and अलाघव are अविरिक्त signs.",
              "Saying स्वभावोपरम means disease cures itself so no treatment is needed. Charaka's point is that the physician works on the **causes of arising** to bring धातुसाम्य.",
              "Mixing up the order of outflow in अतिविरेचन: मल → पित्त → कफ → वात, then water and blood."],
))

# ------------------------------------------------------------ Su 17 कियन्तःशिरसीय
NOTES.append(dict(
    ch=17, slug="kiyantahshirasiya-adhyaya", unit="Paper I · Topic 5 — Cha.Su.17 Kiyantashiraseeya Adhyaya · term 1",
    title="कियन्तःशिरसीयाध्याय (diseases of head and heart, 62 दोष-भेद, क्षय, ओज, प्रमेह पिडका, दोष गति)",
    glance="""
अग्निवेश asks "how many diseases of the head and the heart?" — the chapter answers with a famous count list: 5 शिरोरोग, 5 हृद्रोग, 62 दोष-विकल्प (permutations of दोष), 18 क्षय, 7 प्रमेह पिडका and 3 kinds of दोष गति.
It gives the निदान and लक्षण of each शिरोरोग and हृद्रोग, the counting of the 62 combinations by वृद्धि and क्षय, and क्षय-लक्षण of रस … शुक्र, मल and ओज.
ओज is defined: pure, slightly reddish-yellow, seated in the हृदय; its loss is death.
The seven pidaka of neglected प्रमेह (शराविका … विद्रधि) and विद्रधि are described.
The chapter ends with दोष गति: क्षय-स्थान-वृद्धि, ऊर्ध्व-अधः-तिर्यक्, कोष्ठ-शाखा-मर्मास्थिसन्धि, and the seasonal चय-प्रकोप-प्रशम.""",
    objectives=[
        "Recall the count list of च. सू. १७/६–७.",
        "Describe the निदान and लक्षण of the 5 शिरोरोग and 5 हृद्रोग.",
        "Explain how the 62 दोष-भेद are counted.",
        "List the 18 क्षय and describe ओज and ओजक्षय.",
        "Name the 7 प्रमेह पिडका and the types of विद्रधि.",
        "Explain the three kinds of दोष गति and प्राकृत vs वैकृत दोष.",
    ],
    terms=[
        ("शिरोरोग", "disease of the head", "च. सू. १७/६"),
        ("हृद्रोग", "disease of the heart", "च. सू. १७/६"),
        ("अर्धावभेदक", "hemicrania", "च. सू. १७/१३"),
        ("दोषविकल्प", "permutation of दोष states", "च. सू. १७/४१–४३"),
        ("उल्बण", "dominant", "च. सू. १७/४१"),
        ("क्षय", "depletion", "च. सू. १७/६३"),
        ("ओज", "essence of all धातु; vital strength", "च. सू. १७/७४"),
        ("पिडका", "boil / carbuncle", "च. सू. १७/८२"),
        ("विद्रधि", "abscess", "च. सू. १७/९०"),
        ("गति", "movement / course (of दोष)", "च. सू. १७/११२"),
        ("कोष्ठ, शाखा, मर्मास्थिसन्धि", "the three रोगमार्ग", "च. सू. १७/११३"),
    ],
    core=f"""
### 4.1 The count list

{sh(17, "6-7", "पाँच शिरोरोग और पाँच ही हृदय-रोग देखे गए हैं; दोषों के मान [वृद्धि-क्षय] के विकल्पों से होने वाले रोग साठ से अधिक [बासठ] हैं; क्षय अठारह, मधुमेह की पिडकाएँ सात, और दोषों की गति तीन प्रकार की कही गई है — अब विस्तार से सुनो।")}

{box("mem", "**5-5-62-18-7-3** → शिरोरोग 5 · हृद्रोग 5 · दोषविकल्प 62 · क्षय 18 · प्रमेह पिडका 7 · गति 3.")}

### 4.2 शिरोरोग and हृद्रोग

{sh(17, "12", "जहाँ प्राणियों के प्राण और सभी इन्द्रियाँ आश्रित हैं, जो अंगों में उत्तम अंग है, उसे शिर कहा जाता है।")}

- Causes of शिरोरोग (१७/८–१०): वेगधारण, दिवास्वप्न, रात्रिजागरण, मद, उच्चभाषण, ओस, पुरवात, अतिमैथुन, unwholesome smells, धूल-धुआँ-धूप, heavy/sour food, head injury, crying, suppressing tears, cloudy weather, worry.
- The 5 शिरोरोग: वातज, पित्तज, कफज, सन्निपातज, क्रिमिज. (अर्धावभेदक and सर्वशिरःशूल are forms; others like प्रतिश्याय, अर्दित, शिरःकम्प are related — १७/१३–१५).
- The 5 हृद्रोग: वातज, पित्तज, कफज, सन्निपातज, क्रिमिज (१७/३०–४०). Krimija: pricking as if by needles, cutting pain, itching — दारुण, treat quickly.

### 4.3 The 62 दोष-भेद

{sh(17, "42", "संसर्ग [दो दोषों के मेल] में नौ; उनसे एक की वृद्धि से छः, और समान [वृद्धि] से तीन; तथा अकेले-अकेले वृद्ध तीन — [इस प्रकार वृद्ध दोषों से] पच्चीस रोग होते हैं।")}

{sh(17, "41", "दो दोष उल्बण से [तीन] और एक दोष उल्बण से [तीन] — छः; हीन-मध्य-अधिक [भेद] से छः; और सम से एक — ये तेरह सन्निपात विकार हैं।")}

| By वृद्धि | Count |
|---|---|
| एक दोष वृद्ध | 3 |
| संसर्ग (2 दोष): one more raised 6 + equally raised 3 | 9 |
| सन्निपात: 1-उल्बण 3 + 2-उल्बण 3 + हीन-मध्य-अधिक 6 + सम 1 | 13 |
| **Total by वृद्धि** | **25** |
| Same by क्षय (१७/४३) | 25 |
| वृद्धि-क्षय mixed (१७/४४) | 12 |
| **Grand total** | **62** |

### 4.4 Eighteen क्षय and ओज

- The verse names the groups whose क्षय is counted: वात आदि दोष, रस आदि धातु, मल and ओज (१७/६३). The usual teaching count is 3 दोष + 7 धातु (रस … शुक्र) + मल (पुरीष, मूत्र and the other मलायन, १७/७०–७२) + ओज = **18**; how the मल are split to reach 18 follows the commentary (see review list).

{sh(17, "64", "रस के क्षय में [व्यक्ति] थोड़ी चेष्टा से भी हृदय में घबराहट [घट्टन], शब्द न सह पाना, धड़कन, शूल और हृदय का डूबना-सा अनुभव करता है।", lines=["घट्टते सहते शब्दं नोच्चैर्द्रवति शूल्यते", "हृदयं ताम्यति स्वल्पचेष्टस्यापि रसक्षये"])}

{sh(17, "74", "जो शुद्ध, कुछ लाल और कुछ पीला [रंग का द्रव्य] हृदय में स्थित है, वह शरीर में ओज कहा गया है; उसके नाश से [मनुष्य] नष्ट हो जाता है।")}

{sh(17, "75", "प्राणियों के इस शरीर में सबसे पहले ओज उत्पन्न होता है; वह घी के रंग का, मधुर रस वाला और लाजा [भुने धान] की गन्ध वाला होता है।")}

- ओजक्षय (१७/७३): fear, weakness, constant worry, disturbed senses, poor complexion, dull mind, dryness, emaciation. Causes (१७/७६–७७): व्यायाम, अनशन, चिन्ता, रूक्ष-अल्प भोजन, वात-आतप, भय, शोक, जागरण, excess loss of कफ, रक्त, शुक्र, मल; काल; भूतोपघात.

### 4.5 Seven प्रमेह पिडका

{sh(17, "83", "शराविका, कच्छपिका, जालिनी, सर्षपी, अलजी, विनता और सातवीं विद्रधि।")}

- They arise in neglected प्रमेह in fleshy places, मर्म and joints (१७/८२). शराविका, कच्छपिका, जालिनी are severe and arise in कफ-मेद dominance; सर्षपी, अलजी, विनता, विद्रधि are पित्त-dominant and curable (१७/१०५–१०६).
- विद्रधि is बाह्य or आभ्यन्तर; internal sites: हृदय, क्लोम, यकृत्, प्लीहा, कुक्षि, वृक्क, नाभि, वङ्क्षण, बस्ति (१७/९०–९४).

### 4.6 Three kinds of दोष गति

{sh(17, "112-113", "क्षय, स्थान [सम] और वृद्धि — दोषों की तीन प्रकार की गति है; ऊर्ध्व, अधः और तिर्यक् — यह दूसरी तीन प्रकार की है; और कोष्ठ, शाखा तथा मर्मास्थिसन्धि में — यह तीसरी तीन प्रकार की गति है। इस प्रकार भेद से दोषों की त्रिविध गति कही गई।")}

{sh(17, "114", "पित्त आदि दोषों का चय, प्रकोप और प्रशम क्रम से वर्षा आदि छः कालों [ऋतुओं] में एक-एक करके होता है।")}

{sh(17, "117", "प्राकृत श्लेष्मा बल है, विकृत [श्लेष्मा] मल कहा जाता है; वही शरीर में ओज कहा गया है और वही पाप्मा [रोग-कारक] भी कहा जाता है।")}

{sh(17, "118", "सभी चेष्टाएँ वात से होती हैं, इसलिए वह प्राणियों का प्राण कहा गया है; उसी से रोग उत्पन्न होते हैं और उसी से [जीवन] रुक जाता है।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 5 शिरोरोग · 5 हृद्रोग · 62 दोषभेद (25 वृद्धि + 25 क्षय + 12 मिश्र) · 18 क्षय · 7 पिडका · 3 गति
> गति: (1) क्षय–स्थान–वृद्धि (2) ऊर्ध्व–अधः–तिर्यक् (3) कोष्ठ–शाखा–मर्मास्थिसन्धि (+ कालकृत चय–प्रकोप–प्रशम)
> ओज: हृदय · ईषत् रक्त-पीत · सर्पिवर्ण · मधुर · लाजगन्धि""",
    clinical="""
- **शिरोरोग triggers** (sleep loss, skipped meals, sun, smells, crying, stress) match modern migraine and tension-headache triggers; अर्धावभेदक ≈ migraine.
- **क्रिमिज हृद्रोग** (pricking, cutting pain, itching) is a classical category; modern parasitic heart disease (e.g. Chagas) is rare in India — treat it as a teaching correlation.
- **प्रमेह पिडका** correspond to diabetic skin and soft-tissue infections — carbuncles, abscesses, diabetic foot ulcers — worse with poor glycaemic control (neglected प्रमेह).
- **ओज** has no single modern equivalent; it is often compared with immunity and physiological reserve. ओजक्षय signs resemble frailty and cachexia.""",
    exam=dict(
        weight="Very high yield: the number list, 62 दोषभेद, 18 क्षय, ओज lakshana, 7 प्रमेह पिडका, त्रिविध गति — short notes and MCQs every year.",
        long=["Describe the 62 दोष-भेद and the three kinds of दोष गति (च. सू. १७).",
              "Describe ओज — स्वरूप, स्थान, क्षय-कारण and क्षय-लक्षण — as per च. सू. १७."],
        short=["Seven प्रमेह पिडका", "Eighteen क्षय", "त्रिविध दोष गति", "क्रिमिज हृद्रोग", "विद्रधि — types and sites"],
        viva=["How many शिरोरोग per Charaka?", "Colour and smell of ओज?", "Name the 7th प्रमेह पिडका.", "Which दोष is called प्राण?"],
    ),
    q=[
        ("चरक के अनुसार दोष-विकल्प से होने वाले रोग", ["६२", "६३", "१८", "२५"], 0, "व्याधीनां ह्यधिका षष्टिः — च. सू. १७/६, ४१–४४"),
        ("ओज का गन्ध", ["लाजा जैसा", "मधु जैसा", "दुग्ध जैसा", "कर्पूर जैसा"], 0, "सर्पिर्वर्णं मधुरसं लाजगन्धि — च. सू. १७/७५"),
        ("प्रमेह पिडकाओं में सातवीं", ["विद्रधि", "अलजी", "विनता", "सर्षपी"], 0, "विद्रधी चेति सप्तमी — च. सू. १७/८३"),
        ("'कोष्ठशाखामर्मास्थिसन्धि' किससे सम्बन्धित है?", ["दोष गति", "ओज", "क्षय", "शिरोरोग"], 0, "च. सू. १७/११३"),
    ],
    mistakes=["Writing 63 for the दोष-भेद. 63 is the number of रस-संयोग (च. सू. २६); दोष-भेद are **62**.",
              "Counting प्रमेह पिडका as 10 (सुश्रुत). Charaka's list in this chapter has **7**.",
              "Placing ओज in the brain. Charaka places it in the **हृदय** (हृदि तिष्ठति)."],
))

# ------------------------------------------------------------ Su 18 त्रिशोथीय
NOTES.append(dict(
    ch=18, slug="trishothiya-adhyaya", unit="Paper I · Topic 6 — Cha.Su.18 Trisotheeya Adhyaya · term 1",
    title="त्रिशोथीयाध्याय (three kinds of शोथ, नामज्ञान, प्राकृत दोष कर्म)",
    glance="""
शोथ (swelling, oedema) is of three kinds by दोष — वातज, पित्तज, कफज — and each is निज (internal) or आगन्तुज (external: injury, irritant plants, insects, poison, wind, snow, fire).
The chapter gives the लक्षण of each शोथ, then many localised swellings named by site and दोष — उपजिह्विका, गलगण्ड, विसर्प, तिलक, प्लीहवृद्धि, गुल्म, वृद्धि and others — and the deadly त्रिदोषज रोहिणी.
Diseases are साध्य or असाध्य, each मृदु or दारुण — four classes.
A physician need not be ashamed of not knowing a disease's name: he should know its प्रकृति (दोष), अधिष्ठान (site) and समुत्थान (cause).
The chapter closes with the normal (प्राकृत) कर्म of वात, पित्त and कफ.""",
    objectives=[
        "Classify शोथ by दोष and by निज / आगन्तुज.",
        "Differentiate वातज, पित्तज and कफज शोथ.",
        "Name the localised शोथ described in the chapter.",
        "Explain the four-fold classification of diseases by साध्यता.",
        "Explain the principle of अनुक्त व्याधि — विकार प्रकृति, अधिष्ठान, समुत्थान.",
        "State the प्राकृत कर्म of वात, पित्त and कफ and how क्षय and वृद्धि are judged.",
    ],
    terms=[
        ("शोथ / श्वयथु", "swelling, oedema", "च. सू. १८/३"),
        ("निज", "arising from the body's own दोष", "च. सू. १८/३"),
        ("आगन्तुज", "from external causes", "च. सू. १८/४"),
        ("उपजिह्विका", "swelling at the root of the tongue", "च. सू. १८/१९"),
        ("रोहिणी", "deadly त्रिदोषज throat swelling", "च. सू. १८/३४–३६"),
        ("मृदु / दारुण", "mild / severe", "च. सू. १८/४१"),
        ("याप्य", "controllable but not curable", "च. सू. १८/३९"),
        ("विकार प्रकृति", "the दोष nature of a disease", "च. सू. १८/४६"),
        ("अधिष्ठान", "site of a disease", "च. सू. १८/४६"),
        ("समुत्थान", "cause / origin", "च. सू. १८/४६"),
        ("प्राकृत कर्म", "normal function", "च. सू. १८/४९–५१"),
    ],
    core=f"""
### 4.1 Three शोथ, two origins

{sh(18, "3", "तीन शोथ होते हैं — वात, पित्त और श्लेष्मा के कारण; वे फिर निज और आगन्तु भेद से दो प्रकार के होते हैं।")}

- आगन्तुज causes (१८/४): cutting, piercing, crushing, blows, binding; contact with भल्लातक, आत्मगुप्ता शूक, insects, poisonous leaves and creepers; bites and nail-scratches of venomous creatures; sea-wind, poison-laden wind, snow and fire. Later the आगन्तुज शोथ involves दोष too (१८/५).

### 4.2 Signs by दोष

{sh(18, "9", "जिसके अंग सूज जाते हैं, सुन्न-से हो जाते हैं और दुखते हैं, और दबाने पर तुरन्त ऊपर उठ आते हैं — उसे वातशोथ कहे।", lines=["शूयन्ते यस्य गात्राणि स्वपन्तीव रुजन्ति च", "पीडितान्युन्नमन्त्याशु वातशोथं तमादिशेत्"])}

{sh(18, "11", "जो [शोथ] प्यास और ज्वर से पीड़ित व्यक्ति में पीड़ा देता है, जलन करता है, पसीना और गीलापन लाता है और जिसमें गन्ध होती है — वह पैत्तिक श्वयथु कहा गया है।")}

{sh(18, "13", "जो शीत, धीरे फैलने वाला, खुजली वाला और पाण्डुर [सफ़ेद-पीला] है, और दबाने पर ऊपर नहीं उठता — वह श्वयथु कफात्मक है।")}

| | वातज | पित्तज | कफज |
|---|---|---|---|
| Feel | numb, painful | burning, sweating | cold, itchy |
| Pressure test | **pits, refills at once** | — | **pits, does not refill** |
| Time | goes at night (अरुण, १८/१०) | with fever, thirst | pale, slow to spread |

### 4.3 Localised swellings (selection)

{sh(18, "19", "जिसका कुपित श्लेष्मा जिह्वा-मूल में ठहर जाता है, वह शीघ्र शोथ उत्पन्न करता है — उसे उपजिह्विका हो जाती है।")}

- कफज: उपजिह्विका, गलशुण्डिका (काकल), गलगण्ड (outer neck), गलग्रह (inner throat) — १८/१९–२२.
- पित्तज: विसर्प (spreading on skin), पिडका, तिलक-व्यङ्ग-नीलिका (रक्त dried in skin), शङ्खक, कर्णमूल शोथ after fever — १८/२३–२७.
- वातज: प्लीहवृद्धि, गुल्म, वृद्धि (inguino-scrotal), त्वङ्मांस शोथ, आनाह — १८/२८–३२.
- Swellings like अधिमांस, अर्बुद share उत्सेध but have their own names (१८/३३).
- **रोहिणी** — all three दोष at the tongue root (१८/३४–३५):

{sh(18, "36", "उस प्राणी का जीवन अधिक से अधिक तीन रात का होता है; पर कुशल [वैद्य] द्वारा शीघ्र चिकित्सा किए जाने पर वह जल्दी सुखी हो जाता है।")}

### 4.4 Four classes of disease

{sh(18, "41", "रोग दो प्रकार के कहे गए हैं — साध्य और असाध्य; मृदु और दारुण भेद से वे चार प्रकार के हो जाते हैं।")}

- साध्य-दारुण (१८/३७), साध्य-मृदु (१८/३८), असाध्य-याप्य (१८/३९), असाध्य-प्रत्याख्येय (१८/४०).

### 4.5 Unnamed diseases (अनुक्त व्याधि)

{sh(18, "44-45", "रोग का नाम न जानने वाला [वैद्य] कभी लज्जित न हो, क्योंकि सभी विकारों की नाम से कोई निश्चित स्थिति नहीं है। वही कुपित दोष कारण-भेद से और भिन्न स्थानों में जाकर बहुत-से रोग उत्पन्न करता है।")}

{sh(18, "46-47", "इसलिए विकार की प्रकृति, अधिष्ठान-भेद और समुत्थान-विशेष को जानकर चिकित्सा करे। जो वैद्य इन तीनों को जानकर कर्म आरम्भ करता है, वह ज्ञानपूर्वक, न्याय के अनुसार [काम करते हुए] कर्मों में मोहित नहीं होता।")}

{box("key", "**प्रकृति + अधिष्ठान + समुत्थान** — the triad for treating any disease, named or not. A favourite 5-mark question.")}

### 4.6 Normal functions of the दोष

{sh(18, "49-51", "उत्साह, उच्छ्वास, निःश्वास, चेष्टा, धातुओं की सम गति और [मल आदि] गतिशील पदार्थों का सम मोक्ष — ये अविकृत वायु के कर्म हैं। दर्शन, पाचन, ऊष्मा, भूख, प्यास, देह की मृदुता, प्रभा, प्रसन्नता और मेधा — ये अविकृत पित्त के कर्म हैं। स्नेह, बन्ध, स्थिरता, गौरव, वृषता, बल, क्षमा, धृति और अलोभ — ये अविकृत कफ के कर्म हैं।")}

{sh(18, "52", "वात, पित्त और कफ के क्षीण होने पर लक्षण यह कहा जाता है — [उनके] प्राकृत कर्म की हानि, या [उनके] विरोधी [दोषों] की वृद्धि।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> शोथ: वात · पित्त · कफ  ×  निज · आगन्तु
> Pitting: वात → refills fast · कफ → stays pitted
> रोग: साध्य (मृदु / दारुण) · असाध्य (याप्य / प्रत्याख्येय)
> Unknown disease? → प्रकृति · अधिष्ठान · समुत्थान""",
    clinical="""
- **Pitting test**: classical "pressed, rises at once" (वात) vs "pressed, does not rise" (कफ) matches the bedside pitting test of oedema — pitting oedema (cardiac, renal, hypoproteinaemic) vs non-pitting (myxoedema, lymphoedema).
- **पित्तज शोथ** with fever, burning and smell resembles inflammatory swelling (cellulitis, abscess).
- **रोहिणी** (rapidly fatal throat swelling, three days) is classically compared with diphtheria or Ludwig's angina — airway emergencies.
- Treating a disease without a name by its दोष, site and cause parallels syndromic management when no diagnosis is yet confirmed.""",
    exam=dict(
        weight="Short notes on त्रिविध शोथ, अनुक्त व्याधि चिकित्सा (विकार प्रकृति-अधिष्ठान-समुत्थान), प्राकृत दोष कर्म; MCQs on रोहिणी and pitting.",
        long=["Describe the classification and लक्षण of शोथ and the principle of treating unnamed diseases (च. सू. १८)."],
        short=["वातज vs कफज शोथ", "रोहिणी", "Four-fold साध्यासाध्यता", "प्राकृत कर्म of वात, पित्त, कफ"],
        viva=["Which शोथ pits and refills at once?", "Life span in untreated रोहिणी?", "Name the three things to know for an unnamed disease.", "Give two प्राकृत कर्म of कफ."],
    ),
    q=[
        ("दबाने पर ऊपर न उठने वाला शोथ", ["कफज", "वातज", "पित्तज", "आगन्तुज"], 0, "निपीडितो नोन्नमति श्वयथुः स कफात्मकः — च. सू. १८/१३"),
        ("अनुक्त व्याधि की चिकित्सा हेतु जानना आवश्यक", ["प्रकृति, अधिष्ठान, समुत्थान", "नाम, रूप, संख्या", "देश, काल, बल", "रस, गुण, वीर्य"], 0, "च. सू. १८/४६"),
        ("रोहिणी में अधिकतम जीवन", ["त्रिरात्र", "सप्तरात्र", "एक मास", "पक्ष"], 0, "त्रिरात्रं परमं तस्य — च. सू. १८/३६"),
        ("'क्षमा, धृति, अलोभ' किसके प्राकृत कर्म हैं?", ["कफ", "वात", "पित्त", "रक्त"], 0, "च. सू. १८/५१"),
    ],
    mistakes=["Thinking a physician must always name the disease first. Charaka says do not be ashamed of not knowing the name — know प्रकृति, अधिष्ठान, समुत्थान.",
              "Calling रोहिणी a कफज disease. In च. सू. १८/३४ all three दोष are vitiated together.",
              "Listing मेधा as a कफ function. मेधा is a प्राकृत **पित्त** कर्म (१८/५०); धृति and क्षमा belong to कफ."],
))

# ------------------------------------------------------------ Su 19 अष्टोदरीय
NOTES.append(dict(
    ch=19, slug="ashtodariya-adhyaya", unit="Paper I · Topic 7 — Cha.Su.19 Ashtodareeya Adhyaya · term 1",
    title="अष्टोदरीयाध्याय (the 48 रोगाधिकरण — numbered groups of disease)",
    glance="""
This short prose chapter is a numbered index (उद्देश) of 48 रोगाधिकरण (disease groups), from "eight उदर" down to "one महागद", plus three groups of twenty (क्रिमि, प्रमेह, योनिव्यापद्).
It names the members of each group, which later chapters of निदान and चिकित्सा expand.
Its key teaching: every निज (internal) disease arises only from वात, पित्त and कफ — as a bird flying all day never leaves its own shadow.
आगन्तुज (external) disease is different in origin, but निज and आगन्तुज follow each other, so the physician weighs अनुबन्ध and प्रकृति before treating.""",
    objectives=[
        "Recall the numbered disease groups of च. सू. १९ (8s, 7s, 6s, 5s, 4s, 3s, 2s, 1s, 20s).",
        "Name the members of high-yield groups: 8 उदर, 8 मूत्राघात, 7 कुष्ठ, 20 प्रमेह, 20 क्रिमि.",
        "Explain the शकुनि-छाया (bird and shadow) simile.",
        "Explain the relation of निज and आगन्तुज disease.",
    ],
    terms=[
        ("रोगाधिकरण", "disease group / heading", "च. सू. १९/३"),
        ("उद्देश", "brief enumeration", "च. सू. १९/४"),
        ("उदर", "abdominal enlargement (ascites etc.)", "च. सू. १९/४"),
        ("मूत्राघात", "obstruction of urine", "च. सू. १९/४"),
        ("महागद", "the great disease — अतत्त्वाभिनिवेश", "च. सू. १९/४"),
        ("अतत्त्वाभिनिवेश", "clinging to untruth (a mental disorder)", "च. सू. १९/४"),
        ("स्वधातुवैषम्य", "imbalance of one's own धातु / दोष", "च. सू. १९/५–६"),
        ("अनुबन्ध", "secondary association", "च. सू. १९/७"),
    ],
    core=f"""
### 4.1 The numbered groups (selected members)

{sh(19, "4", "आठ उदर — वात, पित्त, कफ, सन्निपात, प्लीह, बद्ध, छिद्र और दक उदर; आठ मूत्राघात — वात, पित्त, कफ, सन्निपात, अश्मरी, शर्करा, शुक्र और शोणित से होने वाले।", lines=["अष्टावुदराणीति वातपित्तकफसन्निपातप्लीहबद्धच्छिद्रदकोदराणि", "अष्टौ मूत्राघाता इति वातपित्तकफसन्निपाताश्मरीशर्कराशुक्रशोणितजाः"], part=True)}

{sh(19, "4", "सात कुष्ठ — कपाल, उदुम्बर, मण्डल, ऋष्यजिह्व, पुण्डरीक, सिध्म और काकण; सात पिडका — शराविका, कच्छपिका, जालिनी, सर्षपी, अलजी, विनता और विद्रधी; सात विसर्प — वात, पित्त, कफ, अग्नि, कर्दमक, ग्रन्थि और सन्निपात नाम वाले।", lines=["सप्त कुष्ठानीति कपालोदुम्बरमण्डलर्ष्यजिह्वपुण्डरीकसिध्मकाकणानि", "सप्त पिडका इति शराविका कच्छपिका जालिनीसर्षप्यलजी विनता विद्रधी च", "सप्त विसर्पा इति वातपित्तकफाग्निकर्दमकग्रन्थिसन्निपाताख्याः"], part=True)}

{sh(19, "4", "पाँच श्वास — महा, ऊर्ध्व, छिन्न, तमक और क्षुद्र; पाँच हिक्का — महती, गम्भीरा, व्यपेता, क्षुद्रा और अन्नजा।", lines=["पञ्च श्वासा इति महोर्ध्वच्छिन्नतमकक्षुद्राः", "पञ्च हिक्का इति महती गम्भीरा व्यपेता क्षुद्राऽन्नजा च"], part=True)}

{sh(19, "4", "चार शोष — साहस, सन्धारण, क्षय और विषमाशन से होने वाले; चार क्लैब्य — बीजोपघात, ध्वजभङ्ग, जरा और शुक्रक्षय से।", lines=["चत्वारः शोषा इति साहससन्धारणक्षयविषमाशनजाः", "चत्वारि क्लैब्यानीति बीजोपघाताद्ध्वजभङ्गाज्जरायाः शुक्रक्षयाच्च"], part=True)}

{sh(19, "4", "एक ऊरुस्तम्भ — आम और त्रिदोष से उत्पन्न; एक सन्न्यास — त्रिदोषात्मक, मन और शरीर में अधिष्ठित; एक महागद — अतत्त्वाभिनिवेश।", lines=["एक ऊरुस्तम्भ इत्यामत्रिदोषसमुत्थः", "एकः सन्न्यास इति त्रिदोषात्मको मनःशरीराधिष्ठानः", "एको महागद इति अतत्त्वाभिनिवेशः"], part=True)}

| Count | Groups |
|---|---|
| 8 | उदर, मूत्राघात, क्षीरदोष, रेतोदोष |
| 7 | कुष्ठ, पिडका, विसर्प |
| 6 | अतीसार (वात, पित्त, कफ, सन्निपात, भय, शोक), उदावर्त (वात, मूत्र, पुरीष, शुक्र, छर्दि, क्षवथु) |
| 5 | गुल्म, प्लीहदोष, कास, श्वास, हिक्का, तृष्णा, छर्दि, अन्नानशन-स्थान, शिरोरोग, हृद्रोग, पाण्डु, उन्माद |
| 4 | अपस्मार, अक्षिरोग, कर्णरोग, प्रतिश्याय, मुखरोग, ग्रहणीदोष, मद, मूर्च्छा, शोष, क्लैब्य |
| 3 | शोथ, किलास (रक्त, ताम्र, शुक्ल), लोहितपित्त (ऊर्ध्व, अधः, उभय) |
| 2 | ज्वर, व्रण, आयाम, गृध्रसी, कामला (कोष्ठाश्रया, शाखाश्रया), आम (अलसक, विसूचिका), वातरक्त (गम्भीर, उत्तान), अर्श (शुष्क, आर्द्र) |
| 1 | ऊरुस्तम्भ, सन्न्यास, महागद |
| 20 | क्रिमि (बहिर्मलज 2, शोणितज 6, कफज 7, पुरीषज 5), प्रमेह (कफ 10, पित्त 6, वात 4), योनिव्यापद् |

{box("mem", "Groups by number: **8-4, 7-3, 6-2, 5-12, 4-10, 3-3, 2-8, 1-3, 20-3** → 4+3+2+12+10+3+8+3+3 = **48** रोगाधिकरण.")}

### 4.2 All निज disease is दोष disease

{sh(19, "5", "सभी निज विकार वात, पित्त और कफ के अतिरिक्त [किसी अन्य से] उत्पन्न नहीं होते; जैसे पक्षी पूरा दिन उड़ता रहकर भी अपनी छाया को नहीं लाँघ पाता, वैसे ही अपनी धातुओं की विषमता से होने वाले सभी विकार वात, पित्त, कफ को नहीं लाँघते।", lines=["सर्व एव निजा विकारा नान्यत्र वातपित्तकफेभ्यो निर्वर्तन्ते", "यथाहि- शकुनिः सर्वं दिवसमपि परिपतन् स्वां छायां नातिवर्तते", "तथा स्वधातुवैषम्यनिमित्ताः सर्वे विकारा वातपित्तकफान्नातिवर्तन्ते"], part=True)}

{sh(19, "6", "शरीर में अपनी धातुओं की विषमता से होने वाले जो बहुत-से विकार-समूह हैं, वे पित्त, कफ और वायु से अलग नहीं हैं; परन्तु आगन्तु [रोग] उनसे भिन्न हैं।", lines=["स्वधातुवैषम्यनिमित्तजा ये विकारसङ्घा बहवः शरीरे", "न ते पृथक् पित्तकफानिलेभ्य आगन्तवस्त्वेव ततो विशिष्टाः"])}

{sh(19, "7", "आगन्तु [रोग] निज विकार का अनुसरण करता है, और बढ़ा हुआ निज [रोग] भी आगन्तु का; इसलिए अनुबन्ध और प्रकृति को ठीक से जानकर ही चिकित्सा आरम्भ करे।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 48 रोगाधिकरण = 8s(4) + 7s(3) + 6s(2) + 5s(12) + 4s(10) + 3s(3) + 2s(8) + 1s(3) + 20s(3)
> निज रोग ⟶ always वात / पित्त / कफ (bird ↔ shadow)
> आगन्तु ⇄ निज (each can follow the other) → judge अनुबन्ध + प्रकृति""",
    clinical="""
- The chapter is an early **disease classification**, like a nosology index (ICD) that later chapters expand.
- **8 मूत्राघात** include अश्मरी and शर्करा — urinary stones and gravel; **8 उदर** include जलोदर (दकोदर) ≈ ascites, छिद्रोदर ≈ perforation peritonitis, बद्धोदर ≈ intestinal obstruction.
- **महागद — अतत्त्वाभिनिवेश** (clinging to false beliefs) is often compared with delusional or obsessive disorders.
- The निज ⇄ आगन्तुज idea matches how trauma or infection can unmask a chronic disease, and a chronic disease predisposes to injury and infection.""",
    exam=dict(
        weight="MCQ-heavy chapter: counts of each group and the names of 8 उदर, 7 कुष्ठ, 5 श्वास, 4 क्लैब्य, महागद. Short note: शकुनि-छाया simile.",
        long=["Enumerate the रोगाधिकरण of अष्टोदरीय अध्याय and explain why all निज रोग arise from त्रिदोष."],
        short=["8 उदर and 8 मूत्राघात", "महागद", "निज–आगन्तुज relation", "20 क्रिमि"],
        viva=["What is महागद?", "How many अतीसार per this chapter, and which are not दोषज?", "Name the two आम disorders.", "What does the bird–shadow simile teach?"],
    ),
    q=[
        ("च. सू. १९ के अनुसार 'महागद'", ["अतत्त्वाभिनिवेश", "उन्माद", "अपस्मार", "सन्न्यास"], 0, "एको महागद इति अतत्त्वाभिनिवेशः — च. सू. १९/४"),
        ("अष्टोदरीय में अतीसार की संख्या", ["६", "५", "४", "८"], 0, "षडतीसारा — वात, पित्त, कफ, सन्निपात, भय, शोक — च. सू. १९/४"),
        ("द्विविध आम", ["अलसक और विसूचिका", "शुष्क और आर्द्र", "गम्भीर और उत्तान", "कोष्ठ और शाखा"], 0, "द्विविधमाममिति अलसको विसूचिका च — च. सू. १९/४"),
        ("'शकुनिः स्वां छायां नातिवर्तते' — इसका आशय", ["सभी निज रोग त्रिदोषज हैं", "आगन्तु रोग असाध्य हैं", "रोग असंख्य हैं", "पक्षी रोग-वाहक हैं"], 0, "च. सू. १९/५"),
    ],
    mistakes=["Writing 7 कुष्ठ as the full count of कुष्ठ. Here 7 is the महाकुष्ठ list; Charaka's full count is 18 (च. नि. ५ and च. चि. ७).",
              "Counting the 20s among the 48 wrongly — the three groups of twenty (क्रिमि, प्रमेह, योनिव्यापद्) are part of the 48.",
              "Calling सन्न्यास purely mental. Charaka: त्रिदोषात्मक, seated in **both** मन and शरीर."],
))

# ------------------------------------------------------------ Su 20 महारोगाध्याय
NOTES.append(dict(
    ch=20, slug="maharoga-adhyaya", unit="Paper I · Topic 8 — Cha.Su.20 Maharoga Adhyaya · term 1",
    title="महारोगाध्याय (four kinds of disease, दोष स्थान, नानात्मज विकार 80-40-20)",
    glance="""
रोग is of four kinds — आगन्तु, वातज, पित्तज, कफज — one in that all are पीडा (रुक्), two by origin (निज/आगन्तु), two by seat (मन/शरीर), and countless by variety.
The chapter fixes the seats (स्थान) of the three दोष — पक्वाशय for वात, आमाशय (lower part) for पित्त, उरस् for कफ being the chief ones.
Diseases are सामान्यज (from any दोष, listed in च. सू. १९) or नानात्मज (from one दोष only): 80 वात, 40 पित्त, 20 कफ विकार.
For each दोष it gives the आत्मरूप (its own unchanging qualities) and कर्म (its actions in the body), so that even an unlisted disease can be recognised, and the chief remedy — बस्ति for वात, विरेचन for पित्त, वमन for कफ.
Know the disease first, then the drug, then act.""",
    objectives=[
        "State the four kinds of रोग and their एकत्व, द्वित्व and असंख्यता.",
        "List the स्थान of वात, पित्त and कफ and the chief seat of each.",
        "Differentiate सामान्यज and नानात्मज विकार and recall the 80-40-20 count.",
        "Describe the आत्मरूप and कर्म of each दोष.",
        "State the chief शोधन for each दोष with Charaka's similes.",
        "Explain why रोग-परीक्षा comes before औषध.",
    ],
    terms=[
        ("आगन्तु", "external cause of disease", "च. सू. २०/३–४"),
        ("अधिष्ठान", "seat (मन or शरीर)", "च. सू. २०/३"),
        ("सामान्यज", "caused by any of the दोष", "च. सू. २०/१०"),
        ("नानात्मज", "caused by one specific दोष only", "च. सू. २०/१०"),
        ("आत्मरूप", "intrinsic, unchanging quality of a दोष", "च. सू. २०/१२"),
        ("अपरिणामि", "not changing", "च. सू. २०/१२"),
        ("पक्वाशय", "large bowel; chief seat of वात", "च. सू. २०/८"),
        ("आमाशय", "stomach region; seat of पित्त and कफ", "च. सू. २०/८"),
        ("उरस्", "chest; chief seat of कफ", "च. सू. २०/८"),
    ],
    core=f"""
### 4.1 Four kinds of रोग

{sh(20, "3", "चार रोग होते हैं — आगन्तु, वात, पित्त और श्लेष्मा के कारण; इन चारों का रोगत्व एक प्रकार का है, क्योंकि पीड़ा सबमें समान है; इनकी प्रकृति दो प्रकार की है — आगन्तु और निज के भेद से; इनका अधिष्ठान दो प्रकार का है — मन और शरीर के भेद से; और विकार असंख्य हैं, क्योंकि प्रकृति, अधिष्ठान, लिङ्ग और आयतन के विकल्प असंख्य हैं।")}

- Causes of आगन्तु (२०/४): nails, teeth, falls, अभिचार, अभिशाप, अभिषङ्ग, injury, binding, burns, weapons, lightning, भूत. Causes of both (२०/५): असात्म्य इन्द्रियार्थ संयोग, प्रज्ञापराध, परिणाम (काल).
- आगन्तु begins with pain and then involves वात-पित्त-कफ; निज begins with दोष imbalance and then pain (२०/७).

{sh(20, "6", "बढ़े हुए ये चारों रोग एक-दूसरे से जुड़ जाते हैं, पर एक-दूसरे के साथ सन्देह [भ्रम] की स्थिति में नहीं पड़ते।")}

### 4.2 Seats of the दोष

{sh(20, "8", "बस्ति, पुरीषाधान, कटि, सक्थि, पाद, अस्थियाँ और पक्वाशय वात के स्थान हैं — उनमें भी पक्वाशय विशेष रूप से; स्वेद, रस, लसीका, रुधिर और आमाशय पित्त के स्थान हैं — उनमें भी आमाशय विशेष रूप से; उरस्, शिर, ग्रीवा, पर्व, आमाशय और मेद श्लेष्मा के स्थान हैं — उनमें भी उरस् विशेष रूप से।", lines=["बस्तिः पुरीषाधानं कटिः सक्थिनी पादावस्थीनि पक्वाशयश्च वातस्थानानि, तत्रापि पक्वाशयो विशेषेण वातस्थानं", "स्वेदो रसो लसीका रुधिरमामाशयश्च पित्तस्थानानि, तत्राप्यामाशयो विशेषेण पित्तस्थानम्", "उरः शिरो ग्रीवा पर्वाण्यामाशयो मेदश्च श्लेष्मस्थानानि, तत्राप्युरो विशेषेण श्लेष्मस्थानम्"], part=True)}

| दोष | Seats | Chief seat |
|---|---|---|
| वात | बस्ति, पुरीषाधान, कटि, सक्थि, पाद, अस्थि, पक्वाशय | पक्वाशय |
| पित्त | स्वेद, रस, लसीका, रुधिर, आमाशय | आमाशय |
| कफ | उरस्, शिर, ग्रीवा, पर्व, आमाशय, मेद | उरस् |

### 4.3 नानात्मज विकार

{sh(20, "10", "विकार सामान्यज और नानात्मज होते हैं; सामान्यज पहले अष्टोदरीय में कहे गए हैं, नानात्मज इस अध्याय में कहे जाएँगे — अस्सी वात-विकार, चालीस पित्त-विकार और बीस श्लेष्म-विकार।", lines=["तत्र विकाराः सामान्यजा, नानात्मजाश्च", "तत्र सामान्यजाः पूर्वमष्टोदरीये व्याख्याताः, नानात्मजांस्त्विहाध्यायेऽनुव्याख्यास्यामः", "तद्यथा- अशीतिर्वातविकाराः, चत्वारिंशत् पित्तविकाराः, विंशतिः श्लेष्मविकाराः"])}

- वात (80, २०/११): नखभेद, विपादिका, पादशूल, गृध्रसी, ऊरुस्तम्भ, खञ्जत्व, कुब्जत्व, पृष्ठग्रह, हृन्मोह, अर्दित, पक्षवध, आक्षेपक, दण्डक, तम, भ्रम, वेपथु, जृम्भा, अस्वप्न, अनवस्थितचित्तत्व …
- पित्त (40, २०/१४): ओष, प्लोष, दाह, दवथु, धूमक, अम्लक, विदाह, अन्तर्दाह, अतिस्वेद, रक्तपित्त, कामला, तिक्तास्यता, पूतिमुख …
- कफ (20, २०/१७): तृप्ति, तन्द्रा, निद्राधिक्य, स्तैमित्य, गुरुगात्रता, आलस्य, मुखमाधुर्य, मुखस्राव, बलासक, अपक्ति, हृदयोपलेप, कण्ठोपलेप, धमनीप्रतिचय, गलगण्ड, अतिस्थौल्य, शीताग्निता, उदर्द, श्वेतावभासता, श्वेतमूत्रनेत्रवर्चस्त्व.

### 4.4 आत्मरूप, कर्म and chief remedy

{sh(20, "12", "रौक्ष्य, शैत्य, लाघव, वैशद्य, गति, अमूर्तत्व और अनवस्थितत्व — ये वायु के आत्मरूप हैं।", lines=["रौक्ष्यं शैत्यं लाघवं वैशद्यं गतिरमूर्तत्वमनवस्थितत्वं चेति वायोरात्मरूपाणि"], part=True)}

{sh(20, "13", "उन सब उपक्रमों में आस्थापन और अनुवासन [बस्ति] को ही वैद्य वात में सबसे प्रधान मानते हैं, क्योंकि वह आरम्भ में ही पक्वाशय में प्रवेश करके विकार करने वाले वात की जड़ को काट देता है; … जैसे वनस्पति की जड़ कटने पर तना, शाखा, अंकुर, फूल, फल और पत्ते निश्चित रूप से नष्ट हो जाते हैं।", lines=["तत्रास्थापनानुवासनं तु खलु सर्वत्रोपक्रमेभ्यो वाते प्रधानतमं मन्यन्ते भिषजः, तद्ध्यादित एव पक्वाशयमनुप्रविश्य केवलं वैकारिकं वातमूलं छिनत्ति", "यथा वनस्पतेर्मूले छिन्ने स्कन्धशाखाप्ररोहकुसुमफलपलाशादीनां नियतो विनाशस्तद्वत्"], part=True)}

{sh(20, "15", "औष्ण्य, तैक्ष्ण्य, द्रवत्व, अनतिस्नेह, शुक्ल और अरुण को छोड़कर [अन्य] वर्ण, विस्र गन्ध, कटु और अम्ल रस, और सरत्व — ये पित्त के आत्मरूप हैं।", lines=["औष्ण्यं तैक्ष्ण्यं द्रवत्वमनतिस्नेहो वर्णश्च शुक्लारुणवर्जो गन्धश्च विस्रो रसौ च कटुकाम्लौ सरत्वं च पित्तस्यात्मरूपाणि"], part=True)}

{sh(20, "16", "पित्त में सब उपक्रमों से विरेचन को वैद्य सबसे प्रधान मानते हैं, क्योंकि वह आरम्भ में ही आमाशय में प्रवेश करके विकारी पित्त की जड़ को खींच निकालता है; … जैसे अग्नि हटा देने पर अग्निगृह [चूल्हे वाला कमरा] ठण्डा हो जाता है।", lines=["विरेचनं तु सर्वोपक्रमेभ्यः पित्ते प्रधानतमं मन्यन्ते भिषजः", "यथाऽग्नौ व्यपोढे केवलमग्निगृहं शीतीभवति तद्वत्"], part=True)}

{sh(20, "18", "स्नेह, शैत्य, शौक्ल्य, गौरव, माधुर्य, स्थैर्य, पैच्छिल्य और मार्त्स्न्य — ये श्लेष्मा के आत्मरूप हैं।", lines=["स्नेहशैत्यशौक्ल्यगौरवमाधुर्यस्थैर्यपैच्छिल्यमार्त्स्न्यानि श्लेष्मण आत्मरूपाणि"], part=True)}

{sh(20, "19", "श्लेष्मा में सब उपक्रमों से वमन को वैद्य सबसे प्रधान मानते हैं, क्योंकि वह आरम्भ में ही आमाशय में प्रवेश करके उरस् में स्थित विकारी श्लेष्मा की जड़ को ऊपर फेंक देता है; … जैसे खेत की मेड़ टूट जाने पर शालि, यव, षष्टिक आदि पानी न मिलने से सूख जाते हैं।", lines=["वमनं तु सर्वोपक्रमेभ्यः श्लेष्मणि प्रधानतमं मन्यन्ते भिषजः, तद्ध्यादित एवामाशयमनुप्रविश्योरोगतं केवलं वैकारिकं श्लेष्ममूलमूर्ध्वमुत्क्षिपति", "यथा भिन्ने केदारसेतौ शालियवषष्टिकादीन्यनभिष्यन्द्यमानान्यम्भसा प्रशोषमापद्यन्ते तद्वदिति"], part=True)}

{box("mem", "**बस्ति–विरेचन–वमन** for **वात–पित्त–कफ**. Similes: tree root cut (वात) · fire removed from the kitchen (पित्त) · field bund broken, crops dry (कफ).")}

### 4.5 Know the disease first

{sh(20, "21-22", "जो वैद्य रोग को जाने बिना कर्म आरम्भ करता है, वह औषध-विधान का ज्ञाता हो तो भी उसकी सिद्धि संयोग से [ही] होती है। जो रोग-विशेष को जानने वाला, सब औषधों में कुशल और देश, काल तथा प्रमाण को जानने वाला है, उसकी सिद्धि निःसन्देह होती है।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> रोग: 1 (रुक्) → 2 (निज/आगन्तु) → 2 (मन/शरीर) → ∞ (विकल्प)
> नानात्मज: वात 80 · पित्त 40 · कफ 20 (= 140)
> वात — पक्वाशय — बस्ति | पित्त — आमाशय — विरेचन | कफ — उरस् — वमन""",
    clinical="""
- The **आत्मरूप + कर्म** method — recognise the दोष by its qualities when the disease has no name — is like pattern recognition from cardinal signs (e.g. cold, dry, moving pain → वात).
- Many नानात्मज वात disorders are neurological or musculoskeletal: गृध्रसी (sciatica), अर्दित (facial palsy), पक्षवध (hemiplegia), आक्षेपक (convulsions), कम्प (tremor).
- कफज list items such as अतिस्थौल्य, गलगण्ड (goitre), धमनीप्रतिचय (often compared with atherosclerosis) and शीताग्निता match metabolic and endocrine slowing.
- Why each शोधन suits its दोष is a classical rationale; modern evidence on बस्ति, विरेचन and वमन is still limited.""",
    exam=dict(
        weight="High yield: 80-40-20 नानात्मज विकार, दोष स्थान, आत्मरूप and chief शोधन with similes; 5- and 10-mark questions.",
        long=["Describe the classification of रोग, दोष स्थान, नानात्मज विकार and the chief treatment of each दोष as per महारोगाध्याय."],
        short=["सामान्यज vs नानात्मज विकार", "आत्मरूप of वात / पित्त / कफ", "Why बस्ति is अर्धचिकित्सा for वात (simile)", "दोष स्थान"],
        viva=["How many नानात्मज पित्त विकार?", "Chief seat of कफ?", "Simile for विरेचन in पित्त?", "Name four वात नानात्मज विकार."],
    ),
    q=[
        ("नानात्मज कफ विकार", ["२०", "४०", "८०", "१४०"], 0, "विंशतिः श्लेष्मविकाराः — च. सू. २०/१०"),
        ("पित्त का विशेष स्थान", ["आमाशय", "पक्वाशय", "उरस्", "शिर"], 0, "तत्राप्यामाशयो विशेषेण पित्तस्थानम् — च. सू. २०/८"),
        ("'केदारसेतु भिन्न' उपमा किस उपक्रम के लिए?", ["वमन (कफ)", "बस्ति (वात)", "विरेचन (पित्त)", "नस्य"], 0, "च. सू. २०/१९"),
        ("वायु का आत्मरूप नहीं है", ["पैच्छिल्य", "रौक्ष्य", "लाघव", "अमूर्तत्व"], 0, "पैच्छिल्य श्लेष्मा का आत्मरूप — च. सू. २०/१२, १८"),
    ],
    mistakes=["Giving 80-40-20 as all वात, पित्त, कफ diseases. These are only the **नानात्मज** (one-दोष-only) diseases; सामान्यज diseases are in च. सू. १९.",
              "Writing हृदय as the chief कफ seat. Charaka names **उरस्** (chest).",
              "Swapping similes: tree root = बस्ति/वात; fire removed = विरेचन/पित्त; field bund = वमन/कफ."],
))

# ------------------------------------------------------------ Su 21 अष्टौनिन्दितीय
NOTES.append(dict(
    ch=21, slug="ashtauninditiya-adhyaya", unit="Paper I · Topic 9 — Cha.Su.21 Ashtauninditeeya Adhyaya · term 1",
    title="अष्टौनिन्दितीयाध्याय (eight undesirable physiques, स्थौल्य, कार्श्य and निद्रा)",
    glance="""
Eight body types are निन्दित (undesirable): too tall, too short, too hairy, hairless, too dark, too fair, too obese, too lean — of these, अतिस्थूल and अतिकृश are the worst.
अतिस्थौल्य has eight दोष (shortened life, slowness, difficult sex, weakness, bad smell, excess sweat, excess hunger, excess thirst), with causes, pathogenesis and treatment (गुरु and अतर्पण).
अतिकार्श्य has its own causes and signs and is treated with लघु and सन्तर्पण; of the two, leanness is better.
The well-proportioned person (सम मांसप्रमाण, सम संहनन) withstands disease.
The second half is on निद्रा (sleep): why we sleep, how sleep governs happiness, strength and life, harms of दिवास्वप्न, and seven kinds of sleep.""",
    objectives=[
        "List the अष्ट निन्दित पुरुष.",
        "Describe the causes, eight दोष, सम्प्राप्ति and चिकित्सा of अतिस्थौल्य.",
        "Describe the causes, signs and चिकित्सा of अतिकार्श्य and say why कार्श्य is preferable.",
        "Describe the सम मांसप्रमाण person.",
        "Explain the mechanism and importance of निद्रा, the rules of दिवास्वप्न and the types of निद्रा.",
    ],
    terms=[
        ("निन्दित", "undesirable, censured", "च. सू. २१/३"),
        ("अतिस्थूल", "obese", "च. सू. २१/४, ९"),
        ("अतिकृश", "emaciated", "च. सू. २१/११–१५"),
        ("मेद", "fat tissue", "च. सू. २१/४"),
        ("जवोपरोध", "slowness of movement", "च. सू. २१/४"),
        ("संहनन", "compactness of build", "च. सू. २१/१८"),
        ("कर्शन", "reducing therapy", "च. सू. २१/२०"),
        ("निद्रा", "sleep", "च. सू. २१/३५"),
        ("दिवास्वप्न", "day sleep", "च. सू. २१/४४"),
        ("भूतधात्री", "nourisher of beings (natural night sleep)", "च. सू. २१/५९"),
    ],
    core=f"""
### 4.1 Eight निन्दित पुरुष

{sh(21, "3", "शरीर के विषय में आठ पुरुष निन्दित होते हैं — अति दीर्घ, अति ह्रस्व, अति लोम वाला, लोमरहित, अति कृष्ण, अति गौर, अति स्थूल और अति कृश।")}

### 4.2 अतिस्थौल्य

{sh(21, "4", "अतिस्थूल के ये आठ दोष होते हैं — आयु का ह्रास, जव [गति] का अवरोध, कष्ट से मैथुन, दुर्बलता, दुर्गन्ध, स्वेद से कष्ट, अत्यधिक भूख और अत्यधिक प्यास। वह अतिस्थौल्य अति-सम्पूरण [अधिक खाने], गुरु-मधुर-शीत-स्निग्ध के सेवन, व्यायाम न करने, मैथुन न करने, दिन में सोने, सदा प्रसन्न रहने, चिन्ता न करने और बीज-स्वभाव [आनुवंशिकता] से उत्पन्न होता है।", lines=["अतिस्थूलस्य तावदायुषो ह्रासो जवोपरोधः कृच्छ्रव्यवायता दौर्बल्यं दौर्गन्ध्यं स्वेदाबाधः क्षुदतिमात्रं पिपासातियोगश्चेति भवन्त्यष्टौ दोषाः", "तदतिस्थौल्यमतिसम्पूरणाद्गुरुमधुरशीतस्निग्धोपयोगादव्यायामादव्यवायाद्दिवास्वप्नाद्धर्षनित्यत्वादचिन्तनाद्बीजस्वभावाच्चोपजायते"], part=True)}

- Why (२१/४): only मेद grows, not the other धातु → short life; मेद is loose, soft, heavy → slowness; little शुक्र and blocked channels → difficult sex; uneven धातु → weakness.

{sh(21, "5-6", "मेद से मार्ग ढके होने के कारण वायु विशेष रूप से कोष्ठ में घूमता हुआ अग्नि को प्रदीप्त करता है और आहार को सुखा देता है। इसलिए वह [स्थूल] आहार को शीघ्र पचाता है और अत्यधिक [भोजन] चाहता है; और [भोजन के] समय के अतिक्रमण से कुछ भयंकर विकार पाता है।")}

{sh(21, "9", "मेद और मांस की अति वृद्धि से जिसके नितम्ब, उदर और स्तन हिलते हैं, और जिसका उपचय और उत्साह असमान है — वह मनुष्य अतिस्थूल कहा जाता है।")}

### 4.3 अतिकार्श्य, and which is worse

- Causes (२१/११–१२): रूक्ष अन्नपान, लङ्घन, प्रमित भोजन, excess शोधन, शोक, वेगनिद्राविनिग्रह, रूक्ष उद्वर्तन, प्रकृति, जरा, chronic disease, क्रोध. Signs (२१/१३–१५): cannot bear exercise, overeating, hunger, thirst, disease, drugs, cold, heat or sex; prone to प्लीहा, कास, क्षय, श्वास, गुल्म, अर्श, उदर, ग्रहणी; dried buttocks, belly and neck, visible vessels, skin and bone.

{sh(21, "17", "स्थौल्य और कार्श्य में कार्श्य श्रेष्ठ है, क्योंकि दोनों के उपकरण [चिकित्सा] समान हों तो भी, यदि दोनों को रोग आ जाए तो वह स्थूल को ही अधिक पीड़ित करता है।")}

{sh(21, "18-19", "जिसका मांस और प्रमाण सम है, संहनन सम है और इन्द्रियाँ दृढ़ हैं, वह मनुष्य विकारों के बल से अभिभूत नहीं होता। वह भूख, प्यास, धूप, शीत और व्यायाम सहन करता है; उसकी पाचन-शक्ति सम, बुढ़ापा सम [समय पर] और मांस-चय सम होता है।")}

{sh(21, "20", "स्थूलों को कर्शन [पतला करने] के लिए गुरु और अतर्पण [आहार] इष्ट है, और कृशों को बृंहण के लिए लघु और सन्तर्पण [आहार]।")}

{box("key", "स्थौल्य: **गुरु + अतर्पण** — heavy-to-digest but non-nourishing food (so hunger is met without adding मेद), वात-कफ-मेद हर diet, रूक्ष उद्वर्तन, जागरण, व्यायाम, मधु, त्रिफला, तक्रारिष्ट, शिलाजतु (२१/२१–२८). कार्श्य: **लघु + सन्तर्पण** — sleep, cheerfulness, comfortable bed, milk, meat soups, स्नेह बस्ति, रसायन (२१/२९–३४).")}

### 4.4 निद्रा

{sh(21, "35", "जब मन थक जाता है और कर्मेन्द्रियाँ भी थककर विषयों से हट जाती हैं, तब मनुष्य सोता है।")}

{sh(21, "36", "सुख-दुःख, पुष्टि-कार्श्य, बल-अबल, वृषता-क्लीबता, ज्ञान-अज्ञान और जीवन-मृत्यु — [सब] निद्रा के अधीन हैं।", lines=["निद्रायत्तं सुखं दुःखं पुष्टिः कार्श्यं बलाबलम्", "वृषता क्लीबता ज्ञानमज्ञानं जीवितं न च"])}

- दिवास्वप्न is allowed for the exhausted (singing, study, drink, sex, load, travel), those with indigestion, injury, thirst, diarrhoea, colic, asthma, hiccup, the emaciated, old, children, weak, and in ग्रीष्म for all (२१/३९–४३). Otherwise it vitiates कफ-पित्त and causes हलीमक, शिरःशूल, स्तैमित्य, पीनस, ज्वर … (२१/४४–४९).
- रात्रिजागरण is रूक्ष, दिवास्वप्न is स्निग्ध, sitting and dozing is neither (२१/५०).

{sh(21, "58-59", "निद्रा [सात प्रकार की] — तमोभवा, श्लेष्म से उत्पन्न, मन के श्रम से, शरीर के श्रम से, आगन्तुकी, व्याधि का अनुसरण करने वाली, और रात्रि-स्वभाव से उत्पन्न। रात्रि-स्वभाव से उत्पन्न [निद्रा] को विद्वान् भूतधात्री कहते हैं; तमोभवा को पाप का मूल कहते हैं, और शेष को रोगों में गिनते हैं।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 8 निन्दित: दीर्घ · ह्रस्व · अतिलोम · अलोम · कृष्ण · गौर · **स्थूल** · **कृश**
> स्थौल्य → गुरु + अतर्पण | कार्श्य → लघु + सन्तर्पण | कार्श्य is the lesser evil
> निद्रा (7): तमोभवा · श्लेष्मजा · मनःश्रम · शरीरश्रम · आगन्तुकी · व्याध्यनुवर्तिनी · रात्रिस्वभावा (भूतधात्री)""",
    clinical="""
- **अतिस्थौल्य ≈ obesity**: the eight दोष match modern findings — reduced life expectancy, poor mobility, sexual dysfunction, sweating, heat intolerance, hyperphagia; causes include overeating, inactivity, day sleep and heredity (बीजस्वभाव).
- "Fat blocks the channels, वात fans the fire, so the obese eat more" foreshadows modern ideas of appetite dysregulation in obesity (a teaching parallel, not a proven mechanism).
- गुरु-अतर्पण diet ≈ high-volume, low-energy-density food (whole grains, pulses, vegetables) used in weight loss.
- **निद्रा** governing strength, sexual function, learning and life matches sleep science: sleep loss impairs memory, immunity, metabolism and testosterone; daytime napping in the obese is linked to weight gain, while short naps suit night-shift workers and the elderly.""",
    exam=dict(
        weight="Very high yield: स्थौल्य (8 दोष, causes, चिकित्सा) is a classic 10-mark question; निद्रा types and दिवास्वप्न rules are frequent short notes.",
        long=["Describe the निदान, लक्षण, सम्प्राप्ति and चिकित्सा of अतिस्थौल्य as per Charaka.",
              "Describe निद्रा — mechanism, importance, types and indications/contraindications of दिवास्वप्न."],
        short=["अष्ट निन्दित पुरुष", "Why कार्श्य is better than स्थौल्य", "सम मांसप्रमाण पुरुष", "भूतधात्री निद्रा"],
        viva=["Name the eight दोष of अतिस्थौल्य.", "In which season is day sleep allowed for all?", "Which निद्रा is called पाप का मूल?", "Diet principle for the obese?"],
    ),
    q=[
        ("स्थूल के कर्शन हेतु आहार", ["गुरु और अतर्पण", "लघु और सन्तर्पण", "गुरु और सन्तर्पण", "लघु और अतर्पण"], 0, "गुरु चातर्पणं चेष्टं स्थूलानां कर्शनं प्रति — च. सू. २१/२०"),
        ("भूतधात्री निद्रा", ["रात्रिस्वभावप्रभवा", "तमोभवा", "श्लेष्मसमुद्भवा", "आगन्तुकी"], 0, "च. सू. २१/५९"),
        ("स्थौल्य और कार्श्य में श्रेष्ठ", ["कार्श्य", "स्थौल्य", "दोनों समान", "कोई नहीं"], 0, "स्थौल्यकार्श्ये वरं कार्श्यम् — च. सू. २१/१७"),
        ("अतिस्थूल के आठ दोषों में नहीं है", ["निद्रानाश", "आयुह्रास", "दौर्गन्ध्य", "पिपासातियोग"], 0, "च. सू. २१/४"),
    ],
    mistakes=["Prescribing लघु-अतर्पण for obesity from this chapter. Charaka's rule is **गुरु** and अतर्पण for the obese (२१/२०), लघु and सन्तर्पण for the lean.",
              "Saying day sleep is always harmful. It is allowed in ग्रीष्म for all and for the exhausted, sick, old and children (२१/३९–४३).",
              "Counting six types of निद्रा. Charaka gives **seven** (२१/५८)."],
))

# ------------------------------------------------------------ Su 22 लङ्घनबृंहणीय
NOTES.append(dict(
    ch=22, slug="langhanabrimhaniya-adhyaya", unit="Paper I · Topic 10 — Cha.Su.22 Langhanabrimhaneeya Adhyaya · term 1",
    title="लङ्घनबृंहणीयाध्याय (the षडुपक्रम — six basic therapies)",
    glance="""
All treatment reduces to six उपक्रम (therapeutic measures): लङ्घन (lightening), बृंहण (nourishing), रूक्षण (drying), स्नेहन (oleating), स्वेदन (sweating) and स्तम्भन (checking/astringing). One who knows them is a true physician.
Each is defined by its effect on the body, and the द्रव्य that do each are described by their गुण.
लङ्घन has ten forms — four शोधन, पिपासा, मारुत, आतप, पाचन, उपवास, व्यायाम — chosen by the patient's strength and disease.
For each उपक्रम the chapter gives who needs it, and the signs of proper, excess and deficient use.
Doshas combine in many ways, so treatments mix, but they never go beyond six — just as दोष never go beyond three.""",
    objectives=[
        "Define the six उपक्रम and the गुण of द्रव्य that do each.",
        "List the ten types of लङ्घन and match them to patient strength.",
        "State the indications (योग्य persons) for each उपक्रम.",
        "State सम्यक्, अति and अयोग लक्षण of लङ्घन and बृंहण.",
        "Explain why the उपक्रम are six and no more.",
    ],
    terms=[
        ("उपक्रम", "therapeutic measure", "च. सू. २२/४, ४२"),
        ("लङ्घन", "lightening / reducing therapy", "च. सू. २२/९"),
        ("बृंहण", "nourishing / bulk-promoting therapy", "च. सू. २२/१०"),
        ("रूक्षण", "drying therapy", "च. सू. २२/१०"),
        ("स्नेहन", "oleating therapy", "च. सू. २२/११"),
        ("स्वेदन", "sweating therapy", "च. सू. २२/११"),
        ("स्तम्भन", "checking / astringent therapy", "च. सू. २२/१२"),
        ("पाचन", "digesting आम", "च. सू. २२/१८"),
        ("संशुद्धि", "शोधन (four forms)", "च. सू. २२/१८"),
    ],
    core=f"""
### 4.1 The six उपक्रम

{sh(22, "4", "लङ्घन, बृंहण, रूक्षण, स्नेहन, स्वेदन और स्तम्भन — जो इन्हें समय पर [प्रयोग करना] जानता है, वही वैद्य है।")}

{sh(22, "9-10", "अग्निवेश का वचन सुनकर गुरु ने कहा — देह में जो कुछ भी लाघव [हल्कापन] करता है वह लङ्घन कहा गया है। जो शरीर में बृहत्त्व [वृद्धि] उत्पन्न करे वह बृंहण है; जो रूक्षता, खरता और विशदता करे वह रूक्षण है।", lines=["यत् किञ्चिल्लाघवकरं देहे तल्लङ्घनं स्मृतम्", "बृहत्त्वं यच्छरीरस्य जनयेत्तच्च बृंहणम्", "रौक्ष्यं खरत्वं वैशद्यं यत् कुर्यात्तद्धि रूक्षणम्"], part=True)}

{sh(22, "11-12", "स्नेहन स्नेह, विष्यन्द [द्रवता], मृदुता और क्लेद करने वाला है; स्वेदन स्तम्भ, गौरव और शीत को नष्ट करने वाला तथा पसीना लाने वाला है। स्तम्भन वह है जो गतिशील और चल [द्रव्य] को रोक कर स्थिर करता है।", lines=["स्नेहनं स्नेहविष्यन्दमार्दवक्लेदकारकम्", "स्तम्भगौरवशीतघ्नं स्वेदनं स्वेदकारकम्", "स्तम्भनं स्तम्भयति यद्गतिमन्तं चलं ध्रुवम्"], part=True)}

{sh(22, "12-13", "जो द्रव्य लघु, उष्ण, तीक्ष्ण, विशद, रूक्ष, सूक्ष्म, खर, सर और कठिन होता है, वह प्रायः लङ्घन कहा गया है।", lines=["लघूष्णतीक्ष्णविशदं रूक्षं सूक्ष्मं खरं सरम्", "कठिनं चैव यद्द्रव्यं प्रायस्तल्लङ्घनं स्मृतम्"], part=True)}

| उपक्रम | द्रव्य गुण (२२/१२–१७) |
|---|---|
| लङ्घन | लघु, उष्ण, तीक्ष्ण, विशद, रूक्ष, सूक्ष्म, खर, सर, कठिन |
| बृंहण | गुरु, शीत, मृदु, स्निग्ध, बहल, स्थूल, पिच्छिल, मन्द, स्थिर, श्लक्ष्ण |
| रूक्षण | रूक्ष, लघु, खर, तीक्ष्ण, उष्ण, स्थिर, अपिच्छिल, कठिन |
| स्नेहन | द्रव, सूक्ष्म, सर, स्निग्ध, पिच्छिल, गुरु, शीत, मन्द, मृदु |
| स्वेदन | उष्ण, तीक्ष्ण, सर, स्निग्ध, रूक्ष, सूक्ष्म, द्रव, स्थिर, गुरु |
| स्तम्भन | शीत, मन्द, मृदु, श्लक्ष्ण, रूक्ष, सूक्ष्म, द्रव, स्थिर, लघु |

### 4.2 Ten forms of लङ्घन

{sh(22, "18", "चार प्रकार की संशुद्धि [वमन, विरेचन, निरूह, शिरोविरेचन], पिपासा, मारुत, आतप, पाचन, उपवास और व्यायाम — यह लङ्घन है।")}

{sh(22, "19", "जिनमें श्लेष्मा, पित्त, रक्त और मल अधिक हैं, वात संसृष्ट है, शरीर बड़ा है और जो बलवान् हैं — उनका लङ्घन संशुद्धि [शोधन] से करना चाहिए।")}

- मध्य-बल कफ-पित्त रोग (वमि, अतिसार, हृद्रोग, विसूचिका, अलसक, ज्वर, विबन्ध, गौरव …) → पाचन first (२२/२०–२१); अल्प-बल → पिपासा-निग्रह and उपवास (२२/२२); मध्यबल in the strong → व्यायाम, आतप, मारुत (२२/२३).
- लङ्घन in शिशिर for skin disease, प्रमेह, स्निग्ध-अभिष्यन्दि-बृंहण users, वातरोगी (२२/२४).

### 4.3 Signs of proper and excess use

{sh(22, "34-35", "वात, मूत्र और पुरीष के ठीक निकलने पर, शरीर हल्का होने पर, हृदय, डकार, कण्ठ और मुख शुद्ध होने पर, तन्द्रा और क्लम चले जाने पर, पसीना आने पर, रुचि होने पर, भूख-प्यास साथ-साथ लगने पर और अन्तरात्मा के व्यथा-रहित होने पर — लङ्घन ठीक हुआ ऐसा कहे।")}

{sh(22, "36-37", "पर्वों में भेदन-पीड़ा, अंगमर्द, कास, मुखशोष, भूख का नाश, अरुचि, तृष्णा, कान-आँखों की दुर्बलता, मन का बार-बार भ्रम, ऊर्ध्ववात, हृदय में अँधेरा और देह, अग्नि तथा बल का नाश — ये लङ्घन अधिक होने पर होते हैं।")}

{sh(22, "38", "बल और पुष्टि की प्राप्ति तथा कार्श्य-दोषों का दूर होना बृंहित का लक्षण है; अत्यधिक बृंहित में अति स्थौल्य [होता है]।")}

### 4.4 Six and only six

{sh(22, "42-43", "इस प्रकार सब रोगों के ये छः सम्यक् उपक्रम कहे गए, जो मात्रा और काल का अनुसरण करने पर साध्य रोगों को सिद्ध करते हैं। दोषों के बहुत-से संसर्ग से उपक्रम मिल-जुल जाते हैं, पर छः की संख्या को नहीं लाँघते — जैसे वात आदि तीन [की संख्या] को [नहीं लाँघते]।")}

{box("mem", "Pairs of opposites: **लङ्घन ↔ बृंहण**, **रूक्षण ↔ स्नेहन**, **स्वेदन ↔ स्तम्भन**. संतर्पण and अपतर्पण (च. सू. २३) are the two umbrellas over them.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> षडुपक्रम: लङ्घन ↔ बृंहण · रूक्षण ↔ स्नेहन · स्वेदन ↔ स्तम्भन
> लङ्घन 10: 4 शोधन (वमन · विरेचन · निरूह · शिरोविरेचन) + पिपासा · मारुत · आतप · पाचन · उपवास · व्यायाम
> बल: बहु → शोधन · मध्य → पाचन · अल्प → उपवास / पिपासा""",
    clinical="""
- **लङ्घन** spans fasting, fluid restriction, exercise and elimination — comparable to intermittent fasting, gut rest in acute gastroenteritis, and exercise prescription. Its "proper" signs (appetite returns, clean tongue, lightness) are practical end-points.
- **Excess लङ्घन** (joint pain, cough, dry mouth, weakness, giddiness, loss of strength) resembles starvation, dehydration and electrolyte imbalance — fasting must be dosed.
- **बृंहण** ≈ nutritional rehabilitation in under-nutrition, convalescence and cachexia; overdoing it causes obesity.
- **स्तम्भन** ≈ antidiarrhoeal and haemostatic measures; **स्वेदन** ≈ thermotherapy.""",
    exam=dict(
        weight="षडुपक्रम and the 10 types of लङ्घन are asked nearly every year (5–10 marks); MCQs on definitions and द्रव्य गुण.",
        long=["Describe षडुपक्रम with definitions, द्रव्य गुण, indications and सम्यक्/अति लक्षण (च. सू. २२).", "Describe लङ्घन — types, indications by बल, सम्यक् and अतियोग लक्षण."],
        short=["Ten types of लङ्घन", "सम्यक् लङ्घन लक्षण", "स्तम्भन", "Why उपक्रम are only six"],
        viva=["Define लङ्घन per Charaka.", "Which लङ्घन for the strong with heavy दोष?", "Name the four संशुद्धि.", "Opposite of रूक्षण?"],
    ),
    q=[
        ("'यत् किञ्चिल्लाघवकरं देहे' — परिभाषा", ["लङ्घन", "रूक्षण", "स्वेदन", "स्तम्भन"], 0, "च. सू. २२/९"),
        ("लङ्घन के भेद", ["१०", "६", "४", "८"], 0, "चतुष्प्रकारा संशुद्धिः … व्यायामश्चेति — च. सू. २२/१८"),
        ("अति बृंहण का परिणाम", ["अति स्थौल्य", "कार्श्य", "ग्लानि", "भ्रम"], 0, "स्थौल्यमति चात्यर्थबृंहिते — च. सू. २२/३८"),
        ("उपक्रमों की संख्या छः से अधिक क्यों नहीं होती — उपमा", ["दोष तीन से अधिक नहीं", "रस छः", "ऋतु छः", "धातु सात"], 0, "षट्त्वं तु नातिवर्तन्ते त्रित्वं वातादयो यथा — च. सू. २२/४३"),
    ],
    mistakes=["Treating लङ्घन as fasting only. उपवास is one of ten forms; शोधन, पाचन, व्यायाम, आतप and मारुत are also लङ्घन.",
              "Pairing स्नेहन with स्वेदन as opposites. The opposite pairs are लङ्घन–बृंहण, रूक्षण–स्नेहन, स्वेदन–स्तम्भन.",
              "Giving उपवास to a strong patient with heavy दोष. Charaka advises **संशुद्धि** for them; उपवास suits अल्प-बल disease."],
))

# ------------------------------------------------------------ Su 23 सन्तर्पणीय
NOTES.append(dict(
    ch=23, slug="santarpaniya-adhyaya", unit="Paper I · Topic 11 — Cha.Su.23 Santarpaneeya Adhyaya · term 1",
    title="सन्तर्पणीयाध्याय (diseases of over-nutrition and under-nutrition)",
    glance="""
सन्तर्पण (over-nourishment) — habitual unctuous, sweet, heavy, slimy food, new grain and wine, marshy and aquatic meat, dairy, jaggery and flour products in excess, with no exercise and much day sleep — causes सन्तर्पणजन्य रोग: प्रमेह, पिडका, कोठ, कण्डू, पाण्डु, ज्वर, कुष्ठ, आमदोष, मूत्रकृच्छ्र, अतिस्थौल्य, शोफ and others.
Their remedy is अपतर्पण: वमन, विरेचन, रक्तमोक्षण, व्यायाम, उपवास, धूम, स्वेद, and many formulations (मुस्तादि, त्र्यूषणादि, सक्तु-मन्थ).
अपतर्पण (under-nourishment) causes the opposite set — loss of body, अग्नि, बल, वर्ण, ओज, शुक्र and मांस, with वात diseases — remedied by सन्तर्पण, quick for sudden loss, slow for chronic wasting.
The chapter ends with tarpana drinks (मन्थ) that nourish at once.""",
    objectives=[
        "List the निदान of सन्तर्पणजन्य रोग and name the diseases.",
        "Describe the अपतर्पण measures and key formulations for them.",
        "List the अपतर्पणजन्य रोग and their सन्तर्पण चिकित्सा.",
        "Explain why sudden and chronic depletion are treated differently.",
    ],
    terms=[
        ("सन्तर्पण", "over-nourishing / nourishing therapy", "च. सू. २३/३"),
        ("अपतर्पण", "depletion / reducing therapy", "च. सू. २३/२६"),
        ("आनूप, वारिज मांस", "meat of marshy and aquatic animals", "च. सू. २३/३"),
        ("गौडिक, पैष्टिक", "jaggery and flour preparations", "च. सू. २३/४"),
        ("प्रमीलक", "drowsy stupor", "च. सू. २३/७"),
        ("उल्लेखन", "emesis", "च. सू. २३/८"),
        ("मन्थ", "drink of roasted flour stirred in liquid", "च. सू. २३/३६–३९"),
        ("सद्यःक्षीण / चिरक्षीण", "suddenly / chronically depleted", "च. सू. २३/३१"),
    ],
    core=f"""
### 4.1 सन्तर्पणजन्य रोग

{sh(23, "3-4", "जो [व्यक्ति] स्निग्ध, मधुर, गुरु और पिच्छिल [आहार], नए अन्न, नए मद्य, आनूप और जलचर मांस, गोरस [दूध-दही], गुड़ के और पिसे अन्न के [पदार्थों] से अत्यधिक मात्रा में तर्पण करता है, चेष्टा [श्रम] से द्वेष करता है और दिवास्वप्न, शय्या और आसन के सुख में लगा रहता है —")}

{sh(23, "5-7", "उसको सन्तर्पण के कारण होने वाले रोग उत्पन्न होते हैं — प्रमेह, पिडका, कोठ, कण्डू, पाण्डु रोग, ज्वर, कुष्ठ, आमदोष, मूत्रकृच्छ्र, अरोचक, तन्द्रा, क्लैब्य, अतिस्थौल्य, आलस्य, शरीर का भारीपन, इन्द्रियों और स्रोतसों का लेप, बुद्धि का मोह, प्रमीलक, शोथ — और ऐसे ही अन्य [रोग], यदि शीघ्र प्रतिकार न किया जाए।")}

{sh(23, "8", "वहाँ उल्लेखन [वमन], विरेचन, रक्तमोक्षण, व्यायाम, उपवास, धूम और स्वेदन प्रशस्त हैं।")}

- Also: अभया with honey, mostly रूक्ष food, चूर्ण-प्रदेह; formulations like त्रिफला-आरग्वध-पाठा-सप्तपर्ण… decoction (२३/१०–११), मुस्तादि रस (२३/१२–१३), उद्वर्तन (२३/१४), तक्र-अरिष्ट (२३/१७), and the सक्तु yoga with व्योष, विडङ्ग, त्रिफला etc. which cures प्रमेह, प्लीहा, पाण्डु, शोफ, हृद्रोग, क्रिमि, श्वित्र, स्थौल्य (२३/१९–२४).

{sh(23, "25", "नित्य व्यायाम करने वाला, [पिछला भोजन] पचने पर खाने वाला, यव और गोधूम का भोजन करने वाला [मनुष्य] सन्तर्पण से उत्पन्न दोषों और स्थौल्य से मुक्त हो जाता है।")}

{box("key", "Three lifestyle cures for over-nutrition in one line (२३/२५): **व्यायाम + जीर्णाशन (eat only after digestion) + यव-गोधूम**.")}

### 4.2 अपतर्पणजन्य रोग

{sh(23, "27-29", "देह, अग्नि, बल, वर्ण, ओज, शुक्र और मांस का क्षय, ज्वर, कास का अनुबन्ध, पार्श्वशूल, अरोचक, श्रोत्र-दौर्बल्य, उन्माद, प्रलाप, हृदय-व्यथा, मल-मूत्र का रुकना, जाँघ-ऊरु-त्रिक में शूल, पर्व-अस्थि-सन्धि में भेदन, और अन्य वातज रोग तथा ऊर्ध्ववात आदि — ये सब अपतर्पण से उत्पन्न होते हैं।")}

{sh(23, "30-31", "उनकी औषध विद्वानों ने फिर सन्तर्पण ही बताई है — जो तत्काल समर्थ हो या अभ्यास [लगातार सेवन] से। सद्यःक्षीण [अचानक क्षीण हुआ] तर्पण से शीघ्र ही पुष्ट हो जाता है, परन्तु चिरक्षीण सन्तर्पण के अभ्यास के बिना पुष्ट नहीं होता।")}

- सन्तर्पण measures (२३/३२–३५): मांसरस, पय, घृत, स्नान, बस्ति, अभ्यङ्ग, तर्पण drinks; the चिरक्षीण must be built up slowly, respecting देह, अग्नि, दोष, भैषज्य, मात्रा and काल.

{sh(23, "36", "सत्तू, मदिरा, मधु और शर्करा — यह तर्पण है; [इसे] पिए …", lines=["सक्तवो मदिरा क्षौद्रं शर्करा चेति तर्पणम्"], part=True)}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> सन्तर्पण (excess) → प्रमेह · स्थौल्य · कुष्ठ · पाण्डु · आमदोष … → treat by **अपतर्पण** (शोधन · व्यायाम · उपवास · यव-गोधूम)
> अपतर्पण (deficit) → धातुक्षय · वातरोग · ऊर्ध्ववात … → treat by **सन्तर्पण** (सद्यःक्षीण fast · चिरक्षीण slow)""",
    clinical="""
- **सन्तर्पणजन्य रोग ≈ diseases of over-nutrition**: type 2 diabetes (प्रमेह), obesity, skin infections and itching, fatty liver, sedentary-lifestyle disease. The causes — sweets, dairy excess, refined flour, alcohol, no exercise, day sleep — are the modern risk factors of metabolic syndrome.
- The cure line "exercise, eat after digestion, barley and wheat" mirrors lifestyle therapy for prediabetes (physical activity, meal discipline, whole grains).
- **अपतर्पणजन्य रोग ≈ under-nutrition / starvation**: wasting, low immunity, fatigue, constipation, neuropathic pains.
- "Sudden loss → quick refeeding, chronic loss → slow refeeding" parallels modern caution about **refeeding syndrome** in chronic malnutrition.""",
    exam=dict(
        weight="Frequent 5-mark questions: सन्तर्पणजन्य रोग and चिकित्सा; अपतर्पणजन्य रोग; MCQs on यव-गोधूम and सद्यःक्षीण vs चिरक्षीण.",
        long=["Describe सन्तर्पणजन्य and अपतर्पणजन्य रोग with their चिकित्सा (च. सू. २३)."],
        short=["Causes of सन्तर्पणजन्य रोग", "सद्यःक्षीण vs चिरक्षीण", "Lifestyle advice in च. सू. २३/२५", "तर्पण मन्थ"],
        viva=["Name four सन्तर्पणजन्य रोग.", "Which grains are advised for the over-nourished?", "Is प्रमेह a सन्तर्पण or अपतर्पण disease?", "Name four अपतर्पणजन्य रोग."],
    ),
    q=[
        ("सन्तर्पणजन्य रोग है", ["प्रमेह", "ऊर्ध्ववात", "पार्श्वशूल", "श्रोत्रदौर्बल्य"], 0, "च. सू. २३/५"),
        ("सन्तर्पणकृत दोषों से मुक्ति के लिए आहार", ["यव और गोधूम", "माष और तिल", "नवान्न और गुड़", "दधि और मांस"], 0, "यवगोधूमभोजनः — च. सू. २३/२५"),
        ("चिरक्षीण किससे पुष्ट होता है?", ["सन्तर्पण के अभ्यास से", "एक बार तर्पण से", "लङ्घन से", "वमन से"], 0, "नर्ते सन्तर्पणाभ्यासाच्चिरक्षीणस्तु पुष्यति — च. सू. २३/३१"),
        ("सन्तर्पणजन्य रोगों में प्रशस्त नहीं", ["दिवास्वप्न", "उल्लेखन", "रक्तमोक्षण", "व्यायाम"], 0, "च. सू. २३/४, ८"),
    ],
    mistakes=["Putting ज्वर only in one list. ज्वर appears in **both** — सन्तर्पणज (२३/५) and अपतर्पणज (२३/२७); read the company of symptoms.",
              "Refeeding the chronically wasted patient fast. Charaka says चिरक्षीण needs **अभ्यास** — slow, regular सन्तर्पण.",
              "Writing मधुमेह alone; the text says प्रमेह (all twenty types) among सन्तर्पणज रोग."],
))

# ------------------------------------------------------------ Su 24 विधिशोणितीय
NOTES.append(dict(
    ch=24, slug="vidhishonitiya-adhyaya", unit="Paper I · Topic 12 — Cha.Su.24 Vidhishoniteeya Adhyaya · term 1",
    title="विधिशोणितीयाध्याय (pure and vitiated रक्त; मद, मूर्च्छा, सन्न्यास)",
    glance="""
Blood formed by विधि (proper regimen of place, season, diet and habit) is pure and gives strength, colour, happiness and life — प्राण follows शोणित.
Hot, sharp, salty, sour, pungent food, wine, curd, sesame oil, incompatible food, day sleep after heavy meals, anger, sun and fire, suppressing vomiting, and the nature of शरत् vitiate it and cause शोणितज रोग (मुखपाक, विसर्प, रक्तपित्त, विद्रधि, कुष्ठ, वातरक्त …).
These are treated with रक्तपित्तहर क्रिया, विरेचन, उपवास and रक्तस्रावण.
Signs of दोष-vitiated and pure blood are given.
When दोष block the channels of रक्त, रस and संज्ञा, they cause मद, मूर्च्छा and सन्न्यास — each stronger than the last; सन्न्यास is an emergency.""",
    objectives=[
        "State how शुद्ध रक्त forms and why it matters.",
        "List the causes of रक्तदुष्टि and the शोणितज रोग.",
        "Describe the treatment of शोणितज रोग including रक्तमोक्षण.",
        "Differentiate vāta-, pitta- and kapha-vitiated blood from pure blood.",
        "Describe मद, मूर्च्छा and सन्न्यास — सम्प्राप्ति, लक्षण and चिकित्सा.",
    ],
    terms=[
        ("शोणित / रक्त / रुधिर", "blood", "च. सू. २४/३"),
        ("विधि", "proper regimen", "च. सू. २४/३"),
        ("शोणितज रोग", "diseases of vitiated blood", "च. सू. २४/११–१६"),
        ("रक्तमोक्षण / स्रावण", "bloodletting", "च. सू. २४/१८–१९"),
        ("मद", "intoxication-like state", "च. सू. २४/२७"),
        ("मूर्च्छा", "fainting", "च. सू. २४/२७"),
        ("सन्न्यास", "coma", "च. सू. २४/४३–४४"),
        ("संज्ञावह स्रोतस्", "channels carrying consciousness", "च. सू. २४/२५"),
    ],
    core=f"""
### 4.1 Pure blood

{sh(24, "3-4", "विधि से उत्पन्न शोणित प्राणियों में शुद्ध होता है — [यह विधि] देश, काल, ओक [अभ्यास] और सात्म्य की है, जो [पहले] कही गई है। वह शुद्ध रुधिर प्राणी को बल, वर्ण, सुख और आयु से युक्त करता है, क्योंकि प्राण शोणित का अनुसरण करता है।")}

### 4.2 Causes and diseases of vitiated blood

{sh(24, "5", "दूषित, बहुत तीक्ष्ण और उष्ण मद्यों तथा वैसे ही अन्य [पेयों] से, अति लवण, क्षार, अम्ल और कटु [पदार्थों] से —", part=True)}

- Further causes (२४/६–१०): कुलत्थ, माष, निष्पाव, तिलतैल; पिण्डालु, मूलक; aquatic, marshy and burrowing animals; दधि, अम्ल, मस्तु, सुरा; विरुद्ध, decaying food; sleeping by day after liquid, unctuous, heavy food; overeating, anger, sun and fire, suppressing vomiting, untimely bloodletting; fatigue, injury, heat, indigestion, अध्यशन; and the nature of शरत् ऋतु.

{sh(24, "11-12", "तब अलग-अलग प्रकार के शोणितज रोग उत्पन्न होते हैं — मुखपाक, अक्षिराग, नाक और मुख की दुर्गन्ध, गुल्म, उपकुश, विसर्प, रक्तपित्त, प्रमीलक, विद्रधि, रक्तमेह, प्रदर और वातशोणित।")}

- Also (२४/१३–१६): वैवर्ण्य, अग्निसाद, पिपासा, गुरुगात्रता, सन्ताप, दौर्बल्य, अरुचि, शिरोरुक्, अन्न-विदाह, तिक्त-अम्ल उद्गार, क्रोध, बुद्धि-सम्मोह, लवणास्यता, स्वेद, दुर्गन्ध, मद, कम्प, स्वरक्षय, तन्द्रा, निद्राधिक्य, तमःप्रवेश, कण्डू, अरुः, कोठ, पिडका, कुष्ठ, चर्मदल. Diseases that do not yield to शीत-उष्ण, स्निग्ध-रूक्ष measures are रक्तज (२४/१७).

{sh(24, "18", "शोणित-रोगों में रक्तपित्त-नाशक क्रिया, विरेचन, उपवास और शोणित का स्रावण करे।")}

{sh(24, "19", "बल और दोष के प्रमाण के अनुसार, अथवा रक्त की शुद्धि [होने तक], अथवा आशय [रोग का स्थान] देखकर, प्राणी का रुधिर निकाले।", lines=["बलदोषप्रमाणाद्वा विशुद्ध्या रुधिरस्य वा", "रुधिरं स्रावयेज्जन्तोराशयं प्रसमीक्ष्य वा"])}

### 4.3 Vitiated vs pure blood

{sh(24, "20", "वात से [दूषित] रक्त अरुण आभा वाला, विशद, झागदार और पतला होता है; पित्त से पीला-काला, और उष्णता के कारण देर से जमता है।")}

{sh(24, "22", "तपे हुए सोने और इन्द्रगोप [बीरबहूटी] जैसे रंग का, कमल और आलता [लाक्षा] के समान, और गुञ्जाफल के समान रंग वाले शोणित को विशुद्ध जानो।")}

| | Colour | Consistency |
|---|---|---|
| वात | अरुण | thin, frothy, विशद |
| पित्त | पीत-असित | clots slowly |
| कफ | slightly pale | slimy, stringy, thick |
| शुद्ध | like gold, इन्द्रगोप, lotus, लाक्षा, गुञ्जा | — |

{sh(24, "24", "जिसका वर्ण और इन्द्रियाँ प्रसन्न हैं, जो इन्द्रिय-विषयों की इच्छा रखता है, जिसकी पाचन-शक्ति और वेग अबाधित हैं, जो सुखी और पुष्टि-बल से युक्त है — उस पुरुष को विशुद्ध रक्त वाला कहते हैं।", lines=["प्रसन्नवर्णेन्द्रियमिन्द्रियार्थानिच्छन्तमव्याहतपक्तृवेगम्", "विशुद्धरक्तं पुरुषं वदन्ति"], part=True)}

### 4.4 मद, मूर्च्छा, सन्न्यास

{sh(24, "25-27", "जब मलिन आहार का सेवन करने वाले, रज और मोह से आवृत आत्मा वाले [व्यक्ति] के रक्तवाही, रसवाही और संज्ञावाही स्रोतसों को कुपित मल अलग-अलग या एक साथ रोककर ठहर जाते हैं, तब रोग उत्पन्न होते हैं — उन्हें विचक्षण [वैद्य] मद, मूर्च्छा और सन्न्यास जाने; हेतु, लक्षण और शान्ति [चिकित्सा] में इनका बल उत्तरोत्तर अधिक होता है।")}

- मद by दोष (२४/३०–३३): वातज — fast, broken, rambling speech, unsteady movement; पित्तज — angry, harsh, quarrelsome; कफज — little, incoherent speech, drowsy; सन्निपातज — all. Also मद from wine, poison and blood (२४/३४).
- मूर्च्छा by दोष (२४/३५–४१): वात sees blue/black/red sky and recovers fast; पित्त sees red/yellow, sweats and has burning; कफ sees cloud-like dark sky, wakes slowly; सन्निपात like अपस्मार but without the frothing.

{sh(24, "43-44", "अत्यन्त बलवान् मल वाणी, देह और मन की चेष्टा को रोककर, प्राणायतन [हृदय] में आश्रित होकर दुर्बल प्राणी को सन्न्यस्त [अचेत] कर देते हैं। सन्न्यास से ग्रस्त वह मनुष्य लकड़ी के समान, मृत के समान हो जाता है, और तत्काल फल देने वाली क्रियाओं के बिना शीघ्र प्राणों से अलग हो जाता है।")}

{sh(24, "45", "जैसे गहरे जल में डूबते हुए पात्र को बुद्धिमान् [व्यक्ति] तल तक पहुँचने से पहले ही शीघ्र पकड़ लेता है, वैसे ही सन्न्यास से पीड़ित [रोगी] को [तुरन्त पकड़े — चिकित्सा करे]।")}

- Emergency measures (२४/४६–५०): अञ्जन, अवपीड, धूम, प्रधमन नस्य, pricking with needles, burning, pulling hair, biting, आत्मगुप्ता rubbing, strong wine, मातुलुङ्ग juice with शुण्ठी, सौवर्चल, हिङ्गु — until consciousness returns.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> विधि → शुद्ध रक्त → बल · वर्ण · सुख · आयु (प्राण follows शोणित)
> दुष्ट रक्त → शोणितज रोग → रक्तपित्तहर क्रिया · विरेचन · उपवास · रक्तमोक्षण
> मद < मूर्च्छा < सन्न्यास (बल उत्तरोत्तर अधिक) — सन्न्यास = emergency""",
    clinical="""
- **शोणितज रोग** list (skin eruptions, erysipelas-like विसर्प, bleeding disorders, abscess, gout-like वातरक्त, haematuria) spans dermatology, haematology and inflammatory disease.
- **रक्तमोक्षण** survives in modern medicine as therapeutic phlebotomy (polycythaemia, haemochromatosis) and leech therapy in plastic surgery; it is not used for most of these conditions today.
- **Pure blood** colour comparisons (bright red, lac, gunja) suggest well-oxygenated arterial blood; dark or frothy blood is described in disease.
- **मद → मूर्च्छा → सन्न्यास** ≈ altered sensorium → syncope → coma. सन्न्यास is a medical emergency; the classical stimulating measures are historical — today follow ABC, glucose check and Glasgow Coma Scale.""",
    exam=dict(
        weight="Short notes: शुद्ध रक्त लक्षण, शोणितज रोग, मद-मूर्च्छा-सन्न्यास difference; MCQs on शरत् as cause and the drowning-pot simile.",
        long=["Describe रक्त — formation by विधि, causes and diseases of रक्तदुष्टि, and चिकित्सा (च. सू. २४).", "Differentiate मद, मूर्च्छा and सन्न्यास with their treatment."],
        short=["विशुद्ध रक्त and विशुद्ध रक्त पुरुष", "Doshic types of मूर्च्छा", "सन्न्यास चिकित्सा"],
        viva=["Which season naturally vitiates रक्त?", "Which is strongest — मद, मूर्च्छा or सन्न्यास?", "Colour of वात-vitiated blood?", "What does 'प्राणः शोणितं ह्यनुवर्तते' mean?"],
    ),
    q=[
        ("मद, मूर्च्छा, सन्न्यास में बल", ["उत्तरोत्तर अधिक", "समान", "उत्तरोत्तर कम", "निश्चित नहीं"], 0, "यथोत्तरं बलाधिक्यम् — च. सू. २४/२७"),
        ("विशुद्ध शोणित का वर्ण", ["इन्द्रगोप जैसा", "श्याव", "पीतासित", "ईषत्पाण्डु"], 0, "तपनीयेन्द्रगोपाभम् — च. सू. २४/२२"),
        ("'दुर्गेऽम्भसि मज्जद्भाजनम्' उपमा", ["सन्न्यास", "मद", "मूर्च्छा", "अपस्मार"], 0, "च. सू. २४/४५"),
        ("पित्त-दुष्ट रक्त", ["पीतासित, देर से जमने वाला", "अरुण, फेनिल", "पिच्छिल, तन्तुमत्", "गुञ्जाफल वर्ण"], 0, "च. सू. २४/२०"),
    ],
    mistakes=["Saying सन्न्यास recovers on its own like मूर्च्छा. Charaka: मूर्च्छा may pass by itself (२४/४२), but सन्न्यास kills quickly without immediate treatment.",
              "Forgetting शरत् ऋतु as a natural cause of रक्तदुष्टि (शरत्कालस्वभाव, २४/१०).",
              "Writing 'pink, frothy' for pure blood. Frothy, thin, reddish blood is **वात**-vitiated."],
))

# ------------------------------------------------------------ Su 25 यज्जःपुरुषीय
NOTES.append(dict(
    ch=25, slug="yajjahpurushiya-adhyaya", unit="Paper I · Topic 13 — Cha.Su.25 Yajjapurusheeya Adhyaya · term 1",
    title="यज्जःपुरुषीयाध्याय (origin of man and disease; हिताहार; अग्र्य संग्रह)",
    glance="""
A council of sages debates "from what is the पुरुष born, and from what his diseases?" — answers include आत्मा, सत्त्व (मन), रस, षड्धातु, माता-पिता, कर्म, स्वभाव, प्रजापति and काल.
पुनर्वसु ends the debate: truth is hard to reach by clinging to a side; the very factors whose सम्पत् (wholesome state) produces man produce disease in their विपत्.
The decisive answer is हिताहारोपयोग — wholesome diet alone makes man grow; unwholesome diet causes disease. हित is what keeps धातु in balance and restores balance.
Food is analysed in many ways, with the best and worst items of each class.
The chapter's famous अग्र्य संग्रह names about 150 "best-in-class" items (अन्न is best for sustaining life, हरीतकी for पथ्य, आमलक for वयःस्थापन …) and ends with 84 आसव.""",
    objectives=[
        "Summarise the views in the यज्जःपुरुषीय debate and पुनर्वसु's conclusion.",
        "Define हित and अहित आहार.",
        "Explain why हिताहार alone is the cause of growth and अहिताहार of disease.",
        "Recall high-yield अग्र्य (best-in-class) items.",
        "Define पथ्य and state the number of आसव.",
    ],
    terms=[
        ("यज्ज", "born from what", "च. सू. २५/६"),
        ("राशि पुरुष", "the person as an aggregate (आत्मा, इन्द्रिय, मन, अर्थ)", "च. सू. २५/४"),
        ("पक्षसंश्रय", "clinging to a side in debate", "च. सू. २५/२६"),
        ("हिताहार", "wholesome food", "च. सू. २५/३१, ३३"),
        ("अग्र्य", "the best of its class", "च. सू. २५/४०"),
        ("पथ्य", "wholesome, that which does not harm the channels", "च. सू. २५/४५"),
        ("आसव", "fermented preparation", "च. सू. २५/४९–५०"),
        ("वयःस्थापन", "maintaining youth", "च. सू. २५/४०"),
    ],
    core=f"""
### 4.1 The debate

{sh(25, "4", "आत्मा, इन्द्रिय, मन और [इन्द्रिय-]अर्थों का जो यह राशि पुरुष कहलाता है, उसकी और रोगों की पूर्व-उत्पत्ति के निश्चय के विषय में —", part=True)}

| Sage | Proposed origin |
|---|---|
| पारीक्षि मौद्गल्य | आत्मा |
| शरलोमा | सत्त्व (मन) |
| वार्योविद | रस |
| हिरण्याक्ष | षड्धातु (पाँच महाभूत + आत्मा) |
| कौशिक | माता-पिता |
| भद्रकाप्य | कर्म |
| भरद्वाज | स्वभाव |
| काङ्कायन | प्रजापति |
| भिक्षु आत्रेय | काल |

{sh(25, "26", "इस प्रकार विवाद करते हुए ऋषियों से पुनर्वसु ने यह कहा — ऐसा मत कहो; पक्ष का आश्रय लेने से तत्त्व [सत्य] कठिनता से प्राप्त होता है।")}

{sh(25, "29", "जिन भावों की सम्पत् [समुचित अवस्था] मनुष्य को उत्पन्न करती है, उन्हीं की विपत् [विकृति] अनेक प्रकार के रोगों को उत्पन्न करती है।")}

### 4.2 हिताहार — the deciding factor

{sh(25, "31", "भगवान् आत्रेय ने उससे कहा — हित आहार का सेवन ही एकमात्र पुरुष की वृद्धि करने वाला है, और अहित आहार का सेवन रोग का कारण है।")}

{sh(25, "33", "भगवान् आत्रेय ने कहा — हे अग्निवेश, जो आहार-द्रव्य सम शरीर-धातुओं को प्रकृति में स्थित रखता है और विषम [धातुओं] को सम करता है, उसे हित जानो; इसके विपरीत अहित है। यह हित-अहित का लक्षण अपवाद-रहित है।", lines=["यदाहारजातमग्निवेश! समांश्चैव शरीरधातून् प्रकृतौ स्थापयति विषमांश्च समीकरोतीत्येतद्धितं विद्धि, विपरीतं त्वहितमिति", "इत्येतद्धिताहितलक्षणमनपवादं भवति"])}

- आहार is one by nature; then divided by source (स्थावर/जङ्गम), effect, way of taking (पान, अशन, भक्ष्य, लेह्य), रस (6), गुण (20) and endless combinations (२५/३६).
- Best and worst of each class (२५/३८–३९): लोहितशालि best of शूकधान्य, मुद्ग of शमीधान्य, आन्तरिक्ष जल of waters, सैन्धव of salts, जीवन्ती of शाक, एण of meats, लाव of birds, गोधा of burrowers, रोहित of fish, गोघृत of ghees, गोक्षीर of milks, तिल तैल of plant oils, द्राक्षा of fruits, शर्करा of sugarcane products; यवक, माष, वर्षा-नादेय जल, ऊषर लवण, सर्षप शाक, गोमांस etc. are the worst.

### 4.3 अग्र्य संग्रह (best-in-class)

{sh(25, "40", "अन्न वृत्ति [जीवन-यापन] करने वालों में श्रेष्ठ है, जल आश्वासन देने वालों में, दूध जीवनीयों में, मांस बृंहणीयों में, रस [मांसरस] तर्पणीयों में, लवण अन्न-द्रव्य में रुचि उत्पन्न करने वालों में, अम्ल हृद्यों में …", lines=["अन्नं वृत्तिकराणां श्रेष्ठम्, उदकमाश्वासकराणां", "क्षीरं जीवनीयानां, मांसं बृंहणीयानां, रसस्तर्पणीयानां, लवणमन्नद्रव्यरुचिकराणाम्, अम्लं हृद्यानां"], part=True)}

{sh(25, "40", "… आमलक वयःस्थापनों में, हरीतकी पथ्यों में … समय पर भोजन आरोग्य करने वालों में, तृप्ति आहार-गुणों में, वेग-सन्धारण अनारोग्य करने वालों में …", lines=["आमलकं वयःस्थापनानां, हरीतकी पथ्यानाम्", "कालभोजनमारोग्यकराणां, तृप्तिराहारगुणानां, वेगसन्धारणमनारोग्यकराणां"], part=True)}

{sh(25, "40", "… ज्वर रोगों में, कुष्ठ दीर्घ रोगों में, राजयक्ष्मा रोग-समूहों में, प्रमेह अनुषङ्गी [बार-बार लौटने वाले] रोगों में, जलौका अनुशस्त्रों में, बस्ति तन्त्रों [चिकित्साओं] में …", lines=["ज्वरो रोगाणां, कुष्ठं दीर्घरोगाणां, राजयक्ष्मा रोगसमूहानां, प्रमेहोऽनुषङ्गिणां, जलौकसोऽनुशस्त्राणां, बस्तिस्तन्त्राणां"], part=True)}

{box("mem", "Top-asked अग्र्य: अन्न (वृत्तिकर) · जल (आश्वासकर) · क्षीर (जीवनीय) · आमलक (वयःस्थापन) · हरीतकी (पथ्य) · ब्रह्मचर्य (आयुष्य) · कालभोजन (आरोग्यकर) · वेगसन्धारण (अनारोग्यकर) · ज्वर (रोग) · कुष्ठ (दीर्घरोग) · राजयक्ष्मा (रोगसमूह) · प्रमेह (अनुषङ्गी) · जलौका (अनुशस्त्र) · बस्ति (तन्त्र) · हिमवान् (औषधिभूमि) · मरुभूमि (आरोग्यदेश) · अनूप (अहितदेश) · विषाद (रोगवर्धन) · अनशन (आयुह्रासकर).")}

### 4.4 पथ्य and the आसव

{sh(25, "45", "जो पथ [स्रोतसों] से अलग न हो [उन्हें हानि न करे], और जो मन को प्रिय कहा गया है, वह पथ्य है; जो अप्रिय और अपथ्य है, उसे निश्चित रूप से [पथ्य] न माने।")}

- Food acts differently with मात्रा, काल, क्रिया, भूमि, देह, दोष — so हित depends on these too (२५/४६–४७).

{sh(25, "50", "मन, शरीर, अग्नि और बल देने वाले, अनिद्रा, शोक और अरुचि का नाश करने वाले और हर्ष देने वाले श्रेष्ठ आसवों की यह संख्या चौरासी कही गई है।", lines=["मनःशरीराग्निबलप्रदानामस्वप्नशोकारुचिनाशनानाम्", "संहर्षणानां प्रवरासवानामशीतिरुक्ता चतुरुत्तरैषा"])}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> पुरुष & रोग — origin? आत्मा · सत्त्व · रस · षड्धातु · माता-पिता · कर्म · स्वभाव · प्रजापति · काल
> पुनर्वसु: सम्पत् → पुरुष · विपत् → रोग  ⇒  **हिताहार → वृद्धि, अहिताहार → रोग**
> हित = keeps सम धातु सम + makes विषम सम | आसव 84""",
    clinical="""
- "Wholesome diet alone grows the person; unwholesome diet causes disease" matches the modern view of diet as the leading modifiable risk factor for non-communicable disease (Global Burden of Disease studies).
- The अग्र्य list reads like a classical formulary of drugs of choice; several items have modern evidence (e.g. आमलक as an antioxidant-rich fruit, leech therapy for venous congestion), but most are traditional claims.
- **वेगसन्धारण as the top cause of ill-health** and **कालभोजन as health-giving** fit modern advice on not holding urine/stool and on regular meal timing (chrononutrition).
- पुनर्वसु's rejection of single-cause dogma matches the multifactorial model of disease.""",
    exam=dict(
        weight="Very high yield for MCQs: अग्र्य items (5–10 MCQs possible). Short notes: हिताहित लक्षण, यज्जःपुरुषीय debate; long question on हिताहार.",
        long=["Describe the यज्जःपुरुषीय debate and पुनर्वसु's conclusion; define हित and अहित आहार.", "Write the अग्र्य संग्रह with examples."],
        short=["हिताहित लक्षण", "पथ्य", "Best and worst of each आहार वर्ग", "84 आसव"],
        viva=["Who proposed काल as the origin?", "Best for वयःस्थापन?", "Which is called the best of अनुशस्त्र?", "Which disease is best among रोगसमूह?"],
    ),
    q=[
        ("वयःस्थापनों में श्रेष्ठ", ["आमलक", "हरीतकी", "अमृता", "मधुक"], 0, "आमलकं वयःस्थापनानाम् — च. सू. २५/४०"),
        ("अनुशस्त्रों में श्रेष्ठ", ["जलौका", "क्षार", "अग्नि", "बस्ति"], 0, "जलौकसोऽनुशस्त्राणाम् — च. सू. २५/४०"),
        ("आसवों की संख्या", ["८४", "८०", "६४", "१०८"], 0, "अशीतिरुक्ता चतुरुत्तरैषा — च. सू. २५/५०"),
        ("'हिताहारोपयोग एक एव पुरुषवृद्धिकरः' — वक्ता", ["आत्रेय", "भद्रकाप्य", "काङ्कायन", "वामक"], 0, "तमुवाच भगवानात्रेयः — च. सू. २५/३१"),
    ],
    mistakes=["Writing हरीतकी as best for वयःस्थापन. **आमलक** is वयःस्थापन-श्रेष्ठ; हरीतकी is पथ्य-श्रेष्ठ.",
              "Writing 'बस्ति is best of अनुशस्त्र'. बस्ति is best of **तन्त्र** (treatments); जलौका is best of अनुशस्त्र.",
              "Attributing 'कर्म' to भरद्वाज. भद्रकाप्य proposed कर्म; भरद्वाज proposed स्वभाव."],
))

# ------------------------------------------------------------ Su 26 आत्रेयभद्रकाप्यीय
NOTES.append(dict(
    ch=26, slug="atreyabhadrakapyiya-adhyaya", unit="Paper I · Topic 14 — Cha.Su.26 Atreyabhadrakaapyeeya Adhyaya · term 1",
    title="आत्रेयभद्रकाप्यीयाध्याय (रस, गुण, विपाक, वीर्य, प्रभाव and विरुद्ध आहार)",
    glance="""
A gathering of sages in चैत्ररथ forest debates the number of रस (tastes) — one, two, three … up to countless; आत्रेय settles it at six: मधुर, अम्ल, लवण, कटु, तिक्त, कषाय, whose source is water.
Each रस arises from the dominance of particular महाभूत; their combinations make 63 and, with अनुरस, countless.
The chapter defines the 10 परादि गुण, the actions and excess-effects of each रस, three विपाक, two (or eight) वीर्य, and प्रभाव — the special action not explained by रस, वीर्य and विपाक.
It ends with विरुद्ध आहार (incompatible food): 18 kinds of virodha, the diseases it causes, and its remedy.
This chapter is the classical foundation of द्रव्यगुण.""",
    objectives=[
        "State आत्रेय's conclusion on the number and source of रस.",
        "Give the महाभूत composition of each रस.",
        "Describe विपाक (3) and वीर्य (2 / 8), and the moment each is perceived.",
        "Define प्रभाव with examples.",
        "Define विरुद्ध आहार, list its types and the diseases it causes.",
    ],
    terms=[
        ("रस", "taste", "च. सू. २६/९"),
        ("अनुरस", "secondary taste", "च. सू. २६/२८"),
        ("परादि गुण", "the ten pharmaceutical properties (पर, अपर, युक्ति …)", "च. सू. २६/२९–३५"),
        ("विपाक", "post-digestive taste / effect", "च. सू. २६/५८"),
        ("वीर्य", "potency", "च. सू. २६/६४–६५"),
        ("प्रभाव", "specific action", "च. सू. २६/६७"),
        ("निपात", "contact with the tongue", "च. सू. २६/६६"),
        ("अधिवास", "stay in the body", "च. सू. २६/६६"),
        ("विरुद्ध आहार", "incompatible food", "च. सू. २६/८५–८७"),
    ],
    core=f"""
### 4.1 Six रस

{sh(26, "9", "भगवान् आत्रेय पुनर्वसु ने कहा — रस छः ही हैं: मधुर, अम्ल, लवण, कटु, तिक्त और कषाय। इन छः रसों की योनि [उत्पत्ति-स्थान] जल है …", lines=["षडेव रसा इत्युवाच भगवानात्रेयः पुनर्वसुः, मधुराम्ललवणकटुतिक्तकषायाः", "तेषां षण्णां रसानां योनिरुदकं"], part=True)}

- Other sages' views (२६/८): भद्रकाप्य — one रस; शाकुन्तेय — two (छेदनीय, उपशमनीय); पूर्णाक्ष — three; हिरण्याक्ष — four; कुमारशिरा भरद्वाज — five; वायोर्विद — six; निमि — seven; बडिश — eight; काङ्कायन — countless.

{sh(26, "40", "इन छः रसों में सोम [जल] गुण की अधिकता से मधुर रस, पृथ्वी और अग्नि की अधिकता से अम्ल, जल और अग्नि की अधिकता से लवण, वायु और अग्नि की अधिकता से कटु, वायु और आकाश की अधिकता से तिक्त, और वायु तथा पृथ्वी की अधिकता से कषाय होता है।", lines=["तेषां षण्णां रसानां सोमगुणातिरेकान्मधुरो रसः, पृथिव्यग्निभूयिष्ठत्वादम्लः, सलिलाग्निभूयिष्ठत्वाल्लवणः, वाय्वग्निभूयिष्ठत्वात् कटुकः, वाय्वाकाशातिरिक्तत्वात्तिक्तः, पवनपृथिवीव्यतिरेकात् कषाय इति"], part=True)}

| रस | महाभूत | दोष effect |
|---|---|---|
| मधुर | जल (सोम) | ↓ वात-पित्त, ↑ कफ |
| अम्ल | पृथ्वी + अग्नि | ↓ वात, ↑ पित्त-कफ |
| लवण | जल + अग्नि | ↓ वात, ↑ पित्त-कफ |
| कटु | वायु + अग्नि | ↓ कफ, ↑ वात-पित्त |
| तिक्त | वायु + आकाश | ↓ पित्त-कफ, ↑ वात |
| कषाय | वायु + पृथ्वी | ↓ पित्त-कफ, ↑ वात |

- 57 combinations of two or more रस + 6 single = 63 (२६/१४–२४); with अनुरस the variety is countless (२६/२३).

### 4.2 विपाक

{sh(26, "58", "कटु, तिक्त और कषाय [रसों] का विपाक प्रायः कटु होता है; अम्ल अम्ल में पकता है, और मधुर तथा लवण मधुर में।")}

{sh(26, "61-62", "कटु विपाक शुक्र-नाशक, मल-मूत्र को बाँधने वाला और वातकारक है; मधुर विपाक मल-मूत्र को निकालने वाला और कफ-शुक्र-वर्धक है; अम्ल विपाक पित्तकारक, मल-मूत्र निकालने वाला और शुक्र-नाशक है। इनमें मधुर [विपाक] गुरु है, कटु और अम्ल इसके विपरीत [लघु] हैं।")}

### 4.3 वीर्य and प्रभाव

{sh(26, "64-65", "कुछ [आचार्य] वीर्य को आठ प्रकार का मानते हैं — मृदु, तीक्ष्ण, गुरु, लघु, स्निग्ध, रूक्ष, उष्ण और शीत; कुछ दो प्रकार का — शीत और उष्ण। जिससे जो क्रिया की जाती है वह वीर्य है; वीर्य के बिना कुछ नहीं होता, सब क्रिया वीर्य से ही होती है।")}

{sh(26, "66", "रस द्रव्यों के निपात [जिह्वा पर पड़ने] पर, विपाक कर्म की परिणति से, और वीर्य [शरीर में] अधिवास से लेकर निपात तक जाना जाता है।")}

{sh(26, "67", "जहाँ रस, वीर्य और विपाक की समानता दिखती है, फिर भी कर्मों में विशेषता होती है — वह उस [द्रव्य] का प्रभाव कहा गया है।")}

{sh(26, "69", "विष को जो विषघ्न कहा गया है, वहाँ प्रभाव कारण है; और जो ऊर्ध्व [वमन] और अनुलोम [विरेचन] करने वाला है, वह भी प्रभाव से ही प्रभावित है।")}

- Example (२६/६८): चित्रक and दन्ती are both कटु, उष्ण, कटु-विपाक, yet दन्ती purges — that is प्रभाव. Order of strength when all are equal (२६/७२–७३): रस < विपाक < वीर्य < प्रभाव.

### 4.4 विरुद्ध आहार

{sh(26, "85", "जो कोई भी आहार-द्रव्य दोष को उत्क्लिष्ट करके शरीर से बाहर नहीं निकालता, वह सब अहित के लिए होता है।")}

{sh(26, "86-87", "और जो देश, काल, अग्नि, मात्रा, सात्म्य, वात आदि [दोष], संस्कार, वीर्य, कोष्ठ, अवस्था, क्रम, परिहार, उपचार, पाक, संयोग, हृत् [रुचि], सम्पत् और विधि से विरुद्ध है — वह हितकर नहीं है।")}

{sh(26, "102-103", "षण्ढता, अन्धता, विसर्प, जलोदर, विस्फोट, उन्माद, भगन्दर, मूर्च्छा, मद, आध्मान, गलग्रह, पाण्डु रोग, आमविष, किलास, कुष्ठ, ग्रहणी रोग, शोथ, अम्लपित्त, ज्वर, पीनस, सन्तान-दोष और मृत्यु का भी कारण विरुद्ध अन्न को बताते हैं।")}

{sh(26, "106", "सात्म्य होने से, अल्प मात्रा से, तथा दीप्ताग्नि, तरुण, स्निग्ध, व्यायामी और बलवान् व्यक्तियों में विरुद्ध [आहार] निष्फल हो जाता है।")}

- Examples (२६/८१–८४, ८८–१०१): fish with milk (विरुद्ध वीर्य), honey + ghee in equal quantity, heated honey, कांस्य-stored ghee for ten days, milk with sour items, hot water after honey.
- Remedy (२६/१०५): वमन, विरेचन, शमन, and prior प्रयोग of opposing (संशमन) drugs.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> रस (निपात) → विपाक (कर्मनिष्ठा) → वीर्य (अधिवास → निपात) → प्रभाव (अचिन्त्य)
> विपाक: मधुर (मधुर, लवण) · अम्ल (अम्ल) · कटु (कटु, तिक्त, कषाय)
> वीर्य: 2 (शीत, उष्ण) or 8 · strength: प्रभाव > वीर्य > विपाक > रस
> विरुद्ध: 18 — देश · काल · अग्नि · मात्रा · सात्म्य · दोष · संस्कार · वीर्य · कोष्ठ · अवस्था · क्रम · परिहार · उपचार · पाक · संयोग · हृत् · सम्पत् · विधि""",
    clinical="""
- The **रस-महाभूत** scheme is a classical model; modern taste science recognises sweet, sour, salty, bitter and umami, with pungency (chemesthesis) and astringency as tactile sensations — a partial overlap.
- **विपाक** has no direct modern equivalent; it is sometimes compared with the metabolic end-effects of food (e.g. effects on stool, urine, fertility).
- **प्रभाव** resembles drug-specific receptor actions that cannot be predicted from general chemical class.
- **विरुद्ध आहार** overlaps with modern food–food and food–drug interactions, food allergy and food safety (e.g. heated honey forming HMF, reheated or improperly stored food), though most classical pairs are not tested clinically.""",
    exam=dict(
        weight="One of the most important chapters for both SA2 and द्रव्यगुण: रस-महाभूत, विपाक, वीर्य, प्रभाव and विरुद्ध आहार — long questions and many MCQs.",
        long=["Describe रस — number, महाभूत composition, and the debate of च. सू. २६.", "Describe विपाक, वीर्य and प्रभाव with Charaka's examples.", "Define विरुद्ध आहार, its 18 types and diseases."],
        short=["त्रिविध विपाक", "प्रभाव", "विरुद्ध आहार — any five examples", "रस-वीर्य-विपाक-प्रभाव bala"],
        viva=["Source (योनि) of रस?", "Mahabhuta of तिक्त?", "Vipaka of लवण?", "How is वीर्य perceived?"],
    ),
    q=[
        ("रसों की योनि", ["उदक", "पृथ्वी", "अग्नि", "आकाश"], 0, "तेषां षण्णां रसानां योनिरुदकम् — च. सू. २६/९"),
        ("लवण रस का विपाक", ["मधुर", "अम्ल", "कटु", "लवण"], 0, "स्वादुर्मधुरं लवणस्तथा — च. सू. २६/५८"),
        ("तिक्त रस के महाभूत", ["वायु + आकाश", "वायु + अग्नि", "जल + अग्नि", "वायु + पृथ्वी"], 0, "वाय्वाकाशातिरिक्तत्वात्तिक्तः — च. सू. २६/४०"),
        ("'विषं विषघ्नम्' — कारण", ["प्रभाव", "वीर्य", "विपाक", "रस"], 0, "च. सू. २६/६९"),
    ],
    mistakes=["Writing कषाय = पृथ्वी + जल. Charaka: कषाय = **वायु + पृथ्वी** (पवनपृथिवीव्यतिरेकात्).",
              "Saying लवण has लवण विपाक. Only three विपाक exist; लवण → **मधुर** विपाक.",
              "Confusing the 63 रस-combinations with the 62 दोष-भेद of च. सू. १७."],
))

# ------------------------------------------------------------ Su 27 अन्नपानविधि
NOTES.append(dict(
    ch=27, slug="annapanavidhi-adhyaya", unit="Paper I · Topic 15 — Cha.Su.27 Annapaana vidhi Adhyaya · term 1",
    title="अन्नपानविधि अध्याय (food and drink — twelve वर्ग, अनुपान, गुरु-लाघव)",
    glance="""
Food of good colour, smell, taste and touch, taken by the rules, is called the प्राण (life) of living beings; it fuels the अन्तराग्नि (inner fire), strengthens the mind and nourishes the धातु.
To teach what is wholesome, Charaka groups all foods into twelve वर्ग (शूकधान्य … आहारयोगी) and describes each item by रस, वीर्य, विपाक and प्रभाव.
Natural actions of common items are listed (water moistens, salt liquefies, honey binds, ghee oleates, milk enlivens, meat nourishes …).
अनुपान (after-drink) is chosen opposite to the food's qualities and by दोष.
गुरु-लाघव (heaviness) depends on चर, शरीरावयव, स्वभाव, धातु, क्रिया, लिङ्ग, प्रमाण, संस्कार and मात्रा; finally, all worldly and spiritual life rests on अन्न.""",
    objectives=[
        "Explain why अन्न is called प्राण.",
        "Name the twelve आहार वर्ग and the best item of the main वर्ग.",
        "State the स्वभाव कर्म of common foods.",
        "Define अनुपान, choose it by दोष, and state its benefits and contraindications.",
        "List the factors that decide गुरु-लाघव and the role of मात्रा and अग्नि.",
    ],
    terms=[
        ("अन्नपान", "food and drink", "च. सू. २७/३"),
        ("अन्तराग्नि", "digestive fire", "च. सू. २७/३, ३४२"),
        ("वर्ग", "food group", "च. सू. २७/६–७"),
        ("शूकधान्य", "awned cereals (rice, wheat, barley)", "च. सू. २७/६"),
        ("शमीधान्य", "pulses / legumes", "च. सू. २७/६"),
        ("कृतान्न", "cooked preparations", "च. सू. २७/७"),
        ("आहारयोगी", "condiments and adjuncts (oils, spices, salts)", "च. सू. २७/७"),
        ("अनुपान", "drink taken after food", "च. सू. २७/३१९"),
        ("गुरु / लघु", "heavy / light to digest", "च. सू. २७/३३१–३४१"),
    ],
    core=f"""
### 4.1 अन्न is प्राण

{sh(27, "3", "इष्ट वर्ण, गन्ध, रस और स्पर्श वाले, विधि से विहित अन्नपान को कुशल [विद्वान्] प्राणियों का प्राण कहते हैं, क्योंकि [इसका] फल प्रत्यक्ष दिखता है; वह अन्तराग्नि का ईंधन है; वह सत्त्व [मन] को बल देता है …", lines=["इष्टवर्णगन्धरसस्पर्शं विधिविहितमन्नपानं प्राणिनां प्राणिसञ्ज्ञकानां प्राणमाचक्षते कुशलाः, प्रत्यक्षफलदर्शनात्", "तदिन्धना ह्यन्तरग्नेः स्थितिः", "तत्सत्त्वमूर्जयति"], part=True)}

{sh(27, "4", "… लवण विष्यन्दन करता है, क्षार पचाता है, मधु जोड़ता है, सर्पि स्नेहन करता है, दूध जीवन देता है, मांस बृंहण करता है, मांसरस प्रीणन करता है …", lines=["लवणं विष्यन्दयति, क्षारः पाचयति, मधु सन्दधाति, सर्पिः स्नेहयति, क्षीरं जीवयति, मांसं बृंहयति, रसः प्रीणयति"], part=True)}

### 4.2 Twelve वर्ग

{sh(27, "6-7", "शूकधान्य, शमीधान्य, मांस, शाक, फल पर आश्रित, हरित, मद्य, अम्बु [जल], गोरस और इक्षुविकार के वर्ग — ये दस, और दो अन्य वर्ग कृतान्न और आहारयोगी के — [इन बारह का] रस, वीर्य, विपाक और प्रभाव से वर्णन करते हैं।")}

| # | वर्ग | Best / note |
|---|---|---|
| 1 | शूकधान्य | रक्तशालि best of शालि (२७/११) |
| 2 | शमीधान्य | मुद्ग best |
| 3 | मांस | 8 groups by habitat (प्रसह, भूमिशय, आनूप, वारिशय, वारिचर, जाङ्गल, विष्किर, प्रतुद) |
| 4 | शाक | जीवन्ती best |
| 5 | फल | मृद्वीका best |
| 6 | हरित | आर्द्रक, लशुन, पलाण्डु … |
| 7 | मद्य | सुरा, आसव … |
| 8 | जल | आन्तरिक्ष (rain) water best |
| 9 | गोरस | गोक्षीर, घृत best |
| 10 | इक्षुविकार | शर्करा, मधु |
| 11 | कृतान्न | पेया, विलेपी, मण्ड, यूष … |
| 12 | आहारयोगी | तैल, शुण्ठी, पिप्पली, मरिच, हिङ्गु, लवण … |

### 4.3 अनुपान

{sh(27, "319", "जो पेय आहार के गुणों से विपरीत हो, वह [अनुपान रूप में] इष्ट है; और अन्न-अनुपान वह है जो धातुओं के अविरोधी देखा गया हो।", lines=["यदाहारगुणैः पानं विपरीतं तदिष्यते", "अन्नानुपानं धातूनां दृष्टं यन्न विरोधि च"])}

{sh(27, "321", "वात में स्निग्ध और उष्ण [अनुपान] प्रशस्त है, पित्त में मधुर और शीतल, कफ में रूक्ष और उष्ण, और क्षय में मांसरस सबसे श्रेष्ठ है।", lines=["स्निग्धोष्णं मारुते शस्तं पित्ते मधुरशीतलम्", "कफेऽनुपानं रूक्षोष्णं क्षये मांसरसः परम्"])}

{sh(27, "326", "उचित रूप से लिया गया हितकर अनुपान मनुष्य को शीघ्र तृप्त करता है, आहार को सुख से पचाता है और आयु तथा बल के लिए होता है।", lines=["अनुपानं हितं युक्तं तर्पयत्याशु मानवम्", "सुखं पचति चाहारमायुषे च बलाय च"])}

- Benefits (२७/३२५): अनुपान nourishes, pleases, energises, gives fullness, breaks hard masses, softens, aids digestion, spreads the food.
- Not to drink water after food (२७/३२७–३२८): those with ऊर्ध्वजत्रु वात disorders, हिक्का, श्वास, कास, and singers, speakers and students — it stays in the throat and chest and washes off the protective स्नेह.

### 4.4 गुरु-लाघव and the अग्नि

- Heaviness depends on चर (habitat), शरीरावयव (part of the animal), स्वभाव (मुद्ग light, माष heavy), धातु, क्रिया, लिङ्ग (female lighter), प्रमाण, संस्कार and मात्रा (२७/३३१–३४१).

{sh(27, "342", "बल, आरोग्य, आयु और प्राण अग्नि में प्रतिष्ठित हैं; अग्नि अन्नपान रूपी ईंधन से जलती है, अन्यथा बुझ जाती है।", lines=["बलमारोग्यमायुश्च प्राणाश्चाग्नौ प्रतिष्ठिताः", "अन्नपानेन्धनैश्चाग्निर्ज्वलति व्येति चान्यथा"])}

{sh(27, "349-350", "अन्न प्राणियों का प्राण है, अन्न के लिए ही संसार दौड़ता है; वर्ण, प्रसन्नता, अच्छा स्वर, जीवन, प्रतिभा, सुख, तुष्टि, पुष्टि, बल और मेधा — सब अन्न में प्रतिष्ठित है।", lines=["प्राणाः प्राणभृतामन्नमन्नं लोकोऽभिधावति", "वर्णः प्रसादः सौस्वर्यं जीवितं प्रतिभा सुखम्", "तुष्टिः पुष्टिर्बलं मेधा सर्वमन्ने प्रतिष्ठितम्"])}

{box("mem", "Anupana by दोष: **वात → स्निग्ध-उष्ण · पित्त → मधुर-शीत · कफ → रूक्ष-उष्ण · क्षय → मांसरस**.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 12 वर्ग: शूकधान्य · शमीधान्य · मांस · शाक · फल · हरित · मद्य · जल · गोरस · इक्षुविकार · कृतान्न · आहारयोगी
> अनुपान = opposite of the food's गुण, not opposed to धातु
> अन्न → अग्नि (ईंधन) → बल · आरोग्य · आयु · प्राण""",
    clinical="""
- The twelve वर्ग are an early **food-group system**, comparable to modern dietary guidelines grouping cereals, pulses, meat, vegetables, fruit, dairy, sugars, oils and condiments.
- "Light vs heavy" (मुद्ग vs माष, rice vs wheat) aligns with digestibility and gastric emptying; the advice to eat heavy food in small quantity and light food to satiety fits portion control.
- अनुपान rules — warm water after fatty meals, no large water intake for those with chronic cough or voice strain — are practical; the evidence base is traditional.
- "Bala, health and life rest on agni" is a classical idea; modern nutrition links digestive capacity and appetite with outcomes in the elderly and the sick.""",
    exam=dict(
        weight="Short notes and MCQs: twelve वर्ग, अनुपान by दोष, best items, गुरु-लाघव factors; long question on अन्नपानविधि rarely as a whole.",
        long=["Describe the twelve आहार वर्ग and the principles of अनुपान (च. सू. २७)."],
        short=["अनुपान — definition, types by दोष, benefits", "Factors of गुरु-लाघव", "Why अन्न is प्राण", "Best items of the main वर्ग"],
        viva=["How many वर्ग in अन्नपानविधि?", "अनुपान in क्षय?", "Who should not drink water after food?", "Best शूकधान्य?"],
    ),
    q=[
        ("अन्नपानविधि में आहार-वर्गों की संख्या", ["१२", "१०", "८", "१६"], 0, "दश द्वौ चापरौ वर्गौ — च. सू. २७/६–७"),
        ("क्षय में श्रेष्ठ अनुपान", ["मांसरस", "उष्ण जल", "मधु-जल", "तक्र"], 0, "क्षये मांसरसः परम् — च. सू. २७/३२१"),
        ("पित्त में अनुपान", ["मधुर-शीतल", "स्निग्ध-उष्ण", "रूक्ष-उष्ण", "अम्ल-उष्ण"], 0, "पित्ते मधुरशीतलम् — च. सू. २७/३२१"),
        ("'सर्पिः स्नेहयति, क्षीरं …'", ["जीवयति", "बृंहयति", "प्रीणयति", "सन्दधाति"], 0, "क्षीरं जीवयति — च. सू. २७/४"),
    ],
    mistakes=["Counting ten वर्ग. There are **twelve** — कृतान्न and आहारयोगी are the last two.",
              "Saying अनुपान should resemble the food. Charaka: it should be **opposite** to the food's गुण yet not opposed to the धातु.",
              "Giving water after meals to singers and patients of कास-श्वास; Charaka forbids it (२७/३२७–३२८)."],
))

# ------------------------------------------------------------ Su 28 विविधाशितपीतीय
NOTES.append(dict(
    ch=28, slug="vividhashitapitiya-adhyaya", unit="Paper I · Topic 16 — Cha.Su.28 Vividhashitapeeteeya Adhyaya · term 1",
    title="विविधाशितपीतीयाध्याय (आहार परिणाम, धातुपोषण, धातुप्रदोषज विकार, प्रज्ञापराध)",
    glance="""
Food eaten, drunk, licked and chewed (अशित, पीत, लीढ, खादित), digested by the अन्तराग्नि and the धातु-ऊष्मा, nourishes the whole body: धातु feed on धातु.
Digestion splits food into प्रसाद (रस, the essence) and किट्ट (मल); प्रसाद feeds the seven धातु and ओज, किट्ट feeds स्वेद, मूत्र, पुरीष, दोष and the body's मल.
Even a person on wholesome food can fall ill from काल-विपर्यय, प्रज्ञापराध and असात्म्य इन्द्रियार्थ.
The chapter lists diseases of each vitiated धातु (रस … शुक्र), इन्द्रिय, स्नायु and मल, with their lines of treatment, and the movement of दोष between कोष्ठ and शाखा.
It ends on the wise vs the foolish: the wise eat what is wholesome after examination; प्रज्ञापराध leads to the five unwholesome pursuits.""",
    objectives=[
        "Describe आहार परिणाम into प्रसाद and किट्ट and what each nourishes.",
        "Explain why disease can occur despite हिताहार.",
        "List the diseases of vitiated रस, रक्त, मांस, मेद, अस्थि, मज्जा and शुक्र and their treatment.",
        "Explain the causes of दोष movement from कोष्ठ to शाखा and back.",
        "Explain प्रज्ञापराध and the qualities of a wise person in diet.",
    ],
    terms=[
        ("अशित, पीत, लीढ, खादित", "eaten, drunk, licked, chewed", "च. सू. २८/३"),
        ("प्रसाद", "essence (nutritive part)", "च. सू. २८/४"),
        ("किट्ट / मल", "waste part", "च. सू. २८/४"),
        ("धात्वाहार", "धातु feeding on धातु", "च. सू. २८/३"),
        ("धातुप्रदोषज विकार", "disease from vitiated धातु", "च. सू. २८/९–२२"),
        ("कोष्ठ / शाखा", "trunk alimentary tract / peripheral tissues", "च. सू. २८/३१–३३"),
        ("प्रज्ञापराध", "error of intellect", "च. सू. २८/७, ३९"),
        ("परीक्षक", "the discerning (wise) person", "च. सू. २८/३७"),
    ],
    core=f"""
### 4.1 From food to धातु

{sh(28, "3", "विविध प्रकार का खाया, पिया, चाटा और चबाया हुआ हितकर [आहार], अन्तराग्नि से प्रदीप्त बल वाली अपनी-अपनी ऊष्मा द्वारा ठीक से पचकर … पूरे शरीर को उपचय, बल, वर्ण, सुख और आयु से युक्त करता है और शरीर-धातुओं को बल देता है। धातुएँ धातुओं का ही आहार लेकर प्रकृति में बनी रहती हैं।", lines=["विविधमशितं पीतं लीढं खादितं जन्तोर्हितमन्तरग्निसन्धुक्षितबलेन यथास्वेनोष्मणा सम्यग्विपच्यमानं", "केवलं शरीरमुपचयबलवर्णसुखायुषा योजयति शरीरधातूनूर्जयति च", "धातवो हि धात्वाहाराः प्रकृतिमनुवर्तन्ते"], part=True)}

{sh(28, "4", "उस [पाक] से आहार-प्रसाद नामक रस और मल नामक किट्ट बनता है। किट्ट से स्वेद, मूत्र, पुरीष, वात, पित्त, श्लेष्मा, कान-आँख-नाक-मुख-लोमकूप-प्रजनन के मल और केश, श्मश्रु, लोम, नख आदि अवयव पुष्ट होते हैं। और आहार-रस से रस, रुधिर, मांस, मेद, अस्थि, मज्जा, शुक्र और ओज पुष्ट होते हैं …", lines=["तत्राहारप्रसादाख्यो रसः किट्टं च मलाख्यमभिनिर्वर्तते", "किट्टात् स्वेदमूत्रपुरीषवातपित्तश्लेष्माणः कर्णाक्षिनासिकास्यलोमकूपप्रजननमलाः केशश्मश्रुलोमनखादयश्चावयवाः पुष्यन्ति", "पुष्यन्ति त्वाहाररसाद्रसरुधिरमांसमेदोस्थिमज्जशुक्रौजांसि"], part=True)}

### 4.2 Disease despite wholesome food

{sh(28, "7", "भगवान् आत्रेय ने कहा — हे अग्निवेश, हित आहार लेने वालों को उस [आहार] के कारण रोग नहीं होते; पर केवल हिताहार से ही सब रोगों का भय पार नहीं हो जाता, क्योंकि अहित आहार के बिना भी अन्य रोग-कारण हैं — जैसे काल का विपर्यय, प्रज्ञापराध, और असात्म्य शब्द, स्पर्श, रूप, रस और गन्ध।", lines=["न हिताहारोपयोगिनामग्निवेश! तन्निमित्ता व्याधयो जायन्ते, न च केवलं हिताहारोपयोगादेव सर्वव्याधिभयमतिक्रान्तं भवति", "सन्ति ह्यृतेऽप्यहिताहारोपयोगादन्या रोगप्रकृतयः, तद्यथा- कालविपर्ययः, प्रज्ञापराधः, शब्दस्पर्शरूपरसगन्धाश्चासात्म्या इति"], part=True)}

### 4.3 धातुप्रदोषज विकार

{sh(28, "9-10", "अश्रद्धा, अरुचि, मुख की विरसता, रस-ज्ञान न होना, हृल्लास, गौरव, तन्द्रा, अंगमर्द सहित ज्वर, तम [अँधेरा छाना], पाण्डुता, स्रोतसों का अवरोध, क्लैब्य, अवसाद, कृशता, अग्नि का नाश, असमय झुर्रियाँ और बाल पकना — [ये रस-दोष से होने वाले रोग हैं]।")}

| धातु | Key diseases (२८/९–१९) | Treatment (२८/२५–२८) |
|---|---|---|
| रस | अश्रद्धा, अरुचि, ज्वर, पाण्डु, क्लैब्य, अकाल वली-पलित | सर्व लङ्घन |
| रक्त | कुष्ठ, विसर्प, पिडका, रक्तपित्त, असृग्दर, गुद-मेढ्र-आस्य पाक, प्लीहा, गुल्म, विद्रधि, व्यङ्ग … | as in च. सू. २४ |
| मांस | अधिमांस, अर्बुद, कील, गलशालूक, उपजिह्विका, गलगण्ड … | संशुद्धि, शस्त्र, क्षार, अग्नि |
| मेद | निन्दित प्रमेह-पूर्वरूप (स्थौल्य etc.) | as in च. सू. २१ |
| अस्थि | अध्यस्थि, अधिदन्त, दन्त-अस्थि भेद, केश-लोम-नख-श्मश्रु दोष | पञ्चकर्म, तिक्त क्षीर-घृत बस्ति |
| मज्जा | पर्वरुक्, भ्रम, मूर्च्छा, तमोदर्शन, पर्व-स्थूलमूल अरुंषि | स्वादु-तिक्त अन्न, व्यवाय, व्यायाम, शुद्धि |
| शुक्र | क्लैब्य, अहर्षण, रोगी/क्लीब सन्तान, गर्भपात-स्राव | as मज्जा |

{sh(28, "25", "रस से होने वाले विकारों की सम्पूर्ण औषध लङ्घन है; रक्त से होने वालों की चिकित्सा विधिशोणितीय अध्याय में [कही गई है]।")}

### 4.4 कोष्ठ ⇄ शाखा

{sh(28, "31", "व्यायाम से, ऊष्मा की तीक्ष्णता से, हित [आचरण] न करने से और वायु की द्रुतता से मल [दोष] कोष्ठ से शाखाओं में जाते हैं।")}

{sh(28, "33", "वृद्धि, विष्यन्दन, पाक, स्रोतोमुखों के शोधन और वायु के निग्रह से मल शाखाओं को छोड़कर कोष्ठ में आ जाते हैं।")}

{box("key", "This pair is the rationale for पूर्वकर्म: स्नेह and स्वेद cause विष्यन्दन and वृद्धि, bringing दोष from शाखा to कोष्ठ, from where शोधन removes them.")}

### 4.5 प्रज्ञापराध and the wise eater

{sh(28, "37", "श्रुत [शास्त्र-ज्ञान], बुद्धि, स्मृति, दक्षता, धृति, हित-सेवन, वाणी की शुद्धि, शम और धैर्य — ये परीक्षक [विवेकी पुरुष] में आश्रित रहते हैं।")}

{sh(28, "39", "प्रज्ञापराध से [मनुष्य] पाँच अहित अर्थों [इन्द्रिय-विषयों] का सेवन करता है, वेगों को रोकता है और साहस [अति-श्रम के काम] करता है।", lines=["प्रज्ञापराधाद्ध्यहितानर्थान् पञ्च निषेवते", "सन्धारयति वेगांश्च सेवते साहसानि च"])}

{sh(28, "41", "राग [लोभ] से या अज्ञान से आहार का सेवन न करे; परीक्षा करके हितकर [आहार] खाए, क्योंकि देह आहार से ही उत्पन्न है।")}

- The eight आहारविधि विशेषायतन (प्रकृति, करण, संयोग, राशि, देश, काल, उपयोगसंस्था, उपयोक्ता) are detailed in च. वि. १ (२८/४२ points to them).
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> आहार → अन्तराग्नि + धात्वग्नि → प्रसाद (रस → रक्त → मांस → मेद → अस्थि → मज्जा → शुक्र → ओज) | किट्ट (स्वेद · मूत्र · पुरीष · दोष · केश-नख …)
> Disease despite हिताहार: कालविपर्यय · प्रज्ञापराध · असात्म्य इन्द्रियार्थ
> कोष्ठ → शाखा: व्यायाम · ऊष्म-तैक्ष्ण्य · अहित · वायु-द्रुतता | शाखा → कोष्ठ: वृद्धि · विष्यन्दन · पाक · स्रोतोमुख-शोधन · वायु-निग्रह""",
    clinical="""
- **प्रसाद and किट्ट** parallel absorption of nutrients vs formation of faeces, urine, sweat and other excretions; "धातु feed on धातु" resembles sequential tissue metabolism (a classical model, not a modern pathway).
- **Disease despite good diet** — weather, poor judgement (smoking, alcohol, risky behaviour), and harmful sensory exposure (noise, UV, pollution) are recognised non-dietary risk factors today.
- The **धातुप्रदोषज** table is an early organ-system classification: blood (skin disease, bleeding), muscle (tumours, swellings), bone (dental and nail disorders), marrow (neurological symptoms), शुक्र (infertility, miscarriage).
- प्रज्ञापराध maps onto behavioural risk — the core target of health promotion.""",
    exam=dict(
        weight="High yield: धातुप्रदोषज विकार with चिकित्सा (10 marks), कोष्ठ-शाखा गति causes (5 marks), प्रज्ञापराध; MCQs on रसज treatment = लङ्घन.",
        long=["Describe the धातुप्रदोषज विकार and their चिकित्सा (च. सू. २८).", "Describe आहार परिणाम and the causes of दोष गति between कोष्ठ and शाखा."],
        short=["Causes of disease despite हिताहार", "कोष्ठ से शाखा में दोष गमन के कारण", "प्रज्ञापराध", "मज्जा प्रदोषज विकार"],
        viva=["Treatment of रसज विकार?", "What does किट्ट nourish?", "Name two causes that bring दोष back to कोष्ठ.", "Name the qualities of a परीक्षक."],
    ),
    q=[
        ("रसज विकारों की सम्पूर्ण औषध", ["लङ्घन", "बृंहण", "रक्तमोक्षण", "बस्ति"], 0, "रसजानां विकाराणां सर्वं लङ्घनमौषधम् — च. सू. २८/२५"),
        ("दोषों के शाखा से कोष्ठ में आने का कारण", ["विष्यन्दन", "व्यायाम", "ऊष्मा की तीक्ष्णता", "वायु की द्रुतता"], 0, "च. सू. २८/३३"),
        ("अस्थि-आश्रित व्याधियों की औषध", ["पञ्चकर्म, तिक्त क्षीर-घृत बस्ति", "सर्व लङ्घन", "शस्त्र-क्षार-अग्निकर्म", "केवल रसायन"], 0, "च. सू. २८/२७"),
        ("हिताहार के बावजूद रोग का कारण नहीं है", ["मात्रावत् आहार", "कालविपर्यय", "प्रज्ञापराध", "असात्म्य इन्द्रियार्थ"], 0, "च. सू. २८/७"),
    ],
    mistakes=["Mixing up the causes of दोष gati: व्यायाम, ऊष्मा-तैक्ष्ण्य, अहित and वायु-द्रुतता take दोष **to the शाखा**; वृद्धि, विष्यन्दन, पाक, स्रोतोमुख-शोधन and वायु-निग्रह bring them **back to कोष्ठ**.",
              "Writing ओज as a मल product. ओज is nourished from आहार-रस (प्रसाद), along with the seven धातु.",
              "Thinking हिताहार alone guarantees health. Charaka explicitly denies this (२८/७)."],
))

# ------------------------------------------------------------ Su 29 दशप्राणायतनीय
NOTES.append(dict(
    ch=29, slug="dashapranayataniya-adhyaya", unit="Paper I · Topic 17 — Cha.Su.29 Dashapraanaayataneeya Adhyaya · term 2",
    title="दशप्राणायतनीयाध्याय (दस प्राणायतन, प्राणाभिसर और रोगाभिसर वैद्य)",
    glance="""
Life (प्राण) is lodged in ten seats, the दश प्राणायतन: the two शङ्ख (temples), the three मर्म (heart, bladder, head — per the commentary), कण्ठ (throat), रक्त, शुक्र, ओज and गुद.
A physician who knows these seats, the इन्द्रिय, consciousness and its cause, and the diseases is a **प्राणाभिसर** (one who brings back life).
Physicians are of two kinds: प्राणाभिसर — saviours of life, destroyers of disease; and **रोगाभिसर** — bringers of disease, destroyers of life.
Verse 7 lists the good physician's qualities and, in passing, recaps the whole of सूत्रस्थान chapter by chapter. Verses 8–12 describe the quack (भिषक्छद्मचर) in harsh images; verse 13 bows to the true physician.""",
    objectives=[
        "Enumerate the दश प्राणायतन.",
        "Define प्राणाभिसर and रोगाभिसर वैद्य.",
        "List the qualities of a प्राणाभिसर physician (२९/७).",
        "Describe the features of the quack (भिषक्छद्मचर) and why a patient should avoid him.",
        "Relate the chapter to present-day medical ethics and regulation.",
    ],
    terms=[
        ("प्राणायतन", "seat of life", "च. सू. २९/३"),
        ("शङ्ख", "temple (region of the head)", "च. सू. २९/३"),
        ("मर्मत्रय", "the three vital spots — हृदय, बस्ति, शिर (commentary)", "च. सू. २९/३"),
        ("ओज", "essence of the धातु; vital strength", "च. सू. २९/३"),
        ("प्राणाभिसर", "one who brings back life", "च. सू. २९/४–५"),
        ("रोगाभिसर", "one who brings on disease", "च. सू. २९/५, ८"),
        ("जितहस्त", "skilled of hand (practised)", "च. सू. २९/७, १३"),
        ("भिषक्छद्म", "the disguise of a physician (quackery)", "च. सू. २९/८, १०"),
    ],
    core=f"""
### 4.1 The ten seats of life

{sh(29, "3", "[ज्ञानी] दस आयतन बताते हैं जिनमें प्राण प्रतिष्ठित हैं — दो शङ्ख, तीन मर्म, कण्ठ, रक्त, शुक्र, ओज और गुद।")}

{box("mem", "**शङ्ख ×२ · मर्म ×३ (हृदय-बस्ति-शिर) · कण्ठ · रक्त · शुक्र · ओज · गुद = १०**. The verse says only मर्मत्रय; the names of the three come from the commentary and च. सि. ९.")}

{sh(29, "4", "जो उन [प्राणायतनों], इन्द्रियों, विज्ञान, चेतना के हेतु और रोगों को जानता है, वही विद्वान् प्राणाभिसर कहलाता है।")}

### 4.2 Two kinds of physicians

{sh(29, "5", "हे अग्निवेश, भिषक् दो प्रकार के होते हैं — कुछ प्राणों के अभिसर [लाने वाले] और रोगों के हन्ता [नाशक]; और कुछ रोगों के अभिसर और प्राणों के हन्ता।", lines=["द्विविधास्तु खलु भिषजो भवन्त्यग्निवेश! प्राणानामेकेऽभिसरा हन्तारो रोगाणां, रोगाणामेकेऽभिसरा हन्तारः प्राणानामिति"])}

### 4.3 The प्राणाभिसर physician (२९/७)

{sh(29, "7", "जो कुलीन हैं, जिनका शास्त्र-ज्ञान निर्मल है, जिन्होंने कर्म देखा है, जो दक्ष, शुचि, जितहस्त, जितात्मा, सब उपकरणों से युक्त, सब इन्द्रियों से सम्पन्न, प्रकृति को जानने वाले और प्रतिपत्ति [उचित उपाय] जानने वाले हैं — उन्हें प्राणों का अभिसर और रोगों का हन्ता जानना चाहिए … और जो स्मृति, मति, शास्त्र, युक्ति और ज्ञान से तथा अपने शील-गुणों की अविसंवादिता से [कुशल हैं] और माता-पिता-भाई-बन्धु के समान सब प्राणियों में मैत्री-चित्त रखते हैं — हे अग्निवेश, ऐसे [वैद्य] प्राणों के अभिसर और रोगों के हन्ता होते हैं।", lines=["य इमे कुलीनाः पर्यवदातश्रुताः परिदृष्टकर्माणो दक्षाः शुचयो जितहस्ता जितात्मानः सर्वोपकरणवन्तः सर्वेन्द्रियोपपन्नाः प्रकृतिज्ञाः प्रतिपत्तिज्ञाश्च ते ज्ञेयाः प्राणानामभिसरा हन्तारो रोगाणां", "कुशलाश्च स्मृतिमतिशास्त्रयुक्तिज्ञानस्यात्मनः शीलगुणैरविसंवादनेन च सम्पादनेन सर्वप्राणिषु चेतसो मैत्रस्य मातापितृभ्रातृबन्धुवत्", "एवंयुक्ता भवन्त्यग्निवेश! प्राणानामभिसरा हन्तारो रोगाणामिति"], part=True)}

- The long middle of verse 7 (not quoted) says such physicians are free of doubt about the body, its formation, प्रकृति-विकृति, the four grades of curability, and the निदान-पूर्वरूप-लिङ्ग-उपशय of disease — and then names the contents of सूत्रस्थान 1–30 in order (35 मूल-फल, 4 स्नेह, 5 लवण, 8 मूत्र, 8 क्षीर, 28 यवागू, 600 विरेचन, 500 कषाय, स्वस्थवृत्त, षोडशकल भेषज, 64 उपकल्पना, 48 रोगाधिकरण, 140 नानात्मज व्याधि, 84 आसव, 12 अन्नपान वर्ग, 10 प्राणायतन …). It is the samhita's own table of contents.

### 4.4 The रोगाभिसर — the quack

{sh(29, "8", "इनसे विपरीत [लोग] रोगों के अभिसर और प्राणों के हन्ता हैं — वैद्य के वेश में छिपे, संसार के लिए काँटे समान, नकली [सिक्के] जैसे, जो राजाओं के प्रमाद से राष्ट्रों में घूमते हैं।", lines=["अतो विपरीता रोगाणामभिसरा हन्तारः प्राणानां, भिषक्छद्मप्रतिच्छन्नाः कण्टकभूता लोकस्य प्रतिरूपकसधर्माणो राज्ञां प्रमादाच्चरन्ति राष्ट्राणि"])}

- Their marks (२९/९, outline): showy physician's dress, roaming the streets for work, rushing to any sick person they hear of, loudly praising themselves and repeatedly blaming the physician already treating, winning over the patient's friends, pretending to want little, hiding ignorance by bluster, and leaving when the case fails.
- Similes (२९/१०–१२, outline): like a bird-catcher hiding behind a net (वीतंस); outcasts from श्रुत, दृष्ट, क्रिया, काल and मात्रा — servants of death walking the earth; like snakes that have drunk air — to be avoided by a wise patient.

{sh(29, "13", "जो शास्त्र को जानने वाले, दक्ष, शुचि, कर्म में निपुण, जितहस्त और जितात्मा हैं, उन्हें सदा नमस्कार है।")}

{box("key", "Four pillars recur in the good physician: **शास्त्र (पर्यवदातश्रुत) · कर्म (परिदृष्टकर्मा, जितहस्त) · दाक्ष्य · शौच** — compare the four qualities of the भिषक् in च. सू. ९/६.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> दश प्राणायतन: शङ्ख २ · मर्म ३ · कण्ठ · रक्त · शुक्र · ओज · गुद
> प्राणाभिसर = knows आयतन + इन्द्रिय + विज्ञान + चेतना-हेतु + आमय → saves life, kills disease
> रोगाभिसर = भिषक्छद्म → brings disease, kills life · avoid (२९/१२)
> | Good physician | Quack |
> |---|---|
> | पर्यवदातश्रुत, परिदृष्टकर्मा | श्रुत-दृष्ट-क्रिया-काल-मात्रा से बहिष्कृत |
> | मैत्री to all beings | कर्मलोभ, self-praise, blames others |""",
    clinical="""
- The **ten seats** read like a list of sites where injury quickly threatens life: temples (thin skull over the middle meningeal artery), heart, bladder, head, throat (airway), blood (haemorrhage); शुक्र and ओज are vitality rather than anatomy, and गुद is a classical marma. These are teaching parallels, not exact equivalents.
- The **good physician** list matches modern competency frameworks: knowledge, supervised clinical exposure, procedural skill, hygiene, equipment, sensory fitness, communication and compassion.
- The **quack** section is an early argument for licensing: Charaka blames "the negligence of kings". In India today the NCISM Act 2020 and state registers regulate Ayurveda practice; practising without registration is an offence.""",
    exam=dict(
        weight="Short notes and viva: दश प्राणायतन, two kinds of वैद्य, features of a quack; MCQs on the list of ten.",
        long=["Describe the दश प्राणायतन and the qualities of a प्राणाभिसर वैद्य (च. सू. २९)."],
        short=["दश प्राणायतन", "प्राणाभिसर और रोगाभिसर वैद्य", "भिषक्छद्मचर के लक्षण", "सद्वैद्य के गुण"],
        viva=["Name the ten prāṇāyatana.", "Which three marma are meant by मर्मत्रय?", "What does रोगाभिसर mean?", "To whom does Charaka offer namaskara in this chapter?"],
    ),
    q=[
        ("प्राणायतनों की संख्या", ["१०", "७", "१२", "१०७"], 0, "दशैवायतनान्याहुः — च. सू. २९/३"),
        ("दश प्राणायतन में सम्मिलित नहीं है", ["नाभि", "गुद", "ओज", "कण्ठ"], 0, "शङ्खौ मर्मत्रयं कण्ठो रक्तं शुक्रौजसी गुदम् — च. सू. २९/३"),
        ("'रोगाणामभिसरा हन्तारः प्राणानाम्' — किसके लिए कहा गया?", ["भिषक्छद्मचर (कुवैद्य)", "प्राणाभिसर वैद्य", "परिचारक", "रोगी"], 0, "च. सू. २९/५, ८"),
        ("कुवैद्यों के घूमने का कारण चरक ने बताया", ["राजाओं का प्रमाद", "रोगियों की अधिकता", "शास्त्रों का अभाव", "दुर्भिक्ष"], 0, "राज्ञां प्रमादाच्चरन्ति राष्ट्राणि — च. सू. २९/८"),
    ],
    mistakes=["Listing नाभि among the ten प्राणायतन. Charaka's list is शङ्ख ×2, मर्म ×3, कण्ठ, रक्त, शुक्र, ओज, गुद (२९/३).",
              "Naming the three मर्म as if the verse names them. The verse says only मर्मत्रय; हृदय, बस्ति, शिर is the standard explanation.",
              "Confusing प्राणाभिसर (brings life) with रोगाभिसर (brings disease). The word अभिसर means 'one who draws near / brings'."],
))

# ------------------------------------------------------------ Su 30 अर्थेदशमहामूलीय
NOTES.append(dict(
    ch=30, slug="arthedashamahamuliya-adhyaya", unit="Paper I · Topic 18 — Cha.Su.30 Arthedashamahamooleeya Adhyaya · term 2",
    title="अर्थेदशमहामूलीयाध्याय (हृदय, ओज, दश महामूल धमनी, आयुर्वेद की परिभाषा, प्रयोजन, अष्टाङ्ग)",
    glance="""
Ten great vessels (दश महामूल) are attached to the हृदय, which is also called **महत्** and **अर्थ** — hence the chapter name.
The body with its six parts, विज्ञान, the इन्द्रिय, their five अर्थ, the आत्मा with its गुण, the mind and its objects all rest in the heart, like rafters on the central beam of a house.
The heart is the seat of **पर ओज**; injury to it causes मूर्च्छा, rupture causes death. The ten vessels carry ओज through the body — called धमनी, स्रोतस् and सिरा by their action.
The second half is the summary of the whole तन्त्र: the six best things, the Atharvaveda link, आयु and its synonyms, why it is called आयुर्वेद, its प्रयोजन, why it is शाश्वत, its eight अङ्ग, who should study it and how to examine a physician.""",
    objectives=[
        "Explain why हृदय is called महत् and अर्थ and what rests in it.",
        "Describe the दश महामूल धमनी and the derivation of धमनी, स्रोतस्, सिरा.",
        "Describe पर ओज and the measures to protect heart and ओज.",
        "Define आयुर्वेद and state its प्रयोजन (च. सू. ३०/२३, २६).",
        "Give the three reasons why आयुर्वेद is शाश्वत and list its eight अङ्ग.",
    ],
    terms=[
        ("महामूल", "great-rooted (the ten vessels rooted in the heart)", "च. सू. ३०/३, ८"),
        ("महत् / अर्थ", "synonyms of हृदय", "च. सू. ३०/३, ७"),
        ("षडङ्ग अङ्ग", "the body with six parts (four limbs, trunk, head)", "च. सू. ३०/४"),
        ("गोपानसी / आगारकर्णिका", "rafters / central beam of a house", "च. सू. ३०/५"),
        ("पर ओज", "the superior ओज, seated in the heart", "च. सू. ३०/७"),
        ("धमनी · स्रोतस् · सिरा", "named from ध्मान (pulsing), स्रवण (oozing), सरण (flowing)", "च. सू. ३०/१२"),
        ("आयु", "life — चेतनानुवृत्ति, जीवित, अनुबन्ध, धारि", "च. सू. ३०/२२"),
        ("प्रयोजन", "purpose", "च. सू. ३०/२६"),
        ("शाश्वत", "eternal", "च. सू. ३०/२७"),
        ("अष्टाङ्ग", "eight branches of आयुर्वेद", "च. सू. ३०/२८"),
    ],
    core=f"""
### 4.1 हृदय — महत्, अर्थ, the central beam

{sh(30, "3", "अर्थ [हृदय] में दस महामूल [धमनियाँ] लगी हुई हैं जो महान् फल देने वाली हैं; विद्वान् हृदय को पर्याय से 'महत्' और 'अर्थ' कहते हैं।")}

{sh(30, "4", "छः अङ्गों वाला शरीर, विज्ञान, इन्द्रियाँ, पाँच अर्थ [इन्द्रिय-विषय], गुण सहित आत्मा, चेतस् [मन] और चिन्त्य [मन का विषय] — ये हृदय में आश्रित हैं।")}

{sh(30, "5", "इन भावों की प्रतिष्ठा के लिए हृदय माना जाता है, जैसे विचारक घर की गोपानसियों [कड़ियों] के लिए आगार-कर्णिका [केन्द्रीय धरन] को मानते हैं।")}

{sh(30, "6-7", "उसके उपघात से [व्यक्ति] मूर्च्छा को और भेद से मरण को प्राप्त होता है; क्योंकि जो स्पर्श-विज्ञान [चेतना] को धारण करने वाला है, वह वहीं आश्रित है। वह पर ओज का स्थान है, वहाँ चैतन्य का संग्रह है; इसलिए चिकित्सक हृदय को 'महत्' और 'अर्थ' कहते हैं।")}

### 4.2 The ten महामूल and ओज

{sh(30, "8-9", "उस महान् मूल [हृदय] से दस महामूल मानी गई हैं — ओजोवहा [ओज ले जाने वाली], जो इस शरीर में चारों ओर फैलती हैं। जिस ओज से तृप्त होकर सब देहधारी जीते हैं, जिसके बिना किसी प्राणी का जीवन नहीं टिकता —")}

{sh(30, "10-11", "जो गर्भ का पहला सार है, जो गर्भ-रस से रस [बनकर] फैलता हुआ सबसे पहले हृदय में प्रवेश करता है; जिसके नाश से नाश होता है, जो हृदय में आश्रित धारि है, जो शरीर-रस का स्नेह है और जिसमें प्राण प्रतिष्ठित हैं —")}

{sh(30, "12", "वे [धमनियाँ] उसी [ओज] का फल लिए अनेक प्रकार से फलती-सी हैं, इसलिए महाफला हैं। ध्मान [स्पन्दन] से धमनी, स्रवण से स्रोतस् और सरण से सिरा [कहलाती हैं]।")}

{box("mem", "**ध्मान → धमनी · स्रवण → स्रोतस् · सरण → सिरा** (३०/१२). The witness reads फलन्तीव(ति) — a variant in brackets; the sense is the same.")}

{sh(30, "13-14", "उस महत् [हृदय], उन महामूलाओं और उस ओज की रक्षा करने वाले को विशेष रूप से मन के दुःख-कारणों से बचना चाहिए। जो हृद्य हो, जो ओजस्य हो, जो स्रोतसों को प्रसन्न करे — उसका प्रयत्नपूर्वक सेवन करे, और प्रशम तथा ज्ञान का भी।")}

- The six "best" (३०/१५, outline): अहिंसा — best of प्राणवर्धन; वीर्य — of बलवर्धन; विद्या — of बृंहण; इन्द्रियजय — of नन्दन; तत्त्वावबोध — of हर्षण; ब्रह्मचर्य — of अयन (paths).

### 4.3 आयु and आयुर्वेद

- A physician asked "which Veda?" should declare devotion to the **अथर्ववेद**, since it speaks of चिकित्सा through दान, स्वस्त्ययन, बलि, मङ्गल, होम, नियम, प्रायश्चित्त, उपवास and मन्त्र (३०/२०–२१, outline).
- आयु = चेतनानुवृत्ति, जीवित, अनुबन्ध, धारि — one meaning (३०/२२).

{sh(30, "23", "वह आयु का ज्ञान कराता है, इसलिए आयुर्वेद है। कैसे? — [आयु को] उसके अपने लक्षण से, सुख-असुख से, हित-अहित से और प्रमाण-अप्रमाण से [बताता है]; और क्योंकि वह आयुष्य तथा अनायुष्य द्रव्य, गुण और कर्मों को बताता है, इसलिए भी आयुर्वेद है।", lines=["तदायुर्वेदयतीत्यायुर्वेदः", "कथमिति चेत्? उच्यते- स्वलक्षणतः सुखासुखतो हिताहिततः प्रमाणाप्रमाणतश्च", "यतश्चायुष्याण्यनायुष्याणि च द्रव्यगुणकर्माणि वेदयत्यतोऽप्यायुर्वेदः"], part=True)}

- चतुर्विध आयु (३०/२४, outline): **सुख** (free of disease, young, strong, prosperous) vs **असुख**; **हित** (truthful, benevolent, self-controlled, pursuing धर्म-अर्थ-काम without harming each other) vs **अहित**. प्रमाण of आयु is judged from अरिष्ट (३०/२५; see इन्द्रियस्थान).

{sh(30, "26", "इसका प्रयोजन है — स्वस्थ के स्वास्थ्य की रक्षा और आतुर [रोगी] के विकार का प्रशमन।")}

{sh(30, "27", "यह आयुर्वेद शाश्वत कहा जाता है — अनादि होने से, स्वभाव से सिद्ध लक्षण वाला होने से, और भावों के स्वभाव के नित्य होने से। … इसका लक्षण स्वाभाविक और अकृत्रिम है, जैसा यहाँ पहले अध्याय में कहा गया — जैसे अग्नि की उष्णता, जल की द्रवता।", lines=["सोऽयमायुर्वेदः शाश्वतो निर्दिश्यते, अनादित्वात्, स्वभावसंसिद्धलक्षणत्वात्, भावस्वभावनित्यत्वाच्च", "स्वाभाविकं चास्य लक्षणमकृतकं, यदुक्तमिहाद्येऽध्याये च; यथा- अग्नेरौष्ण्यम्, अपां द्रवत्वम्"], part=True)}

{sh(30, "28", "उस आयुर्वेद के आठ अङ्ग हैं — कायचिकित्सा, शालाक्य, शल्यापहर्तृक, विष-गर-वैरोधिक प्रशमन, भूतविद्या, कौमारभृत्य, रसायन और वाजीकरण।")}

{box("key", "Charaka's order of the अष्टाङ्ग begins with **कायचिकित्सा**; Sushruta's list begins with शल्य. Examiners ask the order.")}

- Who should study (३०/२९, outline): ब्राह्मण for compassion to beings, राजन्य for protection, वैश्य for livelihood — or anyone for धर्म, अर्थ and काम. Treating the virtuous and one's elders is the physician's highest धर्म.
- Examining a physician (३०/३०, outline): ask him about तन्त्र, its अर्थ, स्थान, its अर्थ, अध्याय, its अर्थ, प्रश्न and its अर्थ — eight points, answered वाक्यशः, वाक्यार्थशः, अर्थावयवशः.
- Synonyms (३०/३१): आयुर्वेद, शाखा, विद्या, सूत्र, ज्ञान, शास्त्र, लक्षण, तन्त्र.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> हृदय (महत् · अर्थ) = आगारकर्णिका → षडङ्ग शरीर · विज्ञान · इन्द्रिय · अर्थ ५ · आत्मा · मन · चिन्त्य
> हृदय → पर ओज → दश महामूल (ओजोवहा) → धमनी (ध्मान) · स्रोतस् (स्रवण) · सिरा (सरण)
> उपघात → मूर्च्छा · भेद → मरण
> आयुर्वेद: आयु (सुख-असुख · हित-अहित · प्रमाण) | प्रयोजन: स्वास्थ्यरक्षण + विकारप्रशमन | शाश्वत: अनादि · स्वभावसंसिद्ध · भावस्वभावनित्य
> अष्टाङ्ग: काय · शालाक्य · शल्य · विष · भूतविद्या · कौमारभृत्य · रसायन · वाजीकरण""",
    clinical="""
- **हृदय as seat of consciousness** — modern physiology places consciousness in the brain; but cardiac arrest causes loss of consciousness within seconds, and the classical "injury → मूर्च्छा, rupture → death" fits syncope and cardiac rupture. Treat this as a classical model.
- **Ten vessels from the heart** — compare the great arteries and veins at the base of the heart (aorta, pulmonary trunk, venae cavae, pulmonary veins). The number ten is classical, not anatomical.
- **Protect the heart by avoiding mental distress** (३०/१३) — matches evidence linking chronic stress, depression and anger with coronary heart disease ("broken-heart" takotsubo cardiomyopathy is an acute example).
- **प्रयोजन** — "protect the health of the healthy, cure the sick" — anticipates the preventive + curative dual role of public health; WHO's definition of health is a modern counterpart.""",
    exam=dict(
        weight="High yield: आयुर्वेद definition and प्रयोजन (३०/२३, २६), शाश्वतत्व reasons, अष्टाङ्ग (each 5 marks); हृदय-ओज and दश महामूल (10 marks).",
        long=["Describe हृदय, ओज and the दश महामूल धमनी as given in च. सू. ३०.", "Define आयुर्वेद; explain its प्रयोजन, शाश्वतत्व and अष्टाङ्ग (च. सू. ३०)."],
        short=["पर ओज", "धमनी, स्रोतस्, सिरा — निरुक्ति", "आयुर्वेद शाश्वत क्यों है", "आयुर्वेद का प्रयोजन", "अष्टाङ्ग आयुर्वेद"],
        viva=["Why is the heart called महत्?", "Best of प्राणवर्धन?", "Which Veda does the physician follow?", "Name the first अङ्ग in Charaka's list.", "Name four synonyms of आयु."],
    ),
    q=[
        ("'ध्मानाद्धमन्यः' — धमनी नाम का कारण", ["ध्मान (स्पन्दन)", "स्रवण", "सरण", "वहन"], 0, "च. सू. ३०/१२"),
        ("आयुर्वेद का प्रयोजन", ["स्वस्थ का स्वास्थ्यरक्षण और आतुर का विकारप्रशमन", "केवल रोगनाश", "केवल रसायन", "धर्मार्थकाम"], 0, "च. सू. ३०/२६"),
        ("चरक के अष्टाङ्ग में पहला अङ्ग", ["कायचिकित्सा", "शल्य", "शालाक्य", "कौमारभृत्य"], 0, "च. सू. ३०/२८"),
        ("आयुर्वेद के शाश्वत होने का कारण नहीं है", ["ब्रह्मा द्वारा रचित होना", "अनादित्व", "स्वभावसंसिद्धलक्षणत्व", "भावस्वभावनित्यत्व"], 0, "च. सू. ३०/२७"),
    ],
    mistakes=["Writing that the ten महामूल carry रक्त. Charaka calls them **ओजोवहा** (३०/८).",
              "Giving Sushruta's अष्टाङ्ग order (शल्य first) for Charaka; Charaka starts with कायचिकित्सा (३०/२८).",
              "Saying आयुर्वेद is शाश्वत because Brahma taught it. Charaka's reasons are अनादित्व, स्वभावसंसिद्धलक्षणत्व and भावस्वभावनित्यत्व; only its अवबोध and उपदेश have a beginning (३०/२७)."],
))

# ---------------------------------------------------------------- MCQ sets (q, correct, wrongs, why, ref)
SETS = [
    ("sa2.charaka-sutra.set-1", "संहिता अध्ययन-२ — अभ्यास सेट: चरक सूत्रस्थान १३–२१ (AaptaKosha editorial)", [
        ("स्नेहों में उत्तम स्नेह", "सर्पि (घृत)", ["तैल", "वसा", "मज्जा"], "एषु चैवोत्तमं सर्पिः संस्कारस्यानुवर्तनात् — च. सू. १३/१३", "note.sa2.su13-sneha-adhyaya"),
        ("स्नेह की विचारणाएँ", "२४", ["६४", "६३", "१२"], "चतुर्विंशतिरित्येताः — च. सू. १३/२५", "note.sa2.su13-sneha-adhyaya"),
        ("चरक के अनुसार साग्नि स्वेद के प्रकार", "१३", ["१०", "४", "८"], "स्वेदयन्ति त्रयोदश — च. सू. १४/४०", "note.sa2.su14-sveda-adhyaya"),
        ("शोधन के बाद संसर्जन क्रम का पहला आहार", "पेया", ["विलेपी", "मांसरस", "ओदन"], "च. सू. १५/१६", "note.sa2.su15-upakalpaniya-adhyaya"),
        ("'याभिः क्रियाभिर्जायन्ते शरीरे धातवः समाः' — यह परिभाषा है", "चिकित्सा", ["स्वास्थ्य", "आयुर्वेद", "रसायन"], "च. सू. १६/३४", "note.sa2.su16-chikitsaprabhritiya-adhyaya"),
        ("ओज की गन्ध", "लाजा जैसी", ["मधु जैसी", "दुग्ध जैसी", "कर्पूर जैसी"], "सर्पिर्वर्णं मधुरसं लाजगन्धि — च. सू. १७/७५", "note.sa2.su17-kiyantahshirasiya-adhyaya"),
        ("रोहिणी में अधिकतम जीवन-अवधि", "त्रिरात्र", ["सप्तरात्र", "पक्ष", "एक मास"], "त्रिरात्रं परमं तस्य — च. सू. १८/३६", "note.sa2.su18-trishothiya-adhyaya"),
        ("च. सू. १९ के अनुसार 'महागद'", "अतत्त्वाभिनिवेश", ["उन्माद", "अपस्मार", "सन्न्यास"], "च. सू. १९/४", "note.sa2.su19-ashtodariya-adhyaya"),
        ("नानात्मज कफ विकारों की संख्या", "२०", ["४०", "८०", "१४०"], "विंशतिः श्लेष्मविकाराः — च. सू. २०/१०", "note.sa2.su20-maharoga-adhyaya"),
        ("भूतधात्री निद्रा", "रात्रिस्वभावप्रभवा", ["तमोभवा", "श्लेष्मसमुद्भवा", "आगन्तुकी"], "च. सू. २१/५९", "note.sa2.su21-ashtauninditiya-adhyaya"),
    ]),
    ("sa2.charaka-sutra.set-2", "संहिता अध्ययन-२ — अभ्यास सेट: चरक सूत्रस्थान २२–३० (AaptaKosha editorial)", [
        ("'यत् किञ्चिल्लाघवकरं देहे' — परिभाषा", "लङ्घन", ["रूक्षण", "स्वेदन", "स्तम्भन"], "च. सू. २२/९", "note.sa2.su22-langhanabrimhaniya-adhyaya"),
        ("सन्तर्पणजन्य रोग", "प्रमेह", ["ऊर्ध्ववात", "पार्श्वशूल", "श्रोत्रदौर्बल्य"], "च. सू. २३/५", "note.sa2.su23-santarpaniya-adhyaya"),
        ("मद, मूर्च्छा, सन्न्यास में बल", "उत्तरोत्तर अधिक", ["समान", "उत्तरोत्तर कम", "निश्चित नहीं"], "यथोत्तरं बलाधिक्यम् — च. सू. २४/२७", "note.sa2.su24-vidhishonitiya-adhyaya"),
        ("वयःस्थापनों में श्रेष्ठ", "आमलक", ["हरीतकी", "अमृता", "मधुक"], "आमलकं वयःस्थापनानाम् — च. सू. २५/४०", "note.sa2.su25-yajjahpurushiya-adhyaya"),
        ("'विषं विषघ्नम्' का कारण", "प्रभाव", ["वीर्य", "विपाक", "रस"], "च. सू. २६/६९", "note.sa2.su26-atreyabhadrakapyiya-adhyaya"),
        ("अन्नपानविधि में आहार-वर्ग", "१२", ["१०", "८", "१६"], "च. सू. २७/६–७", "note.sa2.su27-annapanavidhi-adhyaya"),
        ("रसज विकारों की सम्पूर्ण औषध", "लङ्घन", ["बृंहण", "रक्तमोक्षण", "बस्ति"], "रसजानां विकाराणां सर्वं लङ्घनमौषधम् — च. सू. २८/२५", "note.sa2.su28-vividhashitapitiya-adhyaya"),
        ("दश प्राणायतन में सम्मिलित नहीं", "नाभि", ["गुद", "ओज", "कण्ठ"], "शङ्खौ मर्मत्रयं कण्ठो रक्तं शुक्रौजसी गुदम् — च. सू. २९/३", "note.sa2.su29-dashapranayataniya-adhyaya"),
        ("दश महामूल किसका वहन करती हैं?", "ओज", ["रक्त", "रस", "वात"], "ओजोवहाः शरीरेऽस्मिन् विधम्यन्ते समन्ततः — च. सू. ३०/८", "note.sa2.su30-arthedashamahamuliya-adhyaya"),
        ("प्राणवर्धनों में उत्कृष्टतम", "अहिंसा", ["वीर्य", "विद्या", "ब्रह्मचर्य"], "अहिंसा प्राणिनां प्राणवर्धनानामुत्कृष्टतमं — च. सू. ३०/१५", "note.sa2.su30-arthedashamahamuliya-adhyaya"),
    ]),
]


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


N = {s["ch"]: f"note.sa2.su{s['ch']}-{s['slug']}" for s in NOTES}
SETS = globals().get("SETS", [])
LINKS = {f"y2-sa2-{s['ch'] - 12}": [N[s["ch"]]] for s in NOTES}
for i, (sid, _t, _q) in enumerate(SETS):
    LINKS["y2-sa2-1" if i == 0 else "y2-sa2-10"].append(sid)


def set_for(ch):
    if not SETS:
        return None
    return SETS[0][0] if ch <= 21 else SETS[-1][0]


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        title = f"Samhita Adhyayan-2 — चरक सूत्रस्थान {str(spec['ch']).translate(DIGITS)}: {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-SA2",
               "title": title, "body_md": md}
        if set_for(spec["ch"]):
            doc["related"] = {"assessment": set_for(spec["ch"])}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-SA2"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-SA2", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-SA2"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-SA2"], "question_count": len(qs), "order": order}
            entries.append(e)
            by_id[cid] = e

    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y2.json")
    cur = json.load(open(cur_p, encoding="utf8"))
    seen = set()

    def walk(nodes):
        for nd in nodes:
            if nd.get("node_id") in LINKS:
                ids = nd.get("content_ids", [])
                nd["content_ids"] = ids + [x for x in LINKS[nd["node_id"]] if x not in ids]
                seen.add(nd["node_id"])
            walk(nd.get("children", []))

    for s in cur["subjects"]:
        if s["subject_id"] == "AyUG-SA2":
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


main()
