#!/usr/bin/env python3
"""AyUG-AT (Agada Tantra evam Vidhi Vaidyaka) Paper I study notes 01-12 + 2 MCQ sets.

Follows docs/CONTENT_RULES.md: English explanations, Sanskrit terms in Devanagari with the
meaning in brackets on first use, Hindi अनुवाद for every shloka, 🩺 modern-toxicology boxes
kept separate from the classical text.

Shloka sources — every quoted line is checked against a saved witness before it is written
(verbatim; only spacing and verse numbers dropped):
  * चरक चिकित्सा २३ (विषचिकित्सित) — carakasamhitaonline.com, Sanskrit lines only:
    scripts/fixes/sources/charaka.chikitsa.23.carakasamhitaonline.json
  * सुश्रुत कल्प १–८ — Sanskrit Wikisource rev 75793:
    scripts/fixes/sources/sushruta.kalpa.sa-wikisource.json (Wikisource verse numbering)
  * सुश्रुत सूत्र १ — Sanskrit Wikisource rev 75779: sources/sushruta.sutra.01.sa-wikisource.json
  * चरक सूत्र २६ — Sanskrit Wikisource rev 398649: sources/charaka.sutra.26.sa-wikisource.json
  * चरक सूत्र १ — the samhita file in this repo.
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-at-notes.py
"""
import json, os, random, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:\-–0-9०-९!]", "", t)


_W = {
    "ci23": " ".join(json.load(open(os.path.join(SRC, "charaka.chikitsa.23.carakasamhitaonline.json"), encoding="utf8"))["lines"]),
    "suka": json.load(open(os.path.join(SRC, "sushruta.kalpa.sa-wikisource.json"), encoding="utf8"))["text"],
    "susu": json.load(open(os.path.join(SRC, "sushruta.sutra.01.sa-wikisource.json"), encoding="utf8"))["text"],
    "ca26": " ".join(v["sanskrit"] for v in json.load(open(os.path.join(SRC, "charaka.sutra.26.sa-wikisource.json"), encoding="utf8"))["verses"]),
    "ca1": " ".join(v["sanskrit"] for v in json.load(open(os.path.join(DATA, "samhita", "charaka", "charaka.sutra.01.json"), encoding="utf8"))["verses"]),
}
_W = {k: _norm(v) for k, v in _W.items()}
REFP = {"ci23": "च. चि. २३", "suka": "सु. क.", "susu": "सु. सू. १", "ca26": "च. सू. २६", "ca1": "च. सू. १"}


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    head = f"{REFP[src]}{'/' if src not in ('suka',) else ' '}{ref}".translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern toxicology correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-AT — Agada Tantra evam Vidhi Vaidyaka · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता (carakasamhitaonline.com; this app) and सुश्रुत संहिता (Sanskrit Wikisource, whose verse numbers are used for Sushruta); the Hindi अनुवाद and everything else is AaptaKosha's own writing. For academic study only — any poisoning or bite is an emergency: go to the nearest hospital."""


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
    md = [f"# Agada Tantra, Note {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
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
    return f"note.at.{s['n']:02d}-{s['slug']}", "\n".join(md)


NOTES = []

# ------------------------------------------------------------ 01 paribhasha, utpatti
NOTES.append(dict(
    n=1, slug="agada-tantra-visha-paribhasha-utpatti",
    title="अगद तन्त्र और विष — परिभाषा, निरुक्ति, उत्पत्ति (definition, derivation, origin of poison)",
    unit="Paper I · Unit 1 — Concepts of Agada Tantra (Clinical Toxicology) · 13 marks (unit) · term 1",
    glance="""
अगद तन्त्र (the branch of antidotes / clinical toxicology) is one of the eight अङ्ग (branches) of आयुर्वेद, named दंष्ट्रा in the अष्टाङ्गहृदय list.
सुश्रुत defines it by purpose: recognising the signs of bites (सर्प, कीट, लूता, मूषक) and neutralising the many poison combinations.
विष (poison) gets its name from विषाद (despair): चरक's myth says a terrifying being rose from the churned ocean before अमृत, and the world, seeing it, fell into despair.
Being born of water (अम्बुसम्भव), विष spreads in वर्षा and weakens in शरद् — a seasonal idea used in prognosis.
चरक sums up the subject in one line: विष has 8 वेग, 10 गुण and 24 उपक्रम.""",
    objectives=[
        "Define अगद तन्त्र with सुश्रुत's definition and place it among the अष्टाङ्ग.",
        "Give the निरुक्ति of विष and the चरक account of its उत्पत्ति.",
        "Explain why विष is called अम्बुयोनि and its seasonal behaviour.",
        "Recall चरक's summary formula — अष्टवेग, दशगुण, चतुर्विंशति उपक्रम.",
        "Compare the classical definition with the modern definition of a poison.",
    ],
    terms=[
        ("अगद", "that which removes disease; antidote (अ + गद)", "सु. सू. १/६"),
        ("अगद तन्त्र", "branch of toxicology and antidotes", "सु. सू. १/६"),
        ("दंष्ट्रा", "fang; AH name for अगद तन्त्र", "अ. हृ. सू. १/६"),
        ("विष", "poison", "च. चि. २३/५"),
        ("विषाद", "despair, dejection — root of the name विष", "च. चि. २३/५"),
        ("अम्बुयोनि", "having water as its source", "च. चि. २३/७"),
        ("जङ्गम", "from moving beings (animal)", "च. चि. २३/६"),
        ("स्थावर", "from non-moving sources (plant, mineral)", "च. चि. २३/६"),
        ("उपक्रम", "therapeutic measure", "च. चि. २३/७"),
    ],
    core=f"""
### 4.1 अगद तन्त्र — the branch

{shloka("susu", "६", ["अगदतन्त्रं नाम सर्पकीटलूतामूषकादिदष्टविषव्यञ्जनार्थं विविधविषसंयोगोपशमनार्थं च"], "अगदतन्त्र वह [अङ्ग] है जो सर्प, कीट, लूता [मकड़ी], मूषक आदि के दंश से हुए विष के लक्षण पहचानने और अनेक प्रकार के विष-संयोगों के शमन के लिए है।")}

{box("key", "Two jobs, one definition: **व्यञ्जन** (diagnosis of bites and stings) and **उपशमन** (neutralising poisons, including man-made combinations). Modern clinical toxicology does the same — identify the toxidrome, then decontaminate and treat.")}

### 4.2 विष — origin and name (निरुक्ति)

{shloka("ci23", "४–५", ["अमृतार्थं समुद्रे तु मथ्यमाने सुरासुरैः", "जज्ञे प्रागमृतोत्पत्तेः पुरुषो घोरदर्शनः", "दीप्ततेजाश्चतुर्दंष्ट्रो हरिकेशोऽनलेक्षणः", "जगद्विषण्णं तं दृष्ट्वा तेनासौ विषसञ्ज्ञितः"], "जब देवता और असुर अमृत के लिए समुद्र का मन्थन कर रहे थे, तब अमृत की उत्पत्ति से पहले भयंकर रूप वाला एक पुरुष उत्पन्न हुआ — प्रदीप्त तेज वाला, चार दाढ़ों वाला, पीले-हरे केशों वाला और अग्नि-जैसे नेत्रों वाला। उसे देखकर जगत् विषण्ण [भय और दुःख से भरा] हो गया; इसीलिए वह 'विष' कहलाया।")}

{shloka("ci23", "६", ["जङ्गमस्थावरायां तद्योनौ ब्रह्मा न्ययोजयत्", "तदम्बुसम्भवं तस्माद्द्विविधं पावकोपमम्"], "ब्रह्मा ने उसे जङ्गम और स्थावर — [इन दो] योनियों में स्थापित किया। इसलिए वह जल से उत्पन्न [जल-योनि वाला], दो प्रकार का और अग्नि के समान [तीक्ष्ण] है।")}

### 4.3 The seasonal behaviour of विष

{shloka("ci23", "७–८", ["तद्वर्षास्वम्बुयोनित्वात् सङ्क्लेदं गुडवद्गतम्", "सर्पत्यम्बुधरापाये तदगस्त्यो हिनस्ति च", "प्रयाति मन्दवीर्यत्वं विषं तस्माद्धनात्यये"], "जल-योनि होने से वर्षा में वह गुड़ की भाँति क्लेद [गीलापन] पाकर फैलता है; बादलों के चले जाने पर अगस्त्य [तारा] उसे नष्ट करता है, इसलिए घनात्यय [वर्षा के अन्त] पर विष मन्दवीर्य हो जाता है।")}

{box("clin", "Snakebite incidence in India does peak with the monsoon and the paddy season — partly because snakes are flooded out and farm work brings people into contact with them. The classical seasonal rule matches the epidemiology, though the explanation differs.")}

### 4.4 चरक's summary formula

{shloka("ci23", "७", ["अष्टवेगं दशगुणं चतुर्विंशत्युपक्रमम्"], "[विष] आठ वेगों, दस गुणों और चौबीस उपक्रमों वाला है।", part=True)}

{box("mem", "**८–१०–२४** — चरक's three numbers for विष: 8 वेग (stages), 10 गुण (properties), 24 उपक्रम (treatments). सुश्रुत counts **7** वेग.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> समुद्र-मन्थन → घोर पुरुष (before अमृत) → जगत् **विषण्ण** → name **विष**
> ब्रह्मा places it in two योनि → **स्थावर** (plant/mineral) · **जङ्गम** (animal)
> अम्बुयोनि → spreads in **वर्षा** → weakened in **शरद्** (अगस्त्य उदय)""",
    clinical="""
**Poison (modern):** any substance which, when introduced into or absorbed by a living organism in sufficient dose, harms or kills by its chemical action. Paracelsus' rule — "the dose makes the poison" — is the modern form of चरक's *योगादपि विषं तीक्ष्णमुत्तमं भेषजं भवेत्* (च. सू. १/१२६).
**Toxicology** = study of poisons; **clinical toxicology** = diagnosis and treatment of poisoning; **forensic toxicology** = the medico-legal side, which in this subject is विधि वैद्यक (Paper II).""",
    exam=dict(
        weight="Unit 1 carries about 13 marks in Paper I. विष निरुक्ति + उत्पत्ति is a regular 5-mark short note; अगद तन्त्र definition is a 2-mark question.",
        long=["Define अगद तन्त्र. Describe the उत्पत्ति, निरुक्ति and भेद of विष as per चरक."],
        short=["विष उत्पत्ति (च. चि. २३)", "अगद तन्त्र — definition and scope", "Seasonal behaviour of विष"],
        viva=["What does अगद mean literally?", "Which अङ्ग is called दंष्ट्रा in अ. हृ.?", "Why is विष called अम्बुयोनि?", "In which season does विष become मन्दवीर्य?"],
    ),
    mistakes=[
        "Writing that विष arose *after* अमृत. चरक says प्राग् अमृतोत्पत्तेः — **before** अमृत.",
        "Mixing up the counts: चरक gives **8** वेग, सुश्रुत **7**. Both give 10 गुण, but the lists differ (see Note 2).",
    ],
    q=[
        ("विष नाम का कारण (च. चि. २३)", ["जगत् का विषाद", "विष्णु से उत्पत्ति", "विशेष गुण", "विषम वेग"], 0, "जगद्विषण्णं तं दृष्ट्वा तेनासौ विषसञ्ज्ञितः — च. चि. २३/५"),
        ("अष्टाङ्गहृदय में अगद तन्त्र का नाम", ["दंष्ट्रा", "ग्रह", "ऊर्ध्वाङ्ग", "जरा"], 0, "कायबालग्रहोर्ध्वाङ्गशल्यदंष्ट्राजरावृषान् — अ. हृ. सू. १/६"),
        ("चरक के अनुसार विष के उपक्रम", ["२४", "१०", "८", "१८"], 0, "चतुर्विंशत्युपक्रमम् — च. चि. २३/७"),
    ],
))

# ------------------------------------------------------------ 02 dasha guna
NOTES.append(dict(
    n=2, slug="visha-dasha-guna",
    title="विष के दश गुण (the ten properties of poison)",
    unit="Paper I · Unit 1 — Concepts of Agada Tantra · term 1",
    glance="""
Every विष (poison) has ten गुण (properties); they explain how fast it acts, how widely it spreads and why it is hard to treat.
चरक's list: लघु, रूक्ष, आशु, विशद, व्यवायि, तीक्ष्ण, विकासि, सूक्ष्म, उष्ण, अनिर्देश्यरस.
सुश्रुत's list swaps अनिर्देश्यरस for अपाकि (not digested) — the one-word difference examiners love.
Each गुण has a कर्म: रूक्ष excites वात, उष्ण excites पित्त, सूक्ष्म reaches रक्त, तीक्ष्ण hits मर्म, विकासि takes life.
These ten are the opposite of ओज's ten गुण — which is why विष destroys ओज.""",
    objectives=[
        "List the ten गुण of विष as per चरक and सुश्रुत and name the difference.",
        "Explain the कर्म of each गुण on दोष, धातु and प्राण.",
        "Relate the गुण to the clinical speed and spread of poisoning.",
        "Contrast विष गुण with ओज गुण.",
    ],
    terms=[
        ("लघु", "light — hard to treat (दुरुपक्रम)", "च. चि. २३/२४, २७"),
        ("रूक्ष", "dry — provokes वात", "च. चि. २३/२५"),
        ("आशु", "quick acting", "च. चि. २३/२४"),
        ("विशद", "non-slimy — its spread is not held up", "च. चि. २३/२७"),
        ("व्यवायि", "spreads through the body before digestion", "च. चि. २३/२६"),
        ("तीक्ष्ण", "sharp — damages मर्म", "च. चि. २३/२६"),
        ("विकासि", "loosens joints, depletes ओज — takes life", "च. चि. २३/२६"),
        ("सूक्ष्म", "subtle — enters fine channels, reaches रक्त", "च. चि. २३/२५"),
        ("उष्ण", "hot — provokes पित्त", "च. चि. २३/२५"),
        ("अनिर्देश्यरस", "of undefinable taste — follows कफ / अन्नरस", "च. चि. २३/२४–२५"),
        ("अपाकि", "not digested (सुश्रुत's tenth गुण)", "सु. क. २/२०"),
    ],
    core=f"""
### 4.1 चरक's ten गुण

{shloka("ci23", "२४", ["लघु रूक्षमाशु विशदं व्यवायि तीक्ष्णं विकासि सूक्ष्मं च", "उष्णमनिर्देश्यरसं दशगुणमुक्तं विषं तज्ज्ञैः"], "लघु, रूक्ष, आशु, विशद, व्यवायि, तीक्ष्ण, विकासि, सूक्ष्म, उष्ण और अनिर्देश्य-रस — विशेषज्ञों ने विष को इन दस गुणों वाला कहा है।")}

### 4.2 What each गुण does (चरक)

{shloka("ci23", "२५–२७", ["रौक्ष्याद्वातमशैत्यात्पित्तं सौक्ष्म्यादसृक् प्रकोपयति", "कफमव्यक्तरसत्वादन्नरसांश्चानुवर्तते शीघ्रम्", "शीघ्रं व्यवायिभावादाशु व्याप्नोति केवलं देहम्", "तीक्ष्णत्वान्मर्मघ्नं प्राणघ्नं तद्विकासित्वात्", "दुरुपक्रमं लघुत्वाद्वैशद्यात् स्यादसक्तगतिदोषम्", "दोषस्थानप्रकृतीः प्राप्यान्यतमं ह्युदीरयति"], "रूक्षता से वात को, उष्णता [अशैत्य] से पित्त को, सूक्ष्मता से रक्त को, और अव्यक्त रस होने से कफ को कुपित करता है, और शीघ्र ही अन्न-रस के साथ चलता है। व्यवायी होने से शीघ्र और आशु होने से सम्पूर्ण देह में फैल जाता है; तीक्ष्णता से मर्मों को और विकासिता से प्राणों को नष्ट करता है। लघुता से इसकी चिकित्सा कठिन है, विशदता से इसकी गति कहीं नहीं रुकती; और दोष, स्थान तथा प्रकृति को पाकर यह उनमें से किसी को भी उभार देता है।")}

| गुण | कर्म | Clinical sense |
|---|---|---|
| रूक्ष | वात-प्रकोप | tremor, cramps, pain |
| उष्ण | पित्त-प्रकोप | burning, thirst, bleeding |
| सूक्ष्म | रक्त-प्रकोप, fine channels | early systemic entry |
| अनिर्देश्यरस | कफ-प्रकोप, rides on अन्नरस | spreads with nutrients |
| व्यवायि + आशु | spreads before digestion | rapid absorption |
| तीक्ष्ण | मर्मघ्न | heart, brain, kidney injury |
| विकासि | प्राणघ्न, ओज-क्षय | collapse, death |
| लघु | दुरुपक्रम | hard to catch and remove |
| विशद | असक्तगति | nothing stops its spread |

### 4.3 सुश्रुत's list

{shloka("suka", "२/१९–२०", ["सर्वाणि कुशलैर्ज्ञेयान्येतानि दशभिर्गुणैः", "रूक्षमुष्णं तथा तीक्ष्णं सूक्ष्ममाशुव्यवायि च", "विकाशि विशदं चैव लघ्वपाकि च तत् स्मृतम्"], "कुशल [वैद्यों] को ये सब [विष] दस गुणों वाले जानने चाहिए — रूक्ष, उष्ण, तीक्ष्ण, सूक्ष्म, आशु, व्यवायि, विकाशि, विशद, लघु और अपाकि।", part=True)}

{shloka("suka", "२/२४", ["स्थावरं जङ्गमं यच्च कृत्रिमं चापि यद्विषम्", "सद्यो व्यापादयेत्तत्तु ज्ञेयं दशगुणान्वितम्"], "स्थावर, जङ्गम या कृत्रिम — जो भी विष तुरन्त मार देता है, उसे दस गुणों से युक्त जानना चाहिए।")}

{box("key", "चरक: **अनिर्देश्यरस** · सुश्रुत: **अपाकि**. The other nine are common. सुश्रुत adds that a poison that kills at once has all ten गुण in full — a weak (partial) poison is the seed of दूषीविष (Note 8).")}

{box("mem", "**ल-रू-आ-वि-व्य-ती-वि-सू-उ-अ** — or think *one fast, dry, hot, sharp, thin poison that spreads everywhere and cannot be tasted*.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> रूक्ष → वात · उष्ण → पित्त · अनिर्देश्यरस → कफ · सूक्ष्म → रक्त
> व्यवायि + आशु → whole body · तीक्ष्ण → मर्म · विकासि → प्राण / ओज
> लघु → hard to treat · विशद → spread never stops""",
    clinical="""
The ten गुण read like a description of toxicokinetics and toxicodynamics: **आशु / व्यवायि** = rapid absorption and distribution (e.g. cyanide, aconitine act within minutes); **सूक्ष्म** = small, lipid-soluble molecules crossing membranes; **तीक्ष्ण / मर्मघ्न** = target-organ toxicity (heart, brain, liver, kidney); **विकासि** = loss of physiological reserve leading to shock. This is a teaching comparison, not an equivalence.""",
    exam=dict(
        weight="विष गुण with their कर्म is one of the most frequent 5-mark short notes in Agada Tantra; the चरक–सुश्रुत difference is a favourite MCQ.",
        long=["Enumerate the दश गुण of विष. Explain the कर्म of each with reference to चरक."],
        short=["विष के दश गुण", "विष गुण and ओज गुण — compare"],
        viva=["Which गुण of विष makes it मर्मघ्न?", "Which गुण is in सुश्रुत's list but not चरक's?", "Which गुण provokes कफ?"],
    ),
    mistakes=[
        "Listing अपाकि for चरक. चरक's tenth गुण is **अनिर्देश्यरस**; अपाकि is सुश्रुत's.",
        "Saying उष्ण provokes वात. रूक्ष provokes वात; उष्ण (अशैत्य) provokes पित्त.",
    ],
    q=[
        ("सुश्रुत के विष-गुणों में है, चरक में नहीं", ["अपाकि", "विकासि", "सूक्ष्म", "व्यवायि"], 0, "लघ्वपाकि च तत् स्मृतम् — सु. क. २/२०"),
        ("विष किस गुण से मर्मघ्न है?", ["तीक्ष्ण", "लघु", "विशद", "उष्ण"], 0, "तीक्ष्णत्वान्मर्मघ्नम् — च. चि. २३/२६"),
        ("अव्यक्त रस होने से विष किसे कुपित करता है?", ["कफ", "वात", "पित्त", "रक्त"], 0, "कफमव्यक्तरसत्वात् — च. चि. २३/२५"),
    ],
))

# ------------------------------------------------------------ 03 bheda
NOTES.append(dict(
    n=3, slug="visha-bheda-sthavara-jangama-kritrima",
    title="विष भेद — स्थावर, जङ्गम, कृत्रिम (classification of poisons)",
    unit="Paper I · Unit 1 — Concepts of Agada Tantra · term 1",
    glance="""
चरक gives two योनि (sources) of विष: स्थावर (non-moving — plants and minerals) and जङ्गम (moving — animals).
A third kind, गर (artificial combination), is made by man and acts slowly; सुश्रुत calls this group कृत्रिम.
The two natural kinds behave in opposite ways: जङ्गम विष moves downward and is mostly from fangs, स्थावर (मूलज) विष moves upward.
That opposition is the classical basis of using one to counter the other.
Signs also differ — जङ्गम gives sleep, swelling and diarrhoea; स्थावर gives fever, hiccup, froth and fainting.""",
    objectives=[
        "Classify विष into स्थावर, जङ्गम and कृत्रिम / गर with sources.",
        "Name the animal sources of जङ्गम विष listed by चरक.",
        "Contrast the general signs of स्थावर and जङ्गम विष.",
        "Explain the अधोगामी / ऊर्ध्वगामी idea and its therapeutic use.",
        "Map the classical groups onto a modern classification of poisons.",
    ],
    terms=[
        ("योनि", "source, origin", "च. चि. २३/६"),
        ("स्थावर विष", "poison from immobile sources (plant, mineral)", "च. चि. २३/६, १६"),
        ("मूलज", "root-born — चरक's word for plant poisons", "च. चि. २३/१३, १७"),
        ("जङ्गम विष", "poison from mobile sources (animals)", "च. चि. २३/१०, १५"),
        ("दंष्ट्रोत्थ", "arising from fangs/teeth", "च. चि. २३/१०"),
        ("गर", "artificial, compounded poison", "च. चि. २३/१४"),
        ("कृत्रिम", "man-made poison (सुश्रुत's term)", "सु. क. २/२४"),
        ("अधोभाग", "moving downward", "च. चि. २३/१७"),
        ("ऊर्ध्वभाग", "moving upward", "च. चि. २३/१७"),
    ],
    core=f"""
### 4.1 जङ्गम विष — animal sources

{shloka("ci23", "९–१०", ["सर्पाः कीटोन्दुरा लूता वृश्चिका गृहगोधिकाः", "जलौकामत्स्यमण्डूकाः कणभाः सकृकण्टकाः", "श्वसिंहव्याघ्रगोमायुतरक्षुनकुलादयः", "दंष्ट्रिणो ये विषं तेषां दंष्ट्रोत्थं जङ्गमं मतम्"], "सर्प, कीट, चूहे, मकड़ी, बिच्छू, छिपकली, जोंक, मछली, मेंढक, कणभ और कृकण्टक [गिरगिट] तथा कुत्ता, सिंह, बाघ, सियार, लकड़बग्घा, नेवला आदि दाढ़ वाले — इनका दाढ़ से उत्पन्न विष जङ्गम माना गया है।")}

### 4.2 स्थावर विष — चरक's list of मूलज poisons

{shloka("ci23", "११–१३", ["मुस्तकं पौष्करं क्रौञ्चं वत्सनाभं बलाहकम्", "कर्कटं कालकूटं च करवीरकसञ्ज्ञकम्", "पालकेन्द्रायुधं तैलं मेघकं कुशपुष्पकम्", "रोहिषं पुण्डरीकं च लाङ्गलक्यञ्जनाभकम्", "सङ्कोचं मर्कटं शृङ्गीविषं हालाहलं तथा", "एवमादीनि चान्यानि मूलजानि स्थिराणि च"], "मुस्तक, पौष्कर, क्रौञ्च, वत्सनाभ, बलाहक, कर्कट, कालकूट, करवीरक, पालक, इन्द्रायुध, तैल, मेघक, कुशपुष्पक, रोहिष, पुण्डरीक, लाङ्गलकी, अञ्जनाभ, सङ्कोच, मर्कट, शृङ्गीविष, हालाहल — ये और ऐसे अन्य मूलज [कन्द-मूल से उत्पन्न] स्थावर विष हैं।")}

### 4.3 गर — the man-made kind

{shloka("ci23", "१४", ["गरसंयोगजं चान्यद्गरसञ्ज्ञं गदप्रदम्", "कालान्तरविपाकित्वान्न तदाशु हरत्यसून्"], "और एक अन्य [विष] संयोग से बना 'गर' नामक है, जो रोग देने वाला है; यह समय बीतने पर फल देता है, इसलिए तुरन्त प्राण नहीं हरता।")}

### 4.4 General signs and direction

{shloka("ci23", "१५–१६", ["निद्रां तन्द्रां क्लमं दाहं सपाकं लोमहर्षणम्", "शोफं चैवातिसारं च जनयेज्जङ्गमं विषम्", "स्थावरं तु ज्वरं हिक्कां दन्तहर्षं गलग्रहम्", "फेनवम्यरुचिश्वासमूर्च्छाश्च जनयेद्विषम्"], "जङ्गम विष निद्रा, तन्द्रा, क्लम, पाक-सहित दाह, रोमहर्ष, शोफ और अतिसार उत्पन्न करता है। स्थावर विष ज्वर, हिक्का, दन्तहर्ष, गलग्रह, फेन, वमन, अरुचि, श्वास और मूर्च्छा उत्पन्न करता है।")}

{shloka("ci23", "१७", ["जङ्गमं स्यादधोभागमूर्ध्वभागं तु मूलजम्", "तस्माद्दंष्ट्राविषं मौलं हन्ति मौलं च दंष्ट्रजम्"], "जङ्गम विष अधोगामी और मूलज [स्थावर] विष ऊर्ध्वगामी होता है; इसलिए दंष्ट्रा-विष मूल-विष को और मूल-विष दंष्ट्रा-विष को नष्ट करता है।")}

{box("key", "**प्रतिविष** (one of the 24 उपक्रम) rests on this verse: in desperate cases a स्थावर poison was given for a जङ्गम bite and vice versa. It is taught as a classical principle; it is not a modern treatment.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **विष** → स्थावर (मूलज; ऊर्ध्वग; ज्वर, हिक्का, फेन, मूर्च्छा)
>      → जङ्गम (दंष्ट्रोत्थ; अधोग; निद्रा, शोफ, अतिसार)
>      → गर / कृत्रिम (संयोगज; कालान्तर-विपाकी)""",
    clinical="""
Modern texts classify poisons by **source** (plant, animal, mineral/metal, synthetic — close to स्थावर / जङ्गम / कृत्रिम), by **mode of action** (corrosive, irritant, neurotoxic, cardiotoxic, asphyxiant) and by **route**. चरक's sign-lists fit loosely: plant poisons such as aconite and oleander (वत्सनाभ, करवीर) cause vomiting, arrhythmia and collapse; envenomation causes local swelling, drowsiness and systemic bleeding or paralysis.""",
    exam=dict(
        weight="Classification of विष is asked almost every year (2–5 marks); the स्थावर–जङ्गम contrast and प्रतिविष are frequent viva questions.",
        long=["Classify विष. Differentiate स्थावर and जङ्गम विष with their लक्षण as per चरक."],
        short=["जङ्गम विष के अधिष्ठान", "गर विष", "प्रतिविष सिद्धान्त"],
        viva=["Which विष is ऊर्ध्वगामी?", "Name four मूलज विष from चरक's list.", "Why does गर not kill quickly?"],
    ),
    mistakes=[
        "Writing that स्थावर विष is अधोगामी. चरक: जङ्गम = **अधोभाग**, मूलज (स्थावर) = **ऊर्ध्वभाग**.",
        "Treating गर as a natural poison. गर is **संयोगज** (compounded by man) and acts after a delay.",
    ],
    q=[
        ("चरक के अनुसार ऊर्ध्वगामी विष", ["मूलज (स्थावर)", "दंष्ट्रज", "गर", "कीट"], 0, "ऊर्ध्वभागं तु मूलजम् — च. चि. २३/१७"),
        ("अतिसार और शोफ किस विष के सामान्य लक्षण हैं?", ["जङ्गम", "स्थावर", "दूषी", "धातु"], 0, "च. चि. २३/१५"),
        ("'कालान्तरविपाकी' विष", ["गर", "कालकूट", "वत्सनाभ", "सर्प"], 0, "च. चि. २३/१४"),
    ],
))

# ------------------------------------------------------------ 04 sthavara
NOTES.append(dict(
    n=4, slug="sthavara-visha-dasha-adhishthana",
    title="स्थावर विष — दश अधिष्ठान, ५५ विष, कन्द विष (plant and mineral poisons)",
    unit="Paper I · Unit 9 — Kritrima visha / Sthavara visha · term 2",
    glance="""
सुश्रुत places स्थावर विष (plant and mineral poison) in ten अधिष्ठान (sites): मूल, पत्र, फल, पुष्प, त्वक्, क्षीर, सार, निर्यास, धातु and कन्द.
He counts 55 स्थावर poisons; the 13 कन्द विष (tuber poisons) are the most violent (उग्रवीर्य).
वत्सनाभ (aconite) — four varieties — and कालकूट are the best known; each कन्द विष has a signature sign.
Each site group has its own general sign: मूल विष cause writhing and delirium, क्षीर विष froth and loose stools, धातु विष chest pain and burning palate.
Treatment follows the वेग (Note 5) and the 24 उपक्रम (Note 11).""",
    objectives=[
        "List the दश अधिष्ठान of स्थावर विष (सुश्रुत).",
        "Give the count of स्थावर विष and of कन्द विष.",
        "Recall the signature signs of कालकूट and वत्सनाभ.",
        "Relate वत्सनाभ poisoning to modern aconite toxicity.",
    ],
    terms=[
        ("अधिष्ठान", "seat, site of the poison in the plant/mineral", "सु. क. २/३"),
        ("कन्द विष", "tuber poison — the 13 most potent", "सु. क. २/५, १८"),
        ("वत्सनाभ", "Aconitum species (aconite)", "सु. क. २/६, १२"),
        ("कालकूट", "a potent कन्द विष", "सु. क. २/१२"),
        ("धातु विष", "mineral poison (फेनाश्म, हरिताल)", "सु. क. २/५, १०"),
        ("क्षीर विष", "latex poison (स्नुही etc.)", "सु. क. २/५, १०"),
        ("उग्रवीर्य", "of fierce potency", "सु. क. २/१८"),
    ],
    core=f"""
### 4.1 Two kinds, ten sites

{shloka("suka", "२/३–४", ["स्थाबरं जङ्गमं चैव द्विविधं विषमुच्यते", "दशाधिष्ठानमाद्यं तु द्वितीयं षोडशाश्रयम्", "मूलं पत्रं फलं पुष्पं त्वक् क्षीरं सार एव च", "निर्यासो धातवश्चैव कन्दश्च दशमः स्मृतः"], "विष दो प्रकार का कहा गया है — स्थावर और जङ्गम; पहले के दस अधिष्ठान हैं और दूसरे के सोलह आश्रय। मूल, पत्र, फल, पुष्प, त्वचा, क्षीर, सार, निर्यास, धातु और दसवाँ कन्द कहा गया है।")}

{shloka("suka", "२/५", ["इत्येवं पञ्चपञ्चाशत् स्थावरविषाणि भवन्ति"], "इस प्रकार स्थावर विष पचपन होते हैं।", part=True)}

| अधिष्ठान | Number (सुश्रुत) | General sign (सु. क. २/७–१०) |
|---|---|---|
| मूल | 8 | उद्वेष्टन (writhing), प्रलाप, मोह |
| पत्र | 5 | जृम्भा, अङ्गोद्वेष्टन, श्वास |
| फल | 12 | मुष्कशोफ, दाह, अन्नद्वेष |
| पुष्प | 5 | छर्दि, आध्मान, मोह |
| त्वक्-सार-निर्यास | 7 | मुख-दौर्गन्ध्य, पारुष्य, शिरोरुक्, कफस्राव |
| क्षीर | 3 | फेन, विड्भेद, जिह्वा-गौरव |
| धातु | 2 | हृत्पीडा, मूर्च्छा, तालु-दाह |
| कन्द | 13 | most potent — see below |

### 4.2 The two general-sign verses for latex and mineral poisons

{shloka("suka", "२/१०", ["फेनागमः क्षीरविषैर्विड्भेदो गुरुजिह्वता", "हृत्पीडनं धातुविषैर्मूर्च्छा दाहश्च तालुनि"], "क्षीर-विषों से फेन आना, मल-भेद और जीभ का भारीपन; धातु-विषों से हृदय में पीड़ा, मूर्च्छा और तालु में दाह होता है।")}

### 4.3 कन्द विष — the fierce thirteen

{shloka("suka", "२/१२", ["स्पर्शाज्ञानं कालकूटे वेपथुः स्तम्भ एव च", "ग्रीवास्तम्भो वत्सनाभे पीतविण्मूत्रनेत्रता"], "कालकूट में स्पर्श-ज्ञान का अभाव, कम्पन और स्तम्भ; वत्सनाभ में ग्रीवा-स्तम्भ तथा मल, मूत्र और नेत्रों का पीलापन होता है।")}

{shloka("suka", "२/१८", ["कन्दजान्युग्रवीर्याणि प्रत्युक्तानि त्रयोदश"], "उग्र वीर्य वाले तेरह कन्दज विष कहे गए।", part=True)}

{box("key", "Counts to remember (सुश्रुत): स्थावर विष **55**; कन्द विष **13**; वत्सनाभ **4** varieties, मुस्तक **2**, सर्षप **6** (सु. क. २/६). जङ्गम विष has **16** आश्रय.")}

{box("mem", "**मू-प-फ-पु-त्व-क्षी-सा-नि-धा-क** — *Mother Picks Fruit, Puts The Kheer, Sugar, Nuts, Dates, Kand*. 10 sites; the last (कन्द) is the deadliest.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **स्थावर विष (55)** → मूल 8 · पत्र 5 · फल 12 · पुष्प 5 · त्वक्-सार-निर्यास 7 · क्षीर 3 · धातु 2 · **कन्द 13**
> कन्द: कालकूट (touch lost, tremor) · वत्सनाभ (stiff neck, yellow stools-urine-eyes)""",
    clinical="""
**वत्सनाभ ≈ Aconitum** (Indian aconite, *A. ferox*). Aconitine keeps voltage-gated sodium channels open: early **tingling and numbness of mouth and limbs**, vomiting, hypotension and ventricular arrhythmias; death within hours in large doses. No specific antidote — supportive care, ECG monitoring and anti-arrhythmics. In शोधन-processed form it is still used in रस औषधि, which is why the शोधन step is a toxicology topic. **करवीर (Nerium oleander)** is a cardiac-glycoside poison (digoxin-like). **स्नुही / अर्क latex** are irritant poisons. **हरिताल** is an arsenic sulphide (mineral poison).""",
    exam=dict(
        weight="स्थावर विष with दश अधिष्ठान is a regular 5-mark short note; individual poisons (वत्सनाभ, कुचला, धत्तूर, करवीर) are covered in the modern-toxicology part of the same unit.",
        long=["Describe स्थावर विष as per सुश्रुत — अधिष्ठान, number and general लक्षण. Add a note on वत्सनाभ."],
        short=["दश अधिष्ठान of स्थावर विष", "कन्द विष", "वत्सनाभ विष — classical and modern"],
        viva=["How many स्थावर विष does सुश्रुत count?", "How many कन्द विष?", "Sign of कालकूट poisoning?", "Botanical source of वत्सनाभ?"],
    ),
    mistakes=[
        "Writing 16 अधिष्ठान for स्थावर विष. स्थावर has **10** अधिष्ठान; जङ्गम has **16** आश्रय.",
        "Taking the yellow stool, urine and eyes as a sign of कालकूट. It is **वत्सनाभ**; कालकूट gives loss of touch sensation, tremor and stiffness.",
    ],
    q=[
        ("सुश्रुत के अनुसार स्थावर विष के अधिष्ठान", ["१०", "१६", "५५", "१३"], 0, "दशाधिष्ठानमाद्यम् — सु. क. २/३"),
        ("कन्द विषों की संख्या", ["१३", "८", "१२", "५"], 0, "कन्दजान्युग्रवीर्याणि प्रत्युक्तानि त्रयोदश — सु. क. २/१८"),
        ("ग्रीवास्तम्भ और पीत विण्-मूत्र-नेत्र किस विष में?", ["वत्सनाभ", "कालकूट", "हालाहल", "कर्कट"], 0, "सु. क. २/१२"),
    ],
))

# ------------------------------------------------------------ 05 vega
NOTES.append(dict(
    n=5, slug="visha-vega",
    title="विष वेग — चरक के आठ और सुश्रुत के सात (stages of poisoning)",
    unit="Paper I · Unit 1–2 — Concepts and Visha Chikitsa · term 1",
    glance="""
A वेग (stage) is the step-wise advance of विष through the body's layers; each has its own signs and its own treatment.
चरक counts eight वेग in humans: रस → रक्त → मांस → दोष → senses → हिक्का → स्कन्ध-भङ्ग → मरण.
In animals he counts four (quadrupeds) and three (birds).
सुश्रुत counts seven वेग for स्थावर विष and seven for सर्प विष, each mapped to a धातु.
Knowing the वेग tells the physician both the prognosis and which उपक्रम to use next.""",
    objectives=[
        "Describe चरक's eight विष वेग with the धातु affected and signs.",
        "Describe सुश्रुत's seven वेग of स्थावर विष.",
        "State the वेग counts in animals and birds (चरक).",
        "Link each वेग to its line of treatment.",
    ],
    terms=[
        ("वेग", "stage, wave of spread of poison", "च. चि. २३/७, १८–२३"),
        ("अन्तरवेग", "interval between two वेग", "textbook term"),
        ("दन्तहर्ष", "teeth set on edge", "च. चि. २३/१८"),
        ("प्रसेक", "excess salivation", "च. चि. २३/१८"),
        ("चिमिचिमायन", "tingling, pins-and-needles", "च. चि. २३/१९"),
        ("कोठ", "urticarial wheals", "च. चि. २३/१९"),
        ("स्कन्ध-भङ्ग", "drooping of the shoulders/neck", "च. चि. २३/२१"),
    ],
    core=f"""
### 4.1 चरक's eight वेग

{shloka("ci23", "१८–२१", ["तृण्मोहदन्तहर्षप्रसेकवमथक्लमा भवन्त्याद्ये", "वेगे रसप्रदोषादसृक्प्रदोषाद्द्वितीये तु", "वैवर्ण्यभ्रमवेपथुमूर्च्छाजृम्भाङ्गचिमिचिमातमकाः", "दुष्टपिशितात्तृतीये मण्डलकण्डूश्वयथुकोठाः", "वातादिजाश्चतुर्थे दाहच्छर्द्यङ्गशूलमूर्च्छाद्याः", "नीलादीनां तमसश्च दर्शनं पञ्चमे वेगे"], "पहले वेग में रस के दूषित होने से तृष्णा, मोह, दन्तहर्ष, प्रसेक, वमन और क्लम होते हैं; दूसरे में रक्त के दूषित होने से वैवर्ण्य, भ्रम, वेपथु, मूर्च्छा, जृम्भा, अंगों में चिमचिमाहट और तमक [आँखों के आगे अँधेरा]; तीसरे में दूषित मांस से मण्डल, कण्डू, श्वयथु और कोठ; चौथे में वात आदि [दोषों] से दाह, छर्दि, अंगशूल, मूर्च्छा आदि; पाँचवें वेग में नीले आदि [रंगों] और अन्धकार का दिखना।")}

{shloka("ci23", "२१", ["षष्ठे हिक्का, भङ्गः स्कन्धस्य तु सप्तमेऽष्टमे मरणम्"], "छठे [वेग] में हिक्का, सातवें में स्कन्ध का भङ्ग और आठवें में मृत्यु — [यह मनुष्यों में]।", part=True)}

| वेग | Seat (चरक) | Key signs |
|---|---|---|
| 1 | रस | thirst, confusion, salivation, vomiting |
| 2 | रक्त | discoloration, giddiness, tremor, fainting, tingling |
| 3 | मांस | patches, itching, swelling, wheals |
| 4 | दोष | burning, vomiting, body pain, fainting |
| 5 | (senses) | sees blue/dark — visual disturbance |
| 6 | — | हिक्का |
| 7 | — | स्कन्ध-भङ्ग (neck/shoulder drop) |
| 8 | — | death |

{shloka("ci23", "२१–२२", ["चतुष्पदां स्याच्चतुर्विधः, पक्षिणां त्रिविधः", "सीदत्याद्ये भ्रमति च, चतुष्पदो वेपते, ततः शून्यः", "मन्दाहारो म्रियते श्वासेन हि चतुर्थवेगे तु"], "चौपायों में [वेग] चार प्रकार का और पक्षियों में तीन प्रकार का होता है। पहले वेग में चौपाया शिथिल होता और चक्कर खाता है, [फिर] काँपता है, फिर सुन्न होकर कम खाता है, और चौथे वेग में श्वास से मर जाता है।", part=True)}

### 4.2 सुश्रुत's seven वेग of स्थावर विष

{shloka("suka", "२/३४–३६", ["स्थावरस्योपयुक्तस्य वेगे तु प्रथमे नृणाम्", "श्यावा जिह्वा भवेत्स्तब्धा मूर्च्छा श्वासश्च जायते", "द्वितीये वेपथुः सादो दाहः कण्ठरुजस्तथा", "विषमामाशयप्राप्तं कुरुते हृदि वेदनाम्", "तालुशोषं तृतीये तु शूलं चामाशये भृशम्", "दुर्वर्णे हरिते शूने जायेते चास्य लोचने"], "स्थावर विष के सेवन पर मनुष्यों में पहले वेग में जीभ श्याव और स्तब्ध हो जाती है, मूर्च्छा और श्वास होते हैं; दूसरे में कम्पन, अवसाद, दाह और कण्ठ-पीड़ा होती है, और आमाशय में पहुँचा विष हृदय में वेदना करता है; तीसरे में तालुशोष, आमाशय में तीव्र शूल, और आँखें विवर्ण, हरी और सूजी हो जाती हैं।")}

{shloka("suka", "२/३७–३९", ["पक्वामाशययोस्तोदो हिक्का कासोऽन्त्रकूजनम्", "चतुर्थे जायते वेगे शिरसश्चातिगौरवम्", "कफप्रसेको वैवर्ण्यं पर्वभेदश्च पञ्चमे", "सर्वदोषप्रकोपश्च पक्वाधाने च वेदना", "षष्ठे प्रज्ञाप्रणाशश्च भृशं चाप्यतिसार्यते", "स्कन्धपृष्ठकटीभङ्गः सन्निरोधश्च सप्तमे"], "चौथे वेग में पक्वाशय और आमाशय में तोद, हिक्का, कास, आँतों में गुड़गुड़ाहट और सिर का अत्यधिक भारीपन; पाँचवें में कफ का स्राव, वैवर्ण्य, पर्वों में भेदन-सी पीड़ा, सब दोषों का प्रकोप और पक्वाशय में वेदना; छठे में प्रज्ञा का नाश और तीव्र अतिसार; सातवें में कन्धे, पीठ और कमर का भङ्ग तथा [श्वास का] सन्निरोध होता है।")}

{box("key", "चरक: **8 वेग** (humans), 4 (quadrupeds), 3 (birds). सुश्रुत: **7 वेग** for स्थावर विष and 7 for सर्प विष (सु. क. ४/३९, where each वेग enters one धातु — रक्त, मांस, मेद, कोष्ठ, अस्थि, मज्जा, शुक्र).")}

{box("mem", "चरक's first three वेग climb the धातु ladder: **र-र-मां** (रस, रक्त, मांस). Then दोष, eyes, हिक्का, neck, death.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> चरक: रस → रक्त → मांस → दोष → दृष्टि → हिक्का → स्कन्धभङ्ग → मरण (8)
> सुश्रुत (स्थावर): जिह्वा-स्तम्भ → हृद्वेदना → आमाशय-शूल → शिरोगौरव → सर्वदोष-प्रकोप → प्रज्ञानाश → सन्निरोध (7)""",
    clinical="""
The वेग idea matches the modern **time course of poisoning**: local and gastric signs first, then systemic absorption (vascular, neurological), then organ failure and death. Modern management also staggers by phase — decontamination is useful only early (the first वेग), antidotes and supportive care later. Visual disturbance (5th वेग) and hiccup/neck drop (6th–7th) correspond to CNS involvement and the bulbar/neck-muscle weakness seen in neurotoxic envenomation ("broken neck sign" in krait bite).""",
    exam=dict(
        weight="विष वेग (चरक or सुश्रुत) is asked as a 5- or 10-mark question; the counts are standard MCQs.",
        long=["Describe the विष वेग as per चरक and सुश्रुत and their चिकित्सा."],
        short=["Eight विष वेग (चरक)", "Seven वेग of स्थावर विष", "वेग in animals and birds"],
        viva=["How many वेग in birds per चरक?", "Which धातु is affected in the second वेग?", "In which वेग does हिक्का appear (चरक)?"],
    ),
    mistakes=[
        "Writing 7 वेग for चरक. चरक gives **8** for humans; सुश्रुत gives **7**.",
        "Mixing the animal counts: **चतुष्पद 4**, **पक्षी 3**.",
    ],
    q=[
        ("चरक के अनुसार मनुष्यों में विष वेग", ["८", "७", "४", "३"], 0, "च. चि. २३/१८–२१"),
        ("चरक के अनुसार द्वितीय वेग में कौन दूषित होता है?", ["रक्त", "रस", "मांस", "मेद"], 0, "असृक्प्रदोषाद्द्वितीये — च. चि. २३/१८"),
        ("पक्षियों में विष वेग", ["३", "४", "७", "८"], 0, "पक्षिणां त्रिविधः — च. चि. २३/२१"),
    ],
))

# ------------------------------------------------------------ 06 jangama
NOTES.append(dict(
    n=6, slug="jangama-visha-adhishthana-lakshana",
    title="जङ्गम विष — अधिष्ठान, दंश के प्रकार, सामान्य लक्षण (animal poisons)",
    unit="Paper I · Unit 10 — Jangama Visha · term 2",
    glance="""
जङ्गम विष (animal poison) comes from moving creatures — snakes, insects, spiders, scorpions, rodents, rabid animals.
सुश्रुत gives it 16 आश्रय (sites in the animal): दृष्टि, निःश्वास, दंष्ट्रा, नख, मूत्र, पुरीष, शुक्र, लाला, आर्तव, मुखसंदंश, विशर्धित, तुण्ड, अस्थि, पित्त, शूक and शव.
Its general signs are sleep, drowsiness, burning, swelling and diarrhoea, and it moves downward.
सुश्रुत sorts snake bites into three kinds — सर्पित (real envenomation), रदित (a scratch) and निर्विष (no venom) — which decides whether to treat at all.
Snake bite (सर्प विष) is the most important जङ्गम विष and gets its own note (Note 7).""",
    objectives=[
        "List the sources and 16 आश्रय of जङ्गम विष.",
        "State the general लक्षण and direction of जङ्गम विष.",
        "Explain सर्पित, रदित and निर्विष bites.",
        "Relate to the modern approach of envenomation (venomous vs dry bite).",
    ],
    terms=[
        ("आश्रय", "site in the animal where poison lies", "सु. क. २/३, ३/४"),
        ("दंष्ट्राविष", "fang poison", "च. चि. २३/१०, १७"),
        ("सर्पित", "true bite with venom injected", "सु. क. ४/१४"),
        ("रदित", "tooth scratch, little venom", "सु. क. ४/१४"),
        ("निर्विष", "non-venomous bite", "सु. क. ४/१४"),
        ("सर्पाङ्गाभिहत", "fright from mere contact with a snake", "सु. क. ४/१४"),
        ("लूता", "spider", "च. चि. २३/९"),
        ("वृश्चिक", "scorpion", "च. चि. २३/९"),
    ],
    core=f"""
### 4.1 Sources (चरक) and sites (सुश्रुत)

{shloka("ci23", "९–१०", ["सर्पाः कीटोन्दुरा लूता वृश्चिका गृहगोधिकाः", "जलौकामत्स्यमण्डूकाः कणभाः सकृकण्टकाः", "श्वसिंहव्याघ्रगोमायुतरक्षुनकुलादयः", "दंष्ट्रिणो ये विषं तेषां दंष्ट्रोत्थं जङ्गमं मतम्"], "सर्प, कीट, चूहे, मकड़ी, बिच्छू, छिपकली, जोंक, मछली, मेंढक, कणभ और कृकण्टक तथा कुत्ता, सिंह, बाघ, सियार, लकड़बग्घा, नेवला आदि दाढ़ वाले — इनका दाढ़ से उत्पन्न विष जङ्गम माना गया है।")}

{box("key", "सुश्रुत: स्थावर विष — **10 अधिष्ठान**; जङ्गम विष — **16 आश्रय** (सु. क. २/३). The 16 are listed in सु. क. ३/४: दृष्टि, निःश्वास, दंष्ट्रा, नख, मूत्र, पुरीष, शुक्र, लाला, आर्तव, मुखसंदंश, विशर्धित (fart), तुण्ड (beak), अस्थि, पित्त, शूक (bristle) and शव (corpse).")}

### 4.2 General signs and direction

{shloka("ci23", "१५", ["निद्रां तन्द्रां क्लमं दाहं सपाकं लोमहर्षणम्", "शोफं चैवातिसारं च जनयेज्जङ्गमं विषम्"], "जङ्गम विष निद्रा, तन्द्रा, क्लम, पाक-सहित दाह, रोमहर्ष, शोफ और अतिसार उत्पन्न करता है।")}

### 4.3 Is it really a venomous bite? (सुश्रुत)

{shloka("suka", "४/१३–१४", ["पादाभिमृष्टा दुष्टा वा क्रुद्धा ग्रासार्थिनोऽपि वा", "ते दशन्ति महाक्रोधास्त्रिविधं भीमदर्शनाः", "सर्पितं रदितं चापि तृतीयमथ निर्विषम्", "सर्पाङ्गाभिहतं केचिदिच्छन्ति खलु तद्विदः"], "पैर से दबाए जाने पर, दुष्ट होने पर, क्रोधित होने पर या भोजन की इच्छा से — वे भयंकर दिखने वाले, अत्यन्त क्रोधी [सर्प] तीन प्रकार से डसते हैं: सर्पित, रदित और तीसरा निर्विष; कुछ विद्वान् [चौथा] सर्पाङ्गाभिहत [केवल सर्प के अंग के स्पर्श से हुआ आघात] भी मानते हैं।", part=True)}

| Bite | What happens | Action |
|---|---|---|
| सर्पित | fang marks, venom injected | full treatment |
| रदित | scratch-like marks, little venom | observe, local care |
| निर्विष | no venom | reassure |
| सर्पाङ्गाभिहत | fear from touch only (शङ्काविष) | reassure, सत्त्वावजय |
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> जङ्गम विष → सर्प · कीट · लूता · वृश्चिक · मूषक · अलर्क (rabid dog) · …
> 16 आश्रय: दृष्टि · निःश्वास · दंष्ट्रा · नख · मूत्र · पुरीष · शुक्र · लाला · आर्तव · मुखसंदंश · विशर्धित · तुण्ड · अस्थि · पित्त · शूक · शव
> Bite check: सर्पित → रदित → निर्विष → सर्पाङ्गाभिहत""",
    clinical="""
**Envenomation vs dry bite:** about a fifth or more of bites by venomous snakes inject no venom ("dry bites") — the modern equivalent of निर्विष/रदित. That is why Indian protocols (National Snakebite Management Protocol) give anti-snake venom (ASV) **only on signs of envenomation** (local swelling progressing, bleeding / abnormal 20-minute whole blood clotting test, ptosis or neuroparalysis), not for every bite. **Scorpion sting** (वृश्चिक) in India (red scorpion) causes autonomic storm and myocarditis — prazosin is the key drug. **Rabies** (अलर्क विष) is a viral, not toxic, disease; post-exposure prophylaxis is mandatory.""",
    exam=dict(
        weight="जङ्गम विष अधिष्ठान and सर्पित / रदित / निर्विष are regular 2–5-mark questions; कीट, लूता, वृश्चिक and अलर्क are covered in the same unit.",
        long=["Describe जङ्गम विष — sources, अधिष्ठान, general लक्षण. Add the types of snake bite."],
        short=["Sixteen आश्रय of जङ्गम विष", "सर्पित, रदित, निर्विष दंश", "शङ्काविष / सर्पाङ्गाभिहत"],
        viva=["How many आश्रय does जङ्गम विष have?", "What is a रदित bite?", "Which direction does जङ्गम विष move?"],
    ),
    mistakes=[
        "Treating every bite as envenomation. सुश्रुत's सर्पित / रदित / निर्विष grading — and modern protocol — reserve full treatment for real envenomation.",
        "Giving 10 आश्रय for जङ्गम विष. 10 is for स्थावर; जङ्गम has **16**.",
    ],
    q=[
        ("जङ्गम विष के आश्रय (सुश्रुत)", ["१६", "१०", "५५", "८०"], 0, "द्वितीयं षोडशाश्रयम् — सु. क. २/३"),
        ("सर्प के दाँत की खरोंच मात्र, अल्प विष — दंश का नाम", ["रदित", "सर्पित", "निर्विष", "सर्पाङ्गाभिहत"], 0, "सु. क. ४/१४"),
        ("जङ्गम विष का सामान्य लक्षण", ["अतिसार", "हिक्का", "फेन", "दन्तहर्ष"], 0, "च. चि. २३/१५"),
    ],
))

# ------------------------------------------------------------ 07 sarpa
NOTES.append(dict(
    n=7, slug="sarpa-visha-darvikara-mandali-rajimanta",
    title="सर्प विष — दर्वीकर, मण्डली, राजिमान् (snake venom: the three classes)",
    unit="Paper I · Unit 10 — Jangama Visha · term 2",
    glance="""
सुश्रुत counts 80 snakes in five classes: दर्वीकर 26, मण्डली 22, राजिमान् 10, निर्विष 12, वैकरञ्ज 3 (+7 hybrids).
The three venomous classes provoke one दोष each — दर्वीकर (hooded) वात, मण्डली (ringed) पित्त, राजिमान् (striped) कफ.
Their bites look different: दर्वीकर — small black mark with blocked blood; मण्डली — broad, swollen, yellow-red; राजिमान् — slimy, firm swelling, thick pale blood.
सुश्रुत describes seven वेग for each class, the poison entering one धातु per वेग.
Modern correlation: दर्वीकर ≈ cobra, मण्डली ≈ viper, राजिमान् ≈ krait — a teaching map, not an exact identity.""",
    objectives=[
        "Give सुश्रुत's classification and count of snakes.",
        "Describe दर्वीकर, मण्डली and राजिमान् — appearance, दोष and bite signs (चरक).",
        "State the principle of the seven वेग of सर्प विष.",
        "Correlate with the 'big four' Indian venomous snakes and ASV use.",
    ],
    terms=[
        ("दर्वीकर", "hooded snake (दर्वी = ladle-shaped hood)", "च. चि. २३/१२४–१२५"),
        ("मण्डली", "snake with ring-like patches, no hood", "च. चि. २३/१२५"),
        ("राजिमान्", "snake with lines/stripes and dots", "च. चि. २३/१२५"),
        ("वैकरञ्ज", "hybrid snake", "सु. क. ४/१०"),
        ("फणी", "hooded", "च. चि. २३/१२५"),
        ("कूर्माभ", "tortoise-like (raised) — bite mark of दर्वीकर", "च. चि. २३/१२७"),
        ("सान्द्रासृक्", "thick blood", "च. चि. २३/१२९"),
    ],
    core=f"""
### 4.1 सुश्रुत's count

{shloka("suka", "४/९–१२", ["अशीतिस्त्वेव सर्पाणां भिद्यते पञ्चधा तु सा", "दर्वीकरा मण्डलिनो राजिमन्तस्तथैव च", "निर्विषा वैकरञ्जाश्च त्रिविधास्ते पुनः स्मृताः", "तेषु दर्वीकरा ज्ञेया विंशतिः षट् च पन्नगाः", "द्वाविंशतिर्मण्डलिनो राजिमन्तस्तथा दश", "निर्विषा द्वादश ज्ञेया वैकरञ्जास्त्रयस्तथा"], "सर्प अस्सी हैं, जो पाँच प्रकार से विभक्त होते हैं — दर्वीकर, मण्डली, राजिमान्, निर्विष और वैकरञ्ज; [विषैले] फिर तीन प्रकार के कहे गए हैं। उनमें दर्वीकर छब्बीस, मण्डली बाईस, राजिमान् दस, निर्विष बारह और वैकरञ्ज तीन जानने चाहिए।", part=True)}

### 4.2 The three classes and their दोष (चरक)

{shloka("ci23", "१२४–१२६", ["इह दर्वीकरः सर्पो मण्डली राजिमानिति", "त्रयो यथाक्रमं वातपित्तश्लेष्मप्रकोपणाः", "दर्वीकरः फणी ज्ञेयो मण्डली मण्डलाफणः", "बिन्दुलेखविचित्राङ्गः पन्नगः स्यात्तु राजिमान्", "विशेषाद्रूक्षकटुकमम्लोष्णं स्वादु शीतलम्", "विषं यथाक्रमं तेषां तस्माद्वातादिकोपनम्"], "यहाँ दर्वीकर, मण्डली और राजिमान् — ये तीन सर्प क्रमशः वात, पित्त और कफ को कुपित करते हैं। दर्वीकर फण वाला जानना चाहिए, मण्डली मण्डलों वाला और फण-रहित, और बिन्दुओं तथा रेखाओं से चित्रित अंगों वाला सर्प राजिमान् है। उनका विष क्रमशः विशेष रूप से रूक्ष-कटु, अम्ल-उष्ण और मधुर-शीतल होता है, इसलिए वे वात आदि को कुपित करते हैं।")}

### 4.3 Reading the bite (चरक)

{shloka("ci23", "१२७–१२९", ["दर्वीकरकृतो दंशः सूक्ष्मदंष्ट्रापदोऽसितः", "निरुद्धरक्तः कूर्माभो वातव्याधिकरो मतः", "पृथ्वर्पितः सशोथश्च दंशो मण्डलिना कृतः", "पीताभः पीतरक्तश्च सर्वपित्तविकारकृत्", "कृतो राजिमता दंशः पिच्छिलः स्थिरशोफकृत्", "स्निग्धः पाण्डुश्च सान्द्रासृक् श्लेष्मव्याधिसमीरणः"], "दर्वीकर का दंश सूक्ष्म दाँत-चिह्नों वाला, काला, रुके हुए रक्त वाला, कछुए की पीठ-सा उभरा और वात-व्याधि करने वाला माना गया है। मण्डली का दंश चौड़ा, गहरा गड़ा, शोथ-युक्त, पीली आभा वाला, पीले-लाल [रक्त वाला] और सब पित्त-विकार करने वाला होता है। राजिमान् का दंश पिच्छिल, स्थिर शोथ करने वाला, स्निग्ध, पाण्डु, गाढ़े रक्त वाला और कफ-व्याधि उत्पन्न करने वाला होता है।")}

| | दर्वीकर | मण्डली | राजिमान् |
|---|---|---|---|
| Look | hood (फण) | ring patches, no hood | dots and stripes |
| दोष | वात | पित्त | कफ |
| Venom taste | रूक्ष, कटु | अम्ल, उष्ण | मधुर, शीत |
| Bite | small, black, no bleeding, raised | broad, swollen, yellow-red | slimy, firm swelling, pale, thick blood |

### 4.4 सर्प विष वेग (सुश्रुत)

{shloka("suka", "४/३९", ["तत्र सर्वेषां सर्पाणां विषस्य सप्त वेगा भवन्ति"], "सभी सर्पों के विष के सात वेग होते हैं।", part=True)}

{box("key", "सुश्रुत's prose (सु. क. ४/३९): in each class the poison enters **रक्त → मांस → मेद → कोष्ठ → अस्थि → मज्जा → शुक्र** in the 1st to 7th वेग. Colour of the first वेग differs: दर्वीकर — **कृष्ण** (black), मण्डली — **पीत** (yellow), राजिमान् — **पाण्डु** (pale).")}

{box("mem", "**फण–मण्डल–राजि = वात–पित्त–कफ** — the same order as the दोष list. Black–yellow–pale for the first वेग.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 80 सर्प = दर्वीकर 26 · मण्डली 22 · राजिमान् 10 · निर्विष 12 · वैकरञ्ज 3 (+7)
> दर्वीकर (फण) → वात → black bite · मण्डली (मण्डल) → पित्त → yellow, swollen · राजिमान् (रेखा) → कफ → pale, slimy""",
    clinical="""
India's **big four** venomous snakes: spectacled **cobra** (*Naja naja* — hooded, neurotoxic ± local necrosis) ≈ दर्वीकर; **Russell's viper** (*Daboia russelii* — chain-like patches, haemotoxic: bleeding, swelling, kidney injury) ≈ मण्डली; **common krait** (*Bungarus caeruleus* — white bands, neurotoxic, painless bite, often at night) ≈ राजिमान्; **saw-scaled viper** (*Echis carinatus*) — another viper. **Polyvalent ASV** covers all four. Haemotoxic bites: 20-minute whole blood clotting test (20WBCT) guides ASV; neurotoxic bites: ptosis, then respiratory paralysis — airway support, neostigmine with atropine (cobra). **Do not** cut, suck, apply ice or a tight tourniquet — immobilise and transport.""",
    exam=dict(
        weight="सर्प विष — classification, दोष, दंश लक्षण and वेग — is the single most frequent long question in Paper I (10 marks).",
        long=["Classify सर्प. Describe दर्वीकर, मण्डली and राजिमान् दंश लक्षण, सर्प विष वेग and चिकित्सा."],
        short=["दर्वीकर सर्प दंश लक्षण", "सर्प विष वेग (सुश्रुत)", "Big four venomous snakes of India and ASV"],
        viva=["Which snake provokes पित्त?", "How many दर्वीकर does सुश्रुत count?", "Which dhatu does सर्प विष reach in the 3rd वेग?", "Modern correlate of राजिमान्?"],
    ),
    mistakes=[
        "Writing मण्डली = कफ. Order is दर्वीकर-**वात**, मण्डली-**पित्त**, राजिमान्-**कफ**.",
        "Treating the cobra = दर्वीकर map as an identity. It is a teaching correlation; species identification is clinical.",
        "Recommending incision and suction (classical उत्कर्तन, चूषण) as modern first aid. Current protocol forbids them.",
    ],
    q=[
        ("पित्त को कुपित करने वाला सर्प", ["मण्डली", "दर्वीकर", "राजिमान्", "वैकरञ्ज"], 0, "च. चि. २३/१२४"),
        ("सुश्रुत के अनुसार दर्वीकर सर्पों की संख्या", ["२६", "२२", "१०", "१२"], 0, "विंशतिः षट् च — सु. क. ४/११"),
        ("पिच्छिल, स्थिरशोफ, पाण्डु दंश किसका?", ["राजिमान्", "मण्डली", "दर्वीकर", "निर्विष"], 0, "च. चि. २३/१२९"),
    ],
))

# ------------------------------------------------------------ 08 dushi
NOTES.append(dict(
    n=8, slug="dushi-visha",
    title="दूषी विष (latent, cumulative poison)",
    unit="Paper I · Unit 4 — Garavisha and Dooshivisha · term 1",
    glance="""
दूषी विष (latent poison) is any poison — स्थावर, जङ्गम or कृत्रिम — that stays in the body in a weakened form instead of killing.
It forms when the poison is old, partly neutralised by antidotes, dried by fire, wind or sun, or weak by nature.
Low वीर्य means it does not kill; covered by कफ it lingers for years.
Unfavourable देश, काल, food and day-sleep repeatedly excite it, and it then 'spoils' the धातु — hence the name.
Signs range from altered stools, bad taste and thirst to skin rashes, oedema, ascites, fevers, insanity and कुष्ठ.""",
    objectives=[
        "Define दूषी विष and give its causes (सुश्रुत).",
        "Explain the निरुक्ति of दूषी विष.",
        "List its signs by site and its triggers.",
        "Outline its चिकित्सा and modern correlation.",
    ],
    terms=[
        ("दूषी विष", "latent poison that vitiates धातु", "सु. क. २/२५–३३"),
        ("वीर्याल्पता", "low potency", "सु. क. २/२६"),
        ("कफावृत", "covered by कफ", "सु. क. २/२६"),
        ("वर्षगणानुबन्धि", "persisting for years", "सु. क. २/२६"),
        ("दूष्योदर", "उदर-रोग caused by poison", "सु. क. २/२७"),
        ("दूषीविषारि अगद", "the named antidote for दूषी विष", "सु. क. २/५२"),
    ],
    core=f"""
### 4.1 How दूषी विष forms

{shloka("suka", "२/२५–२६", ["यत् स्थावरं जङ्गममकृत्रिंमं वा देहादशेषं यदनिर्गतं तत्", "जीर्णं विषघ्नौषधिभिर्हतं वा दावाग्निवातातपशोषितं वा", "स्वभावतो वा गुणविप्रहीनं विषं हि दूषीविषतामुपैति", "वीर्याल्पभावान्न निपातयेत्तत् कफावृतं वर्षगणानुबन्धि"], "जो स्थावर, जङ्गम या [अ]कृत्रिम विष शरीर से पूरी तरह नहीं निकला, [अथवा] जो पुराना हो गया, विषघ्न औषधियों से [आंशिक रूप से] नष्ट हुआ, या दावाग्नि, वायु और धूप से सूख गया, अथवा स्वभाव से ही गुणों में हीन है — वह विष दूषीविष बन जाता है। वीर्य कम होने से वह मारता नहीं, [और] कफ से आवृत होकर वर्षों तक बना रहता है।")}

### 4.2 Name and triggers

{shloka("suka", "२/३३", ["दूषितं देशकालान्नदिवास्वप्नैरभीक्ष्णशः", "यस्माद्दूषयते धातून् तस्माद्दूषीविषं स्मृतम्"], "देश, काल, अन्न और दिवास्वप्न से बार-बार दूषित [प्रकुपित] होकर यह धातुओं को दूषित करता है, इसलिए इसे दूषीविष कहा गया है।")}

### 4.3 Signs

{shloka("suka", "२/२७", ["तेनार्दितो भिन्नपुरीषवर्णो विगन्धवैरस्यमुखः पिपासी", "मूर्च्छन् वमन् गद्गदवाग्विषण्णो भवेच्च दुष्योदरलिङ्गजुष्टः"], "उससे पीड़ित व्यक्ति के मल का रंग बदल जाता है, मुख में दुर्गन्ध और विरसता होती है, प्यास लगती है; वह मूर्च्छित होता, वमन करता, गद्गद वाणी बोलता और विषण्ण रहता है, और दूष्योदर के लक्षणों से युक्त होता है।")}

{shloka("ci23", "३१", ["दूषीविषं तु शोणितदुष्ट्यारुःकिटिमकोठलिङ्गं च"], "दूषीविष रक्त-दुष्टि, अरुंषिका, किटिभ और कोठ के लक्षण उत्पन्न करता है।", part=True)}

{box("key", "Site decides the picture (सु. क. २/२८–३२): in आमाशय — कफ-वात रोग; in पक्वाशय — वात-पित्त रोग, hair falls out 'like a bird with clipped wings'; in रस and other धातु — धातु-specific disease; prodrome when excited in cold, windy, cloudy weather — sleep, heaviness, yawning, body ache.")}

### 4.4 Treatment outline

- स्वेदन, then वमन and विरेचन (ऊर्ध्व-अधः शोधन) — सुश्रुत: *सुस्विन्नमूर्ध्वं चाधश्च शोधितम्* (सु. क. २/५०).
- Then the **दूषीविषारि अगद** with honey, daily (सु. क. २/५०–५२).
- चरक: for दूषी विष lodged in रक्त, **सिराव्यध** (venesection) (च. चि. २३/६३).
- Prognosis: easily curable if recent and the patient is strong; याप्य after a year; असाध्य in a weak person who keeps eating unwholesome food (सु. क. २/५५).
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> Weak poison (old · partly neutralised · dried · weak by nature) → **कफावृत** → lies latent for years
> Trigger: देश · काल · अन्न · दिवास्वप्न → धातु-दूषण → skin (कोठ, किटिभ), उदर, ज्वर, उन्माद, कुष्ठ
> चिकित्सा: स्वेद → वमन-विरेचन → दूषीविषारि अगद (+ सिराव्यध if in रक्त)""",
    clinical="""
दूषी विष is best compared with **chronic, cumulative poisoning**: heavy metals such as lead and arsenic stored in bone, hair and tissues are released under stress, illness or pregnancy and cause anaemia, neuropathy, skin pigmentation and keratosis; organochlorine pesticides stored in fat behave similarly. Some authors also compare it with delayed hypersensitivity. The comparison is conceptual — the classical idea covers any weakened poison, not specific chemicals.""",
    exam=dict(
        weight="दूषी विष is a top-frequency 5-mark short note and often a 10-mark question combined with गर विष.",
        long=["Define दूषी विष. Describe its निदान, लक्षण and चिकित्सा."],
        short=["दूषी विष — निरुक्ति and causes", "दूषीविषारि अगद", "दूषी विष and गर विष — differences"],
        viva=["Why does दूषी विष not kill?", "Which दोष covers दूषी विष?", "Name the अगद for दूषी विष."],
    ),
    mistakes=[
        "Calling दूषी विष a separate natural poison. Any स्थावर, जङ्गम or कृत्रिम poison can become दूषी विष when weakened.",
        "Confusing दूषी विष with गर. दूषी = weakened poison lying latent; गर = man-made combination given (often in food).",
    ],
    q=[
        ("दूषी विष किससे आवृत रहता है?", ["कफ", "वात", "पित्त", "रक्त"], 0, "कफावृतं वर्षगणानुबन्धि — सु. क. २/२६"),
        ("दूषी विष के मारक न होने का कारण", ["वीर्य की अल्पता", "उष्णता", "तीक्ष्णता", "व्यवायिता"], 0, "वीर्याल्पभावान्न निपातयेत् — सु. क. २/२६"),
        ("रक्तस्थ दूषी विष में चरकोक्त कर्म", ["सिराव्यध", "नस्य", "अञ्जन", "धूम"], 0, "च. चि. २३/६३"),
    ],
))

# ------------------------------------------------------------ 09 gara
NOTES.append(dict(
    n=9, slug="gara-visha-kritrima",
    title="गर विष और कृत्रिम विष (compounded, man-made poison)",
    unit="Paper I · Unit 4 — Garavisha and Dooshivisha · term 1",
    glance="""
गर विष (compounded poison) is made by mixing substances — often each harmless alone — and given secretly, usually in food or drink.
चरक calls it संयोगज and गदप्रद (disease-giving); because it acts after a delay (कालान्तरविपाकी), it does not kill at once.
सुश्रुत's term is कृत्रिम विष; his chapter on protecting the king's food (अन्नपान रक्षा) is the classical text on detecting poisoned food.
Signs build up slowly — pallor, wasting, poor digestion, fever, abdominal swelling, palpitation, bad dreams.
Treatment: शोधन (especially वमन), then अगद and रसायन to rebuild.""",
    objectives=[
        "Define गर विष with चरक's verse.",
        "Differentiate गर, कृत्रिम and दूषी विष.",
        "List the classical signs and the outline of चिकित्सा.",
        "Connect with modern chronic homicidal poisoning and its medico-legal side.",
    ],
    terms=[
        ("गर", "compounded poison given secretly", "च. चि. २३/१४"),
        ("संयोगज", "formed by combination", "च. चि. २३/१४"),
        ("गदप्रद", "disease-giving", "च. चि. २३/१४"),
        ("कालान्तरविपाकी", "acting after an interval", "च. चि. २३/१४"),
        ("कृत्रिम विष", "man-made poison", "सु. क. २/२४"),
        ("विषान्न", "poisoned food", "सु. क. १"),
    ],
    core=f"""
### 4.1 Definition

{shloka("ci23", "१४", ["गरसंयोगजं चान्यद्गरसञ्ज्ञं गदप्रदम्", "कालान्तरविपाकित्वान्न तदाशु हरत्यसून्"], "और एक अन्य [विष] संयोग से बना 'गर' नामक है, जो रोग देने वाला है; यह समय बीतने पर फल देता है, इसलिए तुरन्त प्राण नहीं हरता।")}

{shloka("suka", "२/२४", ["स्थावरं जङ्गमं यच्च कृत्रिमं चापि यद्विषम्", "सद्यो व्यापादयेत्तत्तु ज्ञेयं दशगुणान्वितम्"], "स्थावर, जङ्गम या कृत्रिम — जो भी विष तुरन्त मार देता है, उसे दस गुणों से युक्त जानना चाहिए।")}

{box("key", "A **कृत्रिम** poison with all ten गुण kills quickly; a weak one (or a गर given in small doses) works slowly. That is why गर is usually chronic and दूषी विष can arise from a कृत्रिम poison too.")}

### 4.2 गर vs दूषी विष

| | गर विष | दूषी विष |
|---|---|---|
| Origin | man-made combination | any poison, weakened |
| How it enters | given (food, drink, contact) | left over after poisoning/bite, or weak poison |
| Onset | after an interval | lies latent for years, flares with triggers |
| Classical source | च. चि. २३/१४; सु. क. १ | सु. क. २/२५–३३ |

### 4.3 Signs and treatment (textbook outline)

- Signs: पाण्डु, कृशता, अग्निमान्द्य, ज्वर, उदर (abdominal swelling), हृद्रव (palpitation), कास-श्वास, दुःस्वप्न, mental dullness — the picture of slow, chronic poisoning.
- सुश्रुत's अन्नपान रक्षा (सु. क. १): the king's kitchen is guarded; poisoned food is tested on fire (flame colour and crackling), by birds and animals that react to it, and by the change in the food's colour, smell and taste.
- Treatment: वमन first (गर usually comes through food), then विरेचन; अगद such as those of सु. क. २ and च. चि. २३; finally रसायन and पथ्य to rebuild धातु and ओज.
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> गर = संयोगज → secretly in food → **कालान्तरविपाकी** → slow wasting, पाण्डु, उदर, ज्वर
> Detect (सु. क. १): fire test · animal/bird test · changed colour-smell-taste
> Treat: वमन → विरेचन → अगद → रसायन""",
    clinical="""
**Chronic homicidal poisoning** is the modern parallel: repeated small doses of arsenic or thallium in food cause slow weight loss, gastrointestinal upset, skin and nail changes and neuropathy that can be mistaken for illness. Toxicological analysis of hair, nails, urine and blood, and the legal duties of the doctor (police intimation, preserving samples — Paper II विधि वैद्यक) are part of the same topic. "Food–drug" or "food–food" toxic combinations (Note 10) are the benign end of the same idea.""",
    exam=dict(
        weight="गर विष appears as a 5-mark short note, often paired with दूषी विष (compare/contrast).",
        long=["Define गर विष. Describe its लक्षण and चिकित्सा. Differentiate it from दूषी विष."],
        short=["गर विष", "विषान्न परीक्षा (अन्नपान रक्षा)", "Chronic homicidal poisoning"],
        viva=["Why does गर not kill at once?", "Which term does सुश्रुत use for man-made poison?", "First शोधन in गर विष?"],
    ),
    mistakes=[
        "Saying गर is a natural poison. चरक: **संयोगज** — a man-made combination.",
        "Using गर and दूषी विष interchangeably — see the table.",
    ],
    q=[
        ("गर विष की विशेषता", ["कालान्तरविपाकी", "आशुकारी", "ऊर्ध्वगामी", "दंष्ट्रोत्थ"], 0, "च. चि. २३/१४"),
        ("गर विष किससे बनता है?", ["संयोग से", "कन्द से", "दंष्ट्रा से", "धातु से"], 0, "गरसंयोगजम् — च. चि. २३/१४"),
        ("सुश्रुत में राजा के अन्न की रक्षा किस अध्याय में?", ["अन्नपानरक्षाकल्प", "स्थावरविषविज्ञानीय", "सर्पदष्टविषविज्ञानीय", "दुन्दुभिस्वनीय"], 0, "सु. क. १"),
    ],
))

# ------------------------------------------------------------ 10 viruddha
NOTES.append(dict(
    n=10, slug="viruddha-ahara",
    title="विरुद्ध आहार (incompatible diet)",
    unit="Paper I · Unit 3 — Vishakta aahara pariksha and Viruddha ahara · term 1",
    glance="""
विरुद्ध आहार (incompatible food) is food that provokes दोष but does not expel them — so it harms like a slow poison.
चरक (सू. २६) lists 18 kinds of विरोध: देश, काल, अग्नि, मात्रा, सात्म्य, दोष, संस्कार, वीर्य, कोष्ठ, अवस्था, क्रम, परिहार, उपचार, पाक, संयोग, हृत्, सम्पत् and विधि.
Classic examples: fish with milk (opposite वीर्य), equal honey and ghee (मात्रा), sour with milk (संयोग).
It can cause anything from skin disease and indigestion to infertility, insanity and death.
Treatment: वमन-विरेचन, शमन with opposite द्रव्य, and avoidance — with gradual withdrawal of a long habit.""",
    objectives=[
        "Define विरुद्ध आहार with चरक's verse.",
        "List and illustrate the 18 types of विरोध.",
        "Name the diseases caused by विरुद्ध आहार.",
        "Correlate with food allergy, food–drug interaction and food poisoning.",
    ],
    terms=[
        ("विरुद्ध", "opposed, incompatible", "च. सू. २६/८१–१०३"),
        ("वीर्य विरुद्ध", "opposite potency together", "च. सू. २६/८२, ९३"),
        ("मात्रा विरुद्ध", "wrong proportion", "च. सू. २६/९०"),
        ("संयोग विरुद्ध", "wrong combination", "च. सू. २६/९९"),
        ("संस्कार विरुद्ध", "made toxic by processing", "च. सू. २६/९२"),
        ("आमविष", "toxic undigested material", "च. सू. २६/१०२"),
        ("अभिष्यन्दि", "channel-blocking", "च. सू. २६/८२"),
    ],
    core=f"""
### 4.1 Definition

{shloka("ca26", "८५", ["यत् किंचिद् दोषमास्राव्य न निर्हरति कायतः । आहारजातं तत् सर्वमहितायोपपद्यते"], "जो कोई भी आहार दोषों को उत्क्लिष्ट करके [उभारकर] शरीर से बाहर नहीं निकालता, वह सब अहित [का कारण] होता है।")}

### 4.2 The eighteen kinds

{shloka("ca26", "८६–८७", ["यच्चापि देशकालाग्निमात्रासात्म्यानिलादिभिः । संस्कारतो वीर्यतश्च कोष्ठावस्थाक्रमैरपि", "परिहारोपचाराभ्यां पाकात् संयोगतोऽपि च । विरुद्धं तच्च न हितं हृत्सम्पद्विधिभिश्च यत्"], "और जो देश, काल, अग्नि, मात्रा, सात्म्य, वात आदि [दोष], संस्कार, वीर्य, कोष्ठ, अवस्था, क्रम, परिहार, उपचार, पाक, संयोग, हृत्, सम्पत् और विधि से विरुद्ध हो — वह भी हितकर नहीं।")}

| Type | Example (च. सू. २६/८८–१०१) |
|---|---|
| देश | रूक्ष-तीक्ष्ण in धन्व (dry land); स्निग्ध-शीत in आनूप |
| काल | शीत-रूक्ष in winter; कटु-उष्ण in summer |
| अग्नि | food not suited to the person's अग्नि |
| मात्रा | मधु and सर्पि in **equal** quantity |
| सात्म्य | sweet-cold to one habituated to pungent-hot |
| दोष | food of the same गुण as the aggravated दोष |
| संस्कार | मयूर मांस roasted on an एरण्ड skewer |
| वीर्य | शीत with उष्ण वीर्य द्रव्य together |
| कोष्ठ | mild purgative in क्रूर कोष्ठ, heavy one in मृदु कोष्ठ |
| अवस्था | वात-provoking food after exertion; कफ food to the sleepy |
| क्रम | eating before passing stool/urine, or without hunger |
| परिहार | hot things after वराह (pork) etc., against the rule |
| उपचार | cold drinks after taking ghee etc. |
| पाक | cooked on bad fuel, under- or over-cooked |
| संयोग | sour with milk |
| हृत् | food one dislikes |
| सम्पत् | unripe, over-ripe or spoiled food |
| विधि | eating in the open, against rules of eating |

{shloka("ca26", "९०", ["मधुसर्पिः समधृतं मात्रया तद्विरुध्यते"], "मधु और घृत समान मात्रा में लिए जाएँ तो वह मात्रा से विरुद्ध है।", part=True)}

{shloka("ca26", "९९", ["संयोगतो विरुद्धं तद्यथाम्लं पयसा सह"], "संयोग से विरुद्ध — जैसे दूध के साथ अम्ल।", part=True)}

{shloka("ca26", "८२", ["न मत्स्यान् पयसा सहाभ्यवहरेत् उभयं ह्य् एतन्मधुरं मधुरविपाकं महाभिष्यन्दि शीतोष्णत्वाद्विरुद्धवीर्यं"], "मछली को दूध के साथ न खाए; दोनों मधुर, मधुर-विपाक और महाभिष्यन्दी हैं, [पर एक] शीत और [दूसरा] उष्ण होने से [ये] विरुद्ध-वीर्य हैं।", part=True)}

### 4.3 What it causes

{shloka("ca26", "१०२–१०३", ["षाण्ढ्यान्ध्यवीसर्पदकोदराणां विस्फोटकोन्मादभगंदराणाम् । मूर्छामदाध्मानगलग्रहाणां पाण्ड्वामयस्यामविषस्य चैव", "किलासकुष्ठग्रहणीगदानां शोथाम्लपित्तज्वरपीनसानाम् । संतानदोषस्य तथैव मृत्योर् विरुद्धमन्नं प्रवदन्ति हेतुम्"], "नपुंसकता, अन्धता, विसर्प, जलोदर, विस्फोटक, उन्माद, भगन्दर, मूर्च्छा, मद, आध्मान, गलग्रह, पाण्डु, आमविष, किलास, कुष्ठ, ग्रहणी, शोथ, अम्लपित्त, ज्वर, पीनस, सन्तान-दोष और मृत्यु का भी कारण विरुद्ध अन्न बताया गया है।")}

{box("key", "चिकित्सा (च. सू. २६/१०४–१०६, summary): वमन, विरेचन, or शमन with opposite द्रव्य, and prior पथ्य; विरुद्ध food does **less** harm to those who exercise, have strong अग्नि, are young, have स्नेह-built bodies, or are habituated (सात्म्य) to it, or take it in small quantity.")}

{box("mem", "**DKAM-SA-SVK-AK-PUP-SHSV** is too long — group them: **place-time-person** (देश, काल, अग्नि, सात्म्य, दोष, कोष्ठ, अवस्था), **food itself** (मात्रा, संस्कार, वीर्य, पाक, संयोग, सम्पत्), **eating behaviour** (क्रम, परिहार, उपचार, हृत्, विधि).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> 18 विरोध → three groups: **person & setting** · **the food** · **the way it is eaten**
> Classic trio: मत्स्य + पय (वीर्य) · मधु = घृत (मात्रा) · अम्ल + पय (संयोग)""",
    clinical="""
Modern parallels (illustrative): **food allergy and intolerance** (urticaria, eczema — cf. कुष्ठ, विस्फोटक); **food–drug interactions** (grapefruit juice inhibiting CYP3A4 and raising drug levels; tyramine-rich food with MAO inhibitors causing hypertensive crisis; milk/calcium reducing tetracycline absorption); **food poisoning** from spoiled or under-cooked food (सम्पत्, पाक विरुद्ध); **toxic cooking practices** such as reheating oils repeatedly. Heated honey (उष्ण मधु) is classically condemned; heating honey produces hydroxymethylfurfural, though its clinical significance is debated.""",
    exam=dict(
        weight="विरुद्ध आहार — definition, 18 types with examples — is a near-certain 5- or 10-mark question in Paper I and also in Swasthavritta.",
        long=["Define विरुद्ध आहार. Describe its types with examples, the diseases it causes and its चिकित्सा."],
        short=["Eighteen types of विरुद्ध आहार", "संयोग and वीर्य विरुद्ध with examples", "Food–drug interactions"],
        viva=["Why is fish with milk विरुद्ध?", "Example of मात्रा विरुद्ध?", "Who is less harmed by विरुद्ध आहार?"],
    ),
    mistakes=[
        "Saying honey and ghee are always incompatible. चरक condemns them in **equal** quantity (समधृत) — that is मात्रा विरुद्ध.",
        "Writing 'fish with milk' as संयोग विरुद्ध only. चरक's reason is **वीर्य** (शीत-उष्ण) plus अभिष्यन्दि.",
    ],
    q=[
        ("समान मात्रा में मधु और घृत", ["मात्रा विरुद्ध", "वीर्य विरुद्ध", "संस्कार विरुद्ध", "काल विरुद्ध"], 0, "च. सू. २६/९०"),
        ("चरक के अनुसार विरुद्ध आहार के प्रकार", ["१८", "१२", "८", "२४"], 0, "च. सू. २६/८६–८७"),
        ("एरण्ड की सींक पर भुना मयूर-मांस", ["संस्कार विरुद्ध", "देश विरुद्ध", "क्रम विरुद्ध", "हृद् विरुद्ध"], 0, "च. सू. २६/९२–९३"),
    ],
))

# ------------------------------------------------------------ 11 upakrama
NOTES.append(dict(
    n=11, slug="chaturvimshati-upakrama",
    title="चतुर्विंशति उपक्रम (the 24 measures of poison management)",
    unit="Paper I · Unit 2 — Visha Chikitsa (Management of Poisoning) · term 1",
    glance="""
चरक gives 24 उपक्रम (therapeutic measures) for poisoning — the classical protocol of Agada Tantra.
They run from first aid at the bite (अरिष्ट, उत्कर्तन, निष्पीडन, चूषण, अग्नि) through elimination (रक्तमोक्षण, वमन, विरेचन) to antidotes and resuscitation (प्रतिविष, संज्ञासंस्थापन, मृतसञ्जीवन).
Each has a stated reason: cutting the bite is like cutting a tree's root; a band is like a dam for water.
The first priority is हृदयावरण — protecting the heart.
Several classical first-aid steps (incision, suction, tight bands, cautery) are now discouraged for snakebite — know both.""",
    objectives=[
        "List the 24 उपक्रम in चरक's order.",
        "Give the rationale of अरिष्ट, उत्कर्तन, चूषण, दाह and रक्तमोक्षण.",
        "Explain हृदयावरण and name its द्रव्य.",
        "Compare the classical measures with current first-aid guidelines.",
    ],
    terms=[
        ("अरिष्टा / वेणिका", "constricting band above the bite", "च. चि. २३/३८, ४४"),
        ("उत्कर्तन", "excising the bite site", "च. चि. २३/३५, ३८"),
        ("निष्पीडन", "squeezing out", "च. चि. २३/३८"),
        ("चूषण", "sucking out", "च. चि. २३/३९, ४४"),
        ("उपधान", "application on the scalp (काकपद)", "च. चि. २३/६६–६७"),
        ("हृदयावरण", "covering/protecting the heart", "च. चि. २३/४६"),
        ("प्रतिविष", "counter-poison", "च. चि. २३/१७, ३६"),
        ("संज्ञासंस्थापन", "restoring consciousness", "च. चि. २३/३६, ४९"),
        ("मृतसञ्जीवन", "reviving the apparently dead", "च. चि. २३/३७, ६०"),
    ],
    core=f"""
### 4.1 The list

{shloka("ci23", "३५–३७", ["मन्त्रारिष्टोत्कर्तननिष्पीडनचूषणाग्निपरिषेकाः", "अवगाहरक्तमोक्षणवमनविरेकोपधानानि", "हृदयावरणाञ्जननस्यधूमलेहौषधप्रशमनानि", "प्रतिसारणं प्रतिविषं सञ्ज्ञासंस्थानपनं लेपः", "मृतसञ्जीवनमेव च विंशतिरेते चतुर्भिरधिकाः", "स्युरुपक्रमा यथा ये यत्र योज्याः शृणु तथा तान्"], "मन्त्र, अरिष्ट [बन्धन], उत्कर्तन, निष्पीडन, चूषण, अग्नि [दाह], परिषेक, अवगाह, रक्तमोक्षण, वमन, विरेचन, उपधान, हृदयावरण, अञ्जन, नस्य, धूम, लेह, औषध, प्रशमन, प्रतिसारण, प्रतिविष, संज्ञा-संस्थापन, लेप और मृतसञ्जीवन — ये बीस और चार अधिक [चौबीस] उपक्रम हैं; जो जहाँ प्रयोग करने योग्य हैं, उन्हें वैसे सुनो।")}

### 4.2 First aid at the bite and why

{shloka("ci23", "३८", ["दंशात्तु विषं दष्टस्याविसृतं वेणिकां भिषग्बद्ध्वा", "निष्पीडयेद्भृशं दंशमुद्धरेन्मर्मवर्जं वा"], "जब विष दंश-स्थान से फैला न हो, तब वैद्य वेणिका [पट्टी] बाँधकर दंश को जोर से दबाए, अथवा मर्म को छोड़कर [दंश-स्थान को] उखाड़ दे।")}

{shloka("ci23", "४४", ["तरुरिव मूलच्छेदाद्दंशच्छेदान्न वृद्धिमेति विषम्", "आचूषणमानयनं जलस्य सेतुर्यथा तथाऽरिष्टाः"], "जैसे जड़ काटने से वृक्ष नहीं बढ़ता, वैसे ही दंश-स्थान काटने से विष नहीं बढ़ता; चूषण [विष को बाहर] लाना है, और अरिष्टा [बन्धन] जल के लिए सेतु [बाँध] के समान है।")}

{shloka("ci23", "४५", ["त्वङ्मांसगतं दाहो दहति विषं स्रावणं हरति रक्तात्", "पीतं वमनैः सद्यो हरेद्विरेकैर्द्वितीये तु"], "त्वचा और मांस में स्थित विष को दाह जला देता है, रक्त से [विष को] स्रावण निकालता है; पिए हुए विष को तुरन्त वमन से और दूसरी [अवस्था] में विरेचन से निकाले।")}

### 4.3 Protect the heart first

{shloka("ci23", "४६", ["आदौ हृदयं रक्ष्यं तस्यावरणं पिबेद्यथालाभम्", "मधुसर्पिर्मज्जपयोगैरिकमथ गोमयरसं वा"], "सबसे पहले हृदय की रक्षा करनी चाहिए; उसके आवरण के लिए जो मिल जाए वह पिए — मधु, घृत, मज्जा, दूध, गैरिक अथवा गोबर का रस।")}

| Group | उपक्रम |
|---|---|
| Local, at the bite | मन्त्र, अरिष्ट, उत्कर्तन, निष्पीडन, चूषण, अग्नि, परिषेक, अवगाह, प्रतिसारण, लेप |
| Elimination | रक्तमोक्षण, वमन, विरेचन, नस्य, अञ्जन, धूम |
| Systemic | हृदयावरण, लेह, औषध, प्रशमन, प्रतिविष, उपधान |
| Revival | संज्ञासंस्थापन, मृतसञ्जीवन |

{box("mem", "Think of the patient's journey: **at the bite** (band, cut, squeeze, suck, burn, wash) → **out of the blood and gut** (bleed, vomit, purge) → **protect and neutralise** (heart cover, antidote, counter-poison) → **bring back** (consciousness, revival).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> दंश-स्थान → अरिष्ट (dam) · उत्कर्तन (cut the root) · निष्पीडन · चूषण · दाह (त्वक्-मांस)
> रक्त → रक्तमोक्षण · आमाशय → वमन · पक्वाशय → विरेचन
> हृदयावरण first · अगद/प्रतिविष · संज्ञासंस्थापन · मृतसञ्जीवन""",
    clinical="""
**Current snakebite first aid (WHO; India's National Snakebite Management Protocol):** reassure, **immobilise** the limb like a fracture, remove rings and tight items, and transport quickly to a hospital with ASV. **Avoid** incision (उत्कर्तन), suction (चूषण), cautery (अग्नि), ice and **tight arterial tourniquets** (अरिष्ट) — they add tissue damage, infection and ischaemia without removing venom. Classical measures that hold up: early **elimination** for ingested poison (only within a short window and when the airway is safe), **supportive care of heart and circulation** (हृदयावरण ≈ cardioprotection, fluids), **antidotes** (अगद ≈ specific antidotes such as atropine–oximes for organophosphates, naloxone for opioids, ASV for envenomation) and **resuscitation** (संज्ञासंस्थापन, मृतसञ्जीवन ≈ ABC, ventilation).""",
    exam=dict(
        weight="चतुर्विंशति उपक्रम is asked every year — the full list (5 marks) or a long question with explanation (10 marks).",
        long=["Enumerate the चतुर्विंशति उपक्रम of विष चिकित्सा and explain any eight with their rationale."],
        short=["अरिष्टा बन्धन", "हृदयावरण", "प्रतिविष", "Classical vs modern snakebite first aid"],
        viva=["Which measure is compared to a dam?", "What is given first in poisoning — and why?", "Name four हृदयावरण द्रव्य."],
    ),
    mistakes=[
        "Counting 20 उपक्रम. The verse says **विंशतिः … चतुर्भिरधिकाः** — 24.",
        "Recommending incision, suction or a tight tourniquet as first aid today. Know them as classical; current protocol says **immobilise and transport**.",
    ],
    q=[
        ("'सेतुर्यथा' — जल के बाँध से किसकी उपमा?", ["अरिष्टा", "चूषण", "उत्कर्तन", "दाह"], 0, "च. चि. २३/४४"),
        ("विष चिकित्सा में सबसे पहले किसकी रक्षा?", ["हृदय", "नेत्र", "शिर", "वृक्क"], 0, "आदौ हृदयं रक्ष्यम् — च. चि. २३/४६"),
        ("दंश-स्थान को काटने की उपमा", ["वृक्ष की जड़ काटना", "बाँध बनाना", "अग्नि बुझाना", "जल निकालना"], 0, "तरुरिव मूलच्छेदात् — च. चि. २३/४४"),
    ],
))

# ------------------------------------------------------------ 12 chikitsa siddhanta
NOTES.append(dict(
    n=12, slug="visha-chikitsa-siddhanta",
    title="विष चिकित्सा के सिद्धान्त (principles of managing poisoning)",
    unit="Paper I · Unit 2 — Visha Chikitsa (Management of Poisoning) · term 1",
    glance="""
चरक's core principle: find the दोष in whose स्थान (seat) the poison sits, and win that स्थान first.
वात-स्थान — स्वेद and दधि with तगर-कुष्ठ; पित्त-स्थान — घृत, मधु, दूध, cold bathing and sprinkling; कफ-स्थान — क्षार अगद, स्वेद, सिराव्यध; रक्त (दूषी विष) — सिराकर्म.
Treatment follows the वेग: early वेग need removal (वमन, local measures), later वेग need अगद, नस्य, अञ्जन and revival.
चरक's opening philosophy (सू. १/१२६) applies: a poison, rightly used, can be medicine — and a medicine, wrongly used, poison.
Modern management follows the same arc — stabilise, decontaminate, antidote, eliminate, support.""",
    objectives=[
        "State चरक's स्थान-based principle of विष चिकित्सा.",
        "Give the दोष-स्थान-wise measures (च. चि. २३/६१–६४).",
        "Outline वेग-wise treatment.",
        "Map the classical principles onto the modern sequence of poison management.",
    ],
    terms=[
        ("स्थान", "seat (of the दोष the poison occupies)", "च. चि. २३/६१, ६४"),
        ("अगद", "antidote formulation", "च. चि. २३/४८, ६३"),
        ("क्षारागद", "alkaline antidote", "च. चि. २३/४८, ६३"),
        ("सिराकर्म", "venesection", "च. चि. २३/६३"),
        ("अवमार्जन", "wiping/cleansing (ritual)", "च. चि. २३/६१"),
        ("युक्ति", "rational planning", "च. सू. १/१२६–१२७"),
    ],
    core=f"""
### 4.1 The guiding philosophy

{shloka("ca1", "१२६", ["योगादपि विषं तीक्ष्णमुत्तमं भेषजं भवेत्", "भेषजं चापि दुर्युक्तं तीक्ष्णं संपद्यते विषम्"], "उचित योग [प्रयोग] से तीक्ष्ण विष भी उत्तम भेषज बन जाता है; और गलत ढंग से प्रयुक्त भेषज भी तीक्ष्ण विष बन जाता है।")}

### 4.2 Win the स्थान first

{shloka("ci23", "६१–६४", ["मन्त्रैर्धमनीबन्धोऽवमार्जनं कार्यमात्मरक्षा च", "दोषस्य विषं यस्य स्थाने स्यात्तं जयेत्पूर्वम्", "वातस्थाने स्वेदो दध्ना नतकुष्ठकल्कपानं च", "घृतमधुपयोऽम्बुपानावगाहसेकाश्च पित्तस्थे", "क्षारागदः कफस्थानगते स्वेदस्तथा सिराव्यधनम्", "दूषीविषेऽथ रक्तस्थिते सिराकर्म पञ्चविधम्", "भेषजमेवं कल्प्यं भिषग्विदाऽऽलक्ष्य सर्वदा सर्वम्", "स्थानं जयेद्धि पूर्वं स्थानस्थस्याविरुद्धं च"], "मन्त्रों के साथ धमनी-बन्ध, अवमार्जन और [वैद्य की] आत्म-रक्षा करनी चाहिए। विष जिस दोष के स्थान में हो, उसे पहले जीते। वात-स्थान में स्वेद और दही के साथ नत [तगर] तथा कुष्ठ के कल्क का पान; पित्त-स्थान में घृत, मधु, दूध और जल का पान, अवगाह और सेक; कफ-स्थान में क्षार-अगद, स्वेद और सिराव्यध; रक्त में स्थित दूषीविष में पाँच प्रकार का सिराकर्म। विद्वान् वैद्य सदा सब [लक्षण] देखकर इस प्रकार औषध की कल्पना करे — पहले स्थान को जीते, और स्थान में स्थित [दोष] के अविरुद्ध [चिकित्सा] करे।")}

| Seat | Measures (चरक) |
|---|---|
| वात-स्थान | स्वेद; दधि + तगर-कुष्ठ कल्क |
| पित्त-स्थान | घृत, मधु, दूध, जल पान; अवगाह; सेक |
| कफ-स्थान | क्षारागद; स्वेद; सिराव्यध |
| रक्त (दूषी विष) | पञ्चविध सिराकर्म |

### 4.3 Stage-wise (वेग-wise) treatment — चरक, outline

{shloka("ci23", "४८–४९", ["क्षारागदस्तृतीये शोफहरैर्लेखनं समध्वम्बु", "गोमयरसश्चतुर्थे वेगे सकपित्थमधुसर्पिः", "काकाण्डशिरीषाभ्यां स्वरसेनाश्च्योतनाञ्जने नस्यम्", "स्यात्पञ्चमेऽथ षष्ठे सञ्ज्ञायाः स्थापनं कार्यम्"], "तीसरे वेग में क्षार-अगद, शोफहर [द्रव्यों] से लेखन और मधु-युक्त जल; चौथे वेग में कपित्थ, मधु और घृत के साथ गोबर का रस; पाँचवें में काकाण्ड और शिरीष के स्वरस से आश्च्योतन, अञ्जन और नस्य; और छठे में संज्ञा-स्थापन करना चाहिए।")}

{box("key", "Order of thinking: **1** हृदय की रक्षा → **2** remove what you can (local measures, वमन/विरेचन, रक्तमोक्षण) → **3** win the दोष-स्थान → **4** treat by वेग → **5** revive and rebuild (रसायन, पथ्य).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> हृदयावरण → शोधन (स्थानीय · वमन · विरेचन · रक्तमोक्षण) → **स्थान-जय** (वात / पित्त / कफ / रक्त) → वेग-anusar अगद → संज्ञासंस्थापन → रसायन""",
    clinical="""
**Modern sequence of poison management:** (1) **Resuscitation and stabilisation** — airway, breathing, circulation, glucose, seizures (cf. हृदयावरण, संज्ञासंस्थापन). (2) **Decontamination** — skin and eye washing, activated charcoal within about an hour for suitable poisons; gastric lavage only in selected cases; induced vomiting is no longer recommended (cf. परिषेक, वमन). (3) **Antidotes** — atropine and pralidoxime (organophosphates), naloxone (opioids), N-acetylcysteine (paracetamol), ASV (envenomation), chelators (heavy metals) (cf. अगद, प्रतिविष). (4) **Enhanced elimination** — urinary alkalinisation, haemodialysis (cf. विरेचन, रक्तमोक्षण). (5) **Supportive care and monitoring**, then rehabilitation (cf. रसायन). Also: medico-legal duties — inform police in suspected homicidal or suicidal poisoning, preserve samples.""",
    exam=dict(
        weight="विष चिकित्सा सिद्धान्त is asked as a 10-mark question (often with the 24 उपक्रम) and as 5-mark notes on वेगानुसार चिकित्सा.",
        long=["Describe the general principles of विष चिकित्सा as per चरक. Compare with the modern management of a poisoned patient."],
        short=["दोष-स्थान-अनुसार विष चिकित्सा", "वेगानुसार चिकित्सा", "Antidotes in modern toxicology"],
        viva=["What does चरक treat first — the poison or the दोष-स्थान?", "Measure for विष in कफ-स्थान?", "Antidote for organophosphate poisoning?"],
    ),
    mistakes=[
        "Treating every poisoning the same. चरक: identify the **दोष-स्थान** and the **वेग** first.",
        "Inducing vomiting in a drowsy patient or after corrosive or kerosene poisoning — modern practice forbids it (aspiration, re-injury). Classical वमन needs a conscious patient and the right poison.",
    ],
    q=[
        ("कफ-स्थान में विष होने पर", ["क्षारागद, स्वेद, सिराव्यध", "घृत-मधु-पय पान", "दधि के साथ नत-कुष्ठ", "केवल अञ्जन"], 0, "च. चि. २३/६३"),
        ("चरक का सिद्धान्त — पहले किसे जीतें?", ["स्थान", "वेग", "गुण", "प्रभाव"], 0, "स्थानं जयेद्धि पूर्वम् — च. चि. २३/६४"),
        ("ऑर्गेनोफॉस्फेट विषाक्तता का प्रतिविष", ["एट्रोपिन + प्रालिडॉक्सिम", "नालॉक्सोन", "एन-एसिटाइलसिस्टीन", "विटामिन K"], 0, "आधुनिक विष-विज्ञान"),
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


N = {s["n"]: f"note.at.{s['n']:02d}-{s['slug']}" for s in NOTES}
SET1 = [
    ("चरक के अनुसार 'विष' नाम का कारण", "जगत् का विषण्ण होना", ["विष्णु से उत्पत्ति", "विषम गुण", "विशेष वेग"], "जगद्विषण्णं तं दृष्ट्वा तेनासौ विषसञ्ज्ञितः — च. चि. २३/५।", N[1]),
    ("विष किस ऋतु के अन्त में मन्दवीर्य हो जाता है?", "वर्षा (घनात्यय)", ["वसन्त", "ग्रीष्म", "हेमन्त"], "प्रयाति मन्दवीर्यत्वं विषं तस्माद्धनात्यये — च. चि. २३/८।", N[1]),
    ("चरक के विष-गुणों में है, सुश्रुत के में नहीं", "अनिर्देश्यरस", ["अपाकि", "आशु", "विकासि"], "च. चि. २३/२४; सु. क. २/१९–२०।", N[2]),
    ("विष किस गुण से प्राणघ्न है?", "विकासि", ["लघु", "सूक्ष्म", "विशद"], "प्राणघ्नं तद्विकासित्वात् — च. चि. २३/२६।", N[2]),
    ("अधोगामी विष", "जङ्गम", ["मूलज", "धातु", "कन्द"], "जङ्गमं स्यादधोभागम् — च. चि. २३/१७।", N[3]),
    ("सुश्रुत के अनुसार कुल स्थावर विष", "५५", ["१३", "१०", "८०"], "पञ्चपञ्चाशत् स्थावरविषाणि — सु. क. २/५।", N[4]),
    ("स्पर्श-अज्ञान, वेपथु और स्तम्भ किस विष में?", "कालकूट", ["वत्सनाभ", "सर्षप", "मुस्तक"], "सु. क. २/१२।", N[4]),
    ("चरक के अनुसार चतुष्पदों में विष वेग", "४", ["३", "७", "८"], "चतुष्पदां स्याच्चतुर्विधः — च. चि. २३/२१।", N[5]),
    ("चरक के अनुसार तीसरे वेग में दूषित होता है", "मांस", ["रस", "रक्त", "मेद"], "दुष्टपिशितात्तृतीये — च. चि. २३/१९।", N[5]),
    ("सुश्रुत के अनुसार स्थावर विष का प्रथम वेग", "जिह्वा श्याव-स्तब्ध, मूर्च्छा, श्वास", ["हिक्का", "स्कन्धभङ्ग", "प्रज्ञानाश"], "सु. क. २/३४।", N[5]),
]
SET2 = [
    ("दर्वीकर सर्प किस दोष को कुपित करता है?", "वात", ["पित्त", "कफ", "रक्त"], "च. चि. २३/१२४।", N[7]),
    ("सुश्रुत के अनुसार कुल सर्प", "८०", ["५५", "२६", "१६"], "अशीतिस्त्वेव सर्पाणाम् — सु. क. ४/९।", N[7]),
    ("भारत में 'राजिमान्' का आधुनिक सहसम्बन्ध (शिक्षण हेतु)", "करैत (Krait)", ["कोबरा", "रसेल्स वाइपर", "अजगर"], "बिन्दु-रेखा वाला, कफज दंश — शिक्षण-सहसम्बन्ध।", N[7]),
    ("दूषी विष के बार-बार प्रकोप के कारण", "देश, काल, अन्न, दिवास्वप्न", ["व्यायाम", "उपवास", "रसायन"], "सु. क. २/३३।", N[8]),
    ("गर विष तुरन्त प्राण क्यों नहीं हरता?", "कालान्तरविपाकी होने से", ["कफावृत होने से", "ऊर्ध्वगामी होने से", "अनिर्देश्यरस होने से"], "च. चि. २३/१४।", N[9]),
    ("मछली के साथ दूध — चरक का कारण", "विरुद्ध वीर्य (शीत-उष्ण)", ["मात्रा विरोध", "काल विरोध", "देश विरोध"], "शीतोष्णत्वाद्विरुद्धवीर्यम् — च. सू. २६/८२।", N[10]),
    ("दूध के साथ अम्ल", "संयोग विरुद्ध", ["संस्कार विरुद्ध", "क्रम विरुद्ध", "पाक विरुद्ध"], "च. सू. २६/९९।", N[10]),
    ("चरक के उपक्रमों की संख्या", "२४", ["२०", "१८", "८"], "विंशतिरेते चतुर्भिरधिकाः — च. चि. २३/३७।", N[11]),
    ("हृदयावरण के लिए चरकोक्त द्रव्य", "मधु, घृत, दूध, गैरिक", ["क्षार, लवण", "तैल, मद्य", "कटु, तिक्त"], "च. चि. २३/४६।", N[11]),
    ("आधुनिक सर्पदंश प्राथमिक उपचार में अनुशंसित", "अंग को स्थिर कर अस्पताल ले जाना", ["दंश काटना", "मुँह से चूसना", "कसकर टूर्निकेट"], "WHO / राष्ट्रीय सर्पदंश प्रोटोकॉल।", N[11]),
]
SETS = [
    ("at.agada-tantra.set-1", "अगद तन्त्र — अभ्यास सेट 1: विष परिभाषा, गुण, भेद, स्थावर विष, वेग (AaptaKosha editorial)", SET1),
    ("at.agada-tantra.set-2", "अगद तन्त्र — अभ्यास सेट 2: सर्प, दूषी, गर, विरुद्ध आहार, उपक्रम (AaptaKosha editorial)", SET2),
]

LINKS = {
    "y2-at-1": [N[1], N[2], N[3], N[5], SETS[0][0]],
    "y2-at-2": [N[11], N[12], SETS[1][0]],
    "y2-at-3": [N[10]],
    "y2-at1-4": [N[8], N[9]],
    "y2-at1-9": [N[4]],
    "y2-at1-10": [N[6], N[7]],
}


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        set_id = SETS[0][0] if spec["n"] in (1, 2, 3, 4, 5) else SETS[1][0]
        title = f"Agada Tantra — {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-AT",
               "title": title, "body_md": md, "related": {"assessment": set_id}}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-AT"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-AT", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-AT"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-AT"], "question_count": len(qs), "order": order}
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
        if s["subject_id"] == "AyUG-AT":
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


main()
