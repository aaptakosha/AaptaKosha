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
  * चरक सूत्र २७ — the carakasamhitaonline text runs words together, so the spacing of the quoted
    lines is taken from Sanskrit Wikisource rev 398649 (sources/charaka.sutra.27.sa-wikisource.json);
    the letters are asserted identical to the carakasamhitaonline witness.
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
            lines = [l for l in (x.strip() for x in re.split(r"[।|]", " ".join(_spaced27(_norm(l)) for l in lines))) if l]
    else:
        if ch == 27:
            lines = [_spaced27(_norm(l)) for l in lines]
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
    extra = "; line spacing of चरक सूत्र २७ follows Sanskrit Wikisource" if ch == 27 else ""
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
