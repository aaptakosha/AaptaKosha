#!/usr/bin/env python3
"""AyUG-SW (Swasthavritta evam Yoga) study notes 01-25 + 3 MCQ sets of 10.

One note per NCISM y2 unit (Paper I units 1-10, Paper II units 11-25). Follows
docs/CONTENT_RULES.md: English explanations, Sanskrit terms in Devanagari with the meaning in
brackets on first use, Hindi अनुवाद for every shloka, 🩺 modern public-health boxes kept apart
from the classical text.

Shloka sources — every quoted line is asserted to occur verbatim (spacing and danda marks aside)
in a saved witness before the note is written:
  * चरक सूत्र १, ५, ६, ९, ११ — the samhita files in this repo (their verse labels are used)
  * चरक सूत्र ७, ८, २१, २५; विमान १, ३, ८; चिकित्सा १ — carakasamhitaonline.com, Sanskrit lines only:
    scripts/fixes/sources/charaka.*.carakasamhitaonline.json (verse numbers as tagged there)
  * चरक सूत्र २६, २७, २८ — Sanskrit Wikisource rev 398649 (witness tags चसं-१,N.n)
  * अष्टाङ्गहृदय सूत्र २, ३, ४ — the samhita files in this repo
  * सुश्रुत सूत्र १५ — Sanskrit Wikisource rev 75779: sources/sushruta.sutra.15.sa-wikisource.json
  * सुश्रुत सूत्र १ — Sanskrit Wikisource: sources/sushruta.sutra.01.sa-wikisource.json (prose numbering as in the witness)
  * पातञ्जल योगसूत्र १–३ — Sanskrit Wikisource: sources/yogasutra.pada1-3.sa-wikisource.json
  * हठयोगप्रदीपिका २ — Sanskrit Wikisource rev 408379: sources/hathayogapradipika.02.sa-wikisource.json
Modern public-health facts are standard textbook / WHO / MoHFW material written from general
knowledge; figures that change (rates, targets) are marked "verify against the latest ..." rather
than stated as current. AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-sw-notes.py
"""
import json, os, random, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:;,\-–/()\[\]'!0-9०-९]", "", t)


def _j(p):
    return json.load(open(p, encoding="utf8"))


def _repo(rel):
    return " ".join(v["sanskrit"] for v in _j(os.path.join(DATA, "samhita", rel + ".json"))["verses"])


def _lines(f):
    return " ".join(_j(os.path.join(SRC, f))["lines"])


def _verses(f):
    return " ".join(v["sanskrit"] for v in _j(os.path.join(SRC, f))["verses"])


_W = {
    "ca1": _repo("charaka/charaka.sutra.01"),
    "ca5": _repo("charaka/charaka.sutra.05"),
    "ca9": _repo("charaka/charaka.sutra.09"),
    "ca6": _repo("charaka/charaka.sutra.06"),
    "ca11": _repo("charaka/charaka.sutra.11"),
    "ca7": _lines("charaka.sutra.07.carakasamhitaonline.json"),
    "ca8": _lines("charaka.sutra.08.carakasamhitaonline.json"),
    "ca21": _lines("charaka.sutra.21.carakasamhitaonline.json"),
    "ca25": _lines("charaka.sutra.25.carakasamhitaonline.json"),
    "ca26": _verses("charaka.sutra.26.sa-wikisource.json"),
    "ca27": _verses("charaka.sutra.27.sa-wikisource.json"),
    "ca28": _verses("charaka.sutra.28.sa-wikisource.json"),
    "vi1": _lines("charaka.vimana.01.carakasamhitaonline.json"),
    "vi3": _lines("charaka.vimana.03.carakasamhitaonline.json"),
    "vi8": _lines("charaka.vimana.08.carakasamhitaonline.json"),
    "ci1": _lines("charaka.chikitsa.01.carakasamhitaonline.json"),
    "ah2": _repo("ashtanga-hridaya/ashtanga.hridaya.sutra.02"),
    "ah3": _repo("ashtanga-hridaya/ashtanga.hridaya.sutra.03"),
    "ah4": _repo("ashtanga-hridaya/ashtanga.hridaya.sutra.04"),
    "su1": _j(os.path.join(SRC, "sushruta.sutra.01.sa-wikisource.json"))["text"],
    "su15": _j(os.path.join(SRC, "sushruta.sutra.15.sa-wikisource.json"))["text"],
    "ys": " ".join(_j(os.path.join(SRC, "yogasutra.pada1-3.sa-wikisource.json"))["sutras"].values()),
    "hyp": _j(os.path.join(SRC, "hathayogapradipika.02.sa-wikisource.json"))["text"],
}
_W = {k: _norm(v) for k, v in _W.items()}
REFP = {"ca1": "च. सू. १/", "ca9": "च. सू. ९/", "vi8": "च. वि. ८/", "su1": "सु. सू. १/", "ca5": "च. सू. ५/", "ca6": "च. सू. ६/", "ca7": "च. सू. ७/", "ca8": "च. सू. ८/", "ca11": "च. सू. ११/",
        "ca21": "च. सू. २१/", "ca25": "च. सू. २५/", "ca26": "च. सू. २६/", "ca27": "च. सू. २७/", "ca28": "च. सू. २८/",
        "vi1": "च. वि. १/", "vi3": "च. वि. ३/", "ci1": "च. चि. १/", "ah2": "अ. हृ. सू. २/", "ah3": "अ. हृ. सू. ३/",
        "ah4": "अ. हृ. सू. ४/", "su15": "सु. सू. १५/", "ys": "यो. सू. ", "hyp": "ह. प्र. "}


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    head = f"{REFP[src]}{ref}".translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern public-health correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-SW — Swasthavritta evam Yoga · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता (carakasamhitaonline.com; Sanskrit Wikisource; this app), अष्टाङ्गहृदय (this app), सुश्रुत संहिता, पातञ्जल योगसूत्र and हठयोगप्रदीपिका (Sanskrit Wikisource); verse numbers follow the witness and can differ by a verse or two from printed editions. The Hindi अनुवाद and everything else is AaptaKosha's own writing. Public-health figures are standard textbook values — always check the current WHO / MoHFW release before quoting a rate or target in an exam. For academic study only."""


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
    md = [f"# Swasthavritta, Note {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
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
           "**MCQs (with answers)**", "", mcqs(s["q"], s["n"]), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    return f"note.sw.{s['n']:02d}-{s['slug']}", "\n".join(md)


NOTES = []

# ------------------------------------------------------------ 01 swastha, swasthya
NOTES.append(dict(
    n=1, slug="swastha-swasthya",
    title="स्वस्थ और स्वास्थ्य — परिभाषा, उद्देश्य, स्वस्थवृत्त का क्षेत्र (health and the healthy person)",
    unit="Paper I · Unit 1 — Swastha and Swasthya",
    glance="""
स्वस्थवृत्त (the regimen of the healthy) is the preventive and social-medicine branch of आयुर्वेद; its first aim is स्वास्थ्यरक्षण (protecting the health of the healthy).
सुश्रुत's definition of स्वस्थ (a healthy person) is the standard exam answer: balanced दोष, balanced अग्नि, balanced धातु and मल activity, and a pleased आत्मा, इन्द्रिय and मन.
चरक says the daily diet and conduct must be chosen so that health continues and diseases not yet born never arise — prevention, not cure, is the subject.
Whoever follows स्वस्थवृत्त properly lives a hundred years free of disease (च. सू. ८).
The WHO definition (1948) — physical, mental and social well-being, not merely absence of disease — maps closely onto सुश्रुत's body–senses–mind triad.""",
    objectives=[
        "Define स्वस्थ with सुश्रुत's verse and explain each component.",
        "Explain the aim and scope of स्वस्थवृत्त with चरक's references.",
        "Compare the classical definition with the WHO definition and the modern dimensions of health.",
        "List the pillars of स्वास्थ्य — दिनचर्या, ऋतुचर्या, सद्वृत्त, आहार, निद्रा, ब्रह्मचर्य, रसायन, योग.",
        "Describe the levels of prevention (Leavell & Clark) and match them to Ayurvedic measures.",
    ],
    terms=[
        ("स्वस्थ", "one established in the self; a healthy person", "सु. सू. १५/४१"),
        ("स्वास्थ्य", "health, the state of being स्वस्थ", "च. सू. ५/१३"),
        ("स्वस्थवृत्त", "regimen/conduct for the healthy", "च. सू. ८/३१"),
        ("समदोष", "दोष in balance", "सु. सू. १५/४१"),
        ("समाग्नि", "balanced digestive/metabolic fire", "सु. सू. १५/४१"),
        ("समधातुमलक्रिय", "balanced tissues and normal excretory functions", "सु. सू. १५/४१"),
        ("प्रसन्नात्मेन्द्रियमनाः", "with a pleased self, senses and mind", "सु. सू. १५/४१"),
        ("अनुत्पत्तिकर", "that which prevents the arising (of disease)", "च. सू. ५/१३"),
    ],
    core=f"""
### 4.1 सुश्रुत's definition of स्वस्थ

{shloka("su15", "४१", ["समदोषः समाग्निश्च समधातुमलक्रियः", "प्रसन्नात्मेन्द्रियमनाः स्वस्थ इत्यभिधीयते"], "जिसके दोष सम हों, अग्नि सम हो, धातु और मलों की क्रिया सम हो, तथा आत्मा, इन्द्रियाँ और मन प्रसन्न हों — वह 'स्वस्थ' कहलाता है।")}

{box("key", "Read the verse as two halves. **Line 1 = शारीरिक (physical) health**: दोष, अग्नि, धातु, मल. **Line 2 = मानसिक-आध्यात्मिक (mental and spiritual) health**: आत्मा, इन्द्रिय, मन must be ==प्रसन्न== (clear, contented). Both halves are needed — balanced labs with a disturbed mind is not स्वास्थ्य.")}

Each component in one line:
- **समदोष** — वात, पित्त, कफ in their own measure and site, doing their normal कर्म.
- **समाग्नि** — जाठराग्नि neither मन्द, तीक्ष्ण nor विषम; the 13 अग्नि work in order.
- **समधातु** — the seven धातु nourished in proportion (neither क्षय nor वृद्धि).
- **सममलक्रिय** — पुरीष, मूत्र, स्वेद formed and expelled in normal quantity and time.
- **प्रसन्न आत्मा-इन्द्रिय-मन** — contentment, clear perception, steady mind.

The verse just before it (सु. सू. १५/४०) sets the physician's duty: protect the health of the healthy, and in the sick reduce or build up दोष-धातु-मल until health returns — the साम्य (balance) that the next verse defines. *(Not boxed here: the saved Wikisource witness has an OCR slip in its first word; listed for expert review.)*

### 4.2 The aim of स्वस्थवृत्त — prevention

{shloka("ca5", "१३", ["तच्च नित्यं प्रयुञ्जीत स्वास्थ्यं येनानुवर्तते", "अजातानां विकाराणामनुत्पत्तिकरं च यत्"], "[आहार-विहार में] वही नित्य सेवन करे जिससे स्वास्थ्य बना रहे और जो अभी उत्पन्न न हुए रोगों को उत्पन्न न होने दे।")}

{box("mem", "**स्वास्थ्य-अनुवर्तन + अजात-विकार-अनुत्पत्ति** = maintain health + prevent the unborn disease. This one line is चरक's statement of *primary prevention*.")}

### 4.3 The reward of स्वस्थवृत्त

{shloka("ca8", "३१", ["स्वस्थवृत्तं यथोद्दिष्टं यः सम्यगनुतिष्ठति", "स समाः शतमव्याधिरायुषा न वियुज्यते"], "जो यथोक्त स्वस्थवृत्त का सम्यक् पालन करता है, वह सौ वर्ष तक रोगरहित रहता है और [बीच में] आयु से वियुक्त नहीं होता।")}

### 4.4 Scope of स्वस्थवृत्त (BAMS syllabus view)
1. **वैयक्तिक स्वास्थ्य** (personal health): दिनचर्या, रात्रिचर्या, ऋतुचर्या, वेग, सद्वृत्त, आहार, निद्रा, ब्रह्मचर्य, रसायन.
2. **योग and प्राकृतिक चिकित्सा** (naturopathy) as health-promoting disciplines.
3. **सामाजिक स्वास्थ्य** (community health): जनपदोद्ध्वंस (epidemics), environment, occupational and school health, MCH, family welfare, national programmes, health administration.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **स्वस्थ** = [ समदोष · समाग्नि · समधातु · सममलक्रिया ]  ← शारीरिक
> \u2003\u2003\u2003+ [ प्रसन्न आत्मा · इन्द्रिय · मन ]  ← मानसिक / आध्यात्मिक
> **WHO 1948** = physical + mental + social well-being, *not merely* absence of disease""",
    clinical="""
**WHO definition (Constitution, 1948):** "Health is a state of complete physical, mental and social well-being and not merely the absence of disease or infirmity." Later discussions add a spiritual dimension; textbooks also list emotional, vocational and environmental dimensions.
**Spectrum of health:** positive health → better health → freedom from sickness → unrecognised sickness → mild → severe sickness → death. Health is a continuum, not an on/off state.
**Levels of prevention (Leavell & Clark, as extended):**
- *Primordial* — stop risk factors appearing (healthy lifestyle from childhood) ≈ दिनचर्या, सद्वृत्त.
- *Primary* — health promotion + specific protection (immunisation, iodised salt) ≈ ऋतुचर्या, रसायन.
- *Secondary* — early diagnosis and prompt treatment (screening).
- *Tertiary* — disability limitation and rehabilitation.
**Indicators of health** (for later units): mortality (IMR, MMR), morbidity, disability (DALY), nutritional status, health-care delivery and utilisation, socio-economic and environmental indicators.""",
    exam=dict(
        weight="Definition of स्वस्थ with the सुश्रुत shloka is the single most asked short answer in this subject; WHO definition and levels of prevention are paired with it.",
        long=["Define स्वस्थ according to सुश्रुत. Explain each component and compare it with the WHO definition of health.",
              "Write the aims and scope of स्वस्थवृत्त. Add the levels of prevention with Ayurvedic examples."],
        short=["स्वस्थ लक्षण (सु. सू. १५/४१)", "WHO definition and dimensions of health", "Levels of prevention", "Spectrum of health"],
        viva=["Who defined स्वस्थ as समदोषः समाग्निश्च…?", "Which line of the verse covers mental health?", "When was the WHO constitution adopted?", "Which level of prevention does immunisation belong to?"],
    ),
    mistakes=[
        "Quoting the स्वस्थ verse as चरक's. It is **सुश्रुत सूत्रस्थान १५/४१** (दोषधातुमलक्षयवृद्धिविज्ञानीय).",
        "Writing 'समधातुमलाः' and dropping **क्रियः** — the verse speaks of balanced *activity* of धातु and मल, not only their quantity.",
        "Saying WHO defines health as 'absence of disease'. The definition says *not merely* the absence of disease.",
    ],
    q=[
        ("सुश्रुत के स्वस्थ लक्षण में 'प्रसन्न' किसके लिए कहा है?", ["आत्मा, इन्द्रिय, मन", "दोष, धातु, मल", "अग्नि, ओज, बल", "रस, रक्त, मांस"], 0, "प्रसन्नात्मेन्द्रियमनाः — सु. सू. १५/४१"),
        ("WHO के स्वास्थ्य परिभाषा के तीन आयाम", ["शारीरिक, मानसिक, सामाजिक", "शारीरिक, आर्थिक, राजनैतिक", "मानसिक, आध्यात्मिक, व्यावसायिक", "केवल रोग का अभाव"], 0, "WHO Constitution, 1948"),
        ("Immunisation किस स्तर का निवारण है?", ["Primary (specific protection)", "Primordial", "Secondary", "Tertiary"], 0, "Leavell & Clark"),
    ],
))

# ------------------------------------------------------------ 02 dinacharya
NOTES.append(dict(
    n=2, slug="dinacharya",
    title="दिनचर्या — स्वस्थ जीवनशैली की दैनिक विधि (daily regimen)",
    unit="Paper I · Unit 2 — Healthy Life style: Dinacharya (Daily regimen)",
    glance="""
दिनचर्या (daily regimen) is the sequence of acts from waking to the mid-day meal that keeps दोष in balance each day.
वाग्भट's order: ब्राह्म मुहूर्त में उत्थान → शौच → दन्तधावन → अञ्जन → नस्य, गण्डूष, धूम, ताम्बूल → अभ्यङ्ग → व्यायाम → उद्वर्तन → स्नान → भोजन when the previous meal is digested.
चरक's मात्राशितीय (Sutra 5) gives the reasons and the benefits for each step — the "why" questions come from there.
व्यायाम is to half one's strength (अर्धशक्ति) and only in strong people eating unctuous food; अतिव्यायाम causes तृष्णा, क्षय, कास, ज्वर.
Every step has contraindications — examiners ask them as often as the benefits.""",
    objectives=[
        "List the steps of दिनचर्या in वाग्भट's order and give the reason for each.",
        "Quote the shlokas for ब्राह्म मुहूर्त, दन्तधावन, अञ्जन, अभ्यङ्ग, व्यायाम, स्नान.",
        "State the indications and contraindications of अभ्यङ्ग, व्यायाम, स्नान and धूमपान.",
        "Explain अर्धशक्ति व्यायाम and the signs of correct and excess exercise.",
        "Relate दिनचर्या to modern circadian biology and lifestyle-disease prevention.",
    ],
    terms=[
        ("दिनचर्या", "daily regimen", "अ. हृ. सू. २"),
        ("ब्राह्म मुहूर्त", "the period of about 96 min before sunrise", "अ. हृ. सू. २/१"),
        ("दन्तपवन / दन्तधावन", "tooth-cleaning twig; brushing", "च. सू. ५/७१–७३"),
        ("जिह्वानिर्लेखन", "tongue scraping", "च. सू. ५/७५"),
        ("अञ्जन", "collyrium applied to the eyes", "च. सू. ५/१५"),
        ("नस्य", "nasal instillation of medicated oil", "च. सू. ५/५७"),
        ("गण्डूष / कवल", "holding / swishing liquid in the mouth", "च. सू. ५/७८–८०"),
        ("धूमपान", "medicated smoke inhalation", "च. सू. ५/३२–३३"),
        ("अभ्यङ्ग", "oil massage", "च. सू. ५/८५–८९"),
        ("व्यायाम", "physical exercise", "च. सू. ७/३१"),
        ("अर्धशक्ति", "half of one's capacity", "अ. हृ. सू. २/११"),
        ("उद्वर्तन", "powder massage against the hair", "अ. हृ. सू. २/१५"),
    ],
    core=f"""
### 4.1 Waking — ब्राह्म मुहूर्त

{shloka("ah2", "१", ["ब्राह्मे मुहूर्त उत्तिष्ठेत्स्वस्थो रक्षार्थमायुषः", "शरीरचिन्तां निर्वर्त्य कृतशौचविधिस्ततः"], "स्वस्थ मनुष्य आयु की रक्षा के लिए ब्राह्म मुहूर्त में उठे; [रात्रि के भोजन के पाचन आदि] शरीर-सम्बन्धी चिन्तन करके फिर शौच-विधि करे।")}

{box("key", "ब्राह्म मुहूर्त is commonly taught as the 2 घटी / about 96 minutes before sunrise (the 14th मुहूर्त of the night). The verse's two words matter: **स्वस्थः** (only the healthy — the sick, the very young and old may sleep on) and **रक्षार्थम् आयुषः** (the purpose is longevity).")}

### 4.2 दन्तधावन and जिह्वानिर्लेखन

{shloka("ah2", "२–३", ["अर्कन्यग्रोधखदिरकरञ्जककुभादिजम्", "प्रातर्भुक्त्वा च मृद्वग्रं कषायकटुतिक्तकम्", "कनीन्यग्रसमस्थौल्यं प्रगुणं द्वादशाङ्गुलम्", "भक्षयेद्दन्तपवनं दन्तमांसान्यवाधयन्"], "अर्क, न्यग्रोध, खदिर, करञ्ज, ककुभ आदि से बना, कषाय-कटु-तिक्त रस वाला, कोमल अग्र वाला, कनिष्ठा अंगुली के अग्र जितना मोटा, सीधा, बारह अंगुल लम्बा दन्तपवन प्रातः और भोजन के बाद, मसूड़ों को चोट न पहुँचाते हुए चबाए।")}

{shloka("ca5", "७५–७६", ["जिह्वामूलगतं यच्च मलमुच्छ्वासरोधि च", "दौर्गन्ध्यं भजते तेन तस्माज्जिह्वां विनिर्लिखेत्"], "जिह्वा के मूल में जमा मल श्वास में अवरोध करता है और उससे मुख में दुर्गन्ध आती है; इसलिए जिह्वा को [निर्लेखन से] साफ करे।", part=True)}

### 4.3 अञ्जन — why the eyes need daily care

{shloka("ca5", "१५–१६", ["सौवीरमञ्जनं नित्यं हितमक्ष्णोः प्रयोजयेत्", "पञ्चरात्रेऽष्टरात्रे वा स्रावणार्थे रसाञ्जनम्", "चक्षुस्तेजोमयं तस्य विशेषाच्छ्लेष्मतो भयम्", "ततः श्लेष्महरं कर्म हितं दृष्टेः प्रसादनम्"], "आँखों के लिए हितकर सौवीराञ्जन नित्य लगाए; [कफ के] स्राव के लिए पाँचवीं या आठवीं रात्रि को रसाञ्जन लगाए। नेत्र तेजोमय है, अतः उसे विशेषकर कफ से भय है; इसलिए कफहर कर्म दृष्टि को निर्मल करने वाला और हितकर है।")}

### 4.4 नस्य, गण्डूष, धूमपान (brief)
- **नस्य** (अणु तैल) — yearly in प्रावृट्, शरद्, वसन्त when the sky is clear; keeps eyes, ears, nose, hair and neck strong (च. सू. ५/५६–६२).
- **तैल गण्डूष** — strong jaws and voice, no cracking of lips, teeth firm-rooted (च. सू. ५/७८–८०).
- **धूमपान** — for ऊर्ध्वजत्रुगत वात-कफ disorders; 8 times listed; contraindicated after virechana, in रक्तपित्त, pregnancy, fatigue, etc. (च. सू. ५/३३–४५). Modern note: this is *medicated herbal* smoke in specified doses — it gives no support to tobacco smoking.

*Witness note:* the saved text reads दन्तमांसान्यवाधयन् (व); printed editions read दन्तमांसान्यबाधयन् (ब) ("without hurting the gums") — on the expert-review list.

### 4.5 अभ्यङ्ग (oil massage)

{shloka("ah2", "८–९", ["अभ्यङ्गमाचरेन्नित्यं स जराश्रमवातहा", "दृष्टिप्रसादपुष्ट्यायुःस्वप्नसुत्वक्त्वदार्ढ्यकृत्", "शिरःश्रवणपादेषु तं विशेषेण शीलयेत्", "वर्ज्योऽभ्यङ्गः कफग्रस्तकृतसंशुद्ध्य्जीर्णिभिः"], "नित्य अभ्यङ्ग करे; वह जरा, श्रम और वात को नष्ट करता है, तथा दृष्टि-प्रसाद, पुष्टि, आयु, निद्रा, अच्छी त्वचा और दृढ़ता देता है। सिर, कान और पैरों पर विशेष रूप से करे। कफ से ग्रस्त, संशोधन कराए हुए और अजीर्ण वाले व्यक्ति अभ्यङ्ग न करें।")}

*Witness note:* the saved text reads संशुद्ध्य्जीर्णिभिः (a stray halant); printed editions read संशुद्ध्यजीर्णिभिः — on the expert-review list.

{shloka("ca5", "८५–८६", ["स्नेहाभ्यङ्गाद्यथा कुम्भश्चर्म स्नेहविमर्दनात्", "भवत्युपाङ्गादक्षश्च दृढः क्लेशसहो यथा", "तथा शरीरमभ्यङ्गाद् दृढं सुत्वक् च जायते", "प्रशान्तमारुताबाधं क्लेशव्यायामसंसहम्"], "जैसे तेल लगाने से घड़ा, तेल मलने से चमड़ा और [धुरी में] तेल डालने से गाड़ी का धुरा दृढ़ और भार सहने योग्य होता है, वैसे ही अभ्यङ्ग से शरीर दृढ़, सुन्दर त्वचा वाला, वात-बाधा से रहित तथा क्लेश और व्यायाम सहने योग्य होता है।")}

### 4.6 व्यायाम (exercise)

{shloka("ca7", "३१–३२", ["शरीरचेष्टा या चेष्टा स्थैर्यार्था बलवर्धिनी", "देहव्यायामसङ्ख्याता मात्रया तां समाचरेत्", "लाघवं कर्मसामर्थ्यं स्थैर्यं दुःखसहिष्णुता", "दोषक्षयोऽग्निवृद्धिश्च व्यायामादुपजायते"], "शरीर की जो चेष्टा स्थिरता के लिए और बल बढ़ाने वाली हो, उसे 'व्यायाम' कहते हैं; उसे मात्रा से करे। व्यायाम से हल्कापन, कार्य-क्षमता, स्थिरता, कष्ट सहने की शक्ति, [बढ़े हुए] दोषों का क्षय और अग्नि की वृद्धि होती है।")}

{shloka("ah2", "११", ["वातपित्तामयी बालो वृद्धोऽजीर्णी च तं त्यजेत्", "अर्धशक्त्या निषेव्यस्तु बलिभिः स्निग्धभोजिभिः"], "वात-पित्त रोगी, बालक, वृद्ध और अजीर्ण वाला व्यायाम छोड़ दे; बलवान् और स्निग्ध भोजन करने वाले उसे आधी शक्ति तक करें।")}

{shloka("ca7", "३३", ["श्रमः क्लमः क्षयस्तृष्णा रक्तपित्तं प्रतामकः", "अतिव्यायामतः कासो ज्वरश्छर्दिश्च जायते"], "अति व्यायाम से श्रम, क्लम, क्षय, तृष्णा, रक्तपित्त, प्रतमक श्वास, कास, ज्वर और छर्दि उत्पन्न होते हैं।")}

{box("mem", "**अर्धशक्ति signs** (commentators): sweating on the forehead, nose, axillae and joints, and breathing through the mouth — stop there. Modern parallel: moderate intensity ≈ you can talk but not sing (the 'talk test').")}

### 4.7 उद्वर्तन and स्नान

{shloka("ah2", "१५–१६", ["उद्वर्तनं कफहरं मेदसः प्रविलायनम्", "स्थिरीकरणमङ्गानां त्वक्प्रसादकरं परम्", "दीपनं वृष्यमायुष्यं स्नानमूर्जाबलप्रदम्", "कण्डूमलश्रमस्वेदतन्द्रातृड्दाहपाप्मजित्"], "उद्वर्तन कफ को हरता, मेद को पिघलाता, अंगों को स्थिर करता और त्वचा को अत्यन्त निर्मल करता है। स्नान अग्निदीपक, वृष्य, आयुष्य, ऊर्जा और बल देने वाला है; खुजली, मल, श्रम, स्वेद, तन्द्रा, तृषा, दाह और पाप को जीतता है।")}

{shloka("ah2", "१७", ["उष्णाम्बुनाऽधकायस्य परिषेको बलावहः", "तेनैव तूत्तमाङ्गस्य बलहृत्केशचक्षुषाम्"], "शरीर के निचले भाग पर गर्म जल डालना बल देता है; पर उसी [गर्म जल] से सिर धोना केश और नेत्रों का बल हरता है।")}

### 4.8 Meal and conduct
{shloka("ah2", "१९", ["जीर्णे हितं मितं चाद्यान्न वेगानीरयेद्बलात्", "न वेगितोऽन्यकार्यः स्यान्नाजित्वा साध्यमामयम्"], "पहला भोजन पच जाने पर हितकर और परिमित भोजन करे; वेगों को बलपूर्वक प्रवृत्त न करे; वेग उपस्थित होने पर दूसरा काम न करे; साध्य रोग को जीते बिना [अन्य कार्य में] न लगे।")}
""",
    infographic="""
> 🔑 **KEY** — दिनचर्या flow (अ. हृ. सू. २)
>
> ब्राह्म मुहूर्त → शौच → दन्तधावन + जिह्वानिर्लेखन → अञ्जन → नस्य · गण्डूष · धूम · ताम्बूल
> → **अभ्यङ्ग** (शिर, कर्ण, पाद) → **व्यायाम** (अर्धशक्ति) → मर्दन → उद्वर्तन → **स्नान** → स्वच्छ वस्त्र, गन्ध, माल्य → **भोजन (जीर्णे)**
> वात 🔵 calmed by अभ्यङ्ग · कफ 🟢 cleared by व्यायाम, उद्वर्तन, धूम, अञ्जन · पित्त 🔴 respected by avoiding hot water on the head""",
    clinical="""
**Circadian rhythm:** core body temperature, cortisol and melatonin follow a ~24-hour clock set by morning light. Regular early waking, morning light exposure and fixed meal times stabilise this clock; shift work and irregular sleep are linked with metabolic syndrome — the modern rationale for a fixed दिनचर्या.
**Oral hygiene:** brushing twice daily with fluoride toothpaste and tongue cleaning reduce plaque, gingivitis and halitosis. Neem/babool twigs have shown antibacterial activity in studies; the dentist's caution against gum trauma mirrors दन्तमांसान्यबाधयन्.
**Physical activity (WHO guidance for adults):** at least 150–300 minutes of moderate or 75–150 minutes of vigorous aerobic activity per week, plus muscle-strengthening on 2 or more days. Physical inactivity is a major risk factor for NCDs (diabetes, hypertension, CHD, some cancers).
**Over-training syndrome** — fatigue, tachycardia, infections, poor performance — is the modern face of अतिव्यायाम.""",
    exam=dict(
        weight="दिनचर्या is a regular 10-mark long answer; अभ्यङ्ग, व्यायाम and दन्तधावन are frequent 5-mark short notes.",
        long=["Describe दिनचर्या according to वाग्भट with benefits and contraindications of each procedure.",
              "What is व्यायाम? Describe its benefits, अर्धशक्ति, contraindications and effects of अतिव्यायाम."],
        short=["अभ्यङ्ग गुण and contraindications", "दन्तधावन — दन्तपवन द्रव्य and method", "व्यायाम लक्षण and अर्धशक्ति", "स्नान — benefits and contraindications", "नस्य in दिनचर्या"],
        viva=["What is ब्राह्म मुहूर्त?", "Length of the दन्तपवन?", "Which अञ्जन is daily and which weekly?", "Why not pour hot water on the head?", "Who should avoid व्यायाम?"],
    ),
    mistakes=[
        "Writing that व्यायाम should be done to full capacity. वाग्भट says **अर्धशक्ति** and only for बली, स्निग्धभोजी people.",
        "Prescribing अभ्यङ्ग to everyone. It is contraindicated in कफग्रस्त, after संशोधन and in अजीर्ण.",
        "Citing धूमपान as permission for smoking. It is medicated herbal smoke with strict indications; tobacco is not part of it.",
    ],
    q=[
        ("अ. हृ. के अनुसार दन्तपवन की लम्बाई", ["१२ अंगुल", "८ अंगुल", "१६ अंगुल", "२४ अंगुल"], 0, "प्रगुणं द्वादशाङ्गुलम् — अ. हृ. सू. २/३"),
        ("अभ्यङ्ग का निषेध किसमें?", ["अजीर्ण", "वृद्ध", "वातरोगी", "स्वस्थ"], 0, "कफग्रस्तकृतसंशुद्ध्यजीर्णिभिः — अ. हृ. सू. २/९"),
        ("नित्य प्रयोग का अञ्जन", ["सौवीराञ्जन", "रसाञ्जन", "स्रोतोञ्जन", "पुष्पाञ्जन"], 0, "सौवीरमञ्जनं नित्यम् — च. सू. ५/१५"),
    ],
))

# ------------------------------------------------------------ 03 ratricharya
NOTES.append(dict(
    n=3, slug="ratricharya-nidra-brahmacharya",
    title="रात्रिचर्या — निद्रा, रात्रि भोजन और ब्रह्मचर्य (night regimen)",
    unit="Paper I · Unit 3 — Ratricharya",
    glance="""
रात्रिचर्या (night regimen) covers the evening meal, conduct at सन्ध्या (dusk), sleep and sexual conduct.
निद्रा (sleep) and ब्रह्मचर्य (regulated sexual conduct) are two of the three उपस्तम्भ (sub-pillars) of life; आहार is the third.
चरक: sleep comes when the tired mind and the sense organs withdraw from their objects; happiness, nourishment, strength, potency, knowledge and life itself depend on proper sleep.
Night waking is रूक्ष (drying), day sleep is स्निग्ध (unctuous) — so day sleep is allowed in ग्रीष्म and for the weak, but forbidden for the obese and कफ-prone.
Avoid eating, study, sleep and intercourse at the two सन्ध्या, and avoid curd at night.""",
    objectives=[
        "Name the three उपस्तम्भ and explain why निद्रा and ब्रह्मचर्य are among them.",
        "Explain the mechanism, benefits, types and rules of निद्रा (च. सू. २१).",
        "List the indications and contraindications of दिवास्वप्न.",
        "State the rules of the evening meal and सन्ध्या conduct.",
        "Define ब्रह्मचर्य and its benefit (यो. सू. २/३८) and relate it to sexual and reproductive health.",
    ],
    terms=[
        ("रात्रिचर्या", "night regimen", "—"),
        ("उपस्तम्भ", "sub-pillar supporting life", "च. सू. ११/३५"),
        ("निद्रा / स्वप्न", "sleep", "च. सू. २१/३५"),
        ("दिवास्वप्न", "day sleep", "च. सू. २१/४४"),
        ("प्रजागर / रात्रिजागरण", "keeping awake at night", "च. सू. २१/५०"),
        ("भूतधात्री", "nurse of all beings — natural night sleep", "च. सू. २१/५९"),
        ("ब्रह्मचर्य", "regulated / continent sexual conduct", "च. सू. ११/३५; यो. सू. २/३८"),
        ("सन्ध्या", "dawn and dusk junctions", "च. सू. ८/२५"),
    ],
    core=f"""
### 4.1 त्रय उपस्तम्भ — the three sub-pillars

{shloka("ca11", "३५", ["त्रय उपस्तम्भा इति --- आहारः, स्वप्नो, ब्रह्मचर्यमिति; एभिस्त्रिभिर्युक्तियुक्तैरुपस्तब्धमुपस्तम्भैः शरीरं बलवर्णोपचयोपचितमनुवर्तते यावदायुःसंस्कारात्"], "तीन उपस्तम्भ हैं — आहार, स्वप्न [निद्रा] और ब्रह्मचर्य। इन तीनों का युक्तिपूर्वक सेवन करने से, इनसे सहारा पाया हुआ शरीर बल, वर्ण और उपचय से युक्त होकर आयु के संस्कार [पूरी आयु] तक चलता है।", part=True)}

{box("key", "दोष, धातु, मल are the **स्तम्भ** (pillars) of the body; आहार, निद्रा, ब्रह्मचर्य are the **उपस्तम्भ** (supports) that keep them standing. Unit 7 covers आहार; this note covers the other two.")}

### 4.2 How sleep comes

{shloka("ca21", "३५", ["यदा तु मनसि क्लान्ते कर्मात्मानः क्लमान्विताः", "विषयेभ्यो निवर्तन्ते तदा स्वपिति मानवः"], "जब मन थक जाता है और थकी हुई कर्मेन्द्रियाँ [तथा ज्ञानेन्द्रियाँ] अपने विषयों से हट जाती हैं, तब मनुष्य सोता है।")}

### 4.3 Why sleep matters

{shloka("ca21", "३६–३८", ["निद्रायत्तं सुखं दुःखं पुष्टिः कार्श्यं बलाबलम्", "वृषता क्लीबता ज्ञानमज्ञानं जीवितं न च", "अकालेऽतिप्रसङ्गाच्च न च निद्रा निषेविता", "सुखायुषी पराकुर्यात् कालरात्रिरिवापरा", "सैव युक्ता पुनर्युङ्क्ते निद्रा देहं सुखायुषा", "पुरुषं योगिनं सिद्ध्या सत्या बुद्धिरिवागता"], "सुख-दुःख, पुष्टि-कृशता, बल-अबल, वृषता-क्लीबता, ज्ञान-अज्ञान और जीवन-मृत्यु निद्रा के अधीन हैं। असमय, अति मात्रा में या बिल्कुल न ली गई निद्रा दूसरी कालरात्रि की तरह सुख और आयु को नष्ट कर देती है। वही निद्रा उचित रूप से ली जाए तो शरीर को सुख और आयु से जोड़ती है, जैसे सत्य ज्ञान योगी को सिद्धि से।")}

### 4.4 Night waking vs day sleep

{shloka("ca21", "५०", ["रात्रौ जागरणं रूक्षं स्निग्धं प्रस्वपनं दिवा", "अरूक्षमनभिष्यन्दि त्वासीनप्रचलायितम्"], "रात्रि-जागरण रूक्ष है, दिन में सोना स्निग्ध है; बैठे-बैठे झपकी लेना न रूक्ष है न अभिष्यन्दी।")}

- **दिवास्वप्न allowed:** in ग्रीष्म (nights short, वात rising); for those exhausted by singing, study, wine, sex, load, travel; the injured, the very old and young, the weak, those with तृष्णा, अतिसार, शूल, श्वास, हिक्का (च. सू. २१/३९–४३).
- **दिवास्वप्न forbidden:** in other seasons for healthy people; for मेदस्वी, स्नेहनित्य, श्लेष्मल, श्लेष्मरोगी, दूषीविषार्त (च. सू. २१/४४–४५) — it causes हलीमक, शिरःशूल, स्तैमित्य, अग्निनाश, शोथ, पीनस, कोठ, कण्डू, तन्द्रा, ज्वर.

### 4.5 Types of sleep

{shloka("ca21", "५८–५९", ["तमोभवा श्लेष्मसमुद्भवा च मनःशरीरश्रमसम्भवा च", "आगन्तुकी व्याध्यनुवर्तिनी च रात्रिस्वभावप्रभवा च निद्रा", "रात्रिस्वभावप्रभवा मता या तां भूतधात्रीं प्रवदन्ति तज्ज्ञाः", "तमोभवामाहुरघस्य मूलं शेषाः पुनर्व्याधिषु निर्दिशन्ति"], "निद्रा सात प्रकार की है — तमोभवा, श्लेष्मसमुद्भवा, मनःश्रमसम्भवा, शरीरश्रमसम्भवा, आगन्तुकी, व्याध्यनुवर्तिनी और रात्रिस्वभावप्रभवा। रात्रि के स्वभाव से होने वाली निद्रा को ज्ञानी 'भूतधात्री' [प्राणियों का पालन करने वाली] कहते हैं; तमोभवा को पाप का मूल कहते हैं; शेष रोगों में बताई जाती हैं।")}

{box("mem", "**7 निद्रा** — त-श्ले-म-श-आ-व्या-रा: तमस्, श्लेष्मा, मनःश्रम, शरीरश्रम, आगन्तुक, व्याधि, रात्रिस्वभाव. Only the last is **भूतधात्री**.")}

### 4.6 The evening — meal and सन्ध्या

{shloka("ca8", "२५", ["न सन्ध्यास्वभ्यवहाराध्ययनस्त्रीस्वप्नसेवी स्यात्"], "सन्ध्याओं में भोजन, अध्ययन, स्त्री-सेवन और शयन न करे।", part=True)}

{shloka("ca7", "६१", ["न नक्तं दधि भुञ्जीत न चाप्यघृतशर्करम्", "नामुद्गयूषं नाक्षौद्रं नोष्णं नामलकैर्विना"], "रात्रि में दही न खाए; [दिन में भी] बिना घी-शक्कर, बिना मूँग के यूष, बिना मधु, गर्म करके या बिना आँवले के दही न खाए।")}

Practical night rules taught from the classics: a light, early dinner; an interval before lying down; foot massage and पादप्रक्षालन; a clean, comfortable bed; sleep at a fixed time (च. सू. २१/५२–५४ list अभ्यङ्ग, स्नान, शालि-दधि-क्षीर, pleasant smells and sounds, comfortable bed and "the accustomed time" as sleep-inducing).

### 4.7 ब्रह्मचर्य

{shloka("ys", "२.३८", ["ब्रह्मचर्यप्रतिष्ठायां वीर्यलाभः"], "ब्रह्मचर्य में दृढ़ स्थिति होने पर वीर्य [शक्ति, सामर्थ्य] का लाभ होता है।")}

For a गृहस्थ, ब्रह्मचर्य means regulated sexual life: with one's own partner, not at forbidden times (सन्ध्या, पर्व), not when hungry, ill, during menstruation or pregnancy-related restrictions; frequency by season (more in हेमन्त-शिशिर, least in ग्रीष्म-वर्षा — च. सू. ६). Excess (अतिव्यवाय) leads to शोष, क्षय, दौर्बल्य.
""",
    infographic="""
> 🔑 **KEY**
>
> | | रात्रि-जागरण | दिवास्वप्न | आसीन-प्रचलायित |
> |---|---|---|---|
> | गुण | रूक्ष (↑ वात 🔵) | स्निग्ध (↑ कफ 🟢, पित्त 🔴) | neither |
> | allowed | — | ग्रीष्म; बाल, वृद्ध, क्षीण, थके | anytime |""",
    clinical="""
**Sleep need:** adults generally need about 7–9 hours; adolescents more. Sleep runs in NREM (stages N1–N3, N3 = deep slow-wave sleep) and REM cycles of roughly 90 minutes.
**Sleep and health:** short sleep is linked with obesity, insulin resistance, hypertension, depression and impaired immunity — matching पुष्टि-कार्श्य, बल-अबल depending on sleep.
**Sleep hygiene** (modern standard advice): fixed bed and wake times, a dark quiet room, no screens or caffeine before bed, light early dinner, regular exercise but not late at night — nearly the same list as च. सू. २१/५२–५४.
**Day naps:** short naps (about 20–30 min) can refresh; long day sleep in obese people worsens metabolic risk — the classical prohibition for मेदस्वी is consistent.
**Sexual and reproductive health:** safe sex, avoiding STIs, and spacing births are the community-health side of ब्रह्मचर्य (see Note 19).""",
    exam=dict(
        weight="निद्रा (types, दिवास्वप्न rules) is a common long answer; त्रय उपस्तम्भ and ब्रह्मचर्य are frequent short notes.",
        long=["Describe निद्रा — mechanism, importance, types, indications and contraindications of दिवास्वप्न, and measures to induce sleep.",
              "What is रात्रिचर्या? Describe rules of the evening meal, सन्ध्या conduct, निद्रा and ब्रह्मचर्य."],
        short=["त्रय उपस्तम्भ", "दिवास्वप्न — हित and अहित", "भूतधात्री निद्रा", "ब्रह्मचर्य"],
        viva=["Name the three उपस्तम्भ.", "Which sleep is भूतधात्री?", "In which season is day sleep allowed?", "Why is curd forbidden at night?"],
    ),
    mistakes=[
        "Listing ब्रह्मचर्य as complete celibacy for everyone. For a गृहस्थ it is regulated, rule-bound sexual life.",
        "Saying रात्रि-जागरण is स्निग्ध. चरक: रात्रौ जागरणं **रूक्षं**; दिवा स्वप्न is स्निग्ध.",
    ],
    q=[
        ("त्रय उपस्तम्भ में नहीं है", ["व्यायाम", "आहार", "स्वप्न", "ब्रह्मचर्य"], 0, "आहारः, स्वप्नो, ब्रह्मचर्यमिति — च. सू. ११/३५"),
        ("'भूतधात्री' निद्रा", ["रात्रिस्वभावप्रभवा", "तमोभवा", "श्लेष्मसमुद्भवा", "आगन्तुकी"], 0, "च. सू. २१/५९"),
        ("चरक के अनुसार रात्रि-जागरण का गुण", ["रूक्ष", "स्निग्ध", "गुरु", "अभिष्यन्दी"], 0, "रात्रौ जागरणं रूक्षम् — च. सू. २१/५०"),
    ],
))

# ------------------------------------------------------------ 04 ritucharya
NOTES.append(dict(
    n=4, slug="ritucharya",
    title="ऋतुचर्या — आदान-विसर्ग काल, छह ऋतुओं की विधि, ऋतुसन्धि (seasonal regimen)",
    unit="Paper I · Unit 4 — Ritucharya",
    glance="""
The year has six ऋतु (seasons) of two months each, grouped into आदान काल (the "taking" half, northern course of the sun: शिशिर, वसन्त, ग्रीष्म) and विसर्ग काल (the "giving" half: वर्षा, शरद्, हेमन्त).
In आदान, sun and wind are strong and dry; तिक्त, कषाय, कटु रस dominate and bodily strength falls. In विसर्ग, the moon is strong; अम्ल, लवण, मधुर dominate and strength rises.
Strength is least in ग्रीष्म-वर्षा, middle in वसन्त-शरद्, highest in हेमन्त-शिशिर.
Each ऋतु has दोष-specific rules: कफ is cleared in वसन्त (वमन), वात in वर्षा (बस्ति), पित्त in शरद् (विरेचन, रक्तमोक्षण).
ऋतुसन्धि is the 14 days at the junction of two seasons; old habits are reduced and new ones started gradually.""",
    objectives=[
        "Name the six ऋतु with their months and divide them into आदान and विसर्ग.",
        "Explain the effect of each काल on रस, बल and अग्नि.",
        "Describe the आहार-विहार of each ऋतु with its reason (दोष सञ्चय-प्रकोप-प्रशम).",
        "Explain ऋतुसन्धि and ऋतु-शोधन (seasonal purification).",
        "Relate ऋतुचर्या to seasonal disease patterns in India.",
    ],
    terms=[
        ("ऋतु", "season (two months)", "अ. हृ. सू. ३/१"),
        ("आदान काल", "period in which the sun takes away strength (उत्तरायण)", "अ. हृ. सू. ३/२"),
        ("विसर्ग काल", "period in which strength is given back (दक्षिणायन)", "अ. हृ. सू. ३/५"),
        ("ऋतुसात्म्य", "seasonal suitability of diet and conduct", "च. सू. ६/३"),
        ("ऋतुसन्धि", "junction of two seasons — last week of one + first week of next", "अ. हृ. सू. ३/५८"),
        ("हंसोदक", "water purified by sun by day, moon by night and अगस्त्य", "च. सू. ६/४६–४७"),
        ("साधारण विधि", "moderate regimen (for वर्षा)", "च. सू. ६/३५"),
    ],
    core=f"""
### 4.1 The six seasons and the two halves of the year

{shloka("ah3", "१–२", ["मासैर्द्विसंख्यैर्माघाद्यैः क्रमात् षडृतवः स्मृताः", "शिशिरोऽथ वसन्तश्च ग्रीष्मो वर्षाशरद्धिमाः", "शिशिराद्यास्त्रिभिस्तैस्तु विद्यादयनमुत्तरम्", "आदानं च तदादत्ते नृणां प्रतिदिनं बलम्"], "माघ से आरम्भ करके दो-दो महीनों की छह ऋतुएँ हैं — शिशिर, वसन्त, ग्रीष्म, वर्षा, शरद् और हेमन्त। शिशिर आदि तीन ऋतुओं को उत्तरायण जानो; वह 'आदान' है क्योंकि वह प्रतिदिन मनुष्यों का बल ले लेता है।")}

{shloka("ah3", "४", ["तिक्तः कषायः कटुको बलिनोऽत्र रसाः क्रमात्", "तस्मादादानमाग्नेयम् ऋतवो दक्षिणायनम्"], "इसमें [शिशिर, वसन्त, ग्रीष्म में] क्रमशः तिक्त, कषाय और कटु रस बलवान् होते हैं; इसलिए आदान आग्नेय है। [वर्षा आदि] ऋतुएँ दक्षिणायन हैं।", part=True)}

{shloka("ah3", "७", ["शीतेऽग्र्यं वृष्टिघर्मेऽल्पं बलं मध्यं तु शेषयोः"], "शीत [हेमन्त-शिशिर] में बल श्रेष्ठ, वर्षा और ग्रीष्म में अल्प, और शेष दो [वसन्त, शरद्] में मध्यम होता है।", part=True)}

{box("mem", "**शि-व-ग्री | व-श-हे** — आदान | विसर्ग. आदान = आग्नेय, sun strong, रस **तिक्त → कषाय → कटु**. विसर्ग = सौम्य, moon strong, रस **अम्ल → लवण → मधुर**. Bala: high in शीत, low in ग्रीष्म-वर्षा.")}

### 4.2 Why ऋतुचर्या — चरक's opening verse

{shloka("ca6", "३", ["तस्याशिताद्यादाहाराद्बलं वर्णश्च वर्धते", "यस्यर्तुसात्म्यं विदितं चेष्टाहारव्यपाश्रयम्"], "जिसे चेष्टा और आहार पर आधारित ऋतुसात्म्य ज्ञात है, उसके खाए-पिए आहार से बल और वर्ण बढ़ते हैं।")}

### 4.3 हेमन्त and शिशिर — strong अग्नि

{shloka("ca6", "९–१०", ["शीते शीतानिलस्पर्शसंरुद्धो बलिनां बली", "पक्ता भवति हेमन्ते मात्राद्रव्यगुरुक्षमः", "स यदा नेन्धनं युक्तं लभते देहजं तदा", "रसं हिनस्त्यतो वायुः शीतः शीते प्रकुप्यति"], "हेमन्त में शीत वायु के स्पर्श से [भीतर] रुका हुआ अग्नि बलवानों में बलवान् होकर मात्रा और द्रव्य की गुरुता को सह लेता है। जब उसे उचित ईंधन [भोजन] नहीं मिलता तब वह शरीर के रस को नष्ट करता है; इसलिए शीत ऋतु में शीत वायु कुपित होता है।")}

Rules: स्निग्ध, अम्ल, लवण रस; meat soups, milk products, गुड़, new rice, warm water; अभ्यङ्ग, उत्सादन, sun, warm heavy clothes, warm rooms. Avoid वातल, light food, cold wind. शिशिर = हेमन्त rules, more strictly (added रौक्ष्य of आदान).

### 4.4 वसन्त — कफ season

{shloka("ca6", "२२–२३", ["वसन्ते निचितः श्लेष्मा दिनकृद्भाभिरीरितः", "कायाग्निं बाधते रोगांस्ततः प्रकुरुते बहून्", "तस्माद्वसन्ते कर्माणि वमनादीनि कारयेत्", "गुर्वम्लस्निग्धमधुरं दिवास्वप्नं च वर्जयेत्"], "[शिशिर में] सञ्चित कफ वसन्त में सूर्य की किरणों से पिघलकर कायाग्नि को बाधित करता है और बहुत से रोग करता है; इसलिए वसन्त में वमन आदि कर्म कराए और गुरु, अम्ल, स्निग्ध, मधुर तथा दिवास्वप्न छोड़ दे।")}

Also: व्यायाम, उद्वर्तन, धूम, कवल, अञ्जन; old यव-गोधूम; honey; warm water for washing.

### 4.5 ग्रीष्म — sun drinks the body's moisture

{shloka("ca6", "२७", ["मयूखैर्जगतः स्नेहं ग्रीष्मे पेपीयते रविः", "स्वादु शीतं द्रवं स्निग्धमन्नपानं तदा हितम्"], "ग्रीष्म में सूर्य अपनी किरणों से जगत् का स्नेह पी लेता है; तब मधुर, शीत, द्रव और स्निग्ध अन्न-पान हितकर है।")}

Avoid लवण, अम्ल, कटु, उष्ण and व्यायाम; little or well-diluted मद्य; day sleep in a cool room is allowed.

### 4.6 वर्षा — all three दोष, weak अग्नि

{shloka("ca6", "३४–३५", ["भूबाष्पान्मेघनिस्यन्दात् पाकादम्लाज्जलस्य च", "वर्षास्वग्निबले क्षीणे कुप्यन्ति पवनादयः", "तस्मात् साधारणः सर्वो विधिर्वर्षासु शस्यते", "उदमन्थं दिवास्वप्नमवश्यायं नदीजलम्"], "भूमि की भाप, मेघों के बरसने और जल के अम्लपाक से, वर्षा में अग्निबल क्षीण होने पर वात आदि [तीनों दोष] कुपित होते हैं। इसलिए वर्षा में सब साधारण [मध्यम] विधि प्रशस्त है; उदमन्थ, दिवास्वप्न, ओस, नदी का जल [आदि छोड़ दे]।")}

Use old grains, जाङ्गल meat soups, honey in food, boiled-and-cooled or well water; avoid व्यायाम, sun, व्यवाय; बस्ति is the शोधन of this season.

### 4.7 शरद् — पित्त season

{shloka("ca6", "४१–४२", ["वर्षाशीतोचिताङ्गानां सहसैवार्करश्मिभिः", "तप्तानामाचितं पित्तं प्रायः शरदि कुप्यति", "तत्रान्नपानं मधुरं लघु शीतं सतिक्तकम्", "पित्तप्रशमनं सेव्यं मात्रया सुप्रकाङ्क्षितैः"], "वर्षा की शीतलता के अभ्यस्त अंग जब अचानक सूर्य-किरणों से तपते हैं, तब सञ्चित पित्त प्रायः शरद् में कुपित होता है। तब मधुर, लघु, शीत, तिक्त-युक्त, पित्तशामक अन्न-पान भूख लगने पर मात्रा से सेवन करे।")}

{shloka("ca6", "४६–४७", ["दिवा सूर्यांशुसन्तप्तं निशि चन्द्रांशुशीतलम्", "कालेन पक्वं निर्दोषमगस्त्येनाविषीकृतम्", "हंसोदकमिति ख्यातं शारदं विमलं शुचि", "स्नानपानावगाहेषु हितमम्बु यथाऽमृतम्"], "दिन में सूर्य-किरणों से तपा, रात में चन्द्र-किरणों से शीतल, काल से पका, निर्दोष और अगस्त्य [तारे] से विषरहित किया हुआ शरद् का निर्मल, पवित्र जल 'हंसोदक' कहलाता है; स्नान, पान और अवगाहन में वह अमृत के समान हितकर है।")}

तिक्त घृत, विरेचन, रक्तमोक्षण; avoid sun, वसा, तैल, दधि, क्षार, day sleep, east wind.

### 4.8 ऋतुसन्धि and सर्वरस

{shloka("ah3", "५७–५८", ["नित्यं सर्वरसाभ्यासः स्वस्वाधिक्यमृतावृतौ", "ऋत्वोरन्त्यादिसप्ताहावृतुसन्धिरिति स्मृतः", "तत्र पूर्वो विधिस्त्याज्यः सेवनीयोऽपरः क्रमात्"], "सदा सब रसों का अभ्यास करे, पर प्रत्येक ऋतु में उस ऋतु के [हितकर] रस की अधिकता रखे। एक ऋतु का अन्तिम और अगली ऋतु का पहला सप्ताह 'ऋतुसन्धि' कहलाता है; उसमें पिछली विधि धीरे-धीरे छोड़े और अगली क्रम से अपनाए।", part=True)}

{box("key", "Gradual change uses the पादांशिक क्रम of च. सू. ७/३६–३८ (reduce the old habit by a quarter, add the new by a quarter, at one-, two-, three-day intervals). Sudden change is a cause of ऋतुसन्धि illness.")}
""",
    infographic="""
> 🔑 **KEY** — ऋतु wheel (text version)
>
> | ऋतु | months (approx.) | काल | बल | दोष event | शोधन |
> |---|---|---|---|---|---|
> | शिशिर | माघ–फाल्गुन (mid-Jan–mid-Mar) | आदान | उत्तम | कफ 🟢 सञ्चय | — |
> | वसन्त | चैत्र–वैशाख | आदान | मध्यम | कफ 🟢 प्रकोप | वमन |
> | ग्रीष्म | ज्येष्ठ–आषाढ | आदान | अल्प | वात 🔵 सञ्चय, कफ प्रशम | — |
> | वर्षा | श्रावण–भाद्रपद | विसर्ग | अल्प | वात 🔵 प्रकोप, पित्त 🔴 सञ्चय | बस्ति |
> | शरद् | आश्विन–कार्तिक | विसर्ग | मध्यम | पित्त 🔴 प्रकोप, वात प्रशम | विरेचन, रक्तमोक्षण |
> | हेमन्त | मार्गशीर्ष–पौष | विसर्ग | उत्तम | पित्त प्रशम | — |""",
    clinical="""
**Seasonal disease patterns in India:** spring — allergic rhinitis, asthma exacerbations, measles/chickenpox outbreaks; summer — heat stroke, dehydration, diarrhoea; monsoon — water-borne (cholera, typhoid, hepatitis A/E, leptospirosis) and vector-borne diseases (malaria, dengue, chikungunya, JE); autumn — continued dengue, skin infections; winter — respiratory infections, cardiovascular events in the elderly.
**Heat-health advice** (heat-wave action plans): drink water often, avoid outdoor work at mid-day, light clothes — close to ग्रीष्मचर्या.
**Monsoon water safety:** boil or chlorinate water, avoid street food — the public-health form of वर्षा's boiled water and साधारण विधि.
Seasonal variation in vitamin D, mood (seasonal affective disorder) and influenza are studied examples of season acting on physiology.""",
    exam=dict(
        weight="ऋतुचर्या is the most-asked long answer of Paper I after दिनचर्या; ग्रीष्म, वर्षा and हेमन्त are often asked singly; ऋतुसन्धि and हंसोदक are favourite short notes.",
        long=["Describe आदान and विसर्ग काल. Write the ऋतुचर्या of हेमन्त, वसन्त and ग्रीष्म with reasons.",
              "Explain ऋतुचर्या of वर्षा and शरद् ऋतु. Add a note on ऋतुसन्धि and seasonal शोधन."],
        short=["आदान काल", "हंसोदक", "ऋतुसन्धि", "वर्षा ऋतुचर्या", "ऋतुसात्म्य"],
        viva=["Which three ऋतु form आदान?", "Strongest रस in ग्रीष्म?", "Which ऋतु has strongest बल?", "Define ऋतुसन्धि.", "Which शोधन in शरद्?"],
    ),
    mistakes=[
        "Putting हेमन्त in आदान. आदान = शिशिर, वसन्त, ग्रीष्म; हेमन्त is the last ऋतु of **विसर्ग**.",
        "Writing ऋतुसन्धि as 'one week'. It is the **last week of one ऋतु plus the first week of the next** (14 days).",
        "Calling हंसोदक 'river water'. It is water exposed to sun by day and moonlight by night in शरद्, after अगस्त्य rises.",
    ],
    q=[
        ("आदान काल की ऋतुएँ", ["शिशिर, वसन्त, ग्रीष्म", "वर्षा, शरद्, हेमन्त", "वसन्त, ग्रीष्म, वर्षा", "हेमन्त, शिशिर, वसन्त"], 0, "अ. हृ. सू. ३/२"),
        ("वसन्त में कराए जाने वाला कर्म", ["वमन", "विरेचन", "बस्ति", "रक्तमोक्षण"], 0, "वसन्ते कर्माणि वमनादीनि कारयेत् — च. सू. ६/२३"),
        ("ऋतुसन्धि की अवधि", ["१४ दिन", "७ दिन", "३० दिन", "३ दिन"], 0, "ऋत्वोरन्त्यादिसप्ताहौ — अ. हृ. सू. ३/५८"),
    ],
))

# ------------------------------------------------------------ 05 roganutpadaniya
NOTES.append(dict(
    n=5, slug="roganutpadaniya-vega",
    title="रोगानुत्पादनीय — अधारणीय और धारणीय वेग, ऋतु-शोधन, आगन्तु रोग निवारण (prevention of disease)",
    unit="Paper I · Unit 5 — Roganutpadaniya",
    glance="""
रोगानुत्पादनीय (measures by which disease does not arise) is taught from चरक सूत्र ७ (नवेगान्धारणीय) and अष्टाङ्गहृदय सूत्र ४.
The 13 अधारणीय वेग (natural urges that must not be suppressed) — मूत्र, पुरीष, रेतस्, वात, छर्दि, क्षवथु, उद्गार, जृम्भा, क्षुधा, पिपासा, बाष्प, निद्रा, श्रमश्वास — each produce named diseases when held back.
The धारणीय वेग (urges that must be held) are mental and behavioural: लोभ, शोक, भय, क्रोध, मान, harsh or untrue speech, harming others.
Seasonal शोधन — in चैत्र, श्रावण and मार्गशीर्ष — removes accumulated दोष before they cause illness; then रसायन.
आगन्तु (exogenous) disease is prevented by avoiding प्रज्ञापराध, controlling the senses, memory, knowing place-time-self, and following सद्वृत्त.""",
    objectives=[
        "List the 13 अधारणीय वेग of चरक and compare with वाग्भट's list.",
        "Give the diseases and treatment of suppression of each urge.",
        "List the धारणीय वेग (mental, verbal, physical).",
        "Explain seasonal शोधन and the prevention of निज and आगन्तु रोग.",
        "Explain पादांशिक क्रम for giving up unwholesome habits.",
    ],
    terms=[
        ("वेग", "natural urge", "च. सू. ७/३"),
        ("अधारणीय वेग", "urges not to be suppressed", "च. सू. ७/३–४"),
        ("धारणीय वेग", "urges to be held back", "च. सू. ७/२६–२९"),
        ("उदावर्त", "upward movement of वात from suppression", "अ. हृ. सू. ४/३"),
        ("प्रज्ञापराध", "error of intellect; knowingly doing wrong", "च. सू. ७/५१–५३"),
        ("निज रोग", "endogenous disease (from दोष)", "च. सू. ७/५०"),
        ("आगन्तु रोग", "exogenous disease (injury, poison, microbes, etc.)", "च. सू. ७/५१"),
        ("पादांशिक क्रम", "quarter-by-quarter change of habit", "च. सू. ७/३७"),
    ],
    core=f"""
### 4.1 The 13 urges not to be suppressed

{shloka("ca7", "३–४", ["न वेगान् धारयेद्धीमाञ्जातान् मूत्रपुरीषयोः", "न रेतसो न वातस्य न छर्द्याः क्षवथोर्न च", "नोद्गारस्य न जृम्भाया न वेगान् क्षुत्पिपासयोः", "न बाष्पस्य न निद्राया निःश्वासस्य श्रमेण च"], "बुद्धिमान् मनुष्य उत्पन्न हुए मूत्र, पुरीष, शुक्र, अपान वात, छर्दि, छींक, डकार, जम्हाई, भूख, प्यास, आँसू, नींद और श्रम से उत्पन्न श्वास के वेगों को न रोके।")}

{box("mem", "**मू-पु-रे-वा-छ-क्ष-उ-जृ-क्षु-पि-बा-नि-श्र** = 13. वाग्भट (अ. हृ. सू. ४/१) adds **कास** and counts श्रम-श्वास separately: वात, विट्, मूत्र, क्षव, तृट्, क्षुधा, निद्रा, कास, श्रमश्वास, जृम्भा, अश्रु, छर्दि, रेतस् = 13 as well, with कास in and उद्गार out of the first line.")}

{shloka("ah4", "१", ["वेगान्न धारयेद्वातविण्मूत्रक्षवतृट्क्षुधाम्", "निद्राकासश्रमश्वासजृम्भाश्रुच्छर्दिरेतसाम्"], "वात [अपान], विट्, मूत्र, छींक, प्यास, भूख, नींद, कास, श्रमजन्य श्वास, जम्हाई, आँसू, छर्दि और शुक्र के वेगों को न रोके।")}

### 4.2 Effects of suppression — key examples

{shloka("ca7", "६", ["बस्तिमेहनयोः शूलं मूत्रकृच्छ्रं शिरोरुजा", "विनामो वङ्क्षणानाहः स्याल्लिङ्गं मूत्रनिग्रहे"], "मूत्र रोकने से बस्ति और मेहन [लिङ्ग] में शूल, मूत्रकृच्छ्र, सिरदर्द, शरीर का झुकना और वंक्षण में आनाह होता है।")}

| Urge suppressed | Main features (च. सू. ७) | Treatment line |
|---|---|---|
| मूत्र | बस्ति-मेहन शूल, मूत्रकृच्छ्र, शिरोरुजा | स्वेद, अवगाह, अभ्यङ्ग, अवपीडक घृत, बस्ति |
| पुरीष | पक्वाशय-शिर शूल, वात-वर्च अप्रवृत्ति, पिण्डिकोद्वेष्टन, आध्मान | स्वेद, अभ्यङ्ग, वर्ति, बस्ति, प्रमाथि अन्न |
| शुक्र | मेढ्र-वृषण शूल, अङ्गमर्द, हृद्व्यथा, मूत्रविबन्ध | अभ्यङ्ग, अवगाह, मदिरा, ताम्रचूड, शालि, पय, मैथुन |
| अधोवात | विण्मूत्र-वात सङ्ग, आध्मान, वेदना, क्लम | स्नेह-स्वेद, वातानुलोमन |
| छर्दि | कण्डू, कोठ, अरुचि, व्यङ्ग, शोथ, पाण्डु, ज्वर, कुष्ठ, विसर्प | प्रच्छर्दन, धूम, लङ्घन, रक्तमोक्षण |
| क्षवथु | मन्यास्तम्भ, शिरःशूल, अर्दित, अर्धावभेदक, इन्द्रियदौर्बल्य | ऊर्ध्वजत्रु अभ्यङ्ग-स्वेद, धूम, नस्य |
| क्षुधा | कार्श्य, दौर्बल्य, वैवर्ण्य, अङ्गमर्द, भ्रम | स्निग्ध, उष्ण, लघु भोजन |
| पिपासा | कण्ठास्य शोष, बाधिर्य, श्रम, हृद्व्यथा | शीत तर्पण |
| निद्रा | जृम्भा, अङ्गमर्द, तन्द्रा, शिरोरोग, अक्षिगौरव | स्वप्न, संवाहन |

{shloka("ah4", "२२", ["रोगाः सर्वेऽपि जायन्ते वेगोदीरणधारणैः"], "वेगों को बलपूर्वक प्रवृत्त करने [उदीरण] और रोकने [धारण] — दोनों से सब रोग उत्पन्न होते हैं।", part=True)}

### 4.3 Urges that must be held — धारणीय वेग

{shloka("ca7", "२६–२७", ["इमांस्तु धारयेद्वेगान् हितार्थी प्रेत्य चेह च", "साहसानामशस्तानां मनोवाक्कायकर्मणाम्", "लोभशोकभयक्रोधमानवेगान् विधारयेत्", "नैर्लज्ज्येर्ष्यातिरागाणामभिध्यायाश्च बुद्धिमान्"], "इस लोक और परलोक में हित चाहने वाला मन, वाणी और शरीर के अप्रशस्त साहसिक कर्मों के इन वेगों को रोके — बुद्धिमान् लोभ, शोक, भय, क्रोध, मान, निर्लज्जता, ईर्ष्या, अतिराग और अभिध्या [पराया धन चाहना] के वेग रोके।")}

{box("key", "**अधारणीय = physical**, holding them makes disease. **धारणीय = mental/behavioural**, releasing them makes disease and social harm. This is the earliest statement that emotional regulation is preventive medicine.")}

### 4.4 Prevention of निज रोग — seasonal शोधन

{shloka("ca7", "४६–४९", ["माधवप्रथमे मासि नभस्यप्रथमे पुनः", "सहस्यप्रथमे चैव हारयेद्दोषसञ्चयम्", "स्निग्धस्विन्नशरीराणामूर्ध्वं चाधश्च नित्यशः", "बस्तिकर्म ततः कुर्यान्नस्यकर्म च बुद्धिमान्", "यथाक्रमं यथायोग्यमत ऊर्ध्वं प्रयोजयेत्", "रसायनानि सिद्धानि वृष्ययोगांश्च कालवित्", "रोगास्तथा न जायन्ते प्रकृतिस्थेषु धातुषु", "धातवश्चाभिवर्धन्ते जरा मान्द्यमुपैति च"], "माधव [वैशाख] से पहले के मास [चैत्र], नभस्य [भाद्रपद] से पहले [श्रावण] और सहस्य [पौष] से पहले [मार्गशीर्ष] में सञ्चित दोष निकाले। स्नेहन-स्वेदन किए शरीर में वमन-विरेचन, फिर बस्ति और नस्य कराए; उसके बाद क्रम और योग्यता से सिद्ध रसायन और वृष्य योग दे। इससे धातु प्राकृत रहते हैं, रोग उत्पन्न नहीं होते, धातु बढ़ते हैं और जरा मन्द हो जाती है।")}

{shloka("ah4", "३५", ["शीतोद्भवं दोषचयं वसन्ते विशोधयन् ग्रीष्मजमभ्रकाले", "घनात्यये वार्षिकमाशु सम्यक् प्राप्नोति रोगानृतुजान्न जातु"], "शीत में सञ्चित [कफ] दोष को वसन्त में, ग्रीष्म में सञ्चित [वात] को वर्षा में और वर्षा में सञ्चित [पित्त] को शरद् में शीघ्र और सम्यक् शोधित करने वाला ऋतुजन्य रोगों को कभी प्राप्त नहीं होता।")}

### 4.5 Prevention of आगन्तु रोग

{shloka("ca7", "५३–५४", ["त्यागः प्रज्ञापराधानामिन्द्रियोपशमः स्मृतिः", "देशकालात्मविज्ञानं सद्वृत्तस्यानुवर्तनम्", "आगन्तूनामनुत्पत्तावेष मार्गो निदर्शितः", "प्राज्ञः प्रागेव तत् कुर्याद्धितं विद्याद्यदात्मनः"], "प्रज्ञापराधों का त्याग, इन्द्रियों का संयम, स्मृति, देश-काल-आत्मा का ज्ञान और सद्वृत्त का पालन — यह आगन्तु रोगों की अनुत्पत्ति का मार्ग बताया गया है; बुद्धिमान् पहले से ही वह करे जिसे अपने लिए हितकर जाने।")}

### 4.6 Giving up a bad habit — पादांशिक क्रम

{shloka("ca7", "३६–३८", ["उचितादहिताद्धीमान् क्रमशो विरमेन्नरः", "हितं क्रमेण सेवेत क्रमश्चात्रोपदिश्यते", "प्रक्षेपापचये ताभ्यां क्रमः पादांशिको भवेत्", "एकान्तरं ततश्चोर्ध्वं द्व्यन्तरं त्र्यन्तरं तथा", "क्रमेणापचिता दोषाः क्रमेणोपचिता गुणाः", "सन्तो यान्त्यपुनर्भावमप्रकम्प्या भवन्ति च"], "बुद्धिमान् अभ्यस्त अहित से क्रमशः हटे और हित का क्रमशः सेवन करे। अहित को घटाने और हित को बढ़ाने का क्रम चौथाई-चौथाई भाग का हो — पहले एक दिन छोड़कर, फिर दो, फिर तीन दिन छोड़कर। क्रम से घटाए गए दोष फिर नहीं लौटते और क्रम से बढ़ाए गए गुण स्थिर हो जाते हैं।")}
""",
    infographic="""
> 🔑 **KEY**
>
> **अधारणीय (13, शारीरिक)** → suppression → वात 🔵 प्रतिलोम → उदावर्त and organ-specific disease
> **धारणीय (मानसिक, वाचिक, कायिक)** → release → प्रज्ञापराध → मानस + आगन्तु रोग
> **निज रोग prevention** = ऋतु-शोधन (वसन्त वमन · वर्षा बस्ति · शरद् विरेचन) → रसायन
> **आगन्तु prevention** = प्रज्ञापराध-त्याग · इन्द्रिय-उपशम · स्मृति · देश-काल-आत्म-ज्ञान · सद्वृत्त""",
    clinical="""
- **Holding urine** for long hours (drivers, teachers, health staff) is linked with urinary tract infection, bladder over-distension and voiding dysfunction; habitual stool withholding leads to chronic constipation, haemorrhoids and fissure; suppressing sleep raises accident and metabolic risk.
- **Emotional regulation:** chronic anger, hostility and stress are recognised cardiovascular risk factors; anger management and CBT are the modern धारणीय-वेग practice.
- **Habit change:** tapering (nicotine, alcohol, steroids) avoids withdrawal and relapse — the logic of पादांशिक क्रम.
- **Prevention of exogenous disease** today: injury prevention (helmet, seat belt), vaccination, safe food and water, avoiding high-risk behaviour — the same intention as प्रज्ञापराध-त्याग.""",
    exam=dict(
        weight="अधारणीय वेग with diseases is a classic 10-mark long answer; धारणीय वेग, प्रज्ञापराध and पादांशिक क्रम are short notes.",
        long=["Enumerate the अधारणीय वेग. Describe the diseases produced by suppression of any five and their management.",
              "Describe रोगानुत्पादनीय measures for निज and आगन्तु रोग according to चरक and वाग्भट."],
        short=["धारणीय वेग", "पादांशिक क्रम", "ऋतु-शोधन", "प्रज्ञापराध and आगन्तु रोग"],
        viva=["How many अधारणीय वेग in चरक?", "Which urge does वाग्भट add?", "Diseases from क्षवथु-धारण?", "Name four धारणीय वेग."],
    ),
    mistakes=[
        "Including कास in चरक's list. चरक has **उद्गार**; कास is in वाग्भट's list.",
        "Writing that all urges should be released. Mental urges like क्रोध and लोभ are **धारणीय**.",
        "Forgetting वेग-**उदीरण** (forcing an urge that has not come) — वाग्भट says it causes disease just like suppression.",
    ],
    q=[
        ("चरक के अधारणीय वेगों में नहीं", ["कास", "उद्गार", "जृम्भा", "बाष्प"], 0, "कास वाग्भट की सूची में है — अ. हृ. सू. ४/१"),
        ("निद्रा-वेग धारण की चिकित्सा", ["स्वप्न, संवाहन", "वमन", "लङ्घन", "धूमपान"], 0, "निद्राविधारणात्तत्र स्वप्नः संवाहनानि च — च. सू. ७/२३"),
        ("आदत छोड़ने का चरकोक्त क्रम", ["पादांशिक", "अर्धांशिक", "एकदम त्याग", "द्विगुण"], 0, "क्रमः पादांशिको भवेत् — च. सू. ७/३७"),
    ],
))

# ------------------------------------------------------------ 06 sadvritta
NOTES.append(dict(
    n=6, slug="sadvritta",
    title="सद्वृत्त — शारीरिक, वाचिक, मानसिक और सामाजिक सदाचार (code of right conduct)",
    unit="Paper I · Unit 6 — Sadvritta",
    glance="""
सद्वृत्त (good conduct) is the ethical, social and hygienic code that keeps the mind and senses healthy.
चरक says following it achieves two things at once — आरोग्य (health) and इन्द्रियविजय (mastery of the senses).
वाग्भट: every being acts for happiness, and there is no happiness without धर्म — so be devoted to धर्म; avoid the ten पाप कर्म of body, speech and mind.
The code covers personal hygiene, behaviour with others, conduct in public, sexual conduct, study and the treatment of all beings as oneself.
Its reward: a disease-free life of a hundred years, good name and the friendship of all beings.""",
    objectives=[
        "Define सद्वृत्त and state its two results (आरोग्य, इन्द्रियविजय).",
        "Classify सद्वृत्त into वैयक्तिक, सामाजिक, मानसिक, धार्मिक and अध्ययन-related rules with examples.",
        "List the दश पाप कर्म (कायिक 3, वाचिक 4, मानसिक 3).",
        "Quote the summary verse of सद्व्रत (अ. हृ. सू. २/४६).",
        "Relate सद्वृत्त to mental health, social health and medical ethics.",
    ],
    terms=[
        ("सद्वृत्त", "good conduct", "च. सू. ८/१७–१८"),
        ("इन्द्रियविजय", "mastery over the senses", "च. सू. ८/१८"),
        ("सद्व्रत", "vow of right conduct", "अ. हृ. सू. २/४६"),
        ("पाप कर्म (दशविध)", "ten sinful acts", "अ. हृ. सू. २/२१–२२"),
        ("आर्द्रसन्तानता", "a heart that stays moist — compassion", "अ. हृ. सू. २/४६"),
        ("युगमात्रदृक्", "looking a yoke's length ahead while walking", "अ. हृ. सू. २/३२"),
        ("पूर्वाभिभाषी", "one who greets first", "अ. हृ. सू. २/२६"),
    ],
    core=f"""
### 4.1 Why सद्वृत्त

{shloka("ca8", "१७", ["तस्मादात्महितं चिकीर्षता सर्वेण सर्वं सर्वदा स्मृतिमास्थाय सद्वृत्तमनुष्ठेयम्"], "इसलिए अपना हित चाहने वाले हर व्यक्ति को सदा स्मृति रखकर सम्पूर्ण सद्वृत्त का पालन करना चाहिए।", part=True)}

{shloka("ca8", "१८", ["तद्ध्यनुतिष्ठन् युगपत् सम्पादयत्यर्थद्वयमारोग्यमिन्द्रियविजयं चेति"], "उसका पालन करने वाला एक साथ दो प्रयोजन सिद्ध करता है — आरोग्य और इन्द्रियविजय।", part=True)}

{shloka("ah2", "२०", ["सुखार्थाः सर्वभूतानां मताः सर्वाः प्रवृत्तयः", "सुखं च न विना धर्मात्तस्माद्धर्मपरो भवेत्"], "सब प्राणियों की सारी प्रवृत्तियाँ सुख के लिए मानी गई हैं; और धर्म के बिना सुख नहीं, इसलिए धर्मपरायण बने।")}

### 4.2 The ten पाप कर्म to give up

{shloka("ah2", "२१–२२", ["हिंसास्तेयान्यथाकामं पैशुन्यं परुषानृते", "सम्भिन्नालापं व्यापादमभिध्यां दृग्विपर्ययम्", "पापं कर्मेति दशधा कायवाङ्मानसैस्त्यजेत्"], "हिंसा, चोरी, अन्यथा काम [अनुचित यौन आचरण], चुगली, कठोर वचन, असत्य, असम्बद्ध प्रलाप, व्यापाद [द्रोह], अभिध्या [पराया धन चाहना] और दृष्टि-विपर्यय [मिथ्या धारणा] — इन दस प्रकार के पाप कर्मों को शरीर, वाणी और मन से त्याग दे।", part=True)}

{box("mem", "**कायिक 3** — हिंसा, स्तेय, अन्यथाकाम · **वाचिक 4** — पैशुन्य, परुष, अनृत, सम्भिन्नालाप · **मानसिक 3** — व्यापाद, अभिध्या, दृग्विपर्यय = **10**.")}

### 4.3 Toward all beings

{shloka("ah2", "२३", ["अवृत्तिव्याधिशोकार्ताननुवर्तेत शक्तितः", "आत्मवत्सततं पश्येदपि कीटपिपीलिकम्"], "जीविका-हीन, रोगी और शोक से पीड़ितों की यथाशक्ति सहायता करे; कीड़े और चींटी को भी सदा अपने समान देखे।")}

{shloka("ca8", "१८", ["क्रुद्धानामनुनेता, भीतानामाश्वासयिता, दीनानामभ्युपपत्ता"], "[सज्जन] क्रोधितों को शान्त करने वाला, डरे हुओं को आश्वासन देने वाला और दीनों की सहायता करने वाला हो।", part=True)}

### 4.4 Speech and manners

{shloka("ah2", "२६", ["काले हितं मितं ब्रूयादविसंवादि पेशलम्", "पूर्वाभिभाषी सुमुखः सुशीलः करुणामृदुः"], "समय पर हितकर, थोड़ा, अविरोधी और मधुर बोले; पहले अभिवादन करने वाला, प्रसन्नमुख, सुशील, करुणा से कोमल हो।")}

### 4.5 Personal hygiene and public conduct

अ. हृ. सू. २/३१ asks for short-cut body hair, nails and beard, clean feet and excretory orifices, a daily bath, pleasant smell and a neat, not gaudy, dress *(the saved witness of this line has OCR slips, so it is not boxed; listed for review)*.

{shloka("ah2", "३२", ["धारयेत्सततं रत्नसिद्धमन्त्रमहौषधीः", "सातपत्रपदत्राणो विचरेद्युगमात्रदृक्"], "रत्न, सिद्ध मन्त्र और महौषधि सदा धारण करे; छाता और जूते लेकर, एक युग [लगभग चार हाथ] आगे देखते हुए चले।")}

Further rules in च. सू. ८/१८–२९: worship elders and teachers; cut hair and nails thrice a fortnight; do not sneeze, laugh or yawn with the mouth uncovered; do not urinate on roads or near water; avoid company of the wicked; do not study at सन्ध्या or during storms and eclipses; do not have intercourse with a woman who is unwilling, ill, menstruating or another's wife; stop exercise before fatigue.

{shloka("ca8", "२०", ["नानृतं ब्रूयात्, नान्यस्वमाददीत"], "असत्य न बोले, दूसरे का धन न ले।", part=True)}

### 4.6 The essence — सद्व्रत

{shloka("ah2", "४६", ["आर्द्रसन्तानता त्यागः कायवाक्चेतसां दमः", "स्वार्थबुद्धिः परार्थेषु पर्याप्तमिति सद्व्रतम्"], "करुणा से भीगा हृदय, त्याग, शरीर-वाणी-मन का संयम और दूसरों के कार्य में अपने कार्य जैसी बुद्धि — इतना ही सद्व्रत के लिए पर्याप्त है।")}

### 4.7 The reward

{shloka("ca8", "३२–३३", ["नृलोकमापूरयते यशसा साधुसम्मतः", "धर्मार्थावेति भूतानां बन्धुतामुपगच्छति", "परान् सुकृतिनो लोकान् पुण्यकर्मा प्रपद्यते", "तस्माद्वृत्तमनुष्ठेयमिदं सर्वेण सर्वदा"], "[सद्वृत्त का पालन करने वाला] सज्जनों द्वारा सम्मानित होकर यश से मनुष्यलोक को भर देता है, धर्म और अर्थ पाता है, सब प्राणियों का बन्धु बनता है और पुण्यकर्मा होकर उत्तम लोकों को प्राप्त होता है; इसलिए यह वृत्त सबको सदा पालन करना चाहिए।")}
""",
    infographic="""
> 🔑 **KEY** — सद्वृत्त in five circles
>
> **वैयक्तिक** (hygiene, dress, nails, footwear, umbrella) → **मानसिक** (इन्द्रियसंयम, क्रोध-लोभ त्याग) → **वाचिक** (हित-मित-प्रिय, सत्य) → **सामाजिक** (help the poor, sick, afraid; respect elders, guests) → **धार्मिक / नैतिक** (दश पाप-कर्म त्याग, आत्मवत् सर्वभूतेषु)
> Result → आरोग्य + इन्द्रियविजय → शतायु, यश""",
    clinical="""
**Social and mental dimensions of health** (WHO) are what सद्वृत्त targets. Modern parallels:
- *Personal hygiene* — hand-washing, nail and hair care, clean clothing and footwear prevent faeco-oral, skin and helminth infections (e.g., footwear prevents hookworm).
- *Respiratory etiquette* — covering the mouth while sneezing, coughing and yawning (TB, influenza, COVID-19 guidance).
- *Sanitation* — no open defecation or urination near water sources (Swachh Bharat Mission, launched 2 Oct 2014).
- *Mental health promotion* — social support, altruism, forgiveness and anger control are associated with lower depression and better cardiovascular outcomes.
- *Road safety* — walking attentively (युगमात्रदृक्), helmets and seat belts.""",
    exam=dict(
        weight="सद्वृत्त is a standard 10-mark long answer; दश पाप कर्म and the सद्व्रत verse are frequent short notes and viva items.",
        long=["Define सद्वृत्त. Describe its classification with examples and its importance in health promotion."],
        short=["दश पाप कर्म", "सद्व्रत (अ. हृ. सू. २/४६)", "Social conduct in सद्वृत्त", "Hygiene rules in सद्वृत्त"],
        viva=["Two results of सद्वृत्त per चरक?", "Name the वाचिक पाप कर्म.", "What is युगमात्रदृक्?", "How often should hair and nails be cut (चरक)?"],
    ),
    mistakes=[
        "Treating सद्वृत्त as only religious rules. चरक's stated goals are **आरोग्य and इन्द्रियविजय** — health outcomes.",
        "Counting दश पाप कर्म wrongly — it is 3 कायिक + 4 वाचिक + 3 मानसिक.",
    ],
    q=[
        ("चरक के अनुसार सद्वृत्त से एक साथ सिद्ध होते हैं", ["आरोग्य और इन्द्रियविजय", "धन और यश", "बल और वर्ण", "आयु और मेधा"], 0, "च. सू. ८/१८"),
        ("वाचिक पाप कर्मों की संख्या", ["४", "३", "५", "२"], 0, "पैशुन्य, परुष, अनृत, सम्भिन्नालाप — अ. हृ. सू. २/२१–२२"),
        ("'आर्द्रसन्तानता' का अर्थ", ["करुणामय हृदय", "जल-स्नान", "सन्तान-प्राप्ति", "स्नेहन"], 0, "अ. हृ. सू. २/४६"),
    ],
))

# ------------------------------------------------------------ 07 ahara
NOTES.append(dict(
    n=7, slug="ahara-poshana",
    title="आहार — आहारविधि विधान, आठ आहारविधि-विशेषायतन, पथ्य, विरुद्ध आहार और पोषण (diet and nutrition)",
    unit="Paper I · Unit 7 — Ahara",
    glance="""
आहार (food) is the first उपस्तम्भ; चरक calls properly taken food the very प्राण (life) of living beings.
How to eat is given as आहारविधि विधान (12 rules: hot, unctuous, in measure, after digestion, non-contradictory, in a pleasant place, not too fast, not too slow, without talking or laughing, with attention, knowing oneself).
What decides whether a food helps or harms is the आहारविधि-विशेषायतन (8 factors): प्रकृति, करण, संयोग, राशि, देश, काल, उपयोगसंस्था, उपयोक्ता.
मात्रा depends on अग्नि; foods to use daily (शालि, षष्टिक, मुद्ग, सैन्धव, आमलक, यव, आन्तरिक्ष जल, पय, घृत, जाङ्गल मांस, मधु) and to avoid habitually are listed in च. सू. ५.
The modern side — macronutrients, micronutrient deficiencies, balanced diet, malnutrition, food hygiene and adulteration — belongs to the same unit.""",
    objectives=[
        "Explain the importance of आहार with the shlokas of च. सू. २७ and २८.",
        "List and explain the 12 rules of आहारविधि विधान (च. वि. १/२४–२५).",
        "Describe the 8 आहारविधि-विशेषायतन with examples.",
        "Explain मात्रा, नित्य सेवनीय द्रव्य and विरुद्ध आहार.",
        "Outline modern nutrition: proximate principles, deficiency diseases, balanced diet, nutritional programmes, food hygiene.",
    ],
    terms=[
        ("आहार", "food, what is taken in", "च. सू. ११/३५"),
        ("अन्नपान", "food and drink", "च. सू. २७/३"),
        ("आहारविधि विधान", "rules for eating", "च. वि. १/२४"),
        ("आहारविधि-विशेषायतन", "eight determinants of wholesomeness", "च. वि. १/२१"),
        ("मात्राशी", "one who eats in proper measure", "च. सू. ५/३"),
        ("पथ्य / हित", "wholesome", "च. सू. २५/३१"),
        ("विरुद्ध आहार", "incompatible food", "च. सू. २६/१०२–१०३"),
        ("सात्म्य", "habituated / suitable", "च. वि. १/२५"),
    ],
    core=f"""
### 4.1 Food as life

{shloka("ca27", "३", ["इष्टवर्णगन्धरसस्पर्शं विधिविहितमन्नपानं प्राणिनां प्राणिसंज्ञकानां प्राणमाचक्षते कुशलाः प्रत्यक्षफलदर्शनात्"], "इष्ट वर्ण, गन्ध, रस और स्पर्श वाले, विधिपूर्वक तैयार किए गए अन्न-पान को कुशल [वैद्य] प्राणियों का प्राण कहते हैं, क्योंकि इसका फल प्रत्यक्ष दिखता है।", part=True)}

{shloka("ca28", "४१", ["न रागान्नाप्यविज्ञानाद् आहारान् उपयोजयेत्", "परीक्ष्य हितमश्नीयाद्देहो ह्य् आहारसंभवः"], "राग [लालच] से या अज्ञान से आहार का सेवन न करे; परीक्षा करके हितकर खाए, क्योंकि देह आहार से ही बनता है।")}

{shloka("ca25", "३१", ["हिताहारोपयोग एक एव पुरुषवृद्धिकरो भवति, अहिताहारोपयोगः पुनर्व्याधिनिमित्तमिति"], "हितकर आहार का सेवन ही अकेला पुरुष की वृद्धि करने वाला है, और अहित आहार का सेवन रोग का कारण है।")}

### 4.2 How to eat — आहारविधि विधान

{shloka("vi1", "२४", ["तत्रेदमाहारविधिविधानमरोगाणामातुराणां चापि केषाञ्चित् काले प्रकृत्यैव हिततमं भुञ्जानानां भवति- उष्णं, स्निग्धं, मात्रावत्, जीर्णे वीर्याविरुद्धम्, इष्टे देशे, इष्टसर्वोपकरणं, नातिद्रुतं, नातिविलम्बितम्, अजल्पन्, अहसन्, तन्मना भुञ्जीत, आत्मानमभिसमीक्ष्य सम्यक्"], "स्वस्थों और कुछ रोगियों के लिए भी, उचित समय पर भोजन करने की यह विधि स्वभावतः अत्यन्त हितकर है — गर्म, स्निग्ध, मात्रा में, पिछला भोजन पचने पर, वीर्य-विरोधी न हो, इष्ट स्थान पर, सब इष्ट साधनों के साथ, न बहुत जल्दी, न बहुत देर से, बिना बोले, बिना हँसे, मन लगाकर और अपने [सात्म्य] को भली-भाँति देखकर भोजन करे।")}

{box("mem", "**12 rules** — उष्ण · स्निग्ध · मात्रावत् · जीर्णे · वीर्य-अविरुद्ध · इष्ट देश · इष्ट उपकरण · न अतिद्रुत · न अतिविलम्बित · अजल्पन्-अहसन् · तन्मना · आत्मानम् अभिसमीक्ष्य.")}

Why उष्ण? चरक (च. वि. १/२५) explains each rule: hot food tastes better, kindles the digestive fire, digests quickly, moves वात downward and reduces कफ; स्निग्ध food also nourishes the body and strengthens the senses; मात्रावत् food prolongs life without troubling the दोष, and so on for every rule.

### 4.3 What makes a food wholesome — 8 आहारविधि-विशेषायतन

{shloka("vi1", "२१", ["तत्र खल्विमान्यष्टावाहारविधिविशेषायतनानि भवन्ति; तद्यथा- प्रकृतिकरणसंयोगराशिदेशकालोपयोगसंस्थोपयोक्त्रष्टमानि"], "आहारविधि के ये आठ विशेषायतन हैं — प्रकृति, करण, संयोग, राशि, देश, काल, उपयोगसंस्था और आठवाँ उपयोक्ता।", part=True)}

| आयतन | meaning | example |
|---|---|---|
| प्रकृति | natural qualities of the food | माष गुरु, मुद्ग लघु |
| करण | processing (संस्कार) | rice cooked becomes लघु; heating honey makes it harmful |
| संयोग | combination | honey + ghee in equal quantity is विरुद्ध |
| राशि | quantity — total (सर्वग्रह) and of each item (परिग्रह) | मात्रा decides benefit |
| देश | place of origin and of the eater | आनूप, जाङ्गल |
| काल | time — daily (state of digestion) and seasonal/age | eat only after digestion |
| उपयोगसंस्था | rules of eating | the 12 rules above |
| उपयोक्ता | the eater — his ओकसात्म्य, अग्नि | the final judge |

### 4.4 Quantity — मात्रा

{shloka("ca5", "३", ["मात्राशी स्यात्। आहारमात्रा पुनरग्निबलापेक्षिणी"], "मनुष्य मात्रा से भोजन करने वाला हो; आहार की मात्रा अग्नि के बल पर निर्भर है।")}

{shloka("ca5", "८", ["मात्रावद्ध्यशनमशितमनुपहत्य प्रकृतिं बलवर्णसुखायुषा योजयत्युपयोक्तारमवश्यमिति"], "मात्रापूर्वक खाया भोजन प्रकृति को हानि पहुँचाए बिना खाने वाले को अवश्य बल, वर्ण, सुख और आयु से युक्त करता है।")}

Heavy foods are taken to a third or a half of satiety; even light foods not to excess (च. सू. ५/७). The stomach is commonly taught as divided into parts — solid, liquid and space for दोष movement (from विमान २).

### 4.5 Foods for daily use

{shloka("ca5", "१२", ["षष्टिकाञ्छालिमुद्गांश्च सैन्धवामलके यवान्", "आन्तरीक्षं पयः सर्पिर्जाङ्गलं मधु चाभ्यसेत्"], "षष्टिक और शालि चावल, मूँग, सैन्धव, आँवला, जौ, आकाश का [वर्षा] जल, दूध, घी, जाङ्गल मांस और मधु का नित्य अभ्यास करे।")}

Not for habitual use (च. सू. ५/१०–११): वल्लूर (dried meat), शुष्क शाक, शालूक, बिस, कूर्चिका, किलाट, pork, beef, buffalo meat, fish, curd, माष, यवक.

### 4.6 Incompatible food — विरुद्ध आहार

{shloka("ca26", "१०२–१०३", ["षाण्ढ्यान्ध्यवीसर्पदकोदराणां विस्फोटकोन्मादभगंदराणाम्", "मूर्छामदाध्मानगलग्रहाणां पाण्ड्वामयस्यामविषस्य चैव", "किलासकुष्ठग्रहणीगदानां शोथाम्लपित्तज्वरपीनसानाम्", "संतानदोषस्य तथैव मृत्योर् विरुद्धमन्नं प्रवदन्ति हेतुम्"], "नपुंसकता, अन्धता, विसर्प, जलोदर, विस्फोटक, उन्माद, भगन्दर, मूर्च्छा, मद, आध्मान, गलग्रह, पाण्डु, आमविष, किलास, कुष्ठ, ग्रहणी रोग, शोथ, अम्लपित्त, ज्वर, पीनस, सन्तान-दोष और मृत्यु का कारण विरुद्ध अन्न को बताते हैं।")}

(18 types of विरुद्ध — देश, काल, अग्नि, मात्रा, सात्म्य, दोष, संस्कार, वीर्य, कोष्ठ, अवस्था, क्रम, परिहार, उपचार, पाक, संयोग, हृद्, सम्पद्, विधि — are detailed in the Agada Tantra notes.)
""",
    infographic="""
> 🔑 **KEY**
>
> **आहार → रस → धातु** · मात्रा ∝ अग्नि
> **How:** 12 rules (च. वि. १/२४) · **What decides:** 8 आयतन (प्रकृति, करण, संयोग, राशि, देश, काल, उपयोगसंस्था, उपयोक्ता)
> **Modern plate:** cereals + pulses (protein complementation) + vegetables/fruits + milk/curd + small fat/sugar; iodised salt; safe water""",
    clinical="""
**Proximate principles:** carbohydrate 4 kcal/g, protein 4 kcal/g, fat 9 kcal/g. Cereal–pulse combinations improve protein quality (lysine from pulses, methionine from cereals) — dal-chawal is a good example.
**Common deficiency diseases:** vitamin A — night blindness, Bitot's spots, xerophthalmia; vitamin D — rickets, osteomalacia; thiamine — beriberi; niacin — pellagra (dermatitis, diarrhoea, dementia); vitamin C — scurvy; iodine — goitre, cretinism; iron — anaemia. WHO anaemia cut-offs (Hb): adult men <13 g/dL, non-pregnant women <12, pregnant women <11, children 6–59 months <11.
**Protein-energy malnutrition:** kwashiorkor (oedema, flaky-paint skin) and marasmus (severe wasting).
**Indian nutrition programmes:** ICDS (1975) supplementary nutrition; PM-POSHAN (school mid-day meal, earlier MDM); National Iodine Deficiency Disorders Control Programme; Anemia Mukt Bharat; vitamin A prophylaxis. Check current names and doses in the latest MoHFW guidelines.
**Food hygiene and law:** Food Safety and Standards Act, 2006 (FSSAI) replaced the PFA Act 1954. Common adulterants: metanil yellow in turmeric/dal, argemone oil in mustard oil (epidemic dropsy), Kesari dal (lathyrism — *Lathyrus sativus*, BOAA toxin).
**Mindful eating** — eating slowly, without screens, with attention — is now studied for weight control and glycaemic response, echoing तन्मना and नातिद्रुत.""",
    exam=dict(
        weight="आहारविधि विधान and the 8 आयतन are among the most frequently asked long answers of the subject; deficiency diseases and balanced diet come in Paper II short notes too.",
        long=["Describe आहारविधि विधान and आहारविधि-विशेषायतन with examples.",
              "Write the importance of आहार in स्वस्थवृत्त. Add a note on balanced diet and deficiency disorders."],
        short=["आहारविधि-विशेषायतन", "मात्राशी", "नित्य सेवनीय आहार द्रव्य", "Kwashiorkor vs marasmus", "Food adulteration"],
        viva=["Name the 8 आहारविधि-विशेषायतन.", "Why should food be उष्ण?", "Which disease is caused by argemone oil?", "Calories per gram of fat?"],
    ),
    mistakes=[
        "Listing 'मात्रा' among the 8 आयतन. The quantity आयतन is called **राशि**; मात्रा is a separate rule of eating.",
        "Writing the rules of eating from च. सू. ५. They are in **च. वि. १/२४–२५** (रसविमान).",
        "Confusing epidemic dropsy (argemone oil) with lathyrism (Kesari dal).",
    ],
    q=[
        ("आहारविधि-विशेषायतनों की संख्या", ["८", "१२", "१०", "६"], 0, "च. वि. १/२१"),
        ("आहार की मात्रा किस पर निर्भर है?", ["अग्निबल", "देह-भार", "ऋतु", "आयु"], 0, "आहारमात्रा पुनरग्निबलापेक्षिणी — च. सू. ५/३"),
        ("Argemone oil मिलावट से", ["Epidemic dropsy", "Lathyrism", "Pellagra", "Beriberi"], 0, "Food adulteration — standard public-health fact"),
    ],
))

# ------------------------------------------------------------ 08 rasayana for swastha
NOTES.append(dict(
    n=8, slug="rasayana-for-swastha",
    title="स्वस्थ के लिए रसायन — परिभाषा, प्रकार, मेध्य रसायन, आचार रसायन (rejuvenation for the healthy)",
    unit="Paper I · Unit 8 — Rasayana for Swastha",
    glance="""
चरक divides medicine into two: स्वस्थस्य ऊर्जस्कर (strengthening the healthy) and आर्तस्य रोगनुत् (curing the sick); the first is रसायन and वृष्य.
रसायन is the means of obtaining the best रस and other धातु — hence long life, memory, intelligence, health, youth, lustre, voice and strength.
Two methods: कुटीप्रावेशिक (inside a special hut, intensive) and वातातपिक (outdoor, in daily life).
मेध्य रसायन (for intellect): मण्डूकपर्णी, यष्टीमधु, गुडूची, शङ्खपुष्पी — शङ्खपुष्पी is the best.
आचार रसायन: a person who is truthful, free of anger, non-violent, calm, compassionate, with balanced sleep, gets the full benefit of रसायन — or gets रसायन effects by conduct alone.""",
    objectives=[
        "Define रसायन and place it in चरक's two-fold division of भेषज.",
        "List the benefits of रसायन (च. चि. १/१/७–८).",
        "Describe the types — कुटीप्रावेशिक/वातातपिक; काम्य, नैमित्तिक, आजस्रिक; मेध्य; आचार रसायन.",
        "Explain आचार रसायन and its relevance to mental health.",
        "Relate रसायन to modern concepts — antioxidants, immunomodulation, healthy ageing.",
    ],
    terms=[
        ("रसायन", "the way to attain best रस etc.; rejuvenation", "च. चि. १/१/८"),
        ("ऊर्जस्कर", "strength-giving", "च. चि. १/१/४–५"),
        ("कुटीप्रावेशिक", "rasayana taken inside a special hut", "च. चि. १/१/१६"),
        ("वातातपिक", "rasayana taken while living normally (exposed to wind and sun)", "च. चि. १/१/१६"),
        ("मेध्य रसायन", "rasayana for intellect and memory", "च. चि. १/३/३०–३१"),
        ("आचार रसायन", "rejuvenation through conduct", "च. चि. १/४/३०–३५"),
        ("आजस्रिक", "daily-use rasayana food (e.g., milk, ghee)", "commentary"),
    ],
    core=f"""
### 4.1 Two kinds of medicine

{shloka("ci1", "१/४–५", ["भेषजं द्विविधं च तत्", "स्वस्थस्योर्जस्करं किञ्चित् किञ्चिदार्तस्य रोगनुत्", "स्वस्थस्योर्जस्करं यत्तु तद्वृष्यं तद्रसायनम्"], "भेषज दो प्रकार का है — कुछ स्वस्थ को ऊर्जा देने वाला, कुछ रोगी का रोग दूर करने वाला। जो स्वस्थ को ऊर्जा देता है वह वृष्य और रसायन है।", part=True)}

### 4.2 What रसायन gives

{shloka("ci1", "१/७–८", ["दीर्घमायुः स्मृतिं मेधामारोग्यं तरुणं वयः", "प्रभावर्णस्वरौदार्यं देहेन्द्रियबलं परम्", "वाक्सिद्धिं प्रणतिं कान्तिं लभते ना रसायनात्", "लाभोपायो हि शस्तानां रसादीनां रसायनम्"], "रसायन से मनुष्य दीर्घ आयु, स्मृति, मेधा, आरोग्य, तरुण अवस्था, प्रभा, वर्ण, स्वर की उदारता, शरीर और इन्द्रियों का उत्तम बल, वाक्सिद्धि, प्रणति [सम्मान] और कान्ति पाता है; क्योंकि प्रशस्त रस आदि [धातुओं] को प्राप्त करने का उपाय ही रसायन है।")}

{box("key", "**निरुक्ति:** रस (and the धातु after it) + अयन (way of attaining) — रसायन = the path to excellent धातु. Benefits to remember: **दीर्घायु, स्मृति, मेधा, आरोग्य, तरुण वय, प्रभा-वर्ण-स्वर, देहेन्द्रिय बल**.")}

### 4.3 Methods of administration

{shloka("ci1", "१/१६", ["रसायनानां द्विविधं प्रयोगमृषयो विदुः", "कुटीप्रावेशिकं चैव वातातपिकमेव च"], "ऋषि रसायनों के प्रयोग को दो प्रकार का जानते हैं — कुटीप्रावेशिक और वातातपिक।")}

Other classifications (from commentaries and later texts): **काम्य** (for a desire — प्राणकामीय, मेधाकामीय, श्रीकामीय), **नैमित्तिक** (for a disease, e.g., शिलाजतु in प्रमेह), **आजस्रिक** (daily dietary — milk, ghee). For स्वस्थ, the practical forms are वातातपिक, आजस्रिक, मेध्य and आचार रसायन. Commonly used single drugs: आमलकी, हरीतकी, गुडूची, अश्वगन्धा, शतावरी, पिप्पली (in वर्धमान form, under supervision), च्यवनप्राश and ब्राह्म रसायन as formulations.

### 4.4 मेध्य रसायन

{shloka("ci1", "३/३०–३१", ["मण्डूकपर्ण्याः स्वरसः प्रयोज्यः क्षीरेण यष्टीमधुकस्य चूर्णम्", "रसो गुडूच्यास्तु समूलपुष्प्याः कल्कः प्रयोज्यः खलु शङ्खपुष्प्याः", "आयुःप्रदान्यामयनाशनानि बलाग्निवर्णस्वरवर्धनानि", "मेध्यानि चैतानि रसायनानि मेध्या विशेषेण च शङ्खपुष्पी"], "मण्डूकपर्णी का स्वरस, दूध के साथ यष्टीमधु का चूर्ण, मूल-पुष्प सहित गुडूची का रस और शङ्खपुष्पी का कल्क प्रयोग करे। ये रसायन आयु देने वाले, रोग नाशक, बल-अग्नि-वर्ण-स्वर बढ़ाने वाले और मेध्य हैं; शङ्खपुष्पी विशेष रूप से मेध्य है।")}

{box("mem", "**4 मेध्य रसायन** — मण्डूकपर्णी (स्वरस) · यष्टीमधु (चूर्ण + क्षीर) · गुडूची (स्वरस) · शङ्खपुष्पी (कल्क) — the best: **शङ्खपुष्पी**.")}

### 4.5 आचार रसायन

{shloka("ci1", "४/३०–३५", ["सत्यवादिनमक्रोधं निवृत्तं मद्यमैथुनात्", "अहिंसकमनायासं प्रशान्तं प्रियवादिनम्", "जपशौचपरं धीरं दाननित्यं तपस्विनम्", "देवगोब्राह्मणाचार्यगुरुवृद्धार्चने रतम्", "आनृशंस्यपरं नित्यं नित्यं करुणवेदिनम्", "समजागरणस्वप्नं नित्यं क्षीरघृताशिनम्", "देशकालप्रमाणज्ञं युक्तिज्ञमनहङ्कृतम्", "शस्ताचारमसङ्कीर्णमध्यात्मप्रवणेन्द्रियम्", "उपासितारं वृद्धानामास्तिकानां जितात्मनाम्", "धर्मशास्त्रपरं विद्यान्नरं नित्यरसायनम्", "गुणैरेतैः समुदितैः प्रयुङ्क्ते यो रसायनम्", "रसायनगुणान् सर्वान् यथोक्तान् स समश्नुते"], "सत्य बोलने वाला, क्रोध-रहित, मद्य और मैथुन [की अति] से निवृत्त, अहिंसक, अधिक श्रम न करने वाला, शान्त, प्रिय बोलने वाला, जप और शौच में तत्पर, धीर, नित्य दान करने वाला, तपस्वी, देवता-गौ-ब्राह्मण-आचार्य-गुरु-वृद्धों की पूजा में रत, क्रूरता-रहित, सदा करुणा रखने वाला, जागने और सोने में सम, नित्य दूध-घी खाने वाला, देश-काल-मात्रा का ज्ञाता, युक्ति जानने वाला, अहंकार-रहित, प्रशस्त आचार वाला, असंकीर्ण, अध्यात्म की ओर उन्मुख इन्द्रियों वाला, वृद्धों, आस्तिकों और जितात्माओं का सेवक और धर्मशास्त्र में तत्पर — ऐसे मनुष्य को नित्य-रसायन जानो। इन गुणों से युक्त होकर जो रसायन लेता है, वह बताए गए सब रसायन-गुण पाता है।")}

{box("key", "आचार रसायन works two ways: (1) conduct alone has a rejuvenating effect (नित्यरसायन); (2) it is the **pre-condition** for drug रसायन to give full results. It overlaps with सद्वृत्त (Note 6).")}
""",
    infographic="""
> 🔑 **KEY**
>
> भेषज → [ स्वस्थस्य ऊर्जस्कर → **रसायन**, वृष्य ] · [ आर्तस्य रोगनुत् ]
> रसायन → प्रयोग: कुटीप्रावेशिक | वातातपिक · उद्देश्य: काम्य | नैमित्तिक | आजस्रिक · विशेष: **मेध्य** (शङ्खपुष्पी श्रेष्ठ) · **आचार** (conduct)""",
    clinical="""
Research on रसायन drugs studies them as **adaptogens, antioxidants and immunomodulators** (e.g., आमलकी rich in vitamin C and polyphenols; अश्वगन्धा in stress and sleep trials; गुडूची as an immunomodulator). Evidence quality varies; claims should follow the trial data, not marketing.
**Safety:** some herbal products have been found contaminated with heavy metals; गुडूची has been discussed in case reports of liver injury (contested). Use quality-tested products and supervised doses.
**Healthy ageing** (WHO Decade of Healthy Ageing 2021–2030) stresses physical activity, nutrition, social engagement and purpose — closely matching आचार रसायन's calm mind, compassion, balanced sleep and company of the wise.
**Psychoneuroimmunology:** chronic stress raises cortisol and inflammatory markers and lowers immunity; positive emotion and social support are linked with better immune responses — the biological plausibility of आचार रसायन.""",
    exam=dict(
        weight="आचार रसायन is a favourite short note; रसायन definition, types and benefits form a regular long answer in Paper I.",
        long=["Define रसायन. Describe its classification, benefits and the role of रसायन in स्वस्थवृत्त.", "Write about आचार रसायन and मेध्य रसायन."],
        short=["आचार रसायन", "मेध्य रसायन", "कुटीप्रावेशिक vs वातातपिक", "रसायन — निरुक्ति and benefits"],
        viva=["Best मेध्य drug according to चरक?", "Two methods of रसायन प्रयोग?", "Which form of रसायन needs no drug?", "Give an example of आजस्रिक रसायन."],
    ),
    mistakes=[
        "Writing that रसायन is only for the old. चरक places it under **स्वस्थस्य ऊर्जस्कर** for all healthy people of suitable age.",
        "Naming ब्राह्मी as चरक's 4th मेध्य drug in this verse. The four are **मण्डूकपर्णी, यष्टीमधु, गुडूची, शङ्खपुष्पी**.",
    ],
    q=[
        ("चरक के अनुसार विशेष मेध्य", ["शङ्खपुष्पी", "मण्डूकपर्णी", "गुडूची", "यष्टीमधु"], 0, "मेध्या विशेषेण च शङ्खपुष्पी — च. चि. १/३/३१"),
        ("रसायन प्रयोग के दो प्रकार", ["कुटीप्रावेशिक, वातातपिक", "काम्य, नैमित्तिक", "शमन, शोधन", "आभ्यन्तर, बाह्य"], 0, "च. चि. १/१/१६"),
        ("'स्वस्थस्य ऊर्जस्करम्' भेषज है", ["रसायन, वृष्य", "शोधन", "शमन", "लङ्घन"], 0, "च. चि. १/१/५"),
    ],
))

# ------------------------------------------------------------ 09 yoga
NOTES.append(dict(
    n=9, slug="yoga-ashtanga-asana-pranayama-shatkarma",
    title="योग — परिभाषा, अष्टाङ्ग योग, आसन, प्राणायाम, षट्कर्म (yoga for health)",
    unit="Paper I · Unit 9 — Yoga",
    glance="""
पतञ्जलि defines योग as चित्तवृत्तिनिरोध (stilling the fluctuations of the mind); then the seer rests in his own nature.
अष्टाङ्ग योग (eight limbs): यम, नियम, आसन, प्राणायाम, प्रत्याहार, धारणा, ध्यान, समाधि — the first five are बहिरङ्ग (outer), the last three अन्तरङ्ग (inner).
आसन is स्थिरसुख (steady and comfortable); प्राणायाम is the break in the flow of inhalation and exhalation after आसन is mastered.
हठयोगप्रदीपिका adds षट्कर्म (six cleansing acts) — धौति, बस्ति, नेति, त्राटक, नौलि, कपालभाति — first for those with excess मेद and कफ.
In स्वस्थवृत्त, योग is a lifestyle tool for physical fitness, stress control and NCD prevention, with clear contraindications.""",
    objectives=[
        "Define योग (यो. सू. १/२) and explain चित्त, वृत्ति and निरोध.",
        "List and explain the eight अङ्ग with यम (5) and नियम (5).",
        "Define आसन, प्राणायाम, प्रत्याहार, धारणा, ध्यान, समाधि with their sutras.",
        "Describe the षट्कर्म with indications and precautions.",
        "Describe common आसन and प्राणायाम, their benefits, contraindications and the evidence for yoga in health.",
    ],
    terms=[
        ("योग", "union; stilling of the mind", "यो. सू. १/२"),
        ("चित्तवृत्ति", "modifications of the mind (प्रमाण, विपर्यय, विकल्प, निद्रा, स्मृति)", "यो. सू. १/६"),
        ("अष्टाङ्ग", "eight limbs of yoga", "यो. सू. २/२९"),
        ("यम", "restraints (social ethics)", "यो. सू. २/३०"),
        ("नियम", "observances (personal discipline)", "यो. सू. २/३२"),
        ("आसन", "posture — steady and comfortable", "यो. सू. २/४६"),
        ("प्राणायाम", "regulation of breath", "यो. सू. २/४९"),
        ("प्रत्याहार", "withdrawal of senses", "यो. सू. २/५४"),
        ("धारणा", "fixing the mind on one place", "यो. सू. ३/१"),
        ("ध्यान", "unbroken flow of attention", "यो. सू. ३/२"),
        ("समाधि", "absorption", "यो. सू. ३/३"),
        ("षट्कर्म", "six cleansing procedures", "ह. प्र. २/२२"),
    ],
    core=f"""
### 4.1 Definition

{shloka("ys", "१.२", ["योगश्चित्तवृत्तिनिरोधः"], "चित्त की वृत्तियों का निरोध योग है।")}

{shloka("ys", "१.३", ["तदा द्रष्टुः स्वरूपेऽवस्थानम्"], "तब द्रष्टा [आत्मा] अपने स्वरूप में स्थित होता है।")}

The five वृत्ति are प्रमाण (valid knowledge), विपर्यय (error), विकल्प (imagination), निद्रा (sleep) and स्मृति (memory) — यो. सू. १/६. Their control is by अभ्यास (practice) and वैराग्य (detachment) — यो. सू. १/१२.

### 4.2 अष्टाङ्ग योग

{shloka("ys", "२.२९", ["यमनियमासनप्राणायामप्रत्याहारधारणाध्यानसमाधयोऽष्टावङ्गानि"], "यम, नियम, आसन, प्राणायाम, प्रत्याहार, धारणा, ध्यान और समाधि — ये [योग के] आठ अङ्ग हैं।")}

{shloka("ys", "२.३०", ["अहिंसासत्यास्तेयब्रह्मचर्यापरिग्रहा यमाः"], "अहिंसा, सत्य, अस्तेय, ब्रह्मचर्य और अपरिग्रह — ये यम हैं।")}

{shloka("ys", "२.३२", ["शौचसंतोषतपःस्वाध्यायेश्वरप्रणिधानानि नियमाः"], "शौच, सन्तोष, तप, स्वाध्याय और ईश्वरप्रणिधान — ये नियम हैं।")}

{box("mem", "**यम (5)** = अ-स-अ-ब्र-अ: अहिंसा, सत्य, अस्तेय, ब्रह्मचर्य, अपरिग्रह · **नियम (5)** = शौ-सं-त-स्वा-ई: शौच, सन्तोष, तप, स्वाध्याय, ईश्वरप्रणिधान. तप-स्वाध्याय-ईश्वरप्रणिधान together = **क्रियायोग** (यो. सू. २/१).")}

### 4.3 आसन

{shloka("ys", "२.४६", ["स्थिरसुखं आसनं"], "जो स्थिर और सुखकर हो, वह आसन है।")}

{shloka("ys", "२.४७–४८", ["प्रयत्नशैथिल्यानन्तसमापत्तिभ्यां", "ततो द्वन्द्वानभिघातः"], "प्रयत्न की शिथिलता और अनन्त में मन लगाने से [आसन सिद्ध होता है]; उससे [शीत-उष्ण आदि] द्वन्द्वों का आघात नहीं होता।")}

Common आसन taught for health (with key benefit): ताडासन (posture, balance), वृक्षासन (balance, concentration), त्रिकोणासन (lateral stretch), भुजङ्गासन (spinal extension, back strength), शलभासन (low-back muscles), धनुरासन (spine, abdomen), पश्चिमोत्तानासन (hamstrings, abdominal organs), अर्धमत्स्येन्द्रासन (spinal twist), सर्वाङ्गासन and हलासन (inverted — avoid in hypertension, neck problems), वज्रासन (after meals — aids digestion), पद्मासन/सुखासन (for प्राणायाम and ध्यान), शवासन (relaxation). सूर्यनमस्कार combines 12 steps with breath.

### 4.4 प्राणायाम

{shloka("ys", "२.४९", ["तस्मिन्सति श्वासप्रश्वासयोर्गतिविच्छेदः प्राणायामः"], "उस [आसन] के सिद्ध होने पर श्वास और प्रश्वास की गति का विच्छेद [नियमन] प्राणायाम है।")}

Phases: पूरक (inhalation), कुम्भक (retention — अन्तः/बाह्य), रेचक (exhalation). Common practices: नाडीशोधन/अनुलोम-विलोम (alternate nostril — calming), भ्रामरी (humming — anxiety, sleep), उज्जायी, शीतली/शीतकारी (cooling — पित्त), भस्त्रिका (bellows — energising; avoid in hypertension, heart disease, pregnancy). Practise on an empty stomach, without strain; retention only under a teacher.

### 4.5 प्रत्याहार, धारणा, ध्यान, समाधि

{shloka("ys", "२.५४", ["स्वविषयासंप्रयोगे चित्तस्य स्वरूपानुकार इवेन्द्रियाणांप्रत्याहारः"], "अपने विषयों से सम्बन्ध न रहने पर इन्द्रियों का चित्त के स्वरूप जैसा हो जाना प्रत्याहार है।")}

{shloka("ys", "३.१–३", ["देशबन्धश्चित्तस्य धारणा", "तत्र प्रत्ययैकतानता ध्यानं", "तदेवार्थमात्रनिर्भासं स्वरूपशून्यं इव समाधिः"], "चित्त को किसी एक स्थान पर बाँधना धारणा है; वहाँ ज्ञान का एकतार प्रवाह ध्यान है; वही [ध्यान] जब केवल ध्येय-अर्थ के रूप में भासे और अपने स्वरूप से शून्य-सा हो जाए, तब समाधि है।")}

### 4.6 षट्कर्म

{shloka("hyp", "२.२१–२२", ["मेदश्लेष्माधिकः पूर्वं षट्कर्माणि समाचरेत्", "अन्यस्तु नाचरेत्तानि दोषाणां समभावतः", "धौतिर्बस्तिस्तथा नेतिस्त्राटकं नौलिकं तथा", "कपालभातिश्चैतानि षट्कर्माणि प्रचक्षते"], "जिसमें मेद और कफ अधिक हो, वह [प्राणायाम से] पहले षट्कर्म करे; दूसरा, दोषों के सम होने पर, इन्हें न करे। धौति, बस्ति, नेति, त्राटक, नौलि और कपालभाति — ये षट्कर्म कहलाते हैं।")}

| कर्म | what it is | for | caution |
|---|---|---|---|
| धौति | cleansing of the upper GI tract (e.g., वमन धौति with salt water, वस्त्र धौति) | कफ, acidity | not in ulcer, hypertension, heart disease |
| बस्ति | yogic colon cleansing (water drawn in by नौलि) | constipation | learn under a teacher |
| नेति | जल नेति (saline through the nose), सूत्र नेति | sinusitis, rhinitis | use clean lukewarm saline; dry the nose after |
| त्राटक | steady gazing at a point/flame | concentration, eyes | not in glaucoma, epilepsy |
| नौलि | rolling of the rectus abdominis | digestion | not in pregnancy, hernia |
| कपालभाति | forceful exhalation, passive inhalation | कफ, obesity | not in hypertension, heart disease, pregnancy |
""",
    infographic="""
> 🔑 **KEY** — the eight-step ladder
>
> बहिरङ्ग: **यम → नियम → आसन → प्राणायाम → प्रत्याहार**
> अन्तरङ्ग: **धारणा → ध्यान → समाधि** (together = संयम, यो. सू. ३/४)
> हठयोग preparation: षट्कर्म (if मेद-कफ अधिक) → आसन → प्राणायाम → मुद्रा → ध्यान""",
    clinical="""
**Evidence:** systematic reviews show benefit of yoga for chronic low-back pain, anxiety and stress, blood-pressure reduction, glycaemic control in type 2 diabetes (as add-on), and quality of life in cancer survivors. Effects are moderate and depend on regular practice.
**Physiology:** slow breathing (about 6 breaths/min) increases heart-rate variability and baroreflex sensitivity and shifts autonomic balance towards parasympathetic activity.
**Public health:** International Day of Yoga is 21 June (UN resolution 2014). The Common Yoga Protocol (Ministry of Ayush) is a standard ~45-minute session for the public. Yoga is part of the wellness activities of Ayushman Arogya Mandirs (health and wellness centres).
**Safety:** inversions and forceful breathing are contraindicated in uncontrolled hypertension, glaucoma, recent surgery, cardiac disease and pregnancy; beginners need a trained instructor.""",
    exam=dict(
        weight="अष्टाङ्ग योग is the most-asked long answer of the yoga unit; definitions of आसन and प्राणायाम (with sutra), षट्कर्म and individual आसन are short notes and viva favourites.",
        long=["Define योग. Describe अष्टाङ्ग योग in detail with the relevant sutras.",
              "Describe प्राणायाम — definition, types, method, benefits and precautions. Add a note on षट्कर्म."],
        short=["यम and नियम", "षट्कर्म", "सूर्यनमस्कार", "Benefits of yoga in lifestyle disorders", "ध्यान"],
        viva=["Define योग as per पतञ्जलि.", "Which sutra defines आसन?", "Name the अन्तरङ्ग अङ्ग.", "Who should do षट्कर्म first?", "Which प्राणायाम is cooling?"],
    ),
    mistakes=[
        "Writing आसन as the first limb. The order is **यम, नियम**, then आसन.",
        "Saying षट्कर्म are for everyone. हठयोगप्रदीपिका restricts them to those with **excess मेद and श्लेष्मा**; others with balanced दोष should not do them.",
        "Giving भस्त्रिका/कपालभाति to hypertensive or cardiac patients.",
    ],
    q=[
        ("'स्थिरसुखम् आसनम्' किस ग्रन्थ का सूत्र है?", ["पातञ्जल योगसूत्र", "हठयोगप्रदीपिका", "घेरण्ड संहिता", "चरक संहिता"], 0, "यो. सू. २/४६"),
        ("नियम में नहीं", ["अपरिग्रह", "शौच", "सन्तोष", "स्वाध्याय"], 0, "अपरिग्रह यम है — यो. सू. २/३०, ३२"),
        ("षट्कर्म में नहीं", ["भ्रामरी", "नेति", "नौलि", "त्राटक"], 0, "ह. प्र. २/२२"),
    ],
))

# ------------------------------------------------------------ 10 naturopathy
NOTES.append(dict(
    n=10, slug="naturopathy-prakritika-chikitsa",
    title="प्राकृतिक चिकित्सा — सिद्धान्त, पञ्च महाभूत चिकित्सा, जल-मृदा-सूर्य-उपवास (naturopathy)",
    unit="Paper I · Unit 10 — Naturopathy",
    glance="""
Naturopathy (प्राकृतिक चिकित्सा) treats disease by helping the body's own healing power, using the five elements: earth, water, fire (sun), air and ether (space).
Its core ideas: the body has a vital force; disease is mainly accumulation of morbid matter (toxins) from wrong living; acute illness is the body's effort to throw it out; the cure is to remove the cause and support elimination, not suppress symptoms.
Main tools: diet and fasting (ether), hydrotherapy (water), mud therapy (earth), heliotherapy and sun-bath (fire), fresh air, breathing and air-bath (air), plus massage, yoga and positive thinking.
Its pioneers include Vincent Priessnitz, Sebastian Kneipp, Louis Kuhne, Adolf Just, Henry Lindlahr and, in India, Mahatma Gandhi.
In India it is regulated with yoga under the Ministry of Ayush; it overlaps strongly with आयुर्वेदीय स्वस्थवृत्त (लङ्घन, स्वेदन, आहार, दिनचर्या).""",
    objectives=[
        "State the basic principles of naturopathy.",
        "Relate naturopathy treatments to पञ्च महाभूत.",
        "Describe hydrotherapy (hip bath, spinal bath, foot bath, enema, packs), mud therapy, sun therapy and fasting with indications and contraindications.",
        "Name the pioneers of naturopathy.",
        "Compare naturopathy with Ayurvedic स्वस्थवृत्त and लङ्घन.",
    ],
    terms=[
        ("प्राकृतिक चिकित्सा", "naturopathy, nature cure", "—"),
        ("पञ्च महाभूत", "earth, water, fire, air, ether", "—"),
        ("उपवास / लङ्घन", "fasting / lightening therapy", "च. सू. २२ (लङ्घन)"),
        ("जल चिकित्सा", "hydrotherapy", "—"),
        ("मृदा चिकित्सा", "mud therapy", "—"),
        ("सूर्य चिकित्सा / आतप", "heliotherapy, sun-bath", "—"),
    ],
    core=f"""
### 4.1 Principles (as taught in naturopathy texts)
1. **All diseases are one** in origin — accumulation of morbid matter, and their treatment is basically one: elimination.
2. **Primary cause** is not germs but lowered vitality and toxic accumulation from wrong food, habits and thinking; germs act on that soil.
3. **Acute disease is curative** — fever, diarrhoea, cold are self-healing crises; suppression drives them into chronic disease.
4. **Nature is the healer** — the physician only removes obstacles.
5. Treat the **whole person** (body, mind, social life); **diagnosis** is by facial and body signs as much as by name of disease.
6. **Healing crisis** may occur and is welcomed; chronic disease may pass back through acute stages.

{box("key", "Naturopathy and आयुर्वेद agree on **निदान परिवर्जन** (removal of cause), **लङ्घन** and **आहार** as medicine, and **दिनचर्या**; they differ in that आयुर्वेद also uses potent drugs and शोधन based on दोष theory, while classical naturopathy avoids internal drugs.")}

### 4.2 Five-element mapping

| महाभूत | therapy |
|---|---|
| पृथ्वी (earth) | mud packs (abdomen, eyes, head), mud bath |
| जल (water) | hip bath, spinal bath, foot and arm bath, steam bath, wet packs (chest, abdominal), enema, immersion bath |
| अग्नि (fire/sun) | sun-bath, chromotherapy (coloured light — weak evidence), heat applications |
| वायु (air) | air-bath, breathing exercises, open-air living |
| आकाश (ether) | fasting, rest, silence |

### 4.3 Hydrotherapy — key procedures
- **Hip bath (कटि स्नान, Kuhne's)** — sitting in a tub with water up to the navel; *cold* hip bath (about 10–20 min) for constipation, obesity, pelvic congestion; *hot* hip bath for pain in pelvic organs, dysmenorrhoea. Avoid cold baths in menstruation, acute abdominal inflammation; avoid hot in bleeding.
- **Spinal bath** — lying in a spinal tub; neutral for insomnia and anxiety, cold for stimulation.
- **Hot foot and arm bath** — for headache, cold, asthma, by drawing blood to the limbs.
- **Packs** — wet cold pack on abdomen (indigestion), chest pack (respiratory), throat pack.
- **Enema** — lukewarm water, to clear the bowel during fasting.

### 4.4 Mud therapy
Black clay mud from about 1 metre deep, free of stones, soaked in water; applied as a pack over the abdomen (indigestion, constipation), eyes (eye strain) or forehead (headache). Mud holds moisture and cools; full mud bath is used for skin conditions.

### 4.5 Fasting
Types — juice fasting, water fasting, fruit fasting, partial (mono-diet). Indicated in acute febrile illness (short), obesity, some skin and joint disorders; *contraindicated* in pregnancy, lactation, type 1 diabetes, underweight, tuberculosis, advanced cancer, the elderly frail. Breaking the fast is gradual — as with पेयादि संसर्जन क्रम in आयुर्वेद.

### 4.6 Pioneers
Vincent **Priessnitz** (hydrotherapy, Priessnitz compress), Sebastian **Kneipp** (cold-water cure, *My Water Cure*), Louis **Kuhne** (*New Science of Healing*, hip bath, "science of facial expression"), Adolf **Just** (*Return to Nature*, mud), Henry **Lindlahr** (*Nature Cure*, theory of crisis), Benedict **Lust** (named the system "naturopathy" in the USA), **Mahatma Gandhi** (nature cure ashram at Urulikanchan, *Key to Health*).
""",
    infographic="""
> 🔑 **KEY**
>
> wrong living → ↓ vitality + morbid matter → acute crisis (fever, cold, diarrhoea) = *elimination attempt*
> naturopathy: remove cause + fasting/diet + water · mud · sun · air · rest + yoga → elimination → health""",
    clinical="""
**What has evidence:** exercise, weight-loss diets, intermittent fasting for metabolic health (moderate evidence), hydrotherapy/balneotherapy for musculoskeletal pain, warm baths for sleep onset. **What does not:** claims that germs do not cause disease, or that fasting cures cancer — these conflict with established evidence; antibiotics and vaccines save lives.
**Risks:** long fasts can cause hypoglycaemia, electrolyte imbalance and refeeding syndrome; cold baths are risky in cardiac disease. Naturopathy should be integrated with, not substituted for, emergency and evidence-based care.
**Regulation in India:** naturopathy and yoga are recognised under the Ministry of Ayush; the National Institute of Naturopathy is in Pune (Bapu Bhavan).""",
    exam=dict(
        weight="Principles of naturopathy and hydrotherapy (hip bath) are the usual 5-mark questions; one long answer on naturopathy therapies may come.",
        long=["Describe the basic principles of naturopathy. Explain hydrotherapy and mud therapy with indications and contraindications."],
        short=["Hip bath", "Mud therapy", "Fasting therapy", "Principles of naturopathy", "Pioneers of nature cure"],
        viva=["Who popularised the hip bath?", "Which element does fasting represent?", "Who wrote *Return to Nature*?", "Contraindications of fasting?"],
    ),
    mistakes=[
        "Writing that naturopathy uses herbal medicines internally as its main tool — classical naturopathy relies on the five elements, diet and fasting.",
        "Recommending cold hip bath during menstruation or acute abdominal inflammation.",
    ],
    q=[
        ("Hip bath (कटि स्नान) किससे जुड़ा है?", ["Louis Kuhne", "Hahnemann", "Pasteur", "Jenner"], 0, "Kuhne's hip bath — naturopathy texts"),
        ("उपवास किस महाभूत की चिकित्सा मानी जाती है?", ["आकाश", "पृथ्वी", "जल", "अग्नि"], 0, "Five-element mapping in naturopathy"),
        ("'Return to Nature' के लेखक", ["Adolf Just", "Sebastian Kneipp", "Henry Lindlahr", "Benedict Lust"], 0, "Naturopathy history"),
    ],
))

# ------------------------------------------------------------ 11 janapadodhvamsa + epidemiology
NOTES.append(dict(
    n=11, slug="janapadodhvamsa-epidemiology",
    title="जनपदोद्ध्वंस और मारक व्याधि — वायु, जल, देश, काल का वैगुण्य; महामारी विज्ञान (epidemics and epidemiology)",
    unit="Paper II · Unit 11 — Janapadodhwamsa / Maraka Vyadhi",
    glance="""
जनपदोद्ध्वंस (destruction of communities) is चरक's term for epidemics — one disease striking many people of different प्रकृति, diet, strength and age at the same time.
Cause: vitiation of four shared factors — वायु (air), उदक (water), देश (land) and काल (season); their order of seriousness is काल > देश > जल > वायु, because the later ones are harder to avoid.
Root cause: अधर्म and past wrong deeds, whose source is प्रज्ञापराध — e.g., rulers abandoning duty; wars (शस्त्र) are also जनपदोद्ध्वंस.
Prevention and care: drugs collected in advance, पञ्चकर्म, रसायन, truth, compassion, charity, सद्वृत्त, self-protection, and moving to a healthy place.
Modern epidemiology adds the agent–host–environment triad, modes of transmission, epidemic types, surveillance, outbreak investigation and immunity.""",
    objectives=[
        "Define जनपदोद्ध्वंस and explain why people of different constitutions fall ill together.",
        "Describe the four भाव and the signs of their vitiation (च. वि. ३/६–८).",
        "Explain the गरीयस्त्व order and the root cause (अधर्म, प्रज्ञापराध).",
        "List the classical preventive and therapeutic measures.",
        "Define epidemiology and key terms; describe the epidemiological triad, chain of infection, types of epidemics and steps of outbreak investigation.",
    ],
    terms=[
        ("जनपदोद्ध्वंस", "destruction of a community — epidemic", "च. वि. ३"),
        ("मारक व्याधि", "fatal (epidemic) disease", "—"),
        ("सामान्य भाव", "factors common to the population", "च. वि. ३/६"),
        ("वैगुण्य", "vitiation, abnormal quality", "च. वि. ३/९"),
        ("अधर्म", "unrighteousness", "च. वि. ३/२०"),
        ("प्रज्ञापराध", "intellectual error", "च. वि. ३/२०"),
        ("औपसर्गिक रोग", "communicable disease (सुश्रुत's term)", "सु. नि. ५"),
    ],
    core=f"""
### 4.1 One disease, many different people — why?

{shloka("vi3", "६", ["ते तु खल्विमे भावाः सामान्या जनपदेषु भवन्ति; तद्यथा- वायुः, उदकं, देशः,काल इति"], "जनपदों में ये भाव सामान्य [सबके लिए समान] होते हैं — वायु, जल, देश और काल।", part=True)}

{box("key", "People differ in प्रकृति, आहार, देह, बल, सात्म्य, सत्त्व, वय; what they **share** is air, water, land and season. When the shared factors are vitiated, the same disease appears in all at the same time — the classical logic of an epidemic.")}

### 4.2 Signs of vitiated factors (selected)

{shloka("vi3", "७", ["तत्र वातमेवंविधमनारोग्यकरं विद्यात्; तद्यथा यथर्तुविषममतिस्तिमितमतिचलमतिपरुषमतिशीतमत्युष्णमतिरूक्षमत्यभिष्यन्दिनमतिभैरवारावमतिप्रतिहत- परस्परगतिमतिकुण्डलिनमसात्म्यगन्धबाष्पसिकतापांशुधूमोपहतमिति"], "ऐसी वायु को रोगकारक जाने — जो ऋतु के विपरीत हो, अत्यन्त स्थिर या अत्यन्त चंचल, अति कठोर, अति शीत, अति उष्ण, अति रूक्ष, अति अभिष्यन्दी, भयंकर गर्जन वाली, परस्पर टकराती, बवंडर वाली, और असात्म्य गन्ध, भाप, रेत, धूल और धुएँ से दूषित हो।", part=True)}

{shloka("vi3", "७", ["उदकं तु खल्वत्यर्थविकृतगन्धवर्णरसस्पर्शंक्लेदबहुलमपक्रान्तजलचरविहङ्गमुपक्षीणजलेशयमप्रीतिकरमपगतगुणं विद्यात्"], "जल को दूषित जाने जब उसकी गन्ध, वर्ण, रस और स्पर्श अत्यन्त विकृत हों, क्लेद [सड़न] अधिक हो, जलचर पक्षी उसे छोड़ गए हों, जल-जीव क्षीण हो गए हों, वह अप्रिय और गुणहीन हो।", part=True)}

देश is unhealthy when its colour, smell, taste and touch change, it is damp, infested with reptiles, mosquitoes, flies, rats and scavenging birds, crops fail, smoke-like winds blow, animals and birds are distressed, people abandon धर्म and decency, water bodies are agitated, and there are meteors, thunder and earthquakes. काल is unhealthy when the seasonal signs are reversed, excessive or deficient (च. वि. ३/६–७).

### 4.3 Which is most serious?

{shloka("vi3", "१०", ["वाताज्जलं जलाद्देशं देशात् कालं स्वभावतः", "विद्याद्दुष्परिहार्यत्वाद्गरीयस्तरमर्थवित्"], "बुद्धिमान् स्वभावतः वायु से जल को, जल से देश को और देश से काल को अधिक गम्भीर जाने, क्योंकि [उत्तरोत्तर] उनसे बचना अधिक कठिन है।")}

{box("mem", "**वा < ज < दे < का** — air is easiest to escape (closed rooms), time impossible. Hence काल-वैगुण्य is गरीयस्तम.")}

### 4.4 Root cause

{shloka("vi3", "२०", ["सर्वेषामप्यग्निवेश! वाय्वादीनां यद्वैगुण्यमुत्पद्यते तस्य मूलमधर्मः, तन्मूलं वाऽसत्कर्म पूर्वकृतं; तयोर्योनिः प्रज्ञापराध एव"], "हे अग्निवेश! वायु आदि सबके वैगुण्य का मूल अधर्म है, या पूर्वकृत असत्कर्म; उन दोनों का उद्गम प्रज्ञापराध ही है।", part=True)}

{shloka("vi3", "२१", ["तथा शस्त्रप्रभवस्यापि जनपदोद्ध्वंसस्याधर्म एव हेतुर्भवति"], "इसी प्रकार शस्त्र [युद्ध] से होने वाले जनपदोद्ध्वंस का कारण भी अधर्म ही है।", part=True)}

### 4.5 Protection

{shloka("vi3", "१३–१५", ["येषां न मृत्युसामान्यं सामान्यं न च कर्मणाम्", "कर्म पञ्चविधं तेषां भेषजं परमुच्यते", "रसायनानां विधिवच्चोपयोगः शस्यते", "शस्यते देहवृत्तिश्च भेषजैः पूर्वमुद्धृतैः", "सत्यं भूते दया दानं बलयो देवतार्चनम्", "सद्धृत्तस्यानुवृत्तिश्च प्रशमो गुप्तिरात्मनः"], "जिनकी मृत्यु [का समय] और कर्म [सबके] समान नहीं हैं, उनके लिए पञ्चकर्म परम औषध है; विधिपूर्वक रसायनों का उपयोग, पहले से संग्रहीत औषधियों से देह-रक्षा, सत्य, प्राणियों पर दया, दान, बलि, देवपूजा, सद्वृत्त का पालन, शान्ति और आत्म-रक्षा प्रशस्त हैं।", part=True)}

The same passage adds: living in a healthy region, ब्रह्मचर्य, study of scriptures, talks with the wise, and serving elders (च. वि. ३/१६–१८).
""",
    infographic="""
> 🔑 **KEY**
>
> **Classical:** प्रज्ञापराध → अधर्म → वैगुण्य of [वायु · जल · देश · काल] → जनपदोद्ध्वंस → पञ्चकर्म, रसायन, पूर्व-संग्रहीत भेषज, सद्वृत्त, स्थान-परिवर्तन
> **Modern:** Agent + Host + Environment (epidemiological triad) → chain of infection: reservoir → portal of exit → transmission → portal of entry → susceptible host""",
    clinical="""
**Epidemiology** — the study of the distribution and determinants of health-related states in populations and the application of this study to control health problems.
**Terms:** *endemic* — constant presence in an area; *epidemic* — occurrence clearly in excess of normal expectancy; *pandemic* — epidemic over several countries/continents; *sporadic* — scattered cases; *outbreak* — localised epidemic. *Incubation period* — infection to first symptom; *herd immunity* — group resistance when enough people are immune.
**Modes of transmission:** direct (contact, droplet, transplacental) and indirect (vehicle — water, food; vector — mosquito, flea; airborne — droplet nuclei, dust; fomite).
**Types of epidemics:** common-source (single exposure — e.g., food poisoning; continuous — contaminated water), propagated (person-to-person — e.g., measles), slow (modern) epidemics (e.g., lifestyle diseases).
**Outbreak investigation steps:** verify diagnosis → confirm the epidemic → define cases and count → describe by time, place, person → form and test hypothesis → control measures → report.
**Surveillance in India:** Integrated Disease Surveillance Programme (IDSP, 2004), now on the IHIP digital platform; weekly S (syndromic), P (presumptive) and L (laboratory) reporting.
**Classical ↔ modern:** air (airborne infections, pollution), water (cholera, typhoid, hepatitis A/E), land (vectors, rodents — plague, leptospirosis; soil helminths), season (monsoon malaria, dengue; winter influenza). Wars and disasters cause epidemics through crowding, broken water supply and malnutrition.""",
    exam=dict(
        weight="जनपदोद्ध्वंस (causes, गरीयस्त्व, management) is a near-certain long answer in Paper II; epidemiological triad, modes of transmission and outbreak investigation are frequent short notes.",
        long=["Describe जनपदोद्ध्वंस as per चरक — causes, features of vitiated वायु, जल, देश, काल, and management. Correlate with modern epidemiology.",
              "Define epidemiology. Describe the epidemiological triad, modes of transmission and steps of investigation of an epidemic."],
        short=["गरीयस्त्व of जनपदोद्ध्वंसकर भाव", "Root cause of जनपदोद्ध्वंस", "Herd immunity", "Types of epidemics", "IDSP"],
        viva=["Name the four भाव of जनपदोद्ध्वंस.", "Which is most dangerous and why?", "Define pandemic.", "What is incubation period?", "Who said प्रज्ञापराध is the root of epidemics?"],
    ),
    mistakes=[
        "Reversing the गरीयस्त्व order. It **increases** from वायु to जल to देश to **काल** (most serious).",
        "Listing only microbes as the classical cause. चरक gives the root as **अधर्म / प्रज्ञापराध** acting through the four vitiated factors — and includes war (शस्त्र).",
        "Confusing endemic with epidemic: endemic = usual level; epidemic = clearly in excess of the usual.",
    ],
    q=[
        ("जनपदोद्ध्वंसकर भावों में सबसे गरीय", ["काल", "देश", "जल", "वायु"], 0, "देशात् कालम् … गरीयस्तरम् — च. वि. ३/१०"),
        ("चरक के अनुसार जनपदोद्ध्वंस का मूल", ["अधर्म (प्रज्ञापराध से)", "कृमि", "विष", "दैव मात्र"], 0, "तस्य मूलमधर्मः … योनिः प्रज्ञापराध एव — च. वि. ३/२०"),
        ("Measles जैसी व्यक्ति-से-व्यक्ति फैलने वाली महामारी", ["Propagated", "Common source single exposure", "Continuous source", "Sporadic"], 0, "Epidemiology — types of epidemics"),
    ],
))

# ------------------------------------------------------------ 12 environmental health
NOTES.append(dict(
    n=12, slug="environmental-health",
    title="पर्यावरण स्वास्थ्य — जल, वायु, भूमि, आवास, ध्वनि, अपशिष्ट और विकिरण (environmental health)",
    unit="Paper II · Unit 12 — Environmental health",
    glance="""
Environmental health covers the physical, chemical and biological factors outside a person that affect health — water, air, soil, housing, noise, radiation, waste and vectors.
चरक's signs of vitiated वायु, उदक and देश (च. वि. ३) are an early environmental-health checklist; हंसोदक shows a classical method of water purification by sun, moonlight and time.
Safe water is the first priority: sources, purification (storage, filtration, chlorination), and the chlorine and orthotoluidine tests.
Air pollution (PM2.5, PM10, NO₂, SO₂, CO, O₃) and indoor smoke from solid fuels are major causes of respiratory and cardiovascular disease.
Sanitation — safe excreta and solid-waste disposal and vector control — completes the unit.""",
    objectives=[
        "Relate the classical description of vitiated air, water and land to modern pollution.",
        "Describe safe water, purification of water on large and small scale, and chlorination.",
        "Describe air pollution — sources, effects, indicators and prevention; ventilation.",
        "Outline housing standards, noise, radiation and solid-waste and excreta disposal.",
        "Describe the main vectors and their control.",
    ],
    terms=[
        ("उदक वैगुण्य", "vitiation of water", "च. वि. ३/७"),
        ("वायु वैगुण्य", "vitiation of air", "च. वि. ३/७"),
        ("देश वैगुण्य", "vitiation of land/locality", "च. वि. ३/७"),
        ("हंसोदक", "water purified by sun, moon and time", "च. सू. ६/४६–४७"),
        ("आन्तरिक्ष जल", "rain water", "च. सू. ५/१२"),
    ],
    core=f"""
### 4.1 Classical description of polluted water and land

{shloka("vi3", "७", ["उदकं तु खल्वत्यर्थविकृतगन्धवर्णरसस्पर्शंक्लेदबहुलमपक्रान्तजलचरविहङ्गमुपक्षीणजलेशयमप्रीतिकरमपगतगुणं विद्यात्"], "जल को दूषित जाने जब उसकी गन्ध, वर्ण, रस और स्पर्श अत्यन्त विकृत हों, क्लेद अधिक हो, जलचर पक्षी उसे छोड़ गए हों, जल-जीव क्षीण हो गए हों, वह अप्रिय और गुणहीन हो।", part=True)}

{box("key", "चरक's markers of polluted water — **changed smell, colour, taste, touch; sliminess; birds leaving; aquatic life dying** — are exactly what an environmental scientist reads as signs of organic pollution and low dissolved oxygen.")}

### 4.2 Classical purification — हंसोदक

{shloka("ah3", "५१–५२", ["तप्तं तप्तांशुकिरणैः शीतं शीतांशुरश्मिभिः", "समन्तादप्यहोरात्रमगस्त्योदयनिर्विषम्", "शुचि हंसोदकं नाम निर्मलं मलजिद् जलम्"], "दिन भर सूर्य की किरणों से तपा, रात में चन्द्र-किरणों से शीतल हुआ, अगस्त्य के उदय से निर्विष हुआ जल 'हंसोदक' कहलाता है — वह पवित्र, निर्मल और मल को दूर करने वाला है।", part=True)}

The classics also purify water by boiling (शृत-शीत), sun exposure, and with substances like कतक (*Strychnos potatorum*) seed — a natural coagulant still studied today.

### 4.3 Water — the modern side
- **Safe and wholesome water:** free from pathogens and harmful chemicals, pleasant to drink, usable for domestic purposes. Indian drinking-water standard: BIS IS 10500.
- **Water-related diseases:** water-borne (cholera, typhoid, hepatitis A and E, polio, diarrhoeas), water-washed (scabies, trachoma), water-based (guinea worm — now eradicated in India), water-related vector (malaria, dengue), chemical (fluorosis, arsenicosis, nitrate methaemoglobinaemia).
- **Large-scale purification:** storage (sedimentation, some bacterial die-off) → filtration — *slow sand filter* (biological; the "vital layer"/Schmutzdecke does the work) or *rapid sand filter* (alum coagulation, mechanical, backwashing) → **chlorination**.
- **Chlorination rules:** water should be clear; find chlorine demand; contact period at least 1 hour; free residual chlorine at least **0.5 mg/L** after 1 hour. Tests: orthotoluidine (OT) test, OTA test. Bleaching powder has about 33% available chlorine; Horrock's apparatus finds the dose for wells.
- **Household methods:** boiling (rolling boil), chlorine tablets, filters, solar disinfection (SODIS — clear PET bottles in full sun for about 6 hours).

### 4.4 Air
- **Pollutants:** particulate matter (PM2.5, PM10), SO₂, NO₂, CO, O₃, lead, and indoor smoke from biomass fuels. India's National Air Quality Index (2014) uses eight pollutants.
- **Effects:** respiratory infections, asthma, COPD, lung cancer, ischaemic heart disease and stroke; CO binds haemoglobin (carboxyhaemoglobin).
- **Prevention:** cleaner fuels (LPG — Pradhan Mantri Ujjwala Yojana), vehicle emission norms, industrial controls, green belts, masks during severe episodes.
- **Ventilation and comfort:** fresh air supply, cross-ventilation; thermal comfort indices (e.g., corrected effective temperature); overcrowding spreads droplet infections.

### 4.5 Housing, noise, radiation
- **Housing:** adequate floor space and rooms, light and cross-ventilation, safe water and sanitary latrine, kitchen with smoke outlet — overcrowding → TB, acute respiratory infections, meningitis, scabies.
- **Noise:** prolonged exposure above about 85 dB(A) risks noise-induced hearing loss; noise also raises stress and BP.
- **Radiation:** ionising (X-rays, radioactive sources) — keep doses as low as reasonably achievable; non-ionising (UV — skin cancer, cataract).

### 4.6 Waste and vectors
- **Solid waste:** segregation at source (wet/dry), composting, sanitary landfill, incineration (for some biomedical waste). Biomedical waste is colour-coded (yellow, red, white translucent sharps container, blue) under the Bio-Medical Waste Management Rules, 2016.
- **Excreta disposal:** sanitary latrines (pour-flush, twin-pit), septic tanks; the "sanitation barrier" breaks faeco-oral transmission.
- **Vectors:** *Anopheles* (malaria), *Aedes* (dengue, chikungunya, Zika — breeds in clean stored water), *Culex* (filaria, JE), sand-fly (kala-azar), rat-flea (plague), housefly (mechanical carrier). Control: source reduction, larvicides, biological control (Gambusia fish), insecticide-treated nets, personal protection.
""",
    infographic="""
> 🔑 **KEY**
>
> **Water chain:** source → storage → filtration (slow / rapid) → **chlorination (≥0.5 mg/L free residual after 1 h)** → distribution
> **चरक ↔ modern:** वायु वैगुण्य = air pollution · उदक वैगुण्य = water pollution · देश वैगुण्य = soil, vectors, rodents, crop failure""",
    clinical="""
- Unsafe water, sanitation and hygiene are among the leading causes of childhood diarrhoea deaths worldwide (WHO).
- Household air pollution from solid fuels and ambient PM2.5 are among the top environmental risks to health in India (Global Burden of Disease studies) — verify current rankings before quoting numbers.
- Programmes: Jal Jeevan Mission (2019, tap water to rural homes), Swachh Bharat Mission (2014), National Clean Air Programme (2019), Pradhan Mantri Ujjwala Yojana (2016). Check the latest targets in official releases.""",
    exam=dict(
        weight="Purification of water (large scale, chlorination) is the most frequent long answer here; air pollution, slow sand filter, biomedical waste and vector control are short notes.",
        long=["Describe the purification of water on a large scale. Add a note on chlorination.",
              "Describe air pollution — sources, effects and prevention. Correlate with चरक's वायु वैगुण्य."],
        short=["Slow sand filter", "Chlorination and residual chlorine", "Biomedical waste segregation", "Mosquito control", "हंसोदक"],
        viva=["Minimum free residual chlorine?", "What is the vital layer?", "Which mosquito breeds in clean water?", "Available chlorine in bleaching powder?"],
    ),
    mistakes=[
        "Saying the slow sand filter works only mechanically. Its key action is **biological** (vital layer).",
        "Measuring residual chlorine immediately after dosing; the standard is **after a contact period of 1 hour**.",
    ],
    q=[
        ("पेयजल में 1 घंटे बाद न्यूनतम free residual chlorine", ["0.5 mg/L", "0.05 mg/L", "5 mg/L", "2 mg/L"], 0, "Standard chlorination rule"),
        ("Slow sand filter का मुख्य सक्रिय भाग", ["Vital layer (Schmutzdecke)", "Alum floc", "Gravel bed", "Clear water well"], 0, "Water purification"),
        ("चरक के अनुसार दूषित जल का लक्षण", ["जलचर पक्षियों का छोड़ जाना", "अधिक शीतलता", "मधुर रस", "स्वच्छ वर्ण"], 0, "अपक्रान्तजलचरविहङ्गम् — च. वि. ३/७"),
    ],
))

# ------------------------------------------------------------ 13 disaster management
NOTES.append(dict(
    n=13, slug="disaster-management",
    title="आपदा प्रबन्धन — आपदा चक्र, ट्रायाज, आपदा के बाद स्वास्थ्य (disaster management)",
    unit="Paper II · Unit 13 — Disaster management",
    glance="""
A disaster is a serious disruption of a community that exceeds its ability to cope with its own resources — natural (earthquake, flood, cyclone, drought, landslide) or man-made (industrial, chemical, war, terrorism).
The disaster cycle: mitigation and preparedness before, response during, and rehabilitation and recovery after.
At the scene, triage sorts casualties by urgency — red (immediate), yellow (delayed), green (minor, walking wounded), black (dead/expectant).
After disasters the main health threats are water-borne and vector-borne epidemics, malnutrition, injuries, exposure and mental trauma.
In India the Disaster Management Act, 2005 created NDMA (chaired by the Prime Minister), SDMAs, DDMAs and the NDRF. चरक's जनपदोद्ध्वंस includes destruction by earthquakes, meteors and war.""",
    objectives=[
        "Define disaster and hazard; classify disasters.",
        "Describe the disaster cycle and preparedness measures.",
        "Explain triage and the principles of mass-casualty management.",
        "List the public-health consequences of disasters and their control.",
        "Describe the disaster-management structure in India and its classical parallels.",
    ],
    terms=[
        ("आपदा", "disaster", "—"),
        ("जनपदोद्ध्वंस", "community destruction (includes war and natural calamity)", "च. वि. ३/७, २१"),
        ("भूमिकम्प", "earthquake", "च. वि. ३/७"),
        ("शस्त्रप्रभव", "caused by weapons (war)", "च. वि. ३/२१"),
    ],
    core=f"""
### 4.1 Classical mention

चरक's list of signs of a vitiated देश includes agitated water bodies, meteors, thunderbolts and earthquakes (प्रततोल्कापातनिर्घातभूमिकम्पम् — च. वि. ३/७), and he names war as a cause of जनपदोद्ध्वंस:

{shloka("vi3", "२१", ["तथा शस्त्रप्रभवस्यापि जनपदोद्ध्वंसस्याधर्म एव हेतुर्भवति"], "इसी प्रकार शस्त्र से होने वाले जनपदोद्ध्वंस का कारण भी अधर्म ही है।", part=True)}

### 4.2 Definitions and types
- **Hazard** — a potentially damaging event; **vulnerability** — how exposed and unprepared a community is; **risk ≈ hazard × vulnerability ÷ capacity**.
- **Natural:** geophysical (earthquake, tsunami, landslide), hydro-meteorological (flood, cyclone, drought, heat-wave, cold-wave), biological (epidemics, pest attacks).
- **Man-made:** industrial/chemical (e.g., Bhopal gas tragedy, 1984 — methyl isocyanate), nuclear/radiological, fire, transport accidents, war, terrorism, stampede.

### 4.3 Disaster cycle
1. **Mitigation** — reduce the impact: building codes, embankments, land-use planning.
2. **Preparedness** — plans, early warning, stockpiles, drills, trained teams, community awareness, hospital disaster plans.
3. **Response** — search and rescue, triage, first aid, evacuation, shelter, water, food, sanitation, disease surveillance.
4. **Rehabilitation and reconstruction** — restoring services, housing, livelihoods, psychological support; "build back better".

### 4.4 Triage (common four-colour system)
| Colour | Priority | Example |
|---|---|---|
| Red | Immediate — life-threatening but salvageable | airway obstruction, shock |
| Yellow | Delayed / urgent — stable for a few hours | fractures without shock |
| Green | Minor — walking wounded | abrasions, sprains |
| Black | Dead or unsalvageable (expectant) | — |

Principle: do the **greatest good for the greatest number** with limited resources; re-triage regularly.

### 4.5 Public-health problems after disasters
- Safe water and sanitation breakdown → diarrhoea, cholera, typhoid, hepatitis A/E; leptospirosis after floods.
- Vector breeding → malaria, dengue.
- Crowding in camps → measles, ARI, meningitis; measles vaccination and vitamin A are priority interventions in camps.
- Malnutrition, injuries, hypothermia/heat illness, interrupted care of chronic disease.
- Mental health — acute stress, PTSD, depression; psychological first aid.
- Dead bodies of disaster victims (not due to infection) rarely cause epidemics; dignified management matters more than hasty mass burial.

### 4.6 Ayurveda in disaster response
Hygienic conduct (सद्वृत्त), boiled water, simple dietary regimens (पेया, यूष) in recovery, रसायन and मेध्य support for the stressed, and herbal measures only as an *adjunct* to standard emergency care.
""",
    infographic="""
> 🔑 **KEY** — disaster cycle
>
> **Mitigation → Preparedness → [ DISASTER ] → Response → Rehabilitation → Reconstruction → (back to) Mitigation**
> Triage: 🔴 immediate · 🟡 delayed · 🟢 minor · ⚫ dead/expectant""",
    clinical="""
**Indian framework:** Disaster Management Act 2005 → National Disaster Management Authority (chaired by the Prime Minister), State and District DMAs, National Institute of Disaster Management, National Disaster Response Force. **Global:** Sendai Framework for Disaster Risk Reduction 2015–2030.
**Hospital preparedness:** each hospital should have a disaster plan with incident command, surge beds, triage area, communication and drills.
**Chemical disasters:** decontamination, antidotes, and the lesson of Bhopal for industrial siting and emergency planning.""",
    exam=dict(
        weight="Disaster cycle and triage are the usual 5-mark questions; a long answer on public-health aspects of disasters can come.",
        long=["Define disaster. Describe the disaster cycle and the public-health measures after a flood."],
        short=["Triage", "Disaster preparedness", "Disaster Management Act 2005 / NDMA", "Health problems in relief camps"],
        viva=["Who chairs NDMA?", "What does a black tag mean?", "Which gas leaked at Bhopal?", "Name the four phases of the disaster cycle."],
    ),
    mistakes=[
        "Treating triage as first-come-first-served. It sorts by **urgency and salvageability**.",
        "Believing dead bodies after earthquakes or floods cause epidemics — the main epidemic risk is from water, sanitation and crowding.",
    ],
    q=[
        ("Triage में लाल (red) टैग", ["Immediate priority", "Minor injury", "Dead", "Delayed"], 0, "Triage colour code"),
        ("भारत में NDMA के अध्यक्ष", ["प्रधानमंत्री", "राष्ट्रपति", "गृह मंत्री", "स्वास्थ्य मंत्री"], 0, "Disaster Management Act 2005"),
        ("Bhopal gas tragedy की गैस", ["Methyl isocyanate", "Chlorine", "Phosgene", "Ammonia"], 0, "1984 industrial disaster"),
    ],
))

# ------------------------------------------------------------ 14 occupational health
NOTES.append(dict(
    n=14, slug="occupational-health",
    title="व्यावसायिक स्वास्थ्य — व्यावसायिक रोग, एर्गोनॉमिक्स, ESI और Factories Act (occupational health)",
    unit="Paper II · Unit 14 — Occupational health",
    glance="""
Occupational health aims at the highest physical, mental and social well-being of workers in every occupation, by adapting work to the worker and the worker to the work (ILO/WHO joint committee, 1950/1995).
Occupational hazards are physical (heat, noise, vibration, radiation, light), chemical (dusts, gases, metals, solvents), biological (infections from animals, patients, soil), mechanical (accidents, ergonomic strain) and psychosocial (stress, shift work).
The classic occupational diseases are the pneumoconioses (silicosis, asbestosis, anthracosis, byssinosis, bagassosis, farmer's lung), lead poisoning, occupational cancers and noise-induced hearing loss.
Prevention runs on three tracks — medical (pre-placement and periodic examination, notification), engineering (substitution, enclosure, ventilation, isolation, protective devices) and legislative (Factories Act 1948, ESI Act 1948, now consolidated into the labour codes — verify current status).
चरक's warning against अतिव्यायाम (over-exertion) and his rule to stop exertion before fatigue (प्राक् श्रमात्) are the classical parallel to ergonomics and rest breaks.""",
    objectives=[
        "Define occupational health and classify occupational hazards with examples.",
        "Describe the pneumoconioses, lead poisoning and noise-induced hearing loss — cause, features, prevention.",
        "Explain the medical, engineering and legislative measures of prevention.",
        "Outline the Employees' State Insurance scheme and the health provisions of the Factories Act.",
        "Relate the Ayurvedic ideas of श्रम, अतिव्यायाम and सद्वृत्त to worker health.",
    ],
    terms=[
        ("श्रम", "exertion; fatigue", "च. सू. ७/३३"),
        ("क्लम", "exhaustion without exertion; tiredness", "च. सू. ७/३३"),
        ("अतिव्यायाम", "excessive physical exertion", "च. सू. ७/३३"),
        ("व्यावसायिक रोग", "occupational disease (modern Hindi term)", "—"),
        ("सद्वृत्त", "good conduct (includes avoiding overwork)", "च. सू. ८/१८"),
    ],
    core=f"""
### 4.1 Classical idea — work within capacity

चरक lists what over-exertion produces; an occupation that forces exertion beyond बल is a standing cause of disease:

{shloka("ca7", "३३", ["श्रमः क्लमः क्षयस्तृष्णा रक्तपित्तं प्रतामकः", "अतिव्यायामतः कासो ज्वरश्छर्दिश्च जायते"], "अधिक व्यायाम (परिश्रम) से श्रम, क्लम, क्षय, तृष्णा, रक्तपित्त, प्रतमक [श्वास], कास, ज्वर और छर्दि उत्पन्न होते हैं।")}

In the सद्वृत्त list he adds a simple rule — stop exertion before fatigue sets in:

{shloka("ca8", "१८", ["प्राक् श्रमाद् व्यायामवर्जी स्यात्"], "थकान आने से पहले ही व्यायाम (परिश्रम) छोड़ दे।", part=True)}

{box("key", "Read these as ergonomics in one line each: match the load to the worker's बल, build in rest before fatigue, and watch for the early signs (श्रम, क्लम, तृष्णा) that work is exceeding capacity.")}

### 4.2 Occupational hazards
| Group | Examples | Typical effect |
|---|---|---|
| Physical | heat, cold, noise, vibration, ionising radiation, poor light | heat stroke, NIHL, Raynaud's (vibration white finger), cancers, eye strain |
| Chemical | silica, coal, asbestos, cotton dust; lead, mercury; benzene; CO | pneumoconioses, plumbism, leukaemia, asphyxia |
| Biological | anthrax (wool, hides), brucellosis, leptospirosis (sewer, paddy), TB/HBV (health workers) | occupational infections |
| Mechanical / ergonomic | unguarded machines, lifting, repetitive work, bad posture | accidents, low back pain, repetitive strain injury |
| Psychosocial | shift work, monotony, insecurity, harassment | stress, sleep disturbance, hypertension, substance use |

### 4.3 Pneumoconioses (dust diseases of the lung)
- **Silicosis** — free silica (SiO₂) in mining, quarrying, stone cutting, sandblasting, glass and pottery. Commonest and most serious in India; nodular fibrosis, "snow-storm" X-ray, **predisposes to tuberculosis**. Irreversible — prevention is everything.
- **Asbestosis** — asbestos mining and products; lower-lobe fibrosis, asbestos bodies in sputum; risk of **bronchogenic carcinoma and mesothelioma**.
- **Anthracosis** — coal miners' pneumoconiosis.
- **Byssinosis** — cotton, flax, hemp dust; "Monday fever" chest tightness.
- **Bagassosis** — sugar-cane fibre (bagasse); **farmer's lung** — mouldy hay (thermophilic actinomycetes).

### 4.4 Lead poisoning (plumbism)
Sources: battery, smelting, painting, printing. Mostly inhaled as fume/dust. Features: abdominal colic, constipation, anaemia with **basophilic stippling**, **Burtonian blue line** on gums, wrist/foot drop, encephalopathy in children. Diagnosis: blood lead, urinary coproporphyrin and ALA. Prevention: substitution, exhaust ventilation, personal hygiene, no eating at work, periodic blood lead.

### 4.5 Other occupational diseases
- **Noise-induced hearing loss** — early dip at **4000 Hz**; limit commonly quoted as 85–90 dB(A) for 8 hours (verify the current Indian permissible limit).
- **Occupational cancers** — skin (soot, tar, mineral oil), bladder (aniline dyes, benzidine), lung (asbestos, chromium, nickel), leukaemia (benzene, radiation).
- **Occupational dermatitis** — the commonest occupational disease in many surveys; cement, chemicals, wet work.
- **Agricultural workers** — pesticide (organophosphate) poisoning, snakebite, heat illness, zoonoses.

### 4.6 Prevention and control
1. **Medical** — pre-placement examination (match worker to job), periodic examination, early diagnosis, notification of occupational diseases, health education, first aid.
2. **Engineering** — design of building, good housekeeping, **substitution** (the most effective measure), mechanisation, **enclosure and isolation**, local exhaust ventilation, protective devices (masks, ear plugs, goggles), environmental monitoring.
3. **Legislative** — Factories Act 1948 (cleanliness, ventilation, lighting, drinking water, canteen, crèche, restrooms, working hours, notification of diseases) and Employees' State Insurance Act 1948. Both are now being folded into the four labour codes (Occupational Safety, Health and Working Conditions Code 2020; Code on Social Security 2020) — verify which provisions are in force.

### 4.7 Employees' State Insurance (ESI)
A contributory social-security scheme for employees of factories and establishments under a wage ceiling (verify the current ceiling and contribution rates). Benefits: **medical, sickness, maternity, disablement, dependants', funeral expenses and unemployment allowance**. Administered by the ESI Corporation; medical care through ESI dispensaries and hospitals.

### 4.8 Ayurvedic contribution
दिनचर्या with अभ्यङ्ग and व्यायाम matched to बल, नस्य for dust-exposed workers (as an adjunct, not a substitute for masks), रसायन for chronic fatigue, योग and प्राणायाम for stress and posture, and सद्वृत्त for shift workers' sleep hygiene.
""",
    infographic="""
| Measure | Level | Example |
|---|---|---|
| Substitution | Engineering (best) | wet drilling instead of dry; non-lead paint |
| Enclosure / exhaust ventilation | Engineering | hood over a grinding wheel |
| Personal protection | Engineering (last line) | mask, ear muffs |
| Pre-placement & periodic exam | Medical | spirometry, blood lead, audiometry |
| Notification & compensation | Legislative | Factories Act, ESI |
| व्यायाम within बल, rest before श्रम | Ayurvedic | च. सू. ७/३३, ८/१८ |""",
    clinical="""
**Silico-tuberculosis:** silicosis sharply raises TB risk — screen silica workers for TB; silicosis is a notifiable disease in several states (verify).
**Health-care workers:** needle-stick injury (HBV, HCV, HIV), TB, violence and burn-out are real occupational hazards; hepatitis B vaccination and post-exposure prophylaxis protocols apply.
**Hierarchy of controls:** elimination → substitution → engineering controls → administrative controls → personal protective equipment.""",
    exam=dict(
        weight="Pneumoconioses and ESI are favourite short notes; a long answer on occupational hazards and their prevention is common.",
        long=["Define occupational health. Classify occupational hazards and describe the measures for their prevention.",
              "Describe the pneumoconioses. Write in detail on silicosis."],
        short=["Silicosis", "Lead poisoning", "ESI scheme — benefits", "Byssinosis and bagassosis", "Pre-placement examination"],
        viva=["Which pneumoconiosis predisposes to TB?", "Burtonian line is seen in?", "Frequency of early noise-induced hearing loss?", "Most effective engineering measure?"],
    ),
    mistakes=[
        "Writing personal protective equipment as the first line. It is the **last line**; substitution and enclosure come first.",
        "Confusing bagassosis (sugar-cane fibre) with byssinosis (cotton dust).",
    ],
    q=[
        ("तपेदिक (TB) की सम्भावना सबसे अधिक बढ़ाने वाला pneumoconiosis", ["Silicosis", "Byssinosis", "Bagassosis", "Anthracosis"], 0, "Silico-tuberculosis"),
        ("Noise-induced hearing loss में सबसे पहले dip किस आवृत्ति पर", ["4000 Hz", "500 Hz", "1000 Hz", "250 Hz"], 0, "Audiometric notch"),
        ("चरक के अनुसार अतिव्यायाम का परिणाम नहीं", ["अग्निवृद्धि", "श्रम", "तृष्णा", "रक्तपित्त"], 0, "च. सू. ७/३३ — अग्निदीप्ति व्यायाम के गुणों में है, अति के दोषों में नहीं"),
    ],
))

# ------------------------------------------------------------ 15 school health
NOTES.append(dict(
    n=15, slug="school-health-services",
    title="विद्यालय स्वास्थ्य सेवाएँ — उद्देश्य, घटक, RBSK (school health services)",
    unit="Paper II · Unit 15 — School health services",
    glance="""
School health services protect and promote the health of school children and staff, because a sick, hungry or poorly seeing child cannot learn.
School children (about 5–18 years) are a large, accessible group in whom habits for life are formed; the school is the best place to teach health and to catch defects early.
The components: health appraisal (medical examination, screening), remedial measures and follow-up, prevention of communicable disease (immunisation), healthful school environment, nutritional services (mid-day meal — now PM POSHAN), first aid and emergency care, mental health, dental and eye health, health education, and school health records.
In India the Rashtriya Bal Swasthya Karyakram (RBSK, 2013) screens children 0–18 years for the "4 Ds" — defects at birth, diseases, deficiencies and developmental delays; the School Health & Wellness programme under Ayushman Bharat adds health and wellness ambassadors in schools.
चरक's अध्ययन विधि (study routine: rise early, clean, sit in a clean level place, recite with a focused mind, repeat through the day) is the classical model of a healthy learning day.""",
    objectives=[
        "State the objectives of school health services.",
        "List and explain the components of a school health programme.",
        "Describe the health problems of school children and the screening done under RBSK.",
        "Give the standards for a healthful school environment.",
        "Relate चरक's अध्ययन विधि and सद्वृत्त to student health.",
    ],
    terms=[
        ("अध्ययन विधि", "method/routine of study", "च. वि. ८/७"),
        ("कल्य", "healthy, fit (the student)", "च. वि. ८/७"),
        ("कृतक्षण", "one who has set aside time", "च. वि. ८/७"),
        ("शुचि देश", "clean place", "च. वि. ८/७"),
        ("ब्रह्मचर्य", "disciplined conduct (also the student stage)", "—"),
    ],
    core=f"""
### 4.1 Classical model — the healthy student's day

{shloka("vi8", "७", ["कल्यः कृतक्षणः प्रातरुत्थायोपव्यूषं वा कृत्वाऽऽवश्यकमुपस्पृश्योदकं", "एवं मध्यन्दिनेऽपराह्णे रात्रौ च शश्वदपरिहापयन्नध्ययनमभ्यस्येत्"], "स्वस्थ (कल्य) और समय निकाले हुए [विद्यार्थी] प्रातः या उषःकाल में उठकर, आवश्यक [शौच आदि] करके, जल से आचमन करके [अध्ययन करे]; इसी प्रकार मध्याह्न, अपराह्न और रात्रि में भी बिना छोड़े निरन्तर अध्ययन का अभ्यास करे।", part=True)}

{box("key", "Three school-health ideas sit in this passage: the learner must be **कल्य (healthy)** first; personal hygiene precedes study; and study is spread through the day in regular sessions — the basis of a timetable with breaks.")}

### 4.2 Objectives of school health services
1. Promotion of positive health.
2. Prevention of disease.
3. Early diagnosis, treatment and follow-up of defects.
4. Awareness of health and a healthy school environment.
5. Provision of a healthy environment and mid-day nutrition.

### 4.3 Health problems of school children
Malnutrition (underweight, stunting, anaemia, now also overweight), worm infestation, dental caries, refractive errors and squint, skin infections (scabies, pediculosis), ear infections and hearing loss, respiratory infections, rheumatic heart disease, injuries, learning disability, mental-health and substance-use problems in adolescents.

### 4.4 Components of a school health programme
1. **Health appraisal** — medical examination at entry and periodically (commonly every 4 years in older texts; RBSK screens twice a year in schools — verify), daily morning inspection by teachers, height/weight, vision and hearing tests.
2. **Remedial measures and follow-up** — referral, special clinics, records.
3. **Prevention of communicable disease** — immunisation per schedule (Td at 10 and 16 years under UIP — verify), exclusion periods for infectious cases.
4. **Healthful school environment** — site, building, light, ventilation, water, toilets, furniture.
5. **Nutritional services** — mid-day meal (PM POSHAN), iron-folic acid (Weekly Iron and Folic Acid Supplementation for adolescents), deworming (National Deworming Day — albendazole twice a year).
6. **First aid and emergency care.**
7. **Mental health** — counselling, a stress-free atmosphere, no corporal punishment.
8. **Dental health, eye health** — screening and free spectacles.
9. **Health education** — personal hygiene, nutrition, road safety, life skills, adolescent and reproductive health.
10. **Education of handicapped children** and **school health records**.

### 4.5 Standards for the school environment (textbook values — verify locally)
| Item | Standard |
|---|---|
| Site | central, away from noise and nuisance, fenced, playground |
| Classroom | about 25–40 pupils; floor space about 10 sq ft per child (older norm) |
| Light | natural light from the left; window area at least 1/5 of floor area |
| Furniture | single desks of **minus** type, adjustable to the child |
| Water and toilets | safe drinking water; separate toilets for girls and boys |

### 4.6 Rashtriya Bal Swasthya Karyakram (RBSK)
Launched 2013 under NHM. Mobile health teams screen children **0–6 years at anganwadis** and **6–18 years in government and aided schools** for **4 Ds** (defects at birth, deficiencies, diseases, developmental delays including disability) — about 30 conditions; referral to **District Early Intervention Centres (DEIC)** for free treatment.

### 4.7 Ayurvedic contribution
दिनचर्या taught in class (early rising, दन्तधावन, गण्डूष, अभ्यङ्ग), age-appropriate योग and प्राणायाम, मेध्य रसायन only under supervision, सद्वृत्त for character and peer relations, and regular, wholesome meals instead of junk food.
""",
    infographic="""
> 🔑 **KEY** — school health in one chain
>
> **Healthy child (कल्य)** → appraisal & screening (RBSK 4 Ds) → remedy & follow-up → immunisation, deworming, IFA, mid-day meal → healthy environment → health education & life skills → **child who can learn**""",
    clinical="""
**RBSK's 4 Ds:** Defects at birth (neural-tube defect, Down syndrome, cleft lip/palate, club foot, congenital heart disease…), Deficiencies (anaemia, vitamin A, SAM, goitre), Diseases (skin, otitis media, RHD, dental caries, convulsions), Developmental delays (vision, hearing, motor, cognitive, autism, learning disorders).
**Adolescent health:** Rashtriya Kishor Swasthya Karyakram (RKSK, 2014) — nutrition, sexual and reproductive health, non-communicable disease, substance misuse, injuries and violence, mental health.""",
    exam=dict(
        weight="'Components of school health services' is a classic 10-mark question; RBSK and school environment standards come as short notes.",
        long=["Describe the objectives and components of school health services."],
        short=["Healthful school environment", "RBSK", "Health problems of school children", "चरक's अध्ययन विधि"],
        viva=["What are the 4 Ds of RBSK?", "Which type of desk is recommended?", "Light should come from which side?", "Drug used on National Deworming Day?"],
    ),
    mistakes=[
        "Recommending 'plus' desks. School furniture should be of the **minus** type (desk edge projects slightly over the seat).",
        "Thinking RBSK covers only school children. It covers **0–18 years**, including anganwadi children.",
    ],
    q=[
        ("RBSK में बच्चों की स्क्रीनिंग किस '4 D' के लिए", ["Defects, Diseases, Deficiencies, Developmental delays", "Diet, Drugs, Dental, Disability", "Diarrhoea, Dengue, Diphtheria, Diabetes", "Deaths, Disease, Disability, Dependency"], 0, "Rashtriya Bal Swasthya Karyakram"),
        ("विद्यालय कक्षा में प्रकाश किस ओर से आना चाहिए", ["बाईं ओर से", "पीछे से", "सामने से", "ऊपर से केवल"], 0, "School environment standards"),
        ("चरक की अध्ययन विधि में विद्यार्थी का पहला गुण", ["कल्य (स्वस्थ)", "धनी", "वृद्ध", "मौन"], 0, "कल्यः कृतक्षणः — च. वि. ८/७"),
    ],
))

# ------------------------------------------------------------ 16 disinfection
NOTES.append(dict(
    n=16, slug="disinfection",
    title="विसंक्रमण — परिभाषाएँ, भौतिक और रासायनिक विधियाँ (disinfection and sterilisation)",
    unit="Paper II · Unit 16 — Disinfection",
    glance="""
Disinfection is the killing of infectious agents outside the body by direct exposure to chemical or physical agents; sterilisation destroys all forms of life including spores; antisepsis acts on living tissue; deodorants only mask smell.
Types by timing: concurrent (immediately, while the patient is still infectious — of discharges and soiled articles), terminal (after the patient leaves, dies or is no longer infectious) and precurrent/prophylactic (e.g., chlorination of water, pasteurisation of milk).
Physical agents: sunlight, drying, heat (dry heat — flaming, incineration, hot-air oven; moist heat — boiling, pasteurisation, autoclave), radiation and filtration.
Chemical agents: chlorine and its compounds (bleaching powder, hypochlorite), phenol and cresols, alcohols, aldehydes (formaldehyde, glutaraldehyde), iodine/iodophors, hydrogen peroxide, chlorhexidine, quaternary ammonium compounds.
सद्वृत्त's daily rules — clean excretory orifices and feet, fresh unsoiled clothes, regular bathing, and fumigation in the classical texts — are the household face of the same idea.""",
    objectives=[
        "Define disinfection, sterilisation, antiseptic, deodorant and decontamination.",
        "Classify disinfection into concurrent, terminal and precurrent with examples.",
        "Describe physical methods with their temperature–time standards.",
        "Describe common chemical disinfectants, their strengths and uses.",
        "Choose the right method for excreta, sputum, linen, rooms, instruments and water.",
    ],
    terms=[
        ("शौच", "cleanliness, purification", "च. सू. ५/९८"),
        ("मलायन", "excretory orifices", "च. सू. ८/१८"),
        ("वैमल्य", "freedom from dirt", "च. सू. ८/१८"),
        ("अनुपहतवासाः", "wearing unsoiled clothes", "च. सू. ८/१८"),
        ("धूपन", "fumigation", "—"),
        ("पवित्र", "purifying", "च. सू. ५/९४"),
    ],
    core=f"""
### 4.1 Classical idea — cleanliness as daily disinfection

{shloka("ca8", "१८", ["मलायनेष्वभीक्ष्णं पादयोश्च वैमल्यमादध्यात्", "नित्यमनुपहतवासाः सुमनाः सुगन्धिः स्यात्"], "मल-मार्गों और पैरों को बार-बार स्वच्छ रखे; सदा बिना मैले वस्त्र पहने, प्रसन्नचित्त और सुगन्धित रहे।", part=True)}

{shloka("ca5", "९४", ["पवित्रं वृष्यमायुष्यं श्रमस्वेदमलापहम्"], "स्नान पवित्र करने वाला, वृष्य, आयु बढ़ाने वाला और श्रम, स्वेद तथा मल को दूर करने वाला है।", part=True)}

{box("key", "These lines are **personal hygiene**, the first barrier. Disinfection in the public-health sense goes further — it kills organisms on objects and in discharges by heat or chemicals with a defined dose and contact time.")}

### 4.2 Definitions
- **Disinfection** — killing of infectious agents outside the body by chemical or physical means (spores may survive).
- **Sterilisation** — destruction of **all** micro-organisms including spores.
- **Antiseptic** — prevents growth or kills organisms on living tissue (skin, wounds).
- **Deodorant** — suppresses bad odour; not a disinfectant.
- **Disinfestation** — removal of arthropods/rodents (e.g., delousing).
- **Decontamination** — making an object safe to handle by removing or inactivating pathogens.

### 4.3 Types
| Type | When | Example |
|---|---|---|
| Concurrent | while the patient is infectious | disinfecting stools of a cholera patient, sputum of a TB patient |
| Terminal | after the patient is removed | cleaning and airing the room, linen and mattress after discharge |
| Precurrent (prophylactic) | before any case | chlorination of water, pasteurisation of milk, hand washing |

### 4.4 Physical methods
1. **Sunlight and drying** — UV rays; useful for bedding and clothes.
2. **Dry heat** — *flaming* (needles, loops), *incineration* (hospital waste, dressings, sputum), *hot-air oven* (glassware: **160 °C for 1 hour**).
3. **Moist heat** — *boiling* 5–10 minutes (water, utensils; does not reliably kill spores); *pasteurisation* — holder **63–66 °C for 30 min** or flash/HTST **72 °C for 15 sec**; *autoclave* — **121 °C at 15 lb/in² for 15–20 min** (surgical instruments, dressings, culture media).
4. **Radiation** — UV for air and surfaces; gamma rays for disposable syringes and catheters.
5. **Filtration** — membrane filters for sera and heat-labile solutions.

### 4.5 Chemical disinfectants
| Agent | Common use | Note |
|---|---|---|
| Bleaching powder | water, latrines, excreta, rooms | about **33% available chlorine** (unstable on storage) |
| Sodium hypochlorite | blood spills, surfaces, linen | 1% for spills (often quoted), 0.5–1% surfaces — verify current protocol |
| Phenol / cresol (lysol) | excreta, floors | coal-tar derivatives; cresol stronger than phenol |
| Alcohols (60–90% ethyl/isopropyl) | hand rub, skin | not sporicidal |
| Formaldehyde | fumigation of rooms (formalin with KMnO₄), specimen preservation | toxic, irritant |
| Glutaraldehyde 2% | endoscopes, heat-sensitive instruments | "cold sterilant" with long contact |
| Iodine / povidone-iodine | skin antiseptic | broad spectrum |
| Chlorhexidine | hand scrub, mouthwash, cord care | — |
| Quaternary ammonium (cetrimide) | skin, utensils | weak against Gram-negatives |

### 4.6 Choosing a method
- **Faeces / urine** — 8% bleaching powder or 5% cresol, contact about 1–2 hours (older textbook values — verify).
- **Sputum** — collect in a cup and burn, or autoclave, or 5% cresol.
- **Linen** — boil or soak in hypochlorite, then wash.
- **Rooms (terminal)** — clean, mop with disinfectant, air and sun; formaldehyde fumigation is now used less.
- **Instruments** — autoclave; heat-sensitive ones in glutaraldehyde.
- **Water** — chlorination (see Note 12).
- **Hands** — the single most important measure: soap-and-water or alcohol rub, WHO steps.

### 4.7 Ayurvedic correlation
धूपन (fumigation) with substances such as गुग्गुलु, निम्ब, वचा, सर्षप is described for wounds and sick rooms in the classical texts; it can be taught as an adjunct for air freshening, but never as a replacement for validated sterilisation of instruments.
""",
    infographic="""
| Article | Best method |
|---|---|
| Surgical instruments, dressings | Autoclave 121 °C / 15 lb / 15–20 min |
| Glassware | Hot-air oven 160 °C / 1 hr |
| Hospital waste, sputum | Incineration |
| Milk | Pasteurisation (63 °C 30 min or 72 °C 15 s) |
| Water | Chlorination |
| Skin before injection | 70% alcohol / povidone-iodine |
| Endoscopes | 2% glutaraldehyde |""",
    clinical="""
**Biomedical waste:** Bio-Medical Waste Management Rules 2016 (amended 2018) — colour-coded segregation (yellow, red, white translucent, blue) with treatment by incineration, autoclaving, shredding (see Note 12).
**Spaulding classification:** critical items (enter sterile tissue) → sterilise; semi-critical (touch mucosa) → high-level disinfection; non-critical (touch intact skin) → low-level disinfection.
**Hand hygiene:** WHO's "5 moments" of hand hygiene in health care.""",
    exam=dict(
        weight="Definitions + types of disinfection + autoclave/pasteurisation standards make a sure short note; chemical disinfectants can come as a long answer.",
        long=["Define disinfection. Classify disinfectants and describe the methods of disinfection of excreta, sputum, linen and the sick room."],
        short=["Autoclave", "Concurrent and terminal disinfection", "Bleaching powder", "Pasteurisation of milk"],
        viva=["Autoclave temperature and pressure?", "Available chlorine in bleaching powder?", "Difference between antiseptic and disinfectant?", "Which method for glassware?"],
    ),
    mistakes=[
        "Using 'disinfection' and 'sterilisation' interchangeably. Only sterilisation kills **spores**.",
        "Calling a deodorant a disinfectant — it only masks smell.",
    ],
    q=[
        ("Autoclave का मानक", ["121 °C, 15 lb/in², 15–20 मिनट", "100 °C, 5 मिनट", "160 °C, 1 घंटा", "63 °C, 30 मिनट"], 0, "Moist heat sterilisation"),
        ("रोगी के घर से जाने के बाद कमरे का विसंक्रमण", ["Terminal", "Concurrent", "Precurrent", "Prophylactic"], 0, "Types of disinfection"),
        ("चरक के सद्वृत्त में मलायन और पैरों के लिए निर्देश", ["वैमल्य (स्वच्छता) बार-बार", "केवल अभ्यङ्ग", "उपवास", "धूमपान"], 0, "मलायनेष्वभीक्ष्णं पादयोश्च वैमल्यमादध्यात् — च. सू. ८/१८"),
    ],
))

# ------------------------------------------------------------ 17 primary health care
NOTES.append(dict(
    n=17, slug="primary-health-care",
    title="प्राथमिक स्वास्थ्य देखभाल — अल्मा-अता, तत्त्व, भारत में ग्रामीण स्वास्थ्य ढाँचा (primary health care)",
    unit="Paper II · Unit 17 — Primary health care",
    glance="""
Primary health care (PHC) is essential health care made universally accessible to individuals and families in the community, through their full participation, at a cost the community and country can afford — Declaration of Alma-Ata, 1978 ("Health for All by 2000"), reaffirmed at Astana, 2018.
Its four principles: equitable distribution, community participation, intersectoral coordination and appropriate technology (some texts add focus on prevention).
Its eight essential elements (mnemonic ELEMENTS): Education about health problems, Locally endemic disease control, Expanded immunisation, Maternal and child health incl. family planning, Essential drugs, Nutrition and food supply, Treatment of common diseases and injuries, Safe water and sanitation.
India delivers PHC through a three-tier rural system — Sub-centre (now Ayushman Arogya Mandir / Health and Wellness Centre), Primary Health Centre, Community Health Centre — with ASHA and anganwadi workers at village level (population norms in section 4.5; verify current IPHS).
चरक's चतुष्पाद — physician, medicine, attendant and patient, each with their qualities — is the classical frame for a health-care team.""",
    objectives=[
        "Define primary health care as in the Alma-Ata declaration.",
        "Explain the principles and elements of primary health care.",
        "Describe the rural health infrastructure of India with population norms and functions.",
        "Describe the role of ASHA, ANM, AWW and the Health and Wellness Centres.",
        "Relate चरक's चतुष्पाद to the components of a health-care system.",
    ],
    terms=[
        ("चतुष्पाद", "the four pillars of treatment", "च. सू. ९/३"),
        ("भिषक्", "physician", "च. सू. ९/३"),
        ("द्रव्य", "medicine/material", "च. सू. ९/३"),
        ("उपस्थाता", "attendant, nurse", "च. सू. ९/३"),
        ("रोगी", "patient", "च. सू. ९/३"),
        ("धातुसाम्य", "equilibrium of the body elements — the goal of care", "च. सू. ९/५"),
    ],
    core=f"""
### 4.1 Classical frame — the four pillars of care

{shloka("ca9", "३", ["भिषग्द्रव्याण्युपस्थाता रोगी पादचतुष्टयम्", "गुणवत् कारणं ज्ञेयं विकारव्युपशान्तये"], "वैद्य, औषध-द्रव्य, परिचारक और रोगी — ये चिकित्सा के चार पाद हैं; ये गुणयुक्त हों तो रोग की शान्ति के कारण होते हैं।")}

{shloka("ca9", "६", ["श्रुते पर्यवदातत्वं बहुशो दृष्टकर्मता", "दाक्ष्यं शौचमिति ज्ञेयं वैद्ये गुणचतुष्टयम्"], "शास्त्र-ज्ञान में निर्मलता (पूर्णता), बार-बार कर्म देखा हुआ होना (अनुभव), दक्षता और शुचिता — ये वैद्य के चार गुण हैं।")}

{box("key", "Map it to PHC: भिषक् = trained health workforce; द्रव्य = essential drugs; उपस्थाता = nurses, ANM, ASHA; रोगी = an informed, participating community. Community participation in Alma-Ata is the modern form of the 'qualities of the patient'.")}

### 4.2 Alma-Ata (1978) and after
- International Conference on Primary Health Care, Alma-Ata (now Almaty, Kazakhstan), 6–12 September 1978, convened by WHO and UNICEF.
- Goal: **Health for All by 2000 AD**; PHC declared the key to attaining it.
- **Astana Declaration (2018)** renewed the commitment, linking PHC to **Universal Health Coverage** and the SDGs.

### 4.3 Principles
1. **Equitable distribution** — services reach all, especially rural and poor (social justice; the "inverse care law" is what PHC fights).
2. **Community participation** — people plan, run and own their health care (village health committees, ASHA).
3. **Intersectoral coordination** — agriculture, water, education, housing, communication work with health.
4. **Appropriate technology** — scientifically sound, acceptable, affordable, locally maintainable (ORS, growth charts, solar cold chain).

### 4.4 Elements (ELEMENTS)
E — **E**ducation on prevailing health problems and their control · L — **L**ocally endemic disease control · E — **E**xpanded programme of immunisation · M — **M**aternal and child health including family planning · E — **E**ssential drugs · N — **N**utrition and food supply · T — **T**reatment of common diseases and injuries · S — **S**afe water and basic sanitation.
India added mental health, dental health and AYUSH integration in later policy.

### 4.5 Rural health infrastructure in India (IPHS norms — verify current figures)
| Level | Population covered (plain / hilly-tribal) | Staff (core) | Role |
|---|---|---|---|
| Village | ASHA ~1 per 1000; AWW per anganwadi | ASHA, AWW | link worker, mobilisation, home visits, ICDS |
| Sub-centre / Ayushman Arogya Mandir (SHC-HWC) | 5000 / 3000 | ANM, MPW (male), Community Health Officer at HWC | first contact, MCH, immunisation, 12 expanded service packages |
| Primary Health Centre | 30,000 / 20,000 | Medical officer (an AYUSH MO in many), nurses, pharmacist, lab technician | referral for 6 sub-centres, 4–6 beds |
| Community Health Centre | 1,20,000 / 80,000 | Surgeon, physician, obstetrician, paediatrician (specialists), 30 beds | first referral unit for 4 PHCs |
| Sub-district / district hospital | — | specialists | secondary care |

### 4.6 Village-level workers
- **ASHA** (Accredited Social Health Activist, NRHM 2005) — a woman from the village, about 1 per 1000 population; promotes institutional delivery, immunisation, family planning, home-based newborn care, DOTS; paid performance-based incentives.
- **Anganwadi worker** (ICDS, 1975) — supplementary nutrition, pre-school education, growth monitoring, referral.
- **ANM** — immunisation, antenatal and postnatal care, family planning, records.
- **Village Health, Sanitation and Nutrition Committee (VHSNC)** — community participation and untied funds.

### 4.7 Health and Wellness Centres (Ayushman Bharat, 2018)
Sub-centres and PHCs upgraded to deliver **comprehensive primary health care** — expanded packages including NCD screening (hypertension, diabetes, three common cancers), mental health, ENT, eye, oral, elderly and palliative care, emergency care, and **wellness activities such as yoga**. Renamed **Ayushman Arogya Mandir** (2023 — verify).

### 4.8 Ayurveda in PHC
AYUSH medical officers at PHCs (mainstreaming of AYUSH under NHM), AYUSH Health and Wellness Centres under the National AYUSH Mission, home remedies and kitchen herbs as appropriate technology, and स्वस्थवृत्त teaching as community health education.
""",
    infographic="""
> 🔑 **KEY** — India's rural pyramid (plain-area norms)
>
> Village (ASHA ~1000) → **SHC / AAM 5000** → **PHC 30,000** → **CHC 1,20,000 (FRU)** → District hospital
> Principles: **E**quity · **C**ommunity participation · **I**ntersectoral coordination · **A**ppropriate technology""",
    clinical="""
**Universal Health Coverage:** all people receive the health services they need without financial hardship — Ayushman Bharat has two arms: Health and Wellness Centres (primary care) and PM-JAY (hospital insurance for secondary/tertiary care).
**Selective vs comprehensive PHC:** GOBI-FFF (Growth monitoring, ORS, Breastfeeding, Immunisation, Family planning, Female education, Food supplementation) was the 1980s "selective" approach; HWCs return to comprehensive PHC.""",
    exam=dict(
        weight="'Define primary health care; describe its principles and elements' is one of the most-asked 10-mark questions in Swasthavritta Paper II.",
        long=["Define primary health care. Describe its principles and elements and the infrastructure for PHC in rural India."],
        short=["Alma-Ata declaration", "ASHA", "Health and Wellness Centre", "Community Health Centre", "चतुष्पाद"],
        viva=["Year and place of the Alma-Ata conference?", "Population covered by a PHC in plain areas?", "How many elements of PHC?", "What are the four qualities of a वैद्य?"],
    ),
    mistakes=[
        "Writing 'primary health centre' when the question asks 'primary health care'. PHC-care is the **approach**; the centre is one **institution** delivering it.",
        "Listing elements as principles. Principles = equity, community participation, intersectoral coordination, appropriate technology; the eight items are **elements**.",
    ],
    q=[
        ("Alma-Ata घोषणा का वर्ष", ["1978", "1948", "1983", "2000"], 0, "Health for All by 2000"),
        ("मैदानी क्षेत्र में एक PHC की जनसंख्या (IPHS)", ["30,000", "5,000", "1,20,000", "1,000"], 0, "Rural health infrastructure"),
        ("चरक के चतुष्पाद में 'उपस्थाता' का अर्थ", ["परिचारक", "वैद्य", "औषध", "रोगी"], 0, "भिषग्द्रव्याण्युपस्थाता रोगी — च. सू. ९/३"),
    ],
))

# ------------------------------------------------------------ 18 MCH + immunisation
NOTES.append(dict(
    n=18, slug="mch-immunisation",
    title="मातृ एवं शिशु स्वास्थ्य — प्रसव पूर्व/पश्चात् देखभाल, शिशु देखभाल, टीकाकरण सारणी (mother and child health)",
    unit="Paper II · Unit 18 — Mother and child health care",
    glance="""
Mother and child health (MCH) care aims to reduce maternal, perinatal, infant and child mortality and morbidity, promote reproductive health and the healthy growth and development of children — because mothers and children are a large, vulnerable, priority group.
Its three phases for the mother: antenatal care (at least 4 visits — WHO now advises 8 contacts — verify), intranatal care (institutional, clean, skilled birth attendance) and postnatal care (check-ups within 48 hours and up to 6 weeks).
Child care covers newborn care (warmth, early and exclusive breastfeeding, cord care, Vitamin K), growth monitoring, immunisation, nutrition (complementary feeding from 6 months), and management of diarrhoea and pneumonia.
India's Universal Immunisation Programme (UIP, 1985) gives free vaccines against about 12 diseases — the schedule in section 4.6 is the most-asked table in this paper (verify any recent additions).
सुश्रुत's कौमारभृत्य (paediatrics) — care of the child, purification of breast-milk defects, and treatment of diseases from bad milk and ग्रह — shows MCH as a classical specialty.""",
    objectives=[
        "State the objectives of MCH and the indicators used to measure it.",
        "Describe antenatal, intranatal and postnatal care, including the high-risk approach.",
        "Describe care of the newborn and infant, including breastfeeding and growth monitoring.",
        "Write the national immunisation schedule for infants, children and pregnant women.",
        "List the major MCH schemes in India and the Ayurvedic contributions (गर्भिणी परिचर्या, सूतिका परिचर्या, कौमारभृत्य).",
    ],
    terms=[
        ("कौमारभृत्य", "paediatrics, care of the child", "सु. सू. १/७"),
        ("धात्री", "wet-nurse; nurturer", "सु. सू. १/७"),
        ("स्तन्य", "breast-milk", "सु. सू. १/७"),
        ("गर्भिणी परिचर्या", "antenatal regimen (month by month)", "च. शा. ८ (not quoted here)"),
        ("सूतिका परिचर्या", "postnatal regimen", "—"),
        ("ग्रह", "afflicting entities in children (classical)", "सु. सू. १/७"),
    ],
    core=f"""
### 4.1 Classical frame

{shloka("su1", "७", ["कौमारभृत्यं नाम कुमारभरणधात्रीक्षीरदोषसंशोधनार्थं दुष्टस्तन्यग्रहसमुत्थानां च व्याधीनामुपशमनार्थम्"], "कौमारभृत्य [वह अङ्ग है जो] बालक के भरण-पोषण, धात्री के दूध के दोषों के शोधन और दूषित स्तन्य तथा ग्रहों से उत्पन्न रोगों की शान्ति के लिए है।", part=True)}

{box("key", "Three MCH ideas are packed into this definition: **child rearing** (growth and nutrition), **mother's milk quality** (maternal nutrition and breastfeeding), and **disease of the young** — the same agenda as modern MCH.")}

### 4.2 Objectives and indicators
Reduce maternal mortality (**MMR** — maternal deaths per 1,00,000 live births), infant mortality (**IMR** — per 1000 live births), neonatal (**NMR**), perinatal (**PMR**) and under-five mortality (**U5MR**); promote reproductive health, birth spacing and child development. Latest Indian values: verify against SRS bulletins (see Note 22 for definitions).

### 4.3 Antenatal care (ANC)
- **Registration** early, ideally in the first trimester; at least **4 ANC visits** in India (first within 12 weeks, then 14–26, 28–34 and 36 weeks–term — verify current guideline); WHO 2016 recommends 8 contacts.
- **At each visit:** weight, BP, pallor, oedema, fundal height, foetal heart; urine for albumin and sugar; Hb.
- **Investigations:** Hb, blood group and Rh, urine, blood sugar, VDRL/syphilis, HIV, HBsAg, ultrasound.
- **Supplements:** iron-folic acid (**1 tablet of 60 mg elemental iron + 500 µg folic acid daily for 180 days in pregnancy and 180 days postpartum** under Anaemia Mukt Bharat — verify), calcium, deworming after the first trimester.
- **Td** immunisation (section 4.6).
- **High-risk identification:** age < 18 or > 35, height < 145 cm, previous caesarean/stillbirth, severe anaemia, hypertension, diabetes, twins, malpresentation, Rh-negative.
- **Pradhan Mantri Surakshit Matritva Abhiyan (PMSMA)** — free ANC by a specialist on the 9th of every month.

### 4.4 Intranatal and postnatal care
- **Institutional delivery** by a skilled birth attendant; **Janani Suraksha Yojana** (cash incentive, 2005) and **Janani Shishu Suraksha Karyakram** (free delivery, drugs, diet, transport, 2011). Five "cleans" for home delivery: clean hands, surface, blade, cord tie, cord.
- **Postnatal:** checks at 48 hours, day 3, day 7 and 6 weeks (home-based newborn care visits by ASHA — verify schedule); watch for PPH, sepsis, eclampsia, anaemia; contraceptive counselling.

### 4.5 Care of the newborn and child
- **Essential newborn care:** dry and keep warm (skin-to-skin), breastfeeding within **1 hour**, colostrum, cord care, Vitamin K 1 mg IM, eye care, birth-dose vaccines, weigh.
- **Low birth weight** (< 2500 g) — Kangaroo Mother Care, extra feeding, warmth.
- **Exclusive breastfeeding for 6 months**, complementary feeding from 6 months, breastfeeding continued to 2 years.
- **Growth monitoring** on WHO growth charts; **ORS and zinc** for diarrhoea; IMNCI for sick children.
- **Vitamin A:** 1 lakh IU at 9 months, then 2 lakh IU every 6 months to 5 years (9 doses in all).

### 4.6 National immunisation schedule (UIP — verify recent changes)
| Age | Vaccines |
|---|---|
| Birth | BCG, OPV-0, Hepatitis B birth dose (within 24 h) |
| 6 weeks | OPV-1, Pentavalent-1 (DPT + HepB + Hib), Rotavirus-1, fIPV-1, PCV-1 |
| 10 weeks | OPV-2, Pentavalent-2, Rotavirus-2 |
| 14 weeks | OPV-3, Pentavalent-3, Rotavirus-3, fIPV-2, PCV-2 |
| 9–12 months | MR-1, JE-1 (endemic districts), PCV booster, Vitamin A (1st); fIPV-3 added in 2023 — verify |
| 16–24 months | MR-2, JE-2, DPT booster-1, OPV booster, Vitamin A (2nd, then 6-monthly to 5 years) |
| 5–6 years | DPT booster-2 |
| 10 years and 16 years | Td |
| Pregnant woman | Td-1 early in pregnancy, Td-2 four weeks later; one Td booster if vaccinated within the last 3 years |

{box("mem", "**Birth = B-O-H** (BCG, OPV-0, HepB). **6-10-14 weeks = O-P-R** (OPV, Penta, Rota) — **6 and 14** also get **fIPV and PCV**. **9 months = MR + JE + PCV-B + Vit A.** **16–24 months = boosters + MR-2.**")}

### 4.7 Major MCH programmes
RMNCH+A strategy (2013), Janani Suraksha Yojana, JSSK, PMSMA, Pradhan Mantri Matru Vandana Yojana (maternity benefit), LaQshya (labour-room quality), Mission Indradhanush (catch-up immunisation, 2014), ICDS / POSHAN Abhiyaan, Home-Based Newborn Care, RBSK (Note 15), Anaemia Mukt Bharat.

### 4.8 Ayurvedic contribution
Month-wise गर्भिणी परिचर्या (milk, घृत and मधुर औषध based diets), गर्भोपघातकर भाव to avoid (heavy exertion, fasting, emotional shock), सूतिका परिचर्या (rest, warm water, अग्नि-protective diet for about 1½ months), स्तन्य जनन and स्तन्य शोधन herbs, and स्वर्णप्राशन only as an adjunct, never in place of vaccines.
""",
    infographic="""
> 🔑 **KEY** — MCH continuum of care
>
> Adolescent (IFA, nutrition) → **ANC ≥4** (Td, IFA, Hb, BP, high-risk) → **Institutional delivery** (JSY/JSSK) → **PNC + newborn care** (BF in 1 h, warmth, Vit K) → **Infant** (EBF 6 m, UIP vaccines) → **Child** (growth chart, Vit A, ORS + zinc)""",
    clinical="""
**Leading causes of maternal death in India:** haemorrhage (mainly PPH), sepsis, hypertensive disorders, obstructed labour, unsafe abortion, plus indirect causes such as anaemia.
**Leading causes of under-five death:** prematurity and low birth weight, birth asphyxia, neonatal sepsis, pneumonia, diarrhoea — with undernutrition as the underlying cause in many.
**Cold chain:** vaccines are stored at +2 to +8 °C in ILRs; OPV is the most heat-sensitive; the Vaccine Vial Monitor shows heat exposure.""",
    exam=dict(
        weight="The immunisation schedule is almost guaranteed as a short note or within a long answer; ANC with high-risk factors is a frequent 10-mark question.",
        long=["Describe the objectives of MCH care. Write in detail on antenatal care.",
              "Write the national immunisation schedule. Add a note on the cold chain."],
        short=["Antenatal care", "Essential newborn care", "Janani Suraksha Yojana", "Vitamin A prophylaxis", "कौमारभृत्य"],
        viva=["Vaccines given at birth?", "Dose of Vitamin A at 9 months?", "When should breastfeeding start after birth?", "Which vaccine is most heat-sensitive?"],
    ),
    mistakes=[
        "Writing measles alone at 9 months. India now gives **MR (measles–rubella)** in two doses.",
        "Starting complementary feeds at 4 months. Exclusive breastfeeding continues for **6 months**.",
    ],
    q=[
        ("जन्म के समय दिए जाने वाले टीके", ["BCG, OPV-0, Hepatitis B", "MR, JE", "DPT booster", "Td"], 0, "UIP schedule"),
        ("9 माह पर Vitamin A की मात्रा", ["1 लाख IU", "2 लाख IU", "50,000 IU", "5 लाख IU"], 0, "Vitamin A prophylaxis"),
        ("सुश्रुत के अनुसार कौमारभृत्य का एक प्रयोजन", ["धात्री-क्षीर दोष संशोधन", "विष चिकित्सा", "शल्य निष्कासन", "वाजीकरण"], 0, "सु. सू. १/७"),
    ],
))

# ------------------------------------------------------------ 19 family welfare
NOTES.append(dict(
    n=19, slug="family-welfare-programme",
    title="परिवार कल्याण कार्यक्रम — गर्भनिरोधक विधियाँ, जनसंख्या नीति, MTP और PCPNDT (family welfare programme)",
    unit="Paper II · Unit 19 — Family welfare programme",
    glance="""
Family welfare means helping couples have the number of children they want, when they want them — spacing, limiting and treating infertility — as part of reproductive and child health, not merely population control.
India was the first country to launch a national family planning programme (1952); it was renamed Family Welfare (1977) and folded into RCH (1997) and the National Health Mission.
Contraceptive methods are spacing (barrier, intra-uterine devices, hormonal pills and injectables, natural methods, emergency contraception) and terminal (vasectomy and tubectomy).
The efficacy of a method is measured by the Pearl index (failures per 100 woman-years); programme reach by the couple protection rate; and the target is a total fertility rate of 2.1 (replacement level).
Laws around fertility — the MTP Act 1971 (amended 2021) and the PCPNDT Act 1994 — protect women's health and the sex ratio. चरक's सद्वृत्त lays down when sexual union is to be avoided — an early code of reproductive hygiene.""",
    objectives=[
        "Describe the evolution and goals of the family welfare programme in India.",
        "Classify contraceptive methods; describe each with advantages, drawbacks and contraindications.",
        "Define Pearl index, eligible couple, couple protection rate and TFR.",
        "Outline the National Population Policy 2000 and current schemes.",
        "Summarise the MTP and PCPNDT Acts, and the classical rules of व्यवाय.",
    ],
    terms=[
        ("व्यवाय", "sexual union", "च. सू. ८/२२"),
        ("रजस्वला", "a menstruating woman", "च. सू. ८/२२"),
        ("आतुरा", "an ill woman", "च. सू. ८/२२"),
        ("वाजीकरण", "aphrodisiac/virility therapy (one of the eight अङ्ग)", "सु. सू. १/७"),
        ("प्रजा", "progeny", "—"),
    ],
    core=f"""
### 4.1 Classical rules for व्यवाय

{shloka("ca8", "२२", ["न रजस्वलां नातुरां नामेध्यां नाशस्तां"], "रजस्वला, रोगी, अपवित्र और अप्रशस्त [स्त्री] के साथ [व्यवाय न करे]।", part=True)}

{box("key", "The full सद्वृत्त verse also forbids union when unwilling (नाकामां), in public places, at dusk, when hungry or over-fed, or tired from exertion and fasting. Read as **reproductive hygiene and consent** — it is not a contraceptive method and should not be presented as one.")}

### 4.2 Evolution in India
1952 national family planning programme (clinic approach) → 1963 extension approach → **1977 renamed Family Welfare**, voluntary → 1997 **RCH** (target-free, client-centred) → 2005 NRHM / 2013 NHM (RMNCH+A) → **Mission Parivar Vikas** (2016) in high-fertility districts → expanded basket of choices (injectable, centchroman) since 2016–17.

### 4.3 Contraceptive methods
**A. Spacing methods**
1. **Barrier** — condom (also protects against STIs), diaphragm, cervical cap, spermicides.
2. **Intra-uterine devices** — Cu-T 380A (about 10 years), Cu-T 375 (about 5 years), hormonal LNG-IUS; post-partum IUCD within 48 hours of delivery. Best time: within 10 days of the start of menstruation, or post-partum/post-abortion. Contraindications: pregnancy, PID, unexplained bleeding, distorted uterus.
3. **Hormonal** — combined oral pill (Mala-N, free in the programme), progestogen-only pill (lactating women), **centchroman (Chhaya)** — non-steroidal weekly pill (twice weekly for the first 3 months), **injectable DMPA (Antara)** every 3 months.
4. **Emergency contraception** — levonorgestrel 1.5 mg within **72 hours** (sooner is better), or Cu-T within 5 days.
5. **Natural** — lactational amenorrhoea (fully breastfeeding, amenorrhoeic, < 6 months), calendar/rhythm, basal body temperature, cervical mucus, coitus interruptus — high failure rates.

**B. Terminal methods**
- **Vasectomy** — simple, OPD procedure (no-scalpel vasectomy); not immediately effective — use another method until semen analysis is negative (about 3 months / 20 ejaculations).
- **Tubectomy** — laparoscopic or minilaparotomy; commonest method used in India.
- Compensation for loss of wages is paid to acceptors (verify current amounts).

### 4.4 Measurement
- **Pearl index** = (total accidental pregnancies × 1200) ÷ (total months of exposure) — failures per 100 woman-years.
- **Eligible couple** — currently married couple with the wife aged 15–45 (some texts 15–49).
- **Couple protection rate (CPR)** — % of eligible couples effectively protected by any method.
- **TFR** — average number of children a woman would have through her reproductive years at current rates; **replacement level = 2.1**. India's TFR reached about 2.0 in NFHS-5 (2019–21) — verify.
- **Net reproduction rate (NRR) = 1** is equivalent to replacement.

### 4.5 National Population Policy 2000
Immediate objective: meet the **unmet need** for contraception, health infrastructure and personnel. Medium-term: bring **TFR to replacement level by 2010**. Long-term: **population stabilisation by 2045** consistent with sustainable development. National Commission on Population chaired by the Prime Minister.

### 4.6 Laws
- **MTP Act 1971, amended 2021** — termination up to **20 weeks** on the opinion of one registered medical practitioner and **20–24 weeks** for special categories (rape survivors, minors, etc.) on two opinions; beyond 24 weeks for substantial foetal abnormality by a Medical Board; "any woman or her partner" for contraceptive failure (verify details).
- **PCPNDT Act 1994** (amended 2003) — bans sex selection and disclosure of the sex of the foetus; registration of all ultrasound facilities.

### 4.7 Ayurvedic perspective
गर्भाधान विधि (preparation for conception), ऋतुमती चर्या (menstrual regimen), वाजीकरण for male sub-fertility, and counselling through सद्वृत्त. Herbal "contraceptives" mentioned in later texts lack evidence and must not be advised in place of tested methods.
""",
    infographic="""
| Method | Pearl index (typical, approx.) | Note |
|---|---|---|
| No method | ~85 | — |
| Natural methods | 20–25 | high failure |
| Condom | ~13–15 | protects from STI |
| Combined pill | ~7–9 (perfect use < 1) | daily |
| DMPA injection | ~4 | every 3 months |
| Cu-T 380A | < 1 | 10 years |
| Vasectomy / tubectomy | < 0.5 | permanent |
(approximate textbook ranges — verify)""",
    clinical="""
**Cafeteria approach:** offer the full basket of methods and let the informed client choose — the opposite of targets.
**Contraindications to the combined pill:** history of thromboembolism, stroke, breast cancer, liver disease, smokers over 35, migraine with aura, uncontrolled hypertension, first 6 months of breastfeeding.
**Male participation:** India's method mix is heavily skewed to female sterilisation; vasectomy is simpler and safer.""",
    exam=dict(
        weight="'Classify contraceptive methods; describe IUDs/oral pills' is a standard long answer; Pearl index, NPP 2000, MTP Act are short notes.",
        long=["Classify contraceptive methods. Describe intra-uterine devices in detail.",
              "Describe the family welfare programme in India and the National Population Policy 2000."],
        short=["Pearl index", "Centchroman", "Emergency contraception", "MTP Act (amended 2021)", "PCPNDT Act"],
        viva=["Replacement level TFR?", "Life of Cu-T 380A?", "Time limit for levonorgestrel emergency pill?", "Year India launched family planning?"],
    ),
    mistakes=[
        "Declaring a man sterile immediately after vasectomy — another method is needed until semen analysis is negative.",
        "Calling the Pearl index a percentage. It is **pregnancies per 100 woman-years** of exposure.",
    ],
    q=[
        ("Replacement level TFR", ["2.1", "1.0", "3.0", "4.2"], 0, "Population stabilisation"),
        ("Centchroman (Chhaya) की प्रकृति", ["Non-steroidal साप्ताहिक गोली", "Progestogen injection", "Copper IUD", "Barrier विधि"], 0, "Spacing methods"),
        ("चरक के सद्वृत्त में किसके साथ व्यवाय निषिद्ध है", ["रजस्वला", "स्वस्थ पत्नी", "ऋतुस्नाता", "युवा"], 0, "न रजस्वलां नातुरां — च. सू. ८/२२"),
    ],
))

# ------------------------------------------------------------ 20 preventive geriatrics
NOTES.append(dict(
    n=20, slug="preventive-geriatrics",
    title="निवारक जराचिकित्सा — वृद्धावस्था की समस्याएँ, NPHCE, रसायन (preventive geriatrics)",
    unit="Paper II · Unit 20 — Preventive geriatrics",
    glance="""
Geriatrics is the medical care of the elderly; gerontology is the study of ageing; preventive geriatrics aims to keep older people independent, active and free of avoidable disease and disability for as long as possible ("healthy ageing").
In India a senior citizen is a person aged 60 or more; the elderly share of the population is rising (about 10% now and projected to near 20% by 2050 — verify against the latest census/LASI estimates).
Problems of the elderly are medical (NCDs, falls, sensory loss, dementia, depression, incontinence, polypharmacy), psychological (loneliness, loss of role) and social and economic (dependence, poverty, abuse, isolation).
India's response: National Programme for Health Care of the Elderly (NPHCE, 2010–11), the Maintenance and Welfare of Parents and Senior Citizens Act 2007, pensions and concessions.
चरक places the जीर्ण (old) stage after 60 years — dhātus, senses, strength, memory and speech decline and वात dominates — and रसायन (rejuvenation) is the classical preventive geriatrics.""",
    objectives=[
        "Define ageing, geriatrics and gerontology; describe the demographic transition of India.",
        "List the medical, psychological and socio-economic problems of the elderly.",
        "Describe preventive measures at primary, secondary and tertiary level.",
        "Outline NPHCE and other welfare measures for senior citizens.",
        "Explain चरक's age classification and the role of रसायन in healthy ageing.",
    ],
    terms=[
        ("जरा", "old age, senescence", "च. चि. १"),
        ("जीर्ण", "the old (stage of life)", "च. वि. ८/१२२"),
        ("वयःस्थापन", "maintaining youthfulness, arresting ageing", "सु. सू. १/७"),
        ("रसायन", "rejuvenation therapy", "च. चि. १/७–८"),
        ("वायुधातुप्राय", "dominated by वात", "च. वि. ८/१२२"),
        ("आचार रसायन", "rejuvenating conduct", "—"),
    ],
    core=f"""
### 4.1 चरक's stage of old age

{shloka("vi8", "१२२", ["हीयमानधात्विन्द्रियबलवीर्यपौरुषपराक्रमग्रहणधारणस्मरणवचनविज्ञानं भ्रश्यमानधातुगुणं वायुधातुप्रायं क्रमेण जीर्णमुच्यते आवर्षशतम्"], "[साठ वर्ष के बाद से] सौ वर्ष तक की अवस्था, जिसमें धातु, इन्द्रिय, बल, वीर्य, पौरुष, पराक्रम, ग्रहण, धारण, स्मरण, वाणी और विज्ञान क्रमशः क्षीण होते हैं, धातुओं के गुण घटते हैं और वात की प्रधानता होती है — 'जीर्ण' कहलाती है।", part=True)}

{box("key", "चरक's three वय: **बाल up to 30** (with growth to 16), **मध्य 30–60**, **जीर्ण 60–100**. The decline list (memory, speech, strength, senses) reads like a geriatric assessment checklist; **वात dominance** explains dryness, insomnia, constipation, joint pain and tremor in the old.")}

### 4.2 रसायन — the classical preventive geriatrics

{shloka("ci1", "७–८", ["दीर्घमायुः स्मृतिं मेधामारोग्यं तरुणं वयः", "प्रभावर्णस्वरौदार्यं देहेन्द्रियबलं परम्", "वाक्सिद्धिं प्रणतिं कान्तिं लभते ना रसायनात्", "लाभोपायो हि शस्तानां रसादीनां रसायनम्"], "रसायन से मनुष्य दीर्घ आयु, स्मृति, मेधा, आरोग्य, तरुण अवस्था, प्रभा, वर्ण, स्वर की उत्कृष्टता, शरीर और इन्द्रियों का परम बल, वाक्सिद्धि, विनम्रता और कान्ति प्राप्त करता है; क्योंकि रसायन उत्तम रस आदि [धातुओं] की प्राप्ति का उपाय है।")}

### 4.3 Demography and definitions
- **Ageing** — progressive, universal decline in physiological reserve with time.
- **Senior citizen in India** — 60 years and above; "oldest old" — 80+.
- **Old-age dependency ratio** — population 60+ per 100 population aged 15–59 (rising).
- **Feminisation of ageing** — more elderly women, many widowed and economically dependent.

### 4.4 Problems of the elderly
| Medical | Psychological | Social / economic |
|---|---|---|
| hypertension, IHD, stroke, diabetes, COPD, cancers | depression, anxiety | loss of income, poverty |
| osteoarthritis, osteoporosis, falls, fractures | dementia (Alzheimer's), delirium | dependence, nuclear families, migration of children |
| cataract, presbyopia, presbyacusis | loneliness, bereavement | elder abuse and neglect |
| incontinence, BPH, constipation | insomnia | lack of social security, housing |
| polypharmacy, malnutrition | loss of role after retirement | — |

### 4.5 Prevention at three levels
- **Primary** — healthy diet, regular activity (walking, योग), no tobacco, limited alcohol, immunisation (influenza, pneumococcal), fall-proofing the home, social engagement, lifelong learning.
- **Secondary** — periodic screening: BP, sugar, lipids, vision, hearing, cognition, depression, bone density, cancers; comprehensive geriatric assessment.
- **Tertiary** — rehabilitation, aids (spectacles, hearing aids, walkers), physiotherapy, palliative and long-term care, caregiver support.

### 4.6 Programmes and laws
- **NPHCE** (2010–11) — geriatric OPDs and wards at district hospitals, Regional Geriatric Centres in medical colleges, home-based care through PHCs and HWCs, National Centres for Ageing (verify names and numbers).
- **Maintenance and Welfare of Parents and Senior Citizens Act 2007** — children's legal duty to maintain parents; tribunals; old-age homes.
- **National Policy on Older Persons (1999)**; National Social Assistance Programme (Indira Gandhi National Old Age Pension Scheme); Ayushman Bharat PM-JAY extended to all aged 70+ (2024 — verify).
- **International** — UN Decade of Healthy Ageing 2021–2030; 1 October International Day of Older Persons.

### 4.7 Ayurvedic preventive geriatrics
- **रसायन** — कुटीप्रावेशिक (indoor) and वातातपिक (outdoor) methods; आमलकी, हरीतकी, गुडूची, अश्वगन्धा, शतावरी, च्यवनप्राश as diet-like supports, selected by प्रकृति and अग्नि.
- **आचार रसायन** — truthfulness, non-anger, compassion, moderate conduct: mental-health promotion for the elderly.
- **वात-शामक दिनचर्या** — daily अभ्यङ्ग, warm unctuous food, regular sleep, mild व्यायाम within बल, मात्रा बस्ति under supervision.
- **मेध्य रसायन** for cognition (शङ्खपुष्पी, ब्राह्मी, मण्डूकपर्णी) — as adjuncts with modern dementia care.
""",
    infographic="""
> 🔑 **KEY** — वय according to चरक (च. वि. ८/१२२)
>
> **बाल 0–30** (कफ; growth till 16) → **मध्य 30–60** (पित्त; full strength) → **जीर्ण 60–100** (वात; decline of धातु, इन्द्रिय, स्मृति)
> Preventive tools: रसायन + आचार रसायन + वात-शामक दिनचर्या + screening & rehabilitation""",
    clinical="""
**Falls** are the leading cause of injury-related disability in the elderly — review drugs (sedatives, antihypertensives), vision, footwear, lighting and grab-bars; strength and balance training (including योग) reduces falls.
**Polypharmacy:** five or more drugs raises the risk of adverse effects and interactions — including herb–drug interactions; always ask about Ayurvedic preparations.
**LASI (Longitudinal Ageing Study in India)** is the main national data source on elderly health.""",
    exam=dict(
        weight="'Problems of the elderly and their prevention' is the usual long answer; NPHCE and रसायन in geriatrics are short notes.",
        long=["Describe the health problems of the aged and the measures for their prevention. Add the role of रसायन."],
        short=["NPHCE", "वय classification by चरक", "Maintenance and Welfare of Parents and Senior Citizens Act", "आचार रसायन"],
        viva=["From what age is a person a senior citizen in India?", "Which दोष dominates old age?", "What is the old-age dependency ratio?", "Name two मेध्य रसायन."],
    ),
    mistakes=[
        "Saying old age begins at 70 in चरक. The जीर्ण stage begins after **60** (मध्य = 30–60).",
        "Prescribing रसायन without first correcting अग्नि and doing शोधन where indicated — रसायन acts on a clean, well-digesting body.",
    ],
    q=[
        ("चरक के अनुसार जीर्ण अवस्था में प्रधान दोष", ["वात", "पित्त", "कफ", "रक्त"], 0, "वायुधातुप्रायं — च. वि. ८/१२२"),
        ("भारत में वरिष्ठ नागरिक की आयु", ["60 वर्ष या अधिक", "50 वर्ष", "70 वर्ष", "65 वर्ष केवल पुरुष"], 0, "Senior citizen definition"),
        ("वृद्धों के स्वास्थ्य हेतु राष्ट्रीय कार्यक्रम", ["NPHCE", "RBSK", "RKSK", "JSY"], 0, "National Programme for Health Care of the Elderly"),
    ],
))

# ------------------------------------------------------------ 21 WHO and international agencies
NOTES.append(dict(
    n=21, slug="who-international-health-agencies",
    title="विश्व स्वास्थ्य संगठन और अन्तर्राष्ट्रीय स्वास्थ्य एजेंसियाँ (WHO and international health agencies)",
    unit="Paper II · Unit 21 — World Health Organization and international health agencies",
    glance="""
The World Health Organization (WHO) is the UN's specialised agency for health; its constitution came into force on 7 April 1948 — now World Health Day — and its headquarters are in Geneva.
Its objective is "the attainment by all peoples of the highest possible level of health", and its constitution gives the famous definition of health — complete physical, mental and social well-being, not merely the absence of disease or infirmity.
WHO works through the World Health Assembly (policy), the Executive Board and the Secretariat headed by the Director-General, with six regional offices; India belongs to the South-East Asia Region (SEARO, New Delhi).
Other UN agencies: UNICEF, UNFPA, UNDP, FAO, ILO, World Bank, UNAIDS; non-governmental and bilateral agencies include the Red Cross, Rockefeller and Ford Foundations, Gates Foundation, CARE, USAID, GAVI and the Global Fund.
WHO's Global Centre for Traditional Medicine at Jamnagar (2022) links WHO to AYUSH; चरक's 'आरोग्यं मूलमुत्तमम्' — health as the root of all human aims — is the classical echo of WHO's preamble.""",
    objectives=[
        "Describe the origin, objective, structure and functions of WHO.",
        "Name the WHO regions and their headquarters.",
        "Describe the functions of UNICEF and other UN agencies in health.",
        "List the major non-governmental and bilateral international health agencies.",
        "Relate the WHO definition and aims to classical statements on आरोग्य.",
    ],
    terms=[
        ("आरोग्य", "health, freedom from disease", "च. सू. १/१५"),
        ("पुरुषार्थ", "the four aims of life — धर्म, अर्थ, काम, मोक्ष", "च. सू. १/१५"),
        ("स्वस्थ", "healthy (सुश्रुत's definition — Note 1)", "सु. सू. १५/४१"),
    ],
    core=f"""
### 4.1 Classical parallel

{shloka("ca1", "१५", ["धर्मार्थकाममोक्षाणामारोग्यं मूलमुत्तमम्"], "धर्म, अर्थ, काम और मोक्ष — [इन पुरुषार्थों] का उत्तम मूल आरोग्य है।", part=True)}

{box("key", "WHO's preamble calls health a fundamental right and a basis of peace and security; चरक calls आरोग्य the root of every human aim. Both treat health as a **means to a full life**, not an end confined to the clinic.")}

### 4.2 WHO — origin and structure
- Forerunners: International Sanitary Conferences (from 1851), Office International d'Hygiène Publique (Paris, 1907), Health Organization of the League of Nations (1923).
- Constitution adopted 1946; came into force **7 April 1948** (**World Health Day**). HQ: **Geneva, Switzerland**. Members: 194 states (verify).
- **World Health Assembly** — supreme policy body; meets annually in Geneva (usually May); approves programme and budget, elects the Director-General.
- **Executive Board** — health-qualified members designated by member states; executes WHA decisions.
- **Secretariat** — headed by the **Director-General** (Dr Tedros Adhanom Ghebreyesus since 2017 — verify current holder).

### 4.3 WHO regions
| Region | Regional office |
|---|---|
| South-East Asia (SEARO) — includes India | **New Delhi** |
| Africa | Brazzaville |
| Americas (PAHO) | Washington DC |
| Europe | Copenhagen |
| Eastern Mediterranean | Cairo |
| Western Pacific | Manila |

### 4.4 Functions of WHO
Prevention and control of specific diseases (smallpox eradication 1980; polio, malaria, TB, HIV programmes), development of comprehensive health services (PHC — Alma-Ata 1978), family health, environmental health, health statistics (ICD — International Classification of Diseases), biomedical research, health literature and information, International Health Regulations (2005), essential medicines list, standards for drugs and vaccines (prequalification), emergency response, and traditional medicine strategy.

### 4.5 Other UN agencies
- **UNICEF** (United Nations Children's Fund; 1946, HQ New York) — child health and nutrition, immunisation, water and sanitation, girls' education; GOBI-FFF strategy.
- **UNFPA** — population, reproductive health, family planning.
- **UNDP** — development, coordinates UN system at country level.
- **FAO** (Rome, 1945) — food production and nutrition; **WFP** — food aid.
- **ILO** (Geneva, 1919) — workers' health and safety (see Note 14).
- **World Bank** — loans for health-system and disease-control projects.
- **UNAIDS** — HIV/AIDS coordination.

### 4.6 Non-governmental and bilateral agencies
- **International Red Cross** — founded by **Henry Dunant**, Geneva, 1863; relief in war and disaster; Indian Red Cross Society (1920).
- **Rockefeller Foundation** (1913) — hookworm, yellow fever, public-health schools (e.g., support to AIIPH Kolkata).
- **Ford Foundation** — family planning, community development.
- **Bill & Melinda Gates Foundation** (now the Gates Foundation) — vaccines, polio, malaria, maternal health.
- **CARE** — nutrition and emergency relief; **USAID**, **DANIDA**, **SIDA**, **Colombo Plan** — bilateral aid.
- **GAVI, the Vaccine Alliance** (2000) and **The Global Fund** to fight AIDS, TB and malaria (2002).

### 4.7 WHO and traditional medicine
WHO Traditional Medicine Strategy (2014–2023; new strategy from 2025 — verify), benchmarks for training and practice in Ayurveda, and the **WHO Global Centre for Traditional Medicine, Jamnagar, Gujarat** (foundation stone April 2022). ICD-11 includes a traditional-medicine chapter (Module 1 covers conditions from Chinese/Korean/Japanese medicine; an Ayurveda/Siddha/Unani module has been under development — verify).
""",
    infographic="""
> 🔑 **KEY** — WHO in one box
>
> **Born:** 7 April 1948 (World Health Day) · **HQ:** Geneva · **Policy:** World Health Assembly · **Head:** Director-General
> **Regions (6):** SEARO New Delhi · AFRO Brazzaville · PAHO Washington · EURO Copenhagen · EMRO Cairo · WPRO Manila
> **Partners:** UNICEF (NY) · FAO (Rome) · ILO (Geneva) · Red Cross (Geneva, 1863)""",
    clinical="""
**Key WHO landmarks:** smallpox declared eradicated (1980); Alma-Ata (1978); Framework Convention on Tobacco Control (2003, India ratified 2004); International Health Regulations (2005); India declared polio-free (2014, last case 2011).
**SDG 3:** "Ensure healthy lives and promote well-being for all at all ages" (2015–2030) — targets on MMR, NMR, U5MR, UHC, NCDs.""",
    exam=dict(
        weight="WHO's structure and functions is a frequent 10-mark question; UNICEF and Red Cross are short notes; regional offices are a viva favourite.",
        long=["Describe the objectives, structure and functions of WHO."],
        short=["UNICEF", "International Red Cross", "WHO regions", "WHO Global Centre for Traditional Medicine"],
        viva=["When is World Health Day?", "Where is SEARO?", "Who founded the Red Cross?", "Where is the HQ of UNICEF?"],
    ),
    mistakes=[
        "Writing WHO's HQ as New York. WHO is in **Geneva**; UNICEF is in New York.",
        "Giving 1946 as WHO's birth year. The constitution was signed in 1946 but came into force on **7 April 1948**.",
    ],
    q=[
        ("WHO का मुख्यालय", ["जिनेवा", "न्यूयॉर्क", "रोम", "नई दिल्ली"], 0, "WHO HQ"),
        ("भारत किस WHO क्षेत्र में है", ["South-East Asia (SEARO)", "Western Pacific", "Eastern Mediterranean", "Europe"], 0, "SEARO — New Delhi"),
        ("चरक के अनुसार धर्मार्थकाममोक्ष का उत्तम मूल", ["आरोग्य", "धन", "ज्ञान", "बल"], 0, "च. सू. १/१५"),
    ],
))

# ------------------------------------------------------------ 22 vital statistics
NOTES.append(dict(
    n=22, slug="vital-statistics",
    title="जीवन सांख्यिकी — दरें और अनुपात, जनगणना, SRS, आँकड़ों का प्रस्तुतीकरण (vital statistics)",
    unit="Paper II · Unit 22 — Vital statistics",
    glance="""
Vital statistics are the numerical records of vital events — births, deaths, marriages, divorces and migration — and the rates derived from them; they measure a community's health and guide planning.
India's main sources are the Census (every 10 years; last held 2011, the next delayed — verify), the Sample Registration System (SRS, since 1964–65), civil registration under the Registration of Births and Deaths Act 1969, the National Family Health Survey (NFHS), HMIS and disease notification.
The core indicators are crude birth and death rates, infant, neonatal, perinatal, under-five and maternal mortality, total fertility rate, sex ratio and life expectancy — each with a precise numerator and denominator.
Health statistics also use simple tools: rate vs ratio vs proportion; mean, median, mode, standard deviation; tables, bar and pie charts, histograms and line graphs.
चरक's estimate that the span of life 'in this age' is a hundred years, and his debate on नियत/अनियत आयु (fixed vs modifiable life span), are the classical counterparts of life expectancy and avoidable mortality.""",
    objectives=[
        "Define vital statistics and list the sources of health information in India.",
        "Define and calculate CBR, CDR, IMR, NMR, PMR, MMR, U5MR, TFR, GFR and sex ratio.",
        "Distinguish rate, ratio and proportion; describe measures of central tendency and dispersion.",
        "Describe the methods of presenting statistical data.",
        "Relate classical ideas of आयु प्रमाण and नियत/अनियत आयु to life expectancy.",
    ],
    terms=[
        ("आयुः प्रमाण", "measure (span) of life", "च. वि. ८/१२२"),
        ("नियत आयु", "fixed life span", "च. वि. ३/३२"),
        ("अनियत आयु", "modifiable life span", "च. वि. ३/३५"),
        ("कालमृत्यु / अकालमृत्यु", "timely / untimely (premature) death", "च. वि. ३/३७"),
        ("युक्ति", "rational planning/effort", "च. वि. ३/३२"),
    ],
    core=f"""
### 4.1 Classical frame — span of life and avoidable death

{shloka("vi8", "१२२", ["वर्षशतं खल्वायुषः प्रमाणमस्मिन् काले"], "इस युग में आयु का प्रमाण सौ वर्ष है।", part=True)}

{shloka("vi3", "३२", ["तयोरुदारयोर्युक्तिर्दीर्घस्य च सुखस्य च", "नियतस्यायुषो हेतुर्विपरीतस्य चेतरा"], "उन दोनों [दैव और पुरुषकार] के श्रेष्ठ होने पर उनका योग दीर्घ, सुखी और नियत आयु का कारण है; विपरीत [हीन] होने पर दूसरी [अल्प, दुःखी, अनियत आयु]।")}

{box("key", "चरक argues that life span is **not wholly fixed** — right conduct and treatment prevent अकालमृत्यु (premature death). That is exactly what falling IMR, MMR and rising life expectancy measure.")}

### 4.2 Sources of health information in India
1. **Census** — every 10 years since 1881 (first synchronous); Registrar General & Census Commissioner. Last: **2011** (next — verify).
2. **Sample Registration System (SRS)** — dual record (continuous enumeration + 6-monthly survey) since 1964–65; gives annual IMR, CBR, CDR, MMR.
3. **Civil registration** — Registration of Births and Deaths Act 1969 (amended 2023): births within 21 days.
4. **Surveys** — NFHS (1992–93 onwards; NFHS-5 2019–21), LASI, NSSO.
5. **Notification** of diseases, **IDSP**, **HMIS**, hospital records, disease registers (cancer registries).

### 4.3 Rate, ratio, proportion
- **Rate** — events in a time period ÷ population at risk × a base (1000), e.g., CDR. Time is part of it.
- **Ratio** — one quantity ÷ another, numerator not part of denominator, e.g., sex ratio, MMR (per live births).
- **Proportion** — part ÷ whole, numerator included in denominator, usually a %.

### 4.4 Core indicators
| Indicator | Formula |
|---|---|
| Crude birth rate (CBR) | live births in a year ÷ mid-year population × 1000 |
| Crude death rate (CDR) | deaths in a year ÷ mid-year population × 1000 |
| Infant mortality rate (IMR) | deaths < 1 year ÷ live births in the year × 1000 |
| Neonatal mortality rate (NMR) | deaths < 28 days ÷ live births × 1000 |
| Perinatal mortality rate (PMR) | (still-births ≥ 28 weeks + deaths in first 7 days) ÷ (live births + still-births) × 1000 |
| Under-five mortality rate (U5MR) | deaths < 5 years ÷ live births × 1000 |
| Maternal mortality ratio (MMR) | maternal deaths ÷ live births × **1,00,000** |
| General fertility rate (GFR) | live births ÷ women aged 15–49 × 1000 |
| Total fertility rate (TFR) | sum of age-specific fertility rates (× 5 for 5-year groups) ÷ 1000 — children per woman |
| Sex ratio (India) | females per **1000 males** |
| Growth rate | (CBR − CDR) ± migration |
| Life expectancy at birth | average years a newborn would live at current age-specific death rates |

{box("mem", "**IMR, NMR, U5MR — per 1000 live births. MMR — per 1,00,000 live births. PMR — denominator includes still-births.** Maternal death = death during pregnancy or within **42 days** of its end, from causes related to or aggravated by pregnancy, not accidental.")}

Latest Indian values (IMR, MMR, TFR, sex ratio, life expectancy) change every year — quote from the latest SRS bulletin / NFHS (verify before writing a figure).

### 4.5 Basic statistics
- **Central tendency** — mean (arithmetic average), median (middle value; best for skewed data), mode (most frequent).
- **Dispersion** — range, mean deviation, **standard deviation** (most used), coefficient of variation.
- **Normal distribution** — bell-shaped; mean ± 1 SD covers about 68%, ± 2 SD about 95%, ± 3 SD about 99.7%.
- **Sampling** — simple random, systematic, stratified, cluster (used in immunisation coverage surveys, "30 × 7").

### 4.6 Presentation of data
Tables (simple, frequency); **bar diagram** (discrete/qualitative data), **pie chart** (proportions), **histogram** (continuous frequency distribution, no gaps), **frequency polygon**, **line graph** (trend over time), **scatter diagram** (correlation), pictogram, maps (spot map for outbreaks).

### 4.7 Uses
Measure community health and its trends, compare places, identify priorities, plan and evaluate programmes (e.g., IMR as the best single indicator of a community's health and socio-economic status), research.
""",
    infographic="""
| Want to show | Use |
|---|---|
| Distribution of a continuous variable (heights) | Histogram |
| Comparison of categories (cases by state) | Bar diagram |
| Parts of a whole (causes of death %) | Pie chart |
| Trend over years (IMR 2000–2020) | Line graph |
| Relation between two variables | Scatter diagram |
| Location of cases in an outbreak | Spot map |""",
    clinical="""
**IMR** is considered the most sensitive single indicator of a community's health and living standards; **MMR** reflects access to emergency obstetric care.
**SDG 3 targets (2030):** MMR < 70 per 1,00,000 live births, NMR ≤ 12 and U5MR ≤ 25 per 1000 live births.
**Medical Certification of Cause of Death (MCCD)** and verbal autopsy improve cause-of-death data.""",
    exam=dict(
        weight="Definitions of IMR, MMR, TFR and the sources of vital statistics are guaranteed short notes; data presentation and standard deviation also come.",
        long=["Define vital statistics. Describe the sources of health information in India and define the important mortality indicators."],
        short=["Infant mortality rate", "Maternal mortality ratio", "Sample Registration System", "Methods of presentation of data", "Normal distribution"],
        viva=["Denominator of MMR?", "Which is the best indicator of community health?", "How long after pregnancy does a death count as maternal?", "Which average suits skewed data?"],
    ),
    mistakes=[
        "Calculating IMR per 1000 population. The denominator is **live births** in that year.",
        "Calling MMR a rate per 1000. It is a **ratio per 1,00,000 live births**.",
    ],
    q=[
        ("IMR का हर (denominator)", ["उसी वर्ष के जीवित जन्म", "मध्य-वर्ष जनसंख्या", "15–49 वर्ष की महिलाएँ", "कुल गर्भधारण"], 0, "Infant mortality rate"),
        ("Continuous data के frequency distribution के लिए", ["Histogram", "Pie chart", "Pictogram", "Spot map"], 0, "Presentation of data"),
        ("चरक के अनुसार इस युग में आयु का प्रमाण", ["100 वर्ष", "60 वर्ष", "120 वर्ष", "80 वर्ष"], 0, "वर्षशतं खल्वायुषः प्रमाणमस्मिन् काले — च. वि. ८/१२२"),
    ],
))

# ------------------------------------------------------------ 23 health administration
NOTES.append(dict(
    n=23, slug="health-administration",
    title="स्वास्थ्य प्रशासन — केन्द्र, राज्य, जिला; स्वास्थ्य समितियाँ; आयुष प्रशासन (health administration in India)",
    unit="Paper II · Unit 23 — Health administration",
    glance="""
Health administration is the planning, organising, staffing, directing, coordinating and evaluating of health services so that resources reach people efficiently.
Under the Constitution, public health, sanitation and hospitals are State subjects, while population control and family planning, medical education, and prevention of the spread of infectious disease across states are Concurrent or Union concerns — so health is run jointly.
At the Centre: the Ministry of Health and Family Welfare (Department of Health & Family Welfare; Department of Health Research), the Directorate General of Health Services (technical wing), and the Central Council of Health and Family Welfare; the Ministry of AYUSH (2014) with NCISM and NCH as regulators.
At State and district level: State health ministry and directorate, the District Health Society under NHM with the Chief Medical Officer, then block, PHC and sub-centre, linked to Panchayati Raj bodies.
India's health system was shaped by a series of committees — Bhore (1946) is the foundation; चरक's definition of चिकित्सा as coordinated action of the four pillars to restore balance is the classical view of administration.""",
    objectives=[
        "Describe the constitutional division of health responsibilities.",
        "Describe health administration at Union, State and district levels.",
        "Explain the structure of AYUSH administration and regulation.",
        "List the important health committees and their key recommendations.",
        "Relate the classical concept of चिकित्सा to coordinated health administration.",
    ],
    terms=[
        ("चिकित्सा", "treatment — coordinated action to restore धातुसाम्य", "च. सू. ९/५"),
        ("प्रवृत्ति", "activity, functioning", "च. सू. ९/५"),
        ("धातुवैकृत", "imbalance of body elements", "च. सू. ९/५"),
        ("भिषगादि चतुष्टय", "the four (physician, drug, attendant, patient)", "च. सू. ९/५"),
    ],
    core=f"""
### 4.1 Classical frame — coordinated action

{shloka("ca9", "५", ["चतुर्णां भिषगादीनां शस्तानां धातुवैकृते", "प्रवृत्तिर्धातुसाम्यार्था चिकित्सेत्यभिधीयते"], "धातुओं के विकृत होने पर, गुणयुक्त भिषक् आदि चारों की धातुसाम्य के लिए [संयुक्त] प्रवृत्ति को चिकित्सा कहते हैं।")}

{box("key", "Administration is exactly this: getting qualified staff, supplies, support staff and an engaged population to act **together** toward one goal. A health system fails when any one पाद is missing.")}

### 4.2 Constitutional position
- **State List** — public health and sanitation, hospitals and dispensaries.
- **Concurrent List** — population control and family planning, medical education and the profession, prevention of extension of infectious diseases from one state to another, drugs, food adulteration, vital statistics.
- **Union List** — port quarantine, international health relations, institutions of national importance.

### 4.3 Union level
- **Ministry of Health and Family Welfare** — Cabinet minister; **Department of Health & Family Welfare** and **Department of Health Research** (ICMR).
- **Directorate General of Health Services (DGHS)** — technical advice, central institutions, medical stores, CDSCO (drug regulator), port and airport health.
- **Central Council of Health and Family Welfare** — chaired by the Union Health Minister with state health ministers; coordination and policy.
- **National Health Mission** — Mission Steering Group and Empowered Programme Committee at the Centre.
- **Statutory regulators** — National Medical Commission, Indian Nursing Council, Dental Council, Pharmacy Council, FSSAI.

### 4.4 Ministry of AYUSH
Department of ISM&H (1995) → Department of AYUSH (2003) → **Ministry of AYUSH (9 November 2014)**. Regulators: **National Commission for Indian System of Medicine (NCISM, Act 2020)** — replaced CCIM — and **National Commission for Homoeopathy**. Research councils (CCRAS etc.), national institutes (AIIA New Delhi, NIA Jaipur, ITRA Jamnagar), **Pharmacopoeia Commission for Indian Medicine & Homoeopathy**, National AYUSH Mission (2014).

### 4.5 State and district level
- **State** — health minister, secretary, **Directorate of Health Services** (and separate directorates for medical education, family welfare, AYUSH); State Health Society under NHM.
- **District** — **Chief Medical Officer / District Health Officer**; **District Health Society** chaired by the Collector/District Magistrate (or Zila Parishad chair); district hospital, district programme officers.
- **Block / sub-district** — CHC and block PHC with block medical officer.
- **PHC and sub-centre / HWC** (see Note 17).
- **Panchayati Raj** (73rd Amendment, 1992) — Zila Parishad, Panchayat Samiti, Gram Panchayat; VHSNCs and Rogi Kalyan Samitis give community control.

### 4.6 Important health committees
| Committee | Year | Key recommendation |
|---|---|---|
| Bhore (Health Survey & Development) | 1946 | integrate preventive and curative care; PHC per 10,000–20,000 (long term); 3-month social-medicine training — "father of PHC idea" in India |
| Mudaliar (Health Survey & Planning) | 1962 | strengthen existing PHCs before opening new; district hospitals |
| Chadah | 1963 | basic health worker per 10,000 for malaria maintenance |
| Mukherji | 1965 / 1966 | separate staff for family planning; delink malaria |
| Jungalwalla (integration) | 1967 | integrated health services, unified cadre, no private practice |
| Kartar Singh | 1973 | **multipurpose workers** (male and female); sub-centre per 3000–3500 |
| Shrivastav | 1975 | **village health guides**, Rural Health Scheme 1977 |
| Bajaj | 1986 | health manpower planning |

### 4.7 Functions of health administration
Planning (needs assessment, objectives), organising, staffing, directing, coordinating, reporting, budgeting (POSDCORB — Gulick), monitoring and evaluation, health-management information (HMIS), supply-chain management, quality assurance (NQAS), and intersectoral coordination.
""",
    infographic="""
> 🔑 **KEY** — the administrative ladder
>
> **Union:** MoHFW (DoHFW, DHR) · DGHS · CCHFW · Ministry of AYUSH (NCISM, NCH)
> ↓ **State:** Health Ministry · Directorate of Health Services · State Health Society
> ↓ **District:** CMO · District Health Society · District Hospital
> ↓ **Block:** CHC → **PHC** → **SHC / Ayushman Arogya Mandir** → ASHA · VHSNC""",
    clinical="""
**Management tools used in programmes:** PERT/CPM for timelines, cost-benefit and cost-effectiveness analysis, input–process–output–outcome monitoring, supportive supervision, and the Health Management Information System (HMIS) portal.
**Rogi Kalyan Samiti** (patient welfare committee) — a registered society managing a public hospital's untied funds with community representation.""",
    exam=dict(
        weight="Health committees and the organisation of health services at Centre/State/district are regular 5- and 10-mark questions.",
        long=["Describe the organisation of health services in India at the Central, State and district levels."],
        short=["Bhore committee", "Kartar Singh committee", "Ministry of AYUSH and NCISM", "Central Council of Health and Family Welfare", "Constitutional position of health"],
        viva=["Which committee recommended multipurpose workers?", "Is public health a State or Union subject?", "When was the Ministry of AYUSH formed?", "Which Act set up NCISM?"],
    ),
    mistakes=[
        "Saying health is wholly a Union subject. Public health and hospitals are on the **State List**; family planning and medical education are **Concurrent**.",
        "Crediting Mudaliar with multipurpose workers — that was **Kartar Singh (1973)**.",
    ],
    q=[
        ("Multipurpose worker की सिफारिश करने वाली समिति", ["Kartar Singh (1973)", "Bhore (1946)", "Mudaliar (1962)", "Chadah (1963)"], 0, "Health committees"),
        ("भारत में आयुष मंत्रालय का गठन", ["2014", "1995", "2003", "2020"], 0, "Ministry of AYUSH, 9 Nov 2014"),
        ("चरक के अनुसार चिकित्सा का प्रयोजन", ["धातुसाम्य", "धातुक्षय", "दोषवृद्धि", "मलसञ्चय"], 0, "प्रवृत्तिर्धातुसाम्यार्था — च. सू. ९/५"),
    ],
))

# ------------------------------------------------------------ 24 national health programmes
NOTES.append(dict(
    n=24, slug="national-health-programmes",
    title="राष्ट्रीय स्वास्थ्य कार्यक्रम — संक्रामक और गैर-संक्रामक रोग नियन्त्रण कार्यक्रम (national health programmes)",
    unit="Paper II · Unit 24 — National health programmes",
    glance="""
National health programmes are centrally planned, mostly centrally funded schemes against diseases or for groups that are national priorities; since 2005 most run under the umbrella of the National Health Mission (NRHM 2005 + NUHM 2013 = NHM).
Communicable-disease programmes: tuberculosis (NTEP), vector-borne diseases (NCVBDC — malaria, filaria, dengue, chikungunya, JE, kala-azar), leprosy (NLEP), HIV/AIDS (NACP), Universal Immunisation, viral hepatitis (NVHCP), rabies, and disease surveillance (IDSP / IHIP).
Non-communicable and other programmes: NP-NCD (formerly NPCDCS — cancer, diabetes, CVD, stroke), blindness (NPCBVI), mental health (NMHP), tobacco control (NTCP), iodine deficiency (NIDDCP), deafness (NPPCD), oral health, elderly (NPHCE), palliative care, and nutrition and RMNCH+A.
Each programme should be known by its aim/target, strategy, key diagnosis and treatment protocol, and incentives — targets change often, so mark them for checking against the latest MoHFW guidelines (verify).
चरक's advice to gather medicines before an epidemic strikes, so that no disease of जनपदोद्ध्वंस is hard to counter, is the classical idea of programme preparedness and supply chains.""",
    objectives=[
        "List the national health programmes of India under NHM.",
        "Describe NTEP, NCVBDC (malaria), NLEP and NACP — aims, strategy, diagnosis and treatment.",
        "Describe NP-NCD, NPCBVI, NIDDCP and NTCP briefly.",
        "Explain the role of IDSP in surveillance and outbreak response.",
        "State how AYUSH is integrated in national programmes.",
    ],
    terms=[
        ("जनपदोद्ध्वंस", "community-wide destruction by epidemic", "च. वि. ३/४"),
        ("भैषज्य उद्धरण", "collecting/stockpiling medicines in advance", "च. वि. ३/४"),
        ("प्रतीकार", "counter-measure", "च. वि. ३/४"),
        ("रसायन", "rejuvenation; used for protection in epidemics", "च. वि. ३/१४"),
    ],
    core=f"""
### 4.1 Classical frame — preparedness

{shloka("vi3", "४", ["तस्मात् प्रागुद्ध्वंसात् प्राक् च भूमेर्विरसीभावादुद्धरध्वं सौम्य भैषज्यानि", "न हि सम्यगुद्धृतेषु सौम्य भैषज्येषु सम्यग्विहितेषु सम्यक् चावचारितेषु जनपदोद्ध्वंसकराणां विकाराणां किञ्चित् प्रतीकारगौरवं भवति"], "इसलिए, सौम्य! [जनपद के] विनाश से पहले और भूमि के रसहीन होने से पहले ही औषधियाँ एकत्र कर लो। औषधियाँ ठीक से एकत्र की गई हों, ठीक से तैयार की गई हों और ठीक से प्रयोग की जाएँ, तो जनपदोद्ध्वंसकारी रोगों का प्रतिकार कठिन नहीं होता।", part=True)}

{box("key", "Three programme lessons: **stock in advance** (supply chain), **prepare correctly** (quality / standard regimens), **deliver correctly** (implementation, adherence). Modern programmes fail at the same three points.")}

### 4.2 National Tuberculosis Elimination Programme (NTEP)
RNTCP (1997, DOTS) renamed NTEP (2020). Goal: end TB, ahead of the SDG 2030 target (national target year 2025 — verify current). Diagnosis: sputum microscopy and **NAAT (CBNAAT / TrueNat)** with drug-resistance testing upfront. Treatment of drug-sensitive TB: **2HRZE + 4HRE** daily, fixed-dose combinations by weight band; drug-resistant TB regimens (shorter oral BPaLM regimens — verify). **Ni-kshay** portal; **Ni-kshay Poshan Yojana** — monthly nutrition support by DBT (amount revised 2024 — verify); TB Mukt Bharat / Pradhan Mantri TB Mukt Bharat Abhiyaan (community "Ni-kshay Mitra" support); TB preventive therapy for contacts.

### 4.3 Vector-borne diseases (NCVBDC, formerly NVBDCP)
- **Malaria** — NMEP 1958 (eradication) → MPO 1977 → NAMP → NVBDCP; National Framework for Malaria Elimination 2016–2030 (zero indigenous cases by 2027, elimination by 2030 — verify). Diagnosis: RDT/microscopy; treatment: **chloroquine + primaquine (14 days) for P. vivax; ACT (artesunate + sulfadoxine-pyrimethamine; artemether-lumefantrine in the north-east) + single-dose primaquine for P. falciparum**. Vector control: IRS, long-lasting insecticidal nets, larvicides, Gambusia fish. Indicators: **API** (annual parasite incidence per 1000), ABER, SPR.
- **Lymphatic filariasis** — mass drug administration (DEC + albendazole; IDA with ivermectin in some districts), morbidity management.
- **Dengue / chikungunya** — Aedes control, no specific antiviral; **Kala-azar** — elimination target, single-dose liposomal amphotericin B, IRS; **JE** — vaccination in endemic districts.

### 4.4 National Leprosy Eradication Programme (NLEP)
Leprosy eliminated as a public-health problem nationally in 2005 (prevalence < 1 per 10,000). **MDT**: paucibacillary (1–5 lesions) — rifampicin, clofazimine, dapsone for **6 months**; multibacillary (> 5 lesions) — same three drugs for **12 months** (uniform three-drug regimen since 2018 — verify). Active case detection (LCDC), single-dose rifampicin post-exposure prophylaxis for contacts, disability prevention and medical rehabilitation, Sparsh Leprosy Awareness Campaign (30 January).

### 4.5 National AIDS Control Programme (NACP)
NACO (1992); NACP phase V (2021–26). Strategy: prevention (targeted interventions for high-risk groups, condom promotion, blood safety, PPTCT, STI care), testing (ICTC), free **ART for all diagnosed (test and treat)**, viral-load monitoring, the **95-95-95** targets, HIV/AIDS (Prevention and Control) Act 2017 against discrimination.

### 4.6 Non-communicable and other programmes
- **NP-NCD** (NPCDCS 2010, renamed 2023) — population-based screening of 30+ for hypertension, diabetes and oral, breast and cervical cancer at HWCs; NCD clinics at CHC/district.
- **NPCBVI** (1976; first in the world to integrate blindness control) — cataract surgery, school eye screening, free spectacles, eye donation; goal of reducing blindness prevalence (target 0.25% — verify).
- **NIDDCP** (NGCP 1962 → 1992) — universal salt iodisation: **≥ 30 ppm at production and ≥ 15 ppm at consumer level**; ban on non-iodised salt for direct human consumption.
- **NTCP** (2007) and **COTPA 2003** — no smoking in public places, no sale to minors or within 100 yards of educational institutions, pictorial warnings; tobacco cessation (quitline 1800-11-2356).
- **National Mental Health Programme** (1982) with District Mental Health Programme; Tele-MANAS (2022).
- **Pulse Polio** (1995) — India polio-free since 2014.
- **IDSP** (2004) → **Integrated Health Information Platform (IHIP)** — S (syndromic), P (presumptive) and L (laboratory) forms; rapid response teams for outbreaks.

### 4.7 AYUSH in national programmes
Mainstreaming of AYUSH under NHM (co-located AYUSH clinics, AYUSH MOs at PHCs), the **National AYUSH Mission**, AYUSH integration in NP-NCD (pilot with CCRAS), AYUSH Health and Wellness Centres, and protocols such as the **National Clinical Management Protocol based on Ayurveda and Yoga** issued during COVID-19 — always as an add-on to standard programme care.
""",
    infographic="""
| Programme | Key fact to remember |
|---|---|
| NTEP | NAAT diagnosis; 2HRZE/4HRE; Ni-kshay Poshan Yojana |
| NCVBDC — malaria | API; ACT for P. falciparum; elimination by 2030 |
| NLEP | MDT 6 months (PB) / 12 months (MB) |
| NACP | test and treat; 95-95-95 |
| NPCBVI | cataract surgery; free spectacles to school children |
| NIDDCP | salt iodine ≥ 30 ppm production, ≥ 15 ppm consumer |
| NTCP / COTPA | no sale within 100 yards of schools |
| IDSP / IHIP | S-P-L reporting; rapid response teams |""",
    clinical="""
**National Health Mission components:** RMNCH+A, communicable disease control, NCD control, health-system strengthening (infrastructure, human resources, free drugs and diagnostics initiatives, ambulance 108/102), and the urban mission (NUHM).
**Free Drugs and Diagnostics Service Initiatives** under NHM ensure essential medicines and tests free at public facilities.""",
    exam=dict(
        weight="One national programme comes as a long answer almost every year (TB, malaria, leprosy or AIDS); NIDDCP, NPCBVI, IDSP and COTPA are short notes. Always write the latest strategy and mark targets for checking.",
        long=["Describe the National Tuberculosis Elimination Programme.", "Describe the National Leprosy Eradication Programme."],
        short=["NIDDCP", "NPCBVI", "IDSP", "COTPA 2003", "Pulse Polio"],
        viva=["Duration of MDT for MB leprosy?", "Iodine level of salt at consumer level?", "Which test is now used first for TB diagnosis?", "What does API stand for?"],
    ),
    mistakes=[
        "Writing old RNTCP intermittent regimens (Cat I/II). NTEP uses **daily fixed-dose combinations** by weight band.",
        "Treating every malaria case with chloroquine alone — **P. falciparum needs ACT**, and P. vivax needs **primaquine for radical cure**.",
    ],
    q=[
        ("Multibacillary leprosy में MDT की अवधि", ["12 माह", "6 माह", "24 माह", "3 माह"], 0, "NLEP"),
        ("उपभोक्ता स्तर पर नमक में आयोडीन (NIDDCP)", ["≥ 15 ppm", "≥ 30 ppm", "≥ 5 ppm", "≥ 50 ppm"], 0, "Universal salt iodisation"),
        ("चरक के अनुसार जनपदोद्ध्वंस से पहले क्या करें", ["औषधियाँ एकत्र करें", "देश छोड़ दें", "उपवास करें", "केवल मन्त्र जप"], 0, "उद्धरध्वं सौम्य भैषज्यानि — च. वि. ३/४"),
    ],
))

# ------------------------------------------------------------ 25 national health policy
NOTES.append(dict(
    n=25, slug="national-health-policy",
    title="राष्ट्रीय स्वास्थ्य नीति — 1983, 2002, 2017; आयुष नीति (national health policy)",
    unit="Paper II · Unit 25 — National health policy",
    glance="""
A national health policy states a government's goals, priorities and strategies for the health of its people, and guides programmes, budgets and laws.
India has had three: NHP 1983 (Health for All by 2000 through primary health care), NHP 2002 (increase public spending, decentralise, use the private sector, time-bound disease targets) and NHP 2017 (the current policy).
NHP 2017 aims at "the highest possible level of health and well-being for all at all ages, through a preventive and promotive health-care orientation in all developmental policies, and universal access to good quality health care services without anyone having to face financial hardship".
Its signature targets include public health spending of 2.5% of GDP by 2025, life expectancy 70 years, TFR 2.1, and lower IMR, U5MR and MMR — plus comprehensive primary care through Health and Wellness Centres and mainstreaming of AYUSH (medical pluralism).
सुश्रुत's statement of the purpose of आयुर्वेद — freeing the sick from disease and protecting the health of the healthy — is a two-line national health policy.""",
    objectives=[
        "Explain the need for and the elements of a national health policy.",
        "Compare NHP 1983, NHP 2002 and NHP 2017.",
        "List the goals, principles and key targets of NHP 2017.",
        "Describe the place of AYUSH in national policy (NHP 2017, National Policy on ISM&H 2002).",
        "Relate classical statements of the aim of आयुर्वेद to health policy.",
    ],
    terms=[
        ("प्रयोजन", "purpose, aim", "सु. सू. १/१४"),
        ("व्याधिपरिमोक्ष", "release from disease (curative care)", "सु. सू. १/१४"),
        ("स्वस्थस्य रक्षण", "protection of the healthy (preventive and promotive care)", "सु. सू. १/१४"),
        ("स्वास्थ्यरक्षण", "health protection", "च. सू. ५/१३"),
    ],
    core=f"""
### 4.1 Classical policy statement

{shloka("su1", "१४", ["इह खल्वायुर्वेदप्रयोजनं व्याध्युपसृष्टानां व्याधिपरिमोक्षः स्वस्थस्य रक्षणं च"], "यहाँ आयुर्वेद का प्रयोजन है — रोग से पीड़ित लोगों को रोग से मुक्त करना और स्वस्थ व्यक्ति के स्वास्थ्य की रक्षा करना।", part=True)}

{box("key", "Every modern health policy balances these two halves — **curative care** (व्याधिपरिमोक्ष) and **preventive–promotive care** (स्वस्थस्य रक्षण). NHP 2017 explicitly shifts weight toward the second half.")}

### 4.2 NHP 1983
- Response to Alma-Ata; goal **Health for All by 2000 AD**.
- Universal, comprehensive primary health care; network of sub-centres, PHCs, CHCs by population norms; community participation through health volunteers; integration of ISM&H into the system; time-bound targets (IMR < 60, CBR 21, life expectancy 64 by 2000 — textbook targets).

### 4.3 NHP 2002
- Raise public health spending to 2% of GDP (later goal), states to spend 7–8% of their budget on health.
- Decentralisation to Panchayati Raj; use of private sector and NGOs; mainstreaming of ISM&H.
- Disease targets: eradicate polio and yaws (2005), eliminate leprosy (2005), kala-azar (2010), lymphatic filariasis (2015); zero growth of HIV by 2007; reduce TB, malaria and blindness mortality by 50% by 2010; IMR 30 and MMR 100 by 2010.
- Led to NRHM (2005).

### 4.4 NHP 2017 — the current policy
**Goal** (section 1, At a glance) — UHC with a preventive and promotive orientation.

**Key principles** — professionalism, integrity and ethics; equity; affordability; universality; patient-centred and quality care; accountability; inclusive partnerships; **pluralism**; decentralisation; dynamism and adaptiveness.

**Selected targets** (as written in the policy; check progress figures before quoting)
| Area | Target |
|---|---|
| Life expectancy at birth | 67.5 → **70 years by 2025** |
| TFR | **2.1** nationally and at state level by 2025 |
| U5MR | **23 by 2025** |
| MMR | **100 by 2020** |
| IMR | **28 by 2019** |
| NMR | 16 and still-birth rate single digit by 2025 |
| Public health expenditure | **2.5% of GDP by 2025** |
| State health spending | > 8% of state budget by 2020 |
| Household catastrophic health expenditure | reduce by 25% by 2025 |

**Key strategies** — comprehensive primary care through **Health and Wellness Centres** (about two-thirds of resources to primary care), strategic purchasing from the private sector for secondary/tertiary care (became PM-JAY), free drugs and diagnostics, a digital health architecture (now the Ayushman Bharat Digital Mission), health in all policies (Swachh Bharat, clean air, road safety, nutrition, tobacco and alcohol control), and **mainstreaming AYUSH** — "triple integration": co-location, AYUSH in HWCs, integrated research and education; yoga promoted in schools and workplaces.

### 4.5 AYUSH-specific policy
- **National Policy on Indian Systems of Medicine & Homoeopathy (2002)** — quality education, standardised drugs (pharmacopoeia), research, integration into health care delivery, conservation of medicinal plants.
- **National AYUSH Mission (2014)**; AYUSH Health and Wellness Centres; National Commission for ISM Act 2020 (regulation of education and practice); Ayurveda Day (Dhanvantari Jayanti) and International Day of Yoga (21 June, from 2015).

### 4.6 Writing a policy answer
Structure: definition → need → historical evolution (1983, 2002) → NHP 2017 goal, principles, targets, strategies → AYUSH → critical comment (spending still far below target, out-of-pocket expenditure high, human-resource gaps — verify current numbers) → conclusion.
""",
    infographic="""
| | NHP 1983 | NHP 2002 | NHP 2017 |
|---|---|---|---|
| Central idea | Health for All by 2000 through PHC | more public money, decentralise, private partners | UHC with prevention and promotion first |
| Signature targets | IMR < 60 by 2000 | polio/leprosy by 2005; IMR 30 by 2010 | PHE 2.5% GDP, LE 70, TFR 2.1 by 2025 |
| AYUSH | integration of ISM&H | mainstreaming | pluralism, triple integration |
| Led to | PHC expansion | NRHM 2005 | HWCs + PM-JAY (Ayushman Bharat 2018) |""",
    clinical="""
**Universal Health Coverage** has three dimensions — population covered, services covered, and the share of cost covered (financial protection) — the WHO "UHC cube".
**Out-of-pocket expenditure** remains a large share of total health spending in India (National Health Accounts estimates — verify the latest figure) and is the main reason NHP 2017 emphasises financial protection.""",
    exam=dict(
        weight="NHP 2017 — goal, principles and targets — is the expected long answer; a comparison of the three policies or the place of AYUSH comes as a short note.",
        long=["Describe the National Health Policy 2017 with its goals, principles and targets. Add a note on AYUSH in the policy."],
        short=["NHP 1983", "NHP 2002", "Pluralism in NHP 2017", "National Policy on ISM&H 2002"],
        viva=["Public health spending target of NHP 2017?", "Which policy aimed at Health for All by 2000?", "Life expectancy target of NHP 2017?", "सुश्रुत's two aims of आयुर्वेद?"],
    ),
    mistakes=[
        "Quoting NHP 2002's 2% of GDP as the current target. NHP 2017 set **2.5% of GDP by 2025**.",
        "Writing NHP 2017 targets as achieved facts. They are **targets** — check the latest SRS/NHA data before claiming progress.",
    ],
    q=[
        ("NHP 2017 के अनुसार 2025 तक सार्वजनिक स्वास्थ्य व्यय का लक्ष्य", ["GDP का 2.5%", "GDP का 1%", "GDP का 5%", "GDP का 10%"], 0, "NHP 2017 targets"),
        ("'Health for All by 2000' किस नीति का लक्ष्य था", ["NHP 1983", "NHP 2002", "NHP 2017", "NPP 2000"], 0, "First national health policy"),
        ("सुश्रुत के अनुसार आयुर्वेद का प्रयोजन", ["रोगी का व्याधिपरिमोक्ष और स्वस्थ की रक्षा", "केवल शल्य", "केवल रसायन", "केवल विष चिकित्सा"], 0, "सु. सू. १/१४"),
    ],
))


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


N = {s["n"]: f"note.sw.{s['n']:02d}-{s['slug']}" for s in NOTES}
SET1 = [
    ("सुश्रुत के स्वस्थ-लक्षण में 'प्रसन्न' होना किनका कहा है?", "आत्मा, इन्द्रिय और मन", ["दोष, धातु और मल", "अग्नि और ओज", "रस और रक्त"], "प्रसन्नात्मेन्द्रियमनाः स्वस्थ इत्यभिधीयते — सु. सू. १५/४१।", N[1]),
    ("Immunisation निवारण के किस स्तर में आता है?", "Primary — specific protection", ["Primordial", "Secondary", "Tertiary"], "Leavell & Clark के अनुसार।", N[1]),
    ("अष्टाङ्गहृदय के अनुसार दन्तपवन की लम्बाई", "१२ अंगुल", ["८ अंगुल", "१६ अंगुल", "६ अंगुल"], "प्रगुणं द्वादशाङ्गुलम् — अ. हृ. सू. २/३।", N[2]),
    ("नित्य प्रयोग हेतु अञ्जन", "सौवीराञ्जन", ["रसाञ्जन", "पुष्पाञ्जन", "नीलाञ्जन"], "सौवीरमञ्जनं नित्यं हितमक्ष्णोः — च. सू. ५/१५।", N[2]),
    ("त्रय उपस्तम्भ में सम्मिलित नहीं", "व्यायाम", ["आहार", "स्वप्न (निद्रा)", "ब्रह्मचर्य"], "आहारः स्वप्नो ब्रह्मचर्यम् — च. सू. ११/३५।", N[3]),
    ("आदान काल की ऋतुएँ", "शिशिर, वसन्त, ग्रीष्म", ["वर्षा, शरद्, हेमन्त", "हेमन्त, शिशिर, वसन्त", "ग्रीष्म, वर्षा, शरद्"], "अ. हृ. सू. ३/२।", N[4]),
    ("ऋतुसन्धि की कुल अवधि", "१४ दिन", ["७ दिन", "३० दिन", "३ दिन"], "ऋत्वोरन्त्यादिसप्ताहौ ऋतुसन्धिः — अ. हृ. सू. ३/५८।", N[4]),
    ("चरक के अनुसार अहित आदत छोड़ने का क्रम", "पादांशिक (चौथाई-चौथाई)", ["एकदम त्याग", "अर्धांशिक", "द्विगुण"], "क्रमः पादांशिको भवेत् — च. सू. ७/३७।", N[5]),
    ("चरक के अनुसार सद्वृत्त-पालन से एक साथ सिद्ध होते हैं", "आरोग्य और इन्द्रियविजय", ["धन और यश", "बल और वर्ण", "पुत्र और कीर्ति"], "अर्थद्वयमारोग्यमिन्द्रियविजयं चेति — च. सू. ८/१८।", N[6]),
    ("आहारविधि-विशेषायतनों की संख्या", "८", ["१२", "१०", "६"], "प्रकृति, करण, संयोग, राशि, देश, काल, उपयोगसंस्था, उपयोक्ता — च. वि. १/२१।", N[7]),
]
SET2 = [
    ("'स्थिरसुखमासनम्' किसका सूत्र है?", "पातञ्जल योगसूत्र", ["हठयोगप्रदीपिका", "चरक संहिता", "घेरण्ड संहिता"], "यो. सू. २/४६।", N[9]),
    ("षट्कर्म में सम्मिलित नहीं", "भ्रामरी", ["नेति", "नौलि", "त्राटक"], "धौति, बस्ति, नेति, त्राटक, नौलि, कपालभाति — ह. प्र. २/२२; भ्रामरी कुम्भक है।", N[9]),
    ("Hip bath (कटि स्नान) किस प्राकृतिक चिकित्सक से जुड़ा है?", "Louis Kuhne", ["Hahnemann", "Jenner", "Pasteur"], "Naturopathy history.", N[10]),
    ("जनपदोद्ध्वंसकर भावों में चरक के अनुसार सबसे गरीय (कठिन)", "काल", ["देश", "जल", "वायु"], "च. वि. ३/१०।", N[11]),
    ("पेयजल में 1 घंटे बाद न्यूनतम free residual chlorine", "0.5 mg/L", ["0.05 mg/L", "5 mg/L", "2 mg/L"], "Standard chlorination rule.", N[12]),
    ("भारत में NDMA के अध्यक्ष", "प्रधानमंत्री", ["राष्ट्रपति", "गृह मंत्री", "स्वास्थ्य मंत्री"], "Disaster Management Act 2005.", N[13]),
    ("तपेदिक की सम्भावना सबसे अधिक बढ़ाने वाला pneumoconiosis", "Silicosis", ["Byssinosis", "Bagassosis", "Anthracosis"], "Silico-tuberculosis.", N[14]),
    ("RBSK में बच्चों की स्क्रीनिंग किस आयु-वर्ग की होती है?", "0–18 वर्ष", ["केवल 6–14 वर्ष", "केवल 0–5 वर्ष", "15–24 वर्ष"], "Rashtriya Bal Swasthya Karyakram — 4 Ds।", N[15]),
    ("Glassware के लिए hot-air oven का मानक", "160 °C, 1 घंटा", ["121 °C, 15 मिनट", "100 °C, 10 मिनट", "63 °C, 30 मिनट"], "Dry heat sterilisation.", N[16]),
    ("चरक के चतुष्पाद में 'उपस्थाता' का अर्थ", "परिचारक", ["वैद्य", "औषध", "रोगी"], "भिषग्द्रव्याण्युपस्थाता रोगी पादचतुष्टयम् — च. सू. ९/३।", N[17]),
]
SET3 = [
    ("UIP में जन्म के समय दिए जाने वाले टीके", "BCG, OPV-0, Hepatitis B", ["MR-1, JE-1", "DPT booster", "Td"], "National immunisation schedule.", N[18]),
    ("सुश्रुत के अनुसार कौमारभृत्य का एक प्रयोजन", "धात्री-क्षीर दोष संशोधन", ["विष चिकित्सा", "शल्य निष्कासन", "ऊर्ध्वजत्रु रोग"], "सु. सू. १/७।", N[18]),
    ("Pearl index की इकाई", "प्रति 100 woman-years गर्भधारण", ["प्रतिशत दम्पति", "प्रति 1000 जीवित जन्म", "प्रति 1,00,000 महिलाएँ"], "Failures × 1200 ÷ months of exposure.", N[19]),
    ("चरक के अनुसार जीर्ण (वृद्ध) अवस्था में प्रधान", "वात", ["पित्त", "कफ", "रक्त"], "वायुधातुप्रायं क्रमेण जीर्णमुच्यते — च. वि. ८/१२२।", N[20]),
    ("WHO का South-East Asia क्षेत्रीय कार्यालय", "नई दिल्ली", ["मनीला", "काहिरा", "जिनेवा"], "SEARO।", N[21]),
    ("MMR का हर (denominator)", "1,00,000 जीवित जन्म", ["1000 जीवित जन्म", "1000 जनसंख्या", "15–49 वर्ष की 1000 महिलाएँ"], "Maternal mortality ratio.", N[22]),
    ("Multipurpose worker की सिफारिश करने वाली समिति", "Kartar Singh (1973)", ["Bhore (1946)", "Mudaliar (1962)", "Shrivastav (1975)"], "Health committees.", N[23]),
    ("Multibacillary leprosy में MDT की अवधि", "12 माह", ["6 माह", "24 माह", "3 माह"], "NLEP.", N[24]),
    ("NHP 2017 के अनुसार 2025 तक सार्वजनिक स्वास्थ्य व्यय का लक्ष्य", "GDP का 2.5%", ["GDP का 1%", "GDP का 5%", "GDP का 8%"], "NHP 2017.", N[25]),
    ("सुश्रुत के अनुसार आयुर्वेद का प्रयोजन", "रोगी का व्याधिपरिमोक्ष और स्वस्थ की रक्षा", ["केवल शल्यकर्म", "केवल रसायन", "केवल विष चिकित्सा"], "व्याध्युपसृष्टानां व्याधिपरिमोक्षः स्वस्थस्य रक्षणं च — सु. सू. १/१४।", N[25]),
]
SETS = [
    ("sw.swasthavritta.set-1", "स्वस्थवृत्त — अभ्यास सेट 1: स्वास्थ्य, दिनचर्या, रात्रिचर्या, ऋतुचर्या, वेग, सद्वृत्त, आहार (इकाई 1–8; AaptaKosha editorial)", SET1),
    ("sw.swasthavritta.set-2", "स्वस्थवृत्त — अभ्यास सेट 2: योग, प्राकृतिक चिकित्सा, जनपदोद्ध्वंस, पर्यावरण, आपदा, व्यावसायिक व विद्यालय स्वास्थ्य, विसंक्रमण, PHC (इकाई 9–17; AaptaKosha editorial)", SET2),
    ("sw.swasthavritta.set-3", "स्वस्थवृत्त — अभ्यास सेट 3: MCH, परिवार कल्याण, जराचिकित्सा, WHO, जीवन सांख्यिकी, प्रशासन, कार्यक्रम, नीति (इकाई 18–25; AaptaKosha editorial)", SET3),
]


def _set_for(n):
    return SETS[0][0] if n <= 8 else SETS[1][0] if n <= 17 else SETS[2][0]


LINKS = {}
for _n in range(1, 26):
    _node = f"y2-sw1-topic-{_n:02d}" if _n <= 10 else f"y2-sw2-topic-{_n:02d}"
    LINKS[_node] = [N[_n], _set_for(_n)]


def main():
    assert sorted(N) == list(range(1, 26)), sorted(N)
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        title = f"Swasthavritta — {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-SW",
               "title": title, "body_md": md, "related": {"assessment": _set_for(spec["n"])}}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-SW"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        assert len(qs) == 10, cid
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-SW", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-SW"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-SW"], "question_count": len(qs), "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title_hi"] = title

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
        if s["subject_id"] == "AyUG-SW":
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


main()
