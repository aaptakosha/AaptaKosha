#!/usr/bin/env python3
"""AyUG-SA2 (Samhita Adhyayan-2) study notes: चरक निदानस्थान १–८ and विमानस्थान १–८ (16 notes) + 2 MCQ sets.

Follows docs/CONTENT_RULES.md: English explanations, Sanskrit terms in Devanagari with the meaning in
brackets on first use, Hindi अनुवाद for every shloka, 🩺 modern-correlation boxes kept separate from the
classical text. Notes only — no full samhita verse files.

Shloka sources — every quoted line is checked against a saved witness before it is written (verbatim;
only spacing changed — several carakasamhitaonline pages print प्रमेह, शोष and रोगभिषग्जितीय with the
spaces dropped, and spaces are restored here):
  * scripts/fixes/sources/charaka.nidana.0N.carakasamhitaonline.json (N = 1..8)
  * scripts/fixes/sources/charaka.vimana.0N.carakasamhitaonline.json (N = 1..8)
    Devanagari lines extracted from the action=raw page source of carakasamhitaonline.com (fetched
    2026-12-08); translations and commentary on those pages are not copied.
Verse numbers follow carakasamhitaonline.
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-sa2-nidana-vimana-notes.py
"""
import json, os, random, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
DEVN = "०१२३४५६७८"


def _norm(t):
    return re.sub(r"[\s|।॥:\-–0-9०-९!\"]", "", t)


_W, REFP = {}, {}
for i in range(1, 9):
    for sec, ab in (("nidana", "नि"), ("vimana", "वि")):
        k = f"{sec[:2]}{i}"
        d = json.load(open(os.path.join(SRC, f"charaka.{sec}.0{i}.carakasamhitaonline.json"), encoding="utf8"))
        _W[k] = _norm(" ".join(d["lines"]))
        REFP[k] = f"च. {ab}. {DEVN[i]}"


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    head = f"{REFP[src]}/{ref}".translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation (teaching aid, not an equation)**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-SA2 — Samhita Adhyayan-2 · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता as given on carakasamhitaonline.com (verse numbers as there; only spacing restored); the Hindi अनुवाद and everything else is AaptaKosha's own writing. For academic study only."""


def mcqs(items, seed=0):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        k = (i + seed) % 4
        opts = opts[k:] + opts[:k]
        ans = (ans - k) % 4
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


def cid_of(s):
    return f"note.sa2.{s['sec']}{s['n']:02d}-{s['slug']}"


def note(s):
    secname = "Nidanasthana" if s["sec"] == "ni" else "Vimanasthana"
    md = [f"# Samhita Adhyayan-2, Charaka {secname} {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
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
           "**MCQs (with answers)**", "", mcqs(s["q"], s["n"] + (0 if s["sec"] == "ni" else 2)), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    return cid_of(s), "\n".join(md)


EXAM_W = "Charaka Nidana and Vimana chapters are usually asked as long answers and short notes in SA2 Paper I, and their definitions and counts are favourite viva and MCQ points (AIAPGET included). Quote the shloka with its reference wherever you can. (Marks split: follow your university's blueprint — AaptaKosha has not verified it per chapter.)"

NOTES = []

# ============================================================ निदानस्थान
# ------------------------------------------------------------ Ni 1 ज्वर निदान
NOTES.append(dict(
    sec="ni", n=1, slug="jvara-nidana", node="y2-sa2-19",
    title="ज्वर निदान — निदान पञ्चक और अष्टविध ज्वर (diagnostic pentad and eight types of fever)",
    unit="Cha.Ni.01 — Jwara nidana Adhyaya · term 2",
    glance="""
The first chapter of निदानस्थान (section on diagnosis) does two jobs: it lays down the grammar of diagnosis for the whole section, and it applies that grammar to ज्वर (fever).
The grammar is निदान पञ्चक (the diagnostic pentad): निदान (cause), पूर्वरूप (prodrome), लिङ्ग/रूप (signs), उपशय (therapeutic trial) and सम्प्राप्ति (pathogenesis).
Causes are of three kinds — असात्म्येन्द्रियार्थसंयोग (wrong contact of senses with objects), प्रज्ञापराध (error of intellect) and परिणाम (time/season).
ज्वर is eightfold — वातज, पित्तज, कफज, three द्वन्द्वज, सान्निपातिक and आगन्तुज — and in every दोषज type the दोष enters the आमाशय, follows रस and blocks रसस्वेदवह स्रोतस्, throwing the digestive heat out to the body.
Treatment in outline: लघ्वशन / अपतर्पण at the start, and घृत in जीर्ण ज्वर (chronic fever).""",
    objectives=[
        "Define निदान and give its synonyms and three kinds (च. नि. १/३).",
        "Define and explain each limb of निदान पञ्चक, with the five-fold division of सम्प्राप्ति.",
        "Classify ज्वर into eight types and describe the common सम्प्राप्ति of दोषज ज्वर.",
        "List the distinguishing लक्षण of वातज, पित्तज and कफज ज्वर (time of aggravation, colour, desire).",
        "Explain why लङ्घन comes first and why घृत is the drug of choice in जीर्ण ज्वर.",
    ],
    terms=[
        ("निदान", "cause; also diagnosis as a discipline", "च. नि. १/३"),
        ("प्रज्ञापराध", "error of intellect — wilful wrong action", "च. नि. १/३"),
        ("पूर्वरूप", "prodromal signs before the disease is manifest", "च. नि. १/८"),
        ("लिङ्ग / रूप", "signs and symptoms of the manifest disease", "च. नि. १/९"),
        ("उपशय", "relief from therapeutic trial of diet, drug or regimen", "च. नि. १/१०"),
        ("सम्प्राप्ति", "pathogenesis; synonyms जाति, आगति", "च. नि. १/११"),
        ("विकल्प", "relative share (अंशांश) of combined दोष", "च. नि. १/१२"),
        ("सन्ताप", "rise of body heat — the one essential sign of ज्वर", "च. नि. १/३२"),
        ("जीर्ण ज्वर", "chronic, long-standing fever", "च. नि. १/३७"),
    ],
    core=f"""
### 4.1 निदान — synonyms and three kinds

{shloka("ni1", "३", ["इह खलु हेतुर्निमित्तमायतनं कर्ता कारणं प्रत्ययः समुत्थानं निदानमित्यनर्थान्तरम्", "तत्त्रिविधम्- असात्म्येन्द्रियार्थसंयोगः, प्रज्ञापराधः, परिणामश्चेति"], "हेतु, निमित्त, आयतन, कर्ता, कारण, प्रत्यय, समुत्थान और निदान — ये एक ही अर्थ के शब्द हैं। वह [निदान] तीन प्रकार का है — असात्म्य इन्द्रियार्थ-संयोग, प्रज्ञापराध और परिणाम [काल]।")}

{box("key", "The same three causes reappear in सूत्रस्थान ११ (त्रयो रोगहेतवः) and विमान ६. Learn them once as **असात्म्येन्द्रियार्थसंयोग, प्रज्ञापराध, परिणाम** — every disease in this section is traced to them.")}

{shloka("ni1", "५", ["तत्र व्याधिरामयो गद आतङ्को यक्ष्मा ज्वरो विकारो रोग इत्यनर्थान्तरम्"], "व्याधि, आमय, गद, आतङ्क, यक्ष्मा, ज्वर, विकार और रोग — ये [सब] एक ही अर्थ वाले [रोग के पर्याय] हैं।")}

### 4.2 निदान पञ्चक — the five means of knowing a disease

{shloka("ni1", "६–९", ["तस्योपलब्धिर्निदानपूर्वरूपलिङ्गोपशयसम्प्राप्तितः", "तत्र निदानं कारणमित्युक्तमग्रे", "पूर्वरूपं प्रागुत्पत्ति लक्षणं व्याधेः", "प्रादुर्भूतलक्षणं पुनर्लिङ्गम्"], "उस [रोग] का ज्ञान निदान, पूर्वरूप, लिङ्ग, उपशय और सम्प्राप्ति से होता है। इनमें निदान का अर्थ कारण है, यह पहले कहा गया। व्याधि की उत्पत्ति से पहले प्रकट होने वाला लक्षण पूर्वरूप है; और [रोग] प्रकट हो जाने पर जो लक्षण होता है वह लिङ्ग है।")}

{shloka("ni1", "१०", ["उपशयः पुनर्हेतुव्याधिविपरीतानां विपरीतार्थकारिणां चौषधाहारविहाराणामुपयोगः सुखानुबन्धः"], "हेतु के विपरीत, व्याधि के विपरीत, [हेतु-व्याधि दोनों के विपरीत] तथा विपरीतार्थकारी औषध, आहार और विहार का वह प्रयोग जो सुख देने वाला हो, उपशय कहलाता है।")}

{box("mem", "उपशय has **18 kinds**: (हेतु-विपरीत, व्याधि-विपरीत, उभय-विपरीत, हेतु-विपरीतार्थकारी, व्याधि-विपरीतार्थकारी, उभय-विपरीतार्थकारी = 6) × (औषध, आहार, विहार = 3). The 18-fold list is चक्रपाणि's expansion of this line — Charaka gives the six categories × three.")}

{shloka("ni1", "११–१२", ["सम्प्राप्तिर्जातिरागतिरित्यनर्थान्तरं व्याधेः", "सा सङ्ख्याप्राधान्यविधिविकल्पबलकालविशेषैर्भिद्यते"], "सम्प्राप्ति, जाति और आगति — व्याधि के [सन्दर्भ में] एक ही अर्थ वाले शब्द हैं। वह [सम्प्राप्ति] संख्या, प्राधान्य, विधि, विकल्प और बल-काल — इन विशेषों से भेद को प्राप्त होती है।")}

| सम्प्राप्ति भेद | Meaning (Charaka's own example) |
|---|---|
| सङ्ख्या | number of types — 8 ज्वर, 5 गुल्म, 7 कुष्ठ |
| प्राधान्य | dominance — of two दोष, तर; of three, तम |
| विधि | mode of classification — निज/आगन्तु, three दोष, साध्य/असाध्य/मृदु/दारुण |
| विकल्प | proportion (अंशांश) of each combined दोष |
| बल-काल | strength by ऋतु, time of day/night, and meal time |

### 4.3 अष्टविध ज्वर

{shloka("ni1", "१७", ["अथ खल्वष्टाभ्यः कारणेभ्यो ज्वरः सञ्जायते मनुष्याणां; तद्यथा- वातात्, पित्तात्, कफात्, वातपित्ताभ्यां, वातकफाभ्यां, पित्तकफाभ्यां, वातपित्तकफेभ्यः, आगन्तोरष्टमात् कारणात्"], "मनुष्यों में ज्वर आठ कारणों से उत्पन्न होता है — वात से, पित्त से, कफ से, वात-पित्त से, वात-कफ से, पित्त-कफ से, वात-पित्त-कफ [तीनों] से, और आठवें आगन्तु कारण से।")}

### 4.4 Common सम्प्राप्ति of दोषज ज्वर

{shloka("ni1", "२०", ["स यदा प्रकुपितः प्रविश्यामाशयमूष्मणा सह मिश्रीभूयाद्यमाहारपरिणामधातुं रसनामानमन्ववेत्य रसस्वेदवहानि स्रोतांसि पिधायाग्निमुपहत्य पक्तिस्थानादूष्माणं बहिर्निरस्य केवलं शरीरमनुप्रपद्यते, तदा ज्वरमभिनिर्वर्तयति"], "जब वह [प्रकुपित वात] आमाशय में प्रवेश करके ऊष्मा के साथ मिल जाता है, आहार के परिणाम से बनी पहली धातु — रस — का अनुसरण करता है, रस और स्वेद वहन करने वाले स्रोतसों को बन्द कर देता है, अग्नि को दुर्बल करके पाक-स्थान से ऊष्मा को बाहर फेंकता है और सारे शरीर में फैल जाता है, तब ज्वर उत्पन्न करता है।")}

{box("key", "Four steps to write in any ज्वर सम्प्राप्ति: **आमाशय-प्रवेश → रस-अनुगमन → रसस्वेदवह स्रोतोरोध → अग्नि का बहिर्निरसन (heat pushed to the periphery)**. Because sweat channels are blocked, the patient is hot but does not sweat — hence स्वेदावरोध is a cardinal sign.")}

| | वातज | पित्तज | कफज |
|---|---|---|---|
| Onset/rise | विषमारम्भ-विसर्ग (irregular) | युगपत् (all over at once) | युगपत् |
| Time of rise | end of digestion, day-end, night-end, end of summer | during digestion (विदाह), midday, midnight, शरद् | just after meals, forenoon, early night, वसन्त |
| Colour of nails, eyes, face, urine, stool, skin | परुष, अरुण | हरित, हारिद्र | शैत्य, श्वैत्य |
| Desire | उष्णाभिप्रायता | शीताभिप्रायता | उष्णाभिप्रायता |

### 4.5 One sign, many forms

{shloka("ni1", "३२", ["ज्वरस्त्वेक एव सन्तापलक्षणः"], "ज्वर तो एक ही है, जिसका लक्षण सन्ताप [शरीर का तपना] है।")}

{shloka("ni1", "३५", ["ज्वरयति शरीराणीति ज्वरः", "स सर्वरोगाधिपतिः"], "जो शरीरों को ज्वरित [सन्तप्त] करे वह ज्वर है। ... वह सब रोगों का अधिपति है।", part=True)}

### 4.6 Line of treatment

{shloka("ni1", "३६", ["तत्र पूर्वरूपदर्शने ज्वरादौ वा हितं लघ्वशनमपतर्पणं वा, ज्वरस्यामाशयसमुत्थत्वात्"], "पूर्वरूप दिखने पर या ज्वर के आरम्भ में लघु भोजन अथवा अपतर्पण [लङ्घन] हितकर है, क्योंकि ज्वर आमाशय से उत्पन्न होता है।", part=True)}

{shloka("ni1", "३८–३९", ["यथा प्रज्वलितं वेश्म परिषिञ्चन्ति वारिणा", "नराः शान्तिमभिप्रेत्य तथा जीर्णज्वरे घृतम्", "स्नेहाद्वातं शमयति, शैत्यात् पित्तं नियच्छति", "घृतं तुल्यगुणं दोषं संस्कारात्तु जयेत् कफम्"], "जैसे लोग जलते हुए घर को शान्त करने के लिए उस पर जल छिड़कते हैं, वैसे ही जीर्ण ज्वर में घृत [दिया जाता है]। घृत स्निग्धता से वात को शान्त करता है, शीतलता से पित्त को रोकता है, और अपने समान गुण वाले कफ को [उचित औषधियों के] संस्कार से जीत लेता है।")}
""",
    infographic="""
```
निदान पञ्चक  (च. नि. १/६)
 निदान ──► पूर्वरूप ──► रूप/लिङ्ग
   │                       │
   └──► सम्प्राप्ति ◄───────┘      उपशय = therapeutic test when the picture is unclear
         (सङ्ख्या · प्राधान्य · विधि · विकल्प · बल-काल)

दोषज ज्वर सम्प्राप्ति:  दोष-प्रकोप → आमाशय → रस → रसस्वेदवह स्रोतोरोध → अग्नि बहिर्निरसन → सर्वशरीर सन्ताप
```""",
    clinical="""
निदान पञ्चक maps neatly onto modern clinical method: aetiology/risk factors (निदान), prodrome (पूर्वरूप), clinical features (रूप), therapeutic trial or response to treatment (उपशय), and pathogenesis (सम्प्राप्ति).
The ज्वर सम्प्राप्ति — heat that cannot leave because sweating is blocked — resembles the raised hypothalamic set-point of fever, where heat loss is cut (vasoconstriction, no sweating) until the fever breaks with sweating.
Fever needs a diagnosis, not just a label: persistent fever, fever with rash, bleeding, altered sensorium or in an infant needs medical evaluation (malaria, dengue, typhoid, TB and others).""",
    exam=dict(
        weight=EXAM_W,
        long=["Define निदान पञ्चक. Explain each limb with the shlokas of च. नि. १.", "Describe the निदान, सम्प्राप्ति and लक्षण of वातज, पित्तज and कफज ज्वर with a comparative table."],
        short=["Types of सम्प्राप्ति (सङ्ख्या, प्राधान्य, विधि, विकल्प, बल-काल)", "उपशय and its kinds", "आगन्तुज ज्वर", "Role of घृत in जीर्ण ज्वर"],
        viva=["Synonyms of निदान?", "Which is the essential sign of ज्वर?", "Which स्रोतस् are blocked in ज्वर?", "Why is लङ्घन first in ज्वर?", "What is the eighth cause of ज्वर?"],
    ),
    mistakes=[
        "Writing उपशय as 'relief by medicine' only. Charaka's line covers **औषध, आहार and विहार**, and includes विपरीतार्थकारी (seemingly similar but helpful) measures.",
        "Mixing up the time of rise: पित्तज ज्वर rises at **midday, midnight and during digestion**; कफज just after meals and in the forenoon.",
        "Calling सम्प्राप्ति भेद 'six'. Charaka names **five** — सङ्ख्या, प्राधान्य, विधि, विकल्प, बल-काल.",
    ],
    q=[
        ("च. नि. १ के अनुसार निदान के तीन प्रकार", ["असात्म्येन्द्रियार्थसंयोग, प्रज्ञापराध, परिणाम", "वात, पित्त, कफ", "निज, आगन्तु, मानस", "आहार, विहार, औषध"], 0, "च. नि. १/३"),
        ("'प्रादुर्भूतलक्षणं' किसकी परिभाषा है?", ["लिङ्ग", "पूर्वरूप", "उपशय", "सम्प्राप्ति"], 0, "च. नि. १/९"),
        ("ज्वर में कौन से स्रोतस् अवरुद्ध होते हैं?", ["रसस्वेदवह", "प्राणवह", "मूत्रवह", "मेदोवह"], 0, "च. नि. १/२०"),
        ("जीर्ण ज्वर में चरक द्वारा श्रेष्ठ बताया गया द्रव्य", ["घृत", "तैल", "मधु", "क्षार"], 0, "च. नि. १/३७–३९"),
    ],
))

# ------------------------------------------------------------ Ni 2 रक्तपित्त निदान
NOTES.append(dict(
    sec="ni", n=2, slug="raktapitta-nidana", node="y2-sa2-20",
    title="रक्तपित्त निदान — कारण, मार्ग और साध्यासाध्यता (bleeding disorder: causes, routes, prognosis)",
    unit="Cha.Ni.02 — Raktapitta nidana Adhyaya · term 2",
    glance="""
रक्तपित्त (a bleeding disorder of vitiated पित्त with blood) arises when hot, sharp, sour and incompatible food aggravates पित्त; the पित्त spreads, overflows the volume of blood and spoils it at the mouths of the blood channels rooted in यकृत् and प्लीहा.
It is called रक्तपित्त because of association with blood, by spoiling blood, and because it takes on the smell and colour of blood.
It has two routes (मार्ग): ऊर्ध्वग (up — nose, mouth, ears, eyes) with कफ, and अधोग (down — urine and stool) with वात; both routes together is the third.
Prognosis follows the route: ऊर्ध्वग साध्य, अधोग याप्य, उभयग असाध्य — the reason is which शोधन can be used against the route.
Treatment must be quick, like putting out a forest fire, with मृदु-मधुर-शीत-तिक्त-कषाय measures.""",
    objectives=[
        "List the निदान of रक्तपित्त and describe its सम्प्राप्ति (च. नि. २/४).",
        "Explain the निरुक्ति of the name रक्तपित्त.",
        "Describe the two मार्ग and the दोष-अनुबन्ध of each.",
        "Explain साध्य, याप्य and असाध्य रक्तपित्त with Charaka's reasons.",
        "List the पूर्वरूप, उपद्रव and the signs of incurability.",
    ],
    terms=[
        ("रक्तपित्त", "bleeding disorder from पित्त vitiating blood", "च. नि. २/५"),
        ("लोहित", "blood", "च. नि. २/३"),
        ("ऊर्ध्वग", "upward route — nose, mouth, ears, eyes", "च. नि. २/८"),
        ("अधोग", "downward route — urine and stool", "च. नि. २/८"),
        ("प्रतिमार्ग हरण", "eliminating the दोष by the route opposite to the bleeding", "च. नि. २/१९"),
        ("याप्य", "manageable but not curable", "च. नि. २/९"),
        ("उपद्रव", "complication", "च. नि. २/७"),
    ],
    core=f"""
### 4.1 निदान and सम्प्राप्ति

Charaka lists cereals such as यवक, उद्दालक, कोरदूष; hot and sharp foods with निष्पाव, माष, कुलत्थ and क्षार; दधि, कट्वर, काञ्जिक; pork, buffalo, fish and beef; मूलक, सर्षप, लशुन; sour drinks (सुरा, सौवीर); and incompatible milk combinations, especially after heat exposure.

{shloka("ni2", "४", ["तस्यैवमाचरतः पित्तं प्रकोपमापद्यते, लोहितं च स्वप्रमाणमतिवर्तते", "तस्मिन् प्रमाणातिवृत्ते पित्तं प्रकुपितं शरीरमनुसर्पद्यदेव यकृत्प्लीहप्रभवाणां लोहितवहानां च स्रोतसां लोहिताभिष्यन्दगुरूणि मुखान्यासाद्य प्रतिरुन्ध्यात् तदेव लोहितं दूषयति"], "इस प्रकार आचरण करने वाले का पित्त प्रकुपित हो जाता है और रक्त अपने प्रमाण से बढ़ जाता है। प्रमाण बढ़ने पर प्रकुपित पित्त शरीर में फैलता हुआ यकृत् और प्लीहा से उत्पन्न रक्तवाही स्रोतसों के, रक्त के अभिष्यन्द से भारी हुए, मुखों तक पहुँचकर [उन्हें] रोकता है और उसी रक्त को दूषित कर देता है।", part=True)}

### 4.2 Why the name

{shloka("ni2", "५", ["संसर्गाल्लोहितप्रदूषणाल्लोहितगन्धवर्णानुविधानाच्च पित्तं लोहितपित्तमित्याचक्षते"], "रक्त के संसर्ग से, रक्त को दूषित करने से और रक्त के गन्ध व वर्ण का अनुसरण करने से [इस] पित्त को लोहितपित्त कहते हैं।")}

{shloka("ni2", "७", ["उपद्रवास्तु खलु दौर्बल्यारोचकाविपाकश्वासकासज्वरातीसारशोफशोषपाण्डुरोगाः स्वरभेदश्च"], "इसके उपद्रव हैं — दुर्बलता, अरुचि, अविपाक, श्वास, कास, ज्वर, अतिसार, शोफ, शोष, पाण्डुरोग और स्वरभेद।")}

### 4.3 मार्ग — the two routes

{shloka("ni2", "८", ["मार्गौ पुनरस्य द्वौ ऊर्ध्वं, चाधश्च तद्बहुश्लेष्मणि शरीरे श्लेष्मसंसर्गादूर्ध्वं प्रतिपद्यमानं कर्णनासिकानेत्रास्येभ्यः प्रच्यवते, बहुवाते तु शरीरे वातसंसर्गादधः प्रतिपद्यमानं मूत्रपुरीषमार्गाभ्यां प्रच्यवते"], "इसके दो मार्ग हैं — ऊपर और नीचे। कफ-बहुल शरीर में कफ के संसर्ग से ऊपर जाता हुआ यह कान, नाक, आँख और मुख से निकलता है; वात-बहुल शरीर में वात के संसर्ग से नीचे जाता हुआ मूत्र और पुरीष मार्ग से निकलता है।", part=True)}

### 4.4 साध्यासाध्यता by route

{shloka("ni2", "९", ["तत्र यदूर्ध्वभागं तत् साध्यं, विरेचनोपक्रमणीयत्वाद्बह्वौषधत्वाच्च; यदधोभागं तद्याप्यं, वमनोपक्रमणीयत्वादल्पौषधत्वाच्च; यदुभयभागं तदसाध्यं, वमनविरेचनायोगित्वादनौषधत्वाच्चेति"], "जो ऊर्ध्वग है वह साध्य है, क्योंकि उसमें विरेचन उपक्रम हो सकता है और औषध बहुत हैं; जो अधोग है वह याप्य है, क्योंकि उसमें वमन उपक्रम करना पड़ता है और औषध थोड़े हैं; जो उभयग है वह असाध्य है, क्योंकि उसमें न वमन, न विरेचन उपयुक्त है और [उपयुक्त] औषध नहीं है।")}

{shloka("ni2", "१४", ["विरेचनं तु पित्तस्य जयार्थे परमौषधम्", "यश्च तत्रान्वयः श्लेष्मा तस्य चानधमं स्मृतम्"], "पित्त को जीतने के लिए विरेचन परम औषध है, और उसमें अनुबन्धी जो कफ है उसके लिए भी वह अधम [अनुपयुक्त] नहीं माना गया।")}

{shloka("ni2", "१९", ["नहि संशोधनं किञ्चिदस्त्यस्य प्रतिमार्गगम्", "प्रतिमार्गं च हरणं रक्तपित्ते विधीयते"], "इस [उभयग रक्तपित्त] के लिए प्रतिमार्ग से जाने वाला कोई संशोधन नहीं है, जबकि रक्तपित्त में दोष का हरण प्रतिमार्ग से ही विधेय है।")}

{box("key", "**Rule of प्रतिमार्ग हरण**: remove the दोष by the opposite route — ऊर्ध्वग → विरेचन (downward), अधोग → वमन (upward). वमन is not the best for पित्त and does not suit the अनुबन्धी वात, so अधोग is only याप्य; उभयग leaves no route at all, so it is असाध्य.")}

### 4.5 Signs of incurability and urgency

{shloka("ni2", "२४–२५", ["यत् कृष्णमथवा नीलं यद्वा शक्रधनुष्प्रभम्", "रक्तपित्तमसाध्यं तद्वाससो रञ्जनं च यत्", "भृशं पूत्यतिमात्रं च सर्वोपद्रववच्च यत्", "बलमांसक्षये यच्च तच्च रक्तमसिद्धिमत्"], "जो रक्तपित्त काला, नीला या इन्द्रधनुष की आभा वाला हो और कपड़े को रंग दे, वह असाध्य है। जो अत्यन्त दुर्गन्धित, अत्यधिक मात्रा में, सब उपद्रवों से युक्त हो और बल-मांस के क्षय में हो, वह रक्त[पित्त] भी सिद्ध नहीं होता।")}

{shloka("ni2", "२७", ["तत्रासाध्यं परित्याज्यं, याप्यं यत्नेन यापयेत्", "साध्यं चावहितः सिद्धैर्भेषजैः साधयेद्भिषक्"], "इनमें असाध्य को छोड़ दें, याप्य को यत्न से चलाते रहें, और साध्य को वैद्य सावधानी से सिद्ध औषधियों द्वारा ठीक करे।")}
""",
    infographic="""
| मार्ग | अनुबन्धी दोष | Exits | Shodhana possible | Prognosis |
|---|---|---|---|---|
| ऊर्ध्वग | कफ | कर्ण, नासा, नेत्र, आस्य | विरेचन (प्रतिमार्ग) | साध्य |
| अधोग | वात | मूत्र, पुरीष मार्ग | वमन (प्रतिमार्ग) | याप्य |
| उभयग | कफ + वात | all openings | none | असाध्य |""",
    clinical="""
रक्तपित्त covers what modern medicine sees as bleeding from many causes: epistaxis, haemoptysis, haematemesis (ऊर्ध्वग); haematuria, melaena or rectal bleeding (अधोग); and generalised bleeding as in dengue haemorrhagic fever, DIC, leukaemia or severe thrombocytopenia (उभयग — the 'असाध्य' type matches their gravity).
The link to यकृत् and प्लीहा recalls portal hypertension with variceal bleeding and splenic sequestration.
Any active bleeding is an emergency: check vitals, haemoglobin, platelets and clotting, and refer.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the निदान, सम्प्राप्ति, मार्ग and साध्यासाध्यता of रक्तपित्त as per च. नि. २."],
        short=["मार्ग of रक्तपित्त and their prognosis", "Reasons why अधोग रक्तपित्त is याप्य", "असाध्य लक्षण of रक्तपित्त", "Why is it named रक्तपित्त?"],
        viva=["Roots of रक्तवह स्रोतस् named here?", "Which शोधन in ऊर्ध्वग रक्तपित्त?", "Which दोष accompanies अधोग रक्तपित्त?", "Simile for urgency of treatment?"],
    ),
    mistakes=[
        "Giving वमन in ऊर्ध्वग रक्तपित्त. Charaka's rule is **प्रतिमार्ग** — ऊर्ध्वग gets विरेचन.",
        "Swapping अनुबन्ध: ऊर्ध्वग goes with **कफ**, अधोग with **वात**.",
        "Saying अधोग is असाध्य. It is **याप्य**; only उभयग is असाध्य.",
    ],
    q=[
        ("ऊर्ध्वग रक्तपित्त साध्य क्यों है?", ["विरेचन उपक्रम और बहु औषध", "वमन उपक्रम", "अल्प औषध", "अनौषध"], 0, "च. नि. २/९"),
        ("अधोग रक्तपित्त में अनुबन्धी दोष", ["वात", "कफ", "पित्त", "रक्त"], 0, "च. नि. २/८"),
        ("उभयमार्गग रक्तपित्त", ["असाध्य", "साध्य", "याप्य", "सुखसाध्य"], 0, "च. नि. २/९"),
        ("रक्तपित्त में रक्तवाही स्रोतस् का मूल (यहाँ उक्त)", ["यकृत्-प्लीहा", "हृदय", "वृक्क", "आमाशय"], 0, "च. नि. २/४"),
    ],
))

# ------------------------------------------------------------ Ni 3 गुल्म निदान
NOTES.append(dict(
    sec="ni", n=3, slug="gulma-nidana", node="y2-sa2-21",
    title="गुल्म निदान — पञ्चविध गुल्म (five kinds of abdominal lump)",
    unit="Cha.Ni.03 — Gulma nidana Adhyaya · term 2",
    glance="""
गुल्म (a lump-like mass formed by aggravated वात in the abdomen) is of five kinds: वातज, पित्तज, श्लेष्मज, निचय (सान्निपातिक) and शोणित.
Charaka tells them apart by समुत्थान, पूर्वरूप, लिङ्ग, वेदना and उपशय — the same tools as निदान पञ्चक.
वात enters the महास्रोतस् (alimentary tract), becomes hard by रौक्ष्य and settles as a पिण्ड in हृदय, बस्ति, the पार्श्व or नाभि; the name comes from this पिण्डित (rounded, massed) state.
शोणित गुल्म occurs only in women, after untimely suppression of urges around गर्भ, प्रसव or ऋतु, and mimics pregnancy.
No गुल्म arises without वात; so in doubt or emergency treat वात first — once वात is won, even a small effort controls the other दोष.""",
    objectives=[
        "Name the five गुल्म and the tools used to distinguish them (च. नि. ३/३, ५).",
        "Describe the निदान and सम्प्राप्ति of वातज गुल्म and the निरुक्ति of गुल्म.",
        "Differentiate पित्तज and श्लेष्मज गुल्म by लक्षण.",
        "Describe शोणित गुल्म and why it is confused with pregnancy.",
        "State the general line of treatment and the primacy of वात.",
    ],
    terms=[
        ("गुल्म", "abdominal lump/mass formed by वात", "च. नि. ३/७"),
        ("महास्रोतस्", "the great channel — alimentary tract", "च. नि. ३/७"),
        ("पिण्डित", "massed into a ball", "च. नि. ३/७"),
        ("निचय गुल्म", "सान्निपातिक गुल्म — of all three दोष", "च. नि. ३/१२"),
        ("शोणित गुल्म", "blood गुल्म — only in women", "च. नि. ३/१३"),
        ("विप्रतिषिद्ध उपक्रम", "mutually contradictory treatments", "च. नि. ३/१२"),
        ("आटोप", "gurgling distension", "च. नि. ३/७"),
    ],
    core=f"""
### 4.1 Five गुल्म and how to tell them apart

{shloka("ni3", "३", ["इह खलु पञ्च गुल्मा भवन्ति; तद्यथा- वातगुल्मः, पित्तगुल्मः,", "श्लेष्मगुल्मो, निचयगुल्मः, शोणितगुल्म इति"], "गुल्म पाँच होते हैं — वातगुल्म, पित्तगुल्म, श्लेष्मगुल्म, निचयगुल्म और शोणितगुल्म।")}

{shloka("ni3", "५", ["समुत्थानपूर्वरूपलिङ्गवेदनोपशयविशेषेभ्यो विशेषविज्ञानं गुल्मानां भवत्यन्येषां च रोगाणामग्निवेश!"], "हे अग्निवेश! समुत्थान [कारण], पूर्वरूप, लिङ्ग, वेदना और उपशय की विशेषताओं से गुल्मों का और अन्य रोगों का भी विशेष ज्ञान होता है।")}

### 4.2 वातज गुल्म — निदान, सम्प्राप्ति, निरुक्ति

Causes: a वातल person already wasted by ज्वर, वमन, विरेचन or अतिसार who takes वातल or cold food, takes वमन/विरेचन without prior स्नेहन, forces vomiting, suppresses urges, drinks too much water after a heavy meal, rides jolting vehicles, or overdoes sex, exercise, wine and grief.

{shloka("ni3", "७", ["स प्रकुपितो वायुर्महास्रोतोऽनुप्रविश्य रौक्ष्यात्", "कठिनीभूतमाप्लुत्य पिण्डितोऽवस्थानं करोति हृदि बस्तौ पार्श्वयोर्नाभ्यां वा; स शूलमुपजनयति ग्रन्थींश्चानेकविधान्,", "पिण्डितश्चावतिष्ठते, स पिण्डितत्वाद् ‘गुल्म’ इत्यभिधीयते; स मुहुराधमति मुहुरल्पत्वमापद्यते;"], "वह प्रकुपित वायु महास्रोतस् में प्रवेश करके रूक्षता से कठोर होकर, [उसे] व्याप्त कर, पिण्ड बनकर हृदय, बस्ति, दोनों पार्श्व या नाभि में ठहर जाता है; वह शूल और अनेक प्रकार की ग्रन्थियाँ उत्पन्न करता है, और पिण्डित होकर ठहरता है — पिण्डित होने से ही वह 'गुल्म' कहलाता है; वह बार-बार फूलता और बार-बार छोटा हो जाता है।", part=True)}

{box("key", "Five sites of गुल्म: **हृदय, बस्ति, two पार्श्व, नाभि**. वातज गुल्म is मुहुराधमति-मुहुरल्प (comes and goes in size) with shifting, pricking pain — the mark of चल वात.")}

### 4.3 पित्तज and श्लेष्मज गुल्म

{shloka("ni3", "९", ["पित्तं त्वेनं विदहति कुक्षौ", "हृद्युरसि कण्ठे च; स विदह्यमानः सधूममिवोद्गारमुद्गिरत्यम्लान्वितं,"], "पित्त इसे कुक्षि, हृदय, उरस् और कण्ठ में जलाता है; जलन से पीड़ित वह [रोगी] धुएँ-जैसी, अम्ल-युक्त डकार निकालता है।", part=True)}

| | पित्तज | श्लेष्मज |
|---|---|---|
| Local feel | burning, hot, sweating, soft, tender to touch | स्थैर्य, गौरव, काठिन्य, deep-seated, numb |
| Systemic | ज्वर, भ्रम, thirst, dry mouth, loose stool | शीतज्वर, अरुचि, heaviness, vomiting, drowsiness, कास-श्वास-प्रतिश्याय |
| Colour | हरित-हारिद्र | श्वैत्य |

### 4.4 निचय (सान्निपातिक) गुल्म

{shloka("ni3", "१२", ["त्रिदोषहेतुलिङ्गसन्निपाते तु सान्निपातिकं गुल्ममुपदिशन्ति कुशलाः", "स विप्रतिषिद्धोपक्रमत्वादसाध्यो निचयगुल्मः"], "तीनों दोषों के हेतु और लिङ्ग एक साथ मिलने पर कुशल [वैद्य] सान्निपातिक गुल्म बताते हैं। परस्पर-विरोधी उपक्रम होने के कारण वह निचयगुल्म असाध्य है।")}

### 4.5 शोणित गुल्म

{shloka("ni3", "१३", ["शोणितगुल्मस्तु खलु स्त्रिया एव भवति न पुरुषस्य, गर्भकोष्ठार्तवागमन वैशेष्यात्"], "शोणितगुल्म केवल स्त्री को ही होता है, पुरुष को नहीं — गर्भकोष्ठ [गर्भाशय] और आर्तव के आगमन की विशेषता के कारण।", part=True)}

{shloka("ni3", "१४", ["केवलश्चास्या गुल्मः पिण्डित एव स्पन्दते, तामगर्भां गर्भिणीमित्याहुर्मूढाः"], "उसका गुल्म केवल पिण्ड रूप में ही स्पन्दन करता है [अङ्गों से नहीं]; [ऐसी] अगर्भा स्त्री को मूढ लोग गर्भिणी कहते हैं।", part=True)}

{box("mem", "शोणित गुल्म mimics pregnancy — amenorrhoea, breast milk, darkened nipples, nausea, दोहद, pedal oedema. The difference: the mass moves **as a whole** (पिण्डित एव स्पन्दते), not with limb movements as a foetus does. Charaka's चिकित्सा advises treating it only after the tenth month.")}

### 4.6 वात first

{shloka("ni3", "१६", ["सर्वेष्वपि खल्वेतेषु गुल्मेषु न कश्चिद्वातादृते सम्भवति गुल्मः"], "इन सभी गुल्मों में कोई भी गुल्म वात के बिना उत्पन्न नहीं होता।", part=True)}

{shloka("ni3", "१७", ["गुल्मिनामनिलशान्तिरुपायैः सर्वशो विधिवदाचरितव्या", "मारुते ह्यवजितेऽन्यमुदीर्णं दोषमल्पमपि कर्म निहन्यात्"], "गुल्म-रोगियों में सब उपायों से विधिपूर्वक वात की शान्ति करनी चाहिए; क्योंकि वात के जीत लिए जाने पर थोड़ा-सा कर्म भी उभरे हुए दूसरे दोष को नष्ट कर देता है।")}
""",
    infographic="""
```
            गुल्म (always वात-mediated)
 ┌──────────┬──────────┬──────────┬───────────┬───────────────┐
 वातज       पित्तज      श्लेष्मज     निचय          शोणित
 चल, size    दाह, ऊष्मा   स्थिर, गुरु   all signs      only women,
 varies      tender      hard, deep  असाध्य        mimics pregnancy
 sites: हृदय · बस्ति · पार्श्व (2) · नाभि
```""",
    clinical="""
गुल्म is a clinical picture, not one disease. Teaching correlations: वातज — gaseous distension, functional bowel disorders, intermittent obstruction; पित्तज — inflammatory masses, abscess, peptic disease with mass effect; श्लेष्मज — fibroids, cysts, slow-growing tumours; शोणित — haematometra, uterine fibroid or molar pregnancy, and the classic pseudocyesis.
Any abdominal lump needs imaging (USG/CT) and, in a woman of reproductive age, a pregnancy test before treatment.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the निदान, सम्प्राप्ति and लक्षण of the five गुल्म as per च. नि. ३.", "Describe वातज गुल्म and शोणित गुल्म."],
        short=["Sites of गुल्म", "शोणित गुल्म", "Why वात is treated first in गुल्म", "निचय गुल्म"],
        viva=["How many गुल्म?", "Why is it called गुल्म?", "In whom does शोणित गुल्म occur?", "Why is निचय गुल्म असाध्य?"],
    ),
    mistakes=[
        "Writing six sites. Charaka names **हृदय, बस्ति, पार्श्व (two), नाभि** — five places counting both sides.",
        "Treating शोणित गुल्म as pregnancy, or pregnancy as गुल्म. Charaka's own warning: 'अगर्भां गर्भिणीमित्याहुर्मूढाः'.",
        "Forgetting that every गुल्म has वात in it — the treatment rule follows from that.",
    ],
    q=[
        ("गुल्म के भेद", ["५", "७", "८", "२०"], 0, "च. नि. ३/३"),
        ("'गुल्म' नाम का कारण", ["पिण्डित होना", "शूल", "आटोप", "दाह"], 0, "च. नि. ३/७"),
        ("शोणित गुल्म", ["केवल स्त्रियों में", "केवल पुरुषों में", "बालकों में", "दोनों में"], 0, "च. नि. ३/१३"),
        ("निचय गुल्म असाध्य क्यों?", ["विप्रतिषिद्ध उपक्रम", "महात्ययिक", "अल्प औषध", "मर्म आश्रय"], 0, "च. नि. ३/१२"),
    ],
))

# ------------------------------------------------------------ Ni 4 प्रमेह निदान
NOTES.append(dict(
    sec="ni", n=4, slug="prameha-nidana", node="y2-sa2-22",
    title="प्रमेह निदान — विंशति प्रमेह (the twenty kinds of prameha)",
    unit="Cha.Ni.04 — Prameha nidana Adhyaya · term 2",
    glance="""
प्रमेह (a urinary disorder with excessive and turbid urine) comes from all three दोष, giving twenty types: 10 कफज (साध्य), 6 पित्तज (याप्य), 4 वातज (असाध्य).
The chapter opens with a general law: disease arises, is delayed, stays mild or fails to arise according to how निदान, दोष and दूष्य bind with one another (निदान-दोष-दूष्य संयोग).
In कफज प्रमेह, plentiful liquid कफ mixes first with मेद (which is abundant and loose), then with शरीर-क्लेद and मांस; the क्लेद turns into urine and blocks the मूत्रवह स्रोतस् rooted in वङ्क्षण and बस्ति.
The ten दूष्य are मेद, मांस, शरीरज क्लेद, शुक्र, शोणित, वसा, मज्जा, लसीका, रस and ओज.
Each type is named by the गुण the urine takes on; मधुमेह is the वातज type in which ओज is drawn into the urine.""",
    objectives=[
        "State the number of प्रमेह and their दोष-wise prognosis with reasons.",
        "Explain the principle of निदान-दोष-दूष्य संयोग (च. नि. ४/४).",
        "List the दूष्य of प्रमेह and describe the सम्प्राप्ति of कफज प्रमेह.",
        "Name the 10 कफज, 6 पित्तज and 4 वातज प्रमेह with the key urine feature of each.",
        "List the पूर्वरूप and उपद्रव of प्रमेह.",
    ],
    terms=[
        ("प्रमेह", "prolific, turbid urination", "च. नि. ४/३"),
        ("दूष्य", "tissue/body element that the दोष spoils", "च. नि. ४/७"),
        ("बह्वबद्ध मेद", "fat that is abundant and loose (unbound)", "च. नि. ४/७–८"),
        ("क्लेद", "body moisture; becomes urine in प्रमेह", "च. नि. ४/८"),
        ("मधुमेह", "वातज प्रमेह with astringent-sweet, pale, dry urine", "च. नि. ४/४४"),
        ("पिडका", "boils/carbuncles — शराविका, कच्छपिका", "च. नि. ४/८"),
        ("उदमेह", "watery, clear, copious urine", "च. नि. ४/१३"),
    ],
    core=f"""
### 4.1 Twenty प्रमेह

{shloka("ni4", "३", ["त्रिदोषकोपनिमित्ता विंशतिः प्रमेहा भवन्ति विकाराश्चापरेऽपरिसङ्ख्येयाः"], "तीनों दोषों के प्रकोप के कारण बीस प्रमेह होते हैं, और अन्य विकार [तो] असंख्य हैं।", part=True)}

### 4.2 निदान-दोष-दूष्य संयोग — a law for all disease

{shloka("ni4", "४", ["इह खलु निदानदोषदूष्यविशेषेभ्यो विकारविघातभावाभाव प्रतिविशेषा भवन्ति"], "निदान, दोष और दूष्य की विशेषताओं से ही विकार के उत्पन्न होने या रुकने [विघात] के भाव-अभाव में अन्तर होते हैं।", part=True)}

{box("key", "If निदान, दोष and दूष्य **do not bind**, or bind weakly or late, disease does not arise, arises late, stays mild or shows incomplete signs; if they bind strongly, the opposite. This line (च. नि. ४/४) is asked as 'Vikara vighata bhava abhava'.")}

### 4.3 दोष and दूष्य of प्रमेह

{shloka("ni4", "६–७", ["बहुद्रवः श्लेष्मा दोषविशेषः", "बह्वबद्धं मेदो मांसं शरीरजक्लेदः शुक्रं शोणितं वसा मज्जा लसीका रसश्चौजः सङ्ख्यात इति दूष्यविशेषाः"], "बहुत द्रव वाला श्लेष्मा [यहाँ] दोष-विशेष है। बहुल और अबद्ध मेद, मांस, शरीर में उत्पन्न क्लेद, शुक्र, शोणित, वसा, मज्जा, लसीका, रस और ओज — ये गिनाए गए दूष्य-विशेष हैं।")}

### 4.4 सम्प्राप्ति of कफज प्रमेह

{shloka("ni4", "८", ["स प्रकुपितः क्षिप्रमेव शरीरे विसृप्तिं लभते, शरीरशैथिल्यात्; स विसर्पञ्शरीरे मेदसैवादितो मिश्रीभावं गच्छति,"], "वह प्रकुपित [कफ] शरीर की शिथिलता के कारण शीघ्र ही शरीर में फैल जाता है; फैलता हुआ वह पहले मेद के साथ ही मिल जाता है।", part=True)}

```
कफ-प्रकोपक आहार/विहार → बहुद्रव कफ → शरीरशैथिल्य से फैलाव
  → पहले मेद से मिश्रण (मेद बह्वबद्ध, समान गुण)
  → शरीर-क्लेद + मांस से संसर्ग → मांस-दोष से पूतिमांस पिडका
  → क्लेद मूत्र रूप में परिणत → वङ्क्षण-बस्ति मूल वाले मूत्रवह स्रोतस् के मुख में अवरोध → प्रमेह
```

### 4.5 कफज — दश प्रमेह, साध्य

{shloka("ni4", "१०", ["ते तु खल्विमे दश प्रमेहा नामविशेषेण भवन्ति; तद्यथा- उदकमेहश्च, इक्षुवालिकारसमेहश्च, सान्द्रमेहश्च, सान्द्रप्रसादमेहश्च, शुक्लमेहश्च, शुक्रमेहश्च, शीतमेहश्च, सिकतामेहश्च, शनैर्मेहश्च, आलालमेहश्चेति"], "ये दस प्रमेह नाम-भेद से हैं — उदकमेह, इक्षुवालिकारसमेह, सान्द्रमेह, सान्द्रप्रसादमेह, शुक्लमेह, शुक्रमेह, शीतमेह, सिकतामेह, शनैर्मेह और आलालमेह।")}

{shloka("ni4", "११", ["ते दश प्रमेहाः साध्याः; समानगुणमेदःस्थानकत्वात्, कफस्य प्राधान्यात्, समक्रियत्वाच्च"], "वे दस प्रमेह साध्य हैं — क्योंकि [दोष और] मेद-स्थान समान गुण वाले हैं, कफ प्रधान है, और [दोष-दूष्य की] चिकित्सा समान है।")}

{shloka("ni4", "१३", ["अच्छं बहु सितं शीतं निर्गन्धमुदकोपमम्", "श्लेष्मकोपान्नरो मूत्रमुदमेही प्रमेहति"], "कफ के प्रकोप से उदकमेह का रोगी स्वच्छ, अधिक, श्वेत, शीतल, गन्धरहित और जल-जैसा मूत्र त्याग करता है।")}

### 4.6 पित्तज — षट् प्रमेह, याप्य; वातज — चतुर प्रमेह, असाध्य

{shloka("ni4", "२७", ["सर्व एव ते याप्याः संसृष्टदोषमेदःस्थानत्वाद्विरुद्धोपक्रमत्वाच्चेति"], "वे [छह पित्तज प्रमेह] सभी याप्य हैं — क्योंकि [पित्त दोष और] मेद-स्थान [भिन्न गुणों से] संसृष्ट हैं और उपक्रम परस्पर-विरोधी है।")}

{shloka("ni4", "३८–३९", ["इमांश्चतुरः प्रमेहान् वातजानसाध्यानाचक्षते भिषजः, महात्ययिकत्वाद्विरुद्धोपक्रमत्वाच्चेति", "तेषामपि पूर्ववद्गुणविशेषेण नामविशेषा भवन्ति; तद्यथा- वसामेहश्च, मज्जमेहश्च, हस्तिमेहश्च, मधुमेहश्चेति"], "इन चार वातज प्रमेहों को वैद्य असाध्य कहते हैं — क्योंकि ये महात्ययिक [शीघ्र प्राणघातक] हैं और इनका उपक्रम विरुद्ध है। इनके भी पहले की तरह गुण-विशेष से नाम हैं — वसामेह, मज्जमेह, हस्तिमेह और मधुमेह।")}

{shloka("ni4", "४४", ["कषायमधुरं पाण्डु रूक्षं मेहति यो नरः", "वातकोपादसाध्यं तं प्रतीयान्मधुमेहिनम्"], "जो मनुष्य कषाय-मधुर, पाण्डु वर्ण और रूक्ष मूत्र त्यागता है, उसे वात-प्रकोप से [हुआ] असाध्य मधुमेही जानें।")}

| दोष | Names | Prognosis | Reason |
|---|---|---|---|
| कफ (10) | उदक, इक्षुवालिका, सान्द्र, सान्द्रप्रसाद, शुक्ल, शुक्र, शीत, सिकता, शनैः, आलाल | साध्य | समगुण, कफ-प्राधान्य, समक्रिया |
| पित्त (6) | क्षार, काल, नील, लोहित, माञ्जिष्ठ, हारिद्र | याप्य | संसृष्ट दोष-मेद, विरुद्धोपक्रम |
| वात (4) | वसा, मज्जा, हस्ति, मधु | असाध्य | महात्ययिक, विरुद्धोपक्रम |

### 4.7 पूर्वरूप and the patient at risk

{shloka("ni4", "४७", ["जटिलीभावं केशेषु, माधुर्यमास्यस्य, करपादयोः सुप्तता दाहौ, मुखतालुकण्ठशोषं, पिपासाम्, आलस्यं, मलं काये, कायच्छिद्रेषूपदेहं, परिदाहं सुप्ततां चाङ्गेषु, षट्पदपिपीलिकाभिश्च शरीरमूत्राभिसरणं"], "बालों का जटिल [उलझ] जाना, मुख में मधुरता, हाथ-पैरों में सुन्नता और जलन, मुख-तालु-कण्ठ का सूखना, प्यास, आलस्य, शरीर पर मैल, शरीर के छिद्रों में लेप-सा जमना, अङ्गों में जलन और सुन्नता, शरीर और मूत्र की ओर भौंरों और चींटियों का आना ...", part=True)}

{shloka("ni4", "५०–५१", ["गृध्नुमभ्यवहार्येषु स्नानचङ्क्रमणद्विषम्", "प्रमेहः क्षिप्रमभ्येति नीडद्रुममिवाण्डजः", "मन्दोत्साहमतिस्थूलमतिस्निग्धं महाशनम्", "मृत्युः प्रमेहरूपेण क्षिप्रमादाय गच्छति"], "जो भोजन में लोलुप है और स्नान व टहलने से द्वेष करता है, उसके पास प्रमेह वैसे ही शीघ्र आता है जैसे पक्षी अपने घोंसले वाले वृक्ष पर। मन्द उत्साह वाले, अति स्थूल, अति स्निग्ध और बहुत खाने वाले को मृत्यु प्रमेह के रूप में शीघ्र ले जाती है।")}
""",
    infographic="""
```
विंशति प्रमेह  =  10 कफज (साध्य)  +  6 पित्तज (याप्य)  +  4 वातज (असाध्य)
                  "10-6-4  →  साध्य-याप्य-असाध्य"
मधुमेह = वातज · ओज urine में · कषाय-मधुर, पाण्डु, रूक्ष मूत्र
```""",
    clinical="""
प्रमेह is wider than diabetes mellitus: it includes polyuric and turbid-urine states such as diabetes insipidus (उदकमेह — copious clear urine), chyluria (आलालमेह/शुक्लमेह), phosphaturia/crystalluria (सिकतामेह), haematuria (लोहितमेह) and others. मधुमेह, with ants drawn to the urine, corresponds most closely to diabetes mellitus.
The risk profile in verses ५०–५१ — gluttony, sedentary habits, obesity — matches modern type 2 diabetes risk factors, and the पिडका (carbuncles) match diabetic skin infections.
Diagnosis needs blood glucose/HbA1c and urine tests; insulin-dependent and uncontrolled diabetes must stay under medical care.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the निदान, सम्प्राप्ति and classification of प्रमेह as per च. नि. ४.", "Explain निदान-दोष-दूष्य संयोग and its role in disease causation with reference to प्रमेह."],
        short=["दूष्य of प्रमेह", "Ten कफज प्रमेह", "मधुमेह (च. नि. ४)", "पूर्वरूप of प्रमेह", "Prognosis of प्रमेह by दोष"],
        viva=["How many प्रमेह?", "Why are कफज प्रमेह साध्य?", "Which दूष्य is first mixed with कफ?", "Roots of मूत्रवह स्रोतस् mentioned here?", "Simile of the bird and the tree?"],
    ),
    mistakes=[
        "Counting दूष्य as seven धातु. Charaka lists **ten** — मेद, मांस, क्लेद, शुक्र, शोणित, वसा, मज्जा, लसीका, रस, ओज.",
        "Equating every प्रमेह with diabetes mellitus. Only मधुमेह is the close match.",
        "Saying पित्तज प्रमेह are असाध्य — they are **याप्य**; the four वातज are असाध्य.",
    ],
    q=[
        ("प्रमेह की कुल संख्या", ["२०", "१०", "८", "७"], 0, "च. नि. ४/३"),
        ("पित्तज प्रमेह", ["याप्य", "साध्य", "असाध्य", "सुखसाध्य"], 0, "च. नि. ४/२७"),
        ("कफ सबसे पहले किस दूष्य से मिलता है?", ["मेद", "मांस", "रक्त", "शुक्र"], 0, "च. नि. ४/८"),
        ("मधुमेह किस दोष से?", ["वात", "पित्त", "कफ", "रक्त"], 0, "च. नि. ४/४४"),
    ],
))

# ------------------------------------------------------------ Ni 5 कुष्ठ निदान
NOTES.append(dict(
    sec="ni", n=5, slug="kushtha-nidana", node="y2-sa2-23",
    title="कुष्ठ निदान — सप्त द्रव्य और सप्त महाकुष्ठ (seven factors and seven major skin diseases)",
    unit="Cha.Ni.05 — Kushta nidana Adhyaya · term 2",
    glance="""
कुष्ठ (chronic skin disease) is always built from seven द्रव्य (factors): the three दोष, aggravated, and four दूष्य — त्वक्, मांस, शोणित, लसीका.
No कुष्ठ comes from one दोष alone; the share of each दोष, the site and the stage give seven, eighteen or countless forms.
Here Charaka describes the seven (महा)कुष्ठ: कपाल (वात), औदुम्बर (पित्त), मण्डल (कफ), ऋष्यजिह्व (वात-पित्त), पुण्डरीक (पित्त-कफ), सिध्म (कफ-वात) and काकणक (all three, असाध्य).
Causes are mostly dietary incompatibility and wrong regimen, plus sin against the good (पाप कर्म).
The closing simile: a young tree is cut with little effort, a grown one only with great effort — treat a disease while it is तरुण.""",
    objectives=[
        "List the सप्त द्रव्य of कुष्ठ and explain why कुष्ठ is never एकदोषज.",
        "Name the seven कुष्ठ described here with their दोष.",
        "Recall the main निदान and पूर्वरूप of कुष्ठ.",
        "Describe the distinguishing लक्षण of each of the seven कुष्ठ.",
        "Explain साध्यासाध्यता and the importance of early treatment.",
    ],
    terms=[
        ("कुष्ठ", "chronic skin disease (that which spoils the body)", "च. नि. ५/३"),
        ("सप्त द्रव्य", "3 दोष + त्वक्, मांस, शोणित, लसीका", "च. नि. ५/३"),
        ("लसीका", "watery body fluid, serous exudate", "च. नि. ५/३"),
        ("कपाल", "वातज कुष्ठ — like a broken pot-shard", "च. नि. ५/५, ८"),
        ("औदुम्बर", "पित्तज कुष्ठ — colour of ripe fig", "च. नि. ५/८"),
        ("काकणक", "त्रिदोषज कुष्ठ — red-black like गुञ्जा seed; असाध्य", "च. नि. ५/८"),
        ("विरुद्ध आहार", "incompatible food", "च. नि. ५/६"),
    ],
    core=f"""
### 4.1 सप्त द्रव्य — the seven factors

{shloka("ni5", "३", ["सप्त द्रव्याणि कुष्ठानां प्रकृतिर्विकृतिमापन्नानि भवन्ति", "तद्यथा- त्रयो दोषा वातपित्तश्लेष्माणः प्रकोपणविकृताः, दूष्याश्च शरीरधातवस्त्वङ्मांसशोणितलसीकाश्चतुर्धा दोषोपघातविकृता इति"], "विकृत हुए सात द्रव्य कुष्ठों की प्रकृति [मूल कारण] हैं — प्रकोपक कारणों से विकृत तीन दोष वात, पित्त, श्लेष्मा; और दोषों के उपघात से विकृत चार दूष्य शरीर-धातु — त्वक्, मांस, शोणित और लसीका।")}

{shloka("ni5", "४", ["न च किञ्चिदस्ति कुष्ठमेकदोषप्रकोपनिमित्तम्,", "स सप्तविधोऽष्टादशविधोऽपरिसङ्ख्येयविधो वा भवति"], "कोई भी कुष्ठ एक ही दोष के प्रकोप से नहीं होता ... वह सात प्रकार का, अठारह प्रकार का या असंख्य प्रकार का होता है।", part=True)}

### 4.2 Seven कुष्ठ by दोष

{shloka("ni5", "५", ["इह वातादिषु त्रिषु प्रकुपितेषु त्वगादींश्चतुरः प्रदूषयत्सु वातेऽधिकतरे कपालकुष्ठमभिनिर्वर्तते, पित्ते त्वौदुम्बरं, श्लेष्मणि मण्डलकुष्ठं, वातपित्तयोरृष्यजिह्वं, पित्तश्लेष्मणोः पुण्डरीकं, श्लेष्ममारुतयोःसिध्मकुष्ठं, सर्वदोषाभिवृद्धौ काकणकमभिनिर्वर्तते;"], "वात आदि तीनों के प्रकुपित होकर त्वक् आदि चारों को दूषित करने पर — वात अधिक हो तो कपालकुष्ठ, पित्त अधिक हो तो औदुम्बर, श्लेष्मा अधिक हो तो मण्डलकुष्ठ, वात-पित्त में ऋष्यजिह्व, पित्त-श्लेष्मा में पुण्डरीक, श्लेष्मा-वात में सिध्मकुष्ठ, और सब दोषों की वृद्धि में काकणक उत्पन्न होता है।", part=True)}

| कुष्ठ | Dominant दोष | Key feature (च. नि. ५/८) |
|---|---|---|
| कपाल | वात | dry, rough, reddish-black like a pot-shard; thin edges, little itch or pus, spreads fast |
| औदुम्बर | पित्त | copper-red like ripe fig, thick, pus and blood, burning, ripens |
| मण्डल | कफ | unctuous, heavy, raised, round, white-red, stable, much itching and sticky discharge |
| ऋष्यजिह्व | वात-पित्त | rough, red, long-oval like an antelope's tongue, pricking pain |
| पुण्डरीक | पित्त-कफ | white with red margins like a lotus petal, raised, discharge |
| सिध्म | कफ-वात | white-red, thin outside, like a gourd flower (अलाबु पुष्प), little pain |
| काकणक | त्रिदोष | red-black like काकणन्तिका (गुञ्जा) seed, all signs — असाध्य |

### 4.3 निदान and पूर्वरूप

{shloka("ni5", "६", ["शीतोष्णव्यत्यासमनानुपूर्व्योपसेवमानस्य", "मधुफाणितमत्स्यलकुचमूलककाकमाचीः सततमतिमात्रमजीर्णे च समश्नतः, चिलिचिमं च पयसा"], "शीत और उष्ण का क्रमहीन उलट-फेर करके सेवन करने वाले ... मधु, फाणित, मत्स्य, लकुच, मूलक, काकमाची को लगातार, अधिक मात्रा में और अजीर्ण में खाने वाले, और चिलिचिम [मछली] को दूध के साथ [खाने वाले के कुष्ठ होता है]।", part=True)}

{shloka("ni5", "७", ["अस्वेदनमतिस्वेदनं पारुष्यमतिश्लक्ष्णता वैवर्ण्यं कण्डूर्निस्तोदः सुप्तता परिदाहः परिहर्षो लोमहर्षः"], "पसीना न आना या अधिक आना, त्वचा का खुरदरापन या अति चिकनापन, वर्ण-विकृति, खुजली, सुई चुभने-सी पीड़ा, सुन्नता, जलन, झुनझुनी और रोमाञ्च [कुष्ठ के पूर्वरूप हैं]।", part=True)}

### 4.4 साध्यासाध्यता

{shloka("ni5", "९", ["साध्यानि हि षट् काकणकवर्ज्यान्यचिकित्स्यमानान्यपचारतो वा दोषैरभिष्यन्दमानान्यसाध्यतामुपयान्ति"], "काकणक को छोड़ बाकी छह साध्य [कुष्ठ] भी चिकित्सा न होने पर या अपचार से दोषों द्वारा अभिष्यन्दित होकर असाध्य हो जाते हैं।", part=True)}

{shloka("ni5", "१४–१५", ["यथा ह्यल्पेन यत्नेन छिद्यते तरुणस्तरुः", "स एवातिप्रवृद्धस्तु छिद्यतेऽतिप्रयत्नतः", "एवमेव विकारोऽपि तरुणः साध्यते सुखम्", "विवृद्धः साध्यते कृच्छ्रादसाध्यो वाऽपि जायते"], "जैसे नया पेड़ थोड़े यत्न से काटा जाता है, पर वही बहुत बढ़ जाने पर बड़े प्रयत्न से कटता है; वैसे ही विकार भी नया होने पर सुख से ठीक होता है, बढ़ जाने पर कठिनाई से ठीक होता है या असाध्य हो जाता है।")}
""",
    infographic="""
```
सप्त द्रव्य = वात + पित्त + कफ  ×  त्वक् + मांस + शोणित + लसीका
  वात → कपाल    पित्त → औदुम्बर    कफ → मण्डल
  वात+पित्त → ऋष्यजिह्व   पित्त+कफ → पुण्डरीक   कफ+वात → सिध्म
  त्रिदोष → काकणक (असाध्य)
```""",
    clinical="""
'कुष्ठ' is the whole group of chronic skin diseases, not only leprosy. Teaching correlations offered in many textbooks: मण्डल — plaque psoriasis or tinea; सिध्म — pityriasis versicolor; पुण्डरीक — psoriasis/eczematous plaques; कपाल — dry scaly lesions such as ichthyotic or psoriatic plaques; काकणक — necrotic or malignant lesions; sensory loss among the पूर्वरूप (सुप्तता) recalls Hansen's disease.
These are approximate. A patch with loss of sensation needs a leprosy work-up; a non-healing or changing lesion needs biopsy.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe सप्त द्रव्य, निदान, पूर्वरूप and the seven कुष्ठ as per च. नि. ५."],
        short=["सप्त द्रव्य of कुष्ठ", "काकणक कुष्ठ", "पूर्वरूप of कुष्ठ", "Simile of the young tree"],
        viva=["Which दूष्य in कुष्ठ?", "Can कुष्ठ be एकदोषज?", "दोष of ऋष्यजिह्व?", "Which कुष्ठ is असाध्य?", "Total types — 7 or 18?"],
    ),
    mistakes=[
        "Writing seven धातु as the दूष्य. In कुष्ठ there are only **four** — त्वक्, मांस, शोणित, लसीका.",
        "Assigning one दोष to a कुष्ठ as if the others are absent. All three दोष are present; the name follows the **dominant** one.",
        "Reading कुष्ठ as leprosy alone.",
    ],
    q=[
        ("कुष्ठ के सप्त द्रव्यों में दूष्य", ["त्वक्, मांस, शोणित, लसीका", "रस, रक्त, मांस, मेद", "मेद, अस्थि, मज्जा, शुक्र", "त्वक्, रक्त, मेद, स्नायु"], 0, "च. नि. ५/३"),
        ("औदुम्बर कुष्ठ में प्रधान दोष", ["पित्त", "वात", "कफ", "त्रिदोष"], 0, "च. नि. ५/५"),
        ("असाध्य कुष्ठ", ["काकणक", "मण्डल", "सिध्म", "पुण्डरीक"], 0, "च. नि. ५/८"),
        ("सिध्म कुष्ठ के दोष", ["कफ-वात", "वात-पित्त", "पित्त-कफ", "पित्त"], 0, "च. नि. ५/५"),
    ],
))

# ------------------------------------------------------------ Ni 6 शोष निदान
NOTES.append(dict(
    sec="ni", n=6, slug="shosha-nidana", node="y2-sa2-24",
    title="शोष निदान — चार आयतन और राजयक्ष्मा (four causes of wasting disease)",
    unit="Cha.Ni.06 — Shosha nidana Adhyaya · term 2",
    glance="""
शोष (wasting disease), also called राजयक्ष्मा, has four आयतन (causes): साहस (overstrain), सन्धारण (suppression of urges), क्षय (depletion — of रस by grief and fasting, or of शुक्र by excess sex) and विषमाशन (irregular eating).
Each cause aggravates the दोष; वात leads, takes कफ and पित्त with it and moves up, down and sideways, producing cough, haemoptysis, fever and the slow drying of the body.
It is called राजयक्ष्मा because it is the hardest of all diseases, or because it first struck सोम, king of the stars.
Its eleven रूप (signs) are fixed exam material; prognosis depends far more on the patient's strength (बल, मांस, शोणित) than on how many signs are present.
The moral of the chapter: act within your strength, protect the body above all, and guard शुक्र, the final product of food.""",
    objectives=[
        "Name the four आयतन of शोष and describe the सम्प्राप्ति of each.",
        "Explain the निरुक्ति of राजयक्ष्मा.",
        "List the पूर्वरूप and the एकादश रूप.",
        "State the प्रोग्नोसिस rule based on बल-मांस-शोणित.",
        "Quote the health maxims of this chapter (साहस वर्जन, शरीर रक्षण, शुक्र रक्षण, हिताशी-मिताशी).",
    ],
    terms=[
        ("शोष", "wasting, drying up of the body", "च. नि. ६/३"),
        ("राजयक्ष्मा", "king of diseases; consumption", "च. नि. ६/१२"),
        ("साहस", "rash overstrain beyond one's strength", "च. नि. ६/४"),
        ("सन्धारण", "suppression of natural urges", "च. नि. ६/६"),
        ("क्षय", "depletion of रस or शुक्र", "च. नि. ६/८"),
        ("विषमाशन", "eating against the rules of quantity, time and kind", "च. नि. ६/१०"),
        ("उरःक्षत", "chest injury", "च. नि. ६/४"),
        ("अरिष्ट", "fatal sign", "च. नि. ६/१६"),
    ],
    core=f"""
### 4.1 चार आयतन

{shloka("ni6", "३", ["इह खलु चत्वारि शोषस्यायतनानि भवन्ति", "तद्यथा- साहसं सन्धारणं क्षयो विषमाशनमिति"], "शोष के चार आयतन [कारण] होते हैं — साहस, सन्धारण, क्षय और विषमाशन।")}

### 4.2 साहस — overstrain

Wrestling a stronger man, drawing a very heavy bow, talking too much, carrying great loads, swimming far, hard massage, running long distances or being struck — the chest is injured (उरः क्षण्यते), वात enters the injured chest and drags कफ and पित्त in all directions; cough with blood follows and the patient slowly dries up.

{shloka("ni6", "४", ["बलसमाधानं हि शरीरं, शरीरमूलश्च पुरुष इति"], "शरीर बल पर टिका है, और पुरुष [का अस्तित्व] शरीर पर आधारित है।", part=True)}

{shloka("ni6", "५", ["साहसं वर्जयेत् कर्म रक्षञ्जीवितमात्मनः", "जीवन् हि पुरुषस्त्विष्टं कर्मणः फलमश्नुते"], "अपने जीवन की रक्षा करता हुआ मनुष्य साहस [शक्ति से अधिक] वाले कर्म का त्याग करे; क्योंकि जीवित रहने पर ही पुरुष कर्म का इष्ट फल भोगता है।")}

### 4.3 सन्धारण — suppressing urges

Out of fear, shyness or disgust in the presence of the king, master, teacher, an assembly or women, a person holds back flatus, urine and stool; वात is provoked, raises पित्त and कफ, and produces pain, cough, dyspnoea, fever and hoarseness.

{shloka("ni6", "७", ["सर्वमन्यत् परित्यज्य शरीरमनुपालयेत्", "तदभावे हि भावानां सर्वाभावः शरीरिणाम्"], "अन्य सब छोड़कर [भी] शरीर का पालन करे; क्योंकि उस [शरीर] के न रहने पर देहधारियों के लिए सब भावों का अभाव हो जाता है।")}

### 4.4 क्षय — depletion of रस or शुक्र

{shloka("ni6", "८", ["तदा तस्य हृदयस्थायी रसः क्षयमुपैति; स तस्योपक्षयाच्छोषं प्राप्नोति, अप्रतीकाराच्चानुबध्यते यक्ष्मणा"], "तब उसका हृदय में स्थित रस क्षीण हो जाता है; उसके क्षय से वह शोष को प्राप्त होता है, और प्रतिकार न करने पर यक्ष्मा से ग्रस्त हो जाता है।", part=True)}

{shloka("ni6", "९", ["आहारस्य परं धाम शुक्रं तद्रक्ष्यमात्मनः", "क्षयो ह्यस्य बहून् रोगान् मरणं वा नियच्छति"], "शुक्र आहार का परम धाम [अन्तिम सार] है, अतः उसकी रक्षा करनी चाहिए; उसका क्षय अनेक रोगों या मृत्यु को ले आता है।")}

{box("key", "Two क्षय routes: **रस-क्षय** (grief, worry, jealousy, fear, anger, dry food, fasting — रस in the heart wastes) and **शुक्र-क्षय** (excess sex — when शुक्र runs out, blood flows by the शुक्र route, joints loosen, वात rises). This is the अनुलोम vs प्रतिलोम क्षय idea taught in चिकित्सा ८.")}

### 4.5 विषमाशन

{shloka("ni6", "११", ["हिताशी स्यान्मिताशी स्यात् कालभोजी जितेन्द्रियः", "पश्यन् रोगान् बहून् कष्टान् बुद्धिमान् विषमाशनात्"], "विषमाशन से होने वाले अनेक कष्टदायक रोगों को देखकर बुद्धिमान् व्यक्ति हितकर खाने वाला, परिमित खाने वाला, समय पर खाने वाला और इन्द्रियों को जीतने वाला बने।")}

### 4.6 राजयक्ष्मा — name, पूर्वरूप and एकादश रूप

{shloka("ni6", "१२", ["तं सर्वरोगाणां कष्टतमत्वाद्राजयक्ष्माणमाचक्षते भिषजः;", "यस्माद्वा पूर्वमासीद्भगवतः सोमस्योडुराजस्य तस्माद्राजयक्ष्मेति"], "सब रोगों में सबसे अधिक कष्टदायक होने के कारण वैद्य उसे राजयक्ष्मा कहते हैं; अथवा क्योंकि यह पहले नक्षत्रों के राजा भगवान् सोम को हुआ था, इसलिए [इसका नाम] राजयक्ष्मा है।", part=True)}

{shloka("ni6", "१४", ["अत ऊर्ध्वमेकादश रूपाणि तस्य भवन्ति; तद्यथा- शिरसः परिपूर्णत्वं, कासः, श्वासः, स्वरभेदः, श्लेष्मणश्छर्दनं, शोणितष्ठीवनं, पार्श्वसंरोजनम्, अंसावमर्दः, ज्वरः, अतीसारः, अरोचकश्चेति"], "इसके बाद उसके ग्यारह रूप होते हैं — सिर का भरा-सा लगना, कास, श्वास, स्वरभेद, कफ की छर्दि, रक्त थूकना, पार्श्वों में पीड़ा, कन्धों का टूटना-सा, ज्वर, अतिसार और अरुचि।")}

{box("mem", "पूर्वरूप worth remembering: frequent sneezing and coryza, sweet taste, aversion to food, finding faults in clean vessels, water and food, and dreams of dry, burnt places, lizards, peacocks, monkeys, and climbing heaps of hair, bones and ash.")}

### 4.7 Prognosis — strength over signs

{shloka("ni6", "१५", ["तत्रापरिक्षीणबलमांसशोणितो बलवानजातारिष्टः सर्वैरपि शोषलिङ्गैरुपद्रुतः साध्यो ज्ञेयः"], "जिसका बल, मांस और शोणित क्षीण नहीं हुआ है, जो बलवान है और जिसमें अरिष्ट लक्षण उत्पन्न नहीं हुए हैं, वह शोष के सब लिङ्गों से पीड़ित होने पर भी साध्य जानना चाहिए।", part=True)}
""",
    infographic="""
```
शोष के ४ आयतन
 साहस ──► उरःक्षत ──► वात + कफ + पित्त ──┐
 सन्धारण ──► वात-प्रकोप ───────────────────┤
 क्षय ──► रस-क्षय / शुक्र-क्षय ──────────────┼──► त्रिदोष → एकादश रूप → शोष / राजयक्ष्मा
 विषमाशन ──► स्रोतोमुख-रोध, मल ही बनता है, धातु नहीं ┘
```""",
    clinical="""
राजयक्ष्मा's picture — chronic cough, haemoptysis, evening fever, weight loss, chest pain, hoarseness, anorexia and diarrhoea — closely resembles pulmonary tuberculosis, and the dependence of outcome on nutrition matches modern TB care. It also covers other wasting states: cancer cachexia, chronic malnutrition, HIV wasting.
Cough for more than two weeks, haemoptysis or unexplained weight loss needs sputum testing and chest X-ray; TB is notifiable and needs a full course of anti-tubercular treatment under national programme guidelines.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the four आयतन of शोष with their सम्प्राप्ति (च. नि. ६).", "Describe राजयक्ष्मा — निरुक्ति, पूर्वरूप, रूप and साध्यासाध्यता."],
        short=["एकादश रूप of राजयक्ष्मा", "साहस as a cause of शोष", "Why is it called राजयक्ष्मा?", "शुक्र-क्षय सम्प्राप्ति"],
        viva=["Four causes of शोष?", "Who suffered राजयक्ष्मा first?", "Which रस is depleted in क्षयज शोष?", "Is a strong patient with all signs साध्य?"],
    ),
    mistakes=[
        "Listing षड् रूप or त्रि रूप here. **This chapter gives eleven रूप**; the six/three-sign versions are from चिकित्सा ८.",
        "Writing क्षय as only धातु-क्षय. Charaka gives two concrete routes — **रस-क्षय** and **शुक्र-क्षय**.",
        "Judging prognosis by the count of signs. Charaka says a strong patient with all the signs is साध्य, while a weak one with few signs may not be.",
    ],
    q=[
        ("शोष के आयतन", ["साहस, सन्धारण, क्षय, विषमाशन", "वात, पित्त, कफ, रक्त", "आहार, विहार, काल, कर्म", "अभिघात, विष, भूत, शाप"], 0, "च. नि. ६/३"),
        ("राजयक्ष्मा के रूपों की संख्या (च. नि. ६)", ["११", "६", "३", "८"], 0, "च. नि. ६/१४"),
        ("'आहारस्य परं धाम'", ["शुक्र", "रस", "ओज", "मज्जा"], 0, "च. नि. ६/९"),
        ("राजयक्ष्मा सबसे पहले किसे हुआ?", ["सोम (चन्द्र)", "दक्ष", "इन्द्र", "रुद्र"], 0, "च. नि. ६/१२"),
    ],
))

# ------------------------------------------------------------ Ni 7 उन्माद निदान
NOTES.append(dict(
    sec="ni", n=7, slug="unmada-nidana", node="y2-sa2-25",
    title="उन्माद निदान — पञ्चविध उन्माद और प्रज्ञापराध (five kinds of insanity)",
    unit="Cha.Ni.07 — Unmada nidana Adhyaya · term 2",
    glance="""
उन्माद (psychosis, derangement of mind) is of five kinds: वातज, पित्तज, कफज, सान्निपातिक and आगन्तुज.
It is defined by derangement (विभ्रम) of eight mental functions: मन, बुद्धि, संज्ञा, ज्ञान, स्मृति, भक्ति, शील, चेष्टा and आचार.
दोषज उन्माद arises quickly in the timid, those of weak सत्त्व and heavy दोष, who eat unclean, incompatible food and misuse therapies.
आगन्तुज उन्माद is attributed to देव, ऋषि, पितृ, गन्धर्व, यक्ष, राक्षस, पिशाच and गुरु, each with its own mode of approach and purpose (हिंसा, रति, अभ्यर्चन); yet its root cause is प्रज्ञापराध.
Charaka's closing verses remove fatalism: gods and demons do not afflict an untroubled person — one should see oneself as the doer of one's own joy and sorrow.""",
    objectives=[
        "Name the five उन्माद and define उन्माद with the eight mental factors.",
        "List the causes and पूर्वरूप of दोषज उन्माद.",
        "Differentiate वातज, पित्तज and कफज उन्माद.",
        "Describe आगन्तुज उन्माद — the role of प्रज्ञापराध, the आरम्भ विशेष and the three प्रयोजन.",
        "State the treatments (युक्तिव्यपाश्रय and दैवव्यपाश्रय) and the closing teaching on self-responsibility.",
    ],
    terms=[
        ("उन्माद", "derangement of mind, psychosis", "च. नि. ७/५"),
        ("उपक्लिष्ट सत्त्व", "weak, troubled mind", "च. नि. ७/४"),
        ("विभ्रम", "derangement, confusion", "च. नि. ७/५"),
        ("आगन्तुज", "exogenous — attributed to external agents", "च. नि. ७/१०"),
        ("प्रज्ञापराध", "error of intellect, wilful wrong action", "च. नि. ७/१०"),
        ("भूत", "spirit/agent believed to cause आगन्तुज उन्माद", "च. नि. ७/१२"),
        ("दैवव्यपाश्रय", "spiritual/faith-based therapy (मन्त्र, मणि, बलि, होम...)", "च. नि. ७/१६"),
    ],
    core=f"""
### 4.1 Types and definition

{shloka("ni7", "३", ["इह खलु पञ्चोन्मादा भवन्ति", "तद्यथा- वातपित्तकफसन्निपातागन्तुनिमित्ताः"], "उन्माद पाँच होते हैं — वात, पित्त, कफ, सन्निपात और आगन्तु से उत्पन्न।")}

{shloka("ni7", "५", ["उन्मादं पुनर्मनोबुद्धिसञ्ज्ञाज्ञानस्मृतिभक्तिशीलचेष्टाचारविभ्रमं विद्यात्"], "मन, बुद्धि, संज्ञा, ज्ञान, स्मृति, भक्ति [रुचि], शील, चेष्टा और आचार के विभ्रम को उन्माद जानें।")}

{box("mem", "Eight-plus-one factors of उन्माद: **मन · बुद्धि · संज्ञा · ज्ञान · स्मृति · भक्ति · शील · चेष्टा · आचार**. Compare अपस्मार (च. नि. ८/५), defined by only स्मृति, बुद्धि, सत्त्व.")}

### 4.2 Who gets दोषज उन्माद

{shloka("ni7", "४", ["तद्यथा- भीरूणामुपक्लिष्टसत्त्वानामुत्सन्नदोषाणां समलविकृतोपहितान्यनुचितान्याहारजातानि वैषम्ययुक्तेनोपयोगविधिनोपयुञ्जानानां"], "जैसे — डरपोक, क्लेशयुक्त मन वाले, बढ़े हुए दोष वाले, मल-युक्त, विकृत और अनुचित आहारों को विषम विधि से खाने वाले [लोगों में दोषज उन्माद शीघ्र होता है] ...", part=True)}

{shloka("ni7", "६", ["शिरसः शून्यता, चक्षुषोराकुलता, स्वनः कर्णयोः, उच्छ्वासस्याधिक्यम्, आस्यसंस्रवणम्, अनन्नाभिलाषारोचकाविपाकाः, हृद्ग्रहः,"], "[पूर्वरूप:] सिर में शून्यता, आँखों की व्याकुलता, कानों में आवाज़, उच्छ्वास का अधिक होना, मुख से स्राव, भोजन की इच्छा न होना, अरुचि, अपच, हृदय में जकड़न ...", part=True)}

| | वातज | पित्तज | कफज |
|---|---|---|---|
| Activity | constant wandering, sudden jerks of eyes, brows, lips, jaw, limbs | rage, violence with weapons, stones, fists | stays in one place, silence, little movement |
| Speech | incessant irrelevant talk, laughing, singing out of place | abuse, anger | silent |
| Body | emaciation, roughness, red eyes | seeks shade, cold water and food; heat; yellow-green eyes | salivation, nasal discharge, oedema of face, white sticky eyes, likes solitude and sleep, dislikes cleanliness |

### 4.3 आगन्तुज उन्माद — cause is प्रज्ञापराध

{shloka("ni7", "१०", ["तस्य च हेतुः प्रज्ञापराध एवेति भगवान् पुनर्वसुरात्रेयः"], "और उसका [मूल] हेतु प्रज्ञापराध ही है — ऐसा भगवान् पुनर्वसु आत्रेय [कहते हैं]।", part=True)}

{shloka("ni7", "१२", ["अवलोकयन्तो देवा जनयन्त्युन्मादं,गुरुवृद्धसिद्धमहर्षयोऽभिशपन्तः , पितरो दर्शयन्त: स्पृशन्तो गन्धर्वाः, समाविशन्तो यक्षाः राक्षस्त्वात्मगन्धमाघ्रापयन्तः, पिशाचाः पुनरारुह्य वाहयन्तः"], "देवता [केवल] देखकर उन्माद उत्पन्न करते हैं; गुरु, वृद्ध, सिद्ध और महर्षि शाप देकर; पितर [अपना रूप] दिखाकर; गन्धर्व स्पर्श करके; यक्ष [शरीर में] प्रवेश करके; राक्षस अपनी गन्ध सुँघाकर; और पिशाच [व्यक्ति पर] चढ़कर उसे चलाते हुए।", part=True)}

{shloka("ni7", "१५", ["त्रिविधं तु खलु उन्मादकराणां भूतानामुन्मादने प्रयोजनं भवति; तद्यथा- हिंसा, रतिः, अभ्यर्चनं चेति"], "उन्माद करने वाले भूतों का उन्माद उत्पन्न करने में तीन प्रकार का प्रयोजन होता है — हिंसा, रति [क्रीडा] और अभ्यर्चन [पूजा पाने की इच्छा]।", part=True)}

{box("key", "आगन्तुज उन्माद signs (च. नि. ७/१३): **superhuman strength, valour, memory and speech**, and an irregular time of attack. Its चिकित्सा is दैवव्यपाश्रय; दोषज उन्माद gets युक्तिव्यपाश्रय (स्नेह, स्वेद, शोधन, नस्य, अञ्जन, and also वध-बन्धन, वित्रासन — shock-based measures of the time).")}

{shloka("ni7", "८", ["स्नेहस्वेदवमन विरेचनास्थापनानुवासनोपशमन नस्तःकर्मधूमधूपनाञ्जनावपीड प्रधमनाभ्यङ्गप्रदेह परिषेकानुलेपनवधबन्धनावरोधन वित्रासनविस्मापनविस्मारणापतर्पण सिराव्यधनानि"], "स्नेहन, स्वेदन, वमन, विरेचन, आस्थापन, अनुवासन, उपशमन, नस्य, धूम, धूपन, अञ्जन, अवपीड, प्रधमन, अभ्यङ्ग, प्रदेह, परिषेक, अनुलेपन, वध [ताड़न], बन्धन, अवरोधन, वित्रासन [डराना], विस्मापन [आश्चर्य में डालना], विस्मारण [भुलाना], अपतर्पण और सिराव्यध [दोषज उन्माद के साधन हैं]।", part=True)}

{shloka("ni7", "१६", ["मन्त्रौषधिमणिमङ्गलबल्युपहारहोमनियमव्रतप्रायश्चित्तोपवास स्वस्त्ययनप्रणिपातगमनादीनि"], "मन्त्र, औषधि [धारण], मणि, मङ्गल कर्म, बलि, उपहार, होम, नियम, व्रत, प्रायश्चित्त, उपवास, स्वस्त्ययन, प्रणिपात और तीर्थ-गमन आदि [आगन्तुज उन्माद के साधन हैं]।")}

### 4.4 You are the doer

{shloka("ni7", "१९", ["नैव देवा न गन्धर्वा न पिशाचा न राक्षसाः", "न चान्ये स्वयमक्लिष्टमुपक्लिश्नन्ति मानवम्"], "न देवता, न गन्धर्व, न पिशाच, न राक्षस और न कोई अन्य, स्वयं क्लेश-रहित [सही आचरण वाले] मनुष्य को पीड़ित करते हैं।")}

{shloka("ni7", "२२", ["आत्मानमेव मन्येत कर्तारं सुखदुःखयोः", "तस्माच्छ्रेयस्करं मार्गं प्रतिपद्येत नो त्रसेत्"], "अपने को ही सुख और दुःख का कर्ता माने; इसलिए कल्याणकारी मार्ग को अपनाए और भयभीत न हो।")}
""",
    infographic="""
```
उन्माद (५)
 ├─ दोषज (४): वात · पित्त · कफ · सन्निपात(असाध्य) → युक्तिव्यपाश्रय
 └─ आगन्तुज (१): मूल = प्रज्ञापराध → दैवव्यपाश्रय
       देव-अवलोकन · ऋषि-शाप · पितृ-दर्शन · गन्धर्व-स्पर्श · यक्ष-समावेश · राक्षस-गन्ध · पिशाच-आरोहण
       प्रयोजन: हिंसा · रति · अभ्यर्चन
```""",
    clinical="""
उन्माद broadly corresponds to psychotic and severe mood disorders: वातज with restless, disorganised, manic or schizophreniform pictures; पित्तज with aggressive, irritable mania or psychosis; कफज with withdrawn, catatonic or depressive states. आगन्तुज descriptions overlap with dissociative and culture-bound states.
Charaka's insistence that the root is प्रज्ञापराध (one's own actions) rather than possession is a strikingly non-stigmatising stance.
Modern care: suicidal or violent behaviour, or psychosis, needs urgent psychiatric help; restraint and frightening techniques (वध-बन्धन, वित्रासन) are not acceptable today.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the निदान, पूर्वरूप, रूप and चिकित्सा सूत्र of दोषज उन्माद (च. नि. ७).", "Describe आगन्तुज उन्माद and Charaka's view on its cause."],
        short=["Definition of उन्माद", "आरम्भ विशेष of भूत", "Three प्रयोजन of उन्मादकर भूत", "प्रज्ञापराध in उन्माद"],
        viva=["How many उन्माद?", "Root cause of आगन्तुज उन्माद?", "How do यक्ष cause उन्माद?", "Which उन्माद is असाध्य?"],
    ),
    mistakes=[
        "Saying आगन्तुज उन्माद has no internal cause. Charaka's line: **हेतुः प्रज्ञापराध एव**.",
        "Mixing उन्माद and अपस्मार definitions: उन्माद = derangement of मन, बुद्धि, संज्ञा, ज्ञान, स्मृति, भक्ति, शील, चेष्टा, आचार; अपस्मार = तमः-प्रवेश from loss of स्मृति, बुद्धि, सत्त्व.",
        "Presenting वध-बन्धन or वित्रासन as advice for today. Report them as historical text only.",
    ],
    q=[
        ("उन्माद के भेद", ["५", "४", "७", "८"], 0, "च. नि. ७/३"),
        ("आगन्तुज उन्माद का मूल हेतु", ["प्रज्ञापराध", "परिणाम", "असात्म्येन्द्रियार्थसंयोग", "विषमाशन"], 0, "च. नि. ७/१०"),
        ("यक्ष किस प्रकार उन्माद करते हैं?", ["समाविशन्तः (प्रवेश करके)", "अवलोकयन्तः", "स्पृशन्तः", "अभिशपन्तः"], 0, "च. नि. ७/१२"),
        ("उन्मादकर भूतों के प्रयोजन", ["हिंसा, रति, अभ्यर्चन", "क्रोध, लोभ, मोह", "भय, शोक, हर्ष", "काम, क्रोध, मद"], 0, "च. नि. ७/१५"),
    ],
))

# ------------------------------------------------------------ Ni 8 अपस्मार निदान
NOTES.append(dict(
    sec="ni", n=8, slug="apasmara-nidana", node="y2-sa2-26",
    title="अपस्मार निदान — चतुर्विध अपस्मार और निदानार्थकर रोग (epilepsy; diseases that cause diseases)",
    unit="Cha.Ni.08 — Apasmara nidana Adhyaya · term 2",
    glance="""
अपस्मार (epilepsy) is of four kinds — वातज, पित्तज, कफज and सान्निपातिक (असाध्य).
दोष aggravated in a person whose mind is clouded by रज and तम rise to the हृदय (seat of the inner self) and the sense organs; when emotions such as काम, क्रोध, भय, लोभ, शोक suddenly stir them, the person falls into a fit.
It is defined as a periodic 'entry into darkness' with loathsome movements, caused by derangement of स्मृति, बुद्धि and सत्त्व.
The chapter then closes the whole निदानस्थान: the mythic origin of the eight diseases at दक्ष's sacrifice, and the doctrine of निदानार्थकर रोग — one disease becoming the cause of another (ज्वर → रक्तपित्त → शोष; प्रतिश्याय → कास → क्षय).
It ends with rules on हेतु-लिङ्ग-शान्ति (one to many), prognosis, and tracking the stage of a disease.""",
    objectives=[
        "Name the four अपस्मार and describe the सम्प्राप्ति (च. नि. ८/४).",
        "Define अपस्मार and list its पूर्वरूप.",
        "Differentiate वातज, पित्तज and कफज अपस्मार.",
        "Explain निदानार्थकर रोग with Charaka's examples.",
        "Explain the classification of साध्यता (सुखसाध्य, कृच्छ्रसाध्य, याप्य, प्रत्याख्येय) and 'शुद्ध चिकित्सा'.",
    ],
    terms=[
        ("अपस्मार", "epilepsy — loss of memory with fits", "च. नि. ८/५"),
        ("तमः प्रवेश", "entering darkness — loss of consciousness", "च. नि. ८/५"),
        ("आवस्थिक", "occurring in episodes", "च. नि. ८/५"),
        ("निदानार्थकर रोग", "a disease that acts as the cause of another", "च. नि. ८/१६"),
        ("व्याधिसङ्कर", "mixing/compounding of diseases", "च. नि. ८/२२"),
        ("याप्य", "controllable but not curable", "च. नि. ८/३४"),
        ("प्रत्याख्येय", "to be refused — incurable", "च. नि. ८/३४"),
    ],
    core=f"""
### 4.1 Types and सम्प्राप्ति

{shloka("ni8", "३", ["इह खलु चत्वारोऽपस्मारा भवन्ति वातपित्तकफसन्निपातनिमित्ताः"], "अपस्मार चार होते हैं — वात, पित्त, कफ और सन्निपात से उत्पन्न।")}

{shloka("ni8", "४", ["रजस्तमोभ्यामुपहतचेतसामन्तरात्मनः श्रेष्ठतममायतनं हृदयमुपसृत्योपरि तिष्ठन्ते,", "तथेन्द्रियायतनानि च", "तत्र चावस्थिताः सन्तो यदा हृदयमिन्द्रियायतनानि चेरिताः कामक्रोधभयलोभमोहहर्षशोकचिन्तोद्वेगादिभिः सहसाऽभिपूरयन्ति, तदा जन्तुरपस्मरति"], "रज और तम से उपहत चित्त वालों में [प्रकुपित दोष] अन्तरात्मा के श्रेष्ठतम आयतन हृदय में पहुँचकर [उसके] ऊपर स्थित हो जाते हैं, और इन्द्रियों के आयतनों में भी। वहाँ स्थित वे [दोष] जब काम, क्रोध, भय, लोभ, मोह, हर्ष, शोक, चिन्ता, उद्वेग आदि से प्रेरित होकर हृदय और इन्द्रियायतनों को सहसा भर देते हैं, तब प्राणी अपस्मार [दौरे] को प्राप्त होता है।", part=True)}

{shloka("ni8", "५", ["अपस्मारं पुनः स्मृतिबुद्धिसत्त्वसम्प्लवाद्बीभत्सचेष्टमावस्थिकं तमः प्रवेशमाचक्षते"], "स्मृति, बुद्धि और सत्त्व [मन] के विप्लव से होने वाले, बीभत्स चेष्टाओं वाले, अवस्था-विशेष में [बार-बार] होने वाले तमः-प्रवेश [अन्धकार में डूबने] को अपस्मार कहते हैं।")}

{box("key", "Pathway in one line: **रज-तम से उपहत मन → दोष हृदय और इन्द्रियायतन में → भावावेग का trigger → सहसा अभिपूरण → अपस्मार**. Emotions are the trigger, not the cause.")}

### 4.2 Distinguishing the types

{shloka("ni8", "८", ["अभीक्ष्णमपस्मरन्तं, क्षणेन सञ्ज्ञां प्रतिलभमानम्, उत्पिण्डिताक्षम्, असाम्नाविलपन्तम्,", "उद्वमन्तं फेनम्,"], "[वातज:] बार-बार दौरे पड़ने वाले, क्षण भर में होश में आने वाले, उभरी आँखों वाले, असंगत प्रलाप करने वाले, झाग उगलने वाले ...", part=True)}

{shloka("ni8", "८", ["चिरादपस्मरन्तं, चिराच्च सञ्ज्ञां प्रतिलभमानं, पतन्तम्, अनतिविकृतचेष्टं, लालामुद्वमन्तं,"], "[कफज:] देर-देर से दौरे पड़ने वाले, देर से होश में आने वाले, गिर पड़ने वाले, बहुत विकृत चेष्टा न करने वाले, लार उगलने वाले ...", part=True)}

| | वातज | पित्तज | कफज |
|---|---|---|---|
| Frequency | frequent | frequent | infrequent |
| Recovery | quick | quick | slow |
| Fit | eyes bulge, froth, neck swollen, head bent, fingers twisted | grunting, beats the ground | falls, little distortion, drools saliva |
| Aura/vision | rough, unstable, moving forms | blood-spattered, fierce, burning forms | white, heavy, unctuous forms |
| Colour | अरुण, परुष, श्याव | हरित, हारिद्र, ताम्र | शुक्ल |

### 4.3 निदानार्थकर रोग

{shloka("ni8", "१६", ["निदानार्थकरो रोगो रोगस्याप्युपलभ्यते"], "एक रोग भी दूसरे रोग का निदान [कारण] बनता हुआ देखा जाता है।", part=True)}

{shloka("ni8", "१७", ["ज्वरसन्तापाद्रक्तपित्तमुदीर्यते", "रक्तपित्ताज्ज्वरस्ताभ्यां शोषश्चाप्युपजायते"], "ज्वर के सन्ताप से रक्तपित्त उभरता है; रक्तपित्त से ज्वर, और उन दोनों से शोष भी उत्पन्न होता है।")}

{shloka("ni8", "१९", ["प्रतिश्यायाद्भवेत् कासः कासात् सञ्जायते क्षयः", "क्षयो रोगस्य हेतुत्वे शोषस्याप्युपलभ्यते"], "प्रतिश्याय से कास होता है, कास से क्षय उत्पन्न होता है, और क्षय भी रोग के हेतु के रूप में शोष का [कारण] देखा जाता है।")}

{box("mem", "Chains to write in exams: **ज्वर → रक्तपित्त → शोष**; **प्लीहावृद्धि → उदर → शोथ**; **अर्श → उदर, गुल्म**; **प्रतिश्याय → कास → क्षय → शोष**.")}

### 4.4 Pure treatment and prognosis

{shloka("ni8", "२३", ["प्रयोगः शमयेद्व्याधिं योऽन्यमन्यमुदीरयेत्", "नासौ विशुद्धः, शुद्धस्तु शमयेद्यो न कोपयेत्"], "जो प्रयोग एक व्याधि को शान्त करे पर दूसरी को उभार दे, वह शुद्ध नहीं है; शुद्ध [प्रयोग] वह है जो शान्त करे और [दूसरा रोग] कुपित न करे।")}

{shloka("ni8", "३३–३४", ["सुखसाध्यः सुखोपायः कालेनाल्पेन साध्यते", "साध्यते कृच्छ्रसाध्यस्तु यत्नेन महता चिरात्", "याति नाशेषतां व्याधिरसाध्यो याप्यसञ्ज्ञितः", "परोऽसाध्यः क्रियाः सर्वाः प्रत्याख्येयोऽतिवर्तते"], "सुखसाध्य रोग सरल उपाय से थोड़े समय में ठीक होता है; कृच्छ्रसाध्य बड़े यत्न से और देर में ठीक होता है। याप्य नामक असाध्य व्याधि पूरी तरह नष्ट नहीं होती; और दूसरा असाध्य, प्रत्याख्येय [रोग] सब क्रियाओं को लाँघ जाता है।")}

{shloka("ni8", "३५", ["नासाध्यः साध्यतां याति साध्यो याति त्वसाध्यताम्", "पादापचाराद्दैवाद्वा यान्ति भावान्तरं गदाः"], "असाध्य [रोग] साध्य नहीं बनता, पर साध्य असाध्य बन जाता है; चिकित्सा के [चार] पादों के अपचार से अथवा दैव से रोग दूसरी अवस्था को प्राप्त होते हैं।")}
""",
    infographic="""
```
साध्यता
 साध्य ─┬─ सुखसाध्य (सरल उपाय, अल्प काल)
        └─ कृच्छ्रसाध्य (महान् यत्न, दीर्घ काल)
 असाध्य ─┬─ याप्य (control only)
         └─ प्रत्याख्येय (refuse)
 पादापचार / दैव  →  साध्य can become असाध्य, never the reverse
```""",
    clinical="""
अपस्मार corresponds to epilepsy: वातज resembles generalised tonic-clonic seizures with frequent attacks; कफज, slow-recovering seizures with drooling; the पूर्वरूप and visions recall auras. Emotional triggers (sleep loss, stress) are recognised seizure precipitants today.
निदानार्थकर रोग is the modern idea of complications and comorbidity — e.g. untreated upper respiratory infection → bronchitis → chronic lung disease; splenomegaly/portal hypertension → ascites → oedema.
A first seizure, status epilepticus or seizure in pregnancy needs emergency care; antiepileptic drugs must not be stopped suddenly.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the सम्प्राप्ति, लक्षण and types of अपस्मार (च. नि. ८).", "Explain निदानार्थकर रोग with examples and the classification of साध्यता."],
        short=["Definition of अपस्मार", "निदानार्थकर रोग", "शुद्ध चिकित्सा (च. नि. ८/२३)", "याप्य and प्रत्याख्येय"],
        viva=["How many अपस्मार?", "Where do दोष lodge in अपस्मार?", "Example of a disease causing another?", "Can असाध्य become साध्य?"],
    ),
    mistakes=[
        "Writing five अपस्मार. Charaka gives **four**; आगन्तु is only an अनुबन्ध (association), not a fifth type.",
        "Calling याप्य 'curable'. याप्य is a kind of **असाध्य** that can only be kept in check.",
        "Leaving out the emotional triggers in सम्प्राप्ति — they are what 'fill' the हृदय suddenly.",
    ],
    q=[
        ("अपस्मार के भेद (चरक)", ["४", "५", "६", "८"], 0, "च. नि. ८/३"),
        ("अपस्मार की परिभाषा में किनका सम्प्लव है?", ["स्मृति, बुद्धि, सत्त्व", "मन, बुद्धि, इन्द्रिय", "रस, रक्त, ओज", "प्राण, उदान, व्यान"], 0, "च. नि. ८/५"),
        ("'कासात् सञ्जायते'", ["क्षय", "ज्वर", "रक्तपित्त", "गुल्म"], 0, "च. नि. ८/१९"),
        ("जो व्याधि पूरी तरह नष्ट न हो", ["याप्य", "कृच्छ्रसाध्य", "सुखसाध्य", "प्रत्याख्येय"], 0, "च. नि. ८/३४"),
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


N = {(s["sec"], s["n"]): cid_of(s) for s in NOTES}
SET_NI = [
    ("निदान का पर्याय नहीं है", "सम्प्राप्ति", ["हेतु", "आयतन", "समुत्थान"], "हेतु, निमित्त, आयतन, कर्ता, कारण, प्रत्यय, समुत्थान, निदान — च. नि. १/३; सम्प्राप्ति के पर्याय जाति, आगति हैं (१/११)।", N.get(("ni", 1))),
    ("'प्रागुत्पत्ति लक्षणं व्याधेः'", "पूर्वरूप", ["लिङ्ग", "उपशय", "सम्प्राप्ति"], "च. नि. १/८।", N.get(("ni", 1))),
    ("रक्तपित्त में ऊर्ध्वग मार्ग के साथ अनुबन्धी दोष", "कफ", ["वात", "पित्त", "वात-कफ"], "बहुश्लेष्मणि शरीरे श्लेष्मसंसर्गादूर्ध्वम् — च. नि. २/८।", N.get(("ni", 2))),
    ("गुल्म में चिकित्सा का प्रथम लक्ष्य", "वात की शान्ति", ["पित्त का शोधन", "कफ का लङ्घन", "रक्तमोक्षण"], "मारुते ह्यवजितेऽन्यमुदीर्णं दोषमल्पमपि कर्म निहन्यात् — च. नि. ३/१७।", N.get(("ni", 3))),
    ("कफज प्रमेहों की संख्या", "१०", ["६", "४", "२०"], "दश श्लेष्मकृता — च. नि. ४/१०, ५४।", N.get(("ni", 4))),
    ("कुष्ठ के सप्त द्रव्यों में नहीं है", "मेद", ["लसीका", "त्वक्", "शोणित"], "त्वक्, मांस, शोणित, लसीका + त्रिदोष — च. नि. ५/३।", N.get(("ni", 5))),
    ("ऋष्यजिह्व कुष्ठ के दोष", "वात-पित्त", ["पित्त-कफ", "कफ-वात", "त्रिदोष"], "वातपित्तयोरृष्यजिह्वम् — च. नि. ५/५।", N.get(("ni", 5))),
    ("शोष का आयतन जिसमें उरःक्षत होता है", "साहस", ["सन्धारण", "क्षय", "विषमाशन"], "अतिमात्रेण कर्मणोरः क्षण्यते — च. नि. ६/४।", N.get(("ni", 6))),
    ("राक्षस किस प्रकार उन्माद उत्पन्न करते हैं?", "अपनी गन्ध सुँघाकर", ["देखकर", "स्पर्श करके", "चढ़कर"], "च. नि. ७/१२।", N.get(("ni", 7))),
    ("अपस्मार में दोष किस आयतन में स्थित होते हैं?", "हृदय और इन्द्रियायतन", ["आमाशय और पक्वाशय", "शिर और ग्रीवा", "यकृत् और प्लीहा"], "च. नि. ८/४।", N.get(("ni", 8))),
]
SET_VI = [
    ("जो तीन द्रव्य अधिक नहीं सेवन करने चाहिए", "पिप्पली, क्षार, लवण", ["घृत, तैल, मधु", "दुग्ध, दधि, तक्र", "हरीतकी, आमलकी, बिभीतकी"], "च. वि. १/१५।", N.get(("vi", 1))),
    ("आहारविधि विशेषायतन में 'राशि' का अर्थ", "सर्वग्रह और परिग्रह द्वारा मात्रा", ["द्रव्य का स्वभाव", "संस्कार", "उत्पत्ति स्थान"], "च. वि. १/२२।", N.get(("vi", 1))),
    ("कुक्षि के तीन भागों में एक भाग किसके लिए?", "वात-पित्त-श्लेष्मा", ["जल", "अग्नि", "मल"], "एकं पुनर्वातपित्तश्लेष्मणाम् — च. वि. २/३।", N.get(("vi", 2))),
    ("जनपदोद्ध्वंस के चार भावों में सबसे दुष्परिहार्य", "काल", ["वायु", "जल", "देश"], "वाताज्जलं जलाद्देशं देशात् कालं ... गरीयस्तरम् — च. वि. ३/१०।", N.get(("vi", 3))),
    ("जनपदोद्ध्वंस का मूल", "अधर्म (योनि प्रज्ञापराध)", ["दैव", "ग्रह", "जल"], "च. वि. ३/२०।", N.get(("vi", 3))),
    ("'अनुमानं खलु तर्को युक्त्यपेक्षः' — कहाँ?", "च. वि. ४", ["च. सू. ११", "च. नि. १", "च. शा. १"], "च. वि. ४/४ (च. वि. ८/४० में भी)।", N.get(("vi", 4))),
    ("मेदोवह स्रोतस् के मूल", "वृक्क और वपावहन", ["स्नायु और त्वक्", "यकृत् और प्लीहा", "मेद और जघन"], "च. वि. ५/८।", N.get(("vi", 5))),
    ("पित्त-प्रधान पुरुष में अग्नि", "तीक्ष्ण", ["मन्द", "विषम", "सम"], "च. वि. ६/१२।", N.get(("vi", 6))),
    ("सब क्रिमियों की प्रथम चिकित्सा", "अपकर्षण", ["प्रकृतिविघात", "निदान परिवर्जन", "रसायन"], "अपकर्षणमेवादौ — च. वि. ७/१४, २८।", N.get(("vi", 7))),
    ("दशविध आतुर परीक्षा में नहीं है", "नाडी", ["सार", "संहनन", "सात्म्य"], "प्रकृति, विकृति, सार, संहनन, प्रमाण, सात्म्य, सत्त्व, आहारशक्ति, व्यायामशक्ति, वय — च. वि. ८/९४।", N.get(("vi", 8))),
]
SETS = [
    ("sa2.charaka-nidana.set-1", "संहिता अध्ययन-२ — अभ्यास सेट: चरक निदानस्थान १–८ (AaptaKosha editorial)", SET_NI, "ni"),
    ("sa2.charaka-vimana.set-1", "संहिता अध्ययन-२ — अभ्यास सेट: चरक विमानस्थान १–८ (AaptaKosha editorial)", SET_VI, "vi"),
]
SET_OF = {"ni": SETS[0][0], "vi": SETS[1][0]}


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)
    links = {}

    for spec in NOTES:
        cid, md = note(spec)
        title = f"Samhita Adhyayan-2 — {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-SA2",
               "title": title, "body_md": md, "related": {"assessment": SET_OF[spec["sec"]]}}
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
        links.setdefault(spec["node"], []).append(cid)

    for cid, title, qs, sec in SETS:
        if not any(s["sec"] == sec for s in NOTES):
            continue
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
        first = "y2-sa2-19" if sec == "ni" else "y2-sa2-27"
        links.setdefault(first, []).append(cid)

    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y2.json")
    cur = json.load(open(cur_p, encoding="utf8"))
    seen = set()

    def walk(nodes):
        for nd in nodes:
            if nd.get("node_id") in links:
                ids = nd.get("content_ids", [])
                nd["content_ids"] = ids + [x for x in links[nd["node_id"]] if x not in ids]
                seen.add(nd["node_id"])
            walk(nd.get("children", []))

    for s in cur["subjects"]:
        if s["subject_id"] == "AyUG-SA2":
            walk(s["nodes"])
    assert seen == set(links), set(links) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", sum(1 for s in SETS if any(n["sec"] == s[3] for n in NOTES)), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


main()
