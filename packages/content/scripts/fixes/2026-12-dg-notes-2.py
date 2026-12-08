#!/usr/bin/env python3
"""AyUG-DG (Dravyaguna Vijnana) Paper I study notes 13-20 + MCQ set 3.

Covers the y2 Paper I units that had no content after the first DG batch:
y2-dg1-11 (general pharmacology, two notes), 16 (GCP, conservation, RET plants),
18 (aqueous / alcoholic extracts), 19 (ADR, pharmacovigilance), 20 (NMPB, CCRAS, API,
GCTM, PCIM&H), 21 (Vrikshayurveda, ethno-medicine), 22 (network pharmacology,
bioinformatics). Units 16 and 21 also link the Dravya cards (dravya.starter).

Shlokas are quoted verbatim (whitespace only) from the samhita files in this repo:
चरक सूत्र १ and शार्ङ्गधर मध्यम १; their Hindi अनुवाद is the repo's (realigned 8 Dec 2026).
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-dg-notes-2.py
"""
import json, os, random

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SAM = os.path.join(DATA, "samhita")
FILES = {
    "ca1": os.path.join(SAM, "charaka", "charaka.sutra.01.json"),
    "sm1": os.path.join(SAM, "sarangadhara", "sarangadhara.madhyama.01.json"),
}
REFP = {"ca1": "च. सू. १", "sm1": "शा. सं. म. ख. १"}
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
_cache = {}


def verse(src, label):
    if src not in _cache:
        _cache[src] = {v["label"]: v for v in json.load(open(FILES[src], encoding="utf8"))["verses"]}
    v = _cache[src][str(label)]
    return " ".join(v["sanskrit"].split()), v.get("anuvad_hi")


def shloka(src, labels, anuvad=None):
    labels = labels if isinstance(labels, list) else [labels]
    texts, anus = [], []
    for l in labels:
        t, a = verse(src, l)
        texts.append(t)
        anus.append(a)
    rng = str(labels[0]) if len(labels) == 1 else f"{labels[0]}–{labels[-1]}"
    ref = f"{REFP[src]}/{rng}".translate(DIGITS)
    hindi = anuvad or " ".join(a for a in anus if a)
    assert hindi, (src, labels)
    return "\n".join([f"> 📜 **SHLOKA** — {ref}", ">"] + [f"> {t}" for t in texts] + [">", f"> **अनुवाद:** {hindi}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


def infog(*lines):
    return "\n".join(["> 🔑 **KEY** — text infographic (drawn version pending)", ">"] + [f"> {l}" for l in lines])


HEADER = """**NCISM subject:** AyUG-DG — Dravyaguna Vijnana · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता and शार्ङ्गधर संहिता (texts in this app); everything else is AaptaKosha's own writing. Modern drug names are for learning pharmacology, not for self-medication."""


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


def note(s):
    md = [f"# Dravyaguna, Note {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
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
    return f"note.dg.{s['n']:02d}-{s['slug']}", "\n".join(md)


NOTES = []

# ------------------------------------------------------------ 13 general pharmacology principles
NOTES.append(dict(
    n=13, slug="general-pharmacology-principles-pk-pd", samhita="charaka.sutra.01", dravya=False,
    title="सामान्य भेषज-विज्ञान के सिद्धान्त — Principles of general pharmacology (drug, dose, routes, pharmacokinetics, pharmacodynamics)",
    unit="Paper I · Unit 11 — Principles of General Pharmacology (part 1 of 2) · 15 lecture hours · term 3",
    glance="""
Pharmacology is the science of drugs and their interaction with living systems; it has two halves — pharmacokinetics (what the body does to the drug: absorption, distribution, metabolism, excretion — ADME) and pharmacodynamics (what the drug does to the body: mechanism and effect).
चरक's warning that an unknown drug is like poison, a weapon, fire or lightning — and a well-known one like nectar — is the first principle of pharmacology: know the drug, its dose and its patient.
Dose depends on age, weight, disease, route and the patient's metabolism; the dose-response curve and therapeutic index describe how safe the gap between effect and toxicity is.
Routes range from oral and sublingual to parenteral, inhalational and topical; bioavailability is the fraction that reaches the circulation unchanged.
Most drugs act on receptors (agonists, antagonists), enzymes, ion channels or transporters.""",
    objectives=[
        "Define pharmacology, drug, pharmacokinetics and pharmacodynamics.",
        "List dosage forms and routes of administration with their merits and demerits.",
        "Describe absorption, distribution, metabolism (phase I and II) and excretion of drugs.",
        "Explain bioavailability, half-life, first-pass metabolism, steady state and therapeutic index.",
        "Describe mechanisms of drug action (receptor, enzyme, ion channel, transporter) and factors modifying drug action.",
        "Relate these to चरक's principles of drug knowledge and individualised dosing.",
    ],
    terms=[
        ("भेषज / औषध", "drug, medicine", "च. सू. १/१२४–१२५"),
        ("मात्रा", "dose", "च. सू. ५; शा. पू. १"),
        ("योग", "proper combination and use", "च. सू. १/१२३, १२६"),
        ("अनुपान", "vehicle taken with or after the drug", "शा. म. ख. (general)"),
        ("भेषज काल", "time of drug administration", "शा. पू. २ (term)"),
        ("नामरूपगुण", "name, form and properties — the three ways to know a drug", "च. सू. १/१२५"),
    ],
    core=f"""
### 4.1 The first principle — know the drug

{shloka("ca1", ["124", "125"])}

{shloka("ca1", "123")}

{box("key", "चरक's three-fold knowledge (नाम, रूप, गुण) + correct **योग** for each **पुरुष**, **देश** and **काल** = modern pharmacology's *identity · pharmacodynamics · individualised dosing*.")}

### 4.2 Drug, dosage form, route

- **Drug** (WHO): any substance or product used or intended to be used to modify or explore physiological systems or pathological states for the benefit of the recipient.
- **Dosage forms:** solid (tablet, capsule, powder — चूर्ण, वटी), liquid (syrup, solution — क्वाथ, आसव), semisolid (ointment, cream — लेप, घृत), gaseous (inhalers — धूम).
- **Routes:**

| Route | Merits | Demerits |
|---|---|---|
| Oral | safe, cheap, self-administered | slow, first-pass metabolism, needs cooperation |
| Sublingual / buccal | rapid, bypasses liver | only small, lipid-soluble doses (e.g. nitroglycerin) |
| Rectal | in vomiting, unconscious; partly bypasses liver | irregular absorption (cf. बस्ति) |
| Intravenous | 100% bioavailability, immediate | risk of infection, embolism, irreversibility |
| Intramuscular / subcutaneous | depot possible | pain, abscess |
| Inhalational | direct to lungs (bronchodilators, anaesthetics) | technique-dependent (cf. धूमपान, नस्य) |
| Topical / transdermal | local action, steady release (patches) | skin irritation |

### 4.3 Pharmacokinetics (ADME)

- **Absorption** — passive diffusion of the un-ionised, lipid-soluble form; weak acids absorbed better in the stomach, weak bases in the intestine. **Bioavailability** = fraction of unchanged drug reaching circulation (IV = 100%). **First-pass metabolism** — drug absorbed from the gut is partly destroyed in the gut wall and liver before reaching the circulation (morphine, propranolol, nitroglycerin orally).
- **Distribution** — volume of distribution (Vd); plasma-protein binding (albumin binds acidic drugs); blood–brain and placental barriers.
- **Metabolism (biotransformation)** — mainly liver; **phase I** (oxidation, reduction, hydrolysis — cytochrome P450 enzymes) and **phase II** (conjugation — glucuronidation, sulphation, acetylation); enzyme inducers (rifampicin, phenytoin, alcohol in chronic use) and inhibitors (ketoconazole, erythromycin, grapefruit juice) cause drug interactions. Some herbs act here too (St John's wort is a known inducer).
- **Excretion** — kidney (filtration, secretion, reabsorption), bile, lungs, milk, sweat.
- **Kinetics:** first-order (constant fraction per unit time — most drugs) vs zero-order (constant amount — alcohol, high-dose phenytoin). **Half-life** (t½) — time for plasma concentration to fall by half; steady state reached after about **4–5 half-lives**.

### 4.4 Pharmacodynamics

- **Mechanisms:** receptors (agonist, partial agonist, antagonist, inverse agonist), enzymes (aspirin inhibits COX), ion channels (local anaesthetics block Na⁺ channels), transporters (digoxin inhibits Na⁺/K⁺-ATPase), physical / chemical actions (antacids, osmotic purgatives).
- **Receptor families:** ligand-gated ion channels, G-protein-coupled receptors, enzyme-linked (kinase) receptors, nuclear receptors (steroids, thyroid hormone).
- **Dose–response:** potency (dose needed) vs efficacy (maximum effect). **Therapeutic index** = TD50 / ED50 (or LD50 / ED50) — narrow in digoxin, lithium, warfarin, theophylline.
- **Factors modifying drug action:** age, body weight, sex, pregnancy, genetics (pharmacogenetics — slow acetylators), disease (liver, kidney), route, time of administration, tolerance, drug interactions, placebo effect — cf. चरक's दश-विध परीक्ष्य (प्रकृति, सार, सात्म्य, वय, बल, देश, काल …).

### 4.5 Bioavailability and the classical idea of अनुपान

अनुपान (vehicle) can change absorption and direction of action — honey, ghee, warm water, milk. Modern parallels: fat improves the absorption of lipophilic constituents (curcumin with fat and piperine; ghee-based घृत preparations); piperine (पिप्पली, मरिच) inhibits drug-metabolising enzymes and raises bioavailability of several drugs.
""",
    infographic=infog(
        "Drug in → **A**bsorption → **D**istribution → **M**etabolism (phase I, II) → **E**xcretion  = PK",
        "Drug on target (receptor · enzyme · channel · transporter) → effect  = PD",
        "Steady state ≈ 4–5 half-lives · Therapeutic index = TD50/ED50",
        "चरक: नाम + रूप + गुण → योग for each पुरुष, देश, काल"),
    clinical="""
**Practical pharmacology for the Ayurveda physician:** many patients take modern drugs with Ayurvedic preparations. Watch narrow-therapeutic-index drugs (warfarin, digoxin, lithium, antiepileptics, immunosuppressants); herbs with antiplatelet effects (e.g. garlic, ginger, turmeric in high doses) with anticoagulants; hypoglycaemic herbs with insulin or oral antidiabetics; piperine-containing formulations changing blood levels of other drugs. Record everything the patient takes.""",
    exam=dict(
        weight="Unit 11 is the heaviest Paper I unit (15 lecture hours) and carries both SAQ and LAQ in the NCISM blueprint. Pharmacokinetics (ADME), routes and mechanisms of drug action are core questions.",
        long=["Define pharmacokinetics. Describe the absorption, distribution, metabolism and excretion of drugs.", "Describe the mechanisms of drug action with examples."],
        short=["Routes of drug administration", "First-pass metabolism", "Bioavailability", "Therapeutic index", "Factors modifying drug action", "चरक's principle of knowing a drug (च. सू. १/१२४–१२६)"],
        viva=["What is half-life?", "Bioavailability by the IV route?", "Name a phase II reaction.", "Which spice alkaloid enhances bioavailability?"],
    ),
    mistakes=[
        "Equating potency with efficacy. A more potent drug acts at a lower dose; a more efficacious one gives a bigger maximum effect.",
        "Assuming herbal = no interaction. Herbs are metabolised by the same enzymes and can change other drugs' levels.",
    ],
    q=[
        ("Intravenous route में bioavailability", ["100%", "50%", "शून्य", "First-pass पर निर्भर"], 0, "सीधे परिसंचरण में"),
        ("Steady state लगभग कितने half-lives में?", ["4–5", "1", "10", "20"], 0, "First-order kinetics"),
        ("'तथौषधमविज्ञातं विज्ञातममृतं यथा' — सन्दर्भ", ["च. सू. १/१२४", "च. सू. २६/१३", "शा. पू. ४/१", "च. सू. ९/६"], 0, "अज्ञात औषध विष-तुल्य, ज्ञात अमृत-तुल्य"),
    ],
))

# ------------------------------------------------------------ 14 systemic pharmacology
NOTES.append(dict(
    n=14, slug="systemic-pharmacology-drug-groups", samhita=None, dravya=True,
    title="तन्त्र-अनुसार औषध वर्ग — Systemic pharmacology: major drug groups with Ayurvedic parallels",
    unit="Paper I · Unit 11 — Principles of General Pharmacology (part 2 of 2: drugs acting on systems) · term 3",
    glance="""
The NCISM syllabus asks for the definition, mode of action, types and examples of modern drug groups acting on each body system — CNS, peripheral nerves, autacoids, respiration, heart and vessels, kidney, blood, gut, infections, hormones, and miscellaneous agents.
For each group learn one mechanism and two or three prototype drugs; the table below is built for that.
Many groups have a classical parallel — a कर्म (action) of Dravyaguna and a plant on the Dravya cards — e.g. hypotensive सर्पगन्धा (reserpine), bronchodilator-expectorant वासा (vasicine), hepatoprotective कटुकी.
A parallel is a teaching bridge, not an equivalence: plant drugs are multi-constituent and their evidence differs from that of single molecules.
Use this note with the Dravya cards (🌿 button below) for the plants named.""",
    objectives=[
        "Classify drugs acting on CNS, peripheral nervous system, autacoids, respiratory, cardiovascular, renal, haematological and gastrointestinal systems, with prototypes and mechanisms.",
        "Classify antimicrobials (antibiotics, antitubercular, antifungal, antiviral, antimalarial, anthelmintic).",
        "Classify hormones and related drugs (thyroid, insulin and oral antidiabetics, contraceptives, uterine stimulants and relaxants).",
        "Name antiseptics, disinfectants, vaccines, vitamins and IV fluids in use.",
        "Correlate each group with the relevant Dravyaguna कर्म and representative dravya.",
    ],
    terms=[
        ("निद्राजनन", "sleep-inducing", "textbook कर्म"),
        ("वेदनास्थापन", "analgesic", "च. सू. ४"),
        ("श्वासहर / कासहर", "anti-asthmatic / antitussive", "च. सू. ४"),
        ("हृद्य", "cardio-tonic", "च. सू. ४"),
        ("मूत्रविरेचनीय", "diuretic", "च. सू. ४"),
        ("छर्दिनिग्रहण", "anti-emetic", "च. सू. ४"),
        ("पुरीषसंग्रहणीय", "antidiarrhoeal (stool-binding)", "च. सू. ४"),
        ("क्रिमिघ्न", "anthelmintic", "च. सू. ४"),
        ("ज्वरहर", "antipyretic", "च. सू. ४"),
        ("प्रजास्थापन", "maintaining pregnancy", "च. सू. ४"),
    ],
    core="""
### 4.1 Nervous system and autacoids

| Group | Mechanism (one line) | Prototype drugs | Classical कर्म · dravya card |
|---|---|---|---|
| General anaesthetics | depress CNS reversibly | propofol, ketamine, isoflurane | — |
| Sedative-hypnotics | enhance GABA-A | diazepam, lorazepam, zolpidem | निद्राजनन · जटामांसी |
| Antiepileptics | Na⁺ channel block / GABA ↑ | phenytoin, valproate, carbamazepine, levetiracetam | मेध्य · ब्राह्मी, वचा (research) |
| Antiparkinsonian | dopamine ↑ | levodopa + carbidopa, pramipexole | कपिकच्छू (natural L-DOPA) |
| Antidepressants | 5-HT / NA reuptake inhibition | fluoxetine, sertraline, amitriptyline | — |
| Anti-anxiety | GABA-A, 5-HT1A | alprazolam, buspirone | मेध्य · शङ्खपुष्पी, अश्वगन्धा |
| Opioid analgesics | μ-receptor agonists | morphine, tramadol; antagonist naloxone | वेदनास्थापन |
| Skeletal muscle relaxants | neuromuscular block or central | succinylcholine, vecuronium; baclofen | — |
| Local anaesthetics | Na⁺ channel block | lidocaine, bupivacaine | — |
| NSAIDs, antipyretic analgesics | COX inhibition → prostaglandins ↓ | aspirin, ibuprofen, diclofenac, paracetamol | शोथहर, वेदनास्थापन · हरिद्रा, गुग्गुलु, शल्लकी |

### 4.2 Respiratory, cardiovascular, renal, blood

| Group | Mechanism | Prototypes | Classical · dravya card |
|---|---|---|---|
| Bronchodilators | β2 agonism, antimuscarinic, PDE inhibition | salbutamol, ipratropium, theophylline | श्वासहर · वासा |
| Inhaled steroids / aerosols | anti-inflammatory | budesonide, fluticasone | — |
| Expectorants, antitussives | thin mucus / suppress cough centre | guaifenesin, bromhexine; dextromethorphan, codeine | कासहर · वासा, यष्टिमधु, पिप्पली |
| Antihypertensives | ACE-I, ARB, CCB, diuretic, β-blocker | enalapril, losartan, amlodipine, chlorthalidone, atenolol | सर्पगन्धा (reserpine), अर्जुन |
| Antianginal | nitrates, β-blockers, CCB | nitroglycerin, isosorbide, metoprolol | हृद्य · अर्जुन |
| Diuretics | loop, thiazide, K⁺-sparing, osmotic | furosemide, hydrochlorothiazide, spironolactone, mannitol | मूत्रविरेचनीय · गोक्षुर, पुनर्नवा |
| Haematinics | replace iron, B12, folate | ferrous sulphate, cyanocobalamin, folic acid | (मण्डूर, लौह — Rasashastra) |
| Coagulants / anticoagulants | vitamin K; heparin (antithrombin), warfarin (vit K antagonist), DOACs | vitamin K, heparin, warfarin, apixaban | शोणितस्थापन · लोध्र |
| Hypolipidaemics | HMG-CoA reductase inhibition | atorvastatin, rosuvastatin; fenofibrate | लेखनीय · गुग्गुलु |

### 4.3 Gastrointestinal

| Group | Prototypes | Classical · dravya card |
|---|---|---|
| Antacids, H2 blockers, PPIs | aluminium/magnesium hydroxide; ranitidine (withdrawn in many markets), famotidine; omeprazole, pantoprazole | अम्लपित्तहर · यष्टिमधु, आमलकी |
| Carminatives, digestants | dill oil, pancreatin | दीपन-पाचन · शुण्ठी, धान्यक, हिङ्गु |
| Antiemetics | ondansetron (5-HT3), domperidone, metoclopramide (D2) | छर्दिनिग्रहण · शुण्ठी, एला |
| Laxatives | bulk (ispaghula), osmotic (lactulose), stimulant (senna, bisacodyl) | विरेचन · त्रिवृत्, आरग्वध, हरीतकी, एरण्ड |
| Antidiarrhoeals | ORS, loperamide, racecadotril | पुरीषसंग्रहणीय · कुटज, बिल्व |
| Hepatoprotectives | ursodeoxycholic acid, silymarin | कटुकी, भूम्यामलकी, गुडूची |

### 4.4 Antimicrobials

| Group | Prototypes |
|---|---|
| Antibiotics | β-lactams (amoxicillin, ceftriaxone), macrolides (azithromycin), fluoroquinolones (ciprofloxacin), aminoglycosides (gentamicin), tetracyclines (doxycycline) |
| Antitubercular | isoniazid, rifampicin, pyrazinamide, ethambutol (first line) |
| Antifungal | fluconazole, amphotericin B, terbinafine, clotrimazole |
| Antiviral | acyclovir, oseltamivir, antiretrovirals (tenofovir, dolutegravir) |
| Antimalarial | artemisinin combinations (artesunate), chloroquine, primaquine (artemisinin is from *Artemisia annua*) |
| Anthelmintic | albendazole, mebendazole, ivermectin, praziquantel · क्रिमिघ्न · विडङ्ग |

### 4.5 Hormones and miscellaneous

- **Thyroid:** levothyroxine; antithyroid — carbimazole, propylthiouracil.
- **Diabetes:** insulin (rapid, short, intermediate, long-acting); oral — metformin, sulfonylureas, DPP-4 inhibitors, SGLT2 inhibitors. Classical: प्रमेहघ्न — हरिद्रा, आमलकी, गुडूची, मेषशृङ्गी.
- **Hormonal contraceptives:** combined oral pill, progestin-only, emergency (levonorgestrel).
- **Uterine stimulants:** oxytocin, misoprostol, methylergometrine; **relaxants (tocolytics):** nifedipine, terbutaline, atosiban. Classical: प्रजास्थापन; uterine tonic अशोक.
- **Antiseptics / disinfectants:** alcohol, povidone-iodine, chlorhexidine, hydrogen peroxide, bleach; classical धूपन, निम्ब.
- **Vaccines:** live attenuated (MR, BCG, oral polio), killed / inactivated, toxoid (tetanus), subunit / recombinant (hepatitis B), mRNA.
- **Vitamins:** fat-soluble A, D, E, K; water-soluble B complex, C.
- **Water imbalance and IV fluids:** crystalloids (normal saline, Ringer's lactate, dextrose), colloids; ORS for oral rehydration.
""",
    infographic=infog(
        "CNS · PNS · Autacoids · Resp · CVS · Kidney · Blood · GIT · Microbes · Hormones · Misc",
        "Each group → 1 mechanism + 2–3 prototypes",
        "Bridge: कर्म (च. सू. ४ महाकषाय) → dravya card (सर्पगन्धा · वासा · कटुकी · कुटज · विडङ्ग · अर्जुन …)"),
    clinical="""
**Single molecules from Indian plants that changed medicine:** reserpine (सर्पगन्धा), artemisinin (Chinese *qinghao*, a parallel story), vincristine (periwinkle), morphine (अहिफेन), atropine (धत्तूर family), digoxin (foxglove), colchicine (Gloriosa / Colchicum), forskolin (*Coleus*), guggulsterones (गुग्गुलु). A plant's classical कर्म often predicts where its active molecule acts.""",
    exam=dict(
        weight="Systemic pharmacology carries MCQs and SAQs in the Paper I blueprint (topic 11 is listed twice under SAQ). Expect 'classify antihypertensives / antidiabetics with examples' style questions.",
        long=["Classify drugs acting on the cardiovascular system with their mechanism of action and examples. Add a note on Ayurvedic drugs with similar action."],
        short=["Classification of antidiabetic drugs", "NSAIDs — mechanism and adverse effects", "Bronchodilators", "Diuretics", "Anthelmintics"],
        viva=["Mechanism of omeprazole?", "Antidote to heparin? (protamine)", "Natural source of L-DOPA?", "Which plant gives reserpine?"],
    ),
    mistakes=[
        "Writing a herb as the 'Ayurvedic equivalent' of a modern drug. Say 'has a comparable action' and give the evidence level.",
        "Mixing up potency of diuretics: loop diuretics (furosemide) are high-ceiling; thiazides are moderate; K⁺-sparing are weak.",
    ],
    q=[
        ("Reserpine किस द्रव्य से?", ["सर्पगन्धा", "अर्जुन", "जटामांसी", "ब्राह्मी"], 0, "Rauvolfia serpentina — antihypertensive"),
        ("NSAIDs का मुख्य mechanism", ["COX inhibition", "GABA-A enhancement", "Na⁺ channel block", "β2 agonism"], 0, "Prostaglandin संश्लेषण ↓"),
        ("Natural L-DOPA का स्रोत", ["कपिकच्छू", "वासा", "गुग्गुलु", "कुटज"], 0, "Mucuna pruriens — Parkinsonism"),
    ],
))

# ------------------------------------------------------------ 15 GCP, seed bank, conservation, RET
NOTES.append(dict(
    n=15, slug="gacp-seed-bank-conservation-ret-plants", samhita="charaka.sutra.01", dravya=True,
    title="औषध-पादप संरक्षण — Good cultivation practices, seed banks, conservation and RET medicinal plants",
    unit="Paper I · Unit 16 — GCP, seed bank, conservation of medicinal plants, knowledge about RET plants · term 3",
    glance="""
Over 90% of the raw herbs used by the Ayurveda industry still come from the wild, so over-harvesting has pushed several classical drugs into the Rare, Endangered and Threatened (RET) category.
Good Agricultural and Collection Practices (GACP — WHO 2003; NMPB's Indian guidelines) set standards for seed, soil, water, manuring, harvest, drying and storage, so that cultivated drugs are safe and of known quality.
Conservation is **in-situ** (in the natural habitat — Medicinal Plant Conservation Areas, sacred groves, protected areas) and **ex-situ** (outside — herbal gardens, seed banks, gene banks, tissue culture).
Seed banks store seeds dry and cold for decades; the National Gene Bank at NBPGR, New Delhi, stores seeds at –18 °C.
Plants such as जटामांसी, कुटकी, गुग्गुलु, अतिविषा, सर्पगन्धा and कुष्ठ are protected by the IUCN Red List and CITES and need substitutes or cultivation.""",
    objectives=[
        "Explain the need for cultivation of medicinal plants and the main steps of Good Agricultural / Cultivation Practices.",
        "Distinguish in-situ and ex-situ conservation with Indian examples.",
        "Describe seed banks, gene banks and tissue culture in conservation.",
        "Define RET plants with IUCN categories and CITES appendices, and name important Ayurvedic RET plants.",
        "Relate classical rules of collection (शार्ङ्गधर, चरक) to modern GACP.",
    ],
    terms=[
        ("ओषधि", "herb that dies after fruiting", "च. सू. १/७२"),
        ("वनवासी", "forest dweller", "च. सू. १/१२०"),
        ("सङ्ग्रहण", "collection of drugs", "शा. पू. १; सु. सू. ३७"),
        ("प्रशस्त भूमि", "approved soil for medicinal plants", "सु. सू. ३७ (term)"),
        ("अभाव प्रतिनिधि", "substitute when a drug is unavailable", "भावप्रकाश"),
    ],
    core="""
### 4.1 Why cultivate?

Demand from industry, export and home use far exceeds sustainable wild supply; wild collection also gives variable quality, adulteration and destructive harvesting (whole roots and rhizomes — जटामांसी, कुटकी, अतिविषा; bark girdling — अशोक, अर्जुन).

### 4.2 Good Agricultural (Cultivation) and Collection Practices

| Step | Requirement |
|---|---|
| Identification | correct botanical identity, authenticated seed or planting material, voucher specimen |
| Site and soil | suitable agro-climate; soil and water free from heavy metals, pesticides and sewage; classical प्रशस्त भूमि idea |
| Propagation | seeds, cuttings, tissue-culture plantlets from known sources |
| Manuring and pest control | organic manure preferred; pesticides only as permitted and recorded |
| Harvest | right plant part, right age and season (active constituent peak), non-destructive methods |
| Post-harvest | cleaning, drying in shade or controlled drier, grading, packing, labelled storage |
| Documentation | records of every step for traceability (batch, field, date) |

Guidelines: **WHO GACP for medicinal plants (2003)**; **NMPB Good Agricultural Practices and Good Field Collection Practices** for India; **voluntary certification scheme for medicinal plant produce** (NMPB with the Quality Council of India).

### 4.3 Conservation

- **In-situ:** biosphere reserves, national parks and sanctuaries; **Medicinal Plant Conservation Areas (MPCAs)** — first set up in Kerala, Karnataka and Tamil Nadu; **sacred groves** (देवराई, कावु, sarna) protected by communities.
- **Ex-situ:** herbal and botanical gardens, **seed banks**, field gene banks, **in-vitro (tissue culture) banks**, **cryopreservation** (–196 °C in liquid nitrogen for recalcitrant seeds and tissues), DNA banks.
- **Seed bank:** seeds dried to about 5% moisture and stored at about –18 °C (long term); viability tested periodically; India's **National Gene Bank, NBPGR, New Delhi**; global — Svalbard Global Seed Vault (Norway).
- **Legal:** Biological Diversity Act, 2002 (amended 2023; access and benefit sharing through the National Biodiversity Authority); Wild Life (Protection) Act, 1972 Schedule (specified plants); Forest Acts; export restrictions on wild-collected plants.

### 4.4 RET plants

**IUCN Red List categories:** Extinct, Extinct in the Wild, **Critically Endangered (CR)**, **Endangered (EN)**, **Vulnerable (VU)** — the three threatened categories — Near Threatened, Least Concern, Data Deficient. **CITES** (Convention on International Trade in Endangered Species): **Appendix I** — trade banned (e.g. कुष्ठ *Saussurea costus*); **Appendix II** — trade regulated by permits (e.g. सर्पगन्धा, जटामांसी, कुटकी, रक्तचन्दन, *Taxus*).

| Dravya (card) | Botanical name | Threat (teaching summary) | Usual remedy |
|---|---|---|---|
| जटामांसी | *Nardostachys jatamansi* | threatened Himalayan rhizome; CITES II | cultivation, tissue culture |
| कुटकी (katuki card) | *Picrorhiza kurroa* | threatened Himalayan root; CITES II | cultivation in Himachal / Uttarakhand |
| गुग्गुलु | *Commiphora wightii* | threatened by destructive tapping | cultivation, controlled tapping |
| अतिविषा | *Aconitum heterophyllum* | threatened alpine tuber | cultivation, tissue culture |
| सर्पगन्धा | *Rauvolfia serpentina* | threatened in the wild; CITES II | cultivation (widely successful) |
| कुष्ठ | *Saussurea costus* | CITES I | cultivation (Lahaul) |
| रक्तचन्दन | *Pterocarpus santalinus* | endemic to the Eastern Ghats; CITES II | plantation, strict control |
| चन्दन | *Santalum album* | vulnerable from illegal felling | farm forestry |

🌿 Open the **Dravya cards** for जटामांसी, कुटकी, गुग्गुलु, अतिविषा, सर्पगन्धा and चन्दन to revise their रस-गुण-वीर्य-विपाक along with their conservation status. Exact IUCN categories change on reassessment — check the current Red List before an exam answer that needs the category.
""",
    infographic=infog(
        "Wild collection → over-harvest → **RET**",
        "Cultivate: GACP (seed → soil → manure → harvest → dry → store → record)",
        "Conserve: in-situ (MPCA · sacred grove) | ex-situ (garden · seed bank –18 °C · tissue culture · cryo –196 °C)",
        "Protect: IUCN CR/EN/VU · CITES I (ban) / II (permit) · Biological Diversity Act"),
    clinical="""
**For prescribing:** prefer cultivated or certified material; use classical **अभाव प्रतिनिधि** (substitutes — e.g. भावप्रकाश's lists) when a RET drug is unavailable and record it; avoid formulations relying on wild-collected critically endangered drugs when an equivalent exists. Sustainable sourcing is now part of good pharmacy practice.""",
    exam=dict(
        weight="Topic 16 is a 'desirable to know' topic (1 lecture hour) — mostly MCQ: IUCN categories, CITES appendices, seed-bank temperature and names of RET plants.",
        long=["Write about the conservation of medicinal plants. Add a note on RET medicinal plants used in Ayurveda."],
        short=["In-situ vs ex-situ conservation", "Seed bank", "GACP", "CITES"],
        viva=["CITES appendix that bans trade?", "Temperature for long-term seed storage?", "Name two Himalayan RET drugs.", "Where is India's National Gene Bank?"],
    ),
    mistakes=[
        "Calling every scarce drug 'endangered'. Use the IUCN category or CITES listing, or say 'threatened (teaching summary)'.",
        "Mixing GACP (cultivation and collection) with GMP (manufacture, Schedule T).",
    ],
    q=[
        ("CITES Appendix I का अर्थ", ["व्यापार प्रतिबन्धित", "Permit से व्यापार", "कोई नियन्त्रण नहीं", "केवल निर्यात"], 0, "उदा. कुष्ठ (Saussurea costus)"),
        ("Seed bank में दीर्घकालीन भण्डारण तापमान", ["लगभग –18 °C", "+4 °C", "–196 °C", "कमरे का तापमान"], 0, "Cryopreservation में –196 °C"),
        ("Sacred groves किस प्रकार का संरक्षण है?", ["In-situ", "Ex-situ", "Cryopreservation", "Tissue culture"], 0, "प्राकृतिक आवास में"),
    ],
))

# ------------------------------------------------------------ 16 extracts
NOTES.append(dict(
    n=16, slug="aqueous-alcoholic-extracts-techniques", samhita="sarangadhara.madhyama.01", dravya=False,
    title="जलीय और मद्यसारीय सत्त्व — Classification and techniques of aqueous and alcoholic extracts",
    unit="Paper I · Unit 18 — Classifications and techniques of aqueous and alcoholic extracts · term 3",
    glance="""
Extraction separates the active constituents of a drug from its inert bulk using a solvent (menstruum); what is left is the marc.
Ayurveda's पञ्चविध कषाय कल्पना — स्वरस, कल्क, क्वाथ, हिम, फाण्ट — are water-based extraction methods, and आसव-अरिष्ट produce their own alcohol by fermentation.
Modern extracts are classed by solvent (aqueous, hydro-alcoholic, alcoholic, other organic), by consistency (fluid, soft, dry) and by method.
Methods: infusion, decoction, maceration, percolation, Soxhlet (continuous hot), reflux, and newer ultrasound, microwave and supercritical-CO₂ extraction.
The Ayurvedic Pharmacopoeia of India uses water-soluble and alcohol-soluble extractive values as purity standards.""",
    objectives=[
        "Define extraction, menstruum, marc and extract; classify extracts.",
        "Relate पञ्चविध कषाय and आसव-अरिष्ट to modern aqueous and alcoholic extraction.",
        "Describe infusion, decoction, maceration, percolation, Soxhlet and reflux extraction.",
        "Outline modern techniques (ultrasound, microwave, supercritical fluid) and standardisation of extracts.",
        "Explain extractive values in the API.",
    ],
    terms=[
        ("कषाय कल्पना", "primary water-based preparations", "शा. म. ख. १/१"),
        ("स्वरस", "expressed juice", "शा. म. ख. १/२"),
        ("क्वाथ", "decoction", "शा. म. ख. २"),
        ("हिम", "cold infusion", "शा. म. ख. ४ (term)"),
        ("फाण्ट", "hot infusion", "शा. म. ख. ३ (term)"),
        ("आसव / अरिष्ट", "fermented preparations (cold / boiled base)", "शा. म. ख. १०"),
    ],
    core=f"""
### 4.1 The classical base

{shloka("sm1", "1")}

{shloka("sm1", "4")}

| Classical | Solvent and method | Modern parallel |
|---|---|---|
| स्वरस | cell sap by pressing fresh drug | expression |
| कल्क | wet paste | — (whole drug) |
| क्वाथ | boiled in 4–16 times water, reduced | **decoction** |
| हिम | soaked overnight in cold water | **cold infusion / maceration in water** |
| फाण्ट | hot water poured, steeped | **hot infusion** |
| आसव / अरिष्ट | self-generated alcohol (usually about 5–10%) by fermentation | **hydro-alcoholic extraction** |
| घृत / तैल पाक | fat as solvent | lipid extraction |

### 4.2 Classification of extracts

- **By solvent:** aqueous; hydro-alcoholic (e.g. 50% ethanol); alcoholic (ethanol, methanol); other organic solvents (hexane for oils, chloroform, ethyl acetate for fractionation).
- **By consistency (pharmacopoeial):** **fluid extract** (1 mL = 1 g crude drug), **soft extract** (semi-solid), **dry extract** (powder, e.g. spray-dried).
- **By standardisation:** standardised (adjusted to a marker content, e.g. curcuminoids 95%), quantified, or other extracts.

### 4.3 Techniques

| Method | How | Suited to |
|---|---|---|
| Infusion | drug steeped in hot or cold water for a short time | soft, aromatic parts (leaves, flowers) |
| Decoction | boiled in water | hard, heat-stable parts (roots, bark) |
| Maceration | drug soaked in solvent in a closed vessel for days, shaken, strained, marc pressed | tinctures, unorganised drugs |
| Percolation | solvent passes slowly down through packed drug in a percolator | exhaustive extraction for tinctures and fluid extracts |
| Soxhlet (continuous hot) | solvent distils, condenses over the drug repeatedly | small-scale exhaustive extraction; not for heat-labile constituents |
| Reflux | boiling with a condenser to return vapour | faster than maceration |
| Ultrasound-assisted | cavitation breaks cells | quick, low temperature |
| Microwave-assisted | rapid internal heating | quick, less solvent |
| Supercritical fluid (CO₂) | CO₂ above 31 °C and 74 bar acts as solvent | essential oils, heat-sensitive lipophilic constituents; no solvent residue |

After extraction: **filtration → concentration** (rotary vacuum evaporator, low temperature) → **drying** (spray drying, freeze drying) → standardisation (marker compounds by HPTLC/HPLC) → storage.

### 4.4 Extractive values (API)

The **Ayurvedic Pharmacopoeia of India** gives for each single drug minimum **water-soluble extractive** and **alcohol-soluble extractive** values (percent w/w), with ash values, moisture and TLC/HPTLC fingerprints. A low value suggests exhausted, adulterated or poor-quality material.
""",
    infographic=infog(
        "स्वरस → कल्क → क्वाथ → हिम → फाण्ट (लघु उत्तरोत्तर) — all aqueous",
        "आसव-अरिष्ट = self-made alcohol → hydro-alcoholic extract",
        "Methods: infusion · decoction · maceration · percolation · Soxhlet · reflux · ultrasound · microwave · SC-CO₂",
        "Then: filter → concentrate (rotavap) → dry (spray / freeze) → standardise (HPTLC/HPLC)"),
    clinical="""
**Why the solvent matters:** water extracts glycosides, tannins, polysaccharides and salts; alcohol extracts alkaloids, resins, essential oils and many phenolics. The same plant can act differently as a क्वाथ and as an alcoholic extract or आसव — e.g. curcuminoids of हरिद्रा are poorly water-soluble, which is why classical use combines it with fat or uses it as a paste and why commercial extracts are alcoholic.""",
    exam=dict(
        weight="Topic 18 is non-lecture / practical-based (DOPS, viva). Expect viva questions on Soxhlet, maceration vs percolation and extractive values; MCQ in Paper I.",
        long=["Classify extracts. Describe the techniques of aqueous and alcoholic extraction with their classical parallels."],
        short=["Maceration vs percolation", "Soxhlet extraction", "Supercritical fluid extraction", "Extractive values"],
        viva=["What is menstruum? Marc?", "Which classical kalpana is a hot infusion?", "Critical point of CO₂?", "Which extraction is unsuitable for heat-labile constituents?"],
    ),
    mistakes=[
        "Calling आसव-अरिष्ट 'alcohol-free'. They contain self-generated alcohol (स्वयंजात मद्य) — this is their solvent.",
        "Using Soxhlet for heat-sensitive constituents — continuous boiling destroys them.",
    ],
    q=[
        ("शार्ङ्गधर के पञ्चविध कषायों में सबसे लघु", ["फाण्ट", "स्वरस", "कल्क", "क्वाथ"], 0, "लघवः स्युर्यथोत्तरम् — शा. म. ख. १/१"),
        ("Supercritical extraction में प्रयुक्त", ["CO₂", "Ethanol", "Water", "Hexane"], 0, "31 °C, 74 bar से ऊपर"),
        ("Packed drug से solvent का धीरे-धीरे बहना", ["Percolation", "Maceration", "Infusion", "Decoction"], 0, "Percolator"),
    ],
))

# ------------------------------------------------------------ 17 ADR & pharmacovigilance
NOTES.append(dict(
    n=17, slug="adverse-drug-reaction-pharmacovigilance", samhita="charaka.sutra.01", dravya=True,
    title="औषध-दुष्प्रभाव और भेषज-सतर्कता — Adverse drug reactions and pharmacovigilance (with ASU&H updates)",
    unit="Paper I · Unit 19 — Adverse drug reaction and Pharmacovigilance with recent updates · term 3",
    glance="""
An adverse drug reaction (ADR) is a harmful, unintended response to a medicine at normal doses; pharmacovigilance is the science of detecting, assessing, understanding and preventing such effects.
चरक had the core idea: even a good drug, wrongly used, becomes poison — and a physician without युक्ति should not be trusted with medicine.
Ayurvedic ADRs arise from wrong identity, adulteration, poor शोधन, wrong dose or duration, विरुद्ध combinations, contaminated metals or interactions with modern drugs.
India runs two programmes: the Pharmacovigilance Programme of India (PvPI, under the Indian Pharmacopoeia Commission) and, since 2017-18, the National Pharmacovigilance Programme for Ayurveda, Siddha, Unani and Homoeopathy drugs coordinated by the All India Institute of Ayurveda, New Delhi.
Reporting is voluntary for clinicians; every suspected ADR, even if uncertain, is worth reporting.""",
    objectives=[
        "Define ADR, adverse event, side effect, toxicity, idiosyncrasy and allergy.",
        "Classify ADRs (type A–F) and describe causality assessment (WHO-UMC, Naranjo).",
        "List causes of adverse effects of Ayurvedic drugs with classical references.",
        "Describe the structure and working of PvPI and the ASU&H pharmacovigilance programme.",
        "State how to report an ADR and the role of misleading-advertisement monitoring.",
    ],
    terms=[
        ("दुर्युक्त भेषज", "wrongly used drug", "च. सू. १/१२५–१२६"),
        ("युक्ति", "rational planning", "च. सू. १/१२७"),
        ("विरुद्ध", "incompatible combination", "च. सू. २६"),
        ("शोधन", "purification of toxic drugs", "रसशास्त्र"),
        ("व्यापद्", "complication of therapy", "च. सि. (term)"),
    ],
    core=f"""
### 4.1 The classical root

{shloka("ca1", ["126", "127"])}

### 4.2 Definitions

- **Adverse event (AE):** any untoward medical occurrence during treatment — not necessarily caused by the drug.
- **ADR (WHO):** a response to a drug that is noxious and unintended and occurs at doses normally used in humans.
- **Side effect:** an unintended effect related to the drug's pharmacological action (may even be useful).
- **Serious ADR:** results in death, is life-threatening, needs hospitalisation, causes disability or congenital anomaly.
- **Signal:** reported information on a possible causal relationship, previously unknown or incompletely documented.

### 4.3 Classification (Rawlins–Thompson, extended)

| Type | Meaning | Example |
|---|---|---|
| A — Augmented | dose-related, predictable | hypoglycaemia with insulin; loose motions with excess हरीतकी / त्रिवृत् |
| B — Bizarre | not dose-related, unpredictable (allergy, idiosyncrasy) | anaphylaxis to penicillin; contact dermatitis to भल्लातक |
| C — Chronic | long-term use | steroid Cushing's; heavy-metal accumulation from unsupervised long use |
| D — Delayed | appears later | teratogenicity, carcinogenicity |
| E — End of use | on withdrawal | rebound hypertension after clonidine |
| F — Failure | treatment failure | substandard or adulterated product |

**Causality assessment:** WHO-UMC categories — certain, probable/likely, possible, unlikely, conditional/unclassified, unassessable; **Naranjo** scale (score: ≥9 definite, 5–8 probable, 1–4 possible, ≤0 doubtful).

### 4.4 Why Ayurvedic drugs cause ADRs

Wrong identification or adulteration; substitution; contamination (heavy metals, pesticides, microbes, aflatoxin); improper शोधन / मारण of minerals and toxic plants (Schedule E1 — वत्सनाभ, कुपीलु, भल्लातक, जयपाल); wrong dose, duration or vehicle; विरुद्ध combinations; patient factors (प्रकृति, age, pregnancy, organ disease); self-medication; herb–drug interactions. Documented examples in the literature: liver injury linked to some preparations (e.g. *Tinospora* — गुडूची — in a small number of patients with autoimmune predisposition, reported 2020–21, debated), mercury and lead toxicity from improperly prepared metallic products.

### 4.5 Pharmacovigilance in India

- **PvPI** (Pharmacovigilance Programme of India) — launched 2010; National Coordination Centre at the **Indian Pharmacopoeia Commission, Ghaziabad**; ADR Monitoring Centres in medical colleges; reports go to WHO-UMC (Uppsala) VigiBase; Suspected ADR Reporting Form; toll-free helpline and mobile app.
- **National Pharmacovigilance Programme for ASU&H drugs** (Ministry of Ayush, central sector scheme from 2017-18) — **National Pharmacovigilance Coordination Centre at the All India Institute of Ayurveda (AIIA), New Delhi**; intermediary centres at national institutes; peripheral centres in ASU&H colleges and hospitals. Activities: collect and assess ADR reports, **monitor misleading advertisements** of ASU&H drugs under the Drugs and Magic Remedies (Objectionable Advertisements) Act, 1954 and Drugs and Cosmetics Rules (Rule 170 on ASU advertisement — its status has been litigated; verify current position), train professionals, regulatory feedback.
- **Who can report:** any health professional, and patients/consumers. **What:** suspected ADR, product-quality defect, misleading advertisement. Report even if not sure of causality.

🌿 Dravya cards to revise for ADR teaching: भल्लातक (contact dermatitis), गुग्गुलु (rash, GI upset), त्रिवृत् and दन्ती (purgation excess), कुटकी (loose motions), हरीतकी (in pregnancy and dehydration — avoid).
""",
    infographic=infog(
        "युक्ति-बाह्य भेषज = विष (च. सू. १/१२६–१२७)",
        "ADR types: A augmented · B bizarre · C chronic · D delayed · E end-of-use · F failure",
        "Causality: WHO-UMC · Naranjo (≥9 definite)",
        "Report → peripheral centre → AIIA (ASU&H) / IPC Ghaziabad (PvPI) → WHO-UMC"),
    clinical="""
**When a patient on an Ayurvedic preparation develops jaundice, rash or unusual symptoms:** stop the suspected product; keep the pack and batch number; test liver and kidney function and, for metallic products, blood heavy-metal levels where relevant; assess causality (dechallenge / rechallenge history, other causes); report on the ASU&H ADR form; counsel the patient.""",
    exam=dict(
        weight="Topic 19 is MCQ and short-answer material; 'pharmacovigilance in Ayurveda' with recent updates is a common 5-mark question.",
        long=["Define pharmacovigilance. Describe the National Pharmacovigilance Programme for ASU&H drugs and the causes of adverse reactions to Ayurvedic drugs."],
        short=["Classification of ADRs", "Causality assessment", "PvPI", "Herb–drug interactions"],
        viva=["Where is the national coordination centre for ASU&H pharmacovigilance?", "Type B ADR?", "Naranjo score for 'definite'?", "Which act covers misleading drug advertisements?"],
    ),
    mistakes=[
        "Reporting only 'proven' ADRs. Pharmacovigilance depends on reporting suspected reactions.",
        "Blaming every adverse event on the herb. Check concurrent drugs, quality of product, dose and disease course first.",
    ],
    q=[
        ("ASU&H pharmacovigilance का राष्ट्रीय समन्वय केन्द्र", ["AIIA, New Delhi", "IPC Ghaziabad", "CCRAS", "NMPB"], 0, "PvPI (allopathic) का IPC Ghaziabad"),
        ("Dose-related, predictable ADR", ["Type A", "Type B", "Type D", "Type F"], 0, "Augmented"),
        ("'भेषजं चापि दुर्युक्तं तीक्ष्णं संपद्यते विषम्' — सन्दर्भ", ["च. सू. १/१२६", "च. सू. ९/६", "शा. म. ख. १/१", "च. सू. २६/८२"], 0, "दुर्युक्त भेषज विष"),
    ],
))

# ------------------------------------------------------------ 18 institutions
NOTES.append(dict(
    n=18, slug="nmpb-ccras-api-gctm-pcimh", samhita=None, dravya=False,
    title="राष्ट्रीय एवं अन्तरराष्ट्रीय संस्थाएँ — NMPB, CCRAS, API, WHO-GCTM and PCIM&H",
    unit="Paper I · Unit 20 — NMPB, CCRAS, API, GCTM and PCIMH · term 3",
    glance="""
Five bodies shape how Ayurvedic drugs are grown, researched, standardised and recognised; all except GCTM work under India's **Ministry of Ayush** (formed 9 November 2014).
**NMPB** (National Medicinal Plants Board, 2000) supports conservation, cultivation and trade of medicinal plants.
**CCRAS** (Central Council for Research in Ayurvedic Sciences, 1978) is the apex research body with a network of institutes across India.
The **API** (Ayurvedic Pharmacopoeia of India) sets legal quality standards for single drugs and formulations, and is prepared by **PCIM&H** (Pharmacopoeia Commission for Indian Medicine & Homoeopathy, Ghaziabad).
**WHO-GCTM** (WHO Global Centre for Traditional Medicine, Jamnagar, Gujarat; agreement 2022) is WHO's first global outposted centre for traditional medicine.""",
    objectives=[
        "State the establishment, parent ministry and functions of NMPB.",
        "Describe CCRAS — its role, network and major programmes.",
        "Describe the API — parts, contents and legal status.",
        "State the role of PCIM&H.",
        "Describe WHO-GCTM — location, year and objectives.",
    ],
    terms=[
        ("भेषज संहिता", "pharmacopoeia", "general"),
        ("अनुसन्धान", "research", "general"),
        ("मानकीकरण", "standardisation", "general"),
    ],
    core="""
### 4.1 Overview

| Body | Est. | Under | Main role |
|---|---|---|---|
| **NMPB** — National Medicinal Plants Board | Nov 2000 | Ministry of Ayush | policy and schemes for conservation, cultivation, post-harvest, marketing and trade of medicinal plants; State Medicinal Plants Boards; regional-cum-facilitation centres |
| **CCRAS** — Central Council for Research in Ayurvedic Sciences | 1978 (from CCRIMH, 1969) | Ministry of Ayush | clinical research, drug standardisation, medico-botanical surveys, literary research, pharmacovigilance support; about 30 institutes and units |
| **API** — Ayurvedic Pharmacopoeia of India | first volume 1989 | prepared by PCIM&H | official monographs on quality of single drugs and formulations |
| **PCIM&H** — Pharmacopoeia Commission for Indian Medicine & Homoeopathy | 2010 (merged with the Pharmacopoeial Laboratory for Indian Medicine and the Homoeopathic Pharmacopoeia Laboratory in 2020–21) | Ministry of Ayush (subordinate office), Ghaziabad | prepares pharmacopoeias and formularies; appellate drug-testing laboratory for ASU&H drugs |
| **WHO-GCTM** — WHO Global Centre for Traditional Medicine | agreement March 2022; foundation stone April 2022 | WHO, hosted by Government of India, Jamnagar | evidence, data, sustainability and innovation in traditional medicine worldwide |

### 4.2 NMPB in more detail

Schemes for in-situ conservation (Medicinal Plant Conservation and Development Areas), ex-situ (herbal gardens, nurseries), **cultivation support** to farmers, quality planting material, buy-back arrangements, **GACP / GFCP** guidelines and **voluntary certification** of produce (with QCI), demand-supply studies, e-charak portal for trade of raw herbs.

### 4.3 CCRAS in more detail

Programmes: **Ayurveda Mobile Health Care Programme** for tribal areas, **Tribal Health Care Research Programme**, **Ayurveda Swasthya Rakshan**, clinical trials of classical and new formulations (e.g. AYUSH-64 for malaria and later for COVID-19 adjunct care, AYUSH-82), **Medico-botanical surveys** and herbarium, digitisation of manuscripts, **AYUSH Research Portal**, **NAMASTE portal** with the Ministry (standardised terminology), CCRAS journals (*Journal of Research in Ayurvedic Sciences*).

### 4.4 Ayurvedic Pharmacopoeia of India

- **Part I** — monographs on **single drugs** (identity, purity, strength): macroscopy, microscopy, foreign matter, total ash, acid-insoluble ash, alcohol- and water-soluble extractive, moisture, TLC/HPTLC, assay of markers, heavy-metal and microbial limits; also **therapeutic uses and dose**. Multiple volumes (Vol. I to IX and more).
- **Part II** — monographs on **compound formulations** (from the Ayurvedic Formulary of India) with standards.
- **Legal status:** the API is the official book of standards under the **Drugs and Cosmetics Act, 1940** for ASU drugs (Second Schedule).
- Companion: **Ayurvedic Formulary of India (AFI)** — gives the composition and method of classical formulations.

### 4.5 WHO-GCTM

Located at **Jamnagar, Gujarat** (interim office at the Institute of Teaching and Research in Ayurveda). Four focus areas: **evidence and learning**, **data and analytics**, **sustainability and equity**, **innovation and technology**. Hosts the WHO Traditional Medicine Global Summit (first held at Gandhinagar, August 2023).
""",
    infographic=infog(
        "Grow → **NMPB** (2000)  ·  Research → **CCRAS** (1978)",
        "Standardise → **API** (Part I single · Part II formulations) by **PCIM&H**, Ghaziabad",
        "Global → **WHO-GCTM**, Jamnagar (2022)",
        "All under Ministry of Ayush (2014) — except GCTM (WHO)"),
    clinical="""
**Why it matters at the bedside:** API standards are what make a product legally 'of standard quality'; a drug failing API tests is 'not of standard quality' under the Drugs and Cosmetics Act. Prefer products that state API / AFI compliance and batch testing.""",
    exam=dict(
        weight="Topic 20 is 'nice to know' (self-directed learning) — mostly MCQ: years, locations and parent bodies.",
        long=["Write short notes on NMPB, CCRAS and the Ayurvedic Pharmacopoeia of India."],
        short=["Ayurvedic Pharmacopoeia of India", "WHO-GCTM", "PCIM&H"],
        viva=["Where is WHO-GCTM?", "Year NMPB was set up?", "Which part of the API has single drugs?", "Who prepares the API?"],
    ),
    mistakes=[
        "Writing 'CCRAS is a regulator'. It is a research council; regulation of drugs is under the Drugs and Cosmetics Act (state licensing authorities and the Ministry).",
        "Placing GCTM in Delhi or Geneva. It is at Jamnagar, Gujarat.",
    ],
    q=[
        ("WHO-GCTM का स्थान", ["Jamnagar", "New Delhi", "Ghaziabad", "Geneva"], 0, "गुजरात, 2022"),
        ("API Part I में", ["एकल द्रव्य", "योग (formulations)", "रस-औषधियाँ मात्र", "Homoeopathy"], 0, "Part II — formulations"),
        ("NMPB की स्थापना", ["2000", "1978", "2014", "1989"], 0, "Ministry of Ayush के अधीन"),
    ],
))

# ------------------------------------------------------------ 19 vrikshayurveda ethno
NOTES.append(dict(
    n=19, slug="vrikshayurveda-ethnomedicine", samhita="charaka.sutra.01", dravya=True,
    title="वृक्षायुर्वेद और लोक-चिकित्सा — Vrikshayurveda and ethno-medicine",
    unit="Paper I · Unit 21 — Vrikshayurveda and Ethno-medicine · term 3",
    glance="""
वृक्षायुर्वेद (the science of plant life and health) is the classical Indian knowledge of growing, nourishing and treating plants — seed treatment, soil, watering, manures and plant diseases.
Its best-known texts are सुरपाल's वृक्षायुर्वेद (about 10th century), the वृक्षायुर्वेद chapter of वराहमिहिर's बृहत्संहिता and works attributed to पराशर and काश्यप.
कुणपजल (a fermented liquid manure of animal and plant waste) is its signature technique, now studied in organic farming.
Ethno-medicine is the medical knowledge of a community or tribe; चरक honours it — goatherds, shepherds, cowherds and forest dwellers know plants by name and form.
Ethnobotany leads to new drugs and to sustainable sourcing, but needs documentation, verification and fair benefit sharing.""",
    objectives=[
        "Define वृक्षायुर्वेद and name its principal texts.",
        "Describe classical methods: seed treatment, planting, irrigation, कुणपजल, treatment of plant diseases.",
        "Define ethno-medicine, ethnobotany and ethnopharmacology.",
        "Explain चरक's view of folk knowledge (च. सू. १/१२०–१२२).",
        "Describe documentation (TKDL, People's Biodiversity Registers) and benefit sharing.",
    ],
    terms=[
        ("वृक्षायुर्वेद", "science of plant life and health", "सुरपाल; बृहत्संहिता"),
        ("कुणपजल", "fermented liquid manure", "सुरपाल वृक्षायुर्वेद"),
        ("दोहद", "special treatment to induce flowering", "classical (term)"),
        ("वनवासी", "forest dwellers", "च. सू. १/१२०"),
        ("अजप / अविप / गोप", "goatherd / shepherd / cowherd", "च. सू. १/१२०"),
    ],
    core=f"""
### 4.1 Folk knowledge in चरक

{shloka("ca1", ["120", "121", "122"])}

{box("key", "चरक's ladder: **name or form alone** (folk knowledge) → **knows the use (योग)** = तत्त्ववित् → **knows the plant in every way** = best. Ethno-medicine is the starting point, not the end point.")}

### 4.2 Vrikshayurveda — what it teaches

- **Classification** of plants: वनस्पति (fruit without visible flowers), वृक्ष, लता, गुल्म etc.
- **Soil (भूमि) selection** and testing; **seed treatment** (soaking in milk, smearing with ghee and cow dung, fumigation) to improve germination.
- **Planting** — season, spacing, pits; **irrigation** schedules by season.
- **Nutrition** — कुणपजल (boiled animal remains, bone marrow, with oil-cake, honey and water, fermented); green manures.
- **Plant diseases** classified by दोष — वातज, पित्तज, कफज — with treatments; pest control with smoke (धूपन) and plant extracts (e.g. निम्ब).
- **दोहद** — treatments to induce flowering or fruiting.

### 4.3 Ethno-medicine

- **Ethno-medicine:** health beliefs and practices of an ethnic or local community.
- **Ethnobotany:** the relationship between people and plants; **ethnopharmacology:** scientific study of the biological activity of traditional remedies.
- India has more than 700 tribal communities and a rich folk tradition (local healers, bone-setters, birth attendants). The **All India Coordinated Research Project on Ethnobiology (1982)** documented thousands of folk uses.
- **Success story — Jeevani:** the Kani tribe of Kerala guided scientists to *Trichopus zeylanicus* (आरोग्यपच्चा); TBGRI developed an anti-fatigue product and shared licence fees with the tribe — a model of **benefit sharing**.
- **Documentation and protection:** **Traditional Knowledge Digital Library (TKDL)** (CSIR and Ministry of Ayush, 2001) prevents bio-piracy patents (e.g. the turmeric wound-healing and neem patents revoked in the 1990s); **People's Biodiversity Registers** under the Biological Diversity Act, 2002; prior informed consent and access-and-benefit sharing (Nagoya Protocol).
""",
    infographic=infog(
        "वृक्षायुर्वेद: भूमि → बीज संस्कार → रोपण → सिंचन → कुणपजल → दोषज वृक्षरोग चिकित्सा",
        "चरक: नाम/रूप (folk) < योग (तत्त्ववित्) < सर्वथा (भिषगुत्तम)",
        "Ethno-medicine → ethnopharmacology → new drug (Jeevani) → benefit sharing",
        "Protect: TKDL · People's Biodiversity Register · Nagoya Protocol"),
    clinical="""
**Using folk claims responsibly:** verify botanical identity (voucher specimen), check classical and scientific literature, assess safety before efficacy, and never publish or commercialise community knowledge without prior informed consent and benefit sharing.
🌿 Dravya cards with strong folk-use histories to revise: निम्ब, तुलसी, कुमारी, हरिद्रा, अपामार्ग, पुनर्नवा.""",
    exam=dict(
        weight="Topic 21 is 'nice to know' — MCQs on texts (सुरपाल), कुणपजल, TKDL and Jeevani; occasionally a 5-mark note on ethno-medicine.",
        long=["Write an essay on ethno-medicine and its importance in drug discovery, with चरक's view on folk knowledge."],
        short=["वृक्षायुर्वेद", "कुणपजल", "TKDL", "Benefit sharing — Jeevani example"],
        viva=["Author of वृक्षायुर्वेद?", "What is कुणपजल?", "Who does चरक say know plants by name and form?", "What does TKDL prevent?"],
    ),
    mistakes=[
        "Treating ethno-medical claims as proven. चरक himself ranks knowing name and form below knowing the correct use.",
        "Writing that वृक्षायुर्वेद is a chapter of चरक संहिता — it is a separate tradition (सुरपाल; बृहत्संहिता ch. on trees).",
    ],
    q=[
        ("'ओषधीर्नामरूपाभ्यां जानते ह्यजपा वने' — सन्दर्भ", ["च. सू. १/१२०", "च. सू. ४/८", "सु. सू. ३७", "शा. पू. १"], 0, "अजप, अविप, गोप, वनवासी"),
        ("कुणपजल क्या है?", ["किण्वित तरल खाद", "बीज-शोधन चूर्ण", "वृक्ष-रोग का नाम", "सिंचन पात्र"], 0, "वृक्षायुर्वेद"),
        ("Bio-piracy patents रोकने के लिए भारत का डिजिटल पुस्तकालय", ["TKDL", "NAMASTE", "IMPPAT", "PubChem"], 0, "CSIR + Ministry of Ayush, 2001"),
    ],
))

# ------------------------------------------------------------ 20 network pharmacology
NOTES.append(dict(
    n=20, slug="network-pharmacology-bioinformatics", samhita=None, dravya=False,
    title="नेटवर्क फ़ार्माकोलॉजी और जैव-सूचना विज्ञान — Network pharmacology and bioinformatics",
    unit="Paper I · Unit 22 — Network pharmacology and Bioinformatics · term 3",
    glance="""
Network pharmacology studies drugs as acting on networks of targets rather than a single receptor — a natural fit for multi-constituent Ayurvedic drugs and polyherbal formulations.
The workflow: list the plant's phytochemicals → predict their protein targets → collect disease genes → find common targets → build compound–target–disease networks → analyse pathways → test top predictions by docking and experiments.
Bioinformatics supplies the databases and tools: PubChem, IMPPAT, SwissTargetPrediction, GeneCards, DisGeNET, STRING, KEGG, Cytoscape, AutoDock.
It generates hypotheses quickly and cheaply but cannot replace wet-lab and clinical evidence.
The idea echoes Ayurvedic thinking: a योग acts through many गुण and कर्म together — 'multi-component, multi-target'.""",
    objectives=[
        "Define network pharmacology and bioinformatics.",
        "Describe the standard network pharmacology workflow for a herb or formulation.",
        "Name the main databases and tools and what each provides.",
        "Explain molecular docking and ADMET prediction in outline.",
        "State the strengths and limitations of in-silico studies.",
    ],
    terms=[
        ("योग", "multi-drug formulation", "च. सू. १/१२३"),
        ("संयोग", "combination", "च. सू. २६"),
        ("प्रभाव", "specific action not explained by रस etc.", "च. सू. २६/६७"),
    ],
    core="""
### 4.1 From 'one drug, one target' to 'network'

The term **network pharmacology** was popularised by Andrew Hopkins (2007–08). Diseases involve many genes and pathways; many effective drugs hit several targets. Polyherbal formulations (त्रिफला, दशमूल, च्यवनप्राश) are 'multi-component, multi-target' by design.

### 4.2 Standard workflow

1. **Compounds** — collect phytochemicals of the herb(s): IMPPAT, PubChem, literature; filter by drug-likeness and oral bioavailability (Lipinski's rule of five; SwissADME).
2. **Compound targets** — predict or retrieve: SwissTargetPrediction, STITCH, ChEMBL, BindingDB.
3. **Disease targets** — GeneCards, DisGeNET, OMIM, TTD.
4. **Common targets** — intersection (Venn diagram).
5. **Protein–protein interaction network** — STRING; analyse hubs (degree, betweenness) in **Cytoscape**.
6. **Enrichment** — Gene Ontology and **KEGG** pathway analysis (DAVID, ShinyGO).
7. **Molecular docking** — AutoDock / AutoDock Vina, PyRx: binding energy of key compounds to hub proteins; sometimes molecular dynamics.
8. **Validation** — in-vitro, in-vivo and clinical studies.

### 4.3 Databases and tools

| Need | Resource |
|---|---|
| Phytochemicals of Indian plants | **IMPPAT** (Indian Medicinal Plants, Phytochemistry And Therapeutics — IMSc Chennai) |
| Chemical structures | PubChem, ChEMBL |
| Target prediction | SwissTargetPrediction, STITCH |
| Disease genes | GeneCards, DisGeNET, OMIM |
| Protein interactions | STRING |
| Network visualisation | **Cytoscape** |
| Pathways | KEGG, Reactome |
| Protein structures | Protein Data Bank (PDB) |
| Docking | AutoDock, Vina, PyRx |
| ADMET | SwissADME, pkCSM |

### 4.4 Bioinformatics more broadly

Use of computers to store, retrieve and analyse biological data — sequences (DNA barcoding of medicinal plants to detect adulteration, using markers such as ITS2, *rbcL*, *matK*), genomes and transcriptomes (biosynthetic pathways of withanolides in अश्वगन्धा, curcuminoids in हरिद्रा), proteomics and metabolomics (fingerprints of extracts), and **Ayurgenomics** (genomic correlates of प्रकृति).

### 4.5 Strengths and limits

**Strengths:** fast, cheap, hypothesis-generating, explains multi-target action, helps choose compounds and doses for experiments. **Limits:** depends on database quality; predicted ≠ real binding; ignores dose, bioavailability, processing (शोधन, भावना) and the whole-formulation matrix; must be validated experimentally and clinically.
""",
    infographic=infog(
        "Herb → compounds (IMPPAT) → targets (SwissTarget) ∩ disease genes (GeneCards)",
        "→ PPI network (STRING) → hubs (Cytoscape) → pathways (KEGG) → docking (AutoDock)",
        "→ wet-lab → clinic",
        "Multi-component · multi-target = योग"),
    clinical="""
**Reading a network-pharmacology paper:** check whether the compounds are actually present in the formulation at meaningful amounts, whether they are absorbed, and whether any prediction was tested experimentally. A network figure alone is not evidence of clinical effect.""",
    exam=dict(
        weight="Topic 22 is 'nice to know' with a practical exercise (Cytoscape). MCQs on tools and the workflow; occasional 5-mark note.",
        long=["Describe network pharmacology and its application to Ayurvedic polyherbal formulations, with its limitations."],
        short=["Network pharmacology workflow", "Molecular docking", "IMPPAT", "DNA barcoding of medicinal plants"],
        viva=["Software used to visualise networks?", "Database of Indian plant phytochemicals?", "Which database gives protein–protein interactions?", "What is Lipinski's rule of five?"],
    ),
    mistakes=[
        "Presenting docking scores as proof of action. They are predictions.",
        "Writing 'Systoscope' — the syllabus corrigendum corrected it to **Cytoscape**.",
    ],
    q=[
        ("Network visualisation हेतु software", ["Cytoscape", "AutoDock", "PubChem", "IMPPAT"], 0, "NCISM corrigendum: Systoscope → Cytoscape"),
        ("Indian medicinal plants के phytochemicals का database", ["IMPPAT", "KEGG", "STRING", "OMIM"], 0, "IMSc, Chennai"),
        ("Protein–protein interaction database", ["STRING", "SwissADME", "PDB", "TKDL"], 0, "Hub proteins"),
    ],
))


# ---------------------------------------------------------------- MCQ set 3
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


N = {s["n"]: f"note.dg.{s['n']:02d}-{s['slug']}" for s in NOTES}
SET3 = [
    ("First-pass metabolism मुख्यतः कहाँ?", "यकृत (और आन्त्र-भित्ति)", ["वृक्क", "फुफ्फुस", "त्वचा"], "Oral route — liver से पहले गुज़रना।", N[13]),
    ("Narrow therapeutic index वाली औषधि", "Digoxin", ["Paracetamol (सामान्य मात्रा)", "Amoxicillin", "Vitamin C"], "Lithium, warfarin, theophylline भी।", N[13]),
    ("वासा का मुख्य alkaloid और कर्म", "Vasicine — bronchodilator/expectorant", ["Reserpine — hypotensive", "Curcumin — anti-inflammatory", "Withaferin — adaptogen"], "श्वासहर, कासहर।", N[14]),
    ("Medicinal Plant Conservation Areas किस प्रकार का संरक्षण?", "In-situ", ["Ex-situ", "Cryopreservation", "Seed bank"], "प्राकृतिक आवास में।", N[15]),
    ("CITES Appendix II में सूचीबद्ध", "सर्पगन्धा", ["तुलसी", "आमलकी", "निम्ब"], "Permit से व्यापार।", N[15]),
    ("आसव-अरिष्ट में solvent", "स्वयंजात मद्य (self-generated alcohol)", ["केवल जल", "घृत", "Hexane"], "Hydro-alcoholic extraction की समानान्तर।", N[16]),
    ("Heat-labile constituents के लिए अनुपयुक्त", "Soxhlet extraction", ["Cold maceration", "Supercritical CO₂", "Ultrasound (कम ताप)"], "निरन्तर उबाल।", N[16]),
    ("Unpredictable, dose-independent ADR", "Type B", ["Type A", "Type C", "Type E"], "Allergy, idiosyncrasy।", N[17]),
    ("API और AFI किस अधिनियम के अन्तर्गत मान्य?", "Drugs and Cosmetics Act, 1940", ["NDPS Act", "Biological Diversity Act", "Consumer Protection Act"], "ASU drugs की गुणवत्ता के मानक।", N[18]),
    ("वृक्षायुर्वेद ग्रन्थ के लेखक", "सुरपाल", ["भावमिश्र", "नरहरि", "चक्रपाणि"], "लगभग 10वीं शताब्दी।", N[19]),
]
SETS = [("dg.fundamentals.set-3", "द्रव्यगुण — अभ्यास सेट 3: सामान्य भेषज-विज्ञान, संरक्षण, सत्त्व, ADR, संस्थाएँ, वृक्षायुर्वेद (AaptaKosha editorial)", SET3)]

LINKS = {
    "y2-dg1-11": [N[13], N[14], SETS[0][0]],
    "y2-dg1-16": [N[15], "dravya.starter"],
    "y2-dg1-18": [N[16]],
    "y2-dg1-19": [N[17]],
    "y2-dg1-20": [N[18]],
    "y2-dg1-21": [N[19], "dravya.starter"],
    "y2-dg1-22": [N[20]],
}


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        related = {}
        if spec["samhita"]:
            related["samhita"] = spec["samhita"]
        related["assessment"] = SETS[0][0]
        if spec["dravya"]:
            related["dravya"] = "dravya.starter"
        title = f"Dravyaguna — {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-DG",
               "title": title, "body_md": md, "related": related}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-DG"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-DG", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-DG"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-DG"], "question_count": len(qs), "order": order}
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
        if s["subject_id"] == "AyUG-DG":
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets")


main()
