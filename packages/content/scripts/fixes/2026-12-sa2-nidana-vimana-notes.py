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


# ============================================================ विमानस्थान
# ------------------------------------------------------------ Vi 1 रसविमान
NOTES.append(dict(
    sec="vi", n=1, slug="rasa-vimana", node="y2-sa2-27",
    title="रसविमान — रस, द्रव्य, सात्म्य और आहारविधि (taste, substances, habituation and the rules of eating)",
    unit="Cha.Vi.01 — Rasa vimana Adhyaya · term 3",
    glance="""
विमान (specific measure) is the theme of the whole section: a physician who does not know the मान (measure) of दोष, भेषज, देश, काल, बल, शरीर, आहार, सात्म्य, सत्त्व, प्रकृति and वय cannot control disease.
Chapter 1 opens with the प्रभाव (effect) of रस (taste), द्रव्य (substance), दोष and विकार: each दोष is raised by three रस and calmed by three.
तैल, घृत and मधु are the best pacifiers of वात, पित्त and कफ respectively — by opposite गुण.
Three things must not be over-used: पिप्पली, क्षार and लवण. A harmful habit (even an over-salted diet that has become सात्म्य) is withdrawn gradually.
The chapter ends with the eight आहारविधि विशेषायतन (factors that decide the effect of food) and the ten-point आहारविधि विधान (code of eating).""",
    objectives=[
        "Explain why the section is called विमान and list the factors whose मान the physician must know (च. वि. १/३).",
        "State which three रस raise and which three pacify each दोष (च. वि. १/६).",
        "Explain why तैल, सर्पि and मधु pacify वात, पित्त and कफ (च. वि. १/१३–१४).",
        "Give the reasons for not over-using पिप्पली, क्षार and लवण, and the rule for withdrawing a सात्म्य habit.",
        "Enumerate and explain the अष्ट आहारविधि विशेषायतन and the आहारविधि विधान.",
    ],
    terms=[
        ("विमान", "specific measure (विशिष्ट मान) of दोष, भेषज etc.", "च. वि. १/३"),
        ("प्रभाव", "effect/action of रस, द्रव्य, दोष, विकार", "च. वि. १/३"),
        ("सात्म्य", "what suits the self by habitual use", "च. वि. १/२०"),
        ("ओकसात्म्य", "habituation acquired by the user (उपयोक्ता)", "च. वि. १/२२"),
        ("संस्कार", "processing — putting new qualities into a substance", "च. वि. १/२२"),
        ("राशि", "quantity — सर्वग्रह (whole meal) and परिग्रह (each item)", "च. वि. १/२२"),
        ("उपयोगसंस्था", "rules of consumption, guided by signs of digestion", "च. वि. १/२२"),
        ("आपातभद्र", "good at first sight but harmful on continued use", "च. वि. १/१६"),
    ],
    core=f"""
### 4.1 Why 'विमान'

{shloka("vi1", "३", ["न ह्यमानज्ञो दोषादीनां भिषग् व्याधिनिग्रहसमर्थो भवति", "तस्माद्दोषादिमानज्ञानार्थं विमानस्थानमुपदेक्ष्यामोऽग्निवेश!"], "जो वैद्य दोष आदि के मान [माप] को नहीं जानता, वह व्याधि को नियन्त्रित करने में समर्थ नहीं होता। इसलिए हे अग्निवेश! दोष आदि के मान के ज्ञान के लिए विमानस्थान का उपदेश करेंगे।", part=True)}

{box("key", "The list of factors in च. वि. १/३ — **दोष, भेषज, देश, काल, बल, शरीर, सार, आहार, सात्म्य, सत्त्व, प्रकृति, वय** — is the seed of the दशविध आतुर परीक्षा of च. वि. ८. Learn the two together.")}

### 4.2 रस and दोष

{shloka("vi1", "४", ["रसास्तावत् षट्- मधुराम्ललवणकटुतिक्तकषायाः", "ते सम्यगुपयुज्यमानाः शरीरं यापयन्ति, मिथ्योपयुज्यमानास्तु खलु", "दोषप्रकोपायोपकल्पन्ते"], "रस छः हैं — मधुर, अम्ल, लवण, कटु, तिक्त, कषाय। उचित रूप से प्रयोग किए जाने पर वे शरीर को चलाते [धारण करते] हैं, और मिथ्या प्रयोग से दोषों के प्रकोप का कारण बनते हैं।")}

{shloka("vi1", "६", ["तत्र दोषमेकैकं त्रयस्त्रयो रसा जनयन्ति, त्रयस्त्रयश्चोपशमयन्ति"], "प्रत्येक दोष को तीन-तीन रस उत्पन्न [वृद्ध] करते हैं और तीन-तीन रस शान्त करते हैं।", part=True)}

| दोष | Raised by (जनयन्ति) | Pacified by (शमयन्ति) |
|---|---|---|
| वात | कटु, तिक्त, कषाय | मधुर, अम्ल, लवण |
| पित्त | कटु, अम्ल, लवण | मधुर, तिक्त, कषाय |
| कफ | मधुर, अम्ल, लवण | कटु, तिक्त, कषाय |

{shloka("vi1", "७", ["रसदोषसन्निपाते तु ये रसा यैर्दोषैः समानगुणाः समानगुणभूयिष्ठा वा भवन्ति", "ते तानभिवर्धयन्ति, विपरीतगुणा विपरीतगुणभूयिष्ठा वा शमयन्त्यभ्यस्यमाना इति"], "रस और दोष के सम्पर्क में जो रस जिन दोषों के समान गुण वाले या अधिकतर समान गुण वाले होते हैं, वे उन्हें बढ़ाते हैं; और विपरीत गुण वाले या अधिकतर विपरीत गुण वाले रस निरन्तर सेवन किए जाने पर उन्हें शान्त करते हैं।", part=True)}

### 4.3 द्रव्य प्रभाव — तैल, सर्पि, मधु

{shloka("vi1", "१३", ["तैलसर्पिर्मधूनि वातपित्तश्लेष्मप्रशमनार्थानि द्रव्याणि भवन्ति"], "तैल, घृत और मधु — [क्रमशः] वात, पित्त और कफ को शान्त करने वाले द्रव्य हैं।")}

{shloka("vi1", "१४", ["तत्र तैलं स्नेहौष्ण्यगौरवोपपन्नत्वाद्वातं जयति सततमभ्यस्यमानं", "सर्पिः खल्वेवमेव पित्तं जयति, माधुर्याच्छैत्यान्मन्दत्वाच्च", "मधु च श्लेष्माणं जयति, रौक्ष्यात्तैक्ष्ण्यात् कषायत्वाच्च"], "तैल स्निग्धता, उष्णता और गुरुता से युक्त होने के कारण निरन्तर सेवन से वात को जीतता है; इसी प्रकार घृत मधुरता, शीतलता और मन्दता से पित्त को जीतता है; और मधु रूक्षता, तीक्ष्णता और कषाय रस से कफ को जीतता है।", part=True)}

### 4.4 Three substances not to over-use

{shloka("vi1", "१५", ["अथ खलु त्रीणि द्रव्याणि नात्युपयुञ्जीताधिकमन्येभ्यो द्रव्येभ्यः; तद्यथा- पिप्पली, क्षारः, लवणमिति"], "तीन द्रव्यों का अन्य द्रव्यों की अपेक्षा अधिक [अति] उपयोग न करे — पिप्पली, क्षार और लवण।")}

| द्रव्य | Why not in excess (च. वि. १/१६–१८) |
|---|---|
| पिप्पली | गुरु and प्रक्लेदी — excites कफ; उष्ण — excites पित्त; too little स्नेह to calm वात; आपातभद्र. Good only as योगवाही |
| क्षार | उष्ण, तीक्ष्ण, लघु — harms केश, अक्षि, हृदय and पुंस्त्व; whole populations who over-use it get blindness, impotence, baldness, greying |
| लवण | causes ग्लानि, शैथिल्य, दौर्बल्य; premature greying, baldness and wrinkles even in those habituated to it |

{shloka("vi1", "१९", ["तस्मात्तेषां तत्सात्म्यतः क्रमेणापगमनं श्रेयः", "सात्म्यमपि हि क्रमेणोपनिवर्त्यमानमदोषमल्पदोषं वा भवति"], "इसलिए उनके लिए उस [अहितकर] सात्म्य से क्रमशः हटना श्रेयस्कर है; सात्म्य भी यदि क्रम से छुड़ाया जाए तो निर्दोष या अल्प दोष वाला होता है।")}

### 4.5 सात्म्य

{shloka("vi1", "२०", ["सात्म्यं नाम तद् यदात्मन्युपशेते; सात्म्यार्थो ह्युपशयार्थः", "तत्त्रिविधं प्रवरावरमध्यविभागेन; सप्तविधं तु रसैकैकत्वेन सर्वरसोपयोगाच्च", "तत्र सर्वरसं प्रवरम्, अवरमेकरसं, मध्यं तु प्रवरावरमध्यस्थम्"], "सात्म्य वह है जो आत्मा [शरीर] के अनुकूल हो; सात्म्य का अर्थ उपशय ही है। वह प्रवर, अवर और मध्य भेद से तीन प्रकार का है; एक-एक रस और सब रसों के उपयोग से सात प्रकार का है। इनमें सर्वरस सात्म्य प्रवर, एकरस अवर और दोनों के बीच वाला मध्य है।", part=True)}

### 4.6 अष्ट आहारविधि विशेषायतन

{shloka("vi1", "२१", ["तत्र खल्विमान्यष्टावाहारविधिविशेषायतनानि भवन्ति; तद्यथा- प्रकृतिकरणसंयोगराशिदेशकालोपयोगसंस्थोपयोक्त्रष्टमानि"], "आहारविधि के ये आठ विशेष आयतन हैं — प्रकृति, करण, संयोग, राशि, देश, काल, उपयोगसंस्था और आठवाँ उपयोक्ता।")}

| आयतन | Meaning (च. वि. १/२२) | Example |
|---|---|---|
| प्रकृति | natural गुण of the item | माष गुरु, मुद्ग लघु; शूकर गुरु, एण लघु |
| करण | संस्कार — adding new गुण by water, fire, churning, place, time, भावना, vessel | rice cooked becomes light |
| संयोग | combination giving an effect none has alone | मधु + घृत in equal quantity, मधु-मत्स्य-पय |
| राशि | quantity — सर्वग्रह (total) and परिग्रह (each item) | |
| देश | place of growth/use and देश-सात्म्य | |
| काल | नित्यग (season) and आवस्थिक (state of disease) | |
| उपयोगसंस्था | rules of eating, depending on जीर्ण लक्षण | eat after the last meal is digested |
| उपयोक्ता | the eater — on whom ओकसात्म्य depends | |

{shloka("vi1", "२२", ["संस्कारो हि गुणान्तराधानमुच्यते"], "संस्कार को गुणान्तर-आधान [द्रव्य में दूसरे गुणों का स्थापन] कहा जाता है।", part=True)}

### 4.7 आहारविधि विधान — the code of eating

{shloka("vi1", "२४", ["उष्णं, स्निग्धं, मात्रावत्, जीर्णे वीर्याविरुद्धम्, इष्टे देशे, इष्टसर्वोपकरणं, नातिद्रुतं, नातिविलम्बितम्, अजल्पन्, अहसन्, तन्मना भुञ्जीत, आत्मानमभिसमीक्ष्य सम्यक्"], "उष्ण, स्निग्ध, मात्रापूर्वक, [पिछला भोजन] पच जाने पर, वीर्य में अविरुद्ध, मनपसन्द स्थान पर, सब मनपसन्द उपकरणों के साथ, न बहुत जल्दी, न बहुत देर से, बिना बोले, बिना हँसे, मन लगाकर, और अपने [सात्म्य] को भली भाँति देखकर भोजन करे।", part=True)}

{box("mem", "Ten rules: **उष्ण · स्निग्ध · मात्रावत् · जीर्णे · वीर्याविरुद्ध · इष्ट देश + इष्ट उपकरण · नातिद्रुत · नातिविलम्बित · अजल्पन्-अहसन्-तन्मना · आत्मानमभिसमीक्ष्य**. Each has its reason in च. वि. १/२५ — e.g. उष्ण 'स्वदते, अग्निमुदीरयति, क्षिप्रं जरां गच्छति, वातमनुलोमयति, श्लेष्माणं परिह्रासयति'.")}
""",
    infographic="""
```
            विमान = दोष-भेषज-देश-काल-बल-शरीर-सार-आहार-सात्म्य-सत्त्व-प्रकृति-वय का मान
                                     │
     रस प्रभाव ── द्रव्य प्रभाव ── दोष प्रभाव ── विकार प्रभाव
        │             │
  ३ बढ़ाते/३ घटाते   तैल→वात · घृत→पित्त · मधु→कफ
                      ✗ अति: पिप्पली · क्षार · लवण
     आहार:  ८ विशेषायतन (प्रकृति…उपयोक्ता)  +  १० आहारविधि विधान
```""",
    clinical="""
Habitual over-use of salt is linked today with hypertension, stroke and stomach cancer, and alkali (क्षार) misuse with corrosive injury — Charaka's population-level observation fits the idea of dietary risk factors.
The advice to withdraw a harmful habit gradually (क्रमेणापगमन) matches modern counselling for salt reduction, alcohol or tobacco cessation.
The code of eating — warm, fresh, measured meals, eaten mindfully and only when hungry — overlaps with mindful-eating and portion-control advice used in obesity and dyspepsia.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the अष्ट आहारविधि विशेषायतन with examples (च. वि. १).", "Explain आहारविधि विधान with the reasons Charaka gives for each rule."],
        short=["Why the section is called विमान", "तैल, घृत, मधु as दोषशामक", "पिप्पली, क्षार, लवण — नात्युपयुञ्जीत", "Types of सात्म्य", "संस्कार (करण)"],
        viva=["Which रस raise वात?", "Best pacifier of पित्त among the three?", "Define सात्म्य.", "What is सर्वग्रह and परिग्रह?", "Which आयतन decides ओकसात्म्य?"],
    ),
    mistakes=[
        "Listing 'उपयोक्ता' as the first आयतन. The order is **प्रकृति, करण, संयोग, राशि, देश, काल, उपयोगसंस्था, उपयोक्ता** — उपयोक्ता is the eighth.",
        "Writing that सात्म्य is of three kinds only. It is **three** by प्रवर-मध्य-अवर and **seven** by single रस + सर्वरस.",
        "Saying a harmful सात्म्य must be stopped at once. Charaka says **क्रमेणापगमन** — gradual withdrawal.",
    ],
    q=[
        ("कफ को शान्त करने वाले रस", ["कटु, तिक्त, कषाय", "मधुर, अम्ल, लवण", "मधुर, तिक्त, कषाय", "कटु, अम्ल, लवण"], 0, "च. वि. १/६"),
        ("'गुणान्तराधान' किसकी परिभाषा है?", ["संस्कार", "संयोग", "राशि", "प्रकृति"], 0, "च. वि. १/२२"),
        ("मधु श्लेष्मा को किन गुणों से जीतता है?", ["रौक्ष्य, तैक्ष्ण्य, कषायत्व", "स्नेह, औष्ण्य, गौरव", "माधुर्य, शैत्य, मान्द्य", "लाघव, शैत्य, विशदता"], 0, "च. वि. १/१४"),
        ("सर्वरस सात्म्य", ["प्रवर", "अवर", "मध्य", "असात्म्य"], 0, "च. वि. १/२०"),
    ],
))

# ------------------------------------------------------------ Vi 2 त्रिविधकुक्षीय
NOTES.append(dict(
    sec="vi", n=2, slug="trividha-kukshiya", node="y2-sa2-28",
    title="त्रिविधकुक्षीय विमान — आहार मात्रा, आमप्रदोष, विसूचिका-अलसक (measure of food and indigestion disorders)",
    unit="Cha.Vi.02 — Trividha kuksheeya Adhyaya · term 3",
    glance="""
Fill the stomach in three parts: one with solid food, one with liquids and one left for वात, पित्त and कफ — this is मात्रावत् आहार (right quantity).
Right quantity alone is not enough; the other seven आहारविधि विशेषायतन still apply.
Charaka gives the signs of correct quantity, and the harms of हीनमात्र (too little — वात disorders, loss of strength and ओज) and अतिमात्र (too much — all three दोष aggravated at once).
Even a measured, wholesome meal is not digested if eaten with चिन्ता, शोक, भय, क्रोध or after a sleepless night — so the mind matters in digestion.
आमप्रदोष is of two kinds: विसूचिका (with vomiting and diarrhoea) and अलसक (food stuck, no evacuation); दण्डालसक and आमविष are incurable.
The आमाशय lies between the navel and the nipples; all food — eaten, chewed, drunk or licked — is digested there.""",
    objectives=[
        "Explain the त्रिविध कुक्षि division of the stomach (च. वि. २/३).",
        "List the signs of मात्रावत् आहार and the results of हीनमात्र and अतिमात्र आहार.",
        "Describe how mental states cause आमदोष even with proper food (च. वि. २/८–९).",
        "Differentiate विसूचिका, अलसक, दण्डालसक and आमविष, with prognosis.",
        "State the site of digestion (आमाशय) as given in च. वि. २/१७–१८.",
    ],
    terms=[
        ("कुक्षि", "abdomen/stomach space", "च. वि. २/३"),
        ("मूर्त आहार", "solid food", "च. वि. २/३"),
        ("आमप्रदोष", "disorder from undigested food (आम)", "च. वि. २/१०"),
        ("विसूचिका", "acute vomiting + purging from आम", "च. वि. २/११"),
        ("अलसक", "food lodged, neither vomited nor passed", "च. वि. २/१२"),
        ("दण्डालसक", "अलसक with body stiff like a stick — incurable", "च. वि. २/१२"),
        ("आमविष", "आम behaving like poison, from विरुद्ध/अध्यशन/अजीर्णाशन", "च. वि. २/१२"),
    ],
    core=f"""
### 4.1 त्रिविध कुक्षि

{shloka("vi2", "३", ["त्रिविधं कुक्षौ स्थापयेदवकाशांशमाहारस्याहारमुपयुञ्जानः;", "तद्यथा- एकमवकाशांशं मूर्तानामाहारविकाराणाम्,", "एकं द्रवाणाम्,", "एकं पुनर्वातपित्तश्लेष्मणाम्;"], "भोजन करने वाला कुक्षि में आहार के लिए तीन प्रकार का अवकाश-भाग रखे — एक भाग ठोस आहार-द्रव्यों के लिए, एक द्रवों के लिए और एक वात, पित्त और श्लेष्मा के लिए।", part=True)}

{shloka("vi2", "४", ["न च केवलं मात्रावत्त्वादेवाहारस्य कृत्स्नमाहारफलसौष्ठवमवाप्तुं शक्यं, प्रकृत्यादीनामष्टानामाहारविधिविशेषायतनानां प्रविभक्तफलत्वात्"], "केवल मात्रा के उचित होने से ही आहार का पूरा फल नहीं मिल सकता, क्योंकि प्रकृति आदि आठ आहारविधि विशेषायतनों के फल अलग-अलग हैं।")}

### 4.2 Signs of right quantity

Charaka's signs of मात्रावत् आहार (च. वि. २/६): no pressure in the कुक्षि, no obstruction at the हृदय, no stretching of the sides, no heaviness of the abdomen, satisfaction of the senses, relief of hunger and thirst, ease in standing, sitting, lying, walking, breathing, laughing and talking, easy digestion by evening and morning, and gain in strength, colour and bulk.

### 4.3 Too little and too much

{shloka("vi2", "७", ["अमात्रावत्त्वं पुनर्द्विविधमाचक्षते- हीनम्, अधिकं च", "अतिमात्रं पुनः सर्वदोषप्रकोपणमिच्छन्ति कुशलाः"], "अमात्रा [अनुचित मात्रा] दो प्रकार की कही गई है — हीन और अधिक। ... कुशल [वैद्य] अतिमात्रा को सब दोषों का प्रकोपक मानते हैं।", part=True)}

| | हीनमात्र | अतिमात्र |
|---|---|---|
| Effect | loss of बल, वर्ण, उपचय; अतृप्ति, उदावर्त; अनायुष्य, अवृष्य, अनौजस्य; harms body, mind, intellect, senses | all three दोष aggravated together in the आमाशय |
| दोष | seat of वात disorders | वात: शूल, आनाह, अङ्गमर्द, भ्रम · पित्त: ज्वर, अतीसार, दाह, तृष्णा · कफ: छर्दि, अरोचक, अविपाक, गौरव |

### 4.4 Mind and digestion

{shloka("vi2", "९", ["मात्रयाऽप्यभ्यवहृतं पथ्यं चान्नं न जीर्यति", "चिन्ताशोकभयक्रोधदुःखशय्याप्रजागरैः"], "मात्रा से खाया गया पथ्य अन्न भी चिन्ता, शोक, भय, क्रोध, दुःखदायी शय्या और रात्रि-जागरण के कारण नहीं पचता।")}

{box("key", "आम is formed not only by अतिमात्र but also by गुरु, रूक्ष, शीत, शुष्क, द्विष्ट, विष्टम्भी, विदाही, अशुचि, विरुद्ध or untimely food, **and** by food eaten with काम, क्रोध, लोभ, मोह, ईर्ष्या, ह्री, शोक, मान, उद्वेग or भय (च. वि. २/८).")}

### 4.5 आमप्रदोष — विसूचिका and अलसक

{shloka("vi2", "१०", ["तं द्विविधमामप्रदोषमाचक्षते भिषजः- विसूचिकाम्, अलसकं च"], "वैद्य उस आमप्रदोष को दो प्रकार का बताते हैं — विसूचिका और अलसक।")}

{shloka("vi2", "१२", ["ततस्तं दण्डालसकमसाध्यं ब्रुवते", "विरुद्धाध्यशनाजीर्णाशनशीलिनः पुनरामदोषमामविषमित्याचक्षते भिषजः,", "विषसदृशलिङ्गत्वात्; तत् परमसाध्यम्, आशुकारित्वाद्विरुद्धोपक्रमत्वाच्चेति"], "तब उसे दण्डालसक कहते हैं, जो असाध्य है। विरुद्ध भोजन, अध्यशन और अजीर्ण में भोजन करने के अभ्यासी व्यक्ति के आमदोष को वैद्य आमविष कहते हैं, क्योंकि उसके लक्षण विष के समान होते हैं; वह परम असाध्य है, क्योंकि वह शीघ्र [घातक] होता है और उसकी चिकित्सा परस्पर विरुद्ध है।", part=True)}

| | विसूचिका | अलसक | दण्डालसक | आमविष |
|---|---|---|---|---|
| Course | आम expelled up and down | आम stuck, not expelled; all आम signs except vomiting/diarrhoea | दोष move sideways, body stiff like a stick | poison-like signs |
| Who | — | दुर्बल, अल्पाग्नि, बहुश्लेष्मा, वेग-धारी | — | habitual विरुद्ध, अध्यशन, अजीर्णाशन |
| Prognosis | साध्य | साध्य | असाध्य | परम असाध्य |

Management in outline (च. वि. २/१३): साध्य आम is first removed by उल्लेखन (making the patient vomit with warm salt water); विसूचिका gets स्वेदन, वर्ति and fasting, then लङ्घन and the diet sequence as after purgation; afterwards पाचन drugs, and finally, once the दोष is digested and the fire is bright, स्नेह and बस्ति. (The site's text of च. वि. २/१३ is garbled, so it is paraphrased here, not quoted.)

### 4.6 Where food is digested

{shloka("vi2", "१७–१८", ["नाभिस्तनान्तरं जन्तोरामाशय इति स्मृतः", "अशितं खादितं पीतं लीढं चात्र विपच्यते", "आमाशयगतः पाकमाहारः प्राप्य केवलम्", "पक्वः सर्वाशयं पश्चाद्धमनीभिः प्रपद्यते"], "प्राणी की नाभि और स्तनों के बीच का भाग आमाशय कहा गया है; खाया, चबाया, पिया और चाटा हुआ [चारों प्रकार का आहार] यहीं पचता है। आमाशय में पहुँचा हुआ आहार पूर्ण पाक प्राप्त करके, पक जाने के बाद, धमनियों द्वारा सारे शरीर में पहुँचता है।")}
""",
    infographic="""
```
कुक्षि (stomach)  ┌──────────────┐
                  │ ⅓ मूर्त (solid) │
                  │ ⅓ द्रव (liquid) │
                  │ ⅓ वात-पित्त-कफ │
                  └──────────────┘
अमात्रा ── हीन → वात विकार, बल-ओज क्षय
        └─ अति → त्रिदोष प्रकोप → आमप्रदोष ─┬─ विसूचिका (ऊर्ध्व + अध: निकास)
                                           └─ अलसक (निकास नहीं) → दण्डालसक (असाध्य)
विरुद्ध/अध्यशन/अजीर्णाशन → आमविष (परम असाध्य)
```""",
    clinical="""
The 'one-third rule' is a classical form of portion control; overeating causes post-prandial fullness, reflux and dyspepsia, and stress and poor sleep are known to slow gastric emptying (functional dyspepsia).
विसूचिका resembles acute gastroenteritis and cholera-like illness (dehydration is the danger — oral rehydration and referral); अलसक and दण्डालसक recall acute intestinal obstruction or ileus with rigid abdomen, a surgical emergency; आमविष resembles food poisoning with systemic toxicity.""",
    exam=dict(
        weight=EXAM_W,
        long=["Explain the concept of आहार मात्रा with त्रिविध कुक्षि, signs of मात्रावत् आहार and effects of हीन and अतिमात्र आहार (च. वि. २).", "Describe आमप्रदोष — विसूचिका, अलसक, दण्डालसक and आमविष."],
        short=["त्रिविध कुक्षि", "Role of mind in digestion (च. वि. २/९)", "दण्डालसक", "आमविष", "आमाशय — site of digestion"],
        viva=["What fills the third part of the stomach?", "Which आमप्रदोष shows no vomiting and diarrhoea?", "Why is आमविष परम असाध्य?", "Where is the आमाशय located per च. वि. २/१७?"],
    ),
    mistakes=[
        "Writing the third part as 'empty' or 'for air'. Charaka says it is for **वात, पित्त and श्लेष्मा**.",
        "Saying correct quantity guarantees good digestion. च. वि. २/४ says the **other आयतन** still decide the result, and २/९ adds the mind.",
        "Calling अलसक incurable. Only **दण्डालसक** and **आमविष** are असाध्य.",
    ],
    q=[
        ("त्रिविध कुक्षि में एक भाग किसके लिए?", ["वात-पित्त-श्लेष्मा", "जल", "अग्नि", "मल"], 0, "च. वि. २/३"),
        ("आमदोष के दो भेद", ["विसूचिका, अलसक", "अजीर्ण, विष्टब्ध", "अम्लपित्त, ग्रहणी", "छर्दि, अतीसार"], 0, "च. वि. २/१०"),
        ("आमविष परम असाध्य क्यों?", ["आशुकारी और विरुद्धोपक्रम", "दीर्घकालीन", "अल्प औषध", "मर्मगत"], 0, "च. वि. २/१२"),
        ("चरक के अनुसार आमाशय की स्थिति", ["नाभि और स्तनों के बीच", "हृदय के नीचे", "नाभि के नीचे", "कण्ठ और हृदय के बीच"], 0, "च. वि. २/१७"),
    ],
))

# ------------------------------------------------------------ Vi 3 जनपदोद्ध्वंसनीय
NOTES.append(dict(
    sec="vi", n=3, slug="janapadodhvamsaniya", node="y2-sa2-29",
    title="जनपदोद्ध्वंसनीय विमान — महामारी, आयु और काल-अकाल मृत्यु (epidemics, lifespan and timely/untimely death)",
    unit="Cha.Vi.03 — Janapadodhwansaneeya Vimanam Adhyaya · term 3",
    glance="""
On the bank of the गङ्गा near काम्पिल्य, आत्रेय warns that the seasons are going wrong and tells his disciples to collect medicines before the herbs lose their potency.
Why can one disease destroy a whole population (जनपदोद्ध्वंस) whose people differ in प्रकृति, आहार, बल and सत्त्व? Because four things are common to all: वायु, उदक (water), देश (land) and काल (season).
They worsen in difficulty of remedy in that order — वायु < जल < देश < काल; काल is the hardest to avoid.
Remedies: पञ्चकर्म, रसायन, medicines collected beforehand, and सद्वृत्त — truth, compassion, charity, worship, brahmacharya.
The root of the vitiation is अधर्म, and the root of अधर्म is प्रज्ञापराध; war (शस्त्र) and curse (अभिशाप) epidemics come from the same root.
Lifespan is not fixed: it depends on the balance of दैव (past deeds) and पुरुषकार (present effort), so there is both काल मृत्यु and अकाल मृत्यु.
The chapter ends with why fever patients are given warm water and the three kinds of अपतर्पण.""",
    objectives=[
        "List the four common factors of जनपदोद्ध्वंस and the signs of their vitiation (च. वि. ३/६–७).",
        "Explain the order of गरीयस्त्व (difficulty of remedy) among वायु, जल, देश, काल.",
        "Describe the management of epidemics and the role of सद्वृत्त and रसायन.",
        "Explain अधर्म and प्रज्ञापराध as the root cause, and शस्त्र- and अभिशाप-प्रभव जनपदोद्ध्वंस.",
        "Discuss दैव-पुरुषकार, नियत-अनियत आयु and काल-अकाल मृत्यु; explain उष्णोदक in ज्वर and त्रिविध अपतर्पण.",
    ],
    terms=[
        ("जनपदोद्ध्वंस", "destruction of a community — epidemic/pandemic", "च. वि. ३/५"),
        ("सामान्य भाव", "factors common to all people of a region", "च. वि. ३/६"),
        ("गरीयस्त्व", "greater gravity/difficulty of remedy", "च. वि. ३/९–१०"),
        ("अधर्म", "unrighteous conduct — root of vitiation", "च. वि. ३/२०"),
        ("दैव", "deeds of the previous life", "च. वि. ३/३०"),
        ("पुरुषकार", "effort in this life", "च. वि. ३/३०"),
        ("अकाल मृत्यु", "untimely death", "च. वि. ३/३८"),
        ("दोषावसेचन", "elimination of दोष (शोधन)", "च. वि. ३/४३–४४"),
    ],
    core=f"""
### 4.1 Four common factors

{shloka("vi3", "६", ["ते तु खल्विमे भावाः सामान्या जनपदेषु भवन्ति; तद्यथा- वायुः, उदकं, देशः, काल इति"], "जनपदों में ये भाव सब के लिए समान होते हैं — वायु, जल, देश और काल।")}

| भाव | Signs of vitiation (च. वि. ३/७, summary) |
|---|---|
| वायु | unseasonal, too still or too violent, too cold/hot/dry/moist, whirling, laden with unwholesome smell, vapour, sand, dust, smoke |
| उदक | grossly changed smell, colour, taste, touch; slimy; deserted by aquatic birds and animals; unpleasant |
| देश | abnormal colour, smell, taste, touch; full of reptiles, mosquitoes, flies, rats, owls, jackals; dried and lost crops; people who have abandoned धर्म, truth and modesty; meteors, earthquakes |
| काल | season shows opposite, excessive or deficient features |

{shloka("vi3", "८", ["विगुणेष्वपि खल्वेतेषु जनपदोद्ध्वंसकरेषु भावेषु भेषजेनोपपाद्यमानानामभयं भवति रोगेभ्य इति"], "इन जनपद-विनाशक भावों के विगुण होने पर भी जो लोग औषध से उपचारित होते हैं, उन्हें रोगों से भय नहीं होता।")}

### 4.2 Which is hardest to overcome

{shloka("vi3", "१०", ["वाताज्जलं जलाद्देशं देशात् कालं स्वभावतः", "विद्याद्दुष्परिहार्यत्वाद्गरीयस्तरमर्थवित्"], "अर्थ को जानने वाला वात से जल को, जल से देश को और देश से काल को स्वभावतः — कठिनता से दूर किए जा सकने के कारण — अधिक गम्भीर समझे।")}

{box("mem", "**वा-ज-दे-का** — each is harder to escape than the one before. You can shelter from wind, carry clean water, even leave a region, but no one can leave the season.")}

### 4.3 Management

In the epidemic, पञ्चविध कर्म (पञ्चकर्म) is the best medicine; रसायन, sustaining the body with medicines collected before the epidemic, and the conduct below protect life (च. वि. ३/१३–१८; the site's text of verses १२–१४ is garbled, so only the clean verse is quoted).

{shloka("vi3", "१५", ["सत्यं भूते दया दानं बलयो देवतार्चनम्", "सद्धृत्तस्यानुवृत्तिश्च प्रशमो गुप्तिरात्मनः"], "सत्य, प्राणियों पर दया, दान, बलि, देवताओं की पूजा, सद्वृत्त का पालन, मन की शान्ति और अपनी रक्षा।")}

### 4.4 Root cause — अधर्म and प्रज्ञापराध

{shloka("vi3", "२०", ["सर्वेषामप्यग्निवेश! वाय्वादीनां यद्वैगुण्यमुत्पद्यते तस्य मूलमधर्मः, तन्मूलं वाऽसत्कर्म पूर्वकृतं; तयोर्योनिः प्रज्ञापराध एव"], "हे अग्निवेश! वायु आदि सबमें जो विगुणता उत्पन्न होती है उसका मूल अधर्म है, अथवा पूर्वजन्म में किया गया असत् कर्म; और उन दोनों का उत्पत्ति-स्थान प्रज्ञापराध ही है।", part=True)}

When rulers abandon धर्म, the people follow, the gods withdraw, the seasons go wrong, rain fails or comes wrongly, winds blow wrongly, waters dry up and plants lose their nature — and the population perishes (च. वि. ३/२०). Epidemics from **शस्त्र** (war, born of greed, anger, delusion, pride) and from **अभिशाप** (curse of elders and sages who were insulted) also have अधर्म as their cause (३/२१–२३). Charaka traces the decline of lifespan through the युग: greed in कृतयुग → deceit in त्रेता → loss of a quarter of धर्म in each age (३/२४–२५).

### 4.5 Is lifespan fixed? दैव and पुरुषकार

{shloka("vi3", "२९–३०", ["इहाग्निवेश! भूतानामायुर्युक्तिमपेक्षते", "दैवे पुरुषकारे च स्थितं ह्यस्य बलाबलम्", "दैवमात्मकृतं विद्यात् कर्म यत् पौर्वदैहिकम्", "स्मृतः पुरुषकारस्तु क्रियते यदिहापरम्"], "हे अग्निवेश! प्राणियों की आयु युक्ति [उचित उपाय] पर निर्भर है; उसका बल-अबल दैव और पुरुषकार में स्थित है। पूर्व-देह में अपने द्वारा किया गया कर्म दैव है, और इस जन्म में जो किया जाता है वह पुरुषकार कहलाता है।")}

{shloka("vi3", "३६", ["तस्माद्धितोपचारमूलं जीवितम्, अतो विपर्ययान्मृत्युः"], "इसलिए जीवन का मूल हितकर उपचार है, और इसके विपरीत [आचरण] से मृत्यु होती है।", part=True)}

The axle simile (३/३८): an axle with all its qualities, properly used, wears out only at the end of its natural span — that is **मृत्युः काले**; the same axle breaks early from overloading, bad roads, a broken wheel or careless driving — that is **मृत्युरकाले**. So life ends early from exertion beyond strength, wrong eating, excess sex, bad company, suppressing or forcing urges, poison, injury and neglect of treatment.

### 4.6 Warm water in fever and three kinds of अपतर्पण

Fever arises from the आमाशय, and warm water helps पाचन: it moves वात downward, kindles the fire, is digested quickly, dries कफ and relieves thirst even in small amounts. It is not given in पित्त-dominant fever with burning, giddiness, delirium or diarrhoea (३/४०).

{shloka("vi3", "४१", ["शीतेनोष्णकृतान् रोगाञ्छमयन्ति भिषग्विदः", "ये तु शीतकृता रोगास्तेषामुष्णं भिषग्जितम्"], "जानकार वैद्य उष्णता से उत्पन्न रोगों को शीत से शान्त करते हैं; और जो रोग शीत से उत्पन्न हैं, उनकी चिकित्सा उष्ण है।")}

{shloka("vi3", "४३", ["अपतर्पणमपि च त्रिविधं- लङ्घनं, लङ्घनपाचनं, दोषावसेचनं चेति"], "अपतर्पण भी तीन प्रकार का है — लङ्घन, लङ्घन-पाचन और दोषावसेचन [शोधन]।")}

| दोष बल | अपतर्पण | Simile (३/४४) |
|---|---|---|
| अल्प | लङ्घन | a little water dries in wind and sun |
| मध्य | लङ्घन + पाचन | moderate water dries with sun, wind and dust/ash thrown on it |
| बहु | दोषावसेचन | a pond is not drained without breaching the dyke |

{shloka("vi3", "४७–४८", ["अल्पोदकद्रुमो यस्तु प्रवातः प्रचुरातपः", "ज्ञेयः स जाङ्गलो देशः स्वल्परोगतमोऽपि च", "प्रचुरोदकवृक्षो यो निवातो दुर्लभातपः", "अनूपो बहुदोषश्च, समः साधारणो मतः"], "जहाँ जल और वृक्ष कम हों, हवा बहुत चले और धूप अधिक हो, उसे जाङ्गल देश जानें, जहाँ रोग बहुत कम होते हैं। जहाँ जल और वृक्ष बहुत हों, हवा न चले और धूप दुर्लभ हो, वह अनूप देश है, जो बहुत दोष वाला है; और [दोनों के लक्षण] समान हों तो वह साधारण देश माना गया है।")}
""",
    infographic="""
```
प्रज्ञापराध → अधर्म → वायु · जल · देश · काल विगुण → जनपदोद्ध्वंस
                     (गरीयस्त्व: वायु < जल < देश < काल)
             ├─ शस्त्रप्रभव (युद्ध)       ├─ अभिशापप्रभव (शाप)
उपाय: पञ्चकर्म · रसायन · पूर्व-संगृहीत औषध · सद्वृत्त (सत्य, दया, दान …)
आयु = दैव (पूर्वकर्म) ⇄ पुरुषकार (इह कर्म)  →  काल मृत्यु / अकाल मृत्यु (अक्ष उपमा)
```""",
    clinical="""
जनपदोद्ध्वंस is the classical frame for epidemics and pandemics: polluted air (respiratory epidemics, smog), contaminated water (cholera, hepatitis A/E), land/vector conditions (malaria, dengue, plague with rats) and seasonal shifts (influenza, climate-linked outbreaks).
Stockpiling medicines before an outbreak, prophylaxis, hygiene and social conduct parallel public-health preparedness, while 'अधर्म of rulers' maps to governance failures and war as drivers of epidemics.
दैव-पुरुषकार corresponds to the interaction of genetic predisposition with modifiable lifestyle risk factors.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe जनपदोद्ध्वंस — causes, features of vitiated वायु, जल, देश, काल, root cause and management (च. वि. ३).", "Discuss दैव and पुरुषकार, नियत-अनियत आयु and काल-अकाल मृत्यु."],
        short=["गरीयस्त्व of वायु, जल, देश, काल", "शस्त्र- and अभिशाप-प्रभव जनपदोद्ध्वंस", "Warm water in ज्वर", "त्रिविध अपतर्पण", "जाङ्गल, अनूप, साधारण देश"],
        viva=["Where was this chapter taught?", "Which of the four factors is hardest to avoid?", "Root of अधर्म?", "Define दैव.", "Which अपतर्पण for बहुदोष?"],
    ),
    mistakes=[
        "Ordering गरीयस्त्व as काल < देश < जल < वायु. Charaka goes **वायु → जल → देश → काल**, each harder than the previous.",
        "Saying lifespan is fixed by दैव. Charaka rejects the एकान्त view — strong पुरुषकार can overcome weak दैव (३/३३–३५).",
        "Giving warm water in every fever. It is avoided in पित्त-dominant fever with दाह, भ्रम, प्रलाप, अतिसार (३/४०).",
    ],
    q=[
        ("जनपदोद्ध्वंस के चार सामान्य भाव", ["वायु, उदक, देश, काल", "वात, पित्त, कफ, रक्त", "आहार, विहार, औषध, मन", "प्रकृति, सत्त्व, सात्म्य, बल"], 0, "च. वि. ३/६"),
        ("दैव किसे कहते हैं?", ["पूर्वदेह में किया गया अपना कर्म", "इस जन्म का प्रयत्न", "ग्रह-नक्षत्र", "ईश्वर की इच्छा"], 0, "च. वि. ३/३०"),
        ("बहुदोष में अपतर्पण", ["दोषावसेचन", "लङ्घन", "लङ्घन-पाचन", "बृंहण"], 0, "च. वि. ३/४४"),
        ("अल्प जल-वृक्ष, अधिक वायु-धूप वाला देश", ["जाङ्गल", "अनूप", "साधारण", "मरु-अनूप"], 0, "च. वि. ३/४७"),
    ],
))

# ------------------------------------------------------------ Vi 4 त्रिविधरोगविशेषविज्ञानीय
NOTES.append(dict(
    sec="vi", n=4, slug="trividha-roga-vishesha-vijnaniya", node="y2-sa2-30",
    title="त्रिविधरोगविशेषविज्ञानीय विमान — आप्तोपदेश, प्रत्यक्ष, अनुमान (three means of knowing a disease)",
    unit="Cha.Vi.04 — Trividha roga vishesha vijnyaneeya Adhyaya · term 3",
    glance="""
A disease is known in three ways: आप्तोपदेश (authoritative teaching), प्रत्यक्ष (direct perception) and अनुमान (inference).
The order matters: first learn from the आप्त, then examine with प्रत्यक्ष and अनुमान — you cannot recognise what you were never taught.
आप्तोपदेश tells the physician each disease's cause, origin, site, pain, form, sound-touch-colour-taste-smell, complications, growth-stage-decline, outcome, name and remedy.
प्रत्यक्ष uses every sense except taste; taste of the patient's body is inferred (lice leave a bitter body, flies come to a sweet one; dogs and crows eat जीव रक्त but not रक्तपित्त blood).
Many things can only be inferred: अग्नि by digestive power, बल by capacity for exercise, mind and emotions by behaviour.
A physician who does not enter the patient's inner self with the lamp of knowledge cannot treat disease.""",
    objectives=[
        "Name the three means of रोगविशेष विज्ञान and define each (च. वि. ४/३–४).",
        "State the qualities of an आप्त and whose words are not प्रमाण.",
        "Explain why आप्तोपदेश precedes प्रत्यक्ष and अनुमान (च. वि. ४/५).",
        "Describe examination by each sense and the inference of taste (च. वि. ४/७).",
        "List examples of भाव known by अनुमान (च. वि. ४/८).",
    ],
    terms=[
        ("आप्त", "an authority free from doubt, bias and attachment", "च. वि. ४/४"),
        ("आप्तोपदेश", "teaching of the आप्त; शब्द प्रमाण", "च. वि. ४/४"),
        ("प्रत्यक्ष", "what is perceived by oneself through senses and mind", "च. वि. ४/४"),
        ("अनुमान", "inference — reasoning based on युक्ति", "च. वि. ४/४"),
        ("युक्ति", "rational planning combining many factors", "च. वि. ४/४"),
        ("ज्ञानसमुदाय", "the combined body of the three means", "च. वि. ४/५"),
    ],
    core=f"""
### 4.1 Three means

{shloka("vi4", "३", ["त्रिविधं खलु रोगविशेषविज्ञानं भवति; तद्यथा आप्तोपदेशः, प्रत्यक्षम्, अनुमानं चेति"], "रोग के विशेष ज्ञान के तीन साधन हैं — आप्तोपदेश, प्रत्यक्ष और अनुमान।")}

{shloka("vi4", "४", ["आप्ता ह्यवितर्कस्मृतिविभागविदो निष्प्रीत्युपतापदर्शिनश्च", "प्रत्यक्षं तु खलु तद्यत् स्वयमिन्द्रियैर्मनसा चोपलभ्यते", "अनुमानं खलु तर्को युक्त्यपेक्षः"], "आप्त वे हैं जो सन्देहरहित, स्मृतियुक्त, विषय का विभाग जानने वाले और राग-द्वेष से रहित होकर देखने वाले हैं। ... प्रत्यक्ष वह है जो स्वयं इन्द्रियों और मन से जाना जाता है। अनुमान युक्ति पर आधारित तर्क है।", part=True)}

{box("key", "Whose word is **not** प्रमाण (च. वि. ४/४): मत्त (intoxicated), उन्मत्त (insane), मूर्ख (ignorant), रक्त (biased by attachment) and दुष्ट (malicious).")}

### 4.2 The order of examination

{shloka("vi4", "५", ["त्रिविधे त्वस्मिन् ज्ञानसमुदये पूर्वमाप्तोपदेशाज्ज्ञानं, ततः प्रत्यक्षानुमानाभ्यां परीक्षोपपद्यते", "किं ह्यनुपदिष्टं पूर्वं यत्तत् प्रत्यक्षानुमानाभ्यां परीक्षमाणो विद्यात्"], "इस त्रिविध ज्ञान-समुदाय में पहले आप्तोपदेश से ज्ञान होता है, उसके बाद प्रत्यक्ष और अनुमान से परीक्षा सम्भव होती है। जिसका पहले उपदेश ही नहीं हुआ, उसे प्रत्यक्ष और अनुमान से परीक्षा करने वाला क्या जानेगा?", part=True)}

{shloka("vi4", "५", ["तस्माद्द्विविधा परीक्षा ज्ञानवतां प्रत्यक्षम्, अनुमानं च;त्रिविधा वा सहोपदेशेन"], "इसलिए ज्ञानवानों के लिए परीक्षा दो प्रकार की है — प्रत्यक्ष और अनुमान; अथवा उपदेश के साथ तीन प्रकार की।", part=True)}

### 4.3 What आप्तोपदेश teaches

For each disease the authority tells: प्रकोपण (aggravating cause), योनि (source दोष), उत्थान (origin), आत्मा (nature), अधिष्ठान (site), वेदना, संस्थान, शब्द-स्पर्श-रूप-रस-गन्ध, उपद्रव, वृद्धि-स्थान-क्षय, उदर्क (outcome), नाम, योग (treatment) and what to do or avoid (च. वि. ४/६).

### 4.4 प्रत्यक्ष — every sense except taste

| Sense | What is examined (च. वि. ४/७) |
|---|---|
| श्रोत्र | अन्त्रकूजन (bowel sounds), crackling of joints and finger joints, voice, other body sounds |
| चक्षु | वर्ण, संस्थान, प्रमाण, छाया, प्रकृति and विकृति of the body |
| घ्राण | normal and abnormal body odours |
| स्पर्श (पाणि) | normal and abnormal touch |
| रसना | **not used** — taste is inferred |

{shloka("vi4", "७", ["रसं तु खल्वातुरशरीरगतमिन्द्रियवैषयिकमप्यनुमानादवगच्छेत्, न ह्यस्य प्रत्यक्षेण ग्रहणमुपपद्यते"], "रोगी के शरीर में स्थित रस, यद्यपि इन्द्रिय का विषय है, तो भी उसे अनुमान से जाने, क्योंकि उसका प्रत्यक्ष ग्रहण उचित नहीं है।", part=True)}

Taste is inferred by asking the patient (mouth taste), by lice leaving (body bitter/unpleasant), by flies gathering (body sweet), and, when unsure whether blood is healthy or रक्तपित्त, by whether dogs and crows eat it (च. वि. ४/७).

### 4.5 Things known by अनुमान

{shloka("vi4", "८", ["अग्निं जरणशक्त्या परीक्षेत, बलं व्यायामशक्त्या"], "अग्नि की परीक्षा पचाने की शक्ति से करे, बल की व्यायाम की शक्ति से।", part=True)}

| भाव | Inferred from (च. वि. ४/८) |
|---|---|
| अग्नि | जरण शक्ति (power of digestion) |
| बल | व्यायाम शक्ति |
| श्रोत्र आदि | grasping their objects |
| मन | अर्थ-अव्यभिचरण (steady contact with objects) |
| क्रोध, शोक, भय, हर्ष | अभिद्रोह, दैन्य, विषाद, आमोद |
| गूढलिङ्ग व्याधि | उपशय-अनुपशय |
| आयु क्षय | अरिष्ट |
| ग्रहणी मृदु/दारुण, स्वप्न, अभिप्राय | आतुर परिप्रश्न |

{shloka("vi4", "१२", ["ज्ञानबुद्धिप्रदीपेन यो नाविशति तत्त्ववित्", "आतुरस्यान्तरात्मानं न स रोगांश्चिकित्सति"], "जो तत्त्व जानने वाला [वैद्य] ज्ञान और बुद्धि के दीपक से रोगी के अन्तरात्मा में प्रवेश नहीं करता, वह रोगों की चिकित्सा नहीं कर पाता।")}
""",
    infographic="""
```
रोगविशेष विज्ञान
 ① आप्तोपदेश ─► ② प्रत्यक्ष (श्रोत्र · चक्षु · घ्राण · स्पर्श; रस ✗) ─► ③ अनुमान (तर्क + युक्ति)
        │                                                    │
  कारण…नाम…योग का ज्ञान                       अग्नि←जरण शक्ति · बल←व्यायाम शक्ति
                                               गूढलिङ्ग व्याधि←उपशय-अनुपशय · आयु←अरिष्ट
```""",
    clinical="""
The three प्रमाण correspond to the structure of clinical reasoning: textbook and guideline knowledge (आप्तोपदेश), history and physical examination by inspection, palpation, percussion-like listening and smell (प्रत्यक्ष), and differential diagnosis/inference from findings and investigations (अनुमान).
'Flies on the sweet body' recalls the ancient detection of glycosuria; judging digestive capacity and exercise tolerance are still used as functional measures (e.g. exercise tolerance in cardiac and lung disease).""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the three means of रोगविशेष विज्ञान and their application in diagnosis (च. वि. ४)."],
        short=["Qualities of आप्त", "Why आप्तोपदेश comes first", "Examination of रस (taste) of the patient's body", "भाव known by अनुमान"],
        viva=["Which sense is not used in प्रत्यक्ष परीक्षा?", "How is अग्नि examined?", "How is बल examined?", "Define अनुमान as per Charaka.", "How to know a गूढलिङ्ग व्याधि?"],
    ),
    mistakes=[
        "Saying रसना is used directly. Charaka says taste is to be **inferred** (अनुमान), not perceived.",
        "Listing four प्रमाण here. This chapter gives **three** — आप्तोपदेश, प्रत्यक्ष, अनुमान (युक्ति as a fourth प्रमाण is from सूत्रस्थान ११).",
        "Reversing the order. Knowledge comes **first from आप्तोपदेश**, then from प्रत्यक्ष and अनुमान.",
    ],
    q=[
        ("'अनुमानं खलु तर्को युक्त्यपेक्षः'", ["च. वि. ४/४", "च. सू. ११/२१", "च. शा. १/१", "च. नि. १/६"], 0, "च. वि. ४/४"),
        ("प्रत्यक्ष परीक्षा में किस इन्द्रिय का प्रयोग नहीं?", ["रसना", "घ्राण", "चक्षु", "श्रोत्र"], 0, "च. वि. ४/७"),
        ("बल की परीक्षा", ["व्यायाम शक्ति से", "जरण शक्ति से", "नाडी से", "स्वप्न से"], 0, "च. वि. ४/८"),
        ("गूढलिङ्ग व्याधि का ज्ञान", ["उपशय-अनुपशय से", "अरिष्ट से", "अभिप्राय से", "दैन्य से"], 0, "च. वि. ४/८"),
    ],
))

# ------------------------------------------------------------ Vi 5 स्रोतोविमान
NOTES.append(dict(
    sec="vi", n=5, slug="sroto-vimana", node="y2-sa2-31",
    title="स्रोतोविमान — त्रयोदश स्रोतस्, मूल और दुष्टि (thirteen body channels, their roots and vitiation)",
    unit="Cha.Vi.05 — Sroto vimana Adhyaya · term 3",
    glance="""
There are as many kinds of स्रोतस् (channels) as there are structural entities in the body; no tissue forms or wastes away without them, and they carry the धातु undergoing transformation.
Some say the body is just a collection of स्रोतस् — Charaka disagrees: the channels, what they carry and where they lie are distinct things.
Thirteen are named in brief: प्राण, उदक, अन्न, रस, रुधिर, मांस, मेद, अस्थि, मज्जा, शुक्र, मूत्र, पुरीष and स्वेद वह. दोष use all channels; the mind uses the whole living body.
Each has two मूल (roots) and specific signs of vitiation; each has its own causes (च. वि. ५/१०–२२).
Four signs of स्रोतोदुष्टि: अतिप्रवृत्ति, सङ्ग, सिराग्रन्थि and विमार्गगमन.
Treatment follows the disease: प्राणवह like श्वास, उदकवह like तृष्णा, अन्नवह like आमप्रदोष, and so on.""",
    objectives=[
        "Define स्रोतस् and explain why they are needed (च. वि. ५/३).",
        "List the 13 स्रोतस् with their two मूल each (च. वि. ५/७–८).",
        "Give the causes of vitiation of each स्रोतस् (च. वि. ५/१०–२२).",
        "State the four general signs of स्रोतोदुष्टि and the form of स्रोतस् (च. वि. ५/२४–२५).",
        "Outline the treatment principle for each group of स्रोतस् (च. वि. ५/२६–२८).",
    ],
    terms=[
        ("स्रोतस्", "channel; carries transforming धातु", "च. वि. ५/३"),
        ("मूल", "root — controlling seat of a channel", "च. वि. ५/८"),
        ("अयन", "pathway/carrier", "च. वि. ५/३"),
        ("अतिप्रवृत्ति", "excessive flow", "च. वि. ५/२४"),
        ("सङ्ग", "obstruction of flow", "च. वि. ५/२४"),
        ("सिराग्रन्थि", "nodular swelling of vessels", "च. वि. ५/२४"),
        ("विमार्गगमन", "flow into a wrong route", "च. वि. ५/२४"),
        ("वपावहन", "omentum", "च. वि. ५/८"),
    ],
    core=f"""
### 4.1 What is a स्रोतस्

{shloka("vi5", "३", ["यावन्तः पुरुषे मूर्तिमन्तो भावविशेषास्तावन्त एवास्मिन् स्रोतसां प्रकारविशेषाः", "सर्वे हि भावा पुरुषे नान्तरेण स्रोतांस्यभिनिर्वर्तन्ते, क्षयं वाऽप्यभिगच्छन्ति", "स्रोतांसि खलु परिणाममापद्यमानानां धातूनामभिवाहीनि भवन्त्ययनार्थेन"], "पुरुष में जितने मूर्तिमान् [साकार] भाव-विशेष हैं, उतने ही स्रोतसों के प्रकार हैं। पुरुष में कोई भी भाव स्रोतसों के बिना न उत्पन्न होता है, न क्षय को प्राप्त होता है। स्रोतस् परिणाम को प्राप्त होते हुए धातुओं को, मार्ग होने के कारण, वहन करते हैं।")}

{box("key", "Charaka refutes the view that 'the body is only स्रोतस्': **the owner of the channels, what they carry, what they do not carry, and where they are located are all different from the channels** (च. वि. ५/४). Synonyms (५/९): सिरा, धमनी, रसायनी, रसवाहिनी, नाडी, पन्था, मार्ग, शरीरच्छिद्र, संवृतासंवृत, स्थान, आशय, निकेत.")}

### 4.2 The thirteen स्रोतस् — मूल

{shloka("vi5", "८", ["तत्र प्राणवहानां स्रोतसां हृदयं मूलं महास्रोतश्च", "रसवहानां स्रोतसां हृदयं मूलं दश च धमन्यः", "शोणितवहानां स्रोतसां यकृन्मूलं प्लीहा च", "मेदोवहानां स्रोतसां वृक्कौ मूलं वपावहनं च"], "प्राणवह स्रोतसों का मूल हृदय और महास्रोतस् है। ... रसवह स्रोतसों का मूल हृदय और दस धमनियाँ हैं; शोणितवह का यकृत् और प्लीहा; ... मेदोवह का दोनों वृक्क और वपावहन।", part=True)}

| स्रोतस् | मूल (च. वि. ५/८) | Signs of दुष्टि | Main causes (५/१०–२२) |
|---|---|---|---|
| प्राणवह | हृदय, महास्रोतस् | breathing too much/too little, irregular, noisy, painful | क्षय, वेग-धारण, रौक्ष्य, व्यायाम when hungry |
| उदकवह | तालु, क्लोम | dryness of tongue, palate, lips, throat, क्लोम; extreme thirst | heat, आम, fear, alcohol, very dry food |
| अन्नवह | आमाशय, वाम पार्श्व | aversion to food, अरोचक, अविपाक, छर्दि | excess/untimely/unwholesome food, weak अग्नि |
| रसवह | हृदय, दश धमनी | as रस-प्रदोष (च. सू. २८) | गुरु, शीत, अति-स्निग्ध, excess food, overthinking |
| रक्तवह | यकृत्, प्लीहा | as रक्त-प्रदोष | विदाही, स्निग्ध-उष्ण, liquid food; sun and fire |
| मांसवह | स्नायु, त्वक् | as मांस-प्रदोष | अभिष्यन्दी, स्थूल, गुरु food; day sleep after meals |
| मेदोवह | वृक्क, वपावहन | as मेद-प्रदोष | no exercise, day sleep, fatty food, वारुणी |
| अस्थिवह | मेद, जघन | as अस्थि-प्रदोष | excess exercise, jolting, bone injury, वातल food |
| मज्जवह | अस्थि, सन्धि | as मज्जा-प्रदोष | crushing, अभिष्यन्द, injury, compression, विरुद्ध food |
| शुक्रवह | वृषण, शेफ | as शुक्र-प्रदोष | untimely/improper sex, suppression, excess sex, surgery-क्षार-अग्नि |
| मूत्रवह | बस्ति, वङ्क्षण | urine too much/too little, frequent, thick, painful | eating/drinking/sex while urge present, suppression |
| पुरीषवह | पक्वाशय, स्थूलगुद | difficult, scanty, noisy, painful, too liquid/hard/much | suppression, overeating, अजीर्ण, अध्यशन |
| स्वेदवह | मेद, लोमकूप | no sweat or excess sweat, rough or too smooth skin, burning, horripilation | exercise, heat, irregular hot/cold, anger-grief-fear |

{shloka("vi5", "१०", ["क्षयात् सन्धारणाद्रौक्ष्याद्व्यायामात् क्षुधितस्य च", "प्राणवाहीनि दुष्यन्ति स्रोतांस्यन्यैश्च दारुणैः"], "क्षय, [वेगों के] सन्धारण, रूक्षता, भूखे रहकर व्यायाम करने और अन्य कठोर कारणों से प्राणवाही स्रोतस् दूषित होते हैं।")}

### 4.3 General rules of स्रोतोदुष्टि

{shloka("vi5", "२३", ["आहारश्च विहारश्च यः स्याद्दोषगुणैः समः", "धातुभिर्विगुणश्चापि स्रोतसां स प्रदूषकः"], "जो आहार और विहार दोषों के गुणों के समान और धातुओं के गुणों के विपरीत हो, वह स्रोतसों को दूषित करने वाला है।")}

{shloka("vi5", "२४", ["अतिप्रवृत्तिः सङ्गो वा सिराणां ग्रन्थयोऽपि वा", "विमार्गगमनं चापि स्रोतसां दुष्टिलक्षणम्"], "अति-प्रवृत्ति, सङ्ग [रुकावट], सिराओं में ग्रन्थियाँ और विमार्ग-गमन — ये स्रोतसों की दुष्टि के लक्षण हैं।")}

{shloka("vi5", "२५", ["स्वधातुसमवर्णानि वृत्तस्थूलान्यणूनि च", "स्रोतांसि दीर्घाण्याकृत्या प्रतानसदृशानि च"], "स्रोतस् अपनी धातु के समान वर्ण वाले, गोल, स्थूल और सूक्ष्म, लम्बे तथा आकृति में बेल [लता के फैलाव] के समान होते हैं।")}

### 4.4 Treatment

प्राण-, उदक- and अन्नवह: treat as श्वास, तृष्णा and आमप्रदोष respectively; रस आदि धातुवह: as in विविधाशितपीतीय (च. सू. २८); मूत्र-, पुरीष- and स्वेदवह: as मूत्रकृच्छ्र, अतिसार and ज्वर (च. वि. ५/२६–२८).
""",
    infographic="""
```
            स्रोतोदुष्टि लक्षण
   अतिप्रवृत्ति   सङ्ग   सिराग्रन्थि   विमार्गगमन
प्राण·उदक·अन्न │ रस·रक्त·मांस·मेद·अस्थि·मज्जा·शुक्र │ मूत्र·पुरीष·स्वेद   = १३
 श्वास·तृष्णा·आम │      विविधाशितपीतीय चिकित्सा       │ मूत्रकृच्छ्र·अतिसार·ज्वर
```""",
    clinical="""
स्रोतस् correspond loosely to organ systems and transport pathways: प्राणवह ~ respiratory (with cardiac link), उदकवह ~ fluid balance/thirst regulation (palate, pancreas-like क्लोम is debated), अन्नवह ~ upper GI, रक्तवह ~ liver/spleen and haematopoiesis, मूत्रवह ~ urinary tract, पुरीषवह ~ colon/rectum, स्वेदवह ~ sweat glands and skin.
The four दुष्टि patterns parallel modern pathology: hypersecretion/haemorrhage (अतिप्रवृत्ति), obstruction/stenosis (सङ्ग), nodules, varicosities, tumours (ग्रन्थि) and fistula or abnormal routing (विमार्गगमन).""",
    exam=dict(
        weight=EXAM_W,
        long=["Define स्रोतस्. Describe the मूल, दुष्टि कारण and दुष्टि लक्षण of the 13 स्रोतस् (च. वि. ५)."],
        short=["Definition and synonyms of स्रोतस्", "स्रोतोदुष्टि लक्षण", "प्राणवह स्रोतस्", "मेदोवह स्रोतस्", "Shape of स्रोतस्"],
        viva=["How many स्रोतस् are listed in च. वि. ५?", "मूल of उदकवह?", "मूल of मेदोवह?", "मूल of स्वेदवह?", "Four signs of स्रोतोदुष्टि?"],
    ),
    mistakes=[
        "Writing 14 or 16 स्रोतस्. Charaka's list here is **13**; मनोवह is not a numbered स्रोतस् in this chapter (the mind uses the whole body).",
        "Mixing मूल: मेदोवह = **वृक्क + वपावहन**, अस्थिवह = **मेद + जघन**, स्वेदवह = **मेद + लोमकूप**.",
        "Saying the body is merely a collection of स्रोतस् — that is the view Charaka **rejects** (५/४).",
    ],
    q=[
        ("उदकवह स्रोतस् के मूल", ["तालु और क्लोम", "हृदय और महास्रोतस्", "वृक्क और वपावहन", "बस्ति और वङ्क्षण"], 0, "च. वि. ५/८"),
        ("शुक्रवह स्रोतस् के मूल", ["वृषण और शेफ", "अस्थि और सन्धि", "मेद और जघन", "पक्वाशय और स्थूलगुद"], 0, "च. वि. ५/८"),
        ("स्रोतोदुष्टि लक्षण में नहीं है", ["वर्णभेद", "अतिप्रवृत्ति", "सङ्ग", "विमार्गगमन"], 0, "च. वि. ५/२४"),
        ("स्वेदवह स्रोतस् के मूल", ["मेद और लोमकूप", "त्वक् और स्नायु", "यकृत् और प्लीहा", "हृदय और दश धमनी"], 0, "च. वि. ५/८"),
    ],
))

# ------------------------------------------------------------ Vi 6 रोगानीक
NOTES.append(dict(
    sec="vi", n=6, slug="roganika-vimana", node="y2-sa2-32",
    title="रोगानीक विमान — रोग वर्गीकरण, मानस दोष, अग्नि और देह-प्रकृति (classification of disease, agni and constitution)",
    unit="Cha.Vi.06 — Roganika vimana Adhyaya · term 3",
    glance="""
रोगानीक (groups of disease) are classified in pairs by five bases: प्रभाव (साध्य/असाध्य), बल (मृदु/दारुण), अधिष्ठान (मन/शरीर), निमित्त (निज/आगन्तु) and आशय (आमाशय/पक्वाशय) — ten groups; or one, because all disease is दुःख; or countless.
दोष are countable, diseases are not. रज and तम are the मानस दोष; वात, पित्त, कफ the शारीर दोष. Both are provoked by the same three causes.
रज and तम are always bound together; शारीर दोष of one site combine as संसर्ग or सन्निपात; the अनुबन्ध्य (primary) and अनुबन्ध (secondary) are told apart.
अग्नि is fourfold by strength — तीक्ष्ण (पित्त), मन्द (कफ), सम (balanced) and विषम (वात).
Charaka argues that true वात/पित्त/कफ 'प्रकृति' are really वातल/पित्तल/श्लेष्मल persons — always slightly unwell — and gives each a regimen.""",
    objectives=[
        "Classify रोगानीक by the five bases and explain एकत्व and बहुत्व (च. वि. ६/३).",
        "Name मानस and शारीर दोष with examples of their disorders (च. वि. ६/५).",
        "Explain अनुबन्ध्य–अनुबन्ध and the fixed bond of रज–तम (च. वि. ६/९–११).",
        "Describe the four kinds of अग्नि and their link to दोष (च. वि. ६/१२).",
        "Discuss the debate on दोष प्रकृति and the regimen of वातल, पित्तल, श्लेष्मल persons (च. वि. ६/१३–१८).",
    ],
    terms=[
        ("रोगानीक", "group/army of diseases — classification", "च. वि. ६/३"),
        ("मानस दोष", "रज and तम", "च. वि. ६/५"),
        ("अनुबन्ध्य", "primary, independent दोष/disease", "च. वि. ६/११"),
        ("अनुबन्ध", "secondary, dependent दोष/disease", "च. वि. ६/११"),
        ("तीक्ष्णाग्नि", "strong fire — tolerates all errors", "च. वि. ६/१२"),
        ("विषमाग्नि", "irregular fire — वात dominance", "च. वि. ६/१२"),
        ("वातल", "person with वात excess (not true प्रकृति)", "च. वि. ६/१३"),
    ],
    core=f"""
### 4.1 Ten रोगानीक

{shloka("vi6", "३", ["द्वे रोगानीके भवतः प्रभावभेदेन- साध्यम्, असाध्यं च; द्वे रोगानीके बलभेदेन- मृदु, दारुणं च;", "एकत्वं तावदेकमेव रोगानीकं, दुःखसामान्यात्; बहुत्वं तु दश रोगानीकानि प्रभावभेदादिना भवन्ति;"], "प्रभाव-भेद से रोगों के दो समूह हैं — साध्य और असाध्य; बल-भेद से दो — मृदु और दारुण; ... एकत्व [की दृष्टि] से रोगानीक एक ही है, क्योंकि [सब में] दुःख समान है; बहुत्व से प्रभाव-भेद आदि के अनुसार दस रोगानीक होते हैं।", part=True)}

| आधार | दो रोगानीक |
|---|---|
| प्रभाव | साध्य · असाध्य |
| बल | मृदु · दारुण |
| अधिष्ठान | मनोऽधिष्ठान · शरीराधिष्ठान |
| निमित्त | स्वधातुवैषम्य (निज) · आगन्तु |
| आशय | आमाशयसमुत्थ · पक्वाशयसमुत्थ |

### 4.2 Two kinds of दोष

{shloka("vi6", "५", ["रजस्तमश्च मानसौ दोषौ", "वातपित्तश्लेष्माणस्तु खलु शारीरा दोषाः"], "रज और तम मानस दोष हैं। ... वात, पित्त और श्लेष्मा शारीर दोष हैं।", part=True)}

मानस विकार: काम, क्रोध, लोभ, मोह, ईर्ष्या, मान, मद, शोक, चिन्ता, उद्वेग, भय, हर्ष. शारीर विकार: ज्वर, अतीसार, शोफ, शोष, श्वास, मेह, कुष्ठ आदि (च. वि. ६/५).

{shloka("vi6", "६", ["तत्र खल्वेषां द्वयानामपि दोषाणां त्रिविधं प्रकोपणं; तद्यथा- असात्म्येन्द्रियार्थसंयोगः, प्रज्ञापराधः परिणामश्चेति"], "इन दोनों प्रकार के दोषों के प्रकोप के तीन कारण हैं — असात्म्य इन्द्रियार्थ-संयोग, प्रज्ञापराध और परिणाम।")}

{shloka("vi6", "९", ["नियतस्त्वनुबन्धो रजस्तमसोः परस्परं, न ह्यरजस्कं तमः प्रवर्तते"], "रज और तम का परस्पर अनुबन्ध नियत है, क्योंकि रज के बिना तम प्रवृत्त नहीं होता।")}

{box("key", "**अनुबन्ध्य** = स्वतन्त्र, व्यक्तलिङ्ग, responds to its own cause and treatment; **अनुबन्ध** = the opposite. If all three दोष show अनुबन्ध्य features it is सन्निपात; if two, संसर्ग (च. वि. ६/११).")}

### 4.3 Four kinds of अग्नि

{shloka("vi6", "१२", ["अग्निषु तु शारीरेषु चतुर्विधो विशेषो बलभेदेन भवति", "तद्यथा- तीक्ष्णो, मन्दः, समो, विषमश्चेति", "तत्र तीक्ष्णोऽग्निः सर्वापचारसहः, तद्विपरीतलक्षणस्तु मन्दः, समस्तु खल्वपचारतो विकृतिमापद्यतेऽनपचारतस्तु प्रकृताववतिष्ठते,", "समलक्षणविपरीतलक्षणस्तु विषम इति"], "शरीर की अग्नियों में बल-भेद से चार प्रकार का विशेष होता है — तीक्ष्ण, मन्द, सम और विषम। तीक्ष्ण अग्नि सब अपचारों को सह लेती है; उसके विपरीत लक्षण वाली मन्द है; सम अग्नि अपचार से विकृत होती है और अपचार न हो तो प्रकृति में स्थित रहती है; सम के लक्षणों से विपरीत लक्षण वाली विषम है।", part=True)}

| अग्नि | दोष | Feature |
|---|---|---|
| सम | सम वात-पित्त-कफ | normal; disturbed only by misuse |
| विषम | वात | irregular — sometimes digests, sometimes not |
| तीक्ष्ण | पित्त | tolerates every dietary error |
| मन्द | कफ | weak; digests even small meals poorly |

### 4.4 Are there वात/पित्त/कफ प्रकृति?

{shloka("vi6", "१३", ["समवातपित्तश्लेष्माणं ह्यरोगमिच्छन्ति भिषजः", "सन्ति तु खलु वातलाः पित्तलाः श्लेष्मलाश्च, अप्रकृतिस्थास्तु ते ज्ञेयाः"], "वैद्य सम वात-पित्त-श्लेष्मा वाले व्यक्ति को ही निरोग मानते हैं। ... [पर] वातल, पित्तल और श्लेष्मल [व्यक्ति] अवश्य होते हैं; उन्हें अप्रकृतिस्थ [प्रकृति में स्थित नहीं] जानना चाहिए।", part=True)}

{box("exam", "Charaka's argument: health = प्रकृति = सम दोष, and treatment aims at that; so people with one दोष in excess are not 'प्रकृतिस्थ' but **वातल/पित्तल/श्लेष्मल** — prone to diseases of their दोष, which are usually strong. (In च. वि. ८/९५–१०० the same idea is applied as दोष प्रकृति for examination.)")}

| Person | Regimen (अवजयन) (च. वि. ६/१६–१८) |
|---|---|
| वातल | स्नेह-स्वेद, मृदु शोधन with स्नेह-उष्ण-मधुर-अम्ल-लवण; अभ्यङ्ग, उपनाह, संवाहन; शतपाक/सहस्रपाक तैल; बस्ति; comfort |
| पित्तल | सर्पि पान, अधो दोषहरण (विरेचन); मधुर-तिक्त-कषाय-शीत food; cool fragrances, pearls, moonlit terraces, music, friends |
| श्लेष्मल | तीक्ष्ण-उष्ण शोधन; रूक्ष, कटु-तिक्त-कषाय food; running, jumping, waking, exercise, उन्मर्दन; old मद्य, धूमपान, उपवास; denial of comfort |

{shloka("vi6", "१९", ["सर्वरोगविशेषज्ञः सर्वकार्यविशेषवित्", "सर्वभेषजतत्त्वज्ञो राज्ञः प्राणपतिर्भवेदिति"], "जो सब रोगों के विशेषों को जानता है, सब कार्यों के विशेषों को जानता है और सब औषधियों का तत्त्व जानता है, वह राजा का प्राणरक्षक [वैद्य] होने योग्य है।")}
""",
    infographic="""
```
रोगानीक: १ (दुःख-सामान्य) │ १० (५ आधार × २) │ असंख्य
दोष: मानस (रज-तम: नियत अनुबन्ध)   शारीर (वात-पित्त-कफ: संसर्ग / सन्निपात)
       └──── प्रकोपण: असात्म्येन्द्रियार्थसंयोग · प्रज्ञापराध · परिणाम ────┘
अग्नि:  सम (समदोष) · विषम (वात) · तीक्ष्ण (पित्त) · मन्द (कफ)
```""",
    clinical="""
The paired classification resembles modern axes: prognosis (curable vs incurable/chronic), severity (mild vs severe), psychiatric vs somatic, endogenous vs exogenous (trauma, infection), and upper vs lower GI origin.
The four अग्नि types map onto digestive phenotypes: irregular appetite and bowel habit (IBS-like, विषम), hyperacidity/hypermetabolism (तीक्ष्ण), sluggish digestion with heaviness (मन्द).
Charaka's view that a dominant-दोष person is 'not fully healthy' resembles the idea of predisposition or a risk phenotype that needs a tailored lifestyle.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the classification of रोगानीक and the concept of मानस and शारीर दोष (च. वि. ६).", "Describe the four types of अग्नि and the regimen for वातल, पित्तल and श्लेष्मल persons."],
        short=["दश रोगानीक", "अनुबन्ध्य and अनुबन्ध", "चतुर्विध अग्नि", "Charaka's view on दोष प्रकृति (च. वि. ६/१३)"],
        viva=["How many रोगानीक by बहुत्व?", "Name the मानस दोष.", "Which अग्नि tolerates all dietary errors?", "Which दोष causes विषमाग्नि?", "Why is रोगानीक one?"],
    ),
    mistakes=[
        "Pairing विषमाग्नि with कफ. **विषम = वात, तीक्ष्ण = पित्त, मन्द = कफ**.",
        "Saying रज and तम can occur alone. Their bond is **नियत** — तम never acts without रज.",
        "Forgetting that the same three causes provoke both मानस and शारीर दोष (च. वि. ६/६).",
    ],
    q=[
        ("एकत्व से रोगानीक एक क्यों?", ["दुःख सामान्य से", "दोष सामान्य से", "हेतु सामान्य से", "अधिष्ठान सामान्य से"], 0, "च. वि. ६/३"),
        ("मानस दोष", ["रज और तम", "सत्त्व और रज", "काम और क्रोध", "वात और पित्त"], 0, "च. वि. ६/५"),
        ("'सर्वापचारसह' अग्नि", ["तीक्ष्ण", "मन्द", "सम", "विषम"], 0, "च. वि. ६/१२"),
        ("वातल पुरुष में अग्नि", ["विषम", "तीक्ष्ण", "मन्द", "सम"], 0, "च. वि. ६/१२"),
    ],
))

# ------------------------------------------------------------ Vi 7 व्याधितरूपीय
NOTES.append(dict(
    sec="vi", n=7, slug="vyadhita-rupiya", node="y2-sa2-33",
    title="व्याधितरूपीय विमान — गुरु-लघु व्याधित और विंशति क्रिमि (deceptive look of the patient; twenty worms)",
    unit="Cha.Vi.07 — Vyadhita rupeeya vimana Adhyaya · term 3",
    glance="""
Two patients can look the opposite of what they are: a गुरुव्याधित (seriously ill) with strong सत्त्व, बल and body looks mildly ill, and a लघुव्याधित (mildly ill) with weak सत्त्व looks seriously ill.
A physician who judges by the eye alone gives mild शोधन to the first (provoking दोष further) and strong शोधन to the second (draining and harming the body) — so examine everything, every way.
The second half deals with क्रिमि: twenty kinds besides the सहज (normal, harmless) ones, grouped by origin into four — पुरीषज, श्लेष्मज, शोणितज and मलज.
For each, Charaka gives समुत्थान, स्थान, संस्थान, वर्ण, नाम, प्रभाव and चिकित्सा.
Treatment in three steps — अपकर्षण (removal), प्रकृतिविघात (making the body hostile to the worms) and निदान परिवर्जन (avoiding causes) — and this triad is the model for every disease: संशोधन, संशमन, निदान परिवर्जन.""",
    objectives=[
        "Explain गुरुव्याधित and लघुव्याधित and the errors of judging by appearance (च. वि. ७/३–७).",
        "Classify the twenty क्रिमि into four groups and give their names (च. वि. ७/९–१३).",
        "Describe the स्थान, संस्थान, वर्ण and प्रभाव of each group.",
        "Explain the three-step क्रिमि चिकित्सा and the four kinds of अपकर्षण (च. वि. ७/१४–१५).",
        "Relate the क्रिमि treatment triad to the general treatment of all diseases (च. वि. ७/२९–३०).",
    ],
    terms=[
        ("गुरुव्याधित", "seriously ill person", "च. वि. ७/३"),
        ("लघुव्याधित", "mildly ill person", "च. वि. ७/३"),
        ("सहज क्रिमि", "normal, non-pathogenic organisms", "च. वि. ७/९"),
        ("अपकर्षण", "extraction/removal", "च. वि. ७/१४"),
        ("प्रकृतिविघात", "destroying the conditions that breed worms", "च. वि. ७/१४"),
        ("निदान परिवर्जन", "avoidance of causes", "च. वि. ७/१४"),
        ("क्रिमिकोष्ठ", "patient with worms in the gut", "च. वि. ७/१६"),
    ],
    core=f"""
### 4.1 Two deceptive patients

{shloka("vi7", "३", ["इह खलु द्वौ पुरुषौ व्याधितरूपौ भवतः- गुरुव्याधितः, लघुव्याधितश्च", "गुरुव्याधित एकः सत्त्वबलशरीरसम्पदुपेतत्वाल्लघुव्याधित इव दृश्यते, लघुव्याधितोऽपरः सत्त्वादीनामधमत्वाद्गुरुव्याधित इव दृश्यते"], "व्याधित के रूप वाले दो पुरुष होते हैं — गुरुव्याधित और लघुव्याधित। एक गुरुव्याधित [गम्भीर रोगी] सत्त्व, बल और शरीर-सम्पत्ति से युक्त होने के कारण लघुव्याधित जैसा दिखता है; दूसरा लघुव्याधित सत्त्व आदि के अधम होने से गुरुव्याधित जैसा दिखता है।", part=True)}

{shloka("vi7", "४", ["नहि ज्ञानावयवेन कृत्स्ने ज्ञेये विज्ञानमुत्पद्यते"], "ज्ञान के एक अंश से पूरे ज्ञेय [विषय] का विज्ञान उत्पन्न नहीं होता।", part=True)}

| Misjudged as | Given | Result (च. वि. ७/४) |
|---|---|---|
| गुरुव्याधित seen as लघु | मृदु शोधन | दोष only stirred up — disease worsens |
| लघुव्याधित seen as गुरु | तीक्ष्ण शोधन | दोष over-eliminated — body wasted |

{shloka("vi7", "७", ["प्राज्ञास्तु सर्वमाज्ञाय परीक्ष्यमिह सर्वथा", "न स्खलन्ति प्रयोगेषु भेषजानां कदाचन"], "बुद्धिमान् [वैद्य] यहाँ परीक्षा योग्य सब कुछ सब प्रकार से जानकर औषधियों के प्रयोग में कभी नहीं चूकते।")}

### 4.2 Twenty क्रिमि in four groups

{shloka("vi7", "९", ["विंशतिविधाः क्रिमयः पूर्वमुद्दिष्टा नानाविधेन प्रविभागेनान्यत्र सहजेभ्यः;", "ते पुनः प्रकृतिभिर्विभज्यमानाश्चतुर्विधा भवन्ति; तद्यथा- पुरीषजाः, श्लेष्मजाः, शोणितजा, मलजाश्चेति"], "सहज [क्रिमियों] के अतिरिक्त बीस प्रकार के क्रिमि पहले [सूत्रस्थान में] अनेक प्रकार के विभाग से बताए गए हैं; वे उत्पत्ति के आधार पर विभाजित करने पर चार प्रकार के होते हैं — पुरीषज, श्लेष्मज, शोणितज और मलज।", part=True)}

| Group | Cause / स्थान | Form, colour | Names | प्रभाव |
|---|---|---|---|---|
| मलज (बाह्य, 2) | uncleanliness; hair, beard, body hair, eyelashes, clothes | tiny, sesame-like, many legs; black, white | यूका, पिपीलिका | itching, rashes, papules |
| शोणितज (6) | same causes as कुष्ठ; रक्तवाहिनी धमनी | tiny, round, legless, some invisible; copper-red | केशाद, लोमाद, लोमद्वीप, सौरस, औडुम्बर, जन्तुमातर | loss of hair, nails; itching and crawling in wounds; eat skin, vessels, muscles when grown |
| श्लेष्मज (7) | milk, गुड, sesame, fish, आनूप meat, flour, incompatible food; आमाशय | white broad; round earthworm-like; long thread-like | अन्त्राद, उदराद, हृदयचर, चुरु, दर्भपुष्प, सौगन्धिक, महागुद | nausea, salivation, अरोचक, ज्वर, मूर्च्छा, vomiting, wasting |
| पुरीषज (5) | same as श्लेष्मज; पक्वाशय | thin, white, woollen-thread-like; or thick, coloured | ककेरुक, मकेरुक, लेलिह, सशूलक, सौसुराद | loose stool, wasting, anal itching, crawling out of anus |

{box("mem", "**2 + 6 + 7 + 5 = 20** — मलज 2, शोणितज 6, श्लेष्मज 7, पुरीषज 5.")}

### 4.3 Three-step treatment

{shloka("vi7", "१४", ["तत्र सर्वक्रिमीणामपकर्षणमेवादितः कार्यं, ततः प्रकृतिविघातः, अनन्तरं निदानोक्तानां भावानामनुपसेवनमिति"], "सब क्रिमियों में पहले अपकर्षण ही करना चाहिए, उसके बाद प्रकृतिविघात, और फिर निदान में कहे गए भावों का सेवन न करना।")}

{shloka("vi7", "१५", ["तच्चतुर्विधं; तद्यथा- शिरोविरेचनं, वमनं, विरेचनम्, आस्थापनं च"], "वह [औषध द्वारा अपकर्षण] चार प्रकार का है — शिरोविरेचन, वमन, विरेचन और आस्थापन।", part=True)}

Practical sequence (च. वि. ७/१६–२६): 6–7 days of स्नेह-स्वेद; the evening before, feed the very foods that breed worms (milk, गुड, दधि, sesame, fish) to draw them into the gut; next morning आस्थापन with मूलक-सर्षप-लशुन-करञ्ज-शिग्रु decoction in गोमूत्र, then वमन-विरेचन (मदनफल-पिप्पली with त्रिवृत्), bathing with शैखरिक (अपामार्ग) decoction, पेया diet, and अनुवासन with विडङ्ग तैल. प्रकृतिविघात uses कटु-तिक्त-कषाय-क्षार-उष्ण drugs, e.g. पूपलिका of मूलकपर्णी juice and विडङ्ग.

{shloka("vi7", "२८–३०", ["अपकर्षणमेवादौ क्रिमीणां भेषजं स्मृतम्", "ततो विघातः प्रकृतेर्निदानस्य च वर्जनम्", "संशोधनं संशमनं निदानस्य च वर्जनम्", "एतावद्भिषजाकार्यं रोगे रोगे यथाविधि"], "क्रिमियों की चिकित्सा में पहले अपकर्षण ही कहा गया है, फिर प्रकृति का विघात और निदान का त्याग। ... संशोधन, संशमन और निदान का परिवर्जन — वैद्य को हर रोग में विधिपूर्वक इतना ही करना है।", part=True)}
""",
    infographic="""
```
व्याधित रूप:  गुरुव्याधित (सत्त्व-बल प्रवर → लघु जैसा)   लघुव्याधित (सत्त्व अवर → गुरु जैसा)
                         ⇒ सर्व परीक्षा, केवल चक्षु नहीं
विंशति क्रिमि = मलज २ + शोणितज ६ + श्लेष्मज ७ + पुरीषज ५
चिकित्सा: अपकर्षण → प्रकृतिविघात → निदान परिवर्जन   ≡   संशोधन → संशमन → निदान परिवर्जन (सर्व रोग)
```""",
    clinical="""
गुरु/लघु व्याधित is a lesson in not trusting appearance: stoic or fit patients can mask serious illness (silent MI, sepsis in athletes), while anxious patients may look sicker than they are — objective assessment and vital signs decide.
मलज क्रिमि correspond to lice (pediculosis); पुरीषज to threadworm/pinworm (Enterobius — perianal itching, crawling out) and other intestinal worms; श्लेष्मज to roundworm/tapeworm with nausea and wasting; शोणितज to blood/tissue parasites and some skin infections. Deworming plus hygiene and stopping reinfection mirrors the three-step plan.""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the classification, features and treatment of क्रिमि as per च. वि. ७.", "Explain गुरुव्याधित and लघुव्याधित and the consequences of wrong judgement."],
        short=["चतुर्विध क्रिमि", "पुरीषज क्रिमि", "Three steps of क्रिमि चिकित्सा", "अपकर्षण — four kinds", "संशोधन-संशमन-निदान परिवर्जन"],
        viva=["How many क्रिमि excluding सहज?", "Where do श्लेष्मज क्रिमि live?", "Names of मलज क्रिमि?", "First step in treating any क्रिमि?", "Why give worm-breeding food the night before शोधन?"],
    ),
    mistakes=[
        "Counting सहज क्रिमि among the twenty. The twenty are **अन्यत्र सहजेभ्यः** — excluding the normal ones.",
        "Starting with anthelmintic drugs. Charaka's order is **अपकर्षण first**, then प्रकृतिविघात, then निदान परिवर्जन.",
        "Mixing स्थान: श्लेष्मज in **आमाशय**, पुरीषज in **पक्वाशय**, शोणितज in **रक्तवाहिनी धमनी**.",
    ],
    q=[
        ("सत्त्व-बल-शरीर सम्पन्न गम्भीर रोगी कैसा दिखता है?", ["लघुव्याधित जैसा", "गुरुव्याधित जैसा", "स्वस्थ जैसा", "असाध्य जैसा"], 0, "च. वि. ७/३"),
        ("क्रिमियों के प्रकृति-भेद से प्रकार", ["४", "२", "७", "२०"], 0, "च. वि. ७/९"),
        ("यूका और पिपीलिका किस वर्ग के क्रिमि?", ["मलज", "शोणितज", "श्लेष्मज", "पुरीषज"], 0, "च. वि. ७/१०"),
        ("श्लेष्मज क्रिमियों का स्थान", ["आमाशय", "पक्वाशय", "रक्तवाहिनी धमनी", "केश"], 0, "च. वि. ७/१२"),
    ],
))

# ------------------------------------------------------------ Vi 8 रोगभिषग्जितीय
NOTES.append(dict(
    sec="vi", n=8, slug="rogabhishagjitiya", node="y2-sa2-34",
    title="रोगभिषग्जितीय विमान — अध्ययन, सम्भाषा, वादमार्ग, दशविध परीक्ष्य और दशविध आतुर परीक्षा",
    unit="Cha.Vi.08 — Rogabhishagjeeteeyam Adhyaya · term 3",
    glance="""
The longest Vimana chapter is a manual for becoming and working as a physician.
First choose the right शास्त्र, then the right आचार्य; learn by three उपाय — अध्ययन (study), अध्यापन (teaching) and तद्विद्य सम्भाषा (discussion with fellow experts).
The teacher tests the pupil and gives an initiation (उपनयन) with a code of conduct.
सम्भाषा is सन्धाय (friendly) or विगृह्य (hostile, as जल्प and वितण्डा); 44 वादमार्ग पद (terms of debate) — प्रतिज्ञा, स्थापना, हेतु, दृष्टान्त, सिद्धान्त, छल, निग्रहस्थान and more — are defined.
Before any treatment, ten things are examined: कारण (भिषक्), करण (भेषज), कार्ययोनि (धातुवैषम्य), कार्य (धातुसाम्य), कार्यफल (सुख), अनुबन्ध (आयु), देश (भूमि and आतुर), काल, प्रवृत्ति and उपाय.
The patient (आतुर) is examined in ten ways — प्रकृति, विकृति, सार, संहनन, प्रमाण, सात्म्य, सत्त्व, आहारशक्ति, व्यायामशक्ति, वय — to measure बल and दोष.
The chapter ends with the drugs for वमन, विरेचन, आस्थापन (six रस स्कन्ध), अनुवासन and शिरोविरेचन.""",
    objectives=[
        "Describe the qualities of a good शास्त्र, आचार्य and शिष्य, and the three उपाय of learning (च. वि. ८/३–१४).",
        "Explain the kinds of सम्भाषा, परिषद् and वाद, and define key वादमार्ग पद (च. वि. ८/१५–६६).",
        "List and explain the दशविध परीक्ष्य भाव as applied to भिषक् आदि (च. वि. ८/६८–८४).",
        "Describe the दशविध आतुर परीक्षा, with अष्टविध सार and त्रिविध सत्त्व and वय (च. वि. ८/९४–१२२).",
        "Explain why बल is examined before deciding the strength of medicine (च. वि. ८/९४, १२३).",
    ],
    terms=[
        ("तद्विद्य सम्भाषा", "discussion among experts of the same science", "च. वि. ८/६, १५"),
        ("सन्धाय सम्भाषा", "friendly discussion", "च. वि. ८/१६"),
        ("विगृह्य सम्भाषा", "contentious debate", "च. वि. ८/१६"),
        ("जल्प", "debate in which each side argues its own case", "च. वि. ८/२८"),
        ("वितण्डा", "mere fault-finding in the other's case", "च. वि. ८/२८"),
        ("प्रतिज्ञा", "statement of what is to be proved", "च. वि. ८/३०"),
        ("सार", "excellence of a tissue — index of strength", "च. वि. ८/१०२"),
        ("संहनन", "compactness of the body", "च. वि. ८/११६"),
        ("कार्ययोनि", "material cause of the task — धातुवैषम्य", "च. वि. ८/८४"),
    ],
    core=f"""
### 4.1 शास्त्र, आचार्य, शिष्य

A good शास्त्र is followed by famous wise men, rich in meaning, respected by आप्त, suits the three kinds of pupils, free from repetition, of ऋषि origin, well arranged in सूत्र-भाष्य-सङ्ग्रह, with clear words, definitions and examples (च. वि. ८/३).

{shloka("vi8", "३", ["शास्त्रं ह्येवंविधममल इवादित्यस्तमो विधूय प्रकाशयति सर्वम्"], "ऐसा शास्त्र निर्मल सूर्य के समान अन्धकार को दूर करके सब कुछ प्रकाशित कर देता है।", part=True)}

A good आचार्य: पर्यवदात श्रुत (clear learning), परिदृष्टकर्मा (seen practice), दक्ष, दक्षिण, शुचि, जितहस्त, equipped, knows प्रकृति and प्रतिपत्ति, not vain, not envious, not angry, patient, affectionate to pupils, able to explain — like a seasonal cloud on good soil (८/४).

{shloka("vi8", "६", ["अध्ययनम्, अध्यापनं, तद्विद्यसम्भाषा चेत्युपायाः"], "अध्ययन, अध्यापन और तद्विद्य-सम्भाषा — ये [शास्त्र ज्ञान के] उपाय हैं।")}

| उपाय | Key points |
|---|---|
| अध्ययन (८/७) | rise early, clean, salute, sit in a clean level place, recite सूत्र repeatedly while understanding meaning; study at dawn, midday, afternoon and night |
| अध्यापन (८/८–१४) | test the pupil (calm, noble, clear tongue and teeth, intelligent, memory, devoted, not greedy or lazy, wishes good of all); initiation before fire; code of conduct — truth, no harm to patients even at risk of life, no desire for others' wives or wealth, discretion in the patient's home |
| सम्भाषा (८/१५–२७) | sharpens knowledge, confidence, speech and fame; clears doubts; reveals what the teacher would only teach slowly |

### 4.2 सम्भाषा and वाद

{shloka("vi8", "१६", ["द्विविधा तु खलु तद्विद्यसम्भाषा भवति- सन्धायसम्भाषा, विगृह्यसम्भाषा च"], "तद्विद्य-सम्भाषा दो प्रकार की होती है — सन्धाय सम्भाषा [मैत्रीपूर्ण] और विगृह्य सम्भाषा [विवादपूर्ण]।")}

Opponents are प्रवर, प्रत्यवर or सम — judged by qualities, not as a whole (८/१९); परिषद् is ज्ञानवती or मूढ, and सुहृत्, उदासीन or प्रतिनिविष्ट (hostile); never debate in a hostile assembly (८/२०).

{shloka("vi8", "२८", ["तत्र वादो नाम स यत् परेण सह शास्त्रपूर्वकं विगृह्य कथयति", "स च द्विविधः सङ्ग्रहेण- जल्पः, वितण्डा च", "तत्र पक्षाश्रितयोर्वचनं जल्पः, जल्पविपर्ययो वितण्डा", "वितण्डा नाम परपक्षे दोषवचनमात्रमेव"], "वाद वह है जिसमें कोई दूसरे के साथ शास्त्र के आधार पर विरोधपूर्वक कथन करता है। वह संक्षेप में दो प्रकार का है — जल्प और वितण्डा। अपने-अपने पक्ष पर आश्रित दोनों का कथन जल्प है; जल्प का उल्टा वितण्डा है। वितण्डा केवल दूसरे के पक्ष में दोष कहना मात्र है।", part=True)}

**44 वादमार्ग पद** (८/२७; षड्भिरूनानि पञ्चाशत्, ८/१५३): वाद, द्रव्य, गुण, कर्म, सामान्य, विशेष, समवाय, प्रतिज्ञा, स्थापना, प्रतिष्ठापना, हेतु, दृष्टान्त, उपनय, निगमन, उत्तर, सिद्धान्त, शब्द, प्रत्यक्ष, अनुमान, ऐतिह्य, औपम्य, संशय, प्रयोजन, सव्यभिचार, जिज्ञासा, व्यवसाय, अर्थप्राप्ति, सम्भव, अनुयोज्य, अननुयोज्य, अनुयोग, प्रत्यनुयोग, वाक्यदोष, वाक्यप्रशंसा, छल, अहेतु, अतीतकाल, उपालम्भ, परिहार, प्रतिज्ञाहानि, अभ्यनुज्ञा, हेत्वन्तर, अर्थान्तर, निग्रहस्थान.

{shloka("vi8", "३०", ["प्रतिज्ञा नाम साध्यवचनं; यथा- नित्यः पुरुष इति"], "प्रतिज्ञा साध्य [सिद्ध किए जाने वाले विषय] का कथन है; जैसे — पुरुष नित्य है।", part=True)}

| पद | Charaka's example |
|---|---|
| स्थापना (८/३१) | प्रतिज्ञा 'नित्यः पुरुषः' → हेतु 'अकृतकत्वात्' → दृष्टान्त 'आकाश' → उपनय → निगमन |
| प्रतिष्ठापना (८/३२) | counter-thesis 'अनित्यः पुरुषः' because ऐन्द्रियक, like a pot |
| हेतु (८/३३) | उपलब्धि-कारण: प्रत्यक्ष, अनुमान, ऐतिह्य, औपम्य |
| सिद्धान्त (८/३७) | four: सर्वतन्त्र, प्रतितन्त्र, अधिकरण, अभ्युपगम |
| छल (८/५६) | two: वाक्छल ('नवतन्त्र'), सामान्यच्छल |
| अहेतु (८/५७) | three: प्रकरणसम, संशयसम, वर्ण्यसम |

{shloka("vi8", "३३", ["हेतुर्नामोपलब्धिकारणं; तत्प्रत्यक्षम्, अनुमानम्, ऐतिह्यम्, औपम्यमिति"], "हेतु ज्ञान का साधन है; वह प्रत्यक्ष, अनुमान, ऐतिह्य और औपम्य [चार] है।", part=True)}

### 4.3 दशविध परीक्ष्य भाव

{shloka("vi8", "८४", ["इह कार्यप्राप्तौ कारणं भिषक्, करणं पुनर्भेषजं, कार्ययोनिर्धातुवैषम्यं, कार्यं धातुसाम्यं, कार्यफलं सुखावाप्तिः, अनुबन्धः खल्वायुः, देशो भूमिरातुरश्च, कालः पुनः संवत्सरश्चातुरावस्था च, प्रवृत्तिः प्रतिकर्मसमारम्भः, उपायस्तु भिषगादीनां सौष्ठवमभिविधानं च सम्यक्"], "यहाँ [चिकित्सा] कार्य में कारण वैद्य है, करण औषध है, कार्ययोनि धातुवैषम्य है, कार्य धातुसाम्य है, कार्यफल सुख की प्राप्ति है, अनुबन्ध आयु है, देश भूमि और रोगी है, काल संवत्सर और रोगी की अवस्था है, प्रवृत्ति चिकित्सा कर्म का आरम्भ है, और उपाय वैद्य आदि की श्रेष्ठता और उनका सम्यक् विधान है।", part=True)}

{shloka("vi8", "८७", ["तद्द्विविधं व्यपाश्रयभेदात्- दैवव्यपाश्रयं, युक्तिव्यपाश्रयं चेति"], "वह [भेषज] आश्रय-भेद से दो प्रकार का है — दैवव्यपाश्रय और युक्तिव्यपाश्रय।", part=True)}

### 4.4 दशविध आतुर परीक्षा

{shloka("vi8", "९४", ["तस्मादातुरं परीक्षेत प्रकृतितश्च, विकृतितश्च, सारतश्च, संहननतश्च, प्रमाणतश्च, सात्म्यतश्च, सत्त्वतश्च, आहारशक्तितश्च, व्यायामशक्तितश्च, वयस्तश्चेति, बलप्रमाणविशेषग्रहणहेतोः"], "इसलिए बल के प्रमाण-विशेष को जानने के लिए रोगी की परीक्षा प्रकृति, विकृति, सार, संहनन, प्रमाण, सात्म्य, सत्त्व, आहारशक्ति, व्यायामशक्ति और वय से करे।")}

{box("key", "Why बल first: a strong medicine given without examination can kill a weak patient (especially women, delicate and easily frightened), while a weak medicine in a strong patient with a strong disease does nothing (च. वि. ८/९४). बल of the patient → बल of दोष → strength of medicine (तीक्ष्ण/मध्य/मृदु) (८/१२३).")}

| परीक्षा | Essence |
|---|---|
| प्रकृति (८/९५–१००) | दोष प्रकृति formed from शुक्र-शोणित, काल-गर्भाशय, mother's आहार-विहार, महाभूत; श्लेष्म, पित्त, वात, संसृष्ट, सम features by गुण |
| विकृति (८/१०१) | disease examined by हेतु, दोष, दूष्य, प्रकृति, देश, काल, बल and लिङ्ग |
| सार (८/१०२–११५) | eight — त्वक्, रक्त, मांस, मेद, अस्थि, मज्जा, शुक्र, सत्त्व; सर्वसार strongest, असार weakest |
| संहनन (८/११६) | well-knit body → strong |
| प्रमाण (८/११७) | body measured in own अङ्गुलि |
| सात्म्य (८/११८) | घृत, क्षीर, तैल, मांसरस and सर्वरस सात्म्य → strong, long-lived |
| सत्त्व (८/११९) | प्रवर, मध्य, अवर |
| आहारशक्ति (८/१२०) | अभ्यवहरण and जरण शक्ति |
| व्यायामशक्ति (८/१२१) | capacity for work |
| वय (८/१२२) | बाल (to 16, कफ), मध्य (to 60, पित्त), जीर्ण (to 100, वात) |

{shloka("vi8", "१०२", ["सारतश्चेति साराण्यष्टौ पुरुषाणां बलमानविशेषज्ञानार्थमुपदिश्यन्ते; तद्यथा- त्वग्रक्तमांसमेदोऽस्थिमज्जशुक्रसत्त्वानीति"], "सार से [परीक्षा] — पुरुषों के बल के मान-विशेष को जानने के लिए आठ सार बताए जाते हैं — त्वक्, रक्त, मांस, मेद, अस्थि, मज्जा, शुक्र और सत्त्व।")}

{shloka("vi8", "११५", ["दृश्यन्ते ह्यल्पशरीराः कृशाश्चैके बलवन्तः; तत्र पिपीलिकाभारहरणवत्सिद्धिः"], "कुछ छोटे शरीर वाले और कृश लोग भी बलवान् देखे जाते हैं; उनमें [बल की] सिद्धि चींटी के भार ढोने के समान है।", part=True)}

{shloka("vi8", "१२२", ["तद्वयो यथास्थूलभेदेन त्रिविधं- बालं, मध्यं, जीर्णमिति"], "वह वय स्थूल भेद से तीन प्रकार की है — बाल, मध्य और जीर्ण।", part=True)}
""",
    infographic="""
```
शास्त्र → आचार्य → उपाय: अध्ययन · अध्यापन · तद्विद्य सम्भाषा (सन्धाय / विगृह्य: जल्प · वितण्डा)
                                                         └─ ४४ वादमार्ग पद
दशविध परीक्ष्य: कारण(भिषक्) करण(भेषज) कार्ययोनि(धातुवैषम्य) कार्य(धातुसाम्य) कार्यफल(सुख)
               अनुबन्ध(आयु) देश(भूमि+आतुर) काल(संवत्सर+अवस्था) प्रवृत्ति उपाय
आतुर परीक्षा (बल के लिए): प्रकृति विकृति सार संहनन प्रमाण सात्म्य सत्त्व आहारशक्ति व्यायामशक्ति वय
```""",
    clinical="""
The chapter is an early charter of medical education and ethics: choosing standard textbooks, qualified teachers, self-study, teaching others and peer discussion (journal clubs, case conferences), and an oath with confidentiality and patient safety.
The वादमार्ग terms match logic and evidence appraisal — hypothesis (प्रतिज्ञा), reasoning (हेतु), example (दृष्टान्त), fallacies (अहेतु, छल).
The दशविध आतुर परीक्षा is a structured assessment of physiological reserve — like assessing frailty, functional capacity, nutrition and age before choosing aggressive vs gentle therapy (chemotherapy, surgery, drug dosing).""",
    exam=dict(
        weight=EXAM_W,
        long=["Describe the दशविध आतुर परीक्षा with special reference to सार (च. वि. ८).", "Explain दशविध परीक्ष्य भाव and their application to चिकित्सा.", "Describe the methods of acquiring knowledge — अध्ययन, अध्यापन, सम्भाषा."],
        short=["Qualities of a good आचार्य", "सन्धाय and विगृह्य सम्भाषा", "जल्प and वितण्डा", "अष्टविध सार", "Four types of सिद्धान्त", "वय भेद"],
        viva=["How many वादमार्ग पद?", "What is कार्ययोनि?", "What is अनुबन्ध in दशविध परीक्ष्य?", "Name the eight सार.", "Upper age limit of बाल वय?"],
    ),
    mistakes=[
        "Mixing the two 'ten-fold' lists. **दशविध परीक्ष्य** (कारण…उपाय) is about the whole treatment; **दशविध आतुर परीक्षा** (प्रकृति…वय) is about the patient.",
        "Writing 'नाडी' in दशविध आतुर परीक्षा. नाडी परीक्षा is a later (शार्ङ्गधर/योगरत्नाकर) tool, not in Charaka's list.",
        "Counting 50 वादमार्ग पद. Charaka: **षड्भिरूनानि पञ्चाशत्** — 44.",
    ],
    q=[
        ("शास्त्र ज्ञान के तीन उपाय", ["अध्ययन, अध्यापन, तद्विद्य सम्भाषा", "श्रवण, मनन, निदिध्यासन", "प्रत्यक्ष, अनुमान, आप्तोपदेश", "जल्प, वितण्डा, वाद"], 0, "च. वि. ८/६"),
        ("दशविध परीक्ष्य में 'कार्ययोनि'", ["धातुवैषम्य", "धातुसाम्य", "भेषज", "आयु"], 0, "च. वि. ८/८४"),
        ("'परपक्षे दोषवचनमात्रम्'", ["वितण्डा", "जल्प", "छल", "उपालम्भ"], 0, "च. वि. ८/२८"),
        ("सार कितने?", ["८", "७", "१०", "३"], 0, "च. वि. ८/१०२"),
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
