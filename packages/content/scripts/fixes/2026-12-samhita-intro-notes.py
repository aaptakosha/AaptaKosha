#!/usr/bin/env python3
"""Introduction notes, one per classical text in the library (note.intro.<book-id>).

Texts: चरक, सुश्रुत, अष्टाङ्गहृदय, अष्टाङ्गसंग्रह, भेल, काश्यप, माधवनिदान, शार्ङ्गधर.
(भावप्रकाश is left to its own batch.)

Each note follows docs/CONTENT_RULES.md, adapted to a "text introduction": author and
redactors, period (accepted range; disputed points marked), sthana/khanda structure with
chapter counts, main commentaries, special contributions, place in बृहत्/लघु त्रयी, NCISM
relevance, exam section with 5 MCQs, common mistakes.

Opening shlokas are quoted ONLY when they already exist verbatim in the repo's own samhita
data (data/samhita/...); the line is read from that file and its stored Hindi अनुवाद is
reused, so nothing is composed here. Texts without chapters in the repo get no shloka.

Registry: each note's entry carries text_id (the library text it introduces); the web
/samhita page and the mobile library screen show an "Introduction" link from it.
Curriculum: linked from y1 AyUG-SA1 unit 1 "Introduction to Samhita".

AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending; dates and disputed
points are listed in packages/content/review/content-review.md.

Usage: python3 packages/content/scripts/fixes/2026-12-samhita-intro-notes.py
"""
import json, os

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")


def repo_verse(path, verse_id):
    ch = json.load(open(os.path.join(DATA, "samhita", path), encoding="utf8"))
    for v in ch["verses"]:
        if v["verse_id"] == verse_id:
            return ch, v
    raise AssertionError((path, verse_id))


def shloka(path, verse_id, ref):
    """📜 box built from a verse already stored in the repo (text + stored अनुवाद)."""
    ch, v = repo_verse(path, verse_id)
    lines = [l.strip() for l in v["sanskrit"].split("\n") if l.strip() and l.strip() != "मङ्गलाचरणम्"]
    assert v.get("anuvad_hi"), verse_id
    return "\n".join([f"> 📜 **SHLOKA** — {ref}", ">"] + [f"> {l}" for l in lines] +
                     [">", f"> **अनुवाद:** {v['anuvad_hi']}", ">",
                      f"> *Text and अनुवाद as stored in AaptaKosha's chapter `{ch['content_id']}` (verse {v.get('label', '')}).*"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — relevance today**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def mcqs(items, seed):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        k = (i + seed) % 4
        opts = opts[k:] + opts[:k]
        ans = (ans - k) % 4
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


HEADER = """**NCISM subject:** AyUG-SA1 — Samhita Adhyayan-1 · First Professional BAMS · unit 1 *Introduction to Samhita* (also the background for every later Samhita paper: SA2, SA3 and the clinical subjects)

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. This is an introduction written by AaptaKosha from standard histories of Ayurveda; dates are scholarly estimates and disputed points are marked. {shloka_note} For academic study only."""

T = []  # texts

# --------------------------------------------------------------------------- Charaka
T.append(dict(
    id="note.intro.charaka-samhita", text_id="charaka", name="चरक संहिता", en="Charaka Samhita",
    glance="""चरक संहिता is the foundational text of कायचिकित्सा (internal medicine) and the senior member of the बृहत्त्रयी (the great triad).
It began as अग्निवेश तन्त्र — the teachings of पुनर्वसु आत्रेय written down by his disciple अग्निवेश; चरक revised it (प्रतिसंस्कार, redaction), and दृढबल later completed the missing portion.
It has 8 स्थान (sections) and 120 अध्याय (chapters), written in mixed prose and verse as dialogues between आत्रेय and his disciples.
Its best-known commentary is चक्रपाणिदत्त's आयुर्वेददीपिका.
For exams, learn the परम्परा (lineage), the 8 स्थान with chapter counts, and दृढबल's 41 chapters.""",
    objectives=[
        "Trace the lineage of the text: ब्रह्मा → … → भरद्वाज → पुनर्वसु आत्रेय → अग्निवेश → चरक → दृढबल.",
        "Explain the terms तन्त्रकर्ता, प्रतिसंस्कर्ता and सम्पूरक with the role of अग्निवेश, चरक and दृढबल.",
        "List the 8 स्थान of चरक संहिता with their chapter counts and core subject.",
        "Name the main commentaries (आयुर्वेददीपिका, जल्पकल्पतरु and others) and their authors.",
        "Describe the special contributions of चरक संहिता to कायचिकित्सा and to the method of learning (तन्त्रयुक्ति, सम्भाषा).",
    ],
    terms=[
        ("संहिता", "a compiled, systematic treatise", "title of every major classic"),
        ("तन्त्र", "a treatise / system of knowledge", "अग्निवेश तन्त्र — the original form"),
        ("प्रतिसंस्कार", "redaction: revising and enlarging an older text", "चरक's work on अग्निवेश तन्त्र"),
        ("प्रतिसंस्कर्ता", "the redactor", "चरक"),
        ("सम्पूरक", "the one who completes a text", "दृढबल"),
        ("स्थान", "section of a samhita", "8 in चरक"),
        ("अध्याय", "chapter", "120 in चरक"),
        ("टीका / व्याख्या", "commentary", "आयुर्वेददीपिका of चक्रपाणि"),
        ("तन्त्रयुक्ति", "methodological devices for reading a text", "listed in सिद्धिस्थान 12"),
    ],
    lineage="""The text itself says it was taught by पुनर्वसु आत्रेय to six disciples — अग्निवेश, भेल, जतूकर्ण, पराशर, हारीत and क्षारपाणि — each of whom wrote a तन्त्र; अग्निवेश's was the first and the most respected.

| Stage | Person | Role |
|---|---|---|
| Source | पुनर्वसु आत्रेय | teacher (उपदेष्टा) of the आत्रेय school of कायचिकित्सा |
| Author | अग्निवेश | तन्त्रकर्ता — wrote अग्निवेश तन्त्र |
| Redactor | चरक | प्रतिसंस्कर्ता — revised and enlarged it; the text now bears his name |
| Completer | दृढबल (son of कपिलबल, of पञ्चनद / पञ्चनदपुर) | सम्पूरक — restored the lost portion |

The traditional descent of आयुर्वेद before आत्रेय (च. सू. १) runs ब्रह्मा → दक्ष प्रजापति → अश्विनीकुमार → इन्द्र → भरद्वाज → आत्रेय and the other sages.""",
    period="""- **अग्निवेश तन्त्र:** traditionally very old (often placed around 1000 BCE or earlier); there is no firm evidence for any date — treat as **disputed**.
- **चरक's redaction:** most historians place it between about **2nd century BCE and 2nd century CE**. A Buddhist legend makes चरक the physician of the Kushana king कनिष्क (about 1st–2nd century CE) — popular in textbooks but **not proved**.
- **दृढबल:** about **4th–5th century CE** (estimates range wider).
- **चक्रपाणिदत्त:** about **11th century CE** (Bengal).""",
    structure=table(["स्थान", "Chapters", "Core subject"], [
        ["सूत्रस्थान", "30", "basic principles, स्वस्थवृत्त, आहार, द्रव्य, चिकित्सा सूत्र"],
        ["निदानस्थान", "8", "diagnosis of 8 major diseases (ज्वर … अपस्मार)"],
        ["विमानस्थान", "8", "specific measures: रस, स्रोतस्, रोगी-परीक्षा, सम्भाषा"],
        ["शारीरस्थान", "8", "पुरुष, गर्भ, शरीर रचना"],
        ["इन्द्रियस्थान", "12", "अरिष्ट (fatal prognostic signs)"],
        ["चिकित्सास्थान", "30", "रसायन, वाजीकरण and treatment of diseases"],
        ["कल्पस्थान", "12", "वमन and विरेचन drugs and their preparations"],
        ["सिद्धिस्थान", "12", "पञ्चकर्म — success, complications, बस्ति"],
        ["**Total**", "**120**", ""],
    ]) + """

🟨 ==दृढबल added 41 chapters: 17 of चिकित्सास्थान + all 12 of कल्पस्थान + all 12 of सिद्धिस्थान.== *Which* 17 चिकित्सा chapters are his differs between commentators (चक्रपाणि's and गङ्गाधर's chapter orders differ) — quote the number, not a list, unless your teacher gives one.""",
    commentaries=table(["Commentary", "Commentator", "Note"], [
        ["चरकन्यास", "भट्टार हरिचन्द्र", "regarded as the earliest commentary; only fragments survive"],
        ["निरन्तरपदव्याख्या", "जेज्जट", "early commentary, partly available"],
        ["**आयुर्वेददीपिका** (चरकतात्पर्यटीका)", "**चक्रपाणिदत्त**", "the standard complete commentary, ~11th c."],
        ["तत्त्वचन्द्रिका", "शिवदास सेन", "~15th c., partly available"],
        ["जल्पकल्पतरु", "गङ्गाधर राय", "19th c.; reorders some chapters"],
        ["चरकोपस्कार", "योगीन्द्रनाथ सेन", "20th c."],
    ]),
    contrib="""- The text that makes **कायचिकित्सा** (internal medicine) the centre of आयुर्वेद; the school is called **आत्रेय सम्प्रदाय**.
- The twin aim of आयुर्वेद — protecting the health of the healthy and relieving the disease of the sick (stated in च. सू. ३०) — is the frame of the whole book.
- **त्रिविध / दशविध परीक्षा** of the patient and of the disease (विमानस्थान); **रोगानीक** classifications.
- **युक्ति** accepted as a प्रमाण (means of knowledge) alongside आप्तोपदेश, प्रत्यक्ष and अनुमान.
- **चिकित्सा चतुष्पाद** — physician, drug, attendant and patient (च. सू. ९).
- Full chapters on **रसायन** and **वाजीकरण** at the start of चिकित्सास्थान.
- **सम्भाषा परिषद्** and the rules of debate (वादमार्ग, विमानस्थान ८) — a guide to learning, teaching and discussion.
- **36 तन्त्रयुक्ति** (सिद्धिस्थान १२) — devices for reading any scientific text.
- **600 विरेचन योग** in कल्पस्थान; the most detailed account of बस्ति in सिद्धिस्थान.""",
    trayi="""चरक संहिता is the first of the **बृहत्त्रयी** (चरक, सुश्रुत, अष्टाङ्गहृदय). It stands for **कायचिकित्सा**, as सुश्रुत stands for शल्य; tradition calls चरक the best authority for treatment (a popular saying, not a verse of the text itself).""",
    opening=("charaka/charaka.sutra.01.json", ["charaka.sutra.01.001", "charaka.sutra.01.002"], ["च. सू. १/१", "च. सू. १/२"]),
    opening_note="चरक संहिता opens directly with the chapter announcement and the attribution to आत्रेय; there is no separate मङ्गलाचरण verse. Commentators treat the word अथ itself as auspicious.",
    infographic="""```
पुनर्वसु आत्रेय (उपदेष्टा)
   └─► अग्निवेश ──► अग्निवेश तन्त्र (तन्त्रकर्ता)
                       └─► चरक ──► प्रतिसंस्कार (redaction)
                                     └─► दृढबल ──► 41 chapters restored (सम्पूरक)
                                                   = चरक संहिता: 8 स्थान · 120 अध्याय
Commentary: चक्रपाणि — आयुर्वेददीपिका
```""",
    modern="""Charaka's patient-centred method — history (निदान), examination of strength and constitution (प्रकृति, सार, संहनन, सात्म्य, सत्त्व…), then a plan matched to the person — is close to modern holistic clinical assessment.
The four-limbed view of treatment (doctor, medicine, nurse, patient) anticipates today's team-based care and patient adherence.
Treat historical claims (e.g. Charaka at Kanishka's court) as tradition unless a source is given.""",
    exam_note="Introduction to the samhitas is unit 1 of SA1 (about 15 lecture hours in the NCISM syllabus). Typical asks: a 5-mark short note on चरक संहिता / दृढबल, MCQs on chapter counts and commentators, and AIAPGET-style one-liners.",
    long=["Write the history of चरक संहिता with its परम्परा, structure and commentaries.",
          "Describe the contributions of चरक संहिता to आयुर्वेद."],
    short=["दृढबल and his contribution", "आयुर्वेददीपिका", "8 स्थान of चरक संहिता", "अग्निवेश तन्त्र"],
    viva=["Who is the प्रतिसंस्कर्ता of चरक संहिता?", "How many chapters did दृढबल add?", "Which स्थान has 12 chapters?",
          "Who wrote जल्पकल्पतरु?", "Name the six disciples of आत्रेय.", "Which स्थान deals with अरिष्ट?"],
    mcq=[
        ("चरक संहिता के प्रतिसंस्कर्ता", ["चरक", "अग्निवेश", "दृढबल", "आत्रेय"], 0, "अग्निवेश तन्त्रकर्ता, चरक प्रतिसंस्कर्ता, दृढबल सम्पूरक।"),
        ("दृढबल द्वारा पूर्ण किए गए अध्याय", ["४१", "१७", "३०", "२४"], 0, "चिकित्सास्थान १७ + कल्प १२ + सिद्धि १२ = ४१।"),
        ("आयुर्वेददीपिका टीका के लेखक", ["चक्रपाणिदत्त", "डल्हण", "अरुणदत्त", "गङ्गाधर"], 0, "चक्रपाणिदत्त, ~११वीं शताब्दी।"),
        ("चरक संहिता का कौन सा स्थान अरिष्ट लक्षण का वर्णन करता है?", ["इन्द्रियस्थान", "विमानस्थान", "निदानस्थान", "सिद्धिस्थान"], 0, "इन्द्रियस्थान — १२ अध्याय।"),
        ("चरक संहिता में कुल अध्याय", ["१२०", "१५०", "१८६", "२००"], 0, "८ स्थान, १२० अध्याय।"),
    ],
    mistakes=[
        "Calling अग्निवेश the redactor. अग्निवेश is the **author** (तन्त्रकर्ता); चरक is the **redactor**; दृढबल the **completer**.",
        "Writing that दृढबल added 'the last 41 chapters'. He added **17 of चिकित्सा + कल्प + सिद्धि**; the 17 are not simply the last 17 of चिकित्सास्थान in every edition.",
        "Stating चरक's date as a single year, or the कनिष्क link as fact. Give a range and say it is disputed.",
        "Mixing up कल्पस्थान (pharmacy of वमन/विरेचन) with सिद्धिस्थान (पञ्चकर्म procedure and बस्ति).",
    ],
))

# --------------------------------------------------------------------------- Sushruta
T.append(dict(
    id="note.intro.sushruta-samhita", text_id="sushruta", name="सुश्रुत संहिता", en="Sushruta Samhita",
    glance="""सुश्रुत संहिता is the classic of **शल्य तन्त्र** (surgery) and the second member of the बृहत्त्रयी.
It records the teaching of काशिराज दिवोदास धन्वन्तरि to सुश्रुत and fellow disciples, and was later revised by नागार्जुन (as डल्हण reports) and corrected by चन्द्रट.
It has 5 स्थान (120 chapters) plus a later उत्तरतन्त्र of 66 chapters — **186 chapters** in all.
Its standard commentary is डल्हण's निबन्धसंग्रह.
Exams ask the structure, डल्हण, नागार्जुन, and the surgical firsts: यन्त्र-शस्त्र, अष्टविध शस्त्रकर्म, शवच्छेदन, मर्म, नासासन्धान.""",
    objectives=[
        "Trace the lineage धन्वन्तरि (दिवोदास) → सुश्रुत → नागार्जुन → चन्द्रट.",
        "List the 5 स्थान and उत्तरतन्त्र with chapter counts (186 in all).",
        "Name the main commentaries: डल्हण's निबन्धसंग्रह, गयदास's न्यायचन्द्रिका, चक्रपाणि's भानुमती.",
        "Describe the surgical contributions of सुश्रुत संहिता.",
        "Explain why the उत्तरतन्त्र is regarded as a later addition.",
    ],
    terms=[
        ("शल्य तन्त्र", "surgery — first of the अष्टाङ्ग in सुश्रुत", "the school of धन्वन्तरि"),
        ("उत्तरतन्त्र", "the later 'supplementary' section", "66 chapters: शालाक्य, कौमारभृत्य, कायचिकित्सा, भूतविद्या"),
        ("यन्त्र", "blunt instruments", "101 (सु. सू. ७)"),
        ("शस्त्र", "sharp instruments", "20 (सु. सू. ८)"),
        ("अष्टविध शस्त्रकर्म", "eight surgical procedures", "छेदन, भेदन, लेखन, वेधन, एषण, आहरण, विस्रावण, सीवन"),
        ("योग्या", "practice on models before surgery", "सु. सू. ९"),
        ("मर्म", "vital points", "107 (सु. शा. ६)"),
        ("शवच्छेदन", "dissection of a cadaver", "सु. शा. ५"),
    ],
    lineage="""| Stage | Person | Role |
|---|---|---|
| Teacher | काशिराज दिवोदास धन्वन्तरि | उपदेष्टा — taught शल्य-प्रधान आयुर्वेद at काशी |
| Author | सुश्रुत (son of विश्वामित्र, per tradition) | wrote the तन्त्र with fellow disciples औपधेनव, वैतरण, औरभ्र, पौष्कलावत, करवीर्य, गोपुररक्षित |
| Redactor | नागार्जुन | प्रतिसंस्कर्ता — named by डल्हण; which नागार्जुन is **disputed** |
| Text-corrector | चन्द्रट (son of तीसट) | पाठशुद्धि — corrected readings, ~10th c. |

Many historians distinguish a **वृद्ध सुश्रुत** (older core) from the present text; the उत्तरतन्त्र is generally regarded as a later addition.""",
    period="""- **Core text (वृद्ध सुश्रुत):** traditionally placed many centuries BCE; modern estimates vary widely — **disputed**.
- **Present text with उत्तरतन्त्र:** commonly placed between about **3rd century BCE and 4th–5th century CE** (redaction).
- **डल्हण:** about **12th century CE**.""",
    structure=table(["स्थान", "Chapters", "Core subject"], [
        ["सूत्रस्थान", "46", "principles, instruments, surgical training, व्रण, आहार"],
        ["निदानस्थान", "16", "diseases of surgical interest (वातव्याधि, अर्श, अश्मरी, भगन्दर …)"],
        ["शारीरस्थान", "10", "anatomy, embryology, शवच्छेदन, मर्म, सिरा"],
        ["चिकित्सास्थान", "40", "treatment: व्रण, fractures, पञ्चकर्म, रसायन"],
        ["कल्पस्थान", "8", "toxicology (विष)"],
        ["**Subtotal**", "**120**", ""],
        ["उत्तरतन्त्र", "66", "शालाक्य, कौमारभृत्य, कायचिकित्सा, भूतविद्या, तन्त्रयुक्ति"],
        ["**Total**", "**186**", ""],
    ]),
    commentaries=table(["Commentary", "Commentator", "Note"], [
        ["**निबन्धसंग्रह**", "**डल्हण**", "the only complete commentary in print; ~12th c."],
        ["न्यायचन्द्रिका (पञ्जिका)", "गयदास", "only the निदानस्थान part survives"],
        ["भानुमती", "चक्रपाणिदत्त", "only the सूत्रस्थान part survives"],
        ["सुश्रुतार्थसन्दीपन भाष्य", "हाराणचन्द्र चक्रवर्ती", "modern (19th–20th c.)"],
    ]) + "\n\nEarlier commentators such as जेज्जट are known mainly through डल्हण's citations.",
    contrib="""- The classic of **शल्य तन्त्र**: surgery placed first among the eight branches.
- **101 यन्त्र** (सु. सू. ७) and **20 शस्त्र** (सु. सू. ८), with their uses and care.
- **अष्टविध शस्त्रकर्म** and the three stages of operation — **पूर्वकर्म, प्रधानकर्म, पश्चात्कर्म**.
- **योग्या** (सु. सू. ९): practising incisions and suturing on fruits, skins and models before operating — an early idea of simulation training.
- **शवच्छेदन** (सु. शा. ५): method of preparing and studying a cadaver.
- **107 मर्म** (सु. शा. ६) and the detailed account of सिरा, धमनी, स्नायु.
- **Plastic surgery**: repair of the ear lobe and **नासासन्धान** (reconstruction of the nose with a cheek flap) in सु. सू. १६.
- **व्रण** management in detail, **क्षारकर्म, अग्निकर्म, जलौकावचारण** (leech therapy), fracture and dislocation care.
- The **उत्तरतन्त्र** adds ophthalmology (76 eye diseases), ENT, paediatrics and psychiatry.""",
    trayi="""सुश्रुत संहिता is the second of the **बृहत्त्रयी**. It represents the **धान्वन्तर सम्प्रदाय** (surgical school), as चरक represents the आत्रेय सम्प्रदाय (medical school).""",
    opening=("sushruta/sushruta.sutra.01.json", ["sushruta.sutra.01.01", "sushruta.sutra.01.02"], ["सु. सू. १/१", "सु. सू. १/२"]),
    opening_note="The opening lines name the chapter वेदोत्पत्ति and attribute the teaching to धन्वन्तरि.",
    infographic="""```
काशिराज दिवोदास धन्वन्तरि (उपदेष्टा)
   └─► सुश्रुत (+ औपधेनव, वैतरण, औरभ्र …) ──► सुश्रुत तन्त्र
          └─► नागार्जुन — प्रतिसंस्कार (+ उत्तरतन्त्र?)
                └─► चन्द्रट — पाठशुद्धि
= 5 स्थान (120) + उत्तरतन्त्र (66) = 186 अध्याय · टीका: डल्हण — निबन्धसंग्रह
```""",
    modern="""सुश्रुत's नासासन्धान is widely cited as the earliest description of a pedicled flap for nasal reconstruction, and the Indian forehead/cheek flap became known to Europe in the late 18th century.
योग्या parallels modern surgical simulation; पूर्व-प्रधान-पश्चात् कर्म parallels pre-, intra- and post-operative care.
Do not over-claim: descriptions are textual and techniques differ from modern operative standards.""",
    exam_note="Unit 1 of SA1 (Introduction to Samhita); also asked in Shalya Tantra and Rachana Sharir history questions. Favourite MCQs: chapter counts, डल्हण, numbers of यन्त्र/शस्त्र/मर्म.",
    long=["Write an introduction to सुश्रुत संहिता with its structure, commentaries and contributions to surgery."],
    short=["डल्हण and निबन्धसंग्रह", "उत्तरतन्त्र", "Contribution of सुश्रुत to plastic surgery", "नागार्जुन as redactor"],
    viva=["How many chapters in सुश्रुत संहिता?", "Who wrote निबन्धसंग्रह?", "How many यन्त्र and शस्त्र?", "Which chapter describes शवच्छेदन?",
          "Which part of गयदास's commentary survives?", "Who did पाठशुद्धि of सुश्रुत संहिता?"],
    mcq=[
        ("सुश्रुत संहिता के कुल अध्याय (उत्तरतन्त्र सहित)", ["१८६", "१२०", "१५०", "६६"], 0, "१२० + उत्तरतन्त्र ६६ = १८६।"),
        ("निबन्धसंग्रह टीका के लेखक", ["डल्हण", "चक्रपाणि", "गयदास", "इन्दु"], 0, "डल्हण, ~१२वीं शताब्दी।"),
        ("सुश्रुत के अनुसार यन्त्रों की संख्या", ["१०१", "२०", "१०७", "६०"], 0, "सु. सू. ७ — १०१ यन्त्र; शस्त्र २० (सु. सू. ८)।"),
        ("सुश्रुत संहिता का प्रतिसंस्कर्ता (डल्हण के अनुसार)", ["नागार्जुन", "दृढबल", "चन्द्रट", "वृद्ध जीवक"], 0, "नागार्जुन; चन्द्रट ने पाठशुद्धि की।"),
        ("सुश्रुत संहिता में शवच्छेदन का वर्णन", ["शारीरस्थान ५", "सूत्रस्थान ७", "चिकित्सास्थान १", "उत्तरतन्त्र १"], 0, "सु. शा. ५।"),
    ],
    mistakes=[
        "Writing 120 chapters for सुश्रुत without the उत्तरतन्त्र. The full count is **186**; the 5 स्थान alone are 120.",
        "Confusing **यन्त्र (101, blunt)** with **शस्त्र (20, sharp)**.",
        "Calling गयदास's or चक्रपाणि's commentary complete — only fragments survive; **डल्हण** is the complete one.",
        "Treating नागार्जुन's identity (Buddhist philosopher vs. alchemist) as settled — it is disputed.",
    ],
))

# --------------------------------------------------------------------------- Ashtanga Hridaya
T.append(dict(
    id="note.intro.ashtanga-hridaya", text_id="ashtanga-hridaya", name="अष्टाङ्गहृदय", en="Ashtanga Hridaya",
    glance="""अष्टाङ्गहृदय of **वाग्भट** is the third member of the बृहत्त्रयी — a compact, fully versified synthesis of चरक and सुश्रुत covering all eight branches (अष्टाङ्ग).
It has 6 स्थान and 120 chapters; its verse form made it the most memorised text in classical teaching.
Its two standard commentaries are अरुणदत्त's सर्वाङ्गसुन्दरा and हेमाद्रि's आयुर्वेदरसायन.
It is the first samhita a BAMS student reads in SA1 (सूत्रस्थान 1 onwards).""",
    objectives=[
        "State the author, place and approximate period of अष्टाङ्गहृदय.",
        "List its 6 स्थान with chapter counts (120 in all).",
        "Name its main commentaries and commentators.",
        "Compare अष्टाङ्गहृदय with अष्टाङ्गसंग्रह in form and size.",
        "Explain why it is counted in the बृहत्त्रयी.",
    ],
    terms=[
        ("अष्टाङ्ग", "the eight branches of आयुर्वेद", "काय, बाल, ग्रह, ऊर्ध्वाङ्ग, शल्य, दंष्ट्रा, जरा, वृष"),
        ("हृदय", "essence / heart", "the text is the 'heart' of the अष्टाङ्ग"),
        ("पद्य", "verse", "अष्टाङ्गहृदय is almost wholly in verse"),
        ("कल्पसिद्धिस्थान", "combined section on पञ्चकर्म drugs and procedure", "6 chapters"),
        ("उत्तरस्थान", "final section on the other branches", "40 chapters"),
    ],
    lineage="""| | |
|---|---|
| Author | **वाग्भट** — son of सिंहगुप्त; the text links him with सिन्धु (Sindh) |
| Teacher (tradition) | अवलोकित, per later accounts |
| Relation to अष्टाङ्गसंग्रह | both bear the name वाग्भट; whether one person wrote both, or the संग्रह is by an elder वाग्भट (वृद्ध वाग्भट), is **disputed** |

वाग्भट reworked earlier sources into one plan; many verses closely follow चरक and सुश्रुत, and many are shared with अष्टाङ्गसंग्रह.""",
    period="""- **वाग्भट:** commonly placed in the **6th–7th century CE** (the dating rests partly on the Chinese pilgrim इत्सिङ्ग's 7th-century account of Indian medicine — **disputed**).
- **अरुणदत्त:** about **12th–13th century CE**; **हेमाद्रि:** about **13th century CE**.""",
    structure=table(["स्थान", "Chapters", "Core subject"], [
        ["सूत्रस्थान", "30", "principles, दिनचर्या, ऋतुचर्या, आहार, द्रव्य, दोष"],
        ["शारीरस्थान", "6", "embryology, anatomy, प्रकृति, अरिष्ट"],
        ["निदानस्थान", "16", "diagnosis of diseases"],
        ["चिकित्सास्थान", "22", "treatment"],
        ["कल्पसिद्धिस्थान", "6", "वमन-विरेचन drugs, बस्ति, procedure complications"],
        ["उत्तरस्थान", "40", "बाल, ग्रह, शालाक्य, शल्य, विष, रसायन, वाजीकरण"],
        ["**Total**", "**120**", ""],
    ]),
    commentaries=table(["Commentary", "Commentator", "Note"], [
        ["**सर्वाङ्गसुन्दरा**", "**अरुणदत्त**", "complete; the most cited"],
        ["**आयुर्वेदरसायन**", "**हेमाद्रि**", "partly available; strong on सूत्रस्थान"],
        ["शशिलेखा / इन्दुमती", "इन्दु", "इन्दु is chiefly the commentator of अष्टाङ्गसंग्रह (शशिलेखा)"],
        ["पदार्थचन्द्रिका", "चन्द्रनन्दन", "early commentary"],
        ["वाक्यप्रदीपिका", "परमेश्वर", "Kerala tradition"],
    ]) + "\n\nThe text has many commentaries (several dozen are recorded); learn the first two well.",
    contrib="""- One compact plan for **all eight branches** — the most systematic arrangement among the classics.
- Entirely in **verse**, easy to memorise; it became the chief teaching text, especially in Kerala.
- Clear restatement of **दोष, दिनचर्या, ऋतुचर्या, ऋतुसन्धि, रोगानुत्पादनीय** themes in सूत्रस्थान.
- Combines **कल्प and सिद्धि** into one स्थान.
- Translated into Tibetan (and from there spread in Central Asia) — a sign of its wide use.""",
    trayi="""अष्टाङ्गहृदय is the third of the **बृहत्त्रयी**. Some authors count **अष्टाङ्गसंग्रह** instead, or the two together as 'वाग्भट'; the usual NCISM-era answer is **चरक, सुश्रुत, अष्टाङ्गहृदय**.""",
    opening=("ashtanga-hridaya/ashtanga.hridaya.sutra.01.json", ["ashtanga.hridaya.sutra.01.01"], ["अ. हृ. सू. १/१"]),
    opening_note="The मङ्गलाचरण bows to the 'अपूर्व वैद्य' who destroyed राग and the other mental afflictions.",
    infographic="""```
चरक संहिता ──┐
             ├─► वाग्भट ──► अष्टाङ्गसंग्रह (गद्य + पद्य, 150)
सुश्रुत संहिता ┘         └─► अष्टाङ्गहृदय (पद्य, 6 स्थान, 120)
                               टीका: अरुणदत्त — सर्वाङ्गसुन्दरा · हेमाद्रि — आयुर्वेदरसायन
```""",
    modern="""Its preventive chapters (दिनचर्या, ऋतुचर्या, वेग-धारण) read like a lifestyle-medicine curriculum: sleep, exercise, diet timing and seasonal adaptation.
Modern relevance is in prevention and routine; specific claims still need clinical evidence.""",
    exam_note="SA1 is taught from अष्टाङ्गहृदय सूत्रस्थान; questions on its author, structure and commentators are standard 2–5 mark items, and chapter-count MCQs recur in AIAPGET.",
    long=["Write an introduction to अष्टाङ्गहृदय and compare it with अष्टाङ्गसंग्रह."],
    short=["सर्वाङ्गसुन्दरा", "आयुर्वेदरसायन", "Structure of अष्टाङ्गहृदय", "बृहत्त्रयी"],
    viva=["Who wrote सर्वाङ्गसुन्दरा?", "How many स्थान in अष्टाङ्गहृदय?", "Which स्थान combines कल्प and सिद्धि?",
          "How many chapters in उत्तरस्थान?", "Name the father of वाग्भट.", "What does 'हृदय' mean in the title?"],
    mcq=[
        ("सर्वाङ्गसुन्दरा टीका के लेखक", ["अरुणदत्त", "हेमाद्रि", "इन्दु", "डल्हण"], 0, "अरुणदत्त; हेमाद्रि — आयुर्वेदरसायन।"),
        ("अष्टाङ्गहृदय के शारीरस्थान में अध्याय", ["६", "८", "१०", "१२"], 0, "अ. हृ. शारीरस्थान — ६ अध्याय।"),
        ("अष्टाङ्गहृदय के उत्तरस्थान में अध्याय", ["४०", "५०", "६६", "८०"], 0, "उत्तरस्थान ४०; संग्रह में ५०।"),
        ("आयुर्वेदरसायन टीका किस ग्रन्थ पर है?", ["अष्टाङ्गहृदय", "चरक संहिता", "माधवनिदान", "सुश्रुत संहिता"], 0, "हेमाद्रि की टीका, अष्टाङ्गहृदय पर।"),
        ("अष्टाङ्गहृदय के कुल अध्याय", ["१२०", "१५०", "१८६", "६९"], 0, "६ स्थान, १२० अध्याय।"),
    ],
    mistakes=[
        "Giving अष्टाङ्गहृदय 8 स्थान because of 'अष्टाङ्ग'. It has **6 स्थान**; अष्टाङ्ग means eight **branches**.",
        "Attributing आयुर्वेदरसायन to अरुणदत्त — it is **हेमाद्रि's**.",
        "Mixing the counts of हृदय (120) and संग्रह (150).",
    ],
))

# --------------------------------------------------------------------------- Ashtanga Sangraha
T.append(dict(
    id="note.intro.ashtanga-sangraha", text_id="ashtanga-sangraha", name="अष्टाङ्गसंग्रह", en="Ashtanga Sangraha",
    glance="""अष्टाङ्गसंग्रह is the larger compendium bearing the name **वाग्भट**, in mixed prose and verse, covering all eight branches.
It has 6 स्थान and **150 chapters**, and is the fuller companion of अष्टाङ्गहृदय.
Only one commentary survives in full: **इन्दु's शशिलेखा**.
Exams ask its structure, its relation to अष्टाङ्गहृदय and the वृद्ध वाग्भट question.""",
    objectives=[
        "State the authorship question (वृद्ध वाग्भट / वाग्भट) and the approximate period.",
        "List the 6 स्थान with chapter counts (150 in all).",
        "Name इन्दु and his commentary शशिलेखा.",
        "Compare संग्रह and हृदय in form, size and use.",
    ],
    terms=[
        ("संग्रह", "a collection / compendium", "brings together earlier tantras"),
        ("गद्य-पद्य", "prose and verse", "the style of the संग्रह"),
        ("वृद्ध वाग्भट", "'the elder' वाग्भट", "name used for the author of the संग्रह by many historians"),
        ("शशिलेखा", "इन्दु's commentary", "the only complete surviving टीका on the संग्रह"),
    ],
    lineage="""| | |
|---|---|
| Author | **वाग्भट** — the text names his grandfather as वाग्भट and father as सिंहगुप्त; many historians call the author of the संग्रह **वृद्ध वाग्भट** |
| Relation to अष्टाङ्गहृदय | same name, same plan and many shared verses; whether one author wrote both is **disputed** |
| Commentator | **इन्दु** (traditionally a disciple of वाग्भट; placed later by most historians — **disputed**) |""",
    period="""- **अष्टाङ्गसंग्रह:** commonly placed around the **6th–7th century CE**, usually a little before or together with अष्टाङ्गहृदय — **disputed**.
- **इन्दु:** estimates range from the **7th to the 10th–11th century CE**.""",
    structure=table(["स्थान", "Chapters"], [
        ["सूत्रस्थान", "40"], ["शारीरस्थान", "12"], ["निदानस्थान", "16"], ["चिकित्सास्थान", "24"],
        ["कल्पस्थान", "8"], ["उत्तरस्थान", "50"], ["**Total**", "**150**"],
    ]),
    commentaries=table(["Commentary", "Commentator", "Note"], [
        ["**शशिलेखा**", "**इन्दु**", "the only complete surviving commentary"],
    ]) + "\n\nOther commentaries (e.g. by हरिश्चन्द्र) are reported in manuscript or citation only.",
    contrib="""- The fullest single-author style synthesis of चरक and सुश्रुत, keeping their prose explanations where हृदय keeps only verse.
- Useful for reading difficult हृदय verses — the संग्रह often gives the longer version.
- Like हृदय, covers all **eight branches** in one plan.""",
    trayi="""Not usually one of the बृहत्त्रयी in today's lists (the third member is अष्टाङ्गहृदय), but some older authors count the संग्रह, or 'वाग्भट' as a whole. It is a major classical compendium in its own right.""",
    opening=None,
    opening_note="",
    infographic="""```
वाग्भट (वृद्ध?) ──► अष्टाङ्गसंग्रह — गद्य + पद्य — 6 स्थान · 150 अध्याय — टीका: इन्दु (शशिलेखा)
वाग्भट          ──► अष्टाङ्गहृदय  — पद्य          — 6 स्थान · 120 अध्याय
```""",
    modern="""The संग्रह–हृदय pair is a classic example of a textbook and its condensed review book: one explains, the other is easy to memorise.""",
    exam_note="Asked in SA1 unit 1 as short notes and MCQs, nearly always in comparison with अष्टाङ्गहृदय.",
    long=["Compare अष्टाङ्गसंग्रह and अष्टाङ्गहृदय."],
    short=["अष्टाङ्गसंग्रह", "इन्दु and शशिलेखा", "वृद्ध वाग्भट"],
    viva=["How many chapters in अष्टाङ्गसंग्रह?", "Who wrote शशिलेखा?", "Is the संग्रह in prose or verse?", "How many chapters in its उत्तरस्थान?"],
    mcq=[
        ("अष्टाङ्गसंग्रह के कुल अध्याय", ["१५०", "१२०", "१८६", "२००"], 0, "६ स्थान, १५० अध्याय।"),
        ("शशिलेखा टीका के लेखक", ["इन्दु", "अरुणदत्त", "हेमाद्रि", "चक्रपाणि"], 0, "इन्दु — अष्टाङ्गसंग्रह पर।"),
        ("अष्टाङ्गसंग्रह के सूत्रस्थान में अध्याय", ["४०", "३०", "४६", "५०"], 0, "सूत्रस्थान ४०।"),
        ("अष्टाङ्गसंग्रह की रचना शैली", ["गद्य-पद्य मिश्रित", "केवल पद्य", "केवल गद्य", "सूत्र-भाष्य"], 0, "हृदय पूर्णतः पद्य में; संग्रह मिश्रित।"),
        ("अष्टाङ्गसंग्रह के उत्तरस्थान में अध्याय", ["५०", "४०", "६६", "८०"], 0, "उत्तरस्थान ५०।"),
    ],
    mistakes=[
        "Writing that the संग्रह is in verse only — that is **हृदय**; the संग्रह is **prose + verse**.",
        "Stating as fact that the same वाग्भट wrote both texts — it is **disputed**.",
        "Crediting शशिलेखा to अरुणदत्त or हेमाद्रि.",
    ],
))

# --------------------------------------------------------------------------- Bhela
T.append(dict(
    id="note.intro.bhela-samhita", text_id="bhela", name="भेल संहिता", en="Bhela Samhita",
    glance="""भेल संहिता is the tantra of **भेल**, a co-disciple of अग्निवेश under पुनर्वसु आत्रेय — so it is a sister text of चरक संहिता from the same आत्रेय school.
It survives only in **one incomplete manuscript** (Thanjavur), first printed in the early 20th century; many chapters are missing or broken.
Its plan follows the 8-स्थान, 120-chapter pattern known from चरक.
It is remembered for some views that differ from चरक, especially on the seat of मन (mind).""",
    objectives=[
        "Place भेल among the six disciples of आत्रेय.",
        "Describe how the text survives and why it is incomplete.",
        "State its plan (8 स्थान, 120 chapters as planned) and compare with चरक.",
        "Note its distinctive view on the seat of मन.",
    ],
    terms=[
        ("भेल / भेड", "the author; both spellings occur", "co-disciple of अग्निवेश"),
        ("आत्रेय सम्प्रदाय", "the medical school of पुनर्वसु आत्रेय", "अग्निवेश, भेल, जतूकर्ण, पराशर, हारीत, क्षारपाणि"),
        ("मातृका / पाण्डुलिपि", "manuscript", "a single Thanjavur manuscript"),
    ],
    lineage="""| | |
|---|---|
| Teacher | पुनर्वसु आत्रेय |
| Author | **भेल** — one of the six disciples named in च. सू. १ |
| Redactor | none known; the text was not revised like अग्निवेश तन्त्र |""",
    period="""- Traditionally contemporary with अग्निवेश; the date of the surviving text is **uncertain**.
- The single known manuscript is in the **Thanjavur (Tanjore) Sarasvati Mahal library**; the first printed edition appeared from **Calcutta University (1921)** — **check edition details**.""",
    structure="""Planned as **8 स्थान and 120 chapters**, on the same scheme as चरक (सूत्र 30, निदान 8, विमान 8, शारीर 8, इन्द्रिय 12, चिकित्सा 30, कल्प 12, सिद्धि 12). The surviving manuscript is **incomplete** — whole chapters and many passages are lost, so do not quote a total of surviving chapters or verses unless your edition gives it.""",
    commentaries="No classical commentary is known. Modern editions and translations (Sanskrit with Hindi/English) are the study aids.",
    contrib="""- An independent witness to the **आत्रेय school**, useful to compare with चरक.
- Places the seat of **मन** in the head (between शिरस् and तालु, as commonly cited), while चरक gives the हृदय as the seat of चेतना — a classic viva comparison.
- Shows that the six disciples did write separate tantras, as चरक says.""",
    trayi="""Not part of the बृहत् or लघु त्रयी; counted among the **major classical compendia** and the earliest surviving texts of the आत्रेय school.""",
    opening=None, opening_note="",
    infographic="""```
पुनर्वसु आत्रेय
 ├─► अग्निवेश → अग्निवेश तन्त्र → (चरक, दृढबल) → चरक संहिता
 └─► भेल → भेल संहिता (single, incomplete manuscript)
     जतूकर्ण · पराशर · हारीत · क्षारपाणि → tantras lost / known by citation
```""",
    modern="""भेल's placing of मन in the head is often quoted as being nearer to the modern view of the brain as the organ of mind; treat it as an interesting parallel, not proof.""",
    exam_note="Asked mainly as viva and MCQ in SA1 unit 1 and in Padartha Vijnana (seat of मन).",
    long=[],
    short=["भेल संहिता", "Six disciples of आत्रेय and their tantras"],
    viva=["Who was भेल's teacher?", "Where is the only manuscript of भेल संहिता?", "Where does भेल place मन?", "How many chapters were planned?"],
    mcq=[
        ("भेल किसके शिष्य थे?", ["पुनर्वसु आत्रेय", "धन्वन्तरि", "कश्यप", "वाग्भट"], 0, "आत्रेय के छह शिष्यों में एक।"),
        ("भेल संहिता की उपलब्ध पाण्डुलिपि", ["एक, अपूर्ण (तञ्जावूर)", "अनेक, पूर्ण", "नेपाल की ताड़पत्र", "तिब्बती अनुवाद"], 0, "एक ही अपूर्ण पाण्डुलिपि।"),
        ("भेल के अनुसार मन का स्थान", ["शिर और तालु के बीच", "हृदय", "नाभि", "गुद"], 0, "चरक — हृदय; भेल — शिर-तालु।"),
        ("भेल संहिता की योजना में स्थान", ["८", "६", "५", "३"], 0, "चरक के समान ८ स्थान।"),
        ("आत्रेय के शिष्यों में नहीं", ["सुश्रुत", "भेल", "जतूकर्ण", "हारीत"], 0, "सुश्रुत धन्वन्तरि के शिष्य।"),
    ],
    mistakes=[
        "Listing सुश्रुत among आत्रेय's disciples — he was **धन्वन्तरि's** disciple.",
        "Quoting a complete chapter list for भेल — the text is **incomplete**.",
    ],
))

# --------------------------------------------------------------------------- Kashyapa
T.append(dict(
    id="note.intro.kashyapa-samhita", text_id="kashyapa", name="काश्यप संहिता", en="Kashyapa Samhita",
    glance="""काश्यप संहिता (also called **वृद्धजीवकीय तन्त्र**) is the classic of **कौमारभृत्य** (paediatrics, with obstetrics and gynaecology).
It records the teaching of **मारीच कश्यप**, written by his disciple **वृद्ध जीवक** and later restored by **वात्स्य**.
The surviving text comes from a **single palm-leaf manuscript from Nepal**, published in **1938** with a long Sanskrit introduction (उपोद्घात) by राजगुरु **हेमराज शर्मा**.
Its plan is 8 स्थान (120 chapters) plus a **खिलस्थान of 80 chapters** — 200 in all — but much is lost.""",
    objectives=[
        "State the lineage कश्यप → वृद्ध जीवक → वात्स्य.",
        "Describe the recovery and publication of the text.",
        "List the स्थान with chapter counts, including खिलस्थान.",
        "Name its special contributions to कौमारभृत्य.",
    ],
    terms=[
        ("कौमारभृत्य", "care of children (and of mother and newborn)", "the main subject"),
        ("खिलस्थान", "supplementary section", "80 chapters, unique to this text"),
        ("लेहन", "medicated licking preparations for infants", "लेहनाध्याय"),
        ("दन्तजन्मिक", "concerning teething", "dentition chapter"),
        ("वेदनाध्याय", "chapter on recognising pain in infants", "सूत्रस्थान"),
        ("धात्री", "wet-nurse", "धात्री परीक्षा"),
        ("फक्क रोग", "a wasting disease of children", "खिलस्थान"),
    ],
    lineage="""| Stage | Person | Role |
|---|---|---|
| Teacher | **मारीच कश्यप** | उपदेष्टा |
| Author | **वृद्ध जीवक** (son of ऋचीक, per tradition) | wrote वृद्धजीवकीय तन्त्र |
| Restorer | **वात्स्य** | प्रतिसंस्कर्ता — received the lost text (tradition says from a यक्ष named अनायास) and restored it |
| Editor (modern) | **हेमराज शर्मा** (राजगुरु, Nepal) | published it in 1938 with the उपोद्घात |""",
    period="""- Original teaching: traditionally very old; dates in the literature range from about the **6th century BCE** onward — **disputed**.
- **वात्स्य's** restoration: commonly placed around the **6th–7th century CE** — **disputed**.
- **First edition:** Nepal Sanskrit Series, **1938**.""",
    structure=table(["स्थान", "Chapters (as planned)"], [
        ["सूत्रस्थान", "30"], ["निदानस्थान", "8"], ["विमानस्थान", "8"], ["शारीरस्थान", "8"], ["इन्द्रियस्थान", "12"],
        ["चिकित्सास्थान", "30"], ["सिद्धिस्थान", "12"], ["कल्पस्थान", "12"], ["खिलस्थान", "80"], ["**Total**", "**200**"],
    ]) + """

🟨 ==सिद्धिस्थान comes **before** कल्पस्थान here — the reverse of चरक.== The surviving text is only a fraction of this plan; many chapters are fragmentary or lost.""",
    commentaries="No classical commentary survives. हेमराज शर्मा's Sanskrit **उपोद्घात** (introduction) to the 1938 edition is the standard scholarly study; modern Hindi and English translations are used for teaching.",
    contrib="""- The only surviving classic devoted to **कौमारभृत्य**; it ranks कौमारभृत्य **first** among the eight branches.
- **लेहनाध्याय** — medicated लेह for infants, including सुवर्ण-based preparations (the basis cited for today's सुवर्णप्राशन practice).
- **दन्तजन्मिक** — teething and its disorders.
- **वेदनाध्याय** — how to recognise pain and its site in a child who cannot speak.
- **धात्री परीक्षा**, care of the newborn, गर्भिणी care, सूतिका care.
- **रेवती कल्प** and the **जातहारिणी** (disorders harming the fetus/child), **फक्क रोग**.""",
    trayi="""Not part of the बृहत् or लघु त्रयी; the principal classic of **कौमारभृत्य** (Balaroga / Kaumarabhritya subject).""",
    opening=None, opening_note="",
    infographic="""```
मारीच कश्यप ──► वृद्ध जीवक (वृद्धजीवकीय तन्त्र) ──► lost ──► वात्स्य (restored)
   ──► Nepal palm-leaf manuscript ──► हेमराज शर्मा, 1938 (उपोद्घात)
Plan: 8 स्थान (120) + खिलस्थान (80) = 200 · सिद्धि before कल्प
```""",
    modern="""वेदनाध्याय's attention to non-verbal pain signs in infants parallels modern behavioural pain scales for neonates.
Teething, newborn feeding and wet-nursing chapters show early concern for child nutrition; specific remedies (e.g. सुवर्णप्राशन) need modern safety and dose evidence.""",
    exam_note="Mostly asked in Kaumarabhritya (Third Professional) and as SA1 unit 1 MCQs/viva: lineage, हेमराज शर्मा, खिलस्थान, लेहन.",
    long=["Write the history and contributions of काश्यप संहिता to कौमारभृत्य."],
    short=["खिलस्थान", "लेहनाध्याय", "वृद्ध जीवक and वात्स्य"],
    viva=["Other name of काश्यप संहिता?", "Who restored it?", "Who published it in 1938?", "How many chapters in खिलस्थान?", "Which स्थान comes first here — सिद्धि or कल्प?"],
    mcq=[
        ("काश्यप संहिता का अन्य नाम", ["वृद्धजीवकीय तन्त्र", "अग्निवेश तन्त्र", "रुग्विनिश्चय", "हृदय"], 0, "वृद्ध जीवक द्वारा लिखित।"),
        ("काश्यप संहिता के प्रतिसंस्कर्ता", ["वात्स्य", "दृढबल", "नागार्जुन", "चन्द्रट"], 0, "वात्स्य ने पुनरुद्धार किया।"),
        ("काश्यप संहिता के खिलस्थान में अध्याय", ["८०", "६६", "५०", "४०"], 0, "खिलस्थान ८०।"),
        ("काश्यप संहिता का उपोद्घात लिखने वाले", ["हेमराज शर्मा", "यादवजी त्रिकमजी", "गङ्गाधर राय", "डल्हण"], 0, "नेपाल राजगुरु, १९३८ संस्करण।"),
        ("काश्यप संहिता का मुख्य विषय", ["कौमारभृत्य", "शल्य", "शालाक्य", "अगद"], 0, "बाल-स्त्री-प्रसूति चिकित्सा।"),
    ],
    mistakes=[
        "Saying वृद्ध जीवक is the redactor — he is the **author**; **वात्स्य** is the restorer.",
        "Giving 120 chapters as the total — with खिलस्थान it is **200** (as planned).",
        "Putting कल्प before सिद्धि as in चरक — in काश्यप, **सिद्धि comes first**.",
    ],
))

# --------------------------------------------------------------------------- Madhava Nidana
T.append(dict(
    id="note.intro.madhava-nidana", text_id="madhava-nidana", name="माधवनिदान", en="Madhava Nidana",
    glance="""माधवनिदान (original name **रुग्विनिश्चय**, 'determination of diseases') by **माधवकर** is the first text devoted wholly to **निदान** (diagnosis).
It collects the निदान, पूर्वरूप, रूप, सम्प्राप्ति, उपद्रव and अरिष्ट of each disease from earlier samhitas into one disease-by-disease order, in **69 chapters** (usual count).
Its standard commentary is the **मधुकोश** of विजयरक्षित, completed by his pupil श्रीकण्ठदत्त.
It is a member of the **लघुत्रयी** and the core classic of Roga Nidan (AyUG-RN).""",
    objectives=[
        "State the author, original name and approximate period of माधवनिदान.",
        "Describe its structure and the order in which it arranges diseases.",
        "Name the मधुकोश (विजयरक्षित–श्रीकण्ठदत्त) and आतङ्कदर्पण (वाचस्पति) commentaries.",
        "Explain its place in the लघुत्रयी and its influence on later texts.",
    ],
    terms=[
        ("रुग्विनिश्चय", "'determination of disease' — the original title", "माधवकर's own name for the book"),
        ("निदान पञ्चक", "the five means of diagnosis", "chapter 1"),
        ("मधुकोश", "the standard commentary", "विजयरक्षित and श्रीकण्ठदत्त"),
        ("आतङ्कदर्पण", "a later commentary", "वाचस्पति वैद्य"),
        ("लघुत्रयी", "the lesser triad", "माधवनिदान, शार्ङ्गधर संहिता, भावप्रकाश"),
    ],
    lineage="""| | |
|---|---|
| Author | **माधवकर** — son of **इन्दुकर** (as the colophons state) |
| Commentary 1 | **विजयरक्षित** — began the **मधुकोश** |
| Commentary 1 completed | **श्रीकण्ठदत्त** (his pupil) — finished the मधुकोश from about the अश्मरी chapter (≈ ch. 32/33) onward; the exact split differs between accounts |
| Commentary 2 | **वाचस्पति वैद्य** — आतङ्कदर्पण |""",
    period="""- **माधवकर:** commonly placed in the **7th–8th century CE**; a Persian/Arabic translation is said to have been made in the 8th century — **disputed**.
- **विजयरक्षित and श्रीकण्ठदत्त:** about **12th–13th century CE**.""",
    structure="""There are **no स्थान**: the chapters run continuously, one disease (or group) per chapter.

| Chapters | Content |
|---|---|
| 1 | पञ्चनिदान लक्षण (निदान पञ्चक) |
| 2 onwards | ज्वर, अतिसार, ग्रहणी, अर्श, अग्निमान्द्य … through the कायचिकित्सा diseases |
| later chapters | शल्य, शालाक्य (मुख, कर्ण, नासा, नेत्र, शिरो रोग), स्त्री and बाल रोग |
| last chapter | विष (toxicology) |

🟨 ==Usual count: **69 chapters**== (some editions number **70**, and some add appendices — follow your edition).""",
    commentaries=table(["Commentary", "Commentator", "Note"], [
        ["**मधुकोश**", "**विजयरक्षित** + **श्रीकण्ठदत्त**", "the standard commentary; earliest known"],
        ["आतङ्कदर्पण", "वाचस्पति वैद्य", "later; overlaps मधुकोश in many places"],
        ["Modern Hindi", "e.g. विद्योतिनी (सुदर्शन शास्त्री / यदुनन्दन उपाध्याय)", "standard student editions"],
    ]),
    contrib="""- The **first book wholly on diagnosis**; it fixed the order of diseases followed by later compendia (वृन्द, चक्रदत्त, भावप्रकाश …).
- Gathers each disease's description from several samhitas into one place, with उपद्रव and अरिष्ट.
- Gives the first full separate descriptions of diseases such as **आमवात** and an independent chapter on **अम्लपित्त** — commonly cited as माधव's original contributions.
- Its brevity and order made it the standard diagnostic text for teaching (tradition calls माधव the best authority for diagnosis — a popular saying).""",
    trayi="""माधवनिदान is a member of the **लघुत्रयी** (with शार्ङ्गधर संहिता and भावप्रकाश) — the later, smaller classics, as opposed to the बृहत्त्रयी.""",
    opening=("madhava-nidana/madhava.nidana.01.json", ["madhava.nidana.01.01", "madhava.nidana.01.02"], ["मा. नि. १/१", "मा. नि. १/२"]),
    opening_note="The मङ्गलाचरण bows to शिव, and the second verse states the aim: a concise रोगविनिश्चय from the words of many sages.",
    infographic="""```
चरक · सुश्रुत · वाग्भट ──► माधवकर ──► रुग्विनिश्चय = माधवनिदान (69 अध्याय, disease-wise)
                                        टीका: मधुकोश (विजयरक्षित → श्रीकण्ठदत्त) · आतङ्कदर्पण (वाचस्पति)
लघुत्रयी = माधवनिदान + शार्ङ्गधर संहिता + भावप्रकाश
```""",
    modern="""Organising each disease by causes, prodrome, features, pathogenesis, complications and prognosis is the same template as a modern clinical textbook chapter.
आमवात is often compared with rheumatoid arthritis — a useful teaching analogy, not an identity.""",
    exam_note="Core text for AyUG-RN (Roga Nidan, Second Professional) and an SA1 unit-1 history item. Typical: short note on माधवनिदान/मधुकोश, MCQs on chapter count and commentators.",
    long=["Write an introduction to माधवनिदान with its commentaries and contributions."],
    short=["मधुकोश", "लघुत्रयी", "Contributions of माधवकर"],
    viva=["Original name of माधवनिदान?", "Father of माधवकर?", "Who completed मधुकोश?", "Who wrote आतङ्कदर्पण?", "How many chapters?"],
    mcq=[
        ("माधवनिदान का मूल नाम", ["रुग्विनिश्चय", "सिद्धयोग", "चिकित्सासंग्रह", "रोगनिर्णय"], 0, "माधवकर ने इसे रुग्विनिश्चय कहा।"),
        ("मधुकोश टीका को पूर्ण करने वाले", ["श्रीकण्ठदत्त", "वाचस्पति", "अरुणदत्त", "चक्रपाणि"], 0, "विजयरक्षित ने आरम्भ किया, शिष्य श्रीकण्ठदत्त ने पूर्ण किया।"),
        ("आतङ्कदर्पण टीका के लेखक", ["वाचस्पति वैद्य", "विजयरक्षित", "डल्हण", "आढमल्ल"], 0, "माधवनिदान पर दूसरी प्रमुख टीका।"),
        ("माधवनिदान किस त्रयी में है?", ["लघुत्रयी", "बृहत्त्रयी", "दोनों", "किसी में नहीं"], 0, "माधवनिदान, शार्ङ्गधर, भावप्रकाश।"),
        ("माधवनिदान के प्रचलित अध्याय", ["६९", "१२०", "३२", "१५०"], 0, "सामान्यतः ६९ (कुछ संस्करणों में ७०)।"),
    ],
    mistakes=[
        "Saying माधवनिदान has स्थान like the samhitas — it has **continuous chapters**, no स्थान.",
        "Crediting the whole मधुकोश to विजयरक्षित — **श्रीकण्ठदत्त** completed it.",
        "Placing माधवनिदान in the बृहत्त्रयी — it is **लघुत्रयी**.",
    ],
))

# --------------------------------------------------------------------------- Sharangadhara
T.append(dict(
    id="note.intro.sharangadhara-samhita", text_id="sarangadhara", name="शार्ङ्गधर संहिता", en="Sharangadhara Samhita",
    glance="""शार्ङ्गधर संहिता by **शार्ङ्गधर** (son of दामोदर) is the classic of **भैषज्य कल्पना** (Ayurvedic pharmaceutics) and a member of the **लघुत्रयी**.
It has **3 खण्ड and 32 chapters**: पूर्व (7), मध्यम (12) and उत्तर (13).
It standardised weights and measures (मान), the पञ्चविध कषाय कल्पना and many dosage forms, and is the first classic to describe **नाडी परीक्षा** (pulse examination).
Its main commentaries are **आढमल्ल's दीपिका** and **काशीराम's गूढार्थदीपिका**.""",
    objectives=[
        "State the author and approximate period of शार्ङ्गधर संहिता.",
        "List the 3 खण्ड with chapter counts and content.",
        "Name the commentaries of आढमल्ल and काशीराम.",
        "Describe its contributions to भैषज्य कल्पना and diagnosis.",
    ],
    terms=[
        ("खण्ड", "part / section", "3 in शार्ङ्गधर"),
        ("मान परिभाषा", "rules of weights and measures", "पूर्वखण्ड 1 (मागध and कालिङ्ग मान)"),
        ("पञ्चविध कषाय कल्पना", "five basic preparations — स्वरस, कल्क, क्वाथ, हिम, फाण्ट", "मध्यमखण्ड 1–4"),
        ("नाडी परीक्षा", "pulse examination", "पूर्वखण्ड"),
        ("भैषज्य कल्पना", "pharmaceutics", "AyUG-RB"),
    ],
    lineage="""| | |
|---|---|
| Author | **शार्ङ्गधर**, son of **दामोदर** |
| Commentator | **आढमल्ल** — दीपिका (~13th–14th c.) |
| Commentator | **काशीराम वैद्य** — गूढार्थदीपिका (~16th c.) |
| Others | रुद्रभट्ट and later Hindi commentators (e.g. Dipika/Jiwanprada Hindi editions) |""",
    period="""- **शार्ङ्गधर:** commonly placed in the **13th–14th century CE** (the upper limit comes from आढमल्ल's commentary) — **approximate**.""",
    structure=table(["खण्ड", "Chapters", "Core subject"], [
        ["पूर्वखण्ड", "7", "मान परिभाषा, भैषज्य आख्यान, नाडी परीक्षा, दीपन-पाचन etc. definitions, आहार, कला, रोग गणना"],
        ["मध्यमखण्ड", "12", "स्वरस, क्वाथ, फाण्ट, हिम, कल्क, चूर्ण, गुटिका, अवलेह, स्नेह, सन्धान, धातु-शोधन-मारण, रस योग"],
        ["उत्तरखण्ड", "13", "स्नेहन, स्वेदन, वमन, विरेचन, बस्ति, नस्य, धूम, गण्डूष, लेप, रक्तमोक्षण, नेत्र कर्म"],
        ["**Total**", "**32**", ""],
    ]),
    commentaries=table(["Commentary", "Commentator", "Note"], [
        ["**दीपिका**", "**आढमल्ल**", "the earliest well-known commentary"],
        ["**गूढार्थदीपिका**", "**काशीराम वैद्य**", "printed together with आढमल्ल in standard editions"],
    ]),
    contrib="""- The first classic to describe **नाडी परीक्षा** (pulse examination) as a diagnostic tool.
- Standardised **मान** (weights and measures) — मागध मान preferred, कालिङ्ग मान also given.
- Systematised the **पञ्चविध कषाय कल्पना** and their derivatives with dose and shelf life (सवीर्यता अवधि).
- Includes **रस-धातु** preparations (शोधन, मारण) — reflects the growth of रसशास्त्र.
- A short, practical **formulary** of well-tried योग; the basis of much of the AyUG-RB syllabus.
- Gives a list of diseases (रोग गणना) and anatomical counts in पूर्वखण्ड.""",
    trayi="""शार्ङ्गधर संहिता is a member of the **लघुत्रयी** (माधवनिदान, शार्ङ्गधर संहिता, भावप्रकाश).""",
    opening=("sarangadhara/sarangadhara.purva.01.json", ["sarangadhara.purva.01.1", "sarangadhara.purva.01.2"], ["शा. पू. १/१", "शा. पू. १/२"]),
    opening_note="The मङ्गलाचरण invokes शिव (पुरारि); the second verse states the aim — a good collection of well-tried योग.",
    infographic="""```
शार्ङ्गधर संहिता — 3 खण्ड · 32 अध्याय
 पूर्व (7): मान · नाडी परीक्षा · परिभाषा
 मध्यम (12): स्वरस → कल्क → क्वाथ → हिम → फाण्ट → चूर्ण/गुटिका/अवलेह/स्नेह/सन्धान/रस
 उत्तर (13): पञ्चकर्म और उपकर्म
टीका: आढमल्ल — दीपिका · काशीराम — गूढार्थदीपिका
```""",
    modern="""Its standard measures, dosage forms and shelf-life rules parallel the role of a pharmacopoeia and formulary today; the Ayurvedic Formulary of India cites many शार्ङ्गधर योग.
नाडी परीक्षा is a traditional diagnostic skill; its reliability is still being studied.""",
    exam_note="Core reference for AyUG-RB (Rasashastra & Bhaishajya Kalpana, Second Professional) and an SA1 unit-1 history item. Typical MCQs: खण्ड chapter counts, आढमल्ल/काशीराम, नाडी परीक्षा.",
    long=["Write an introduction to शार्ङ्गधर संहिता and its contributions to भैषज्य कल्पना."],
    short=["आढमल्ल", "नाडी परीक्षा in शार्ङ्गधर", "Structure of शार्ङ्गधर संहिता"],
    viva=["Father of शार्ङ्गधर?", "How many chapters in मध्यमखण्ड?", "Who wrote गूढार्थदीपिका?", "Which classic first describes नाडी परीक्षा?", "Name the लघुत्रयी."],
    mcq=[
        ("शार्ङ्गधर संहिता के कुल अध्याय", ["३२", "६९", "१२०", "३०"], 0, "पूर्व ७ + मध्यम १२ + उत्तर १३ = ३२।"),
        ("गूढार्थदीपिका टीका के लेखक", ["काशीराम", "आढमल्ल", "हेमाद्रि", "श्रीकण्ठदत्त"], 0, "आढमल्ल — दीपिका।"),
        ("नाडी परीक्षा का प्रथम वर्णन", ["शार्ङ्गधर संहिता", "चरक संहिता", "सुश्रुत संहिता", "अष्टाङ्गहृदय"], 0, "शार्ङ्गधर पूर्वखण्ड।"),
        ("शार्ङ्गधर संहिता के मध्यमखण्ड में अध्याय", ["१२", "७", "१३", "८"], 0, "मध्यमखण्ड १२।"),
        ("शार्ङ्गधर के पिता", ["दामोदर", "सिंहगुप्त", "इन्दुकर", "कपिलबल"], 0, "सिंहगुप्त — वाग्भट; इन्दुकर — माधवकर; कपिलबल — दृढबल।"),
    ],
    mistakes=[
        "Calling the divisions of शार्ङ्गधर 'स्थान' — they are **खण्ड**.",
        "Swapping मध्यम (12) and उत्तर (13) chapter counts.",
        "Crediting नाडी परीक्षा to चरक or सुश्रुत — the first classical description is **शार्ङ्गधर's**.",
    ],
))


def build(t, seed):
    has_sh = bool(t["opening"])
    shloka_note = ("The opening shlokas are quoted from the text already stored in AaptaKosha's chapter data, with its stored Hindi अनुवाद."
                   if has_sh else "No shloka is quoted here, because AaptaKosha does not yet hold a verified source text of this samhita.")
    parts = [f"# Introduction to Samhita: {t['name']} ({t['en']})", "",
             HEADER.format(shloka_note=shloka_note), "",
             "## 1. At a glance", "", t["glance"], "",
             "## 2. Learning objectives", "", "\n".join(f"{i}. {o}" for i, o in enumerate(t["objectives"], 1)), "",
             "## 3. Sanskrit terms", "", table(["Term", "Meaning", "Where it is used"], [list(r) for r in t["terms"]]), "",
             "## 4. Core content", "",
             "### 4.1 Author, redactors and lineage (परम्परा)", "", t["lineage"], "",
             "### 4.2 Period", "", t["period"], "",
             box("mis", "Dates for the classics are scholarly estimates. In exams give a **range** and add 'date disputed' where it is."), "",
             "### 4.3 Structure — sections and chapters", "", t["structure"], "",
             "### 4.4 Main commentaries (टीका)", "", t["commentaries"], "",
             "### 4.5 Special contributions", "", t["contrib"], "",
             "### 4.6 Place in बृहत्त्रयी / लघुत्रयी", "", box("key", t["trayi"]), ""]
    if has_sh:
        path, ids, refs = t["opening"]
        parts += ["### 4.7 Opening shloka", "", t["opening_note"], ""]
        for vid, ref in zip(ids, refs):
            parts += [shloka(path, vid, ref), ""]
    parts += ["## 5. Infographic", "", t["infographic"], "",
              "## 6. Modern correlation", "", box("clin", t["modern"]), "",
              "## 7. Exam section", "", box("exam", t["exam_note"] + " (Marks split: follow your university's blueprint — AaptaKosha has not verified it.)"), ""]
    if t["long"]:
        parts += ["**Long answer**", ""] + [f"- {q}" for q in t["long"]] + [""]
    parts += ["**Short notes**", ""] + [f"- {q}" for q in t["short"]] + [""]
    parts += ["**Viva**", ""] + [f"- {q}" for q in t["viva"]] + [""]
    parts += ["**MCQs (with answers)**", "", mcqs(t["mcq"], seed), ""]
    parts += ["## 8. Common mistakes", ""]
    for m in t["mistakes"]:
        parts += [box("mis", m), ""]
    return "\n".join(parts).rstrip() + "\n"


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)
    ids = []
    letters = []
    for i, t in enumerate(T):
        md = build(t, i)
        letters += [l for l in md.split("**Answer:** (")[1:]]
        title = f"Introduction — {t['name']} ({t['en']}): author, period, structure, commentaries"
        doc = {"schema_version": 1, "content_id": t["id"], "kind": "study_note", "subject_id": "AyUG-SA1",
               "title": title, "body_md": md}
        path = f"notes/{t['id']}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        e = by_id.get(t["id"])
        if not e:
            order += 1
            e = {"content_id": t["id"], "kind": "study_note", "path": path, "order": order}
            entries.append(e)
            by_id[t["id"]] = e
        e.update({"title": title, "text_id": t["text_id"], "subject_ids": ["AyUG-SA1"]})
        ids.append(t["id"])
    spread = {c: sum(1 for l in letters if l.startswith(c)) for c in "abcd"}
    assert min(spread.values()) >= 6, spread
    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y1.json")
    cur = json.load(open(cur_p, encoding="utf8"))
    hit = []

    def walk(nodes):
        for nd in nodes:
            if nd.get("node_id") == "y1-sa1-1":
                cur_ids = nd.get("content_ids", [])
                nd["content_ids"] = cur_ids + [x for x in ids if x not in cur_ids]
                hit.append(nd)
            walk(nd.get("children", []))

    for s in cur["subjects"]:
        if s["subject_id"] == "AyUG-SA1":
            walk(s["nodes"])
    assert len(hit) == 1
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(ids), "intro notes; MCQ answer spread", spread)


main()
