"""AyUG-KS Paper II notes 23-24: excretion; special senses, sleep and dreams (AaptaKosha editorial, AI-drafted)."""
from ks2_notes_lib import shloka, box

NOTES = []

# ------------------------------------------------------------ 23 excretion
NOTES.append(dict(
    n=23, slug="physiology-of-excretion-mutra-sveda-purisha",
    title="Physiology of excretion — kidney, urine formation, micturition, skin and मूत्र-स्वेद-पुरीष",
    unit="Paper II · Unit 23 — Physiology of Excretion",
    glance="""
The kidneys filter about 180 L of plasma a day (GFR ≈ 125 mL/min) and return about 99% of it; the remaining 1–1.5 L leaves as urine carrying urea, creatinine, uric acid, excess salts, acid and water.
Urine forms in three steps — glomerular filtration, tubular reabsorption, tubular secretion — and is concentrated by the loop of Henle (countercurrent) and ADH acting on the collecting duct.
Micturition is a spinal (sacral S2–S4) reflex under voluntary control from the brain; the skin excretes water and salt as sweat, the lungs CO₂, the gut faeces and bile pigments.
In आयुर्वेद, the three मल — पुरीष, मूत्र, स्वेद — are waste yet support the body in normal measure: पुरीष gives उपस्तम्भ (support), मूत्र does बस्तिपूरण-विक्लेदन (fills the bladder, removes moisture), स्वेद does क्लेदविधृति and त्वक्-सौकुमार्य.
सुश्रुत: countless fine मूत्रवह नाडी from the पक्वाशय fill the बस्ति constantly, like rivers filling the ocean.""",
    objectives=[
        "Describe the functional anatomy of the nephron, renal blood flow and the juxtaglomerular apparatus.",
        "Explain glomerular filtration (forces, GFR, its regulation), tubular reabsorption and secretion, and renal clearance.",
        "Explain concentration and dilution of urine (countercurrent mechanism, ADH), and the normal characteristics of urine.",
        "Describe the physiology of micturition and the excretory roles of skin, lungs, liver and gut.",
        "Explain मूत्र, स्वेद and पुरीष — formation, कर्म, स्रोतस्, अञ्जलि प्रमाण, वृद्धि-क्षय — with references and correlate with excretory physiology.",
    ],
    terms=[
        ("मल", "waste product that also supports the body in normal measure", "सु. सू. १५"),
        ("मूत्र", "urine", "सु. नि. ३/२१"),
        ("बस्ति", "urinary bladder; a प्राणायतन", "सु. नि. ३/२०"),
        ("मूत्रवह नाडी / स्रोतस्", "urine-carrying channels; मूल बस्ति and वङ्क्षण (चरक)", "च. वि. ५/८; सु. नि. ३/२१"),
        ("विक्लेदन / क्लेदवाहन", "removal of excess moisture — कर्म of मूत्र", "सु. सू. १५"),
        ("स्वेद", "sweat — मल of मेद", "च. चि. १५/१८"),
        ("स्वेदवह स्रोतस्", "sweat channels; मूल मेद and लोमकूप", "च. वि. ५/८"),
        ("पुरीष", "faeces; उपस्तम्भ (support)", "सु. सू. १५"),
        ("किट्ट", "waste fraction of digestion", "च. चि. १५/१८"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Kidney and nephron
- About **1 million nephrons per kidney**; cortical (≈ 85%, short loops) and juxtamedullary (long loops — concentrate urine).
- Nephron: **glomerulus + Bowman's capsule** (renal corpuscle) → **PCT** → **loop of Henle** (thin descending, thin + thick ascending) → **DCT** → **collecting duct**.
- **Juxtaglomerular apparatus:** macula densa (senses NaCl in the DCT), juxtaglomerular cells (secrete **renin**), extraglomerular mesangium.
- **Renal blood flow ≈ 1.1–1.2 L/min (≈ 20–25% of cardiac output)**; renal plasma flow ≈ 650 mL/min; **filtration fraction ≈ 0.2**.
- **Non-excretory functions:** erythropoietin, renin, activation of vitamin D (1α-hydroxylase → calcitriol), gluconeogenesis in prolonged fasting, acid–base balance.

#### 4.2 Glomerular filtration
- **GFR ≈ 125 mL/min (≈ 180 L/day)**; filtrate is plasma without proteins and cells.
- **Forces (Guyton values):** glomerular capillary hydrostatic pressure ≈ 60 mmHg (out) − Bowman's capsule pressure ≈ 18 mmHg − glomerular oncotic pressure ≈ 32 mmHg = **net filtration ≈ 10 mmHg**.
- **Filtration barrier:** fenestrated endothelium, basement membrane (negatively charged), podocyte slit diaphragms — size and charge selective (albumin largely held back).
- **Regulation:** **autoregulation** keeps GFR steady over mean BP ≈ 80–180 mmHg (myogenic response + **tubuloglomerular feedback** via macula densa); sympathetic stimulation, angiotensin II (efferent constriction), prostaglandins, ANP.

#### 4.3 Tubular reabsorption and secretion
| Segment | Main work |
|---|---|
| **PCT** | reabsorbs ≈ 65% of filtered Na⁺, water, K⁺, Cl⁻; **all glucose and amino acids**; most HCO₃⁻; secretes H⁺, organic acids/bases (PAH, drugs) |
| **Loop of Henle** | descending limb permeable to water; **thick ascending limb** pumps Na⁺-K⁺-2Cl⁻ (loop diuretic target), impermeable to water → creates medullary hyperosmolality |
| **DCT** | Na⁺-Cl⁻ reabsorption (thiazide target), Ca²⁺ reabsorption (PTH) |
| **Collecting duct** | **aldosterone** → Na⁺ reabsorption, K⁺ and H⁺ secretion; **ADH** → aquaporin-2 → water reabsorption |

- **Renal threshold for glucose ≈ 180–200 mg/dL** (plasma); above it glucose appears in urine (glycosuria). Tubular maximum (Tm) for glucose ≈ 375 mg/min.
- **Countercurrent multiplier** (loop of Henle) + **countercurrent exchanger** (vasa recta) + **urea recycling** build a medullary gradient up to ≈ 1200 mOsm/L; with high ADH urine can be concentrated to ≈ 1200 mOsm/L, without ADH diluted to ≈ 50 mOsm/L.

#### 4.4 Clearance
**Clearance = (U × V) ÷ P.** Inulin clearance = **GFR** (freely filtered, neither reabsorbed nor secreted); **PAH clearance = effective renal plasma flow**; creatinine clearance approximates GFR in practice (eGFR formulas use serum creatinine). Normal serum creatinine ≈ 0.6–1.2 mg/dL; blood urea ≈ 15–40 mg/dL *(lab-specific)*.

#### 4.5 Normal urine
Volume **1–1.5 L/day** (oliguria < 400 mL, anuria < 100 mL, polyuria > 3 L); pale yellow (urochrome); specific gravity **1.003–1.030**; pH ≈ 6 (range 4.5–8); osmolality 50–1200 mOsm/L; no glucose, protein (< 150 mg/day), blood or ketones normally. Main solutes: urea, creatinine, uric acid, Na⁺, K⁺, Cl⁻, phosphate, ammonium.

#### 4.6 Micturition
- Bladder (detrusor) fills with little pressure rise (plasticity); first desire to void ≈ 150 mL, marked fullness ≈ 300–400 mL *(verify)*.
- **Micturition reflex:** stretch receptors → pelvic nerve → **sacral cord S2–S4** → parasympathetic pelvic nerve → detrusor contracts, internal sphincter opens; **pudendal nerve** relaxes the external (voluntary) sphincter. Sympathetic (hypogastric, L1–L2) favours storage. Pontine micturition centre coordinates; the cortex gives voluntary control (learned in childhood).
- Lesions: above the sacral cord → automatic (reflex) bladder; sacral/afferent damage → atonic overflow bladder.

#### 4.7 Other excretory routes
- **Skin:** about 2–4 million **eccrine** sweat glands (sympathetic **cholinergic** — thermoregulation; sweat is hypotonic, NaCl conserved by aldosterone), **apocrine** glands (axilla, groin; odour after bacterial action). Insensible water loss through skin and lungs ≈ 600–800 mL/day; sweating can reach 1–2 L/hour in hard work in heat.
- **Lungs:** CO₂, water vapour, volatile substances. **Liver/gut:** bilirubin and drugs in bile; faeces — undigested residue, bacteria, water, bile pigments (**defecation reflex**: rectal distension → pelvic nerves; voluntary external anal sphincter).

### Part B — आयुर्वेदीय correlation: मूत्र, स्वेद, पुरीष

#### 4.8 The three मल — normal कर्म

{shloka("सु. सू. १५ (मलकर्म-प्रकरण)", "su15", ["पुरीषमुपस्तम्भं वाय्वग्निधारणं च बस्तिपूरणविक्लेदकृन्मूत्रं स्वेदः क्लेदत्वक्सौकुमार्यकृत्"], "पुरीष उपस्तम्भ [शरीर का सहारा] तथा वायु और अग्नि का धारण करता है; मूत्र बस्ति को भरता है और विक्लेदन [अतिरिक्त क्लेद/जल का निष्कासन] करता है; स्वेद क्लेद [त्वचा की नमी] और त्वचा की कोमलता बनाए रखता है।")}

{shloka("च. चि. १५/१८", "ci15", ["किट्टमन्नस्य विण्मूत्रं, रसस्य तु कफोऽसृजः", "पित्तं, मांसस्य खमला, मलः स्वेदस्तु मेदसः"], "अन्न का किट्ट [मल] विष्ठा और मूत्र है; रस का मल कफ, रक्त का पित्त, मांस के ख-मल [कान-नाक आदि के मल] और मेद का मल स्वेद है।")}

#### 4.9 How मूत्र is formed — सुश्रुत

{shloka("सु. नि. ३/२१–२२", "suni3", ["पक्वाशयगतास्तत्र नाड्यो मूत्रवहास्तु याः", "तर्पयन्ति सदा मूत्रं सरितः सागरं यथा", "सूक्ष्मत्वान्नोपलभ्यन्ते मुखान्यासां सहस्रशः"], "पक्वाशय में स्थित जो मूत्रवह नाडियाँ हैं, वे बस्ति को सदा मूत्र से भरती रहती हैं, जैसे नदियाँ समुद्र को। इनके हज़ारों मुख सूक्ष्म होने के कारण दिखाई नहीं देते।", part=True)}

{shloka("सु. नि. ३/२३–२४", "suni3", ["जाग्रतः स्वपतश्चैव स निःस्यन्देन पूर्यते", "आमुखात्सलिले न्यस्तः पार्श्वेभ्यः पूर्यते नवः", "घटो यथा तथा विद्धि बस्तिर्मूत्रेण पूर्यते"], "जागते और सोते हुए भी वह [बस्ति] निरन्तर रिसाव से भरता रहता है; जैसे मुख तक जल में रखा नया घड़ा अपनी दीवारों [पार्श्व] से भर जाता है, वैसे ही बस्ति मूत्र से भरता है — ऐसा जानो।", part=True)}

{shloka("सु. नि. ३/२०", "suni3", ["अलाब्वा इव रूपेण सिरास्नायुपरिग्रहः", "मूत्राशयो मलाधारः प्राणायतनमुत्तमम्"], "बस्ति का आकार तुम्बी [अलाबु] जैसा है, वह सिराओं और स्नायुओं से घिरा है; वह मूत्र का आशय, मल का आधार और उत्तम प्राणायतन है।")}

{box("key", "सुश्रुत's model: मूत्र is the fluid part of the अन्न-किट्ट, carried by **countless invisible नाडी** and filling the बस्ति **day and night, continuously** (जाग्रतः स्वपतश्च). Modern parallel: about a million nephrons per kidney (invisible to the eye) produce urine continuously, and ureteric peristalsis fills the bladder steadily. The पक्वाशय origin is a classical concept; anatomically urine comes from the kidneys — say both in an exam.")}

#### 4.10 स्रोतस् and quantity

{shloka("च. वि. ५/८", "vi5", ["मूत्रवहानां स्रोतसां बस्तिर्मूलं वङ्क्षणौ च"], "मूत्रवह स्रोतसों का मूल बस्ति और दोनों वङ्क्षण हैं।", part=True)}

{shloka("च. वि. ५/८", "vi5", ["स्वेदवहानां स्रोतसां मेदो मूलं लोमकूपाश्च"], "स्वेदवह स्रोतसों का मूल मेद और लोमकूप [रोमछिद्र] हैं।", part=True)}

- पुरीषवह: पक्वाशय and स्थूलगुद (च. वि. ५/८). सुश्रुत's मूत्रवह मूल: बस्ति and मेढ्र (सु. शा. ९/१२).
- **Quantity** (च. शा. ७/१५): पुरीष **७ अञ्जलि**, मूत्र **४ अञ्जलि**; स्वेद is counted within the १० अञ्जलि of उदक (body water that "comes out of the hair-pores bound with heat and is called स्वेद").

#### 4.11 वृद्धि and क्षय of the मल

{shloka("सु. सू. १५ (क्षय-प्रकरण)", "su15", ["मूत्रक्षये बस्तितोदोऽल्पमूत्रता च"], "मूत्र-क्षय में बस्ति में तोद [चुभन] और मूत्र की अल्पता होती है।", part=True)}

{shloka("सु. सू. १५ (क्षय-प्रकरण)", "su15", ["स्वेदक्षये स्तब्धरोमकूपता त्वक्शोषः", "स्पर्शवैगुण्यं स्वेदनाशश्च तत्राभ्यङ्गः स्वेदोपयोगश्च"], "स्वेद-क्षय में रोमकूपों की स्तब्धता, त्वचा का सूखना, स्पर्श-ज्ञान में विकृति और स्वेद का नाश होता है; उसमें अभ्यङ्ग और स्वेदन का प्रयोग [चिकित्सा] है।", part=True)}

| मल | वृद्धि (सु. सू. १५) | क्षय (सु. सू. १५) |
|---|---|---|
| पुरीष | आटोप, कुक्षिशूल | हृदय-पार्श्व पीडा, सशब्द वायु का ऊर्ध्वगमन, कुक्षि में संचरण |
| मूत्र | मूत्रवृद्धि, मुहुर्मुहुः प्रवृत्ति, बस्तितोद, आध्मान | बस्तितोद, अल्पमूत्रता |
| स्वेद | त्वचा का दौर्गन्ध्य, कण्डू | स्तब्ध रोमकूप, त्वक्शोष, स्पर्शवैगुण्य, स्वेदनाश |

Holding back the urges of मूत्र and पुरीष (वेगधारण) is a cause of disease — see the Mala note (Unit 12) and च. सू. ७.""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ```
>  Plasma 650 mL/min ─filter 125 mL/min (net 10 mmHg)─▶ PCT (65% back; all glucose)
>     ─▶ Loop (gradient) ─▶ DCT ─▶ Collecting duct (ADH water · aldosterone Na⁺) ─▶ 1–1.5 L/day
>     ─▶ ureter ─▶ bladder ─(S2–S4 reflex, pudendal voluntary)─▶ micturition
>
>  अन्न ──पाक──▶ सार (रस) + किट्ट ──▶ पुरीष (उपस्तम्भ) · मूत्र (बस्तिपूरण, विक्लेदन)
>  मेद ──▶ मल: स्वेद (क्लेदविधृति, त्वक्-सौकुमार्य) · मूल: मेद + लोमकूप
>  मूत्रवह नाडी → बस्ति "सरितः सागरं यथा" · मूल: बस्ति + वङ्क्षण (च.) / बस्ति + मेढ्र (सु.)
> ```""",
    clinical="""
**मूत्र-क्षय ↔ oliguria** (dehydration, acute kidney injury, obstruction) — check urine output, creatinine, urea; **मूत्र-वृद्धि ↔ polyuria** (diabetes mellitus — glucose above renal threshold; diabetes insipidus — no ADH action).
**बस्तितोद, मुहुर्मुहुः प्रवृत्ति** ↔ cystitis/urinary tract infection (frequency, urgency, dysuria) or overactive bladder.
**स्वेद-क्षय ↔ anhidrosis/hypohidrosis** (dry skin, heat intolerance, diabetic or leprosy neuropathy — note स्पर्शवैगुण्य, altered touch); **स्वेद-वृद्धि ↔ hyperhidrosis**, bromhidrosis (दौर्गन्ध्य).
**मेद as मूल of स्वेदवह** ↔ obese people sweat more and have intertrigo.
**Renal threshold** links प्रमेह (excess, turbid urine) to diabetes mellitus — glycosuria appears when plasma glucose exceeds ≈ 180 mg/dL.
**Kidney beyond excretion:** CKD causes anaemia (no erythropoietin) and bone disease (no calcitriol) — connects Units 17 and 23.""",
    exam=dict(
        weight="Mechanism of urine formation (filtration, reabsorption, secretion) and the countercurrent mechanism are the commonest modern long answers; micturition reflex and GFR regulation are frequent short notes. सुश्रुत's मूत्र-निर्माण (सु. नि. ३) and त्रिमल कर्म are the classical favourites.",
        long=["Describe the mechanism of urine formation. Add a note on renal clearance.",
              "Describe the formation of मूत्र according to सुश्रुत and the कर्म, वृद्धि-क्षय of मूत्र, स्वेद and पुरीष; correlate with renal and skin excretion."],
        short=["Juxtaglomerular apparatus", "GFR and its regulation", "Countercurrent mechanism", "Role of ADH", "Micturition reflex", "Functions of sweat", "मूत्रवह स्रोतस्", "स्वेदवह स्रोतस्"],
        viva=["Normal GFR?", "What is the renal threshold for glucose?", "Which substance's clearance measures GFR?", "Spinal segments of the micturition reflex?", "मूल of स्वेदवह स्रोतस्?", "Simile for मूत्र filling the बस्ति?", "How many अञ्जलि of मूत्र according to चरक?"],
    ),
    mistakes=[
        "Writing that most water is reabsorbed in the collecting duct. About **65% is reabsorbed in the PCT**; ADH fine-tunes only the last part in the collecting duct.",
        "Writing that चरक gives बस्ति and मेढ्र as मूल of मूत्रवह. चरक: **बस्ति + वङ्क्षण**; सुश्रुत: **बस्ति + मेढ्र**.",
        "Calling स्वेद a मल of रक्त. स्वेद is the मल of **मेद** (च. चि. १५/१८); रक्त's मल is पित्त.",
    ],
    q=[
        ("Normal glomerular filtration rate", ["≈ 125 mL/min", "≈ 650 mL/min", "≈ 1200 mL/min", "≈ 25 mL/min"], 0, "≈ 180 L/day"),
        ("सुश्रुत के अनुसार मूत्रवह नाडियाँ बस्ति को कैसे भरती हैं?", ["सरितः सागरं यथा", "घृतमिव अग्नौ", "मधुकर इव", "वनदावो वनं यथा"], 0, "तर्पयन्ति सदा मूत्रं सरितः सागरं यथा — सु. नि. ३/२१"),
        ("चरक के अनुसार स्वेदवह स्रोतस् का मूल", ["मेद और लोमकूप", "बस्ति और वङ्क्षण", "पक्वाशय और स्थूलगुद", "वृक्क और वपावहन"], 0, "स्वेदवहानां स्रोतसां मेदो मूलं लोमकूपाश्च — च. वि. ५/८"),
    ],
))

# ------------------------------------------------------------ 24 special senses, sleep, dreams
NOTES.append(dict(
    n=24, slug="special-senses-sleep-dreams-indriya-nidra-svapna",
    title="Special senses, sleep and dreams — vision, hearing, taste, smell, touch; NREM-REM sleep; इन्द्रिय, निद्रा, स्वप्न",
    unit="Paper II · Unit 24 — Special Senses, Sleep and Dreams",
    glance="""
Each special sense converts one kind of energy into nerve signals: light (rods and cones), sound and head movement (cochlear and vestibular hair cells), dissolved chemicals (taste buds), airborne chemicals (olfactory neurons).
Sleep alternates between **NREM** (stages N1–N3; N3 = slow-wave deep sleep) and **REM** (rapid eye movements, muscle atonia, vivid dreams) in cycles of about 90 minutes; it is driven by the circadian clock (SCN, melatonin) and by sleep pressure (adenosine).
In आयुर्वेद, the five ज्ञानेन्द्रिय (sense faculties) are taught as a पञ्चपञ्चक — इन्द्रिय, इन्द्रियद्रव्य (महाभूत), अधिष्ठान, अर्थ, बुद्धि — and they work only when led by मन (मनःपुरःसराणि).
चरक: sleep comes when the tired mind and the tired sense organs withdraw from their objects; निद्रा is of seven kinds, and the natural night sleep is भूतधात्री (nurse of beings).
स्वप्न (dreams) are seven-fold — दृष्ट, श्रुत, अनुभूत, प्रार्थित, कल्पित, भाविक, दोषज; the first five are without prognostic फल.""",
    objectives=[
        "Describe the physiology of vision — optics, accommodation, photoreceptors and phototransduction, the visual pathway and common refractive errors.",
        "Describe the physiology of hearing and equilibrium — sound conduction, organ of Corti, place theory, auditory pathway, vestibular apparatus.",
        "Describe the physiology of taste, smell and cutaneous sensation (touch) with their pathways.",
        "Describe the stages of sleep, the EEG, sleep cycles, regulation of sleep–wake and the physiology of dreams.",
        "Explain इन्द्रिय पञ्चपञ्चक, the role of मन in perception, निद्रा (mechanism, types) and स्वप्न (types) with references, and correlate them with modern physiology.",
    ],
    terms=[
        ("इन्द्रिय / ज्ञानेन्द्रिय", "sense faculty (5): चक्षु, श्रोत्र, घ्राण, रसन, स्पर्शन", "च. सू. ८/८"),
        ("इन्द्रियद्रव्य", "the महाभूत each sense is made of", "च. सू. ८/९"),
        ("इन्द्रियाधिष्ठान", "seat/organ of the sense", "च. सू. ८/१०"),
        ("इन्द्रियार्थ", "object of the sense — शब्द, स्पर्श, रूप, रस, गन्ध", "च. सू. ८/११"),
        ("इन्द्रियबुद्धि", "sense perception (चक्षुर्बुद्धि etc.)", "च. सू. ८/१२"),
        ("निद्रा / स्वप्न", "sleep", "च. सू. २१/३५"),
        ("भूतधात्री", "natural night sleep — 'nurse of beings'", "च. सू. २१/५९"),
        ("स्वप्न (dream sense)", "dream", "च. इ. ५/४३"),
        ("आलोचक पित्त", "the पित्त in the eye for vision", "textbook (अ. हृ. सू. १२)"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Vision
- **Optics:** total refractive power ≈ **59–60 D** — cornea ≈ 40–43 D (fixed, largest share), lens ≈ 15–20 D (variable). **Accommodation** for near vision: ciliary muscle contracts (parasympathetic, III nerve) → zonules slacken → lens more convex; with it pupils constrict and eyes converge (**near triad**). Near point recedes with age → **presbyopia** (≈ after 40).
- **Refractive errors:** myopia (image in front of retina — concave lens), hypermetropia (behind — convex lens), astigmatism (cylindrical lens).
- **Photoreceptors:** **rods** ≈ 120 million — dim light (scotopic), **rhodopsin**, no colour, peripheral retina; **cones** ≈ 6 million — bright light (photopic), colour (blue, green, red opsins — trichromatic theory), sharp vision, concentrated in the **fovea**. Vitamin A (retinal) is needed for rhodopsin → **night blindness** in deficiency.
- **Phototransduction:** in the dark, cGMP keeps Na⁺ channels open (dark current; receptor partly depolarised, releasing glutamate). Light → 11-*cis* retinal → all-*trans* → activated rhodopsin → **transducin** → **phosphodiesterase** → ↓ cGMP → channels close → **hyperpolarisation** → less glutamate → signal via bipolar and ganglion cells.
- **Pathway:** optic nerve → **optic chiasma** (nasal fibres cross) → optic tract → **lateral geniculate body** → optic radiation → **primary visual cortex (area 17, occipital)**. Chiasmal lesion (e.g. pituitary tumour) → **bitemporal hemianopia**.
- **Pupillary light reflex:** retina → optic nerve → pretectal nucleus → Edinger-Westphal nuclei → III nerve → sphincter pupillae; both pupils constrict (direct + consensual).
- **Dark adaptation** takes about 20–30 min (rods regain rhodopsin); light adaptation is quicker.

#### 4.2 Hearing and equilibrium
- Audible range **20–20,000 Hz** (most sensitive ≈ 1000–4000 Hz); loudness in decibels (> 85 dB sustained damages hearing).
- **Conduction:** pinna → external canal → **tympanic membrane** → **ossicles** (malleus, incus, stapes) → oval window. The middle ear matches impedance (large drum to small oval window + lever) — about **20-fold** pressure gain *(verify — textbooks give ~17–22×)*. Tensor tympani and stapedius dampen loud sounds.
- **Cochlea:** basilar membrane with the **organ of Corti**; **inner hair cells** send most auditory signals, outer hair cells amplify. Bending of stereocilia opens K⁺ channels (endolymph is K⁺-rich) → depolarisation.
- **Place theory:** high frequencies stimulate the **base** of the basilar membrane, low frequencies the **apex**.
- **Pathway:** cochlear nerve (VIII) → cochlear nuclei → superior olivary complex → lateral lemniscus → **inferior colliculus** → **medial geniculate body** → **auditory cortex (areas 41, 42, temporal)** — bilateral representation.
- **Deafness:** conductive (Rinne negative, Weber lateralises to the affected ear) vs sensorineural (Rinne positive, Weber to the normal ear).
- **Vestibular apparatus:** **semicircular canals** (cristae — **angular** acceleration, rotation) and **utricle/saccule** (maculae with otoliths — **linear** acceleration and head position relative to gravity) → vestibular nuclei → eye muscles (vestibulo-ocular reflex), spinal cord, cerebellum.

#### 4.3 Taste, smell, touch
- **Taste:** about **10,000 taste buds** in adults (fewer with age) on fungiform, foliate and circumvallate papillae; five basic tastes — **sweet, salty, sour, bitter, umami**; all regions of the tongue sense all tastes (the "tongue map" is a myth). Nerves: **VII (chorda tympani) anterior ⅔**, **IX posterior ⅓**, **X** epiglottis → **nucleus tractus solitarius** → thalamus (VPM) → gustatory cortex (insula/frontal operculum). Bitter has the lowest threshold (protective).
- **Smell:** olfactory epithelium in the roof of the nose; receptor neurons (renewed every ~1–2 months) with hundreds of receptor types — about 350–400 functional genes in humans *(verify)*; olfactory nerve → **olfactory bulb** (glomeruli, mitral cells) → olfactory tract → piriform cortex and amygdala — the only sense that reaches the cortex without an obligatory thalamic relay; rapid adaptation. Smell supplies most of what we call "flavour".
- **Touch (cutaneous sense):** Meissner's corpuscles (light touch, rapidly adapting), Merkel's discs (sustained touch), Pacinian corpuscles (vibration, rapidly adapting), Ruffini endings (stretch), free nerve endings (pain, temperature). Fine touch → dorsal column–medial lemniscus; crude touch, pain, temperature → spinothalamic tract → thalamus → somatosensory cortex (areas 3, 1, 2).

#### 4.4 Sleep
| Stage | EEG | Features |
|---|---|---|
| Awake, relaxed (eyes closed) | **alpha 8–13 Hz** | beta (> 13 Hz) when alert, eyes open |
| N1 | theta (4–7 Hz) | transition, easily woken, hypnic jerks |
| N2 | **sleep spindles, K-complexes** | ≈ 45–55% of adult sleep |
| N3 (slow-wave) | **delta (< 4 Hz)**, high amplitude | deepest; growth hormone release; sleepwalking, night terrors |
| REM | low-voltage, fast (like waking) — "paradoxical" | rapid eye movements, **skeletal muscle atonia**, irregular pulse/breathing, **vivid dreams**, penile/clitoral tumescence |

- Adults pass through **4–6 cycles of ≈ 90 min**; N3 dominates the first half of the night, REM lengthens toward morning; REM ≈ **20–25%** of adult sleep (≈ 50% in newborns).
- **Sleep need:** adults about 7–9 h; newborns 14–17 h; adolescents 8–10 h (National Sleep Foundation ranges).
- **Regulation (two-process model):** **circadian process** — the **suprachiasmatic nucleus** (entrained by light via the retino-hypothalamic tract) drives **melatonin** from the pineal at night; **homeostatic process** — **adenosine** builds up while awake (caffeine blocks adenosine receptors). The **ascending reticular activating system** and **orexin (hypocretin)** neurons keep us awake; the VLPO nucleus of the hypothalamus promotes sleep (GABA). Loss of orexin → **narcolepsy**.
- **Functions:** memory consolidation, synaptic "downscaling", clearance of brain metabolites (glymphatic flow), tissue repair, immune and metabolic regulation.
- **Dreams:** occur mostly in **REM** (vivid, narrative, emotional) but also in NREM (thought-like); theories include memory processing, emotional regulation and random brainstem activation (activation-synthesis). Nightmares are more common in REM; night terrors arise from N3.

### Part B — आयुर्वेदीय correlation: इन्द्रिय, निद्रा, स्वप्न

#### 4.5 इन्द्रिय पञ्चपञ्चक

{shloka("च. सू. ८/३", "ca8", ["इह खलु पञ्चेन्द्रियाणि, पञ्चेन्द्रियद्रव्याणि, पञ्चेन्द्रियाधिष्ठानानि, पञ्चेन्द्रियार्थाः,", "पञ्चेन्द्रियबुद्धयो भवन्ति"], "यहाँ पाँच इन्द्रियाँ, पाँच इन्द्रिय-द्रव्य, पाँच इन्द्रिय-अधिष्ठान, पाँच इन्द्रियार्थ और पाँच इन्द्रिय-बुद्धियाँ होती हैं।", part=True)}

{shloka("च. सू. ८/८–११", "ca8", ["तत्र चक्षुः श्रोत्रं घ्राणं रसनं स्पर्शनमिति पञ्चेन्द्रियाणि", "पञ्चेन्द्रियद्रव्याणि- खं वायुर्ज्योतिरापो भूरिति", "पञ्चेन्द्रियाधिष्ठानानि- अक्षिणी कर्णौ नासिके जिह्वा त्वक् चेति", "पञ्चेन्द्रियार्थाः- शब्दस्पर्शरूपरसगन्धाः"], "चक्षु, श्रोत्र, घ्राण, रसन और स्पर्शन — ये पाँच इन्द्रियाँ हैं। आकाश, वायु, तेज, जल और पृथ्वी — ये पाँच इन्द्रिय-द्रव्य हैं। दोनों आँखें, दोनों कान, दोनों नासिकाएँ, जिह्वा और त्वचा — ये पाँच अधिष्ठान हैं। शब्द, स्पर्श, रूप, रस और गन्ध — ये पाँच इन्द्रियार्थ हैं।")}

{shloka("च. सू. ८/१४", "ca8", ["तत्रानुमानगम्यानां पञ्चमहाभूतविकारसमुदायात्मकानामपि सतामिन्द्रियाणां तेजश्चक्षुषि, खं श्रोत्रे, घ्राणे क्षितिः, आपो रसने,स्पर्शनेऽनिलो विशेषेणोपपद्यते"], "इन्द्रियाँ अनुमान से जानी जाती हैं और पाँचों महाभूतों के विकारों का समुदाय होते हुए भी — चक्षु में तेज, श्रोत्र में आकाश, घ्राण में पृथ्वी, रसन में जल और स्पर्शन में वायु विशेष रूप से [अधिक] होता है।", part=True)}

{shloka("च. सू. ८/७", "ca8", ["मनःपुरःसराणीन्द्रियाण्यर्थग्रहणसमर्थानि भवन्ति"], "मन को आगे रखकर [मन से युक्त होकर] ही इन्द्रियाँ अपने विषयों को ग्रहण करने में समर्थ होती हैं।")}

{box("key", "**Perception chain** (च. सू. ८/१२): इन्द्रियबुद्धि arises from the contact of ==इन्द्रिय + इन्द्रियार्थ + सत्त्व (मन) + आत्मा== and is momentary (क्षणिका) and decisive (निश्चयात्मिका). Modern parallel: receptor + adequate stimulus + attention (thalamo-cortical gating) + conscious awareness. Without attention (मन elsewhere) a stimulus is not perceived — inattentional blindness is a good classroom example.")}

| इन्द्रिय | महाभूत | अधिष्ठान | अर्थ | Modern receptor |
|---|---|---|---|---|
| चक्षु | तेज (अग्नि) | अक्षि | रूप | rods and cones (photoreceptors) |
| श्रोत्र | आकाश | कर्ण | शब्द | cochlear hair cells |
| घ्राण | पृथ्वी | नासिका | गन्ध | olfactory receptor neurons |
| रसन | जल | जिह्वा | रस | taste receptor cells |
| स्पर्शन | वायु | त्वक् | स्पर्श | cutaneous mechano-/thermoreceptors |

{box("mem", "Note the match: taste needs **dissolved** substances — रसन is ==जल==-dominant; smell needs **particles** from a substance — घ्राण is ==पृथ्वी==-dominant; vision needs **light** — चक्षु is ==तेज==-dominant.")}

#### 4.6 निद्रा — mechanism and types

{shloka("च. सू. २१/३५", "ca21", ["यदा तु मनसि क्लान्ते कर्मात्मानः क्लमान्विताः", "विषयेभ्यो निवर्तन्ते तदा स्वपिति मानवः"], "जब मन थक जाता है और थकी हुई कर्मेन्द्रियाँ [तथा ज्ञानेन्द्रियाँ] अपने विषयों से हट जाती हैं, तब मनुष्य सोता है।")}

{shloka("च. सू. २१/३६", "ca21", ["निद्रायत्तं सुखं दुःखं पुष्टिः कार्श्यं बलाबलम्", "वृषता क्लीबता ज्ञानमज्ञानं जीवितं न च"], "सुख-दुःख, पुष्टि-कृशता, बल-अबल, वृषता-क्लीबता, ज्ञान-अज्ञान और जीवन-मृत्यु — ये सब निद्रा के अधीन हैं।")}

{shloka("च. सू. २१/५८", "ca21", ["तमोभवा श्लेष्मसमुद्भवा च मनःशरीरश्रमसम्भवा च", "आगन्तुकी व्याध्यनुवर्तिनी च रात्रिस्वभावप्रभवा च निद्रा"], "निद्रा [सात प्रकार की है] — तमोभवा, श्लेष्मसमुद्भवा, मनःश्रमसम्भवा, शरीरश्रमसम्भवा, आगन्तुकी, व्याध्यनुवर्तिनी और रात्रिस्वभावप्रभवा।")}

Of these, the **रात्रिस्वभावप्रभवा** (natural night) sleep is called **भूतधात्री** (च. सू. २१/५९). The classical side is covered in more depth in the Unit 13 (इन्द्रिय विज्ञान) and Unit 16 (निद्रा-स्वप्न) notes; day sleep, night waking and sleep hygiene in the Swasthavritta note on रात्रिचर्या.

{box("key", "Bridge: ==मनसि क्लान्ते== (tired mind) + ==इन्द्रियाणि निवर्तन्ते== (senses withdraw) ≈ homeostatic sleep pressure (adenosine) + sensory gating by the thalamus during sleep; ==रात्रिस्वभावप्रभवा== ≈ the circadian (SCN–melatonin) drive; ==श्लेष्मसमुद्भवा, तमोभवा== ≈ the heavy, dull sleepiness after heavy meals, in hypothyroidism or sedation; ==व्याध्यनुवर्तिनी== ≈ sleepiness of illness (cytokine-induced).")}

#### 4.7 स्वप्न — dreams

{shloka("च. इ. ५/४२", "cin5", ["नातिप्रसुप्तः पुरुषः सफलानफलांस्तथा", "इन्द्रियेशेन मनसा स्वप्नान् पश्यत्यनेकधा"], "जो पुरुष बहुत गहरी नींद में नहीं होता, वह इन्द्रियों के स्वामी मन के द्वारा फल वाले और निष्फल — अनेक प्रकार के स्वप्न देखता है।")}

{shloka("च. इ. ५/४३–४४", "cin5", ["दृष्टं श्रुतानुभूतं च प्रार्थितं कल्पितं तथा", "भाविकं दोषजं चैव स्वप्नं सप्तविधं विदुः", "तत्र पञ्चविधं पूर्वमफलं भिषगादिशेत्"], "दृष्ट [देखा हुआ], श्रुत [सुना हुआ], अनुभूत [अनुभव किया हुआ], प्रार्थित [इच्छित], कल्पित [कल्पना किया हुआ], भाविक [भविष्य-सूचक] और दोषज — स्वप्न सात प्रकार के माने गए हैं। इनमें पहले पाँच प्रकार के स्वप्नों को वैद्य निष्फल बताए।", part=True)}

- दिवास्वप्न (day dream), very short and very long dreams are also फल-less (च. इ. ५/४४); a dream in the first part of the night bears little फल (५/४५).
- Frightful dreams come when the मनोवह स्रोतस् are filled with strongly vitiated दोष (च. इ. ५/४१).

{box("key", "Bridge: ==नातिप्रसुप्तः== — dreams come in *not-too-deep* sleep: modern vivid dreaming is in **REM**, not in deep N3. ==दृष्ट, श्रुत, अनुभूत== dreams ≈ replay of the day's experiences (memory consolidation); ==प्रार्थित, कल्पित== ≈ wish/imagination content; ==दोषज== ≈ dreams coloured by bodily disturbance (fever, breathlessness, pain). भाविक (prognostic) dreams are a classical अरिष्ट concept with no modern physiological equivalent — state that plainly.")}""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ```
>  PERCEPTION:  इन्द्रिय + अर्थ + मन + आत्मा → इन्द्रियबुद्धि   ≈   receptor + stimulus + attention + awareness
>  NIGHT (≈ 90-min cycles):  Wake(α) → N1(θ) → N2(spindles, K) → N3(δ, deep) → N2 → REM(dreams, atonia) → …
>                            early night: more N3      ·      late night: more REM
>  निद्रा:  मन क्लान्त + इन्द्रिय निवृत्त → स्वप्न · ७ प्रकार; रात्रिस्वभावप्रभवा = भूतधात्री (कफ 🟢, तम)
>  स्वप्न:  नातिप्रसुप्त → ७ प्रकार; दृष्ट-श्रुत-अनुभूत-प्रार्थित-कल्पित = अफल · भाविक, दोषज
> ```""",
    clinical="""
**Night blindness (नक्तान्ध्य)** — vitamin A deficiency affects rhodopsin; still a public-health issue in children.
**Presbyopia and cataract** — loss of accommodation and lens transparency with age; age-related decline of इन्द्रिय is a classical idea too.
**Noise-induced hearing loss** — high-frequency (base of cochlea) loss first; protect ears above 85 dB.
**Loss of smell and taste** — after viral infections (e.g. COVID-19), head injury, Parkinson's (early sign), ageing.
**Sleep disorders:** insomnia (अनिद्रा — वात, चिन्ता), obstructive sleep apnoea in the obese (कफ-मेद), narcolepsy (orexin loss), REM-sleep behaviour disorder; short sleep raises the risk of obesity, diabetes, hypertension and depression — the modern face of निद्रायत्तं सुखं दुःखं पुष्टिः कार्श्यं बलाबलम्.
**Sleep hygiene** (fixed timing, dark room, no screens and caffeine late, light early dinner) matches the classical sleep-inducing measures.""",
    exam=dict(
        weight="Visual pathway with lesions, mechanism of hearing, and stages of sleep with EEG are the high-frequency modern questions; इन्द्रिय पञ्चपञ्चक, निद्रा (mechanism, types) and स्वप्न भेद are the classical ones.",
        long=["Describe the visual pathway and the effects of lesions at different levels. Add a note on phototransduction.",
              "Describe the mechanism of hearing with the auditory pathway.",
              "Describe the physiology of sleep — stages, EEG, regulation. Add the Ayurvedic concept of निद्रा and its types and स्वप्न भेद."],
        short=["Accommodation reflex", "Rods vs cones", "Place theory of hearing", "Vestibular apparatus", "Taste pathway", "REM sleep", "इन्द्रिय पञ्चपञ्चक", "भूतधात्री निद्रा", "सप्तविध स्वप्न"],
        viva=["Which part of the eye has the greatest refractive power?", "Where is the primary visual cortex?", "High-frequency sounds stimulate which part of the basilar membrane?", "Which sense has no obligatory thalamic relay?", "Which EEG waves mark deep sleep?", "In which sleep stage do vivid dreams occur?", "Which महाभूत predominates in चक्षु? In घ्राण?", "Name the seven types of स्वप्न."],
    ),
    mistakes=[
        "Saying the lens is the main refracting structure. The **cornea** gives about two-thirds of the eye's refractive power; the lens is the *adjustable* part.",
        "Saying light depolarises photoreceptors. Light **hyperpolarises** rods and cones (closes cGMP-gated Na⁺ channels).",
        "Writing that dreams occur only in REM. Most vivid dreams are in REM, but NREM dreaming also occurs. Likewise चरक's नातिप्रसुप्तः places dreams in sleep that is *not too deep*.",
        "Assigning आकाश to स्पर्शन. स्पर्शन is वायु-dominant; श्रोत्र is आकाश-dominant (च. सू. ८/१४).",
    ],
    q=[
        ("Primary visual cortex is located in", ["Occipital lobe (area 17)", "Temporal lobe (areas 41, 42)", "Parietal lobe (areas 3, 1, 2)", "Frontal lobe (area 4)"], 0, "Optic radiation ends in area 17"),
        ("चरक के अनुसार घ्राणेन्द्रिय में विशेष रूप से कौन-सा महाभूत", ["पृथ्वी (क्षिति)", "जल", "तेज", "आकाश"], 0, "घ्राणे क्षितिः — च. सू. ८/१४"),
        ("चरक के अनुसार अफल (निष्फल) स्वप्न नहीं है", ["भाविक", "दृष्ट", "श्रुत", "कल्पित"], 0, "तत्र पञ्चविधं पूर्वमफलम् — दृष्ट, श्रुत, अनुभूत, प्रार्थित, कल्पित — च. इ. ५/४३–४४"),
    ],
))
