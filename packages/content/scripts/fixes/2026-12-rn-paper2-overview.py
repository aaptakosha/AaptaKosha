#!/usr/bin/env python3
"""AyUG-RN Paper II (Vyadhi Vigyan) overview note: NCISM topics 29-88 mapped by srotas.

Writes note.roga-nidan.23-paper2-vyadhi-vigyan-overview and links it (plus the Madhava Nidana
chapters 02-12 already in the app) from the y2 curriculum node y2-rn-paper2, which has no
unit children in the y2 file.

Topic list, terms, lecture hours and marks are read from the NCISM AyUG-RN curriculum PDF
(Table 2, Paper 2). Shlokas are quoted verbatim (whitespace only) from the Madhava Nidana
files in this repo (Wikisource rev 75848); their Hindi अनुवाद is the repo's.
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-rn-paper2-overview.py
"""
import json, os

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
MN = os.path.join(DATA, "samhita", "madhava-nidana")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
CID = "note.roga-nidan.23-paper2-vyadhi-vigyan-overview"
NODE = "y2-rn-paper2"
CHAPTERS = [f"madhava.nidana.{i:02d}" for i in range(2, 13)]
_cache = {}


def verse(ch, label):
    if ch not in _cache:
        d = json.load(open(os.path.join(MN, f"madhava.nidana.{ch:02d}.json"), encoding="utf8"))
        _cache[ch] = {v["label"]: v for v in d["verses"]}
    v = _cache[ch][str(label)]
    assert v["anuvad_hi"], (ch, label)
    return [" ".join(l.split()) for l in v["sanskrit"].split("\n")], v["anuvad_hi"]


def shloka(ch, label, why):
    lines, hindi = verse(ch, label)
    ref = f"मा. नि. {ch}/{label}".translate(DIGITS)
    return "\n".join([f"> 📜 **SHLOKA** — {ref}", ">"] + [f"> {t}" for t in lines] +
                     [">", f"> **अनुवाद:** {hindi}", ">", f"> *Why it matters here:* {why}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


# (NCISM sr no, topic as in Table 2, term, kind C=classical / M=modern, primary srotas, MN chapter in app)
TOPICS = [
    (29, "अग्निमान्द्य (Agnimandya) – अजीर्ण, आनाह, आध्मान, आटोप", 2, "C", "अन्नवह", "06"),
    (30, "छर्दि (Chhardi)", 2, "C", "अन्नवह", ""),
    (31, "अम्लपित्त (Amlapitta)", 2, "C", "अन्नवह", ""),
    (32, "शूल (Shoola) – परिणाम शूल, अन्नद्रव शूल", 2, "C", "अन्नवह", ""),
    (33, "अतिसार, प्रवाहिका (Atisara, Pravahika)", 2, "C", "पुरीषवह (+ उदकवह)", "03"),
    (34, "ग्रहणी (Grahani)", 2, "C", "अन्नवह–पुरीषवह", "04"),
    (35, "विसूचिका, अलसक, विलम्बिका", 2, "C", "अन्नवह", "06"),
    (36, "Common GIT diseases — ulcer / non-ulcer dyspepsia, IBS, IBD", 2, "M", "अन्नवह / पुरीषवह", ""),
    (37, "मूत्रकृच्छ्र (Mutrakrichhra)", 2, "C", "मूत्रवह", ""),
    (38, "मूत्राघात (Mutraghata)", 2, "C", "मूत्रवह", ""),
    (39, "Common urinary diseases — UTI, prostatomegaly, nephrotic, nephritic, AKI, CKD", 2, "M", "मूत्रवह", ""),
    (40, "हिक्का (Hikka)", 2, "C", "प्राणवह", "12"),
    (41, "श्वास (Shwasa)", 2, "C", "प्राणवह", "12"),
    (42, "कास (Kasa)", 2, "C", "प्राणवह", "11"),
    (43, "राजयक्ष्मा, शोष (Rajayakshma, Shosha)", 2, "C", "रसवह (सङ्ग) → सर्व धातु; प्राणवह लक्षण", "10"),
    (44, "Common lung disorders — pneumonia, COPD, pleural effusion, bronchiectasis", 2, "M", "प्राणवह", ""),
    (45, "ज्वर (Jwara) — दोषज, आगन्तुज, विषम, पुनरावर्तक; आम-पच्यमान-निराम", 2, "C", "रसवह (आमाशय से)", "02"),
    (46, "मसूरिका – रोमान्तिका (Masurika – Romantika)", 2, "C", "रसवह–रक्तवह (त्वक्)", ""),
    (47, "Fever — mechanism; eruptive, parasitic (filaria, malaria), typhoid, dengue, influenza, chikungunya", 2, "M", "रसवह", ""),
    (48, "पाण्डु (Pandu)", 2, "C", "रसवह–रक्तवह", "08"),
    (49, "रक्तपित्त (Raktapitta)", 2, "C", "रक्तवह", "09"),
    (50, "Haematopoietic diseases — anaemias, thalassaemia, sickle cell, leukaemia, thrombocytopenia", 2, "M", "रक्तवह", ""),
    (51, "हृद्रोग (Hridroga)", 2, "C", "रसवह (मूल हृदय) / प्राणवह", ""),
    (52, "शोथ (Shotha)", 2, "C", "रसवह / उदकवह", ""),
    (53, "Cardiovascular — CAD (IHD, MI), CCF", 2, "M", "रसवह", ""),
    (54, "कामला (Kamala)", 2, "C", "रक्तवह (मूल यकृत्)", "08"),
    (55, "उदर रोग (Udara roga)", 2, "C", "उदकवह + स्वेदवह (अवरोध)", ""),
    (56, "Hepatobiliary — cirrhosis, alcoholic / non-alcoholic liver disease, hepatitis, jaundice, ascites", 2, "M", "रक्तवह / उदकवह", ""),
    (57, "कुष्ठ — महाकुष्ठ, क्षुद्रकुष्ठ (चरक)", 3, "C", "रक्तवह, मांसवह, त्वक् (+ उदक)", ""),
    (58, "शीतपित्त (Sheetapitta)", 3, "C", "रसवह–रक्तवह (त्वक्)", ""),
    (59, "श्वित्र (Shwitra)", 3, "C", "रक्तवह–मांसवह (त्वक्)", ""),
    (60, "विसर्प (Visarpa)", 3, "C", "रक्तवह (+ रस, मांस, लसीका)", ""),
    (61, "Skin diseases — eczema, urticaria, psoriasis, lichen planus, pemphigus, fungal, leprosy, vitiligo, cellulitis", 3, "M", "रक्तवह / मांसवह", ""),
    (62, "गलगण्ड (Galaganda)", 3, "C", "मांसवह–मेदोवह", ""),
    (63, "Thyroid disorders — hypo- and hyperthyroidism", 3, "M", "मेदोवह / रसवह", ""),
    (64, "स्थौल्य – कार्श्य (Sthoulya – Karshya)", 3, "C", "मेदोवह (स्थौल्य); रसवह (कार्श्य)", ""),
    (65, "Obesity", 3, "M", "मेदोवह", ""),
    (66, "प्रमेह (Prameha)", 3, "C", "मेदोवह + मूत्रवह", ""),
    (67, "Diabetes mellitus and pancreatitis", 3, "M", "मेदोवह / अन्नवह", ""),
    (68, "वातव्याधि — सामान्य निदान, पूर्वरूप, लक्षण", 3, "C", "मज्जावह; सर्व स्रोतस् (वात)", ""),
    (69, "स्नायुगत वात, आक्षेपक–अपतानक, अर्दित, पक्षाघात, कम्पवात, गृध्रसी, विश्वाची, पङ्गुत्व", 3, "C", "मज्जावह / स्नायु (मांसवह मूल)", ""),
    (70, "Neurologic & spine — Parkinson's, stroke, Bell's palsy, MND, transverse myelitis, epilepsy (organic), sciatica, spondylosis", 3, "M", "मज्जावह", ""),
    (71, "सन्धिगत वात, अस्थि-मज्जागत वात, कटिग्रह, मन्यास्तम्भ, वातकण्टक, अवबाहुक, अंसशोष", 3, "C", "अस्थिवह–मज्जावह", ""),
    (72, "Bone, joint and muscle — OA, osteoporosis, frozen shoulder, plantar fasciitis, tennis elbow, CTS, muscular dystrophy", 3, "M", "अस्थिवह / मांसवह", ""),
    (73, "आमवात (Amavata)", 3, "C", "रसवह (आम) → सन्धि", ""),
    (74, "वातरक्त (Vatarakta)", 3, "C", "रक्तवह → सन्धि", ""),
    (75, "Immunological & metabolic — rheumatic fever, RA, SLE, ankylosing spondylitis, gout", 3, "M", "रसवह / रक्तवह → सन्धि", ""),
    (76, "क्लैब्य, वन्ध्यत्व (Klaibya, Vandhyatva)", 3, "C", "शुक्रवह / आर्तववह", ""),
    (77, "Sexual dysfunction and infertility", 3, "M", "शुक्रवह / आर्तववह", ""),
    (78, "उन्माद, अपस्मार (Unmada, Apasmara)", 3, "C", "मनोवह (+ हृदय, संज्ञावह)", ""),
    (79, "विषाद (Vishada)", 3, "C", "मनोवह", ""),
    (80, "मूर्च्छा, संन्यास (Murchha, Sanyasa)", 3, "C", "संज्ञावह / मनोवह", ""),
    (81, "Common psychiatric — depression, anxiety neurosis, epilepsy (non-organic)", 3, "M", "मनोवह", ""),
    (82, "फिरङ्ग, उपदंश (Phiranga, Upadamsha)", 3, "C", "शुक्रवह (प्रवेश-मार्ग) → रक्तवह", ""),
    (83, "Syphilis & gonorrhoea", 3, "M", "शुक्रवह / मूत्रवह → रक्तवह", ""),
    (84, "क्रिमिरोग (Krimiroga)", 3, "C", "पुरीषवह (पुरीषज), रक्तवह (रक्तज), कफ", "07"),
    (85, "Parasites — hookworm, roundworm, threadworm, pinworm", 3, "M", "पुरीषवह", "07"),
    (86, "खालित्य, पालित्य (Khalitya, Palitya)", 3, "C", "अस्थिवह (केश = अस्थि-मल)", ""),
    (87, "श्लीपद (Shleepada)", 3, "C", "रसवह–रक्तवह–मांसवह (कफ)", ""),
    (88, "Tuberculosis", 3, "M", "प्राणवह / रसवह", "10"),
]

assert [t[0] for t in TOPICS] == list(range(29, 89))


def topic_table():
    rows = ["| NCISM no. | Topic | Term | Type | Main स्रोतस् (teaching map) | मा. नि. in app |",
            "|---|---|---|---|---|---|"]
    for no, name, term, kind, sro, ch in TOPICS:
        mn = f"ch. {int(ch)}" if ch else "—"
        rows.append(f"| {no} | {name} | {term} | {'classical' if kind == 'C' else 'modern'} | {sro} | {mn} |")
    return "\n".join(rows)


GROUPS = [
    ("प्राणवह (breath)", "हिक्का, श्वास, कास; lung disorders; tuberculosis", "40–44, 88", "11, 12"),
    ("अन्नवह (food intake & digestion)", "अग्निमान्द्य–अजीर्ण, छर्दि, अम्लपित्त, शूल, विसूचिका–अलसक–विलम्बिका, ग्रहणी; GIT diseases", "29–32, 34–36", "4, 6"),
    ("पुरीषवह (faeces)", "अतिसार–प्रवाहिका, ग्रहणी, क्रिमि (पुरीषज); IBS/IBD; worms", "33–34, 36, 84–85", "3, 4, 7"),
    ("उदकवह (body water)", "उदर, शोथ (part); ascites", "52, 55–56", "—"),
    ("रसवह (plasma / nutrient fluid)", "ज्वर, पाण्डु, हृद्रोग, शोथ, राजयक्ष्मा (रसमार्ग-अवरोध), आमवात (आम), श्लीपद; fevers, CVD", "43, 45–48, 51–53, 73, 87", "2, 8, 10"),
    ("रक्तवह (blood)", "रक्तपित्त, कामला, कुष्ठ, शीतपित्त, श्वित्र, विसर्प, वातरक्त; blood, liver, skin diseases", "49–50, 54, 56–61, 74", "8, 9"),
    ("मांसवह / मेदोवह (muscle, fat)", "गलगण्ड, स्थौल्य, प्रमेह; thyroid, obesity, diabetes", "62–67", "—"),
    ("अस्थिवह / मज्जावह (bone, marrow & nerve)", "वातव्याधि, स्नायुगत / सन्धिगत / अस्थि-मज्जागत वात, खालित्य–पालित्य; neuro, spine, bone-joint", "68–72, 86", "—"),
    ("मूत्रवह (urine)", "मूत्रकृच्छ्र, मूत्राघात; urinary diseases (प्रमेह also)", "37–39", "—"),
    ("शुक्रवह / आर्तववह (reproduction)", "क्लैब्य, वन्ध्यत्व, फिरङ्ग, उपदंश; sexual dysfunction, STDs", "76–77, 82–83", "—"),
    ("मनोवह / संज्ञावह (mind, consciousness)", "उन्माद, अपस्मार, विषाद, मूर्च्छा, संन्यास; psychiatric disorders", "78–81", "—"),
]


def group_table():
    rows = ["| स्रोतस् | Diseases in Paper II | NCISM nos. | मा. नि. chapters in app |", "|---|---|---|---|"]
    rows += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in GROUPS]
    return "\n".join(rows)


def mcqs(items):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


MCQ = [
    ("In Paper II (NCISM Table 2), which topic number is श्वास (including तमक श्वास)?",
     ["40", "41", "42", "43"], 1, "40 हिक्का, 41 श्वास, 42 कास, 43 राजयक्ष्मा–शोष."),
    ("मा. नि. १०/२ explains शोष in राजयक्ष्मा mainly as:",
     ["अतिप्रवृत्ति of पुरीषवह", "विमार्गगमन of रक्त", "रसवह मार्ग blocked by कफ-प्रधान दोष", "सिराग्रन्थि of प्राणवह"], 2,
     "रुद्धेषु रसवर्त्मसु — the following धातु are not nourished, so the person wastes."),
    ("रक्तपित्त flowing out through nose and mouth is the classic example of which स्रोतोदुष्टि?",
     ["सङ्ग", "सिराग्रन्थि", "अतिप्रवृत्ति only", "विमार्गगमन (with अतिप्रवृत्ति)"], 3,
     "ऊर्ध्व / अधो मार्ग flow (मा. नि. ९/२–३) is wrong-path plus excess flow."),
    ("According to मा. नि. ६/२, विषम अग्नि produces:",
     ["वातज रोग", "पित्तज रोग", "कफज रोग", "सन्निपातज रोग"], 0, "विषमो वातजान् रोगान् — तीक्ष्ण → पित्तज, मन्द → कफज."),
    ("In मा. नि. २/२ the दोष causing ज्वर first lodge in the:",
     ["पक्वाशय", "आमाशय", "हृदय", "यकृत्"], 1, "दोषा ह्यामाशयाश्रयाः … रसानुगाः — then spread with रस."),
    ("Which pair is correctly matched with its स्रोतस्?",
     ["कामला — प्राणवह", "प्रमेह — अस्थिवह", "कास — प्राणवह", "अतिसार — मज्जावह"], 2,
     "कास: दूषित प्राण with उदान (मा. नि. ११/२)."),
]


GLANCE = """Paper II of रोग निदान (Roga Nidan) is व्याधि विज्ञान (study of individual diseases): NCISM topics 29–88, about 60 diseases in 90 lecture hours, 100 marks.
Each classical disease is followed by its modern counterpart group (e.g. श्वास → lung disorders, पाण्डु → anaemias), so the paper is a paired classical–modern syllabus.
The easiest way to hold 60 topics is by स्रोतस् (body channel): प्राणवह, अन्नवह, पुरीषवह, उदकवह, रसवह, रक्तवह, मांस-मेदोवह, अस्थि-मज्जावह, मूत्रवह, शुक्र-आर्तववह, मनोवह.
For every disease learn the same frame — निदान, पूर्वरूप, रूप, उपशय, सम्प्राप्ति (पञ्चनिदान), then भेद, उपद्रव, साध्यासाध्यता.
माधवनिदान chapters 2–12 already in this app cover ज्वर, अतिसार, ग्रहणी, अर्श, अजीर्ण group, क्रिमि, पाण्डु–कामला, रक्तपित्त, राजयक्ष्मा, कास and हिक्का–श्वास."""

OBJECTIVES = [
    "List the Paper II topics (NCISM 29–88) with their term and marks group, and pair each classical disease with its modern topic.",
    "Group the diseases by the main स्रोतस् involved and name the type of स्रोतोदुष्टि (अतिप्रवृत्ति, सङ्ग, सिराग्रन्थि, विमार्गगमन) in key examples.",
    "Apply the पञ्चनिदान frame (निदान, पूर्वरूप, रूप, उपशय, सम्प्राप्ति) plus भेद, उपद्रव and साध्यासाध्यता to any disease (NCISM CO1, CO2, CO5).",
    "Quote the सम्प्राप्ति shlokas of ज्वर, राजयक्ष्मा, रक्तपित्त, कास and श्वास from माधवनिदान and explain the srotas logic in each.",
    "Plan revision of the paper using the माधवनिदान chapters available in the app.",
]

TERMS = [
    ("व्याधि विज्ञान", "study of individual diseases", "name of Paper II"),
    ("स्रोतस्", "body channel that carries and transforms धातु, दोष, मल", "च. वि. ५ (स्रोतोविमान)"),
    ("स्रोतोदुष्टि", "vitiation of a channel: अतिप्रवृत्ति (excess flow), सङ्ग (obstruction), सिराग्रन्थि (nodular swelling), विमार्गगमन (wrong path)", "च. वि. ५; Paper I unit 8"),
    ("मूल", "root / seat of a स्रोतस्", "e.g. प्राणवह मूल — हृदय, महास्रोतस् (Charaka)"),
    ("पञ्चनिदान", "the five means of diagnosis", "मा. नि. १"),
    ("सम्प्राप्ति", "pathogenesis — how दोष reach and damage दूष्य", "मा. नि. १"),
    ("अग्निमान्द्य", "weakened digestive fire", "मा. नि. ६"),
    ("आम", "undigested, sticky metabolic residue", "ज्वर, ग्रहणी, आमवात"),
    ("रसानुग", "spreading along with रस धातु", "मा. नि. २/२ (ज्वर)"),
    ("रसवर्त्म", "pathway of रस (रसवह स्रोतस्)", "मा. नि. १०/२ (राजयक्ष्मा)"),
    ("ऊर्ध्वग / अधोग", "upward / downward route of bleeding", "मा. नि. ९/२–३ (रक्तपित्त)"),
    ("साध्यासाध्यता", "curability, controllability or incurability", "every disease"),
]

CORE = f"""### 4.1 What Paper II asks of you

{box("key", '''Paper II = "Vyadhi Vigyan, contemporary understanding and updates" (NCISM AyUG-RN, Table 2).
Topics 29–88 · 90 lecture hours + 70 non-lecture hours · 100 marks.
Term 2: topics 29–56 (digestive, urinary, respiratory, fevers, blood, heart, liver).
Term 3: topics 57–88 (skin, endocrine-metabolic, वातव्याधि and musculoskeletal, reproductive, mind, STDs, worms, hair, filaria, TB).''')}

The marks column of Table 2 shows three blocks: **43 marks** starting at topic 29, **25 marks** starting at topic 49 (रक्तपित्त) and **32 marks** starting at topic 64 (स्थौल्य–कार्श्य). Read as blocks, that is 29–48 = 43, 49–63 = 25, 64–88 = 32 (total 100). This reading of the table is ours — check it with your college's paper pattern.

### 4.2 Why organise by स्रोतस्

Every disease is a स्रोतोदुष्टि somewhere: a दोष, carried by wrong diet and lifestyle, lodges in a channel and harms its दूष्य (tissue). Once you know which channel is involved you already know half the लक्षण (from the channel's own दुष्टि signs) and the line of treatment. Paper I taught the four types of स्रोतोदुष्टि (unit 8); Paper II applies them disease by disease.

{group_table()}

The mapping above is a teaching map, not a classical list: many diseases touch several channels (प्रमेह — मेद, मूत्र and all धातु; उदर — उदक, स्वेद, अन्न), and a modern disease can sit in more than one row.

### 4.3 Key samprapti shlokas from माधवनिदान (by srotas)

**प्राणवह — कास and श्वास**

{shloka(11, 2, "The प्राण वायु, pushed by उदान, leaves the mouth with a cracked-bell sound: कास is a विमार्गगमन of प्राणवह स्रोतस्.")}

{shloka(12, 17, "In श्वास, कफ blocks the channels and the obstructed वायु spreads in all directions: सङ्ग (obstruction) with प्रतिलोम वात.")}

**अन्नवह — agni decides the disease**

{shloka(6, 2, "The state of जाठराग्नि sets which दोष-type disease follows; अग्निमान्द्य is the root of अजीर्ण, विसूचिका, अलसक, ग्रहणी and अतिसार.")}

**पुरीषवह — अतिसार**

{shloka(3, 4, "Watery धातु (अप्) dampens the agni, mixes with faeces and is driven down by वायु: अतिप्रवृत्ति of पुरीषवह (with उदकवह).")}

**रसवह — ज्वर and राजयक्ष्मा**

{shloka(2, 2, "ज्वर begins in the आमाशय, throws the कोष्ठाग्नि outward and spreads with रस — the reason रसवह is the channel of fever.")}

{shloka(10, 2, "कफ-प्रधान दोष block the रस pathways (सङ्ग); later धातु starve and the patient wastes (शोष).")}

**रक्तवह — रक्तपित्त, पाण्डु, कामला**

{shloka(9, 2, "Burnt (विदग्ध) पित्त spoils रक्त, which then leaves by an upward, downward or both routes: अतिप्रवृत्ति + विमार्गगमन.")}

{shloka(8, 2, "In पाण्डु the दोष spoil रक्त and the skin turns pale — रक्त (and रस) are the दूष्य.")}

{shloka(8, 16, "A पाण्डु patient who keeps taking पित्तकर food develops कामला: पित्त burns रक्त and मांस. One disease becoming the cause of the next (निदानार्थकर रोग).")}

### 4.4 One frame for every disease

{box("mem", '''नि-पू-रू-उ-सं → भे-उप-सा
निदान · पूर्वरूप · रूप · उपशय · सम्प्राप्ति → भेद · उपद्रव · साध्यासाध्यता
Add for the paired modern topic: aetiology · pathology · clinical features · key investigation · complications.''')}

### 4.5 Which chapters in the app cover what

The app now holds माधवनिदान chapters 2–12 with verse-by-verse Hindi अनुवाद: ज्वर (2), अतिसार (3), ग्रहणी (4), अर्श (5), अग्निमान्द्य–अजीर्ण–विसूचिका–अलसक–विलम्बिका (6), क्रिमि (7), पाण्डु–कामला–कुम्भकामला–हलीमक (8), रक्तपित्त (9), राजयक्ष्मा–क्षत–क्षीण (10), कास (11), हिक्का–श्वास (12). Open them from the Paper II node of the Year 2 curriculum. अर्श (ch. 5) is not a Paper II topic in the NCISM list; read it for पुरीषवह / मांसवह background. Topics with "—" in the table below have no chapter in the app yet.

### 4.6 Full topic list (NCISM 29–88)

{topic_table()}"""

INFOGRAPHIC = box("key", """text infographic (drawn version pending) — the body as eleven channels
प्राणवह ─ हिक्का · श्वास · कास · यक्ष्मा ─ (lung, TB)
अन्नवह ─ अग्निमान्द्य · छर्दि · अम्लपित्त · शूल · विसूचिका ─ (dyspepsia)
पुरीषवह ─ अतिसार · प्रवाहिका · ग्रहणी · क्रिमि ─ (IBS / IBD, worms)
रसवह ─ ज्वर · पाण्डु · हृद्रोग · शोथ · आमवात · श्लीपद ─ (fevers, CVD)
रक्तवह ─ रक्तपित्त · कामला · कुष्ठ · शीतपित्त · श्वित्र · विसर्प · वातरक्त ─ (blood, liver, skin)
मांस/मेदोवह ─ गलगण्ड · स्थौल्य · प्रमेह ─ (thyroid, obesity, diabetes)
अस्थि/मज्जावह ─ वातव्याधि · सन्धिगत वात · खालित्य ─ (neuro, spine, joints)
मूत्रवह ─ मूत्रकृच्छ्र · मूत्राघात ─ (UTI, CKD)
शुक्र/आर्तववह ─ क्लैब्य · वन्ध्यत्व · फिरङ्ग ─ (infertility, STDs)
मनोवह ─ उन्माद · अपस्मार · विषाद · मूर्च्छा ─ (psychiatry)
Colour key for the drawn version: वात blue, पित्त red, कफ green.""")

CLINICAL = """Paper II pairs each classical disease with a modern group, but the pairs are correlations, not identities:
- श्वास (तमक) ↔ bronchial asthma / COPD; कास ↔ acute and chronic cough; राजयक्ष्मा ↔ tuberculosis and other wasting states.
- पाण्डु ↔ anaemia (iron-deficiency fits मृद्भक्षणज best); कामला ↔ jaundice (hepatic / obstructive); रक्तपित्त ↔ bleeding disorders and haemorrhage from many sites.
- ग्रहणी ↔ malabsorption, IBS, IBD; अम्लपित्त ↔ GERD / dyspepsia; परिणाम शूल ↔ duodenal-ulcer pattern pain.
- प्रमेह ↔ diabetes mellitus and other polyuric states; आमवात ↔ rheumatoid arthritis; वातरक्त ↔ gout and small-joint inflammatory arthritis.
- Red flags that need modern referral the same day: haemoptysis or haematemesis, chest pain at rest, high fever with altered sensorium or bleeding (dengue), jaundice with confusion, sudden weakness of one side (stroke).
A correlation helps you talk to the lab and the referral team; it never replaces the classical सम्प्राप्ति in an Ayurveda answer."""

EXAM = {
    "weight": """Paper II = 100 marks (theory). Read as blocks in NCISM Table 2: topics 29–48 = 43 marks, 49–63 = 25, 64–88 = 32 (our reading — confirm with your college).
Long answers usually come from ज्वर, अतिसार, ग्रहणी, श्वास, राजयक्ष्मा, पाण्डु, कुष्ठ, प्रमेह, वातव्याधि, आमवात, उन्माद.""",
    "long": [
        "Describe the निदान, सम्प्राप्ति, भेद and साध्यासाध्यता of ज्वर, quoting मा. नि. २/२.",
        "Explain राजयक्ष्मा as a रसवह स्रोतोदुष्टि; add its त्रिरूप, षड्रूप and एकादशरूप and the modern correlation with tuberculosis.",
        "Classify the diseases of Paper II by स्रोतस् and give the type of स्रोतोदुष्टि in five of them.",
    ],
    "short": [
        "Samprapti of श्वास (मा. नि. १२/१७).",
        "Four types of जाठराग्नि and the diseases they cause.",
        "रक्तपित्त — routes and साध्यासाध्यता.",
        "पाण्डु and कामला — how one leads to the other.",
        "Differentiate परिणाम शूल and अन्नद्रव शूल.",
    ],
    "viva": [
        "Which स्रोतस् does ज्वर travel in? (रसवह — रसानुग)",
        "Name the five श्वास. (महा, ऊर्ध्व, छिन्न, तमक, क्षुद्र)",
        "What blocks the रसवह स्रोतस् in राजयक्ष्मा? (कफ-प्रधान दोष)",
        "Which agni causes कफज रोग? (मन्द)",
        "Which Paper II topic number is tuberculosis? (88)",
    ],
}

MISTAKES = [
    "Writing only the modern disease for a classical question (e.g. 'asthma' for तमक श्वास). Write the classical सम्प्राप्ति first, the correlation in a separate line.",
    "Treating the srotas map as a closed list. प्रमेह, उदर, कुष्ठ and वातव्याधि involve several channels; say which is primary and why.",
    "Calling रक्तपित्त a पित्त disease only. रक्त is the दूष्य and the bleeding route (ऊर्ध्व / अधो / उभय) decides prognosis: ऊर्ध्व साध्य, अधो याप्य, उभय असाध्य (मा. नि. ९).",
    "Quoting the ज्वर origin myth (दक्ष–रुद्र) as the सम्प्राप्ति. The सम्प्राप्ति verse is मा. नि. २/२ (आमाशय → रस).",
    "Mixing up कास (प्राण + उदान, cracked-bell sound) with श्वास (कफ blocks, वात spreads) and हिक्का (sound 'हिक्', वायु rising from यकृत्-प्लीहा-आन्त्र).",
]


def build():
    md = ["# Roga Nidan, Paper II: व्याधि विज्ञान (study of individual diseases) — overview by स्रोतस्", "",
          "**NCISM subject:** AyUG-RN — Roga Nidan evam Vikriti Vigyan · Second Professional BAMS",
          "**Syllabus:** Paper II — Vyadhi Vigyan, contemporary understanding and updates · NCISM topics 29–88 · terms 2–3", "",
          "> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from माधवनिदान (Sanskrit Wikisource, rev 75848, as held in this app) with the app's Hindi अनुवाद; the topic list, hours and marks come from the NCISM AyUG-RN curriculum (Table 2). The srotas mapping and everything else is AaptaKosha's own writing. For study only — not medical advice.", "",
          "## 1. At a glance", "", GLANCE, "",
          "## 2. Learning objectives", "", "\n".join(f"{i}. {o}" for i, o in enumerate(OBJECTIVES, 1)), "",
          "## 3. Sanskrit terms", "", "| Term | Meaning | Where it is used |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in TERMS]
    md += ["", "## 4. Core content", "", CORE, "",
           "## 5. Infographic", "", INFOGRAPHIC, "",
           "## 6. Modern correlation", "", box("clin", CLINICAL), "",
           "## 7. Exam section", "", box("exam", EXAM["weight"]), "",
           "**Long answer**", "", "\n".join(f"- {x}" for x in EXAM["long"]), "",
           "**Short notes**", "", "\n".join(f"- {x}" for x in EXAM["short"]), "",
           "**Viva**", "", "\n".join(f"- {x}" for x in EXAM["viva"]), "",
           "**MCQs (with answers)**", "", mcqs(MCQ), "",
           "## 8. Common mistakes", "", "\n\n".join(box("mis", m) for m in MISTAKES), ""]
    return "\n".join(md)


def main():
    title = "Roga Nidan — Paper II: व्याधि विज्ञान overview by स्रोतस् (NCISM topics 29–88)"
    doc = {"schema_version": 1, "content_id": CID, "kind": "study_note", "subject_id": "AyUG-RN",
           "title": title, "body_md": build(), "related": {"samhita": "madhava.nidana.02"}}
    path = f"notes/{CID}.json"
    with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    for ch in CHAPTERS:
        assert ch in by_id, ch
    if CID in by_id:
        by_id[CID]["title"] = title
    else:
        entries.append({"content_id": CID, "kind": "study_note", "path": path, "title": title,
                        "subject_ids": ["AyUG-RN"], "order": max(e.get("order", 0) for e in entries) + 1})
    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y2.json")
    cur = json.load(open(cur_p, encoding="utf8"))
    found = False
    for s in cur["subjects"]:
        if s["subject_id"] != "AyUG-RN":
            continue
        for nd in s["nodes"]:
            if nd["node_id"] == NODE:
                ids = nd.get("content_ids", [])
                nd["content_ids"] = ids + [x for x in [CID] + CHAPTERS if x not in ids]
                found = True
    assert found
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("wrote", CID)


main()
