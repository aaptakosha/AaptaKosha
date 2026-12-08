"""AyUG-RB notes 26-31 (Paper I units 13-14; Paper II units 1-4).
AaptaKosha editorial, AI-drafted (Dec 2026)."""
from rb_notes_lib import shloka, box, table

NOTES = []

# ------------------------------------------------------------------ 26 dosage forms & cosmetics
NOTES.append(dict(
    n=26, units=["y2-rb1-13", "y2-rb2-6"], slug="dosage-forms-cosmetics", srcs=["none"],
    title="Dosage forms and cosmetics — classification, advantages, routes; cosmetic manufacture and quality control",
    unit="Paper I · Unit 13 — Current and emerging trends in Ayurvedic pharmaceuticals · 5 marks · term 3 (also Paper II · Unit 6 — Dosage forms & cosmetic products · 5 marks)",
    glance="""
A dosage form is the physical form in which a drug reaches the patient — solid (चूर्ण, वटी, capsule), semisolid (अवलेह, मलहर, gel) or liquid (क्वाथ, आसव, शर्करा, तैल).
Classical कल्पना are being modified into tablets, capsules, granules, syrups, gels and patches for dose accuracy, taste, shelf life and convenience — but each change must keep the classical composition and be validated.
Ayurvedic cosmetics (face packs, hair oils, creams, shampoos) are regulated under the Drugs & Cosmetics Act and BIS standards; key quality issues are microbial contamination, stability and skin sensitisation.""",
    objectives=[
        "Define dosage form and cosmetic; classify dosage forms (solid, semisolid, liquid) with Ayurvedic examples.",
        "List advantages and disadvantages of the main dosage forms and their routes.",
        "Describe recent modifications of classical dosage forms.",
        "Outline cosmetic manufacture: layout, raw materials, microbial control, quality control, skin-irritation testing and stability.",
    ],
    terms=[
        ("कल्पना", "dosage form / preparation", "whole subject"),
        ("घन वटी", "tablet of concentrated aqueous extract", "modified dosage form"),
        ("सत्त्व", "starch/extract obtained by sedimentation (e.g. गुडूची सत्त्व)", "AFI"),
        ("मलहर", "ointment (wax/oil base)", "AFI"),
        ("वर्ण्य", "complexion-improving", "cosmetic use"),
        ("केश्य", "good for hair", "cosmetic use"),
    ],
    core=f"""
### 4.1 Classification of dosage forms

{table(["Type", "Ayurvedic examples", "Modern examples"], [
    ["Solid", "चूर्ण, वटी/गुटिका, गुग्गुलु, भस्म, पिष्टी, पर्पटी, क्षार, लवण, वर्ति", "powders, tablets, capsules, granules, pills, suppositories"],
    ["Semisolid", "अवलेह/प्राश, गुडपाक, मलहर, लेप, कल्क", "ointments, creams, gels, pastes"],
    ["Liquid", "स्वरस, क्वाथ, हिम, फाण्ट, आसव-अरिष्ट, अर्क, शर्करा, घृत-तैल, द्राव", "syrups, elixirs, tinctures, suspensions, emulsions, drops, lotions"],
    ["Gaseous / others", "धूम, नस्य, अञ्जन, गण्डूष", "inhalers, nasal sprays, eye drops"],
])}

### 4.2 Advantages and disadvantages

{table(["Form", "Advantages", "Disadvantages"], [
    ["चूर्ण / powder", "flexible dose, quick dispersion, cheap", "bitter taste, short shelf life (२ मास classical), dose errors"],
    ["वटी / tablet", "exact dose, masks taste, long shelf life, portable", "slower disintegration; binders/excipients needed"],
    ["Capsule", "tasteless, easy to swallow", "gelatin (vegetarian concern), moisture-sensitive"],
    ["क्वाथ / decoction", "quick absorption, classical potency", "must be fresh, bulky, bitter, short life"],
    ["आसव-अरिष्ट", "long shelf life, self-preserving (alcohol), palatable", "alcohol content (5–10%), not for all patients"],
    ["अवलेह", "nutritive, palatable, good for रसायन", "sugar load (diabetes), microbial risk if moist"],
    ["घृत / तैल", "carries fat-soluble actives, used for many routes", "rancidity, heavy, limited shelf life"],
    ["Topical (लेप, मलहर)", "local action, few systemic effects", "contact dermatitis, messy"],
])}

### 4.3 Modification of classical dosage forms (research trend)

- क्वाथ → क्वाथ चूर्ण (coarse powder sachets), घन वटी, instant granules, concentrated liquid extracts.
- चूर्ण → tablets and capsules (e.g. त्रिफला, अश्वगन्धा); granules; effervescent forms.
- अवलेह → granules/sugar-free forms; तैल → gels, sprays, nano-emulsions; लेप → creams, gels, transdermal patches.
- भस्म research: particle-size, nanoparticle characterisation, bio-availability studies.

{box("key", "A modified dosage form must keep the classical ingredients and proportions; changing the process can change the chemistry (e.g. heat-sensitive volatile oils lost in extract drying). Such products are licensed as Ayurvedic proprietary medicines unless they follow an authoritative-book formula exactly.")}

### 4.4 Cosmetics — manufacture and quality

{table(["Area", "Key points"], [
    ["Definition (D&C Act)", "article meant to be rubbed, poured, sprinkled or sprayed on the body for cleansing, beautifying, promoting attractiveness or altering appearance"],
    ["Regulation", "Drugs & Cosmetics Act 1940 and Cosmetics Rules 2020 (manufacture licence from State Licensing Authority; BIS standards); an Ayurvedic product claiming therapy is a drug, not a cosmetic"],
    ["Plant layout", "separate raw-material, manufacturing, filling, packing, QC and store areas; clean water; pest control (as in Schedule T / M-II)"],
    ["Common raw materials", "oils, waxes, emulsifiers, humectants (glycerin), herbal extracts (हरिद्रा, चन्दन, मञ्जिष्ठा, कुमारी), preservatives, perfumes"],
    ["Microbial control", "purified water, hygienic personnel, sanitised equipment, permitted preservatives, microbial limit tests (total count, absence of pathogens)"],
    ["Quality control", "raw-material identity, in-process checks (pH, viscosity), finished-product tests (pH, spreadability, heavy metals, microbial limits)"],
    ["Skin safety", "patch test / human repeat insult patch test; in-vitro skin-irritation tests on reconstructed human epidermis (OECD 439) instead of animal tests"],
    ["Stability", "real-time and accelerated (e.g. 40 °C / 75% RH) studies for colour, odour, phase separation, pH, microbial load"],
])}""",
    infographic="""
Dosage forms: Solid (चूर्ण · वटी · भस्म) | Semisolid (अवलेह · मलहर · लेप) | Liquid (क्वाथ · आसव · तैल · अर्क)
Trend: क्वाथ → घन वटी / granules · चूर्ण → tablet/capsule · तैल → gel/spray · लेप → cream/patch
Cosmetic QC: raw material → process (pH, viscosity) → finished (microbes, heavy metals, patch test, stability)""",
    clinical="""
Choose the dosage form for the patient: children and the elderly manage syrups, granules or अवलेह better; diabetics need sugar-free forms; alcohol-containing आसव-अरिष्ट are avoided in liver disease, pregnancy and with sedatives. Herbal cosmetics can still cause allergy (e.g. fragrance, essential oils) — patch test first.""",
    exam=dict(
        weight="Paper I Unit 13 and Paper II Unit 6 carry 5 marks each — short notes on dosage-form classification, modifications, or cosmetics QC; MCQs on definitions.",
        long=["Classify dosage forms with Ayurvedic examples; discuss advantages and disadvantages and recent modifications."],
        short=["Quality control of cosmetics", "Skin sensitisation and irritation testing", "Stability testing", "घन वटी"],
        viva=["Define a cosmetic as per the D&C Act.", "One modified form of क्वाथ?", "Accelerated stability condition?", "Why is चूर्ण shelf life short?"],
    ),
    q=[
        ("घन वटी is made from", ["concentrated aqueous extract", "raw powder", "भस्म", "आसव"], 0, "modified dosage form"),
        ("An in-vitro skin-irritation test uses", ["reconstructed human epidermis", "rabbit eye", "guinea pig only", "dog skin"], 0, "OECD 439"),
        ("Common accelerated stability condition", ["40 °C / 75% RH", "4 °C / 20% RH", "60 °C / 10% RH", "25 °C / 30% RH"], 0, "ICH-type accelerated study"),
        ("Liquid dosage form with self-generated alcohol", ["अरिष्ट", "क्वाथ", "स्वरस", "हिम"], 0, "सन्धान कल्पना"),
    ],
    mistakes=[
        "Calling every herbal skin product a cosmetic — a product that claims to treat disease is a drug under the Act.",
        "Assuming a tablet made from a classical चूर्ण is automatically identical — process changes need validation.",
    ],
))

# ------------------------------------------------------------------ 27 regulation, GMP
NOTES.append(dict(
    n=27, units=["y2-rb1-14"], slug="drugs-cosmetics-act-schedule-t-gmp", srcs=["none"],
    title="Drugs & Cosmetics Act 1940, Rules 1945, Schedule E(1), Schedule T (GMP), FSSAI — regulation of ASU drugs",
    unit="Paper I · Unit 14 — GMP (Schedule T) & regulatory aspects of Ayurvedic drugs · 5 marks · term 3",
    glance="""
Ayurvedic, Siddha and Unani (ASU) drugs are regulated by the Drugs & Cosmetics Act 1940 (Chapter IV-A, added 1964) and the Drugs Rules 1945 (Part XVI–XIX, Rules 151–170).
The Act defines ASU drugs, misbranded, adulterated and spurious drugs; a manufacturing licence (Form 25-D, classical; 25-E for proprietary) is issued by the State Licensing Authority.
Schedule E(1) lists poisonous drugs — products containing them carry "Caution: to be taken under medical supervision"; Schedule T lays down Good Manufacturing Practices (GMP) for ASU units.
Nutraceuticals and health supplements fall under FSSAI (Food Safety and Standards Act 2006), not the D&C Act; Rule 170 controls misleading advertisement of ASU drugs.""",
    objectives=[
        "Describe the main provisions of the D&C Act 1940 and Rules 1945 for ASU drugs: definitions, licences, labelling, standards.",
        "Define misbranded, adulterated and spurious ASU drugs and their penalties in outline.",
        "Describe Schedule E(1) and Schedule T (GMP) requirements.",
        "Outline FSSAI regulation of nutraceuticals and the role of AYUSH bodies (PCIM&H, ASU DTAB/DCC).",
    ],
    terms=[
        ("ASU drug", "Ayurvedic, Siddha or Unani drug as defined in Sec 3(a)", "D&C Act"),
        ("Classical (शास्त्रीय) formulation", "made exactly per a book in the First Schedule", "Sec 3(a)"),
        ("Patent / proprietary medicine", "ASU drug not in the authoritative books", "Sec 3(h)"),
        ("Schedule E(1)", "list of poisonous ASU drugs", "Rule 161"),
        ("Schedule T", "GMP for ASU manufacturing units", "Rule 157"),
        ("ASUDTAB / ASUDCC", "technical advisory board / consultative committee", "Sec 33C, 33D"),
        ("PCIM&H", "Pharmacopoeia Commission for Indian Medicine & Homoeopathy (API/AFI)", "Ministry of AYUSH"),
    ],
    core=f"""
### 4.1 The Act and Rules — key sections (ASU)

{table(["Provision", "What it says (outline)"], [
    ["Sec 3(a)", "definition of Ayurvedic, Siddha, Unani drug — includes classical drugs from the First Schedule books"],
    ["Sec 3(h)", "patent or proprietary medicine (ASU)"],
    ["Sec 33C / 33D", "ASU Drugs Technical Advisory Board; ASU Drugs Consultative Committee"],
    ["Sec 33E", "misbranded ASU drug — coloured/coated to hide damage, not labelled as prescribed, false claims"],
    ["Sec 33EE", "adulterated ASU drug — filthy or decomposed contents, insanitary manufacture, harmful container, non-permitted colour, mixed substance reducing quality"],
    ["Sec 33EEA", "spurious ASU drug — sold under another drug's name, imitation, fictitious manufacturer, substituted"],
    ["Sec 33EEB / 33EEC", "regulation and prohibition of manufacture and sale"],
    ["Sec 33I", "penalties — heavier for spurious and adulterated drugs"],
    ["Rules 151–160", "Government ASU drug testing laboratory, analysts, inspectors"],
    ["Rules 152–157", "manufacturing licence (Form 24-D application; 25-D licence), conditions, Schedule T compliance"],
    ["Rule 158B", "licensing of ASU proprietary/patent medicines — proof of safety and effectiveness"],
    ["Rule 161", "labelling — name, ingredients with quantity, reference book, batch, Mfg/expiry, licence no.; Schedule E(1) caution"],
    ["Rule 161B", "shelf life of ASU drugs (AYUSH notification 2016)"],
    ["Rule 168–169", "standards — API/AFI as official pharmacopoeial standards; Schedule E(1) prescription"],
    ["Rule 170", "control of misleading advertisements (with Drugs & Magic Remedies Act 1954)"],
])}

### 4.2 Schedule E(1) — poisonous drugs (examples)

{table(["Origin", "Examples"], [
    ["Plant", "वत्सनाभ (Aconitum), भल्लातक, धत्तूर, कुपीलु (Strychnos), गुञ्जा, जयपाल, अहिफेन, करवीर, लाङ्गली, स्नुही, अर्क, भङ्गा"],
    ["Animal", "सर्प विष"],
    ["Mineral", "पारद, हिङ्गुल, हरताल, मनःशिला, गौरीपाषाण, रसकर्पूर, मृद्दारशृङ्ग, गिरिसिन्दूर"],
])}

Label of a product containing a Schedule E(1) drug: **"Caution: to be taken under medical supervision"**, in English and Indian languages; sold on prescription.

### 4.3 Schedule T — GMP for ASU units

{table(["Part", "Requirement (outline)"], [
    ["Premises", "suitable location, away from open drains/dumps; walls and floors smooth, washable; adequate lighting and ventilation; water supply; waste disposal"],
    ["Separate areas", "raw-material store, processing (washing, drying, grinding), manufacturing sections by dosage form, packing, finished goods store, quality-control lab, rejected goods"],
    ["Machinery", "listed minimum equipment for each dosage form (e.g. for आसव: fermentation vessels, filtration; for भस्म: furnace, खल्व)"],
    ["Personnel", "competent technical staff — qualified in Ayurveda / pharmacy; medical checks; hygiene"],
    ["Raw materials", "identity checked; quarantine → approved; storage under proper conditions"],
    ["Records", "batch manufacturing records, raw-material records, QC results, distribution, complaints and recalls"],
    ["Quality control", "in-house lab or approved lab; tests as per API/AFI; retain samples"],
    ["Sanitation", "cleaning SOPs, pest control, personnel hygiene"],
])}

{box("key", "AYUSH also promotes WHO-GMP certification and the AYUSH Premium / AYUSH Mark quality schemes; State Licensing Authorities enforce Schedule T before granting or renewing a licence.")}

### 4.4 FSSAI and other bodies

- **FSSAI** (FSS Act 2006): Nutraceuticals and Health Supplements Regulations 2016 (amended 2022) and **Ayurveda Aahara Regulations 2022** cover foods based on classical Ayurvedic recipes — food products, not drugs.
- **FDA approval** (USA): Ayurvedic products are usually sold there as dietary supplements (DSHEA 1994), not approved drugs.
- **New Drugs and Clinical Trials Rules 2019**, **Medical Devices Rules 2017** — newer laws relevant to research and devices.
- **PCIM&H** publishes the Ayurvedic Pharmacopoeia of India (API) and the Ayurvedic Formulary of India (AFI).""",
    infographic="""
D&C Act 1940 → Chapter IV-A (ASU) → Rules 1945 Part XVI (151–170)
Licence: Form 24-D → 25-D (classical) / 25-E (proprietary) ← Schedule T inspection
Labelling (161) · Shelf life (161B) · Standards API/AFI (168) · E(1) caution · Ads (170)
Food side: FSSAI — Nutraceuticals Regs 2016 · Ayurveda Aahara Regs 2022""",
    clinical="""
For the clinician: prescribe licensed products with batch number and expiry; Schedule E(1) drugs only under supervision; report adverse reactions to the ASU&H pharmacovigilance centre (Note 36). For the student entrepreneur: no licence, no Schedule T compliance — no manufacture.""",
    exam=dict(
        weight="Unit 14 carries 5 marks — short notes on Schedule T, Schedule E(1), spurious vs adulterated drug, or labelling; frequent MCQs on sections and forms.",
        long=["Describe the provisions of the Drugs & Cosmetics Act 1940 related to ASU drugs."],
        short=["Schedule T", "Schedule E(1)", "Misbranded, adulterated and spurious drugs", "Labelling of ASU drugs (Rule 161)", "FSSAI and nutraceuticals"],
        viva=["Which schedule lists GMP for ASU?", "Caution line for E(1) drugs?", "Rule for misleading advertisements?", "Who publishes the API?"],
    ),
    q=[
        ("GMP for ASU drugs is in", ["Schedule T", "Schedule M", "Schedule E(1)", "Schedule H"], 0, "Rule 157"),
        ("Spurious ASU drug is defined in", ["Sec 33EEA", "Sec 33E", "Sec 33EE", "Sec 3(h)"], 0, "D&C Act Chapter IV-A"),
        ("Health supplements are regulated by", ["FSSAI", "CDSCO only", "BIS only", "NABH"], 0, "FSS Act 2006"),
        ("Rule 170 deals with", ["misleading advertisements", "shelf life", "testing laboratories", "import"], 0, "D&C Rules"),
    ],
    mistakes=[
        "Writing Schedule M for ASU GMP — Schedule M is for allopathic drugs; ASU GMP is Schedule T.",
        "Confusing adulterated (contents impure/insanitary) with spurious (false identity/imitation).",
    ],
))

# ------------------------------------------------------------------ 28 aushadhi prayoga vigyana
NOTES.append(dict(
    n=28, units=["y2-rb2-1"], slug="aushadhi-prayoga-vigyana-prashasta-bheshaja", srcs=["ca"],
    title="औषधि प्रयोग विज्ञान — परिचय, निरुक्ति, व्याप्ति, प्रशस्त भेषज लक्षण",
    unit="Paper II · Unit 1 — Aushadhi Prayoga Vigyana · 5 marks · term 1",
    glance="""
औषधि प्रयोग विज्ञान is Ayurvedic clinical pharmacology: which formulation, what dose, when, with which अनुपान, for how long, with which पथ्य — and how to recognise its side effects.
चरक names four qualities of a good drug: बहुता (abundance), योग्यता (suitability for the disease), अनेकविध कल्पना (can be made into many forms) and सम्पत् (full of potency).
A physician who knows how to fit a formulation to place, time and the individual patient is the best one; the same drug can be poison or nectar depending on how it is used.""",
    objectives=[
        "Define औषधि प्रयोग विज्ञान with its निरुक्ति and scope.",
        "State and explain the प्रशस्त भेषज लक्षण of चरक.",
        "List the points by which a formulation is studied clinically (composition, pharmacodynamics, dose, अनुपान, पथ्य, काल, कालमर्यादा, side effects).",
    ],
    terms=[
        ("औषध / भेषज", "medicine; भेषज = that which overcomes fear of disease", "निरुक्ति"),
        ("प्रयोग", "application / administration", "निरुक्ति"),
        ("प्रशस्त भेषज", "ideal drug", "च. सू. ९/७"),
        ("बहुता", "availability in plenty", "च. सू. ९/७"),
        ("तत्रयोग्यत्व", "suitability for the disease and patient", "च. सू. ९/७"),
        ("अनेकविध कल्पना", "can be made into many dosage forms", "च. सू. ९/७"),
        ("सम्पत्", "excellence of qualities (potency)", "च. सू. ९/७"),
        ("कालमर्यादा", "duration of therapy", "NCISM unit 1"),
    ],
    core=f"""
### 4.1 Meaning and scope

औषधि प्रयोग विज्ञान = औषधि (medicine) + प्रयोग (use) + विज्ञान (systematic knowledge): the science of using formulations in patients. Scope: selection of formulation, posology, अनुपान, सेवन काल, पथ्यापथ्य, duration, interactions, adverse effects, pharmacovigilance, rational prescription and dispensing — the clinical side of भैषज्य कल्पना.

### 4.2 प्रशस्त भेषज लक्षण

{shloka("ca9", "७", ["बहुता तत्रयोग्यत्वमनेकविधकल्पना", "संपच्चेति चतुष्को ऽयं द्रव्याणां गुण उच्यते"], "प्रचुरता, उस [रोग/रोगी] के लिए योग्यता, अनेक प्रकार की कल्पना [बन सकना] और सम्पत् [गुण-सम्पन्नता] — यह द्रव्यों का चतुष्क गुण कहा जाता है।")}

{table(["गुण", "Meaning", "Modern parallel"], [
    ["बहुता", "available in plenty, at the right time", "supply, sustainability, cost"],
    ["तत्रयोग्यत्व", "fit for the disease, दोष and patient", "indication, efficacy"],
    ["अनेकविध कल्पना", "can be given in many dosage forms", "formulation flexibility"],
    ["सम्पत्", "full of its natural qualities (रस-गुण-वीर्य), well-grown, well-preserved", "quality, potency, standardisation"],
])}

### 4.3 The physician's skill

{shloka("ca1", "१२३", ["योगमासां तु यो विद्याद्देशकालोपपादितम्", "पुरुषं पुरुषं वीक्ष्य स ज्ञेयो भिषगुत्तमः"], "जो इन [औषधियों] के योग को देश और काल के अनुसार, प्रत्येक पुरुष [रोगी] को देखकर जानता है, उसे उत्तम भिषक् जानना चाहिए।")}

{shloka("ca1", "१२६", ["योगादपि विषं तीक्ष्णमुत्तमं भेषजं भवेत्", "भेषजं चापि दुर्युक्तं तीक्ष्णं संपद्यते विषम्"], "उचित योग से तीक्ष्ण विष भी उत्तम औषध बन जाता है; और गलत ढंग से प्रयुक्त औषध भी तीक्ष्ण विष बन जाता है।")}

### 4.4 How each formulation is studied (NCISM format)

{table(["Heading", "What to write"], [
    ["Composition", "ingredients, chemical/phytochemical constituents"],
    ["Pharmacodynamics / kinetics", "रस-गुण-वीर्य-विपाक-प्रभाव and modern mechanism; absorption as per dosage form"],
    ["Therapeutic uses", "अवस्थानुसार — by stage of disease"],
    ["मात्रा", "dose (classical and AFI)"],
    ["अनुपान", "vehicle by disease/दोष"],
    ["पथ्यापथ्य", "diet and conduct"],
    ["सेवन काल", "time of administration"],
    ["कालमर्यादा", "duration of use"],
    ["Side effects", "adverse effects; अशुद्ध / अपक्व / अविधि सेवन जन्य व्याधि and शान्ति उपाय"],
    ["Research", "clinical evidence and updates"],
])}""",
    infographic="""
प्रशस्त भेषज = बहुता + तत्रयोग्यत्व + अनेकविध कल्पना + सम्पत् (च. सू. ९/७)
योग सही → विष भी अमृत · योग गलत → भेषज भी विष (च. सू. १/१२६)""",
    clinical="""
The चरक quartet anticipates the WHO idea of an essential medicine: available, effective for the condition, available in suitable dosage forms, and of assured quality. च. सू. १/१२६ is the classical basis for dose-dependent toxicity and for pharmacovigilance.""",
    exam=dict(
        weight="Unit 1 of Paper II carries 5 marks — prashasta bheshaja lakshana and the scope of the subject are the usual short note / MCQs.",
        long=["Define औषधि प्रयोग विज्ञान and explain its scope with the प्रशस्त भेषज लक्षण."],
        short=["प्रशस्त भेषज लक्षण", "Scope of औषधि प्रयोग विज्ञान"],
        viva=["Four qualities of an ideal drug (चरक)?", "Reference of 'योगादपि विषं तीक्ष्णम्'?", "What is कालमर्यादा?"],
    ),
    q=[
        ("Which is NOT among चरक's four drug qualities?", ["सुलभ मूल्य", "बहुता", "तत्रयोग्यत्व", "सम्पत्"], 0, "च. सू. ९/७"),
        ("'अनेकविध कल्पना' means a drug", ["can be made into many dosage forms", "has many names", "grows in many places", "cures many diseases"], 0, "च. सू. ९/७"),
        ("Badly used medicine becomes poison — reference", ["च. सू. १/१२६", "च. सू. ९/७", "सु. सू. १/६", "अ. हृ. सू. १/२"], 0, "भेषजं चापि दुर्युक्तं — च. सू. १/१२६"),
    ],
    mistakes=[
        "Writing the four 'पाद' of चिकित्सा (भिषक्, द्रव्य, उपस्थाता, रोगी) when the question asks the four गुण of द्रव्य.",
    ],
))

# ------------------------------------------------------------------ 29 single drugs herbal & mineral
NOTES.append(dict(
    n=29, units=["y2-rb2-2"], slug="single-drug-guduchi-amalaki-bhallataka-gandhaka-gairika", srcs=["sg"],
    title="एकल द्रव्य (herbal & mineral) — गुडूची, आमलकी, भल्लातक, गन्धक, गैरिक and their formulations",
    unit="Paper II · Unit 2 — Single drug (herbal & mineral) · 10 marks · term 1",
    glance="""
One drug, many dosage forms: गुडूची appears as स्वरस, चूर्ण, क्वाथ, हिम, घन (संशमनी वटी), सत्त्व, गुग्गुलु and अरिष्ट; आमलकी as स्वरस, चूर्ण, त्रिफला रसायन, च्यवनप्राश, धात्री लौह, गुटिका, क्वाथ and घृत.
भल्लातक (marking nut) is a powerful रसायन but a skin irritant — शोधन, small dose, cool पथ्य and its antidotes must be known.
गन्धक (sulphur) and गैरिक (red ochre) are the mineral single drugs — गन्धक रसायन for skin disease; गैरिक for पित्त-रक्त conditions and eye/skin applications.
The form changes the action: a cold हिम of गुडूची for छर्दि, a क्वाथ for ज्वर, a स्वरस with मधु for प्रमेह.""",
    objectives=[
        "List the formulations of गुडूची, आमलकी, भल्लातक, गन्धक and गैरिक with references and indications.",
        "Explain how the dosage form changes indication and dose.",
        "Describe भल्लातक अशुद्ध / अविधि सेवन जन्य विकार and their शान्ति उपाय.",
    ],
    terms=[
        ("अमृता / गुडूची", "Tinospora cordifolia", "शा. म. १/७"),
        ("धात्री / आमलकी", "Emblica officinalis", "शा. म. १/७"),
        ("भल्लातक / अरुष्कर", "Semecarpus anacardium", "B.R."),
        ("संशमनी वटी", "गुडूची घन वटी", "AFI II"),
        ("सत्त्व", "starch obtained from the stem by sedimentation", "गुडूची सत्त्व"),
        ("आरुष्कर शोथ", "dermatitis from भल्लातक", "शा. उ. ११/७"),
    ],
    core=f"""
### 4.1 गुडूची and आमलकी — the स्वरस reference

{shloka("sg-m1", "७", ["अमृताया रसः क्षौद्रयुक्तः सर्वप्रमेहजित्", "हरिद्राचूर्णयुक्तो वा रसो धात्र्याः समाक्षिकः"], "अमृता [गुडूची] का स्वरस मधु के साथ सब प्रमेहों को जीतता है; अथवा आमलकी का स्वरस हरिद्रा-चूर्ण और मधु के साथ [प्रमेह को जीतता है]।")}

{table(["गुडूची formulation", "Reference (syllabus)", "Main indication · dose (textbook/AFI)"], [
    ["गुडूची स्वरस", "शा. म. १/७", "प्रमेह — 10–20 ml with मधु"],
    ["गुडूच्यादि चूर्ण", "B.R. प्लीहा-यकृत्", "यकृत्-प्लीहा विकार — 3–6 g"],
    ["गुडूची क्वाथ", "B.R. ज्वर", "ज्वर — 50–100 ml"],
    ["गुडूची हिम", "B.R. छर्दि", "छर्दि, दाह — 50–100 ml"],
    ["संशमनी वटी (घन)", "AFI II", "जीर्ण ज्वर, immunity — 500 mg–1 g"],
    ["गुडूची सत्त्व", "AFI I", "पित्तज ज्वर, दाह, प्रमेह — 1–2 g"],
    ["अमृतादि गुग्गुलु", "AFI III", "वातरक्त, आमवात — 1–2 g"],
    ["अमृतारिष्ट", "AFI I", "जीर्ण ज्वर — 12–24 ml"],
])}

{table(["आमलकी formulation", "Reference (syllabus)", "Main indication"], [
    ["आमलकी स्वरस", "शा. म. १/७", "प्रमेह (with हरिद्रा + मधु), रक्तपित्त"],
    ["आमलक्यादि चूर्ण", "शा. म. ६ (चूर्ण)", "ज्वर, अरुचि"],
    ["त्रिफला रसायन", "च. चि. १", "रसायन, चक्षुष्य"],
    ["च्यवनप्राश", "AFI I", "कास, श्वास, क्षय, रसायन"],
    ["धात्री लौह", "AFI I", "अम्लपित्त, परिणामशूल, पाण्डु"],
    ["आमलक्यादि गुटिका", "शा. म. ७", "तृष्णा, मुखशोष"],
    ["फलत्रिकादि क्वाथ", "शा. म. २", "कामला, पाण्डु"],
    ["त्रिफला घृत", "शा. म. ९", "नेत्ररोग"],
])}

### 4.2 भल्लातक — रसायन with a warning

{table(["Formulation (B.R.)", "Indication"], [
    ["भल्लातक मोदक", "प्लीहा-यकृत्"], ["भल्लातक घृत", "गुल्म"], ["भल्लातक गुड / अवलेह", "अर्श"],
    ["भल्लातकादि तैल", "नाडीव्रण"], ["भल्लातकादि लेप", "कुष्ठ"], ["भल्लातकादि क्वाथ", "ऊरुस्तम्भ"],
])}

{shloka("sg-u11", "७", ["अजादुग्धतिलैर्लेपो नवनीतेन संयुतः", "शोथमारुष्करं हन्ति लेपो वा कृष्णमृत्तिकैः"], "बकरी के दूध और तिल का, नवनीत मिलाकर किया गया लेप — या काली मिट्टी का लेप — आरुष्कर [भल्लातक-जन्य] शोथ को नष्ट करता है।")}

{box("key", "भल्लातक rules: only शोधित (rubbed in brick powder, cap removed); oil the hands and lips before handling; begin with a small dose and increase gradually; give milk, ghee, rice — avoid heat, sun, spicy food. अविधि सेवन: blisters, dermatitis, burning, haematuria. Remedy: stop, नवनीत / तिल / नारिकेल external, internally milk, ghee, इमली leaf / कृष्णतिल + नारिकेल (textbook).")}

### 4.3 Mineral single drugs — गन्धक and गैरिक

{table(["गन्धक formulation", "Reference (syllabus)", "Use"], [
    ["गन्धक चूर्ण", "सिद्धयोग", "कण्डू, कुष्ठ"], ["गन्धक रसायन", "AFI II", "त्वक् रोग, रसायन, प्रमेह"],
    ["गन्धक द्रुति", "र. र. स.", "external — कुष्ठ"], ["गन्धक तैल", "र. त. ८", "कुष्ठ, व्रण"],
    ["गन्धकाद्य मलहर", "AFI II", "पामा, दद्रु, कण्डू"], ["गन्धकादि लेप", "र. र. स.", "शिरोरोग"], ["गन्धक वटी", "B.R. अग्निमान्द्य", "अजीर्ण, अग्निमान्द्य"],
])}

{table(["गैरिक formulation", "Reference (syllabus)", "Use"], [
    ["गैरिक प्रदेह", "च. चि. विसर्प", "विसर्प, दाह"], ["लघुसूतशेखर रस", "AFI II", "अम्लपित्त, शिरःशूल"],
    ["गैरिकाद्य मलहर", "AFI III", "व्रण"], ["गैरिकाद्य गुटिकाञ्जन", "B.R. नेत्ररोग", "नेत्ररोग"],
    ["गैरिक रसक्रिया", "च. चि. २६/२३५", "नेत्ररोग"], ["वर्णकर लेप", "च. चि. २५/११७", "वर्ण्य (complexion)"],
])}""",
    infographic="""
गुडूची: स्वरस (प्रमेह) · क्वाथ (ज्वर) · हिम (छर्दि) · घन (immunity) · सत्त्व (दाह) · गुग्गुलु (वातरक्त) · अरिष्ट (जीर्ण ज्वर)
आमलकी: स्वरस · चूर्ण · रसायन · च्यवनप्राश · धात्री लौह · गुटिका · क्वाथ · घृत
भल्लातक: शोधन → small dose ↑ → cool पथ्य → watch the skin""",
    clinical="""
गुडूची is widely studied as an immunomodulator; rare reports of liver injury with high-dose extracts mean liver function should be watched in long use. आमलकी is a rich source of vitamin C and polyphenols. भल्लातक contains urushiol-like phenols (bhilawanols) — contact dermatitis is common. गन्धक रसायन is used for chronic skin disease; sulphur is keratolytic and antimicrobial.""",
    exam=dict(
        weight="Paper II Unit 2 carries 10 marks; a long question usually asks all formulations of one drug (गुडूची or आमलकी), and भल्लातक side effects is a short note.",
        long=["Write the different formulations of गुडूची with their indications and dose.", "Describe the formulations of आमलकी with indications."],
        short=["भल्लातक — precautions and side-effect management", "गन्धक रसायन", "गैरिक formulations"],
        viva=["अनुपान of गुडूची स्वरस in प्रमेह?", "Which गुडूची form for छर्दि?", "Remedy for आरुष्कर शोथ?", "What is संशमनी वटी?"],
    ),
    q=[
        ("गुडूची स्वरस in प्रमेह is given with", ["मधु", "घृत", "दुग्ध", "उष्णोदक"], 0, "अमृताया रसः क्षौद्रयुक्तः — शा. म. १/७"),
        ("आमलकी स्वरस in प्रमेह is combined with", ["हरिद्रा चूर्ण + मधु", "पिप्पली", "त्रिकटु", "गुड"], 0, "शा. म. १/७"),
        ("Lepa for आरुष्कर शोथ (शार्ङ्गधर)", ["अजादुग्ध-तिल-नवनीत", "गोमूत्र-हरिद्रा", "चूर्णोदक", "मधु-घृत"], 0, "शा. उ. ११/७"),
    ],
    mistakes=[
        "Giving भल्लातक without शोधन or in a hot season/पित्त प्रकृति without precautions.",
    ],
))

# ------------------------------------------------------------------ 30 bhasma, shuddha, pishti therapeutics
NOTES.append(dict(
    n=30, units=["y2-rb2-3"], slug="bhasma-shuddha-pishti-prayoga", srcs=["sg"],
    title="भस्म, शुद्ध द्रव्य और पिष्टी — clinical use: dose, अनुपान, indications, side effects",
    unit="Paper II · Unit 3 — Single drug (भस्म, शुद्ध & पिष्टी) · 15 marks · term 2",
    glance="""
This unit is the clinical side of Notes 12, 18–21: for each भस्म / शुद्ध द्रव्य / पिष्टी know composition, dose, अनुपान, अवस्थानुसार uses, पथ्य and side effects.
Doses are small — 15–30 mg for स्वर्ण, ताम्र, वज्र; 125–250 mg for most others; 250–500 mg for calcium भस्म — and the अनुपान decides the direction of action.
अभ्रक भस्म, शार्ङ्गधर says, removes death, ageing and greying, and with suitable अनुपान cures the corresponding diseases.
अशुद्ध, अपक्व or अविधि सेवन gives specific disorders with classical remedies (Note 23).""",
    objectives=[
        "Give dose, अनुपान, main indications and precautions of each भस्म, शुद्ध द्रव्य and पिष्टी in the syllabus.",
        "Explain the role of अनुपान in directing a भस्म.",
        "State side effects of improperly processed or misused mineral drugs and their management.",
    ],
    terms=[
        ("भस्म", "calcined powder of a metal/mineral", "शा. म. ११"),
        ("शुद्ध द्रव्य", "drug used after शोधन only (no मारण)", "शिलाजतु, गन्धक, गैरिक, काङ्क्षी, टङ्कण"),
        ("पिष्टी", "levigated, fire-free powder", "मुक्ता, प्रवाल"),
        ("अवस्थानुसार", "according to stage of disease", "NCISM format"),
        ("कालमर्यादा", "duration of therapy", "NCISM format"),
    ],
    core=f"""
### 4.1 अनुपान directs the भस्म

{shloka("sg-m11", "६५", ["मृतं त्वभ्रं हरेन्मृत्युं जरापलितनाशनम्", "अनुपानैश्च संयुक्तं तत्तद्रोगहरं परम्"], "मृत [भस्म] अभ्रक मृत्यु को हरता है, जरा और पलित का नाश करता है; और [उचित] अनुपानों के साथ वह उन-उन रोगों को हरने में श्रेष्ठ है।")}

### 4.2 भस्म — clinical table (textbook / AFI doses)

{table(["भस्म", "Dose", "Common अनुपान", "Main indications", "Caution"], [
    ["अभ्रक", "125–250 mg", "मधु, पिप्पली, घृत", "कास, श्वास, क्षय, प्रमेह, रसायन", "सचन्द्र भस्म → प्रमेह"],
    ["स्वर्णमाक्षिक", "125–250 mg", "मधु, त्रिफला", "पाण्डु, कामला, अनिद्रा, प्रमेह", "—"],
    ["स्वर्ण", "15–30 mg", "मधु, घृत, दुग्ध", "क्षय, मेधा, रसायन, विष", "costly; check purity"],
    ["रजत", "30–125 mg", "मधु, दुग्ध", "वात-पित्त विकार, स्मृतिक्षय, प्रमेह", "—"],
    ["लौह", "60–250 mg", "त्रिफला, मधु", "पाण्डु, कामला, प्लीहा, रसायन", "constipation, dark stools"],
    ["ताम्र", "15–30 mg", "मधु, धात्री", "अम्लपित्त, परिणामशूल, यकृत्, शोथ", "वमन, भ्रम if impure"],
    ["वङ्ग", "125–250 mg", "मधु, गुडूची", "प्रमेह, शुक्रदोष, श्वेतप्रदर", "—"],
    ["नाग", "30–60 mg", "मधु, हरिद्रा", "प्रमेह, अर्श, ग्रहणी", "lead load — short courses"],
    ["यशद", "60–125 mg", "मधु", "प्रमेह, नेत्ररोग, व्रण", "—"],
    ["कासीस", "60–125 mg", "मधु", "पाण्डु, श्वित्र", "gastric upset"],
    ["वज्र", "2–4 mg", "मधु, घृत", "रसायन, हृद्रोग", "rarely used"],
    ["कपर्द", "125–250 mg", "मधु, उष्णोदक", "परिणामशूल, अग्निमान्द्य", "—"],
    ["शङ्ख", "250–500 mg", "उष्णोदक, लवण भास्कर", "अम्लपित्त, शूल, ग्रहणी", "—"],
    ["गोदन्ती", "250–500 mg", "मधु, घृत", "जीर्ण ज्वर, शिरःशूल, प्रदर", "—"],
    ["मुक्ता / प्रवाल भस्म", "125–250 mg", "मधु, च्यवनप्राश", "कास, क्षय, अस्थिक्षय", "—"],
])}

### 4.3 शुद्ध द्रव्य and पिष्टी

{table(["Drug", "Dose", "अनुपान", "Main indications"], [
    ["शुद्ध शिलाजतु", "250–500 mg", "दुग्ध, जल", "प्रमेह, मेदोरोग, रसायन, अश्मरी"],
    ["शुद्ध गन्धक", "125–500 mg", "दुग्ध, घृत", "कुष्ठ, कण्डू, आमवात"],
    ["शुद्ध गैरिक", "250–500 mg", "मधु, जल", "रक्तपित्त, दाह, नेत्र"],
    ["शुद्ध काङ्क्षी (स्फटिका)", "125–250 mg", "मधु, जल", "रक्तस्राव, प्रदर, कास"],
    ["शुद्ध टङ्कण", "125–250 mg", "मधु", "कास, श्वास, कफ"],
    ["मुक्ता पिष्टी", "125–250 mg", "मधु, गुलकन्द, च्यवनप्राश", "दाह, उच्च रक्तचाप, अनिद्रा, हृद्रोग"],
    ["प्रवाल पिष्टी", "125–250 mg", "मधु, गुलकन्द, दुग्ध", "रक्तपित्त, अम्लपित्त, कास"],
])}

{box("key", "Write every answer in the NCISM order: composition → pharmacodynamics/kinetics → therapeutic properties → अवस्थानुसार use → मात्रा → अनुपान → पथ्यापथ्य → सेवन काल → कालमर्यादा → side effects → अशुद्ध/अपक्व/अविधि सेवन जन्य व्याधि and शान्ति उपाय → research.")}""",
    infographic="""
मात्रा ladder: वज्र 2–4 mg < स्वर्ण/ताम्र 15–30 mg < नाग/रजत 30–125 mg < अभ्रक/वङ्ग/लौह 125–250 mg < शङ्ख/गोदन्ती/शिलाजतु 250–500 mg
अनुपान → दिशा: मधु (कफ) · घृत/दुग्ध (वात-पित्त) · त्रिफला (पाण्डु) · च्यवनप्राश (रसायन)""",
    clinical="""
For mineral preparations: take a baseline history (kidney, liver disease, pregnancy), prescribe licensed products with batch numbers, limit course length (typically weeks, with breaks), and check haemoglobin, liver and kidney function, and blood lead/mercury where relevant in long courses. Report suspected adverse reactions (Note 36).""",
    exam=dict(
        weight="Paper II Unit 3 carries 15 marks: a long question on one भस्म in NCISM format plus short notes on पिष्टी or शुद्ध द्रव्य.",
        long=["Write the therapeutic profile of अभ्रक भस्म (composition, dose, अनुपान, uses, side effects).", "Write the therapeutic profile of लौह भस्म."],
        short=["मुक्ता पिष्टी", "शुद्ध शिलाजतु", "Role of अनुपान in भस्म चिकित्सा", "ताम्र भस्म — side effects and remedy"],
        viva=["Dose of स्वर्ण भस्म?", "अनुपान of लौह भस्म in पाण्डु?", "Which पिष्टी for उच्च रक्तचाप/दाह?", "Why give a भस्म with मधु?"],
    ),
    q=[
        ("Usual dose of ताम्र भस्म", ["15–30 mg", "250–500 mg", "1–2 g", "3–6 g"], 0, "textbook / AFI"),
        ("अभ्रक भस्म is said to remove", ["जरा, पलित", "only कास", "only ज्वर", "only कुष्ठ"], 0, "जरापलितनाशनम् — शा. म. ११/६५"),
        ("A drug used only after शोधन (not मारण)", ["शिलाजतु", "लौह", "ताम्र", "वङ्ग"], 0, "शुद्ध द्रव्य"),
    ],
    mistakes=[
        "Writing gram doses for metal भस्म — they are milligram doses.",
    ],
))

# ------------------------------------------------------------------ 31 aushadhi kalpa I (rasa compounds)
NOTES.append(dict(
    n=31, units=["y2-rb2-4"], slug="aushadhi-kalpa-rasa-yoga", srcs=["sg"],
    title="औषधि कल्प I — खरलीय, पर्पटी, कूपीपक्व और पोट्टली रस योग (आरोग्यवर्धिनी, चन्द्रप्रभा, सूतशेखर, मकरध्वज …)",
    unit="Paper II · Unit 4 — Aushadhi Kalpa I (compound formulations) · 15 marks · term 2",
    glance="""
Paper II Unit 4 lists about thirty रस-based compound formulations; the exam asks composition, dose, अनुपान, uses and precautions of any one.
Most are खरलीय रसायन (कज्जली or भस्म + herbs triturated with भावना liquids); a few are पर्पटी (पञ्चामृत, बोल), कूपीपक्व (स्वर्णवङ्ग, मकरध्वज, समीरपन्नग) or पोट्टली (हेमगर्भ).
शार्ङ्गधर gives several of them directly — चन्द्रप्रभा (म. ७), आनन्दभैरव, इच्छाभेदी, वसन्तकुसुमाकर (म. १२).
Learn them in groups by system: ज्वर, श्वास-कास, अम्लपित्त, वातव्याधि, प्रमेह, उदर-विबन्ध, बाल रोग, गर्भ रक्षा.""",
    objectives=[
        "Describe composition, dose, अनुपान and indications of the syllabus रस योग.",
        "Group them by type (खरलीय, पर्पटी, कूपीपक्व, पोट्टली) and by system.",
        "State precautions (Schedule E(1), पथ्य, duration) and side effects.",
    ],
    terms=[
        ("खरलीय", "made by trituration", "आरोग्यवर्धिनी"),
        ("कज्जली", "पारद + गन्धक trituration", "most रस योग"),
        ("भावना", "trituration with a liquid till dry", "all खरलीय"),
        ("इच्छाभेदी", "purgative 'at will' (stops with cold water)", "शा. म. १२/१४०"),
        ("वसन्तकुसुमाकर", "a प्रमेह / रसायन रस with स्वर्ण", "शा. म. १२/१४२–१४६"),
        ("चन्द्रप्रभा", "a वटी for प्रमेह and मूत्र रोग", "शा. म. ७/४०–४९"),
    ],
    core=f"""
### 4.1 शार्ङ्गधर references

{shloka("sg-m7", "४५", ["चन्द्रप्रभेति विख्याता सर्वरोगप्रणाशिनी", "प्रमेहान्विंशतिं कृच्छ्रं मूत्राघातं तथाऽश्मरीम्"], "यह चन्द्रप्रभा नाम से विख्यात, सब रोगों का नाश करने वाली [गुटिका] है — बीस प्रमेह, मूत्रकृच्छ्र, मूत्राघात और अश्मरी [को नष्ट करती है]।", part=True)}

{shloka("sg-m12", "११७–११८", ["दरदं वत्सनाभं च मरिचं टङ्कणं कणाम्", "चूर्णयेत्समभागेन रसो ह्यानन्दभैरवः", "गुञ्जैकं वा द्विगुञ्जं वा बलं ज्ञात्वा प्रयोजयेत्"], "दरद [हिङ्गुल], वत्सनाभ, मरिच, टङ्कण और पिप्पली — समभाग चूर्ण करें; यह आनन्दभैरव रस है। बल देखकर एक या दो गुञ्जा की मात्रा में प्रयोग करें।", part=True)}

{shloka("sg-m12", "१४०–१४१", ["दरदं टङ्कणं शुण्ठी पिप्पली चेति कार्षिकाः", "हेमाह्वा पलमात्रा स्याद्दन्तीबीजं च तत्समम्", "विचूर्ण्यैकत्र सर्वाणि गोदुग्धेनैव पाययेत्", "त्रिगुञ्जं रेचनं दद्याद्विष्टम्भाध्मानरोगिषु"], "दरद, टङ्कण, शुण्ठी और पिप्पली — एक-एक कर्ष; हेमाह्वा [स्वर्णक्षीरी] एक पल और उतना ही दन्ती-बीज। सबको एक साथ चूर्ण करके गोदुग्ध से पिलाएँ; विष्टम्भ और आध्मान के रोगियों में तीन गुञ्जा का रेचन दें।")}

{shloka("sg-m12", "१४६", ["कुसुमाकर इत्येष वसन्तपदपूर्वकः", "गुञ्जाद्वयं ददीतास्य मधुना सर्वमेहनुत्"], "यह 'वसन्त' शब्द से आरम्भ होने वाला कुसुमाकर [वसन्तकुसुमाकर] है; इसकी दो गुञ्जा मधु के साथ दें — यह सब मेहों को नष्ट करता है।")}

### 4.2 Syllabus रस योग (AFI-based summary; doses in mg)

{table(["योग (type)", "Key ingredients", "Dose · अनुपान", "Main uses"], [
    ["आरोग्यवर्धिनी (ख)", "कज्जली, लौह, अभ्रक, ताम्र भस्म, त्रिफला, शिलाजतु, गुग्गुलु, चित्रक, कटुकी; निम्ब भावना", "250–500 · जल", "यकृत् रोग, कुष्ठ, मेदोरोग, शोथ"],
    ["कुमारकल्याण (ख)", "रससिन्दूर, मुक्ता, स्वर्ण, अभ्रक, लौह, स्वर्णमाक्षिक; कुमारी भावना", "30–60 · मधु", "बाल रोग — ज्वर, कास, अतिसार"],
    ["गर्भपाल (ख)", "रससिन्दूर, वङ्ग, लौह, दालचीनी आदि", "125–250 · दुग्ध", "गर्भ रक्षा, गर्भिणी विकार"],
    ["चन्द्रप्रभा वटी", "शिलाजतु, गुग्गुलु, लौह, त्रिफला, त्रिकटु, कर्पूर (चन्द्रप्रभा) आदि (शा. म. ७/४०–४४)", "250–500 · जल, दुग्ध", "प्रमेह, मूत्रकृच्छ्र, अश्मरी"],
    ["प्रवाल पञ्चामृत (ख)", "प्रवाल, मुक्ता, शङ्ख, शुक्ति, कपर्द भस्म; अर्कक्षीर भावना", "125–250 · मधु", "अम्लपित्त, गुल्म, हृद्रोग"],
    ["आनन्दभैरव (ख)", "हिङ्गुल, वत्सनाभ, मरिच, टङ्कण, पिप्पली (शा. म. १२/११७)", "125 · मधु", "अतिसार, ज्वर"],
    ["योगेन्द्र रस (ख)", "रससिन्दूर, स्वर्ण, अभ्रक, मुक्ता, वङ्ग, कान्त लौह", "60–125 · मधु, त्रिफला", "वातव्याधि, प्रमेह, हृद्रोग"],
    ["लक्ष्मीविलास (ख)", "अभ्रक, कज्जली, कर्पूर, जातीफल आदि", "125–250 · मधु", "प्रतिश्याय, कास, रसायन"],
    ["वसन्तकुसुमाकर (ख)", "स्वर्ण, रजत, अभ्रक, लौह, नाग/वङ्ग, प्रवाल, मुक्ता; भावना (शा. म. १२/१४२–१४६)", "125 · मधु", "प्रमेह, रसायन"],
    ["वसन्तमालती (ख)", "स्वर्ण, मुक्ता, हिङ्गुल, मरिच, खर्पर; नवनीत + निम्बू", "125–250 · मधु, पिप्पली", "जीर्ण ज्वर, क्षय"],
    ["बृहत् वातचिन्तामणि (ख)", "स्वर्ण, रजत, अभ्रक, लौह, प्रवाल, मुक्ता, रससिन्दूर", "60–125 · मधु", "वातव्याधि, पक्षाघात"],
    ["शङ्ख वटी", "शङ्ख भस्म, वत्सनाभ, त्रिकटु, लवण; निम्बू भावना", "250–500 · उष्णोदक", "अजीर्ण, शूल, अग्निमान्द्य"],
    ["श्वासकुठार (ख)", "कज्जली, वत्सनाभ, टङ्कण, मनःशिला, मरिच, त्रिकटु", "125–250 · मधु, आर्द्रक", "श्वास, कास, प्रतिश्याय"],
    ["कामदुधा (ख)", "मुक्ता, प्रवाल, शङ्ख, कपर्द, गैरिक, गुडूची सत्त्व", "250–500 · घृत/जल", "अम्लपित्त, दाह, ज्वर"],
    ["सूतशेखर (ख)", "रससिन्दूर, स्वर्ण, त्रिकटु, ताम्र, शङ्ख, धत्तूर बीज आदि; भृङ्गराज भावना", "125–250 · मधु", "अम्लपित्त, छर्दि, शूल"],
    ["नवायस लौह", "लौह भस्म + त्रिफला, त्रिकटु, मुस्ता, विडङ्ग, चित्रक (च. चि. १६/७०)", "250–500 · मधु/घृत", "पाण्डु, कामला"],
    ["इच्छाभेदी (ख)", "हिङ्गुल, टङ्कण, शुण्ठी, पिप्पली, स्वर्णक्षीरी, जयपाल/दन्ती (शा. म. १२/१४०)", "60–125 · शीतल जल", "विबन्ध, आध्मान (शोधन)"],
    ["क्रिमिकुठार (ख)", "कर्पूर, कुटज, विडङ्ग, हिङ्गुल, पलाश बीज आदि", "125–250 · मुस्ता क्वाथ", "कृमि"],
    ["पञ्चामृत पर्पटी (प)", "कज्जली + लौह, अभ्रक, ताम्र भस्म", "125–250 · भुना जीरा, मधु", "ग्रहणी, अतिसार"],
    ["बोल पर्पटी (प)", "कज्जली + बोल (रक्तबोल)", "125–250 · मधु", "रक्तप्रदर, रक्तार्श"],
    ["स्वर्णवङ्ग (कू)", "वङ्ग, पारद, गन्धक, नवसादर — तलस्थ", "125–250 · मधु", "प्रमेह, श्वेतप्रदर, शुक्रदोष"],
    ["मकरध्वज (कू)", "स्वर्ण, पारद, गन्धक — गलस्थ", "60–125 · पान, मधु", "वाजीकरण, हृद्रोग, रसायन"],
    ["समीरपन्नग (कू)", "पारद, गन्धक, हरताल, मनःशिला, सोमल", "60–125 · पान, मधु", "श्वास, वातव्याधि"],
    ["हेमगर्भ पोट्टली (पो)", "स्वर्ण, पारद, गन्धक, मुक्ता, शङ्ख (शा. म. १२/९६–११२ variants)", "60–125 · घृत, मरिच", "कास, श्वास, क्षय"],
])}

ख = खरलीय · प = पर्पटी · कू = कूपीपक्व · पो = पोट्टली.""",
    infographic="""
By system: ज्वर — आनन्दभैरव, वसन्तमालती · श्वास — श्वासकुठार, समीरपन्नग, हेमगर्भ · अम्लपित्त — सूतशेखर, कामदुधा, प्रवाल पञ्चामृत
प्रमेह — चन्द्रप्रभा, वसन्तकुसुमाकर, स्वर्णवङ्ग · वात — योगेन्द्र, बृहत् वातचिन्तामणि · यकृत् — आरोग्यवर्धिनी · पाण्डु — नवायस लौह
उदर — इच्छाभेदी, शङ्ख वटी, क्रिमिकुठार · ग्रहणी — पञ्चामृत पर्पटी · बाल — कुमारकल्याण · गर्भ — गर्भपाल · वाजीकरण — मकरध्वज""",
    clinical="""
Products with पारद, हिङ्गुल, वत्सनाभ, हरताल, मनःशिला, जयपाल or सोमल are Schedule E(1) — prescribe short courses, avoid in pregnancy (except those designed for it, under supervision), renal or hepatic disease, and do not combine several mercurials. Ask about other supplements to avoid cumulative metal intake.""",
    exam=dict(
        weight="Paper II Unit 4 carries 15 marks: one long answer on a single योग (composition, method, dose, अनुपान, uses, precautions) plus short notes.",
        long=["Describe आरोग्यवर्धिनी वटी — reference, composition, method, dose, अनुपान, indications, precautions.", "Describe चन्द्रप्रभा वटी according to शार्ङ्गधर."],
        short=["सूतशेखर रस", "इच्छाभेदी रस", "पञ्चामृत पर्पटी", "मकरध्वज", "श्वासकुठार रस"],
        viva=["Which योग has 'चन्द्रप्रभा' (कर्पूर) as first drug?", "अनुपान that stops इच्छाभेदी purgation?", "One तलस्थ कूपीपक्व योग?", "Dose of आनन्दभैरव (शार्ङ्गधर)?"],
    ),
    q=[
        ("आनन्दभैरव रस dose (शार्ङ्गधर)", ["1–2 गुञ्जा", "1 कर्ष", "1 पल", "6 माष"], 0, "गुञ्जैकं वा द्विगुञ्जं — शा. म. १२/११८"),
        ("वसन्तकुसुमाकर is mainly for", ["प्रमेह", "विबन्ध", "कृमि", "अतिसार"], 0, "सर्वमेहनुत् — शा. म. १२/१४६"),
        ("Example of a कूपीपक्व योग", ["मकरध्वज", "आरोग्यवर्धिनी", "चन्द्रप्रभा", "शङ्ख वटी"], 0, "गलस्थ product"),
    ],
    mistakes=[
        "Mixing up आरोग्यवर्धिनी (यकृत्, कुष्ठ) with चन्द्रप्रभा (प्रमेह, मूत्र रोग).",
    ],
))
