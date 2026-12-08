#!/usr/bin/env python3
"""AyUG-AT (Agada Tantra evam Vidhi Vaidyaka) study notes 13-30 + MCQ sets 3-4.

Covers the y2 curriculum units that had no content after the first AT batch:
y2-at1-5..8, 11..20 (visha upadrava, asphyxia, skin, agada yoga, substance abuse,
cancer, forensic medicine / medical jurisprudence, ethics, legal procedures, injury,
pregnancy/abortion, thanatology, environmental toxicology, identity, forensic
psychiatry / FSL, laws and acts, plant poisons, sexual offences).

Follows docs/CONTENT_RULES.md. Shloka lines are asserted verbatim (spacing aside)
against saved witnesses:
  * चरक चिकित्सा २३ — sources/charaka.chikitsa.23.carakasamhitaonline.json
  * चरक चिकित्सा २४ (मदात्यय) — sources/charaka.chikitsa.24.carakasamhitaonline.json (fetched 8 Dec 2026)
  * सुश्रुत कल्प — sources/sushruta.kalpa.sa-wikisource.json (Wikisource numbering)
  * चरक सूत्र १, ४, ९ — samhita files in this repo.

Indian law: the Bharatiya Nyaya Sanhita (BNS), Bharatiya Nagarik Suraksha Sanhita (BNSS)
and Bharatiya Sakshya Adhiniyam (BSA), 2023 replaced the IPC, CrPC and Indian Evidence
Act from 1 July 2024. Section numbers are given new-first with the old one in brackets
only where the mapping is well established; anything less certain is marked
"(verify)" in the note and listed in content-review.md.

AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-at-notes-2.py
"""
import json, os, random, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
SAM = os.path.join(DATA, "samhita", "charaka")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:\-–0-9०-९!]", "", t)


def _verses(name):
    return " ".join(v["sanskrit"] for v in json.load(open(os.path.join(SAM, name), encoding="utf8"))["verses"])


_W = {
    "ci23": " ".join(json.load(open(os.path.join(SRC, "charaka.chikitsa.23.carakasamhitaonline.json"), encoding="utf8"))["lines"]),
    "ci24": " ".join(json.load(open(os.path.join(SRC, "charaka.chikitsa.24.carakasamhitaonline.json"), encoding="utf8"))["lines"]),
    "suka": json.load(open(os.path.join(SRC, "sushruta.kalpa.sa-wikisource.json"), encoding="utf8"))["text"],
    "ca1": _verses("charaka.sutra.01.json"),
    "ca4": _verses("charaka.sutra.04.json"),
    "ca9": _verses("charaka.sutra.09.json"),
}
_W = {k: _norm(v) for k, v in _W.items()}
REFP = {"ci23": "च. चि. २३", "ci24": "च. चि. २४", "suka": "सु. क.", "ca1": "च. सू. १", "ca4": "च. सू. ४", "ca9": "च. सू. ९"}


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    head = f"{REFP[src]}{' ' if src == 'suka' else '/'}{ref}".translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**", "law": "🔑 **KEY — LAW (India, current)**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-AT — Agada Tantra evam Vidhi Vaidyaka · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता (carakasamhitaonline.com; this app) and सुश्रुत संहिता (Sanskrit Wikisource numbering); the Hindi अनुवाद and everything else is AaptaKosha's own writing. Legal sections follow BNS / BNSS / BSA 2023 (in force from 1 July 2024), old IPC / CrPC / IEA numbers in brackets; numbers marked *(verify)* await expert review. For academic study only — not legal or medical advice."""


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


def infog(*lines):
    return "\n".join(["> 🔑 **KEY** — text infographic (drawn version pending)", ">"] + [f"> {l}" for l in lines])


NOTES = []

# ------------------------------------------------------------ 13 visha upadrava
NOTES.append(dict(
    n=13, slug="visha-upadrava-drug-occupational-toxicity",
    title="विष उपद्रव और विषजन्य रोग (complications of poisoning; drug-induced, occupational, allergic and endocrine-disrupter disease)",
    unit="Paper I · Unit 5 — Visha Upadrava and diseases caused due to exposure to Visha/poisons · term 1",
    glance="""
उपद्रव (complication) is a later disorder that rides on the main disease; after poisoning it is what remains when the acute वेग has passed.
सुश्रुत lists the उपद्रव of दूषी विष and tells the physician to treat each with विषघ्न (anti-poison) drugs, case by case.
चरक warns that even a patient freed of poison (विषमुक्त) must avoid विरुद्ध food, anger, fasting, fear, exertion, sex and above all day-sleep.
The modern syllabus widens the idea: drug-induced toxicity, occupational hazards, allergy and endocrine disrupters are today's long-tail poisons.
The common thread is low-dose, repeated or residual exposure — the classical दूषी विष model.""",
    objectives=[
        "Define विष उपद्रव and list सुश्रुत's उपद्रव of दूषी विष with their line of treatment.",
        "State the पथ्य-अपथ्य after recovery from poisoning (च. चि. २३).",
        "Describe drug-induced toxicity with common examples and the role of pharmacovigilance.",
        "Classify occupational hazards and name the major occupational poisonings.",
        "Explain allergic reactions (types I–IV) and endocrine disrupters with examples.",
    ],
    terms=[
        ("उपद्रव", "complication arising on the main disease", "सु. क. २/५३–५४"),
        ("दूषी विष", "residual, weakened poison that stays in the body", "सु. क. २/२५ ff."),
        ("विषमुक्त", "a person freed from the acute poison", "च. चि. २३/२२८"),
        ("विषघ्न", "anti-poison (drug or group)", "सु. क. २/५४; च. सू. ४"),
        ("याप्य", "controllable but not curable", "सु. क. २/५५"),
        ("असात्म्य", "incompatibility — the classical frame for allergy", "textbook usage"),
    ],
    core=f"""
### 4.1 उपद्रव of दूषी विष (सुश्रुत)

{shloka("suka", "२/५३–५४", ["ज्वरे दाहे च हिक्कायामानाहे शुक्रसंक्षये", "शोफेऽतिसारे मूर्च्छायां हृद्रोगे जठरेऽपि च", "उन्मादे वेपथौ चैव ये चान्ये स्युरुपद्रवाः", "यथास्वं तेषु कुर्वीत विषघ्नैरौषधैः क्रियाम्"], "ज्वर, दाह, हिक्का, आनाह, शुक्र-क्षय, शोफ, अतिसार, मूर्च्छा, हृद्रोग, जठर [उदर रोग], उन्माद, वेपथु [कम्पन] तथा अन्य जो उपद्रव हों — उनमें यथायोग्य विषघ्न औषधों से चिकित्सा करे।")}

{shloka("suka", "२/५५", ["साध्यमात्मवतः सद्यो याप्यं संवत्सरोत्थितम्", "दूषीविषमसाध्यं तु क्षीणस्याहितसेविनः"], "संयमी [आत्मवान्] व्यक्ति का नया दूषी विष साध्य है, एक वर्ष पुराना याप्य है, और क्षीण तथा अहित-सेवी व्यक्ति का दूषी विष असाध्य है।")}

{box("key", "Prognosis of residual poisoning depends on **three things**: how recent (सद्यः → साध्य, one year → याप्य), the patient's discipline (आत्मवान्), and strength (क्षीण + अहितसेवी → असाध्य).")}

### 4.2 After the poison has gone — चरक's अपथ्य

{shloka("ci23", "२२८", ["विरुद्धाध्यशनक्रोधक्षुद्भयायासमैथुनम्", "वर्जयेद्विषमुक्तोऽपि दिवास्वप्नं विशेषतः"], "विष से मुक्त होने पर भी विरुद्ध भोजन, अध्यशन [पहले का पचे बिना फिर खाना], क्रोध, भूख [सहना], भय, परिश्रम और मैथुन का त्याग करे; विशेष रूप से दिन में सोना छोड़े।")}

### 4.3 The modern extension (NCISM 5.2–5.5)

| Group | Meaning | Examples to remember |
|---|---|---|
| **Drug-induced toxicity** | harm from a medicine at normal or excess dose | paracetamol → liver; aminoglycosides → ear and kidney; NSAIDs → stomach and kidney; heavy-metal-containing preparations used without शोधन / proper dose |
| **Occupational hazards** | disease from exposure at work | lead (battery, paint), mercury (thermometers, dental amalgam, gold extraction), silica (silicosis — stone cutting), asbestos, coal dust, benzene, organophosphates (farm workers), noise |
| **Allergic manifestations** | immune over-reaction (Gell & Coombs I–IV) | I anaphylaxis, urticaria; II drug-induced haemolysis; III serum sickness; IV contact dermatitis |
| **Endocrine disrupters** | chemicals that mimic or block hormones | bisphenol-A (plastics), phthalates, DDT and other organochlorines, dioxins, some parabens |

{box("mem", "Drug **D**amage · **O**ccupation · **A**llergy · **E**ndocrine — “DOAE” = the four modern दूषी विष of the syllabus.")}
""",
    infographic=infog(
        "Acute विष → वेग treated → **विषमुक्त**",
        "    ↓ residue (दूषी विष) / repeated low dose",
        "**उपद्रव**: ज्वर · दाह · हिक्का · शोफ · अतिसार · हृद्रोग · उन्माद …",
        "Modern: drug toxicity · occupational · allergy · endocrine disrupters",
        "Line of treatment → विषघ्न औषध यथास्वम् + अपथ्य वर्जन (esp. दिवास्वप्न)"),
    clinical="""
**Drug-induced toxicity:** dose-related (type A) and idiosyncratic (type B) reactions; treat by stopping the drug, giving the antidote if one exists (N-acetylcysteine for paracetamol) and reporting the event (pharmacovigilance — see Dravyaguna note on ADR).
**Occupational disease:** prevention is by substitution, engineering control, personal protective equipment and periodic medical examination; many are notifiable under factory and labour law (now the Occupational Safety, Health and Working Conditions Code, 2020 — see Note 28).
**Allergy:** anaphylaxis is treated with intramuscular adrenaline first; antihistamines and steroids are second-line.
**Endocrine disrupters** act at very low doses and over long periods — the closest modern analogue of दूषी विष, which also 'hides' in the body and flares with अपथ्य.""",
    exam=dict(
        weight="Unit 5 is part of the 43-mark term-1 block. Expect a 5-mark short note on दूषी विष उपद्रव or on occupational poisoning; endocrine disrupters appear as MCQ.",
        long=["Describe the उपद्रव of विष as per सुश्रुत and discuss drug-induced toxicity and occupational hazards with examples."],
        short=["उपद्रव of दूषी विष", "Occupational hazards — classification and prevention", "Endocrine disrupters", "Types of hypersensitivity reaction"],
        viva=["What should a विषमुक्त person avoid most?", "When is दूषी विष याप्य?", "Name two endocrine disrupters.", "First drug in anaphylaxis?"],
    ),
    mistakes=[
        "Calling every complication 'वेग'. वेग are stages of the acute poisoning; उपद्रव come after or alongside, often from residual poison.",
        "Listing silicosis or asbestosis as 'poisoning' without saying they are dust (pneumoconiosis) diseases — examiners want the mechanism named.",
    ],
    q=[
        ("विष से मुक्त व्यक्ति को विशेष रूप से क्या त्यागना चाहिए?", ["दिवास्वप्न", "स्नान", "घृत सेवन", "जल पान"], 0, "वर्जयेद्विषमुक्तोऽपि दिवास्वप्नं विशेषतः — च. चि. २३/२२८"),
        ("सुश्रुत के अनुसार एक वर्ष पुराना दूषी विष", ["याप्य", "साध्य", "असाध्य", "सुखसाध्य"], 0, "याप्यं संवत्सरोत्थितम् — सु. क. २/५५"),
        ("Bisphenol-A किस वर्ग में आता है?", ["Endocrine disrupter", "Corrosive", "Asphyxiant", "Cardiac poison"], 0, "प्लास्टिक से निकलने वाला हार्मोन-जैसा रसायन"),
    ],
))

# ------------------------------------------------------------ 14 asphyxial deaths
NOTES.append(dict(
    n=14, slug="asphyxial-deaths",
    title="श्वासावरोधज मृत्यु — Asphyxial deaths (hanging, strangulation, suffocation, drowning)",
    unit="Paper I · Unit 6 — Asphyxial deaths (NCISM topic 20) · term 2",
    glance="""
Asphyxia is death or injury from failure of oxygen to reach or be used by the tissues; in forensic practice it means mechanical obstruction of breathing.
Hanging (suspension by a ligature, the body's weight tightening it) is usually suicidal; strangulation (ligature or hand tightened by another force) is usually homicidal.
The ligature mark tells them apart: oblique, non-continuous and high in hanging; horizontal, continuous and low in strangulation.
Suffocation covers smothering, choking, gagging, overlaying and traumatic asphyxia.
Drowning is diagnosed by fine persistent froth, water in the stomach and airways, and a positive diatom test — not by bloating alone.""",
    objectives=[
        "Define asphyxia and list the general post-mortem signs and their limitations.",
        "Classify hanging and describe its post-mortem findings.",
        "Differentiate hanging from ligature strangulation (table).",
        "Describe throttling, smothering, choking, gagging and traumatic asphyxia.",
        "Describe types, mechanism and post-mortem diagnosis of drowning, including the diatom test.",
    ],
    terms=[
        ("प्राण", "life-breath; its obstruction is the classical idea of asphyxia", "general"),
        ("श्वासावरोध", "obstruction of breathing (asphyxia)", "textbook Hindi term"),
        ("उद्बन्धन", "hanging", "textbook Hindi term"),
        ("कण्ठनिपीडन", "strangulation / throttling", "textbook Hindi term"),
        ("जलमज्जन", "drowning", "textbook Hindi term"),
    ],
    core=f"""
### 4.1 General signs of asphyxia — and why they mislead

Congestion and cyanosis of the face, petechial haemorrhages (Tardieu spots) on the conjunctivae and serous surfaces, dark fluid blood and right-heart engorgement. **None is specific**: they occur in many deaths. The diagnosis rests on local findings (ligature mark, neck injuries, froth, diatoms) plus the scene.

### 4.2 Hanging

- **Types:** complete (body fully suspended) or partial (feet or knees touch the ground); typical (knot at the nape) or atypical (knot elsewhere).
- **Cause of death:** venous and arterial compression of the neck, vagal inhibition, airway occlusion; fracture-dislocation of the upper cervical spine only in judicial drop hanging.
- **Ligature mark:** above the thyroid cartilage, **oblique**, rising towards the knot, **non-continuous** (gap at the knot), parchment-like and pale-yellow-brown base.
- **Other findings:** saliva dribbling from the angle of the mouth on the side opposite the knot (a sign of ante-mortem hanging), post-mortem lividity in hands, feet and lower limbs (glove-and-stocking) if the body hung for some time.

### 4.3 Hanging vs ligature strangulation

| Feature | Hanging | Ligature strangulation |
|---|---|---|
| Usual manner | suicide | homicide |
| Mark position | above thyroid cartilage | at or below thyroid cartilage |
| Direction | oblique | horizontal |
| Continuity | interrupted at the knot | continuous all round |
| Face | usually pale | congested, cyanosed, petechiae marked |
| Neck injury | little deep bruising | bruising of neck muscles, fracture of thyroid cartilage more common |
| Saliva dribbling | present (ante-mortem) | absent |
| Signs of struggle | usually absent | often present |

### 4.4 Other asphyxial deaths

- **Throttling (manual strangulation):** always homicidal; crescentic fingernail marks and bruises on the neck, fracture of the hyoid greater horns or thyroid cartilage.
- **Smothering:** closure of nose and mouth (pillow, hand); in infants and the weak; look for bruises on the inner lips and gums.
- **Choking:** obstruction inside the airway (food bolus — "café coronary", foreign body).
- **Gagging:** cloth stuffed into the mouth.
- **Traumatic asphyxia:** chest compressed (crowd crush, fallen wall) → intense congestion of head and neck, subconjunctival haemorrhage.
- **Overlaying:** an infant smothered by an adult sleeping on it.

### 4.5 Drowning

- **Types:** typical (wet) drowning; atypical — dry drowning (laryngeal spasm, little water inhaled), immersion syndrome (vagal cardiac arrest on sudden cold-water entry), secondary drowning (death hours later from lung injury).
- **Fresh vs salt water:** fresh water is absorbed into blood → haemodilution, haemolysis, hyperkalaemia, ventricular fibrillation; salt water draws fluid into the lungs → pulmonary oedema.
- **Signs:** fine, white, persistent **froth** at mouth and nostrils; washer-woman skin of hands and feet (from immersion, not proof of drowning); objects tightly grasped (cadaveric spasm); water and weeds in the stomach and airways; emphysema aquosum (ballooned lungs).
- **Diatom test:** diatoms from the water reach distant organs (bone marrow of long bones, kidney, brain) only if the heart was beating — a positive test supports ante-mortem drowning; compare with a water sample from the site.
""",
    infographic=infog(
        "ASPHYXIA → mechanical (neck compression · airway block · chest compression) · drowning",
        "Hanging: ↗ oblique · high · gap at knot · saliva dribble",
        "Strangulation: → horizontal · low · continuous · congested face",
        "Throttling: nail marks + hyoid fracture → homicide",
        "Drowning: froth · water in stomach · **diatoms in marrow** = ante-mortem"),
    clinical="""
**Medico-legal points:** a death by hanging or drowning is an unnatural death — the police hold an inquest (BNSS s. 194, formerly CrPC s. 174) and the body goes for post-mortem. Death of a woman within seven years of marriage by any of these means triggers the magistrate's inquiry and dowry-death questions (BNS s. 80, formerly IPC s. 304B).
**Hyoid fracture** is less common in the young (flexible, unfused cartilage) — absence does not rule out throttling.
**First aid:** cut down and support a hanging victim, loosen the ligature, start CPR; for drowning, airway and breathing first — no abdominal thrusts to 'drain water'.""",
    exam=dict(
        weight="Asphyxial deaths carry about 4 lecture hours; the hanging vs strangulation table is a near-certain 5-mark short note; the diatom test is a common viva and MCQ.",
        long=["Define asphyxia. Describe hanging and differentiate it from strangulation.", "Describe the types, mechanism and post-mortem findings of drowning."],
        short=["Hanging vs strangulation", "Throttling", "Diatom test", "Traumatic asphyxia", "Café coronary"],
        viva=["Most reliable sign of ante-mortem hanging?", "Where is the ligature mark in hanging?", "Which tissue is sampled for diatoms?", "What is dry drowning?"],
    ),
    mistakes=[
        "Taking washer-woman hands as proof of drowning — they appear in any body kept in water, alive or dead.",
        "Saying a fractured hyoid proves hanging. It is more typical of throttling; in hanging it is uncommon.",
    ],
    q=[
        ("Hanging में ligature mark की दिशा सामान्यतः", ["Oblique (तिरछी)", "Horizontal", "Vertical", "Circular low"], 0, "ऊपर की ओर गाँठ की तरफ़ उठती, non-continuous"),
        ("Throttling में प्रायः टूटने वाली अस्थि", ["Hyoid (greater horn)", "Clavicle", "Mandible", "Atlas"], 0, "Manual strangulation — hyoid / thyroid cartilage"),
        ("Diatom test किस बात का प्रमाण देता है?", ["Ante-mortem drowning", "Post-mortem interval", "Hanging", "Poisoning"], 0, "Diatom दूरस्थ अंगों (marrow) तक तभी पहुँचते हैं जब हृदय चल रहा हो"),
    ],
))

# ------------------------------------------------------------ 15 dermatological
NOTES.append(dict(
    n=15, slug="visha-dermatological-manifestations",
    title="विष के त्वक् लक्षण — Dermatological manifestations of poisons (अभ्यङ्ग, लेप, वस्त्र, पादुका, आभरण विष)",
    unit="Paper I · Unit 7 — Dermatological manifestations of visha/poisons · term 2",
    glance="""
Both चरक and सुश्रुत list everyday objects that can carry poison to the skin: oils for अभ्यङ्ग (massage), उत्सादन (rubbing powders), lepa (pastes), clothes, garlands, shoes, ornaments, beds and seats.
चरक: poisoned bath, massage, clothes, ornaments and cosmetics cause कण्डू (itch), कोठ (wheals), पिडका (papules), शोथ (swelling), burning and pricking — a perfect description of contact dermatitis.
Treatment begins where the poison sits: for skin, प्रदेह (thick paste) and सेक (pouring) after removal of the source.
Modern equivalents are cosmetics, hair dyes (paraphenylenediamine), nickel jewellery, rubber footwear, occupational chemicals, plants and bites and stings.
Residual poisons (दूषी विष, गर विष) also show in the skin — the classical link between poison and कुष्ठ-like disease.""",
    objectives=[
        "List the classical carriers of poison to the skin (च. चि. २३; सु. क. १).",
        "Describe the lakshana of poisoned अभ्यङ्ग, वस्त्र, पादुका and आभरण and their management.",
        "Explain irritant and allergic contact dermatitis and patch testing.",
        "Name common cosmetic, occupational and plant allergens.",
        "Describe skin signs of दूषी विष / गर विष and of bites and stings.",
    ],
    terms=[
        ("अभ्यङ्ग", "oil massage", "च. चि. २३/११८; सु. क. १/२५"),
        ("उत्सादन", "rubbing the body with powders or pastes", "च. चि. २३/११८"),
        ("अनुलेपन", "cosmetic paste applied after bath", "सु. क. १/२५"),
        ("आभरण / अलङ्कार", "ornaments", "सु. क. १/२६; च. चि. २३/११८"),
        ("पादुका", "footwear", "सु. क. १/२६; च. चि. २३/११९"),
        ("कोठ", "wheals (urticaria-like rash)", "च. चि. २३/११८"),
        ("पिडका", "papules / pustules", "च. चि. २३/११८"),
        ("प्रदेह", "thick cooling paste", "च. चि. २३/१२२"),
    ],
    core=f"""
### 4.1 Where poison can hide (सुश्रुत)

{shloka("suka", "१/२५–२६", ["अन्ने पाने दन्तकाष्ठे तथाऽभ्यङ्गेऽवलेखने", "उत्सादने कषाये च परिषेकेऽनुलेपने", "स्रक्षु वस्त्रेषु शय्यासु कवचाभरणेषु च", "पादुकापादपीठेषु पृष्ठेषु गजवाजिनाम्"], "अन्न, पान, दातुन, अभ्यङ्ग, अवलेखन [कंघी], उत्सादन, कषाय, परिषेक और अनुलेपन में; मालाओं, वस्त्रों, शय्याओं, कवच और आभूषणों में; पादुका, पाद-पीठ और हाथी-घोड़ों की पीठ [पर बिछे आसनों] में [विष मिलाया जा सकता है]।")}

### 4.2 Skin signs (चरक)

{shloka("ci23", "११७–११९", ["खाद्यैरादौ कोष्ठः स्पृश्यैस्त्वग्दूष्यते दुष्टैः", "स्नानाभ्यङ्गोत्सादनवस्त्रालङ्कारवर्णकैर्दुष्टैः", "कण्ड्वर्तिकोठपिडकारोमोद्गमचिमिचिमा शोथाः", "एते करचरणदाहतोदक्लमाविपाकाश्च", "भूपादुकाश्वगजवर्मकेतुशयनासनैर्दुष्टैः"], "विषयुक्त खाद्यों से पहले कोष्ठ, और विषयुक्त स्पर्श्य वस्तुओं से त्वचा दूषित होती है। दूषित स्नान, अभ्यङ्ग, उत्सादन, वस्त्र, अलङ्कार और वर्णक [रंग/प्रसाधन] से — खुजली, पीड़ा, कोठ, पिडका, रोमाञ्च, चिमचिमाहट और शोथ होते हैं; ये ही [लक्षण], हाथ-पैरों में दाह, तोद [चुभन], क्लम और पकाव भी — दूषित भूमि, पादुका, घोड़े-हाथी, कवच, ध्वज, शय्या और आसन से होते हैं।")}

{shloka("ci23", "१२२", ["आदावामाशयगे वमनं त्वक्स्थे प्रदेहसेकादि"], "आमाशय में [विष] हो तो पहले वमन; त्वचा में हो तो प्रदेह, सेक आदि।", part=True)}

{box("key", "Skin poisoning = **remove the carrier → wash → प्रदेह / सेक (local) → internal विषघ्न if spreading**. Same order as modern contact dermatitis care: avoid the allergen, wash, topical steroid, systemic drug only if extensive.")}

### 4.3 Modern classification (NCISM 7.1–7.5)

| Type | Mechanism | Examples |
|---|---|---|
| Irritant contact dermatitis | direct chemical damage, no sensitisation | detergents, acids, alkalis, cement (wet work), सेहुण्ड/अर्क latex |
| Allergic contact dermatitis | type IV (delayed) hypersensitivity | nickel (imitation jewellery, buckles), paraphenylenediamine (hair dye, black henna), fragrance, rubber accelerators (footwear), parthenium weed |
| Cosmetic reactions | irritant or allergic | hair dye, kumkum (azo dyes), skin-lightening creams (mercury, steroids) |
| Occupational | contact at work | chromate in cement, epoxy resins, pesticides |
| From residual poison | दूषी / गर विष | chronic arsenic → raindrop pigmentation, palmo-plantar keratosis |
| Bites and stings | venom, local toxins, allergy | bee/wasp sting (urticaria, anaphylaxis), spider (necrotic ulcer), blister beetle (vesicles), caterpillar hairs |

**Patch test:** suspected allergens applied under occlusion on the back for 48 hours, read at 48 and 72–96 hours — the standard test for type IV allergy.
""",
    infographic=infog(
        "Carrier (अभ्यङ्ग · लेप · वस्त्र · पादुका · आभरण · शय्या)",
        "  → त्वक् दुष्टि: कण्डू · कोठ · पिडका · शोथ · दाह · तोद",
        "  → remove + wash → प्रदेह / सेक → विषघ्न अगद",
        "Modern: irritant | allergic (type IV, patch test) | cosmetic | occupational | arsenic | bites"),
    clinical="""
**Contact dermatitis care:** identify and avoid the cause; cool compresses for oozing lesions; topical corticosteroid; oral antihistamine for itch; short oral steroid only for widespread disease.
**Black henna / PPD** reactions can scar and can cause lifelong sensitisation to hair dyes.
**Mercury in skin-lightening creams** causes nephrotic syndrome and neuropathy — ask about creams in unexplained kidney disease.
**Arsenic in groundwater** (Ganga plain including Bihar and West Bengal) shows first in the skin: spotty pigmentation and keratosis of palms and soles.""",
    exam=dict(
        weight="Unit 7 carries about 6 lecture hours with practical hours in term 2. Short notes on वस्त्र/अभ्यङ्ग विष and contact dermatitis are common; arsenical skin signs appear as MCQ.",
        long=["Describe the dermatological manifestations of poisons as per classics and modern toxicology, with their management."],
        short=["अभ्यङ्ग / वस्त्र / पादुका विष", "Contact dermatitis — irritant vs allergic", "Patch test", "Skin signs of chronic arsenic poisoning"],
        viva=["Which test confirms allergic contact dermatitis?", "Commonest metal allergen?", "What does चरक advise when poison is in the skin?", "What is PPD?"],
    ),
    mistakes=[
        "Calling all contact dermatitis 'allergic'. Most occupational cases are irritant and need no prior sensitisation.",
        "Quoting वमन as the first step for skin poisoning. चरक: वमन is for poison in the आमाशय; for skin it is प्रदेह and सेक.",
    ],
    q=[
        ("चरक के अनुसार त्वचा-स्थित विष में प्रथम उपचार", ["प्रदेह, सेक आदि", "वमन", "विरेचन", "नस्य"], 0, "त्वक्स्थे प्रदेहसेकादि — च. चि. २३/१२२"),
        ("Allergic contact dermatitis किस प्रकार की hypersensitivity है?", ["Type IV", "Type I", "Type II", "Type III"], 0, "Delayed, T-cell mediated"),
        ("आभूषणों से होने वाली सबसे सामान्य धातु-एलर्जी", ["Nickel", "Gold", "Silver", "Copper"], 0, "Imitation jewellery, buckles"),
    ],
))

# ------------------------------------------------------------ 16 agada yoga
NOTES.append(dict(
    n=16, slug="agada-yoga-therapeutic-utility",
    title="अगद योगों का चिकित्सीय उपयोग (therapeutic utility of agada formulations)",
    unit="Paper I · Unit 8 — Therapeutic utility of Agada yoga · term 2",
    glance="""
अगद (antidote formulations) are compound recipes that neutralise poison; many are also used today for skin disease, allergy and chronic inflammatory states.
The syllabus names seven: दूषीविषारि अगद, बिल्वादि अगद, दशाङ्ग अगद, मूर्वादि अगद, पञ्चशिरीष अगद, चरक's विषघ्न महाकषाय and सुश्रुत's एकसर गण.
दूषीविषारि (सुश्रुत) is given after शोधन for residual poison; पञ्चशिरीष (चरक) uses all five parts of शिरीष, the classical prince of anti-poison plants.
विषघ्न महाकषाय gives ten single drugs (हरिद्रा, मञ्जिष्ठा, … शिरीष, सिन्धुवार); the एकसर गण of सुश्रुत lists drugs that can be used one, two or three at a time.
Using them well means matching the अगद to the poison's seat, वेग and दोष — not using one recipe for everything.""",
    objectives=[
        "Name the agada yogas in the NCISM list with their source and main indication.",
        "Quote the composition of दूषीविषारि अगद and पञ्चशिरीष अगद from the text.",
        "List the ten drugs of विषघ्न महाकषाय (च. सू. ४).",
        "Explain the एकसर गण of सुश्रुत and its use.",
        "Discuss contemporary uses of agada yogas (allergy, skin, chronic toxicity) and their research status.",
    ],
    terms=[
        ("अगद", "anti-poison formulation", "च. चि. २३; सु. क."),
        ("दूषीविषारि", "'enemy of दूषी विष'", "सु. क. २/५२"),
        ("पञ्चशिरीष", "five parts of शिरीष (Albizia lebbeck)", "च. चि. २३/२१८"),
        ("विषघ्न", "anti-poison (one of the 50 महाकषाय)", "च. सू. ४"),
        ("एकसर गण", "group usable singly or in twos and threes", "सु. क. ५/८६"),
        ("महाकषाय", "Charaka's 50 groups of ten drugs", "च. सू. ४"),
    ],
    core=f"""
### 4.1 दूषीविषारि अगद (सुश्रुत)

{shloka("suka", "२/५०–५२", ["दूषीविषार्तं सुस्विन्नमूर्ध्वं चाधश्च शोधितम्", "पाययेतागदं नित्यमिमं दूषीविषापहम्", "पिप्पल्यो ध्यामकं मांसी शावरः परिपेलवम्", "सुवर्चिका ससूक्ष्मैला तोयं कनकगैरिकम्", "क्षौद्रयुक्तोऽगदो ह्येष दूषीविषमपोहति", "नाम्ना दूषीविषारिस्तु न चान्यत्रापि वार्यते"], "दूषी विष से पीड़ित को भली-भाँति स्वेदन करा, ऊर्ध्व और अधः [वमन-विरेचन से] शोधन कर, यह दूषी-विष-नाशक अगद नित्य पिलाए — पिप्पली, ध्यामक, मांसी [जटामांसी], शावर [लोध्र], परिपेलव, सुवर्चिका, सूक्ष्म एला, तोय [सुगन्धबाला], कनक-गैरिक; मधु के साथ यह अगद दूषी विष को दूर करता है। इसका नाम दूषीविषारि है और अन्यत्र [अन्य विषों में] भी इसका निषेध नहीं है।")}

{box("key", "Order matters: **स्वेदन → वमन + विरेचन → then दूषीविषारि अगद daily, with honey**. Today it is used in chronic allergic skin disease and in suspected cumulative toxicity (research level).")}

### 4.2 पञ्चशिरीष अगद (चरक)

{shloka("ci23", "२१८", ["शिरीषफलमूलत्वक्पुष्पपत्रैः समैर्धृतैः", "श्रेष्ठः पञ्चशिरीषोऽयं विषाणां प्रवरो वधे"], "शिरीष के फल, मूल, त्वक्, पुष्प और पत्र — समान भाग में लेकर बना यह पञ्चशिरीष [अगद] विषों के नाश में श्रेष्ठ और प्रधान है।")}

### 4.3 विषघ्न महाकषाय (चरक)

{shloka("ca4", "१६", ["हरिद्रामञ्जिष्ठासुवहासूक्ष्मैलापालिन्दीचन्दनकतकशिरीषसिन्धुवारश्लेष्मातका इति दशेमानि विषघ्नानि"], "हरिद्रा, मञ्जिष्ठा, सुवहा, सूक्ष्म एला, पालिन्दी, चन्दन, कतक, शिरीष, सिन्धुवार और श्लेष्मातक — ये दस विषघ्न हैं।", part=True)}

{box("mem", "**हरि-मञ्जु-सुवहा-एला, पालिन्दी-चन्दन-कतक-शिरीष, सिन्धु-श्लेष्मा** — ten विषघ्न; शिरीष is in both the महाकषाय and the पञ्चशिरीष अगद.")}

### 4.4 एकसर गण (सुश्रुत)

{shloka("suka", "५/८४–८६", ["सोमराजीफलं पुष्पं कटभी सिन्धुवारकः", "चोरको वरुणः कुष्ठं सर्पगन्धा ससप्तला", "पुनर्नवा शिरीषस्य पुष्पमारग्वधार्कजम्", "श्यामाऽम्बष्ठा विडङ्गानि तथाऽम्राश्मन्तकानि च", "भूमी कुरबकश्चैव गण एकसरः स्मृतः", "एकशो द्वित्रिशोवाऽपि प्रयोक्तव्यो विषापहः"], "सोमराजी [बाकुची] का फल और पुष्प, कटभी, सिन्धुवार, चोरक, वरुण, कुष्ठ, सर्पगन्धा, सप्तला, पुनर्नवा, शिरीष का पुष्प, आरग्वध और अर्क [के पुष्प], श्यामा, अम्बष्ठा, विडङ्ग, आम्र, अश्मन्तक, भूमी [?] और कुरबक — यह एकसर गण कहलाता है; इसे अकेले, दो-दो या तीन-तीन [द्रव्यों] में विषनाशक के रूप में प्रयोग करना चाहिए।")}

### 4.5 The other three (outline — composition to be read from the source text)

| Agada | Source (standard attribution) | Main use taught |
|---|---|---|
| बिल्वादि अगद | अष्टाङ्गहृदय उत्तर ३६ (सर्पविष) | snakebite, also अजीर्ण, विसूचिका, गर विष; as गुटिका in fever and gastrointestinal upset |
| दशाङ्ग अगद | अष्टाङ्गहृदय उत्तर ३७ (कीट विष) | insect and spider bites; a ten-drug recipe |
| मूर्वादि अगद | classical anti-poison recipe named in the syllabus | taught for poisoning with local pain and swelling |

{box("mis", "These three are not quoted here because the witnesses saved for this app do not contain them; learn their exact drugs from your textbook (अ. हृ. उ. ३६–३७). Listed for expert review.")}
""",
    infographic=infog(
        "दूषी विष → स्वेद → वमन/विरेचन → **दूषीविषारि** + मधु",
        "Any विष → **पञ्चशिरीष** (फल·मूल·त्वक्·पुष्प·पत्र)",
        "Single drugs → **विषघ्न महाकषाय** (10) · **एकसर गण** (1–3 at a time)",
        "Snake → बिल्वादि · Insect → दशाङ्ग"),
    clinical="""
**Where agada yogas meet modern practice:** (1) adjuncts in chronic urticaria, eczema and allergic rhinitis (शिरीष is a classical anti-allergic; *Albizia lebbeck* shows mast-cell-stabilising activity in experimental studies); (2) after recovery from acute poisoning, for residual symptoms; (3) in suspected cumulative exposure (heavy metals, pesticides) — evidence is preliminary.
**Never a substitute** for antivenom, atropine-oxime or other specific antidotes in acute poisoning. A patient with snakebite goes to hospital first.""",
    exam=dict(
        weight="Unit 8 is mostly MCQ and short-note material (composition and indication). दूषीविषारि and विषघ्न महाकषाय are the most asked.",
        long=["Write the composition, method of use and indications of दूषीविषारि अगद and पञ्चशिरीष अगद. Add a note on विषघ्न महाकषाय."],
        short=["दूषीविषारि अगद", "पञ्चशिरीष अगद", "विषघ्न महाकषाय", "एकसर गण"],
        viva=["Which plant is used in all five parts in an agada?", "Vehicle for दूषीविषारि?", "Name any four विषघ्न drugs.", "What does एकसर mean?"],
    ),
    mistakes=[
        "Giving दूषीविषारि without prior शोधन. सुश्रुत prescribes it to a patient who is सुस्विन्न and शोधित.",
        "Writing 'सर्पगन्धा' only as an antihypertensive. In the एकसर गण it is listed as विषापह.",
    ],
    q=[
        ("दूषीविषारि अगद का अनुपान", ["मधु (क्षौद्र)", "घृत", "दुग्ध", "तक्र"], 0, "क्षौद्रयुक्तोऽगदो — सु. क. २/५२"),
        ("पञ्चशिरीष अगद में शिरीष के कितने अंग?", ["५", "३", "२", "१०"], 0, "फल, मूल, त्वक्, पुष्प, पत्र — च. चि. २३/२१८"),
        ("विषघ्न महाकषाय में कौन है?", ["सिन्धुवार", "पिप्पली", "गुडूची", "शुण्ठी"], 0, "च. सू. ४/१६"),
    ],
))

# ------------------------------------------------------------ 17 substance abuse
NOTES.append(dict(
    n=17, slug="madya-madatyaya-substance-abuse-ndps",
    title="मद्य, मदात्यय और व्यसन — Substances of abuse, addiction and the NDPS Act",
    unit="Paper I · Unit 11 — Substances of abuse (NCISM topic 13) · term 3",
    glance="""
चरक gives मद्य (alcohol) ten गुण — the same ten as विष but milder — and they are the exact opposites of the ten गुण of ओज.
Alcohol therefore 'defeats' ओज guna by guna and disturbs the mind, producing three stages of मद and, in excess, मदात्यय (alcohol-related disorder), always त्रिदोषज.
Treatment starts with the dominant दोष, beginning from कफ-स्थान, and uses pleasant, mind-lifting measures (हर्षणी क्रिया).
Modern addiction is a chronic relapsing brain disorder: alcohol, cannabis (भङ्ग), opioids, tobacco, LSD, MDMA, and behavioural (digital) addiction.
The NDPS Act, 1985 governs narcotic drugs and psychotropic substances; it treats a person seeking treatment for addiction more leniently than a trafficker.""",
    objectives=[
        "Quote चरक's ten गुण of मद्य and of ओज and explain how मद्य opposes ओज.",
        "Describe the three stages of मद and the दोष types of मदात्यय with the line of treatment.",
        "Describe acute and chronic alcohol toxicity, including withdrawal and Wernicke encephalopathy.",
        "Describe dependence on cannabis, opioids and tobacco, LSD and MDMA, and digital addiction.",
        "State the scope and key provisions of the NDPS Act, 1985.",
    ],
    terms=[
        ("मद्य", "alcoholic drink", "च. चि. २४"),
        ("मद", "intoxication", "च. चि. २४/३७"),
        ("मदात्यय", "disorder from excessive or improper drinking", "च. चि. २४/९०–१०८"),
        ("ओजस्", "the essence of all धातु; seat of strength and immunity", "च. चि. २४/३१"),
        ("युक्ति", "rational planning — here, of how to drink", "च. चि. २४/६९"),
        ("भङ्गा / विजया", "cannabis", "textbook"),
        ("अहिफेन", "opium", "textbook"),
        ("हर्षणी क्रिया", "measures that gladden the mind", "च. चि. २४/१९४"),
    ],
    core=f"""
### 4.1 मद्य versus ओज — ten against ten

{shloka("ci24", "२९–३१", ["मद्यं हृदयमाविश्य स्वगुणैरोजसो गुणान्", "दशभिर्दश सङ्क्षोभ्य चेतो नयति विक्रियाम्", "लघूष्णतीक्ष्णसूक्ष्माम्लव्यवाय्याशुगमेव च", "रूक्षं विकाशि विशदं मद्यं दशगुणं स्मृतम्", "गुरु शीतं मृदु श्लक्ष्णं बहलं मधुरं स्थिरम्", "प्रसन्नं पिच्छिलं स्निग्धमोजो दशगुणं स्मृतम्"], "मद्य हृदय में प्रवेश कर अपने दस गुणों से ओज के दस गुणों को क्षुब्ध करके चित्त को विकार में ले जाता है। मद्य के दस गुण हैं — लघु, उष्ण, तीक्ष्ण, सूक्ष्म, अम्ल, व्यवायि, आशु, रूक्ष, विकासि और विशद। ओज के दस गुण हैं — गुरु, शीत, मृदु, श्लक्ष्ण, बहल, मधुर, स्थिर, प्रसन्न, पिच्छिल और स्निग्ध।")}

{shloka("ci24", "९८", ["विषस्य ये गुणा दृष्टाः सन्निपातप्रकोपणाः", "त एव मद्ये दृश्यन्ते विषे तु बलवत्तराः"], "विष के जो सन्निपात-प्रकोपक गुण देखे गए हैं, वे ही मद्य में दिखते हैं; पर विष में वे अधिक बलवान् होते हैं।")}

{box("mem", "मद्य's list = विष's list with **अम्ल** in place of अनिर्देश्यरस. Pair them off with ओज: लघु↔गुरु, उष्ण↔शीत, तीक्ष्ण↔मृदु, आशु↔प्रसन्न, रूक्ष↔स्निग्ध, व्यवायि↔स्थिर, विकासि↔पिच्छिल, विशद↔बहल (सान्द्र), सूक्ष्म↔श्लक्ष्ण, अम्ल↔मधुर (च. चि. २४/३२–३४).")}

### 4.2 Three stages of मद

{shloka("ci24", "३७", ["ओजस्यविहते पूर्वो हृदि च प्रतिबोधिते", "मध्यमो विहतेऽल्पे च विहते तूत्तमो मदः"], "ओज के अविहत और हृदय के जाग्रत रहने पर पहला [प्रथम] मद; ओज के थोड़ा विहत होने पर मध्यम; और [पूर्णतः] विहत होने पर उत्तम [तीसरा, गहन] मद होता है।")}

| Stage | Mind | Modern parallel |
|---|---|---|
| प्रथम मद | cheerful, talkative, senses heightened | mild intoxication (blood alcohol roughly below 100 mg/dL) |
| मध्यम मद | judgement and speech slip, unsteady | moderate intoxication — ataxia, slurred speech |
| उत्तम (तृतीय) मद | unconscious, 'like a fallen tree' | stupor, coma, respiratory depression |

### 4.3 मदात्यय — always त्रिदोषज; treat the dominant दोष, start from कफ

{shloka("ci24", "१०७–१०८", ["सर्वं मदात्ययं विद्यात् त्रिदोषमधिकं तु यम्", "दोषं मदात्यये पश्येत् तस्यादौ प्रतिकारयेत्", "कफस्थानानुपूर्व्या च क्रिया कार्या मदात्यये", "पित्तमारुतपर्यन्तः प्रायेण हि मदात्ययः"], "सब मदात्यय को त्रिदोषज जाने; पर मदात्यय में जो दोष अधिक दिखे, उसका पहले प्रतिकार करे। मदात्यय में चिकित्सा कफ-स्थान के क्रम से करनी चाहिए, क्योंकि मदात्यय प्रायः पित्त और वात पर समाप्त होता है।")}

### 4.4 Modern substances (NCISM 13.2–13.3)

| Substance | Acute toxicity | Dependence / chronic | Key management |
|---|---|---|---|
| Alcohol (ethanol) | CNS depression, vomiting, hypoglycaemia, aspiration | withdrawal tremor → seizures → delirium tremens (48–96 h); Wernicke–Korsakoff; liver disease | thiamine **before** glucose; benzodiazepines for withdrawal |
| Cannabis (भङ्ग, गांजा, चरस) | euphoria, tachycardia, red eyes, panic, psychosis | amotivation, cannabis psychosis | supportive |
| Opioids (अहिफेन, morphine, heroin) | triad: pin-point pupils, coma, respiratory depression | strong dependence; withdrawal with yawning, lacrimation, diarrhoea, dilated pupils | **naloxone**; opioid substitution (methadone, buprenorphine) |
| Tobacco (nicotine) | green-tobacco sickness, nausea | most common addiction; cancers, CAD, COPD | counselling, nicotine replacement |
| LSD | hallucinations, synaesthesia, flashbacks | psychological | calm setting, benzodiazepines |
| MDMA (ecstasy) | hyperthermia, hyponatraemia, serotonin syndrome | — | cooling, fluids, benzodiazepines |
| Digital addiction | — | loss of control, sleep loss, withdrawal irritability | behavioural therapy, digital hygiene |
""",
    infographic=infog(
        "मद्य १० गुण ⟷ ओज १० गुण (opposites)",
        "Ojas intact → **प्रथम मद** · slightly hit → **मध्यम** · hit → **उत्तम**",
        "Excess → **मदात्यय** (त्रिदोष) → treat dominant दोष, from कफ-स्थान → हर्षणी क्रिया",
        "Opioid triad: pin-point pupils · coma · slow breathing → naloxone"),
    clinical="""
**Acute alcohol intoxication:** protect the airway, check glucose, give thiamine before any glucose in a chronic drinker.
**Medico-legal:** drunkenness is tested clinically (gait, speech, nystagmus, smell — smell alone proves nothing) and by blood or breath alcohol. Driving with more than **30 mg alcohol per 100 mL blood** (breath analyser) is an offence under the Motor Vehicles Act, 1988, s. 185.
**Voluntary intoxication** is not a defence: BNS s. 24 (formerly IPC s. 86) presumes the drunk person had the knowledge they would have had if sober; involuntary intoxication can be a defence, BNS s. 23 (formerly IPC s. 85).""",
    exam=dict(
        weight="Substances of abuse — about 4 lecture hours, term 3. मद्य vs ओज गुण, मद stages and NDPS are the high-yield points; opioid triad and delirium tremens are MCQ favourites.",
        long=["Describe the गुण of मद्य and their effect on ओज, the stages of मद and the management of मदात्यय. Add a note on alcohol withdrawal."],
        short=["Three stages of मद", "Opioid poisoning", "Delirium tremens", "NDPS Act, 1985", "Digital addiction"],
        viva=["Which गुण of मद्य is not a गुण of विष?", "Antidote for morphine?", "What is given before glucose in alcoholics?", "Breath alcohol limit for drivers?"],
    ),
    mistakes=[
        "Writing that the drink 'removes' ओज. चरक's wording is that मद्य disturbs (सङ्क्षोभ्य) and, in excess, hits (विहत) ओज guna by guna.",
        "Calling the NDPS Act a 'Narcotics Act' only. It covers narcotic drugs **and** psychotropic substances (LSD, MDMA, many sedatives).",
    ],
    q=[
        ("मद्य के गुणों में कौन है जो विष के चरकोक्त गुणों में नहीं?", ["अम्ल", "लघु", "विकासि", "आशु"], 0, "च. चि. २४/३०; विष में अनिर्देश्यरस"),
        ("ओज पूर्णतः विहत होने पर", ["उत्तम मद", "प्रथम मद", "मध्यम मद", "मदात्यय नहीं"], 0, "विहते तूत्तमो मदः — च. चि. २४/३७"),
        ("Pin-point pupil, coma और respiratory depression किसकी त्रयी है?", ["Opioid", "Alcohol", "Cannabis", "Dhatura"], 0, "Naloxone प्रतिविष"),
    ],
))
NOTES[-1]["core"] += "\n" + box("law", """**NDPS Act, 1985 (Narcotic Drugs and Psychotropic Substances Act)** — controls cultivation, manufacture, possession, sale, transport and use of narcotic drugs (opium, morphine, heroin, cocaine, cannabis resin and flowering tops) and psychotropic substances (LSD, MDMA, amphetamines and others in its schedule).
- Punishment scales with quantity: **small**, **intermediate** and **commercial** quantity.
- **Consumption** of a drug is itself an offence (s. 27), with lighter punishment.
- **s. 64A:** an addict charged with consumption or small-quantity possession who volunteers for de-addiction treatment can be granted immunity from prosecution.
- Bhang (cannabis **leaves**) is outside the NDPS definition of cannabis and is regulated by state excise laws.""")

# ------------------------------------------------------------ 18 cancer
NOTES.append(dict(
    n=18, slug="agada-tantra-cancer-perspectives",
    title="अगद तन्त्र और कर्कट रोग — Agada Tantra perspectives on cancer",
    unit="Paper I · Unit 12 — Agada Tantra perspectives on cancer (NCISM topic 14) · term 3",
    glance="""
Many cancers are 'poison diseases' in the अगद तन्त्र sense: a toxic exposure, often low dose and long term, damages tissue and shows up years later — the दूषी विष model.
Carcinogens include tobacco, alcohol, aflatoxin, arsenic, asbestos, benzene, some pesticides, ionising radiation and certain viruses.
Chemotherapy and radiotherapy are themselves controlled poisons; their toxicities (mucositis, vomiting, marrow suppression, skin burns, neuropathy) are a growing area for Ayurvedic supportive care.
चरक's principle — even a sharp poison becomes the best medicine when used with proper योग — is the logic behind both chemotherapy and classical विष-द्रव्य prayoga.
Research on plant-derived and processed toxic drugs (भल्लातक, वत्सनाभ preparations, हरिद्रा) is promising but mostly pre-clinical.""",
    objectives=[
        "Explain cancer causation through the lens of दूषी विष / गर विष.",
        "List major chemical, physical and biological carcinogens with their target organs.",
        "Describe common toxicities of chemotherapy and radiotherapy and the Ayurvedic supportive approach.",
        "Explain the principle of विष-द्रव्य prayoga with चरक's shloka and give examples under research.",
    ],
    terms=[
        ("अर्बुद", "tumour, a growth", "सुश्रुत निदान ११"),
        ("ग्रन्थि", "nodular swelling", "सुश्रुत निदान ११"),
        ("दूषी विष", "residual poison — model for chronic carcinogen exposure", "सु. क. २"),
        ("रसायन", "rejuvenation therapy — used as supportive care", "च. चि. १"),
        ("योग", "proper combination and use", "च. सू. १/१२६"),
    ],
    core=f"""
### 4.1 The principle

{shloka("ca1", "१२६", ["योगादपि विषं तीक्ष्णमुत्तमं भेषजं भवेत्", "भेषजं चापि दुर्युक्तं तीक्ष्णं संपद्यते विषम्"], "उचित योग [प्रयोग] से तीक्ष्ण विष भी उत्तम भेषज बन जाता है; और गलत ढंग से प्रयुक्त भेषज भी तीक्ष्ण विष बन जाता है।")}

{box("key", "Cancer care uses poison both ways: **carcinogen = विष causing disease**; **chemotherapy = विष used with योग**. अगद तन्त्र's job is to prevent the first and soften the side-effects of the second.")}

### 4.2 Toxic carcinogens (NCISM 14.1)

| Carcinogen | Source | Main cancer |
|---|---|---|
| Tobacco (smoked, chewed, गुटखा) | nitrosamines, polycyclic hydrocarbons | mouth, lung, oesophagus, bladder |
| Alcohol | acetaldehyde | mouth, oesophagus, liver, breast |
| Aflatoxin B1 | mouldy groundnut and maize | liver |
| Arsenic | contaminated groundwater | skin, lung, bladder |
| Asbestos | construction, insulation | mesothelioma, lung |
| Benzene | petrol, solvents | leukaemia |
| Vinyl chloride | plastics industry | liver angiosarcoma |
| Ionising radiation | X-ray, radioactive fallout | leukaemia, thyroid |
| Viruses | HPV, hepatitis B and C, EBV | cervix, liver, lymphoma |

### 4.3 Toxicities of chemo- and radiotherapy and the Ayurvedic approach (NCISM 14.2)

| Toxicity | Classical frame | Supportive measures used (adjunct, under oncologist) |
|---|---|---|
| Nausea, vomiting | छर्दि, आमाशय-गत विष | शुण्ठी, एला, लाज मण्ड, small frequent meals |
| Oral mucositis | मुखपाक | गण्डूष with honey, ghee, यष्टिमधु or त्रिफला decoction |
| Marrow suppression, fatigue | धातु-क्षय, ओजःक्षय | रसायन — आमलकी, गुडूची, अश्वगन्धा (research use) |
| Radiation skin reaction | दग्ध, विस्फोट | शतधौत घृत, कुमारी gel |
| Peripheral neuropathy | वातव्याधि | अभ्यङ्ग, बला तैल (research) |

### 4.4 Agada and विष-द्रव्य prayoga (NCISM 14.3)

Examples studied for anticancer activity: **भल्लातक** (*Semecarpus anacardium*) after शोधन; **हरिद्रा** (curcumin); **वत्सनाभ** preparations (aconite alkaloids, only after शोधन); **गुडूची** and **अश्वगन्धा** as immunomodulators. Most evidence is from cell lines and animals; clinical trials are few and small.
""",
    infographic=infog(
        "Carcinogen (low dose, long time) = **दूषी विष** → अर्बुद",
        "Chemo / radio = **विष with योग** → side-effects",
        "Agada Tantra → prevent exposure · detox support · रसायन · symptom care"),
    clinical="""
**Ayurveda in cancer is supportive, not curative.** Never delay surgery, chemotherapy or radiotherapy. Some herbs interact with chemotherapy (for example antioxidants during radiation, and herbs affecting liver enzymes) — every adjunct goes through the oncologist.
**Prevention** is the strongest contribution: tobacco cessation, avoiding mouldy grain, safe drinking water in arsenic belts, HPV and hepatitis B vaccination.""",
    exam=dict(
        weight="Topic 14 (about 2 lecture + 4 non-lecture hours). Carcinogen–organ pairs are MCQ material; a 5-mark note on Ayurvedic management of chemotherapy toxicity is likely.",
        long=["Discuss toxic carcinogens and the Agada Tantra approach to the toxicities of chemotherapy and radiotherapy."],
        short=["Toxic carcinogens", "Chemotherapy-induced mucositis — Ayurvedic care", "विष-द्रव्य prayoga in cancer research"],
        viva=["Aflatoxin causes cancer of which organ?", "Asbestos causes which tumour?", "Quote योगादपि विषं…", "Name one विष-द्रव्य studied in cancer."],
    ),
    mistakes=[
        "Presenting rasayana or agada as a cure for cancer. In the syllabus and in practice they are adjuncts.",
        "Using raw भल्लातक or वत्सनाभ. Both need शोधन and controlled dosing; raw use is itself poisoning (see Note 29).",
    ],
    q=[
        ("Aflatoxin मुख्यतः किस अंग का कैंसर करता है?", ["यकृत (Liver)", "फुफ्फुस", "त्वचा", "मूत्राशय"], 0, "Mouldy groundnut/maize — hepatocellular carcinoma"),
        ("Mesothelioma का मुख्य कारण", ["Asbestos", "Benzene", "Arsenic", "Alcohol"], 0, "Occupational exposure"),
        ("'योगादपि विषं तीक्ष्णमुत्तमं भेषजं भवेत्' का सन्दर्भ", ["च. सू. १/१२६", "सु. क. २/५२", "च. चि. २३/२१८", "च. चि. २४/३०"], 0, "चरक सूत्रस्थान १"),
    ],
))

# ------------------------------------------------------------ 19 FM & MJ intro + new criminal laws
NOTES.append(dict(
    n=19, slug="vidhi-vaidyaka-intro-bns-bnss-bsa",
    title="व्यवहार आयुर्वेद और विधि वैद्यक — Forensic medicine, medical jurisprudence and India's new criminal laws (BNS, BNSS, BSA)",
    unit="Paper I · Unit 13 — Vaidya sadvritta; Forensic medicine and medical jurisprudence (NCISM topic 15) · term 1",
    glance="""
Forensic medicine (व्यवहार आयुर्वेद) applies medical knowledge to the administration of justice — injuries, deaths, identity, sexual offences, poisoning.
Medical jurisprudence (विधि वैद्यक) is the law that governs medical practice — registration, ethics, consent, negligence, the doctor's legal duties.
From **1 July 2024** India's three colonial-era criminal laws were replaced: IPC → **Bharatiya Nyaya Sanhita (BNS), 2023**; CrPC → **Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023**; Indian Evidence Act → **Bharatiya Sakshya Adhiniyam (BSA), 2023**.
Cases about offences committed before that date still run under the old laws, so a doctor must recognise both sets of section numbers.
The NCISM syllabus still says IPC / CrPC / IEA; answer with the new law and give the old number in brackets.""",
    objectives=[
        "Define forensic medicine and medical jurisprudence and distinguish them.",
        "Name the three new criminal laws, what each replaced and the date of commencement.",
        "Map the key sections a doctor meets most often from the old laws to the new.",
        "List the main changes relevant to medical practice (e-FIR / zero FIR, electronic evidence, time limits, community service).",
    ],
    terms=[
        ("व्यवहार आयुर्वेद", "forensic medicine (medicine for the courts)", "NCISM title"),
        ("विधि वैद्यक", "medical jurisprudence (law for the physician)", "NCISM title"),
        ("दण्ड", "punishment", "general"),
        ("साक्ष्य", "evidence", "BSA = भारतीय साक्ष्य अधिनियम"),
        ("न्याय", "justice", "BNS = भारतीय न्याय संहिता"),
        ("नागरिक सुरक्षा", "citizen's protection (procedure)", "BNSS = भारतीय नागरिक सुरक्षा संहिता"),
    ],
    core=f"""
### 4.1 Two halves of the subject

| | Forensic medicine (व्यवहार आयुर्वेद) | Medical jurisprudence (विधि वैद्यक) |
|---|---|---|
| Question | what does the body tell the court? | what does the law require of the doctor? |
| Topics | injury, death, autopsy, identity, asphyxia, sexual offences, toxicology | registration, ethics, consent, secrecy, negligence, CPA, acts and rules |

### 4.2 The new criminal laws (in force 1 July 2024)

| New law | Replaced | Deals with |
|---|---|---|
| Bharatiya Nyaya Sanhita, 2023 (BNS) — 358 sections | Indian Penal Code, 1860 (511 sections) | what is an offence and its punishment |
| Bharatiya Nagarik Suraksha Sanhita, 2023 (BNSS) — 531 sections | Code of Criminal Procedure, 1973 | procedure: FIR, investigation, inquest, arrest, trial |
| Bharatiya Sakshya Adhiniyam, 2023 (BSA) — 170 sections | Indian Evidence Act, 1872 | what counts as evidence and how it is proved |

### 4.3 Sections a doctor meets — new (old)

**BNS (IPC)**

| Subject | BNS | old IPC |
|---|---|---|
| Child under 7 — no offence | 20 | 82 |
| Child 7–12 of immature understanding | 21 | 83 |
| Act of a person of unsound mind | 22 | 84 |
| Intoxication — involuntary / voluntary | 23 / 24 | 85 / 86 |
| Consent cases (not intended to cause death; good faith for benefit; guardian for child; communication in good faith) | 25, 26, 27, 30 | 87, 88, 89, 92 |
| Consent given under fear or misconception | 28 | 90 |
| Rape — definition / punishment | 63 / 64 | 375 / 376 |
| Dowry death | 80 | 304B |
| Cruelty by husband or relatives | 85, 86 | 498A |
| Causing miscarriage (and related offences) | 88–92 | 312–316 |
| Culpable homicide / murder | 100 / 101 | 299 / 300 |
| Punishment for murder | 103 | 302 |
| Death by negligence (includes a separate clause for registered medical practitioners) | 106 | 304A |
| Abetment of suicide | 108 | 306 |
| Hurt / grievous hurt (definitions) | 114 / 116 | 319 / 320 |
| Acid attack | 124 | 326A, 326B |
| Hurt by poison with intent | 123 | 328 |

**BNSS (CrPC)** — Police inquest **194** (174); Magistrate's inquest **196** (176); medical examination of an accused at police request **51** (53); of a person accused of rape **52** (53A); of a rape survivor **184** (164A); free treatment of victims by all hospitals **397** (357C); FIR including zero FIR and e-FIR **173** (154).

**BSA (IEA)** — Dying declaration **26(a)** (32(1)); opinion of experts **39** (45); electronic records certificate **63** (65B).

{box("law", """Old law still applies to offences committed **before 1 July 2024** (BNSS s. 531 saves pending matters). In exams write e.g. *"death by negligence — BNS s. 106 (formerly IPC s. 304A)"*.
Section numbers in this note for the Act's main offences are the standard published mapping; any further numbers in other notes marked *(verify)* await expert review.""")}

### 4.4 Changes that touch medical practice

- **Zero FIR and e-FIR** (BNSS 173) — an FIR can be filed at any police station or electronically.
- **Electronic and digital records** count as documents and primary evidence (BSA); electronic medical records and CCTV need proper certification.
- **Time limits:** a medical examination report of a rape survivor must reach the investigating officer within **7 days** (BNSS 184).
- **BNS 106(1):** death caused by a **registered medical practitioner** while performing a medical procedure is punishable with up to **two years** and fine — a lower ceiling than for others (up to five years).
- **Community service** is a new form of punishment for petty offences (BNS s. 4).
- **Attempt to commit suicide** (old IPC s. 309) has no general equivalent in BNS; see also the Mental Healthcare Act, 2017, s. 115 (Note 27).
""",
    infographic=infog(
        "IPC 1860 → **BNS 2023** (offences)",
        "CrPC 1973 → **BNSS 2023** (procedure)",
        "IEA 1872 → **BSA 2023** (evidence)",
        "In force **1 July 2024** · old law for earlier offences",
        "Doctor's top 5: BNS 106 (304A) · BNSS 194 (174) · BNSS 397 (357C) · BSA 26 (32) · BSA 39 (45)"),
    clinical="""
**Why the doctor must know law:** every casualty medical officer writes injury reports, collects samples, informs police of medico-legal cases, gives evidence in court and is answerable for negligence. A wrongly framed certificate or a missing police intimation can harm the patient's case and expose the doctor.""",
    exam=dict(
        weight="Topic 15 carries about 10 marks with topic 16. A 5-mark note 'Introduction to BNS/BNSS/BSA (IPC/CrPC/IEA)' and MCQs on section numbers are expected — learn new-with-old pairs.",
        long=["Define forensic medicine and medical jurisprudence. Give an outline of the Bharatiya Nyaya Sanhita, Bharatiya Nagarik Suraksha Sanhita and Bharatiya Sakshya Adhiniyam with the sections important to a medical practitioner."],
        short=["Forensic medicine vs medical jurisprudence", "BNS s. 106 (IPC 304A)", "Changes in criminal law from 1 July 2024 relevant to doctors"],
        viva=["Which law replaced the CrPC?", "New section for police inquest?", "From which date are the new laws in force?", "New section for dying declaration?"],
    ),
    mistakes=[
        "Writing only IPC numbers. They are history for new cases — give the BNS / BNSS / BSA number first.",
        "Saying the new laws apply to every pending case. Offences before 1 July 2024 continue under the old laws.",
    ],
    q=[
        ("CrPC को किस कानून ने बदला?", ["BNSS 2023", "BNS 2023", "BSA 2023", "IT Act"], 0, "1 जुलाई 2024 से"),
        ("IPC 304A (लापरवाही से मृत्यु) का नया section", ["BNS 106", "BNS 103", "BNS 80", "BNS 63"], 0, "RMP के लिए अधिकतम 2 वर्ष"),
        ("Police inquest (पूर्व CrPC 174) — BNSS में", ["194", "196", "173", "184"], 0, "BNSS 194"),
    ],
))

# ------------------------------------------------------------ 20 vaidya sadvritta, ethics, negligence, CPA
NOTES.append(dict(
    n=20, slug="vaidya-sadvritta-ethics-negligence-cpa",
    title="वैद्य सद्वृत्त — Medical ethics, duties of the practitioner, consent, negligence and the Consumer Protection Act",
    unit="Paper I · Unit 13 — Vaidya sadvritta: duties and responsibilities of medical practitioner (NCISM topic 16) · term 1",
    glance="""
चरक gives the physician four qualities — mastery of the text, wide practical experience, skill and purity — and four attitudes: friendliness, compassion, joy in the curable, and detachment from the incurable.
These map onto today's medical ethics: competence, beneficence, non-maleficence, respect for autonomy and justice.
For an Ayurveda doctor the regulator is the **NCISM** (National Commission for Indian System of Medicine Act, 2020); registration gives rights and privileges, and duties.
Consent, confidentiality and records are the doctor's daily legal tools; negligence is judged by the standard of a reasonable practitioner of the same system.
Patients can sue for deficiency of service under the **Consumer Protection Act, 2019** — medical services were brought under consumer law by *IMA v. V.P. Shantha* (1995).""",
    objectives=[
        "Quote चरक's four गुण of the vaidya and the चतुर्विध वृत्ति, and relate them to modern ethics.",
        "Compare the Charaka oath (विमान ८) with the Hippocratic oath in outline.",
        "Describe the constitution, objectives and functions of NCISM.",
        "State the duties, rights and privileges of a registered medical practitioner.",
        "Explain consent, professional secrecy and privileged communication with legal sections.",
        "Define professional negligence and misconduct, list the defences, and outline the Consumer Protection Act, 2019.",
    ],
    terms=[
        ("सद्वृत्त", "right conduct", "च. सू. ८"),
        ("श्रुत", "learning from the text", "च. सू. ९/६"),
        ("दृष्टकर्मता", "having seen and done the work many times", "च. सू. ९/६"),
        ("दाक्ष्य", "skill, dexterity", "च. सू. ९/६"),
        ("शौच", "purity of body and mind", "च. सू. ९/६"),
        ("मैत्री", "friendliness", "च. सू. ९/२६"),
        ("कारुण्य", "compassion", "च. सू. ९/२६"),
        ("उपेक्षा", "detachment (in the incurable / dying)", "च. सू. ९/२६"),
    ],
    core=f"""
### 4.1 The vaidya — चरक

{shloka("ca9", "६", ["श्रुते पर्यवदातत्वं बहुशो दृष्टकर्मता", "दाक्ष्यं शौचमिति ज्ञेयं वैद्ये गुणचतुष्टयम्"], "शास्त्र में परिशुद्ध [निर्मल] ज्ञान, अनेक बार कर्म देखा-किया होना, दक्षता और शौच — ये वैद्य के चार गुण जानने चाहिए।")}

{shloka("ca9", "२६", ["मैत्री कारुण्यमार्तेषु शक्ये प्रीतिरुपेक्षणम्"], "रोगियों के प्रति मैत्री और करुणा, साध्य [रोग] में प्रीति, और [असाध्य तथा मरणासन्न में] उपेक्षा [तटस्थता] — [यह वैद्य की चतुर्विध वृत्ति है]।", part=True)}

| चरक | Modern principle |
|---|---|
| श्रुत, दृष्टकर्मता, दाक्ष्य | competence; standard of care |
| शौच | hygiene, integrity |
| मैत्री, कारुण्य | beneficence, empathy |
| शक्ये प्रीति / उपेक्षा | realistic prognosis; avoid futile, harmful treatment; palliative care |

**Charaka oath (च. वि. ८) in outline** — the student vows celibacy during study, truthfulness, obedience to the teacher, to work for the welfare of all beings even at personal cost, never to harm a patient, not to treat in secret with a woman without her guardian, not to disclose what happens in the patient's house, and to keep learning. **Hippocratic oath** — do no harm, no poison, no abortion (in the original), confidentiality, respect for teachers. The modern Declaration of Geneva (World Medical Association) is the current secular form.

### 4.2 NCISM

Constituted under the **National Commission for Indian System of Medicine Act, 2020** (replacing the Central Council of Indian Medicine). Four autonomous boards: **Board of Ayurveda**, **Board of Unani, Siddha and Sowa-Rigpa**, **Medical Assessment and Rating Board for ISM**, and **Board of Ethics and Registration for ISM**. Functions: curriculum and standards of education, assessment of colleges, the National Register of ISM practitioners, professional ethics.

### 4.3 Registered practitioner — rights, privileges, duties

- **Rights / privileges:** practise the registered system; issue medical and fitness certificates, death certificates; be recognised as an expert witness; possess and prescribe ASU drugs including Schedule E1 drugs.
- **Duties:** emergency care to the best of ability; inform police in medico-legal cases; notify notifiable diseases and births and deaths; keep records; maintain confidentiality; give evidence when summoned; not advertise; not issue false certificates.
- **Infamous conduct / misconduct** examples: false certificates, adultery with a patient, disclosure of secrets without cause, prescribing outside one's system or competence, fee splitting, sex determination of the foetus.

### 4.4 Consent

| Type | Example |
|---|---|
| Implied | patient extends an arm for blood pressure |
| Express — oral / written | written informed consent before any procedure |
| Informed | nature, purpose, risks, alternatives explained in a language the patient understands |
| Blanket consent | not valid for specific procedures |

{box("law", """- A person above **18** can consent to harm not intended to cause death — BNS s. 25 (IPC s. 87).
- Good-faith act for a person's benefit with consent, even with risk of death — BNS s. 26 (IPC s. 88).
- For a child under **12** or a person of unsound mind, the guardian consents — BNS s. 27 (IPC s. 89).
- Emergency without consent, in good faith, when consent cannot be obtained — BNS s. 30 (IPC s. 92).
- Consent under fear or misconception is not consent — BNS s. 28 (IPC s. 90).
- *Samira Kohli v. Dr Prabha Manchanda* (2008): consent for diagnostic procedure is not consent for a further operation.""")}

### 4.5 Professional secrecy and privileged communication

The doctor keeps the patient's secrets (ethics). Exceptions where disclosure is permitted or required: court order, notifiable disease, infectious disease endangering a spouse, crime, the patient's own consent, and medico-legal requests by police. **Privileged communication** is a disclosure made in good faith to a person with a duty or interest to receive it (for example telling a bus company that its driver has epilepsy). Indian evidence law protects professional communications of lawyers (BSA s. 132, formerly IEA 126) but gives doctors no such statutory privilege: a doctor must answer when the court asks.

### 4.6 Negligence, misconduct and defences

- **Negligence** = duty of care + breach (below the standard of a reasonable practitioner) + damage caused by the breach (the **4 Ds**: duty, dereliction, direct causation, damage).
- **Civil** (compensation) vs **criminal** (BNS s. 106 / old IPC s. 304A — only for **gross** negligence: *Jacob Mathew v. State of Punjab*, 2005); the **Bolam test** (practice accepted by a responsible body of practitioners).
- **Res ipsa loquitur** — 'the thing speaks for itself' (swab left in the abdomen, wrong-side surgery).
- **Defences:** no duty; reasonable care given; error of judgement; contributory negligence by the patient; therapeutic misadventure; *novus actus interveniens*; limitation (two years under the CPA).

### 4.7 Medical records

Keep in-patient records for at least **3 years** (ethics regulations; longer for medico-legal cases), give a copy on request within **72 hours** (verify for ISM regulations), maintain registers of medico-legal cases, and follow the Digital Personal Data Protection Act, 2023 for electronic data.

### 4.8 Consumer Protection Act, 2019

Replaced the 1986 Act. Three-tier commissions with pecuniary limits (rules of 2021): **District** — claims up to ₹50 lakh; **State** — ₹50 lakh to ₹2 crore; **National** — above ₹2 crore. Complaint within **2 years** of the cause of action. Free services (without any charge to anyone) are outside its scope; services where some patients pay are inside (*V.P. Shantha*).
""",
    infographic=infog(
        "Vaidya: श्रुत · दृष्टकर्म · दाक्ष्य · शौच  |  मैत्री · करुणा · प्रीति · उपेक्षा",
        "Consent → informed · >18 (BNS 25) · guardian <12 (BNS 27) · emergency (BNS 30)",
        "Negligence → Duty · Dereliction · Direct cause · Damage",
        "CPA 2019 → District ≤₹50 L · State ≤₹2 Cr · National >₹2 Cr · 2-year limit"),
    clinical="""
**Practical rules:** write consent forms in the patient's language, record who explained what; never sign blank certificates; note time and date on every entry; inform police in every medico-legal case before or as soon as treatment allows; refer when a case is beyond your competence or system.
**Ayurvedic practitioners** are bound by the ethics regulations framed under the NCISM Act and by state rules about cross-system prescribing — check your state board's current orders.""",
    exam=dict(
        weight="Topic 16 — about 6 lecture and 4 non-lecture hours; one of the most asked jurisprudence topics. Negligence + defences and consent are near-certain 5- or 10-mark questions.",
        long=["Define professional negligence. Describe its types, the defences available to a doctor and the remedies under the Consumer Protection Act, 2019.", "Describe consent in medical practice with its legal provisions."],
        short=["चरक's qualities of a vaidya", "Res ipsa loquitur", "Privileged communication", "NCISM — constitution and functions", "Infamous conduct"],
        viva=["Four गुण of a वैद्य?", "Age for valid consent?", "Which case brought medical services under the CPA?", "What is the Bolam test?"],
    ),
    mistakes=[
        "Treating every error as negligence. An honest error of judgement within accepted practice is a defence.",
        "Saying a doctor can refuse to disclose patient information to a court on grounds of secrecy. The court can compel it.",
    ],
    q=[
        ("चरक के वैद्य-गुण चतुष्टय में कौन नहीं?", ["धन", "दाक्ष्य", "शौच", "दृष्टकर्मता"], 0, "श्रुते पर्यवदातत्वं बहुशो दृष्टकर्मता, दाक्ष्यं शौचम् — च. सू. ९/६"),
        ("Medical services को Consumer Protection Act में लाने वाला निर्णय", ["IMA v. V.P. Shantha", "Jacob Mathew", "Samira Kohli", "Selvi"], 0, "1995"),
        ("Emergency में बिना सहमति good-faith उपचार — BNS", ["30", "25", "27", "106"], 0, "पूर्व IPC 92"),
    ],
))

# ------------------------------------------------------------ 21 legal procedures
NOTES.append(dict(
    n=21, slug="legal-procedures-courts-inquest-evidence",
    title="न्याय प्रक्रिया — Legal procedures: courts, inquest, evidence, witnesses and the doctor in court",
    unit="Paper I · Unit 14 — Legal Procedures (NCISM topic 17) · term 1",
    glance="""
Criminal courts in India run from the Supreme Court and High Courts down to Courts of Session and Judicial Magistrates; their sentencing powers are set by the BNSS.
An inquest is an inquiry into the cause of an unnatural or suspicious death — by the police (BNSS s. 194) or by a magistrate in special cases (BNSS s. 196).
Evidence may be oral or documentary; the doctor is usually an expert witness, whose opinion is relevant under BSA s. 39.
A summons is a written court order to appear; a doctor must obey it, carry records, and is paid conduct money in civil cases.
Testimony runs: oath → examination-in-chief → cross-examination → re-examination → questions by the judge.""",
    objectives=[
        "Describe the hierarchy of criminal courts and their sentencing powers under the BNSS.",
        "Define inquest; distinguish police and magistrate inquest and list when a magistrate's inquest is required.",
        "Classify evidence and witnesses; explain dying declaration and dying deposition.",
        "Describe summons, oath, the stages of recording evidence and conduct money.",
        "State rules of conduct for a doctor in the witness box.",
    ],
    terms=[
        ("साक्षी", "witness", "general"),
        ("साक्ष्य", "evidence", "BSA"),
        ("शपथ", "oath", "Oaths Act, 1969"),
        ("मृत्युकालीन कथन", "dying declaration", "BSA s. 26(a)"),
        ("पञ्चनामा", "inquest report signed by panch witnesses", "police practice"),
    ],
    core=f"""
### 4.1 Criminal courts and powers (BNSS)

| Court | Maximum sentence it can pass |
|---|---|
| Supreme Court / High Court | any sentence authorised by law |
| Sessions Judge / Additional Sessions Judge | any sentence; **death sentence needs confirmation by the High Court** |
| Chief Judicial Magistrate | up to 7 years and fine |
| Judicial Magistrate First Class | up to 3 years, fine up to ₹50,000 (raised from ₹10,000), or community service |
| Judicial Magistrate Second Class | up to 1 year, fine up to ₹10,000 (raised from ₹5,000), or community service |

Source: BNSS ss. 22–23. The BNSS dropped the separate class of Metropolitan Magistrates and the post of Assistant Sessions Judge (CrPC s. 28(3) has no counterpart).

### 4.2 Inquest

| | Police inquest | Magistrate's inquest |
|---|---|---|
| Section | BNSS **194** (CrPC 174) | BNSS **196** (CrPC 176) |
| By | officer in charge of the police station or another empowered officer | Executive / Judicial Magistrate |
| When | suicide, homicide, accident, death by animal or machine, suspicious death | death in police custody or prison, custodial rape, death of a woman within 7 years of marriage (suicide or suspicious), exhumation, death during police firing or in psychiatric hospital |
| Output | inquest report (पञ्चनामा) with two or more respectable persons; body sent for post-mortem | magistrate's report; may order exhumation |

{box("key", "Coroner's inquest (old Mumbai and Kolkata system) no longer exists in India; medical examiner's system is not used in India — exam MCQs still ask this.")}

### 4.3 Evidence and witnesses

- **Oral** evidence — must be direct (what the witness saw, heard, perceived). **Documentary** — medical certificates, post-mortem reports, injury reports, electronic records (BSA 63 certificate for electronic records).
- **Dying declaration** — a statement by a person about the cause or circumstances of their death, admissible under **BSA s. 26(a)** (IEA 32(1)); preferably recorded by a magistrate, but a doctor may record it when death is imminent; the doctor certifies that the declarant is **conscious and oriented (compos mentis)**; recorded in the declarant's own words, read back, signed or thumb-printed.
- **Dying deposition** — the statement recorded by a magistrate in the presence of the accused or lawyer with cross-examination; more weight than a dying declaration; not usual in India.
- **Witnesses:** common witness (states facts seen), **expert witness** (gives opinion, BSA s. 39 — IEA s. 45), hostile witness (turns against the party that called them).

### 4.4 Court procedure

1. **Summons** — written order of the court to appear on a stated date; criminal courts have priority over civil; disobedience can lead to a warrant. Conduct money is paid with summons in civil cases; in criminal cases the state reimburses expenses later.
2. **Oath** — under the Oaths Act, 1969; false evidence is punishable (BNS ss. 227–229, IPC ss. 191–193).
3. **Recording of evidence:** examination-in-chief (by the side that called the witness; no leading questions) → cross-examination (by the other side; leading questions allowed) → re-examination (to clear ambiguity; no new matter without permission) → questions by the judge at any time.
4. **Medical evidence without appearing** — the report of certain government scientific experts (chemical examiner, FSL director) may be used without calling them (BNSS s. 329, formerly CrPC 293; BNSS widens it to other experts certified by the state or centre); deposition of a medical witness taken before a magistrate can be read in sessions trial (BNSS s. 326, formerly CrPC 291).

### 4.5 Conduct of a doctor in court

Carry the original records and copies; be punctual and properly dressed; listen to the whole question; answer only what is asked, in simple language; distinguish facts from opinion; admit what you do not know; do not take sides; stay calm under cross-examination; quote textbooks only if you agree with them.
""",
    infographic=infog(
        "Courts: SC → HC → Sessions (death sentence → HC confirms) → CJM 7 yr → JMFC 3 yr → JM-II 1 yr",
        "Inquest: Police **BNSS 194** | Magistrate **BNSS 196** (custody · 7-yr marriage · exhumation)",
        "Evidence: oral · documentary · electronic (BSA 63)",
        "Witness box: oath → chief → cross → re-exam → judge"),
    clinical="""
**Medico-legal case (MLC) workflow in casualty:** treat first; record history in the patient's words, time of arrival, injuries with measurements; preserve clothing and samples (sealed and labelled); inform the police post; keep the MLC register; issue the injury certificate on police requisition.
**Dying declaration checklist:** confirm consciousness before and after, use the patient's words, avoid leading questions, sign with time and witnesses, send to the magistrate or police without delay.""",
    exam=dict(
        weight="Legal procedures — about 4 lecture hours; inquest and dying declaration are the most frequently asked 5-mark notes; court powers are MCQ material.",
        long=["Define inquest. Describe the types of inquest in India and the conditions in which a magistrate's inquest is held."],
        short=["Dying declaration vs dying deposition", "Expert witness", "Conduct money", "Recording of evidence in court", "Conduct of a doctor in the witness box"],
        viva=["New section for magistrate's inquest?", "Which court confirms a death sentence?", "Are leading questions allowed in cross-examination?", "Who certifies compos mentis?"],
    ),
    mistakes=[
        "Writing that a dying declaration is invalid if the person survives. It is then not a dying declaration but can still be used to corroborate their testimony.",
        "Saying India uses the coroner's system. India uses police and magistrate inquests only.",
    ],
    q=[
        ("Magistrate's inquest — BNSS section", ["196", "194", "184", "173"], 0, "पूर्व CrPC 176"),
        ("Dying declaration — BSA section", ["26(a)", "39", "63", "120"], 0, "पूर्व IEA 32(1)"),
        ("Cross-examination में leading questions", ["अनुमत", "निषिद्ध", "केवल judge पूछ सकता है", "केवल civil case में"], 0, "Examination-in-chief में निषिद्ध"),
    ],
))

# ------------------------------------------------------------ 22 injury
NOTES.append(dict(
    n=22, slug="injury-mechanical-firearm-thermal-dowry-death",
    title="आघात / व्रण — Injury: basics, mechanical, firearm and thermal injuries, dowry death",
    unit="Paper I · Unit 14 — Injury (NCISM topic 21) · term 2",
    glance="""
An injury in law is any harm illegally caused to a person in body, mind, reputation or property; medically it is damage to tissue by force, heat, cold, electricity or chemicals.
Mechanical injuries are abrasions, contusions, lacerations and incised, stab and chop wounds; each tells the weapon and sometimes the time.
Hurt and grievous hurt are defined in the BNS (ss. 114, 116); grievous hurt has eight kinds, and the duration clause is now **15 days** (it was 20 under IPC s. 320).
Firearm wounds are read by the range: contact, close (burning, blackening, tattooing), near and distant.
Burns are measured by depth and by the rule of nines; a woman's death by burns or injuries within seven years of marriage raises the question of **dowry death (BNS s. 80, formerly IPC s. 304B)**.""",
    objectives=[
        "Classify injuries (medical and legal) and define hurt and grievous hurt with their legal sections.",
        "Describe abrasion, contusion, laceration, incised, stab and chop wounds with their medico-legal importance.",
        "Differentiate ante-mortem from post-mortem wounds and suicidal from homicidal incised wounds.",
        "Describe firearm wounds and the estimation of range.",
        "Classify burns, scalds and electrical injuries; describe the rule of nines and the cause of death.",
        "Define dowry death and describe its medico-legal investigation.",
    ],
    terms=[
        ("व्रण", "wound", "सु. सू. २१ ff. (term)"),
        ("सद्योव्रण", "fresh traumatic wound", "सु. चि. २"),
        ("आगन्तुज", "caused by external factors", "general"),
        ("दग्ध", "burn", "सु. सू. १२"),
        ("अभिघात", "blow, trauma", "general"),
    ],
    core=f"""
### 4.1 Hurt and grievous hurt

{box("law", """- **Hurt** — bodily pain, disease or infirmity: BNS s. 114 (IPC 319).
- **Grievous hurt** — BNS s. 116 (IPC 320), eight kinds: (1) emasculation; (2) permanent loss of sight of either eye; (3) permanent loss of hearing of either ear; (4) loss of any member or joint; (5) destruction or permanent impairment of a member or joint; (6) permanent disfiguration of head or face; (7) fracture or dislocation of bone or tooth; (8) any hurt endangering life or causing severe bodily pain or inability to follow ordinary pursuits for **15 days** (20 days under IPC).
- Voluntarily causing hurt / grievous hurt: BNS s. 115 / 117 (IPC 323 / 325); by dangerous weapons: BNS s. 118 (IPC 324/326); acid attack: BNS s. 124 (IPC 326A/B).""")}

### 4.2 Mechanical injuries

| Injury | Definition | Medico-legal value |
|---|---|---|
| **Abrasion** | loss of the superficial epidermis | shows site of impact, pattern of weapon (patterned abrasion), direction (heaping of epithelium); nail marks in throttling; age by scab colour |
| **Contusion (bruise)** | blood escaping into tissue under intact skin | patterned bruise (tyre, rod — tram-line); age by colour: red → blue/purple → green (about 4–5 days) → yellow (7–10 days) → normal (about 2 weeks); may appear away from the site (ectopic) |
| **Laceration** | tearing of tissues by blunt force | irregular margins, tissue bridges, hair bulbs crushed; split laceration over bone (scalp) mimics an incised wound |
| **Incised wound** | clean cut by a sharp edge, longer than deep | clean margins, no bridging; tailing shows the direction; suicidal cuts are multiple, parallel, with hesitation cuts on the accessible side |
| **Stab / punctured wound** | depth greater than length | shape tells single- or double-edged blade; most often homicidal; dangerous to internal organs |
| **Chop wound** | heavy sharp weapon (axe, sword) | deep, with underlying bone cut |
| **Defence wounds** | on palms, forearms, back of hands | indicate homicide and a conscious victim |

**Ante-mortem vs post-mortem wound:** ante-mortem shows bleeding with clotting, gaping (retraction of edges), vital reaction (inflammation, swelling) and evidence of healing; post-mortem wounds do not gape, bleed little, show no vital reaction.

### 4.3 Firearm injuries

| Range | Entry wound features |
|---|---|
| Contact | muzzle imprint; stellate (cruciate) laceration over bone; gases enter tissue; cherry-red tissue from carbon monoxide |
| Close (within about 15 cm for a rifled weapon) | burning (singeing of hair), blackening (smoke), tattooing (unburnt powder) |
| Near (up to about 60–90 cm) | tattooing only |
| Distant | only the bullet hole with an abrasion collar |

Entry wound is smaller with inverted edges and an abrasion / grease collar; exit wound is larger, everted and without collar (exception: shored exit). Smooth-bore (shotgun) range is read from the spread of pellets.

### 4.4 Thermal injuries

- **Burns** (dry heat) vs **scalds** (moist heat — no singeing of hair, no blackening).
- Depth: first degree (erythema), second (blisters — partial thickness), third (full thickness, painless, leathery), and deeper.
- **Rule of nines** (adult): head and neck 9%; each upper limb 9%; front of trunk 18%; back of trunk 18%; each lower limb 18%; perineum 1%.
- Cause of death: early — shock (fluid loss), CO poisoning, airway burns; late — infection, renal failure.
- **Ante-mortem burns:** soot in the airways below the vocal cords, carboxyhaemoglobin in blood, red line of vital reaction around burns, blisters with protein-rich fluid.
- **Heat stroke**, **frostbite** and **electrical injury** (entry 'joule burn', exit wound, current mark, ventricular fibrillation) are related topics.

### 4.5 Dowry death

{box("law", """**BNS s. 80 (IPC 304B):** death of a woman by burns or bodily injury, or otherwise than in normal circumstances, within **seven years of marriage**, when soon before death she was subjected to cruelty or harassment by her husband or his relatives for dowry — punishment not less than 7 years, up to life. Presumption of dowry death: BSA s. 118 (IEA 113B). Cruelty: BNS ss. 85–86 (IPC 498A).
Procedure: magistrate's inquest (BNSS 196); post-mortem by a panel where possible; police inquest report must go to the magistrate; burns are examined for signs of homicide (kerosene pattern, injuries before burning, ante-mortem signs).""")}
""",
    infographic=infog(
        "Blunt: abrasion → contusion → laceration · Sharp: incised · stab · chop",
        "Bruise colour: red → blue → green (4–5 d) → yellow (7–10 d)",
        "Firearm: contact (muzzle imprint) · close (burn + blacken + tattoo) · near (tattoo) · distant (hole + collar)",
        "Rule of 9s · Dowry death = woman + burns/injury + ≤7 yrs marriage + dowry cruelty (BNS 80)"),
    clinical="""
**Injury report:** for every injury record type, site with distance from fixed anatomical landmarks, size (length × breadth × depth), shape, edges, colour, direction, probable weapon (blunt / sharp / firearm), age of injury, and whether simple or grievous (or 'kept under observation' until X-ray).
**Burns care:** fluid resuscitation by Parkland formula (4 mL × body weight in kg × % TBSA in the first 24 hours, half in the first 8 hours), airway assessment, tetanus prophylaxis. In every burn of a young married woman, record a dying declaration if possible and inform the police.""",
    exam=dict(
        weight="Injury — about 5 lecture hours; grievous hurt, incised vs lacerated wound, firearm range and dowry death are the high-yield questions; the 15-day change in BNS is a new MCQ favourite.",
        long=["Classify mechanical injuries. Describe abrasion, contusion and laceration with their medico-legal importance.", "Describe firearm wounds and how to estimate the range of firing."],
        short=["Grievous hurt (BNS s. 116)", "Incised vs lacerated wound", "Age of a bruise", "Rule of nines", "Dowry death"],
        viva=["Duration clause of grievous hurt in BNS?", "What is tattooing in firearm wounds?", "Colour of a 5-day-old bruise?", "New section for dowry death?"],
    ),
    mistakes=[
        "Writing '20 days' for grievous hurt in new cases — BNS s. 116 makes it **15 days**.",
        "Calling a split laceration over the scalp an 'incised wound'. Look for tissue bridges and bruised margins.",
    ],
    q=[
        ("BNS s. 116 में grievous hurt के लिए दिनों की अवधि", ["15", "20", "30", "7"], 0, "IPC 320 में 20 दिन थे"),
        ("Tattooing (unburnt powder) किस range का संकेत?", ["Close/near", "Distant", "Contact only", "Exit wound"], 0, "Distant range में केवल bullet hole"),
        ("Dowry death — विवाह के कितने वर्ष के भीतर?", ["7", "5", "10", "3"], 0, "BNS 80 (IPC 304B)"),
    ],
))

# ------------------------------------------------------------ 23 pregnancy delivery abortion
NOTES.append(dict(
    n=23, slug="pregnancy-delivery-abortion-mtp-pcpndt",
    title="गर्भ, प्रसव और गर्भपात — Medico-legal aspects of pregnancy, delivery, abortion, MTP, PCPNDT, ART and surrogacy",
    unit="Paper I · Unit 15 — Pregnancy, delivery and abortion (NCISM topic 22) · term 3",
    glance="""
Pregnancy and delivery become medico-legal in claims of legitimacy, divorce, rape, concealment of birth and infanticide; the doctor must examine only with consent.
Signs of pregnancy are presumptive, probable and positive; positive signs (fetal heart, fetal parts, ultrasound) alone prove it.
Abortion is legal only under the **Medical Termination of Pregnancy Act, 1971 (amended 2021)**; otherwise causing miscarriage is an offence (BNS ss. 88–92, formerly IPC 312–316).
The **PCPNDT Act, 1994** forbids sex selection and sex determination of the foetus.
Assisted reproduction and surrogacy are governed by the **ART (Regulation) Act, 2021** and the **Surrogacy (Regulation) Act, 2021** — only altruistic surrogacy is allowed.""",
    objectives=[
        "List the signs of pregnancy and of recent delivery in the living and the dead.",
        "Define infanticide and describe the battered baby syndrome.",
        "Classify abortion and describe criminal abortion methods and complications.",
        "State the main provisions of the MTP Act as amended in 2021.",
        "State the aim and main prohibitions of the PCPNDT Act.",
        "Outline medico-legal aspects of artificial insemination and surrogacy.",
    ],
    terms=[
        ("गर्भ", "pregnancy, foetus", "general"),
        ("गर्भस्राव / गर्भपात", "miscarriage (up to 4th month) / abortion (5th–6th month) in classical usage", "सु. नि. ८ (term)"),
        ("प्रसव", "delivery", "general"),
        ("मूढगर्भ", "obstructed labour", "सु. नि. ८"),
        ("सूतिका", "puerperal woman", "general"),
    ],
    core=f"""
### 4.1 Pregnancy and delivery — medico-legal points

- **Presumptive signs:** amenorrhoea, morning sickness, breast changes, frequency of micturition, quickening (16–20 weeks).
- **Probable signs:** enlargement of the abdomen and uterus, Hegar's sign, Chadwick's sign, positive urine hCG.
- **Positive signs:** fetal heart sounds, fetal movements felt by the examiner, fetal parts palpated, ultrasound demonstration of the foetus.
- **Signs of recent delivery (living):** lochia, enlarged soft uterus, lax abdominal wall, torn perineum, colostrum / milk, linea nigra and striae (not specific).
- **Legitimacy:** a child born during a valid marriage, or within 280 days of its dissolution with the mother unmarried, is conclusively presumed legitimate (BSA s. 116, formerly IEA 112).
- **Concealment of birth** — BNS s. 94 (IPC 318); exposure / abandonment of a child under 12 — BNS s. 93 (IPC 317).

### 4.2 Infanticide and the battered baby syndrome

**Infanticide** — killing of a child under one year (not a separate offence in Indian law; prosecuted as murder). The autopsy must answer: was the child **born alive** (expanded lungs that float — hydrostatic test, air in stomach and middle ear), was it **viable** (over about 28 weeks), how long did it live, and the cause of death. **Battered baby syndrome (non-accidental injury / child abuse)** — multiple injuries of different ages, metaphyseal 'corner' fractures, rib fractures, subdural haematoma, retinal haemorrhages (shaken baby), delayed presentation and inconsistent history.

### 4.3 Abortion

- **Natural / spontaneous**, **therapeutic (legal, under MTP Act)** and **criminal**.
- **Criminal abortion methods:** drugs and abortifacient plants (classically: कलिहारी/लाङ्गली, अर्क latex, चित्रक root and others — highly toxic), mechanical (abortion stick, instruments), violence; complications — haemorrhage, sepsis, uterine perforation, air embolism, vagal inhibition, poisoning.
- **Offences:** causing miscarriage — BNS s. 88 (IPC 312); without consent — s. 89 (IPC 313); death caused by act done to cause miscarriage — s. 90 (IPC 314); act to prevent live birth — s. 91 (IPC 315); causing death of a quick unborn child — s. 92 (IPC 316).

{box("law", """**MTP Act, 1971 (as amended in 2021)**
- Up to **20 weeks**: on the opinion of **one** registered medical practitioner (RMP).
- **20–24 weeks**: opinion of **two** RMPs, only for special categories notified in the rules (survivors of rape or incest, minors, change of marital status during pregnancy, women with disability, foetal malformation risk, humanitarian settings, etc.).
- **Beyond 24 weeks**: only for substantial foetal abnormalities, on the decision of a state **Medical Board**.
- Any time, to save the woman's life — one RMP in good faith.
- Grounds: risk to life or grave injury to physical or mental health; substantial risk of serious foetal abnormality; pregnancy from rape; failure of contraception (now extended to any woman or her partner, not only married women).
- Consent: the woman only; guardian's written consent if she is under **18** or mentally ill. Identity of the woman is confidential.
- Who may terminate: an RMP with gynaecology / obstetrics experience or training as specified, in a government or approved place.""")}

{box("law", """**PCPNDT Act, 1994** (Pre-Conception and Pre-Natal Diagnostic Techniques (Prohibition of Sex Selection) Act; amended 2003) — prohibits sex selection before or after conception; allows prenatal diagnostic techniques only for specified abnormalities in registered facilities; forbids communicating the sex of the foetus by words, signs or any other means; mandates registration of every ultrasound machine and record-keeping (Form F); bans advertisements for sex selection. Punishment for a doctor: imprisonment and fine, and suspension / removal of registration.""")}

### 4.4 Artificial insemination and surrogacy

- **AIH** (husband's semen) and **AID** (donor) — needs written informed consent of both spouses; the donor's identity is kept confidential; the child is the legitimate child of the couple.
- **ART (Regulation) Act, 2021** — registration of clinics and banks, age limits for donors and commissioning women, ban on sex selection, national and state registry.
- **Surrogacy (Regulation) Act, 2021** — only **altruistic** surrogacy (no payment beyond medical expenses and insurance); commercial surrogacy is banned; intending couple must be married Indian citizens with a certificate of medical indication; age limits for the couple and the surrogate (verify current rules).
""",
    infographic=infog(
        "Pregnancy signs: presumptive → probable → **positive** (FHS · fetal parts · USG)",
        "MTP 2021: ≤20 wk — 1 RMP · 20–24 wk — 2 RMPs (special categories) · >24 wk — Medical Board (foetal anomaly)",
        "PCPNDT: no sex selection · no disclosure of foetal sex · register every USG machine",
        "Surrogacy: altruistic only"),
    clinical="""
**Every case of suspected criminal abortion** with sepsis or haemorrhage is treated first; inform police if the woman dies or the case is medico-legal; preserve products of conception and any instrument or substance found.
**Bihar and the Gangetic states** still report abortion with toxic plant latex and sticks by untrained providers — recognise and refer early.""",
    exam=dict(
        weight="Topic 22 (term 3) — MTP Act 2021 provisions and PCPNDT are almost always asked as 5-mark notes; signs of pregnancy and recent delivery appear as short notes.",
        long=["Classify abortion. Describe criminal abortion, its complications and medico-legal importance. Add a note on the MTP (Amendment) Act, 2021."],
        short=["MTP Act as amended in 2021", "PCPNDT Act", "Signs of recent delivery", "Battered baby syndrome", "Surrogacy (Regulation) Act, 2021"],
        viva=["Upper gestational limit with two RMPs?", "Who consents for MTP in a 16-year-old?", "Positive sign of pregnancy?", "Which form records every prenatal ultrasound?"],
    ),
    mistakes=[
        "Still writing '12 weeks one doctor, 12–20 weeks two doctors' — that was the pre-2021 law.",
        "Saying the husband's consent is needed for MTP. Only the woman's consent is required (guardian if minor or mentally ill).",
    ],
    q=[
        ("MTP (Amendment) 2021 के अनुसार एक RMP की राय से गर्भपात", ["20 सप्ताह तक", "12 सप्ताह तक", "24 सप्ताह तक", "किसी भी समय"], 0, "20–24 सप्ताह: दो RMP (विशेष वर्ग)"),
        ("PCPNDT Act का मुख्य उद्देश्य", ["लिंग-चयन पर रोक", "गर्भपात का नियमन", "IVF का नियमन", "दत्तक ग्रहण"], 0, "1994, संशोधन 2003"),
        ("Surrogacy (Regulation) Act 2021 के अनुसार अनुमत", ["Altruistic surrogacy", "Commercial surrogacy", "दोनों", "कोई नहीं"], 0, "व्यावसायिक surrogacy प्रतिबन्धित"),
    ],
))

# ------------------------------------------------------------ 24 thanatology
NOTES.append(dict(
    n=24, slug="thanatology-death-autopsy-exhumation-thota",
    title="मृत्यु विज्ञान — Thanatology: death, signs of death, medico-legal autopsy, exhumation and THOTA",
    unit="Paper I · Unit 15 — Thanatology (NCISM topic 19) · term 2",
    glance="""
Death is somatic (whole-body, irreversible loss of brain, heart and lung function) or molecular (death of individual cells, hours later); brain-stem death is legal death for organ donation.
Signs of death are immediate (cessation of circulation, respiration and brain function), early (cooling, lividity, rigor mortis, eye changes) and late (putrefaction, adipocere, mummification).
These changes estimate the time since death, which matters to the police and the court.
A medico-legal autopsy is done on police or magistrate requisition to find the cause, manner and time of death; exhumation is digging up a buried body on a magistrate's order.
The **Transplantation of Human Organs and Tissues Act, 1994 (THOTA, amended 2011)** governs brain-death certification and organ donation.""",
    objectives=[
        "Define death, somatic and molecular death, brain-stem death and suspended animation.",
        "Describe the signs of death and their use in estimating the time since death.",
        "Describe algor mortis, livor mortis, rigor mortis, cadaveric spasm, putrefaction, adipocere and mummification.",
        "State the objectives, rules and procedure of a medico-legal autopsy and exhumation.",
        "State the key provisions of THOTA, including brain-death certification.",
    ],
    terms=[
        ("मृत्यु", "death", "general"),
        ("अरिष्ट", "fatal sign (classical prognosis of approaching death)", "च. इ. (term)"),
        ("प्राण", "life-breath", "general"),
        ("शव", "dead body", "general"),
        ("शवच्छेद", "dissection (Sushruta's method in शारीर ५)", "सु. शा. ५ (term)"),
    ],
    core=f"""
### 4.1 Death and its types

- **Somatic (clinical) death** — irreversible cessation of the 'tripod of life': brain, heart, lungs.
- **Molecular (cellular) death** — death of individual tissues, 3–4 hours or more later; muscles still respond to stimuli in the interval (this is why organs can be retrieved).
- **Brain-stem death** — irreversible loss of brain-stem function with the heart beating on a ventilator; legally recognised under THOTA.
- **Suspended animation** — life processes depressed so far that the person seems dead (drowning, electrocution, hypothermia, newborns, cholera) — never certify death hastily in these.
- **Modes of death (Bichat):** coma (brain), syncope (heart), asphyxia (lungs).

### 4.2 Signs of death and time since death

| Change | Onset and course | Medico-legal use |
|---|---|---|
| **Algor mortis** (cooling) | roughly 1 °C per hour (≈1.5 °F) in temperate conditions; slower in heat, fat, clothing | early time since death; measure rectal temperature |
| **Livor mortis** (hypostasis) | starts 30 min–2 h, fixed by about 6–8 h | position of body, movement after death; colour hints — cherry-red (CO, cyanide), chocolate (nitrites), bright pink (cold) |
| **Rigor mortis** | appears 1–2 h after death; Nysten's order — eyelids, jaw, neck, upper limbs, trunk, lower limbs; complete in about 12 h; persists about 12 h; passes off in the same order (in Indian summer, shorter) | time since death; position |
| **Cadaveric spasm** | instant stiffening at the moment of death in a group of muscles | shows the last act of life (weapon in hand, weeds in the drowned) — cannot be produced after death |
| **Eye changes** | loss of corneal reflex, cornea hazy, 'tache noire' (sclera), segmentation of retinal blood ('trucking') | early death |
| **Putrefaction** | green discoloration of right iliac fossa at about 12–18 h (Indian summer), bloating, marbling, gas, skin slippage at 2–3 days | later time since death |
| **Adipocere** | soap-like change of body fat in moist, warm, airless conditions (weeks) | preserves features and injuries |
| **Mummification** | drying in hot, dry, airy places | preserves identity and injuries |

### 4.3 Medico-legal autopsy

- **Objectives:** cause of death, manner (natural, accident, suicide, homicide), time since death, identity, ante-mortem vs post-mortem injuries, and in newborns whether born alive.
- **Rules:** done only on written requisition from police or magistrate (after BNSS 194 / 196 inquest); by a registered medical officer authorised by the state; in daylight where possible (night autopsy now permitted in notified hospitals with proper lighting and video recording — MoHFW guidance, 2021); full examination of all three body cavities; videography in custodial and specified deaths; preserve viscera and samples with chain of custody; give the report without delay.
- **Viscera for chemical analysis (poisoning):** stomach with contents, part of small intestine with contents, liver (about 500 g), half of each kidney, blood (about 30 mL) and urine; saturated common salt solution as preservative (not for corrosive acids — use rectified spirit except in alcohol / phenol / kerosene cases), sealed and labelled, sent with a sample of preservative.

### 4.4 Exhumation

Digging out a buried body for medico-legal examination; ordered by the **magistrate** holding the inquiry (BNSS s. 196, formerly CrPC s. 176(3) — verify subsection); done in daylight in the presence of the magistrate, the police and the doctor; the body is identified by relatives; samples of soil above, below and around the body are taken in suspected poisoning (arsenic). **There is no time limit in India** for exhumation.

{box("law", """**THOTA — Transplantation of Human Organs and Tissues Act, 1994 (amended 2011)**
- Regulates removal, storage and transplantation of organs and tissues; bans commercial dealing in organs.
- **Brain-stem death** certified by a **board of four**: the registered medical practitioner in charge of the hospital, an independent specialist, a neurologist or neurosurgeon (or other notified specialist), and the doctor treating the patient; tests done twice, at least **6 hours** apart (verify interval against current rules).
- Living donation: near relatives (spouse, children, grandchildren, parents, grandparents, siblings) need approval of the competent authority; unrelated donors need the **Authorisation Committee's** approval of altruism.
- Retrieval centres, NOTTO (National Organ and Tissue Transplant Organisation) registry; requirement to ask relatives about donation in ICU deaths.""")}
""",
    infographic=infog(
        "Immediate: no heartbeat · no breath · no brain function",
        "Early: algor (≈1 °C/h) · livor (fixed 6–8 h) · rigor (1–2 h → 12 h → 12 h → passes)",
        "Late: putrefaction (green RIF 12–18 h) → adipocere (moist) / mummification (dry)",
        "Autopsy on requisition · viscera in saturated salt · exhumation — no time limit"),
    clinical="""
**Certifying death in a ward:** confirm absent central pulse and heart sounds for at least one minute, absent breath sounds, fixed dilated pupils, no response to pain; note the time. Be cautious in hypothermia, drowning, drug overdose and electrocution (suspended animation).
**Death certificate (MCCD):** cause written as immediate → antecedent → underlying cause; never write only 'cardiac arrest' or 'respiratory failure' (these are modes, not causes).""",
    exam=dict(
        weight="Thanatology — about 6 lecture hours (12-mark block with injury and asphyxia, term 2). Rigor mortis, livor mortis, putrefaction and the viscera list are the most common 5-mark notes; THOTA appears as a short note.",
        long=["Describe the post-mortem changes in a dead body and their use in estimating the time since death.", "Write the objectives and rules of a medico-legal autopsy; add a note on exhumation."],
        short=["Rigor mortis vs cadaveric spasm", "Adipocere", "Viscera preservation in poisoning", "Brain-stem death and THOTA", "Suspended animation"],
        viva=["Order of onset of rigor mortis?", "Colour of lividity in CO poisoning?", "First external sign of putrefaction?", "Time limit for exhumation in India?"],
    ),
    mistakes=[
        "Equating 'cardiac arrest' with a cause of death on a certificate — it is a mode.",
        "Confusing rigor mortis with cadaveric spasm. Spasm is instantaneous and selective; rigor develops after primary relaxation in all muscles.",
    ],
    q=[
        ("Carbon monoxide विषाक्तता में lividity का रंग", ["Cherry red", "Chocolate brown", "Bluish", "Green"], 0, "Carboxyhaemoglobin"),
        ("India में exhumation की समय-सीमा", ["कोई नहीं", "10 वर्ष", "20 वर्ष", "1 वर्ष"], 0, "Magistrate के आदेश पर"),
        ("Putrefaction का पहला बाहरी चिह्न", ["Right iliac fossa पर हरा रंग", "Marbling", "Skin slippage", "Bloating"], 0, "Caecum की निकटता"),
    ],
))

# ------------------------------------------------------------ 25 environmental toxicology
NOTES.append(dict(
    n=25, slug="environmental-toxicology-vishakta-vayu-jala-bhumi",
    title="विषाक्त वायु, जल, भूमि — Environmental toxicology, warfare agents, ecotoxicology and toxicovigilance",
    unit="Paper I · Unit 16 — Environmental Toxicology (NCISM topic 6) · term 2",
    glance="""
सुश्रुत describes enemies poisoning grass, water, roads, food, smoke and air in a king's land, and gives signs of poisoned water and how to purify it — the classical root of environmental toxicology.
Poisoned water is slimy, foul-smelling, frothy and streaked; frogs and fish die and birds wander about dazed; people who bathe in it get vomiting, fainting, fever, burning and swelling.
Modern environmental toxicology studies pollutants of air, water and soil and their effects on people and ecosystems — from arsenic in Bihar's groundwater to Bhopal's MIC gas.
Biological, chemical and nuclear warfare are deliberate environmental poisoning.
Ecotoxicology and biomagnification explain why persistent poisons concentrate up the food chain; toxicovigilance is the surveillance system that catches them.""",
    objectives=[
        "Describe सुश्रुत's account of poisoned water, air and land with signs and remedies.",
        "List major air, water and soil pollutants and their health effects with Indian examples.",
        "Describe the effects of biological, chemical and nuclear warfare.",
        "Define ecotoxicology, bioaccumulation and biomagnification with examples.",
        "Define toxicovigilance and name the agencies involved in India.",
    ],
    terms=[
        ("विषाक्त जल", "poisoned water", "सु. क. ३/६–८"),
        ("विषाक्त वायु", "poisoned air", "सु. क. ३"),
        ("विषाक्त भूमि", "poisoned land", "सु. क. ३"),
        ("पिच्छिल", "slimy", "सु. क. ३/७"),
        ("उग्रगन्धि", "strong, foul-smelling", "सु. क. ३/७"),
        ("भस्म", "ash (used to purify water)", "सु. क. ३/९"),
    ],
    core=f"""
### 4.1 Classical — सुश्रुत on poisoned water

{shloka("suka", "३/६–८", ["राज्ञोऽरिदेशे रिपवस्तृणाम्बुमार्गान्नधूमश्वसनान् विषेण", "संदूषयन्त्येभिरतिप्रदुष्टान् विज्ञाय लिङ्गैरभिशोधयेत्तान्", "दुष्टं जलं पिच्छिलमुग्रगन्धि फेनान्वितं राजिभिरावृतं च", "मण्डूकमत्स्यं म्रियते विहङ्गा मत्ताश्च सानूपचरा भ्रमन्ति", "मज्जन्ति ये चात्र नराश्वनागास्ते छर्दिमोहज्वरदाहशोफान्"], "शत्रु के देश में [पड़े] राजा के तृण, जल, मार्ग, अन्न, धुआँ और वायु को शत्रु विष से दूषित कर देते हैं; इन लक्षणों से अति-दूषित [वस्तुओं] को जानकर उनका शोधन करना चाहिए। दूषित जल पिच्छिल, उग्र गन्ध वाला, झाग-युक्त और रेखाओं से ढका होता है; [उसमें] मेंढक और मछलियाँ मर जाते हैं, और जल के निकट रहने वाले पक्षी मत्त होकर भटकते हैं। जो मनुष्य, घोड़े और हाथी उसमें स्नान करते हैं, वे वमन, मोह, ज्वर, दाह और शोफ से [ग्रस्त होते हैं]।")}

{shloka("suka", "३/९", ["धवाश्वकर्णासनपारिभद्रान् सपाटलान् सिद्धकमोक्षकौ च", "दग्ध्वा सराजद्रुमसोमवल्कांस्तद्भस्म शीतं वितरेत् सरःसु"], "धव, अश्वकर्ण, असन, पारिभद्र, पाटला, सिद्धक, मोक्षक, राजद्रुम [आरग्वध] और सोमवल्क को जलाकर, उस भस्म को ठंडा करके सरोवरों में डाले।")}

{box("key", "सुश्रुत's model has all four modern steps: **detect** (signs in water, fish, birds) → **assess health effects** (people and animals bathing) → **remediate** (भस्म to purify water) → **treat** the exposed.")}

### 4.2 Pollution of air, water and land (NCISM 6.1)

| Medium | Pollutant | Health effect | Indian example |
|---|---|---|---|
| Air | particulate matter (PM2.5, PM10), SO₂, NO₂, ozone, CO | asthma, COPD, heart disease, lung cancer | winter smog in the Indo-Gangetic plain; crop-residue burning |
| Air (accident) | methyl isocyanate (MIC) | lung oedema, eye damage, death | **Bhopal gas tragedy, December 1984** |
| Water | arsenic | skin pigmentation and keratosis, cancers | groundwater of Bihar, West Bengal, UP |
| Water | fluoride | dental and skeletal fluorosis | Rajasthan, Andhra Pradesh, Telangana |
| Water | nitrates, pesticides, heavy metals, faecal pathogens | methaemoglobinaemia in infants, cancers, diarrhoea | intensive farming belts |
| Water / food | methyl mercury | Minamata disease (neurological) | Japan, 1950s — classic exam example |
| Water / food | cadmium | Itai-itai disease (bone pain, kidney) | Japan |
| Soil | lead, chromium, pesticides, e-waste | anaemia, neuro-toxicity, cancers | battery recycling, tanneries, e-waste sites |

### 4.3 Biological, chemical and nuclear warfare (NCISM 6.2)

- **Biological:** anthrax, smallpox, plague, botulinum toxin — high fatality, spread by aerosol; recognised by unusual clusters.
- **Chemical:** nerve agents (sarin, VX — organophosphate-like, treat with atropine and oximes), blister agents (mustard gas), choking agents (chlorine, phosgene), blood agents (cyanide), riot-control agents (tear gas).
- **Nuclear / radiological:** blast, heat, ionising radiation → acute radiation syndrome (haematopoietic, gastrointestinal, neurovascular), later cancers; Hiroshima and Nagasaki (1945), Chernobyl (1986), Fukushima (2011).

### 4.4 Ecotoxicology, bioaccumulation, biomagnification (NCISM 6.3)

- **Ecotoxicology** — the effects of toxic substances on populations, communities and ecosystems.
- **Bioaccumulation** — a chemical builds up in one organism faster than it is removed (fat-soluble, persistent).
- **Biomagnification** — concentration rises at each step of the food chain: DDT in plankton → fish → fish-eating birds (thin eggshells); methyl mercury in large predatory fish.

### 4.5 Toxicovigilance (NCISM 6.4)

Active surveillance of poisoning events and toxic exposures to detect hazards early and act on them — poison information centres (e.g. National Poisons Information Centre, AIIMS New Delhi), Integrated Disease Surveillance Programme, Central and State Pollution Control Boards, FSSAI for food, pharmacovigilance for medicines (including the Ayurveda, Siddha, Unani and Homoeopathy pharmacovigilance programme).
""",
    infographic=infog(
        "सुश्रुत: दुष्ट जल = पिच्छिल · उग्रगन्धि · फेन · राजि → मछली-मेंढक मरें → शोधन with भस्म",
        "Air: PM2.5 · MIC (Bhopal 1984) | Water: arsenic (Bihar) · fluoride · Hg (Minamata) · Cd (Itai-itai)",
        "Warfare: biological · chemical (sarin → atropine) · nuclear",
        "Biomagnification: DDT up the food chain · Toxicovigilance = early warning"),
    clinical="""
**For a doctor in Bihar or Bengal:** suspect arsenicosis in rain-drop pigmentation, palmar keratosis and chronic cough; advise an arsenic-safe water source (tested tube-well, treated piped water).
**Mass casualty from chemicals:** decontaminate (remove clothes, wash with soap and water), protect staff, triage, specific antidotes (atropine and pralidoxime for nerve agents, hydroxocobalamin for cyanide).""",
    exam=dict(
        weight="Environmental toxicology — 11-mark block (term 2) with practical hours. Minamata, Itai-itai, Bhopal and biomagnification are classic MCQs; सुश्रुत's दुष्ट जल लक्षण is a regular short note.",
        long=["Describe the signs and management of poisoned water, air and land as per सुश्रुत and discuss modern environmental pollution with examples."],
        short=["Biomagnification", "Toxicovigilance", "Bhopal gas tragedy", "Chemical warfare agents", "Arsenicosis"],
        viva=["Which metal causes Minamata disease?", "What gas leaked at Bhopal?", "How does सुश्रुत purify poisoned water?", "Define biomagnification."],
    ),
    mistakes=[
        "Mixing up bioaccumulation (within one organism) and biomagnification (rising up a food chain).",
        "Writing 'mercury' for Itai-itai — it is cadmium; Minamata is (methyl) mercury.",
    ],
    q=[
        ("Minamata disease किस धातु से?", ["Methyl mercury", "Cadmium", "Lead", "Arsenic"], 0, "जापान, 1950s"),
        ("Bhopal gas tragedy में गैस", ["Methyl isocyanate", "Chlorine", "Phosgene", "Hydrogen sulphide"], 0, "दिसम्बर 1984"),
        ("सुश्रुत के अनुसार दूषित जल का लक्षण", ["पिच्छिल, उग्रगन्धि, फेनयुक्त", "स्वच्छ, निर्गन्ध", "मधुर, शीत", "लवण, उष्ण"], 0, "सु. क. ३/७"),
    ],
))

# ------------------------------------------------------------ 26 personal identity
NOTES.append(dict(
    n=26, slug="personal-identity-age-sex-dactylography-dna",
    title="व्यक्ति-पहचान — Personal identity: identification data, age, sex, marks, dactylography and DNA",
    unit="Paper I · Unit 16 — Personal identity (NCISM topic 18) · term 1",
    glance="""
Identification is establishing a person's individuality — needed for living people (in rape, assault, impersonation, age disputes) and for dead bodies (disasters, decomposed or burnt remains).
Primary identifiers are fingerprints, DNA and dental records; supporting data include age, sex, stature, race, scars, moles, tattoos, occupational marks and hair.
Age is estimated from teeth (up to about 25 years), ossification centres and fusion of epiphyses (up to about 25), and after that from degenerative changes (skull sutures, pubic symphysis).
Age has legal milestones: 7 and 12 years (criminal responsibility), 18 (consent, adulthood, POCSO), 16–18 (Juvenile Justice).
Locard's principle — every contact leaves a trace — underlies all forensic identification.""",
    objectives=[
        "List the data used for identification and classify them as primary and secondary.",
        "Estimate age from teeth, ossification and other changes; state its legal importance.",
        "Describe determination of sex (including in skeletal remains) and race / religion.",
        "Describe the medico-legal importance of moles, tattoos, scars, occupational marks and hair.",
        "Describe dactylography, handwriting, DNA typing and superimposition.",
    ],
    terms=[
        ("वयः", "age", "general"),
        ("लिङ्ग", "sex", "general"),
        ("चिह्न", "identification mark", "general"),
        ("अङ्गुलिमुद्रा", "fingerprint", "textbook Hindi term"),
        ("दन्त", "teeth", "general"),
    ],
    core=f"""
### 4.1 Identification data

**Primary (individual):** fingerprints, DNA profile, dental records. **Secondary (corroborative):** sex, age, stature, race, complexion, scars, moles, tattoos, deformities, occupational marks, clothing and personal effects, photographs and superimposition. Interpol DVI (disaster victim identification) guidelines accept fingerprints, DNA and dental comparison as primary.

### 4.2 Age

| Method | Range useful | Notes |
|---|---|---|
| Teeth | birth to about 25 years | temporary teeth erupt from about 6 months to 2½ years; permanent first molar about 6 years; second molar 12; third molar 17–25; Gustafson's method (adults) |
| Ossification centres and fusion of epiphyses (X-ray) | foetus to about 25 years | elbow, wrist, shoulder, hip, knee, pelvis in sequence; e.g. iliac crest fuses about 20–22 years |
| Skull sutures, pubic symphysis, costal cartilage calcification | adults | wide error ranges |
| General signs | all | height, weight, secondary sex characters |

{box("law", """**Legal importance of age (current law):**
- Below **7** — no criminal liability (BNS s. 20; IPC 82). **7–12** — liable only if mature enough to understand (BNS s. 21; IPC 83).
- Below **12** — guardian consents for medical procedures (BNS s. 27; IPC 89). **18** — can give valid consent to harm not intended to cause death (BNS s. 25; IPC 87).
- Below **18** — 'child' under POCSO 2012 and the Juvenile Justice (Care and Protection of Children) Act, 2015; 16–18-year-olds accused of heinous offences may be tried as adults after assessment by the Juvenile Justice Board.
- Below **18** — consent to sex is no defence (BNS s. 63); marriage: 18 for women, 21 for men (Prohibition of Child Marriage Act, 2006).
- **14** — employment in hazardous work banned (Child and Adolescent Labour Act).""")}

### 4.3 Sex, race, religion

- **Living:** external genitalia; in intersex states — chromosomal study (Barr body, karyotype), gonads, hormones.
- **Skeleton:** pelvis most reliable (female — wider subpubic angle, greater sciatic notch wider, preauricular sulcus), then skull (male — larger mastoid, prominent supraorbital ridges and occipital protuberance), long bones. Accuracy about 95% with pelvis and skull together.
- **Race / religion:** cranial index, hair, skin; religion from circumcision, tattoos, ear and nose piercing, sacred thread — all weak and sensitive; use with care.

### 4.4 Moles, tattoos, scars, occupational marks, hair

- **Tattoos** — permanent if pigment is deep; may be removed (laser, surgery) leaving a scar; ink in regional lymph nodes survives even when skin is decomposed.
- **Scars** — age of scar (pink → white) estimates when the injury happened; surgical scars suggest operations.
- **Occupational marks** — calluses of labourers, blackened nails of tobacco workers, ink stains of clerks, chemical burns.
- **Hair** — human vs animal (medullary index under 0.3 in humans), site, dyeing, cut vs naturally shed, DNA from root.

### 4.5 Dactylography, handwriting, DNA, superimposition

- **Dactylography (fingerprinting):** ridges are unique and permanent from about the 4th foetal month; patterns — loops (~65%), whorls (~30%), arches (~5%), composite; classification by Galton and Henry; matching by ridge characteristics (minutiae); poroscopy (Locard) studies sweat pores. India's Central Fingerprint Bureau, Kolkata (1897) was among the world's first.
- **Handwriting** — compared by a government examiner of questioned documents; expert opinion under BSA s. 39.
- **DNA typing / profiling** — short tandem repeats (STR) from blood, semen, saliva, hair roots, bone and teeth; mitochondrial DNA for degraded remains and maternal lineage; Y-STR for male lineage (sexual assault mixtures).
- **Superimposition** — a photograph of the missing person's face is overlaid on a photograph of the skull to see if the outlines match; now done digitally; excludes better than it confirms.
""",
    infographic=infog(
        "Primary: fingerprint · DNA · teeth   |   Secondary: age · sex · stature · marks · clothing",
        "Age: teeth (≤25) · epiphyses (≤25) · sutures / symphysis (adult)",
        "Legal ages: 7 · 12 · 18 (BNS 20, 21, 25, 27; POCSO; JJ Act)",
        "Fingerprints: loop 65 · whorl 30 · arch 5 (%)"),
    clinical="""
**Age certificate procedure:** history, general examination, dental examination, X-rays of selected joints (elbow, wrist, shoulder, pelvis as indicated); give an age **range**, not a single number; note that dental and skeletal age can differ by ±2 years.
**Consent for examination** of a living person for identification is required; for a child, the guardian consents.""",
    exam=dict(
        weight="Personal identity — about 2 lecture + 2 non-lecture hours with practicals (age estimation from X-rays and teeth). Medico-legal importance of age and dactylography are frequent short notes.",
        long=["What is identification? Describe the estimation of age and its medico-legal importance."],
        short=["Dactylography", "Sex determination from the skeleton", "Tattoo marks", "DNA profiling", "Superimposition"],
        viva=["Commonest fingerprint pattern?", "Most reliable bone for sex?", "Age of eruption of the first permanent molar?", "Who described poroscopy?"],
    ),
    mistakes=[
        "Giving a single exact age from X-rays. Always give a range.",
        "Writing 'IPC 82' alone for children under 7 — the current provision is BNS s. 20.",
    ],
    q=[
        ("सबसे सामान्य fingerprint pattern", ["Loop", "Whorl", "Arch", "Composite"], 0, "लगभग 65%"),
        ("Skeleton में लिंग-निर्धारण के लिए सबसे विश्वसनीय", ["Pelvis", "Skull", "Femur", "Sternum"], 0, "Greater sciatic notch, subpubic angle"),
        ("7 वर्ष से कम आयु का बालक — कोई अपराध नहीं (BNS)", ["s. 20", "s. 21", "s. 22", "s. 25"], 0, "पूर्व IPC 82"),
    ],
))

# ------------------------------------------------------------ 27 forensic psychiatry & FSL
NOTES.append(dict(
    n=27, slug="forensic-psychiatry-forensic-science-laboratory",
    title="विधि मनोविज्ञान और विधि विज्ञान प्रयोगशाला — Forensic psychiatry and the forensic science laboratory",
    unit="Paper I · Unit 17 — Forensic psychiatry; Forensic science laboratory (NCISM topics 24–25) · term 3",
    glance="""
Forensic psychiatry deals with mental illness where it meets the law: criminal responsibility, civil capacity, admission and the rights of the mentally ill.
Delusions, hallucinations and illusions are the core symptoms examiners ask to define; a lucid interval is a period of apparent sanity between attacks.
An act of a person of unsound mind who could not know its nature or that it was wrong is not an offence — BNS s. 22 (IPC s. 84), the Indian form of the McNaughten rule.
The Mental Healthcare Act, 2017 replaced the 1987 Act, made treatment a right, and presumes severe stress in anyone who attempts suicide.
Forensic science laboratories (central, state, regional) examine exhibits — viscera, blood, DNA, documents, firearms, digital devices — and their reports are evidence.""",
    objectives=[
        "Define delusion, hallucination, illusion, impulse, obsession and lucid interval.",
        "State the civil and criminal responsibility of a mentally ill person, with BNS s. 22.",
        "State the key provisions of the Mental Healthcare Act, 2017.",
        "Describe the hierarchy and divisions of forensic science laboratories in India.",
        "Explain polygraphy, narco-analysis and DNA profiling and their legal status.",
    ],
    terms=[
        ("उन्माद", "insanity, psychosis (classical)", "च. चि. ९ (term)"),
        ("मनस्", "mind", "general"),
        ("भ्रम", "illusion / confusion", "general"),
        ("स्मृति", "memory", "general"),
        ("बुद्धि", "intellect, judgement", "general"),
    ],
    core=f"""
### 4.1 Symptoms (NCISM 24.1)

| Term | Meaning | Example |
|---|---|---|
| **Illusion** | misinterpretation of a real stimulus | a rope seen as a snake |
| **Hallucination** | perception without any stimulus | hearing voices in an empty room |
| **Delusion** | fixed false belief, not shared by the culture, not corrected by reason | persecution, grandeur, infidelity (delusional jealousy) |
| **Impulse** | sudden irresistible urge | kleptomania, pyromania |
| **Obsession** | recurring unwanted thought recognised as one's own | washing hands repeatedly |
| **Lucid interval** | period of normal mind between attacks of illness | in some mental illnesses; also the lucid interval of extradural haemorrhage (a different, head-injury meaning) |

### 4.2 Responsibility of the mentally ill (NCISM 24.3)

{box("law", """**Criminal:** BNS s. 22 (IPC s. 84) — *nothing is an offence done by a person who, at the time, by reason of unsoundness of mind, is incapable of knowing the nature of the act or that it is wrong or contrary to law* (McNaughten rule, 1843). The burden of proving it lies on the accused (BSA s. 108, formerly IEA s. 105). An act during a lucid interval is judged as that of a sane person. Voluntary intoxication is no defence (BNS s. 24).
**Civil:** a person of unsound mind cannot make a valid contract (Indian Contract Act s. 12) or a valid will unless made in a lucid interval; marriage may be voidable; competence to give evidence is decided by the court.
**Restraint:** admission and treatment under the Mental Healthcare Act, 2017.""")}

### 4.3 Mental Healthcare Act, 2017 (NCISM 24.4)

- Every person has a **right to access mental health care** funded by government.
- **Advance directive** — a person can state how they wish to be treated; **nominated representative**.
- Admission types: **independent** (voluntary) and **supported** admission (up to 30 days, and beyond with Mental Health Review Board oversight).
- Bans electro-convulsive therapy without anaesthesia and muscle relaxant, ECT for minors, chaining and solitary confinement.
- **s. 115:** a person who attempts suicide is **presumed to have severe stress** and shall not be tried and punished; the government must provide care and rehabilitation.
- Central and State Mental Health Authorities; Mental Health Review Boards.

### 4.4 Forensic science laboratories (NCISM 25.1)

- **Hierarchy:** Directorate of Forensic Science Services (Ministry of Home Affairs) → **Central Forensic Science Laboratories** (Hyderabad, Kolkata, Chandigarh, New Delhi, Guwahati, Bhopal, Pune) → **State FSLs** → **Regional FSLs** and **mobile forensic units**; Central Fingerprint Bureau; Government Examiners of Questioned Documents; National Forensic Sciences University (Gandhinagar).
- **Divisions:** biology / serology, DNA, chemistry and toxicology, physics, ballistics, documents, fingerprints, photography, cyber / digital forensics, explosives, narcotics, lie detection.
- BNSS requires forensic experts to visit the scene in offences punishable with **seven years or more** (BNSS s. 176(3); states have up to five years to make this compulsory).

### 4.5 Newer techniques (NCISM 25.2)

- **Polygraphy (lie detector):** records pulse, blood pressure, respiration and skin conductance while questioning.
- **Narco-analysis:** questioning under a hypnotic drug (sodium pentothal).
- **Brain electrical oscillation signature (BEOS) / brain mapping.**
- **DNA profiling:** STR analysis; matches a sample with a suspect, victim or relative.
- **Legal status:** *Selvi v. State of Karnataka* (2010) — narco-analysis, polygraphy and brain mapping **cannot be done without consent**; doing so violates the right against self-incrimination (Article 20(3)) and personal liberty (Article 21); even voluntary results are not admissible as confession, only information later discovered can be used.
""",
    infographic=infog(
        "Illusion (real stimulus, wrong) · Hallucination (no stimulus) · Delusion (false fixed belief)",
        "Unsound mind defence → **BNS 22** (IPC 84) — McNaughten",
        "MHCA 2017: right to care · advance directive · s.115 — suicide attempt = severe stress",
        "FSL: DFSS → CFSL → State FSL → Regional · Narco/polygraph only with consent (Selvi 2010)"),
    clinical="""
**Examining a mentally ill accused:** observe over a period (not one visit), record history from relatives, mental status examination, look for malingering; the opinion is about the mental state **at the time of the act**, which the court decides.
**Attempted suicide in casualty:** treat, assess suicide risk, refer to psychiatry; inform police as a medico-legal case — but the person is not to be prosecuted for the attempt (MHCA s. 115).""",
    exam=dict(
        weight="Forensic psychiatry + FSL (term 3) — 7-mark block. Delusion vs hallucination, BNS s. 22 (McNaughten) and MHCA 2017 are frequent short notes; Selvi judgement is an MCQ favourite.",
        long=["Describe the criminal and civil responsibilities of a mentally ill person. Add a note on the Mental Healthcare Act, 2017."],
        short=["Delusion, hallucination and illusion", "Lucid interval", "McNaughten rule (BNS s. 22)", "Narco-analysis — legal status", "Divisions of a forensic science laboratory"],
        viva=["Define delusion.", "Which section protects an insane accused?", "What does MHCA s. 115 say?", "Which case restricted narco-analysis?"],
    ),
    mistakes=[
        "Saying narco-analysis results are evidence. Without consent it is unconstitutional; even with consent the statements are not admissible as such.",
        "Writing 'Mental Health Act, 1987' as current — replaced by the Mental Healthcare Act, 2017.",
    ],
    q=[
        ("बिना stimulus के perception", ["Hallucination", "Illusion", "Delusion", "Obsession"], 0, "उदा. खाली कमरे में आवाज़ सुनना"),
        ("Unsound mind का बचाव — BNS section", ["22", "20", "24", "106"], 0, "पूर्व IPC 84, McNaughten rule"),
        ("Narco-analysis बिना सहमति असंवैधानिक — किस निर्णय में?", ["Selvi v. State of Karnataka", "Jacob Mathew", "V.P. Shantha", "Lillu v. Haryana"], 0, "2010"),
    ],
))

# ------------------------------------------------------------ 28 laws acts rules
NOTES.append(dict(
    n=28, slug="laws-acts-rules-regulations",
    title="विधि, अधिनियम और नियम — Laws, Acts, Rules and Regulations for the practitioner",
    unit="Paper I · Unit 18 — Laws, Acts, Rules and Regulations (NCISM topic 26) · term 3",
    glance="""
Besides criminal law, an Ayurveda practitioner works under a set of health and labour laws: registration of clinics, state registration of practitioners, protection from violence, drug laws, workplace safety, insurance and disability rights.
The Clinical Establishments (Registration and Regulation) Act, 2010 requires registration and minimum standards for clinics in states that have adopted it.
The Drugs and Cosmetics Act, 1940 and Rules, 1945 regulate ASU drugs; **Schedule E1** lists poisonous substances in Ayurveda, Siddha and Unani medicines, and such medicines need a caution label.
Workplace laws were consolidated in the Occupational Safety, Health and Working Conditions Code, 2020; the ESI Act, 1948 gives insurance and medical benefit to workers.
The Rights of Persons with Disabilities Act, 2016 recognises 21 disabilities and requires doctors to certify disability on prescribed guidelines.""",
    objectives=[
        "State the purpose and main requirements of the Clinical Establishments Act, 2010.",
        "Describe the role of state AYUSH registration boards and NCISM's national register.",
        "Outline the state laws protecting medicare service persons and institutions from violence.",
        "List the Schedules of the Drugs and Cosmetics Rules relevant to poisons, especially Schedule E1 and labelling.",
        "State the scope of the OSH Code 2020, the ESI Act 1948 and the RPwD Act 2016.",
    ],
    terms=[
        ("विधि", "law", "general"),
        ("नियम", "rule", "general"),
        ("अधिनियम", "act (statute)", "general"),
        ("विष द्रव्य", "poisonous drugs (Schedule E1 group)", "Drugs and Cosmetics Rules"),
    ],
    core=f"""
### 4.1 Clinical Establishments (Registration and Regulation) Act, 2010 (NCISM 26.1)

Applies to all clinical establishments of all recognised systems (including AYUSH) in the states and union territories that adopted it; others have their own state acts. Requires **registration** (provisional, then permanent), **minimum standards** of facilities and staff, display of **rates**, maintenance of records, and **emergency stabilisation** of any patient who comes in. Registering authority at the district.

### 4.2 Registration of practitioners (NCISM 26.2)

Practice requires registration with the **State Board / Council of Indian Medicine** (names vary by state) and entry in the **National Register of ISM** kept by NCISM. State boards handle registration, renewal, ethics complaints and removal from the register. Rules on cross-system prescribing differ by state; follow your state's current notifications.

### 4.3 Protection from violence (NCISM 26.3)

Many states have a **Medicare Service Persons and Medicare Service Institutions (Prevention of Violence and Damage or Loss to Property) Act** (the syllabus cites a 2008 Act; most states have their own Act with similar provisions — check your state's current law). Typical provisions: violence against registered medical practitioners, nurses, students and staff, and damage to hospital property, are **cognisable and non-bailable** offences; imprisonment up to 3 years and fine; the offender pays twice the cost of damage. In addition, BNS provisions on hurt and criminal intimidation apply.

### 4.4 Drugs and Cosmetics Act, 1940 and Rules, 1945 — poison-related parts (NCISM 26.4)

| Schedule / rule | What it covers |
|---|---|
| **Schedule E1** | list of **poisonous substances** used in Ayurvedic, Siddha and Unani drugs — vegetable (e.g. वत्सनाभ, कुपीलु, धत्तूर, भल्लातक, जयपाल, गुञ्जा, लाङ्गली, अहिफेन, करवीर, अर्क, स्नुही), mineral/metal (e.g. पारद, हिङ्गुल, मनःशिला, हरताल, शंखिया/arsenic compounds), animal (e.g. सर्पविष) |
| **Rule 161** | labelling of ASU drugs — a drug containing a Schedule E1 substance must carry **"Caution: To be taken under medical supervision"** in English and Indian language, and list the E1 ingredients |
| **Schedule T** | Good Manufacturing Practices for ASU drugs |
| **Schedule H / H1 / X** | allopathic prescription-only, antibiotic-restricted and narcotic/psychotropic drugs (H1 and X need special registers) |
| **Schedule G** | drugs to be taken under medical supervision (allopathic) |

The **Drugs and Magic Remedies (Objectionable Advertisements) Act, 1954** forbids advertising medicines as cures for listed diseases.

### 4.5 Occupational Safety, Health and Working Conditions Code, 2020 (NCISM 26.5)

Consolidates 13 labour laws including the **Factories Act, 1948**, Mines Act and Dock Workers Act. Covers duties of employers (safe workplace, free annual health check-up for specified workers), **notifiable occupational diseases** (reported by the doctor to authorities), working hours, women's employment at night with consent and safeguards, and welfare facilities. The four labour codes came into force on **21 November 2025** (OSH Code: S.O. 5321(E)); central rules were notified on 8 May 2026 and states frame their own.

### 4.6 Employees' State Insurance Act, 1948 (NCISM 26.6)

Social insurance for workers in covered establishments (factories and notified establishments employing 10 or more) up to a wage ceiling (₹21,000 per month at present — verify). Contributions by employer and employee; benefits — **medical**, **sickness**, **maternity**, **disablement**, **dependants'**, funeral expenses, unemployment allowance. Run by the ESI Corporation with its own hospitals and dispensaries (including AYUSH units).

### 4.7 Rights of Persons with Disabilities Act, 2016 (NCISM 26.7)

Replaced the 1995 Act; recognises **21 disabilities** (including blindness, low vision, locomotor disability, leprosy-cured, hearing impairment, intellectual disability, autism, mental illness, cerebral palsy, muscular dystrophy, multiple sclerosis, thalassaemia, haemophilia, sickle cell disease, acid attack victims, Parkinson's disease, dwarfism, speech and language disability, specific learning disability, chronic neurological conditions, multiple disabilities). **Benchmark disability = 40% or more**, certified by a medical authority — gives reservation in education (5%) and government jobs (4%). Discrimination is an offence.
""",
    infographic=infog(
        "Clinic → Clinical Establishments Act 2010 (register · standards · rates · emergency care)",
        "Practitioner → State ISM board + NCISM National Register",
        "Drugs → D&C Act 1940: **Schedule E1** poisons + Rule 161 caution label · Schedule T GMP",
        "Workers → OSH Code 2020 · ESI Act 1948 | Disability → RPwD 2016 (21 types, ≥40%)"),
    clinical="""
**In the clinic:** check that every classical preparation containing an E1 drug (e.g. those with शोधित वत्सनाभ, कुपीलु or पारद) carries the caution label and is given at the stated dose under supervision; record batch numbers; report suspected adverse reactions to the ASU&H pharmacovigilance centre.""",
    exam=dict(
        weight="Topic 26 (term 3) — about 3 lecture hours; Schedule E1 and the Clinical Establishments Act are the most asked short notes; RPwD (21 disabilities, 40%) is an MCQ.",
        long=["Describe the Drugs and Cosmetics Act with special reference to Schedule E1 and the labelling of ASU drugs."],
        short=["Schedule E1", "Clinical Establishments Act, 2010", "ESI Act — benefits", "RPwD Act, 2016", "Medicare Service Persons protection acts"],
        viva=["Which Schedule lists poisonous ASU drugs?", "Label required on such drugs?", "Benchmark disability percentage?", "How many disabilities under RPwD?"],
    ),
    mistakes=[
        "Confusing Schedule E1 (ASU poisons) with Schedule E (old list of poisons for allopathic drugs) or Schedule H.",
        "Quoting the Factories Act, 1948 as current law — it is now part of the OSH Code, 2020.",
    ],
    q=[
        ("ASU औषधियों में विषैले द्रव्यों की सूची", ["Schedule E1", "Schedule H", "Schedule T", "Schedule X"], 0, "Drugs & Cosmetics Rules 1945"),
        ("RPwD Act 2016 में मान्य disabilities", ["21", "7", "14", "40"], 0, "Benchmark ≥40%"),
        ("ASU drugs के लिए GMP", ["Schedule T", "Schedule E1", "Schedule M", "Schedule G"], 0, "Schedule M — allopathic GMP"),
    ],
))

# ------------------------------------------------------------ 29 sthavara plant poisons
NOTES.append(dict(
    n=29, slug="sthavara-visha-plant-poisons-cardiac-neuro-irritant",
    title="स्थावर विष — उद्भिज्ज (plant poisons): cardiac, neurotoxic and irritant",
    unit="Paper I · Unit 19 — Sthavara visha – Poisons of plant origin (NCISM topic 9) · term 2",
    glance="""
चरक's list of स्थावर विष includes वत्सनाभ (aconite), करवीर (oleander) and लाङ्गलकी (glory lily) — the same plants that fill today's poisoning wards.
The syllabus groups plant poisons by the system they hit: **cardiac** (वत्सनाभ, करवीर, digitalis, tobacco, *Cerbera odollam*), **neurotoxic** (कुपीलु, अहिफेन, धत्तूर, भङ्ग) and **irritant** (जयपाल, गुञ्जा, भल्लातक, अर्क, स्नुही, लाङ्गली).
Most of them are also medicines after शोधन (purification) and in small doses — the Schedule E1 drugs.
Each has a classic medico-legal use: aconite and oleander for homicide and suicide, dhatura for robbery ('road poisoning'), abrus 'sui' for cattle poisoning, marking-nut juice to fake bruises.
Know for each: active principle, fatal dose / period, signs, treatment, post-mortem findings and medico-legal importance.""",
    objectives=[
        "Name the स्थावर विष in चरक's list and relate them to the modern plant poisons in the syllabus.",
        "Describe the active principle, signs, treatment and medico-legal importance of cardiac plant poisons.",
        "Describe the neurotoxic plant poisons, including the dhatura and strychnine pictures.",
        "Describe the irritant plant poisons and their local and systemic effects.",
        "Explain the शोधन of plant poisons used as medicines.",
    ],
    terms=[
        ("वत्सनाभ", "Aconitum ferox — aconite", "च. चि. २३/११"),
        ("करवीर", "Nerium oleander (white) / Thevetia (yellow)", "च. चि. २३/११"),
        ("लाङ्गलकी / कलिहारी", "Gloriosa superba", "च. चि. २३/१२"),
        ("कुपीलु", "Strychnos nux-vomica", "textbook"),
        ("अहिफेन", "opium (Papaver somniferum)", "textbook"),
        ("धत्तूर", "Datura species", "textbook"),
        ("जयपाल", "Croton tiglium", "textbook"),
        ("गुञ्जा", "Abrus precatorius", "सु. क. २ (मूल विष list)"),
        ("भल्लातक", "Semecarpus anacardium — marking nut", "textbook"),
        ("शोधन", "purification that lowers toxicity", "रसशास्त्र / textbook"),
    ],
    core=f"""
### 4.1 चरक's list

{shloka("ci23", "११–१२", ["मुस्तकं पौष्करं क्रौञ्चं वत्सनाभं बलाहकम्", "कर्कटं कालकूटं च करवीरकसञ्ज्ञकम्", "पालकेन्द्रायुधं तैलं मेघकं कुशपुष्पकम्", "रोहिषं पुण्डरीकं च लाङ्गलक्यञ्जनाभकम्"], "मुस्तक, पौष्कर, क्रौञ्च, वत्सनाभ, बलाहक, कर्कट, कालकूट, करवीरक, पालक, इन्द्रायुध, तैल, मेघक, कुशपुष्पक, रोहिष, पुण्डरीक, लाङ्गलकी और अञ्जनाभ — [ये स्थावर विष हैं]।", part=True)}

### 4.2 Cardiac poisons (NCISM 9.1)

| Poison | Active principle | Key features | Treatment | Medico-legal |
|---|---|---|---|---|
| **वत्सनाभ** (aconite) | aconitine | tingling and numbness of mouth spreading over body, vomiting, hypotension, ventricular arrhythmias; fatal dose about 1 g root; death in 1–6 h | supportive; amiodarone / other antiarrhythmics, atropine for bradycardia (no specific antidote) | homicide, suicide, cattle poison; in Schedule E1; used after शोधन in गोमूत्र |
| **करवीर** (white oleander; yellow oleander *Thevetia* = पीत करवीर) | nerioside, oleandrin; thevetin | vomiting, bradycardia, heart block, hyperkalaemia — digoxin-like | activated charcoal, atropine, **anti-digoxin Fab** where available, temporary pacing | common suicidal poison in south India and Sri Lanka |
| **Digitalis** | digoxin, digitoxin | nausea, yellow vision, any arrhythmia (bigeminy) | digoxin-specific Fab | therapeutic overdose |
| **Tobacco** | nicotine | salivation, vomiting, then convulsions and paralysis (biphasic); green tobacco sickness in harvesters | supportive, atropine | chronic use — cancers |
| ***Cerbera odollam*** (suicide tree, kernel) | cerberin | digoxin-like, vomiting, bradycardia, heart block | as for oleander | 'suicide tree' of Kerala coast; homicide |

### 4.3 Neurotoxic poisons (NCISM 9.2)

| Poison | Active principle | Picture | Treatment | Medico-legal |
|---|---|---|---|---|
| **कुपीलु** (nux vomica) | strychnine, brucine | strychnine convulsions — opisthotonus, risus sardonicus, conscious between spasms, any stimulus triggers spasms; death by asphyxia or exhaustion | quiet dark room, diazepam, muscle relaxant and ventilation | early marked rigor; used after शोधन |
| **अहिफेन** (opium) | morphine, codeine | pin-point pupils, coma, slow breathing | **naloxone**, ventilation | addiction, NDPS; see Note 17 |
| **धत्तूर** (dhatura) | atropine, hyoscine, hyoscyamine | 'dry as a bone, red as a beet, blind as a bat, hot as a hare, mad as a wet hen'; dilated pupils, delirium, picking at clothes | **physostigmine** (in severe anticholinergic delirium), sedation, cooling | robbery ('road poisoning' of travellers), kidnapping; seeds resemble chilli seeds |
| **भङ्ग** (cannabis) | THC | euphoria, hallucination, tachycardia, panic | supportive | NDPS (except leaves) |

### 4.4 Irritant poisons (NCISM 9.3)

| Poison | Part / principle | Effects | Medico-legal |
|---|---|---|---|
| **जयपाल** (croton) | seeds; crotin, croton oil | violent purging, burning, collapse; blistering on skin | used to cause abortion and as purge after शोधन |
| **गुञ्जा** (abrus) | seeds; **abrin** (toxalbumin) | swallowed whole — usually passes; crushed / injected — vomiting, bloody diarrhoea, haemolysis, local necrosis | **'sui' (needles)** of crushed seed used to kill cattle (and humans) |
| **भल्लातक** (marking nut) | juice of nut; semecarpol, bhilawanol | blisters that resemble bruises, dermatitis, renal damage if taken | juice used to fake bruises; used after शोधन in medicine |
| **अर्क** (calotropis) | latex; calotropin | irritation, blisters, vomiting, convulsions | abortion, infanticide (latex in mouth) |
| **स्नुही** (euphorbia) | latex | skin and eye injury, purging | abortion stick |
| **लाङ्गली** (Gloriosa) | tuber; **colchicine** | vomiting, diarrhoea, multi-organ failure, alopecia (late) | abortifacient, suicide; tuber mistaken for sweet potato |

{box("key", "Same plant, two roles: **raw = विष (Schedule E1 poison); शोधित + मात्रा = औषध**. वत्सनाभ, कुपीलु, भल्लातक, जयपाल, गुञ्जा, धत्तूर, अहिफेन, लाङ्गली — all appear in classical formulations only after शोधन.")}
""",
    infographic=infog(
        "CARDIAC: वत्सनाभ (aconitine) · करवीर (oleandrin) · digitalis · tobacco · Cerbera",
        "NEURO: कुपीलु (strychnine — spasms) · अहिफेन (miosis, coma) · धत्तूर (mydriasis, delirium) · भङ्ग",
        "IRRITANT: जयपाल · गुञ्जा (abrin, 'sui') · भल्लातक (fake bruise) · अर्क · स्नुही · लाङ्गली (colchicine)",
        "Raw = विष · शोधित + मात्रा = औषध"),
    clinical="""
**General management:** ABC, decontamination (activated charcoal if within an hour and airway safe), ECG monitoring for every cardiac plant poison, specific measures (atropine for bradycardia, digoxin Fab for oleander and digitalis, naloxone for opium, physostigmine for severe dhatura delirium, benzodiazepines for strychnine). Preserve vomitus and suspect plant material for identification.
**Post-mortem:** congestion of organs; seeds or plant parts in the stomach (dhatura seeds, abrus seeds); local needle puncture with necrosis in abrus 'sui'.""",
    exam=dict(
        weight="Plant poisons — 17-mark block (term 2) and the bulk of practical identification. Dhatura, aconite, oleander, strychnine and abrus are the near-certain long or short questions.",
        long=["Describe the signs, symptoms, treatment, post-mortem findings and medico-legal importance of dhatura poisoning.", "Classify cardiac plant poisons; describe वत्सनाभ poisoning in detail."],
        short=["Abrus 'sui'", "Strychnine poisoning", "Oleander poisoning", "Marking-nut as a fabricated injury", "Gloriosa superba poisoning"],
        viva=["Active principle of वत्सनाभ?", "Antidote used in severe dhatura delirium?", "Which plant's seed is used to make 'sui'?", "Which plant contains colchicine?"],
    ),
    mistakes=[
        "Writing atropine as the treatment for dhatura. Dhatura *is* an atropine-like poison; physostigmine is used.",
        "Calling गुञ्जा always fatal. Whole seeds have a hard coat and usually pass unchanged; crushed or injected abrin is dangerous.",
    ],
    q=[
        ("वत्सनाभ का सक्रिय तत्त्व", ["Aconitine", "Oleandrin", "Strychnine", "Abrin"], 0, "Aconitum ferox"),
        ("'Sui' (सुई) बनाने में प्रयुक्त बीज", ["गुञ्जा", "धत्तूर", "जयपाल", "कुपीलु"], 0, "Abrin — पशु विषाक्तता"),
        ("चरक की स्थावर विष सूची में", ["करवीर", "धत्तूर", "भङ्ग", "तम्बाकू"], 0, "च. चि. २३/११"),
    ],
))

# ------------------------------------------------------------ 30 sexual offences
NOTES.append(dict(
    n=30, slug="sexual-offences-rape-pocso",
    title="यौन अपराध — Sexual offences: rape, medico-legal examination and the POCSO Act",
    unit="Paper I · Unit 20 — Sexual offences (NCISM topic 23) · term 3",
    glance="""
Rape is defined in **BNS s. 63** (formerly IPC 375) — a broad definition covering penetration by penis, object or any body part, without consent or with consent obtained by fear, fraud or when she is under 18.
Punishment is in BNS s. 64 onwards, with higher minimum terms for rape of a girl under 16 or 12, gang rape and rape causing death or a persistent vegetative state.
Every hospital must give free first aid and treatment to a survivor (BNSS s. 397) and examine her only with her consent, within 24 hours of information, sending the report within 7 days (BNSS s. 184).
The two-finger test is banned; examination follows the MoHFW guidelines and protocol for medico-legal care of survivors (2014).
The **POCSO Act, 2012** protects every child under 18, is gender-neutral, makes reporting mandatory and requires child-friendly procedures.""",
    objectives=[
        "Define rape under BNS s. 63 and state its exceptions and punishments, including aggravated forms.",
        "Describe the medico-legal examination of a survivor and of an accused, with consent and evidence collection.",
        "State the legal duties of a doctor: free treatment, police intimation, time limits, confidentiality.",
        "Describe the main provisions of the POCSO Act, 2012.",
        "Explain why the two-finger test is banned and what replaces it.",
    ],
    terms=[
        ("बलात्कार", "rape", "BNS s. 63"),
        ("सम्मति", "consent", "BNS s. 63, s. 28"),
        ("यौन उत्पीड़न", "sexual assault / harassment", "POCSO, BNS"),
        ("पीड़िता / उत्तरजीवी", "survivor", "MoHFW 2014 guidelines"),
    ],
    core=f"""
### 4.1 Rape in the BNS

{box("law", """**BNS s. 63 (IPC 375)** — a man commits rape if he penetrates (penis, any object or body part) the vagina, mouth, urethra or anus of a woman, or applies his mouth to these, or makes her do so with him or another person, under any of seven circumstances: against her will; without her consent; with consent obtained by fear of death or hurt (to her or another); with consent when she believes he is her husband; with consent when she is of unsound mind or intoxicated and cannot understand; **with or without consent when she is under 18**; when she cannot communicate consent.
- Explanation: consent is an unequivocal voluntary agreement; absence of physical resistance is not consent.
- **Exception 1:** a medical procedure or intervention is not rape. **Exception 2:** intercourse by a man with his own wife, the wife **not under 18**, is not rape.
**Punishment:** BNS s. 64 (IPC 376) — not less than 10 years, may extend to life, and fine; aggravated cases (by police, public servant, doctor or staff of a hospital on a patient, relative, repeatedly, etc.) — not less than 10 years to life (remainder of natural life).
- s. 65 — rape of a woman **under 16**: not less than 20 years; **under 12**: not less than 20 years, life (natural life) or death.
- s. 66 — rape causing death or persistent vegetative state: not less than 20 years, life or death.
- s. 67 — intercourse by husband during separation; s. 68 — by a person in authority (custodial / hospital).
- **s. 69 (new)** — sexual intercourse by deceitful means or false promise of marriage (not amounting to rape).
- s. 70 — gang rape (IPC 376D); s. 70(2) gang rape of a woman under 18: life or death.
- Identity of the survivor must not be disclosed: BNS s. 72 (IPC 228A).
- Old IPC s. 377 (unnatural offences) has no equivalent in BNS (verify for current amendments).""")}

### 4.2 Duties of the doctor

- **Treat first, free of cost** — all hospitals, public or private: BNSS s. 397 (CrPC 357C); refusal by a person in charge is punishable — BNS s. 200 (IPC 166B). Presumption of absence of consent in certain aggravated cases: BSA s. 120 (IEA 114A).
- **Inform the police** — but a survivor who does not want to file a complaint is still examined and treated; record her decision.
- **Consent** — informed written consent from the survivor (guardian if under 12); she may refuse any part of the examination; an adult's consent cannot be overridden by a relative.
- **Time limits** — examination within **24 hours** of the information (BNSS s. 184(1)); report to the investigating officer within **7 days** (BNSS s. 184(6)).
- **Who examines** — a registered medical practitioner employed in a government or local authority hospital, or another RMP; a female survivor preferably by a female doctor, but examination is not delayed for want of one.
- **Accused** — examined on police request: BNSS s. 52 (CrPC 53A) — injuries, signs of recent intercourse, potency is not presumed to need testing, samples for DNA.

### 4.3 Examination of the survivor (MoHFW Guidelines, 2014)

1. History in her own words; time since assault; acts involved; bathing, changing clothes, urinating since.
2. General examination — injuries (bite marks, nail marks, grip bruises on arms and thighs), mental state, intoxication.
3. Genital examination — injuries; **no comment on hymen status as 'habituated to sex'**; **the two-finger (per-vaginal) test is banned** (*Lillu v. State of Haryana*, 2013; *State of Jharkhand v. Shailendra Kumar Rai*, 2022 — doing it is misconduct).
4. Evidence — clothes (dried, packed separately in paper), swabs (vaginal, anal, oral, skin, bite marks), nail scrapings, pubic hair combing, blood and urine for alcohol / drugs, blood for DNA; chain of custody.
5. Treatment — injuries, **emergency contraception** (within 72–120 hours), **post-exposure prophylaxis** for HIV (within 72 hours), STI prophylaxis, hepatitis B and tetanus vaccination, psychological support.
6. Opinion — the doctor records findings and whether they are consistent with the history; **'rape' is a legal conclusion, not a medical diagnosis**; absence of injuries does not rule out sexual assault.

### 4.4 POCSO Act, 2012

{box("law", """**Protection of Children from Sexual Offences Act, 2012 (amended 2019)** — child = anyone **below 18**, boy or girl.
- Offences: penetrative sexual assault (s. 3–4), aggravated penetrative sexual assault (s. 5–6; death penalty possible after 2019), sexual assault (s. 7–8), aggravated sexual assault (s. 9–10), sexual harassment (s. 11–12), child pornography (s. 13–15).
- **Mandatory reporting** — anyone, including a doctor, who knows or suspects an offence must report to the Special Juvenile Police Unit or local police (s. 19); failure to report is punishable (s. 21).
- **Medical examination** (s. 27) — even before an FIR; a girl examined by a woman doctor; in the presence of a parent or a person the child trusts.
- Child-friendly procedures, special courts, in-camera trial, no disclosure of the child's identity; trial to be completed within one year.
- Consent of a child is **legally irrelevant**.""")}
""",
    infographic=infog(
        "Rape: **BNS 63** (IPC 375) · punishment 64 · <16 / <12 → 65 · gang rape 70",
        "Survivor: treat free (BNSS 397) · consent · exam ≤24 h · report ≤7 d (BNSS 184)",
        "No two-finger test · EC + PEP within 72 h · 'rape' = legal conclusion",
        "POCSO: <18, gender-neutral · s.19 mandatory reporting · s.27 medical exam"),
    clinical="""
**Practical:** a separate, private examination room; a female attendant; a sexual-assault evidence kit; standard proforma; written consent; photographs only with consent; never blame or question the survivor's character; arrange counselling and follow-up (HIV and pregnancy tests at 6 weeks and 3 months).""",
    exam=dict(
        weight="Sexual offences (term 3) — about 2 lecture hours but very frequently asked: definition of rape, examination of the victim and POCSO each make a 5-mark note.",
        long=["Define rape as per the Bharatiya Nyaya Sanhita. Describe the medico-legal examination of a rape survivor and the evidence to be collected."],
        short=["POCSO Act, 2012", "Duties of a doctor in a case of sexual assault", "Two-finger test — legal position", "Examination of the accused of rape"],
        viva=["New section defining rape?", "Within how many days must the survivor's medical report reach the police?", "Age of a child under POCSO?", "Which section of POCSO makes reporting mandatory?"],
    ),
    mistakes=[
        "Writing 'IPC 375/376' alone for current cases — BNS ss. 63–64.",
        "Concluding 'no evidence of rape' because there are no genital injuries. Many survivors have none.",
    ],
    q=[
        ("Rape की परिभाषा — नया section", ["BNS 63", "BNS 64", "BNS 70", "BNS 80"], 0, "पूर्व IPC 375"),
        ("POCSO में mandatory reporting", ["s. 19", "s. 27", "s. 5", "s. 42"], 0, "Failure — s. 21"),
        ("Survivor की medical report IO को कितने दिनों में?", ["7", "24", "30", "3"], 0, "BNSS 184"),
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
SET3 = [
    ("सुश्रुत के अनुसार क्षीण और अहितसेवी का दूषी विष", "असाध्य", ["साध्य", "याप्य", "सुखसाध्य"], "दूषीविषमसाध्यं तु क्षीणस्याहितसेविनः — सु. क. २/५५।", N[13]),
    ("Hanging और strangulation में अन्तर — strangulation का ligature mark", "Horizontal, continuous, thyroid के नीचे/स्तर पर", ["Oblique, गाँठ पर gap", "केवल ठुड्डी के नीचे", "कोई mark नहीं"], "Hanging में oblique और non-continuous।", N[14]),
    ("चरक के अनुसार दूषित वस्त्र-अलङ्कार से त्वचा पर", "कण्डू, कोठ, पिडका, शोथ", ["केवल ज्वर", "हिक्का", "अतिसार"], "च. चि. २३/११८।", N[15]),
    ("दूषीविषारि अगद देने से पहले", "स्वेदन तथा ऊर्ध्व-अधः शोधन", ["लङ्घन मात्र", "रक्तमोक्षण", "नस्य"], "दूषीविषार्तं सुस्विन्नमूर्ध्वं चाधश्च शोधितम् — सु. क. २/५०।", N[16]),
    ("एकसर गण किसका है?", "सुश्रुत (कल्प ५)", ["चरक (सूत्र ४)", "वाग्भट", "शार्ङ्गधर"], "सु. क. ५/८६।", N[16]),
    ("चरक के अनुसार ओज का गुण", "प्रसन्न", ["विशद", "आशु", "तीक्ष्ण"], "च. चि. २४/३१।", N[17]),
    ("मदात्यय की चिकित्सा का क्रम (चरक)", "कफ-स्थान से आरम्भ", ["वात से आरम्भ", "केवल पित्त", "रक्तमोक्षण पहले"], "कफस्थानानुपूर्व्या च क्रिया कार्या मदात्यये — च. चि. २४/१०८।", N[17]),
    ("Itai-itai रोग का कारण", "Cadmium", ["Mercury", "Arsenic", "Lead"], "जापान; अस्थि-पीड़ा, वृक्क-क्षति।", N[25]),
    ("धत्तूर विषाक्तता में आँख की पुतली", "फैली हुई (mydriasis)", ["सिकुड़ी (pin-point)", "सामान्य", "असमान"], "Anticholinergic — atropine-जैसा।", N[29]),
    ("लाङ्गली (Gloriosa) का विषैला तत्त्व", "Colchicine", ["Abrin", "Aconitine", "Cerberin"], "कन्द; बहु-अंग विफलता, बाद में alopecia।", N[29]),
]
SET4 = [
    ("IPC, CrPC और IEA के स्थान पर नए कानून कब से लागू?", "1 जुलाई 2024", ["1 जनवरी 2024", "26 जनवरी 2025", "15 अगस्त 2023"], "BNS, BNSS, BSA 2023।", N[19]),
    ("चरक के अनुसार असाध्य रोगी के प्रति वैद्य की वृत्ति", "उपेक्षा", ["मैत्री", "प्रीति", "कारुण्य"], "मैत्री कारुण्यमार्तेषु शक्ये प्रीतिरुपेक्षणम् — च. सू. ९/२६।", N[20]),
    ("Res ipsa loquitur का अर्थ", "वस्तु स्वयं बोलती है", ["मरीज़ की गलती", "चिकित्सक की प्रतिरक्षा", "निर्णय में त्रुटि"], "उदा. पेट में छूटा swab।", N[20]),
    ("Consumer Protection Act 2019 — District Commission की सीमा", "₹50 लाख तक", ["₹1 करोड़ तक", "₹20 लाख तक", "₹2 करोड़ तक"], "State: ₹50 लाख–₹2 करोड़; National: ₹2 करोड़ से अधिक।", N[20]),
    ("Death sentence की पुष्टि कौन करता है?", "High Court", ["Sessions Court", "CJM", "Supreme Court अनिवार्यतः"], "BNSS — Sessions Judge द्वारा दी गई मृत्युदण्ड।", N[21]),
    ("Expert opinion — BSA section", "39", ["26", "63", "118"], "पूर्व IEA 45।", N[21]),
    ("5 दिन पुराने bruise का सामान्य रंग", "हरा", ["लाल", "पीला", "सामान्य त्वचा"], "लाल → नीला → हरा (4–5 दिन) → पीला (7–10 दिन)।", N[22]),
    ("MTP (2021): 24 सप्ताह के बाद गर्भपात किस आधार पर?", "Substantial foetal abnormality, Medical Board के निर्णय से", ["केवल माँ की इच्छा", "दो RMP की राय", "Contraception failure"], "Medical Board।", N[23]),
    ("Rigor mortis सबसे पहले किस बाहरी मांसपेशी-समूह में दिखता है?", "पलकें (eyelids)", ["पैर", "हाथ की उँगलियाँ", "धड़"], "Nysten's rule — ऊपर से नीचे।", N[24]),
    ("POCSO में 'बालक' की आयु", "18 वर्ष से कम", ["16 वर्ष से कम", "14 वर्ष से कम", "12 वर्ष से कम"], "Gender-neutral।", N[30]),
]
SETS = [
    ("at.agada-tantra.set-3", "अगद तन्त्र — अभ्यास सेट 3: विष उपद्रव, श्वासावरोध, त्वक् विष, अगद योग, मद्य, पर्यावरण, स्थावर विष (AaptaKosha editorial)", SET3),
    ("at.agada-tantra.set-4", "विधि वैद्यक — अभ्यास सेट 4: नए आपराधिक कानून, वैद्य सद्वृत्त, न्याय प्रक्रिया, आघात, गर्भपात, मृत्यु, यौन अपराध (AaptaKosha editorial)", SET4),
]
SET_OF = {13: 0, 14: 0, 15: 0, 16: 0, 17: 0, 18: 0, 25: 0, 29: 0}

LINKS = {
    "y2-at1-5": [N[13]],
    "y2-at1-6": [N[14]],
    "y2-at1-7": [N[15]],
    "y2-at1-8": [N[16]],
    "y2-at1-11": [N[17]],
    "y2-at1-12": [N[18]],
    "y2-at1-13": [N[19], N[20], SETS[1][0]],
    "y2-at1-14": [N[21], N[22]],
    "y2-at1-15": [N[23], N[24]],
    "y2-at1-16": [N[25], N[26]],
    "y2-at1-17": [N[27]],
    "y2-at1-18": [N[28]],
    "y2-at1-19": [N[29], SETS[0][0]],
    "y2-at1-20": [N[30]],
}


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        set_id = SETS[SET_OF.get(spec["n"], 1)][0]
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
