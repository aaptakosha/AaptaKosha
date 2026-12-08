"""AyUG-KS Paper II notes 17-20: haemopoietic system, immunity, CVS, muscle (AaptaKosha editorial, AI-drafted)."""
from ks2_notes_lib import shloka, box

NOTES = []

# ------------------------------------------------------------ 17 haemopoietic system
NOTES.append(dict(
    n=17, slug="haemopoietic-system-rakta-dhatu",
    title="Haemopoietic system — blood, erythropoiesis, haemostasis and रक्त धातु",
    unit="Paper II · Unit 17 — Haemopoietic system",
    glance="""
Blood is about 7–8% of body weight (≈ 5 L in an adult): 55% plasma and 45% formed elements (RBC, WBC, platelets).
Red cells are made in the red bone marrow under the control of erythropoietin (mainly from the kidney); iron, vitamin B12 and folic acid are essential raw materials; an RBC lives about 120 days.
Haemostasis runs in four steps — vascular spasm, platelet plug, coagulation (extrinsic, intrinsic and common pathways) and clot organisation.
In आयुर्वेद, रक्त धातु (blood tissue) is formed when the watery रस धातु (plasma-nutrient fluid) reaches यकृत् (liver) and प्लीहा (spleen) and is coloured by तेजस् (fire principle); its function is जीवन (sustaining life).
सुश्रुत: देहस्य रुधिरं मूलम् — blood is the root of the body, so it must be guarded with care.""",
    objectives=[
        "State the composition and functions of blood and the normal values of a complete blood count.",
        "Describe the sites and stages of erythropoiesis and the factors that regulate it.",
        "Explain the structure, synthesis and fate of haemoglobin, including bilirubin formation.",
        "Describe WBC types, platelets, haemostasis and the coagulation cascade; know BT, CT and ABO/Rh groups.",
        "Explain रक्त धातु — formation, functions, शुद्ध रक्त लक्षण, रक्तवह स्रोतस्, वृद्धि-क्षय — and correlate it with haematology.",
    ],
    terms=[
        ("रक्त / शोणित / रुधिर / असृक्", "blood", "सु. सू. १४; च. सू. २४"),
        ("रञ्जन", "colouring (of रस into रक्त)", "सु. सू. १४/४–५"),
        ("रञ्जक पित्त", "the पित्त that colours रस into रक्त (seat यकृत्-प्लीहा)", "सु. सू. २१ (textbook)"),
        ("जीवन", "sustaining life — chief कर्म of रक्त", "सु. सू. १५"),
        ("रक्तवह स्रोतस्", "channels carrying blood; मूल यकृत् and प्लीहा", "च. वि. ५/७"),
        ("विशुद्ध रक्त", "pure, healthy blood", "च. सू. २४/२२"),
        ("पाण्डु", "pallor disease — anaemia correlate", "च. चि. १६ (textbook)"),
        ("रक्तपित्त", "bleeding disorder of पित्त-vitiated रक्त", "च. सू. २४/१२"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Blood — composition and normal values

| Parameter | Normal adult value |
|---|---|
| Blood volume | ≈ 5 L (70–80 mL/kg; ~7–8% of body weight) |
| Plasma : cells | ≈ 55 : 45 |
| Plasma proteins | 6.4–8.3 g/dL (albumin 3.5–5.0; globulin 2.0–3.5; fibrinogen 200–400 mg/dL) |
| RBC count | men 4.5–5.5 million/µL · women 4.0–5.0 million/µL |
| Haemoglobin | men 13–17 g/dL · women 12–15 g/dL |
| PCV / haematocrit | men 40–50% · women 36–46% |
| MCV · MCH · MCHC | 80–100 fL · 27–32 pg · 32–36 g/dL |
| Reticulocytes | 0.5–2.5% of RBC |
| Total WBC | 4,000–11,000/µL |
| DLC | neutrophils 50–70%, lymphocytes 20–40%, monocytes 2–8%, eosinophils 1–4%, basophils 0–1% |
| Platelets | 1.5–4.5 lakh/µL; life span 8–12 days |
| ESR (Westergren) | men 0–15, women 0–20 mm in the 1st hour *(verify — age-adjusted formulas exist)* |
| Bleeding time · clotting time | 1–6 min (Duke/Ivy) · 6–10 min (Lee-White, glass tube) |
| Prothrombin time | ≈ 11–16 s (lab-specific; reported with INR) |

**Functions of blood:** transport (O₂, CO₂, nutrients, hormones, wastes), buffering of pH, temperature regulation, defence (WBC, antibodies), haemostasis, maintenance of colloid osmotic pressure (albumin).

#### 4.2 Haemopoiesis — sites through life
- **Yolk sac** (mesoblastic stage, first weeks of embryo) → **liver** (main site in mid-gestation, with spleen and lymph nodes) → **red bone marrow** (last months of foetal life and after birth).
- In adults, active marrow is mainly in the **membranous/flat bones** — vertebrae, sternum, ribs, ilia, skull — and the proximal ends of femur and humerus; long-bone shafts become fatty (yellow marrow) by about 20 years.
- All blood cells arise from the **pluripotent haemopoietic stem cell (PHSC)** → committed stem cells (CFU-E, CFU-GM, CFU-Meg, lymphoid) under growth inducers (interleukins, CSFs).

#### 4.3 Erythropoiesis
**Stages:** proerythroblast → basophil (early) erythroblast → polychromatophil erythroblast → orthochromatic erythroblast (normoblast; nucleus extruded) → **reticulocyte** (enters blood, matures in 1–2 days) → **erythrocyte**.

**Regulation and requirements**
- **Tissue hypoxia** is the stimulus → **erythropoietin**, about 90% from the kidney (peritubular cells), the rest mainly from the liver. Chronic kidney disease therefore causes anaemia.
- **Vitamin B12 and folic acid** — needed for DNA synthesis; deficiency → large, fragile **megaloblasts** (megaloblastic/pernicious anaemia; B12 absorption needs **intrinsic factor** from gastric parietal cells, absorbed in the terminal ileum).
- **Iron** — for haem; total body iron ≈ 4–5 g, about 65% in haemoglobin; absorbed as Fe²⁺ in the duodenum, carried by **transferrin**, stored as **ferritin**/haemosiderin. Daily loss ≈ 0.6 mg in men and more in menstruating women.
- Others: protein, copper, vitamin C, B6, thyroid hormone, androgens.

#### 4.4 Haemoglobin and RBC destruction
- Adult Hb (HbA) = 2 α + 2 β globin chains, each with a **haem** (protoporphyrin IX + Fe²⁺). Synthesis starts from **succinyl-CoA + glycine** (δ-ALA synthase). Foetal Hb (α₂γ₂) binds O₂ more avidly.
- 1 g Hb carries about **1.34 mL O₂**; with Hb 15 g/dL, arterial blood carries ≈ 20 mL O₂/dL.
- **Fate:** after about 120 days, old RBCs are removed mainly in the **spleen** (red pulp) by macrophages → globin to amino acids; iron re-used; haem → **biliverdin → bilirubin (unconjugated)** → carried on albumin → **conjugated in the liver** (glucuronide) → bile → intestine → urobilinogen/stercobilin.

#### 4.5 White cells and platelets (brief)
- **Granulocytes** (neutrophils — first-line phagocytes; eosinophils — parasites, allergy; basophils — histamine, heparin) and **agranulocytes** (lymphocytes — specific immunity; monocytes → tissue macrophages). Detail in Unit 18.
- **Platelets** — non-nucleated fragments of **megakaryocytes** (thrombopoietin); contain ADP, serotonin, thromboxane A₂, platelet factors; form the platelet plug and help clot retraction.

#### 4.6 Haemostasis and coagulation
1. **Vascular constriction** (local myogenic spasm, thromboxane A₂).
2. **Platelet plug** — adhesion to exposed collagen (via von Willebrand factor) → activation → aggregation (ADP, TXA₂).
3. **Coagulation:**
   - **Extrinsic pathway** — tissue factor (III) + factor VII → activates X. Fast (seconds). Tested by **PT**.
   - **Intrinsic pathway** — XII → XI → IX (+VIII) → activates X. Slower. Tested by **aPTT**.
   - **Common pathway** — Xa + V + Ca²⁺ + phospholipid = prothrombin activator → **prothrombin (II) → thrombin** → **fibrinogen (I) → fibrin**, stabilised by XIII.
4. **Clot retraction and fibrinolysis** — plasminogen → **plasmin** (activated by tPA) dissolves fibrin.

**Vitamin K-dependent factors:** II, VII, IX, X (and proteins C and S). **Calcium (IV)** is needed at almost every step — hence citrate/oxalate/EDTA act as anticoagulants; heparin acts with antithrombin. Haemophilia A = factor VIII deficiency; haemophilia B = factor IX.

#### 4.7 Blood groups
- **ABO** (Landsteiner, 1901): antigens A/B on RBCs, natural antibodies (IgM) in plasma against the absent antigen. Group O = "universal donor" (of packed cells), AB = "universal recipient".
- **Rh (D)** — no natural antibodies; an Rh-negative mother sensitised by an Rh-positive foetus makes IgG anti-D → **haemolytic disease of the newborn** in a later pregnancy (prevented by anti-D immunoglobulin).

### Part B — आयुर्वेदीय correlation: रक्त धातु

#### 4.8 How रस becomes रक्त

{shloka("सु. सू. १४/४–५", "su14", ["स खल्वाप्यो रसो यकृत्प्लीहानौ प्राप्य रागमुपैति", "रञ्जितास्तेजसा त्वापः शरीरस्थेन देहिनाम्", "अव्यापन्नाः प्रसन्नेन रक्तमित्यभिधीयते"], "वह जलीय [आप्य] रस यकृत् और प्लीहा में पहुँचकर लाल रंग [राग] प्राप्त करता है। देहधारियों के शरीर में स्थित निर्मल तेज से रंगे हुए, अविकृत आप् [जलीय भाग] 'रक्त' कहलाते हैं।")}

{shloka("च. वि. ५/७", "vi5", ["शोणितवहानां स्रोतसां यकृन्मूलं प्लीहा च"], "रक्तवह स्रोतसों का मूल यकृत् और प्लीहा हैं।", part=True)}

{box("key", "Same two organs in both texts: रस is coloured into रक्त in ==यकृत्-प्लीहा==, and they are the ==मूल of रक्तवह स्रोतस्==. Modern parallel: liver and spleen are the foetal haemopoietic organs, the spleen and liver handle RBC breakdown and iron recycling — but adult red-cell production is in the bone marrow. Say this clearly in an exam; it is a correlation, not an identity.")}

The colouring agent is taught as **रञ्जक पित्त** (one of the five पित्त, seated in यकृत्-प्लीहा). चरक gives the sequence of धातु formation, each by its own धात्वग्नि:

{shloka("च. चि. १५/१६", "ci15", ["रसाद्रक्तं ततो मांसं मांसान्मेदस्ततोऽस्थि च", "अस्थ्नो मज्जा ततः शुक्रं शुक्राद्गर्भः प्रसादजः"], "रस से रक्त, उससे मांस, मांस से मेद, उससे अस्थि, अस्थि से मज्जा, उससे शुक्र और शुक्र के प्रसाद-भाग से गर्भ उत्पन्न होता है।")}

#### 4.9 Nature, quantity and function

{shloka("सु. सू. १४/९", "su14", ["विस्रता द्रवता रागः स्पन्दनं लघुता तथा", "भूम्यादीनां गुणा ह्येते दृश्यन्ते चात्र शोणिते"], "विस्रता [आम-गन्ध], द्रवता, राग [लालिमा], स्पन्दन और लघुता — ये पृथ्वी आदि [पाँचों] भूतों के गुण रक्त में दिखते हैं [अतः रक्त पाञ्चभौतिक है]।")}

- सुश्रुत also notes the view that रक्त is आग्नेय (fiery) and, in another view, पाञ्चभौतिक (सु. सू. १४/७–८); the verse above gives one property per भूत — विस्रता (पृथ्वी), द्रवता (जल), राग (अग्नि), स्पन्दन (वायु), लघुता (आकाश).
- **Quantity:** चरक gives रक्त as ==८ अञ्जलि== (शोणितस्य अष्टौ — च. शा. ७/१५), next to रस ९ and उदक १०.
- **Function:** सुश्रुत — रक्तं वर्णप्रसादं मांसपुष्टिं जीवयति च (complexion, nourishment of मांस, and life itself — सु. सू. १५, धातुकर्म प्रकरण).

{shloka("सु. सू. १४/४४", "su14", ["देहस्य रुधिरं मूलं रुधिरेणैव धार्यते", "तस्माद्यत्नेन संरक्ष्यं रक्तं जीव इति स्थितिः"], "रक्त देह का मूल है, रक्त से ही देह धारण किया जाता है; इसलिए रक्त की यत्नपूर्वक रक्षा करनी चाहिए — 'रक्त ही जीव है', यह सिद्धान्त है।")}

{shloka("च. सू. २४/४", "ca24", ["तद्विशुद्धं हि रुधिरं बलवर्णसुखायुषा", "युनक्ति प्राणिनं प्राणः शोणितं ह्यनुवर्तते"], "वह विशुद्ध रक्त प्राणी को बल, वर्ण, सुख और आयु से युक्त करता है, क्योंकि प्राण रक्त का ही अनुसरण करता है।")}

#### 4.10 शुद्ध रक्त लक्षण — the classical "normal blood"

{shloka("च. सू. २४/२२", "ca24", ["तपनीयेन्द्रगोपाभं पद्मालक्तकसन्निभम्", "गुञ्जाफलसवर्णं च विशुद्धं विद्धि शोणितम्"], "तपाए हुए सोने, इन्द्रगोप [बीरबहूटी], कमल, अलक्तक [लाक्षा-रंग] और गुञ्जाफल के समान वर्ण वाले रक्त को विशुद्ध जानो।")}

{shloka("सु. सू. १४/२२", "su14", ["इन्द्रगोपकप्रतीकाशमसंहतमविवर्णं च प्रकृतिस्थं जानीयात्"], "इन्द्रगोप के समान [लाल], असंहत [न जमा हुआ, न अधिक गाढ़ा] और अविवर्ण रक्त को प्रकृतिस्थ [सामान्य] जानना चाहिए।")}

#### 4.11 रक्त वृद्धि and क्षय

{shloka("सु. सू. १५ (क्षय-प्रकरण)", "su15", ["शोणितक्षये त्वक्पारुष्यमम्लशीतप्रार्थना सिराशैथिल्यं च"], "रक्त-क्षय में त्वचा की रूक्षता-कठोरता, अम्ल और शीत पदार्थों की इच्छा तथा सिराओं की शिथिलता होती है।", part=True)}

{shloka("सु. सू. १५ (वृद्धि-प्रकरण)", "su15", ["रक्तं रक्ताङ्गाक्षितां सिरापूर्णत्वं च"], "बढ़ा हुआ रक्त अंगों और आँखों की लालिमा तथा सिराओं का भरापन उत्पन्न करता है।", part=True)}

**Causes of रक्त-दुष्टि** (च. सू. २४/५–१०, summarised): excess of विदाही, अम्ल, लवण, कटु, उष्ण, तीक्ष्ण food, incompatible food, day sleep after heavy meals, anger, sun exposure, overwork, injury and the natural tendency of शरद् ऋतु. Resulting रक्तज रोग include मुखपाक, अक्षिराग, रक्तपित्त, विद्रधि, कुष्ठ, वातरक्त, प्रदर (च. सू. २४/११–१६).""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> | | Modern | आयुर्वेद |
> |---|---|---|
> | Source | red bone marrow (adult); yolk sac → liver → marrow in foetus | रस धातु → रक्त in यकृत्-प्लीहा (रञ्जक पित्त) |
> | Controller | erythropoietin (kidney), hypoxia | रक्त-धात्वग्नि, पित्त 🔴 |
> | Raw material | iron, B12, folate, protein | सात्म्य आहार-रस; अम्ल-लवण-उष्ण excess spoils it |
> | Normal look | Hb 13–17 / 12–15 g/dL | इन्द्रगोप-, गुञ्जा-, तपनीय-coloured, असंहत |
> | Life of cell / quantity | RBC 120 days; blood ≈ 5 L | ८ अञ्जलि |
> | Loss | anaemia, bleeding | पाण्डु, रक्तपित्त, रक्त-क्षय लक्षण |""",
    clinical="""
**पाण्डु ↔ anaemia:** pallor, fatigue, breathlessness on exertion, palpitation; iron-deficiency anaemia is the commonest type in India (NFHS surveys — verify the latest prevalence). Lab picture: low Hb, low MCV/MCH (microcytic hypochromic) and low ferritin.
**रक्त-क्षय लक्षण ↔ blood loss:** त्वक्-पारुष्य (dry skin), सिराशैथिल्य (collapsed veins — low venous filling in hypovolaemia), craving for cold/sour.
**रक्त-वृद्धि ↔ polycythaemia / plethora:** red skin and eyes, engorged veins.
**रक्तपित्त ↔ bleeding disorders:** check platelet count, BT, PT/INR and aPTT before labelling a bleed as रक्तपित्त.
**Liver disease and bleeding:** the liver makes most clotting factors and needs vitamin K — so obstructive jaundice prolongs PT; a useful link with यकृत् as रक्तवह मूल.""",
    exam=dict(
        weight="Erythropoiesis (stages + regulation) and the coagulation cascade are the commonest modern long answers; रक्त धातु formation with सु. सू. १४/४–५ is the classical favourite. Normal values come as MCQs every year.",
        long=["Describe erythropoiesis — sites, stages and regulating factors. Add a note on the formation of रक्त धातु according to सुश्रुत.",
              "Describe the mechanism of blood coagulation with a flow chart. Add a note on bleeding and clotting time."],
        short=["Functions and fate of haemoglobin", "Erythropoietin", "ABO and Rh blood groups", "शुद्ध रक्त लक्षण", "रक्तवह स्रोतस्", "रक्त क्षय-वृद्धि लक्षण"],
        viva=["Life span of an RBC?", "Where is erythropoietin mainly produced?", "Name the vitamin K-dependent factors.", "मूल of रक्तवह स्रोतस्?", "How many अञ्जलि of रक्त according to चरक?", "Which पित्त colours रस into रक्त?"],
    ),
    mistakes=[
        "Writing that the adult liver and spleen *make* red cells. In adults RBCs are made in red bone marrow; यकृत्-प्लीहा as रक्त-मूल is a classical concept, and the liver/spleen link in modern physiology is foetal haemopoiesis and RBC breakdown.",
        "Mixing up PT and aPTT. PT tests the **extrinsic** (and common) pathway and warfarin effect; aPTT tests the **intrinsic** pathway and heparin effect.",
        "Saying रक्त is only आग्नेय. सुश्रुत records both views — आग्नेय and पाञ्चभौतिक (विस्रता, द्रवता, राग, स्पन्दन, लघुता).",
    ],
    q=[
        ("सुश्रुत के अनुसार रस को रक्त में बदलने वाले स्थान", ["यकृत् और प्लीहा", "हृदय और धमनी", "आमाशय और पक्वाशय", "वृक्क और बस्ति"], 0, "स खल्वाप्यो रसो यकृत्प्लीहानौ प्राप्य रागमुपैति — सु. सू. १४/४"),
        ("Normal life span of a red blood cell", ["120 days", "8–12 days", "30 days", "1 year"], 0, "Senescent RBCs are removed in the spleen"),
        ("Vitamin K-dependent clotting factors", ["II, VII, IX, X", "I, V, VIII, XIII", "III, IV, XI, XII", "V, VIII, XI, XII"], 0, "Warfarin antagonises vitamin K"),
    ],
))

# ------------------------------------------------------------ 18 immunity
NOTES.append(dict(
    n=18, slug="immunity-vyadhikshamatva-bala-ojas",
    title="Immunity — innate and acquired immunity, antibodies, and व्याधिक्षमत्व-बल-ओज",
    unit="Paper II · Unit 18 — Immunity",
    glance="""
Immunity is the body's ability to resist infection and other foreign agents; it has an **innate** (non-specific, immediate) and an **acquired** (specific, with memory) arm.
Acquired immunity is **humoral** (B lymphocytes → plasma cells → antibodies) and **cell-mediated** (T lymphocytes — helper CD4⁺, cytotoxic CD8⁺, regulatory).
Five antibody classes — IgG, IgA, IgM, IgE, IgD — each with a typical role; vaccines create active acquired immunity, maternal IgG gives passive natural immunity.
चरक: not every body is equally able to resist disease (व्याधिक्षमत्व); very fat, very lean, malnourished and weak-minded bodies are अव्याधिसह (cannot withstand disease).
बल is three-fold — सहज (inborn), कालज (by age and season), युक्तिकृत (acquired by diet, conduct, रसायन) — and सुश्रुत equates बल with ओज, the essence of all धातु.""",
    objectives=[
        "Classify immunity (innate/acquired; active/passive; natural/artificial) with examples.",
        "Describe the components of innate immunity — barriers, phagocytes, NK cells, complement, inflammation, fever.",
        "Explain humoral and cell-mediated immunity, antigen presentation (MHC I and II), primary and secondary responses, and the five immunoglobulins.",
        "Outline hypersensitivity (Gell & Coombs types I–IV), tolerance and autoimmunity, and the basis of vaccination.",
        "Explain व्याधिक्षमत्व, त्रिविध बल and ओज with references and correlate them with modern immunity.",
    ],
    terms=[
        ("व्याधिक्षमत्व", "capacity to resist disease (immunity)", "च. सू. २८/७"),
        ("व्याधिसह / अव्याधिसह", "able / unable to withstand disease", "च. सू. २८/७"),
        ("बल", "strength — physical, mental and resistive", "च. सू. ११/३६; सु. सू. १५/१९"),
        ("सहज बल", "inborn strength of body and mind (constitutional)", "च. सू. ११/३६"),
        ("कालज बल", "strength by season and age", "च. सू. ११/३६"),
        ("युक्तिकृत बल", "strength acquired by proper diet and activity", "च. सू. ११/३६"),
        ("ओज", "the essence (परम तेज) of all धातु; seat हृदय", "सु. सू. १५/१९; च. सू. १७/७४"),
        ("रसायन", "rejuvenative therapy that builds धातु, ओज and बल", "च. चि. १ (textbook)"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Classification

| | Natural | Artificial |
|---|---|---|
| **Active** (own antibodies/T cells; slow onset, long memory) | after an infection | vaccination (live attenuated, killed, toxoid, subunit, mRNA) |
| **Passive** (ready-made antibodies; immediate, short-lived — weeks to months) | maternal IgG across the placenta; IgA in breast milk/colostrum | antiserum, immunoglobulin (anti-rabies Ig, anti-tetanus Ig, anti-D) |

#### 4.2 Innate (non-specific) immunity
- **Barriers:** intact skin, mucus and cilia, gastric acid, lysozyme in tears and saliva, normal flora.
- **Phagocytes:** **neutrophils** (first to arrive; die after phagocytosis → pus) and **monocyte-macrophages** (tissue macrophages — Kupffer cells, alveolar macrophages, microglia); chemotaxis → opsonisation → phagocytosis → killing by respiratory burst and lysosomal enzymes.
- **Natural killer (NK) cells:** kill virus-infected and tumour cells without prior sensitisation.
- **Complement** (classical, alternative, lectin pathways): opsonisation (C3b), chemotaxis (C5a), membrane attack complex (C5b–C9).
- **Inflammation** (rubor, calor, tumor, dolor, functio laesa), **fever** (IL-1, IL-6, TNF act on the hypothalamus via prostaglandin E₂), **interferons** (antiviral).
- **Pattern recognition receptors** (e.g. Toll-like receptors) recognise common microbial patterns.

#### 4.3 Acquired (specific) immunity
- **Lymphoid organs:** primary — bone marrow (B cells mature) and **thymus** (T cells mature); secondary — lymph nodes, spleen, MALT (tonsils, Peyer's patches).
- **Antigen presentation:** **MHC class I** (on all nucleated cells) presents intracellular (e.g. viral) peptides to **CD8⁺ cytotoxic T cells**; **MHC class II** (on antigen-presenting cells — dendritic cells, macrophages, B cells) presents extracellular antigens to **CD4⁺ helper T cells**.
- **Helper T cells** release cytokines (IL-2 etc.) that drive both B-cell and cytotoxic T-cell responses — HIV destroys CD4⁺ cells, collapsing both arms.
- **Humoral immunity:** B cell + antigen (+ T-helper signal) → clonal expansion → **plasma cells** (antibodies) and **memory B cells**.
- **Cell-mediated immunity:** cytotoxic T cells kill infected/foreign cells (perforin, granzyme); responsible for graft rejection, tuberculin (Mantoux) reaction, defence against intracellular microbes.
- **Primary vs secondary response:** the first exposure gives a lag of about 1–2 weeks with mainly **IgM**; re-exposure gives a faster, larger, longer **IgG** response because of memory cells — the basis of booster doses.

#### 4.4 Immunoglobulins

| Class | Key features |
|---|---|
| **IgG** | most abundant (~75%); only one that **crosses the placenta**; secondary response; opsonises, activates complement |
| **IgA** | **secretory** (dimer with secretory piece) in tears, saliva, gut and **colostrum/breast milk**; mucosal defence |
| **IgM** | **pentamer**, largest; **first** antibody of the primary response; natural ABO antibodies; strong complement activator |
| **IgE** | binds mast cells and basophils; **allergy (type I) and helminths**; lowest serum level |
| **IgD** | mainly a B-cell surface receptor |

Basic structure: two heavy + two light chains joined by disulphide bonds; **Fab** binds antigen, **Fc** binds cells/complement.

#### 4.5 When immunity misfires
- **Hypersensitivity (Gell & Coombs):** Type I — immediate, IgE (anaphylaxis, asthma, hay fever); Type II — antibody against cell-surface antigens (transfusion reaction, Rh disease); Type III — immune complexes (serum sickness, SLE, post-streptococcal glomerulonephritis); Type IV — delayed, T-cell mediated (Mantoux test, contact dermatitis).
- **Tolerance** (self vs non-self, learned largely in the thymus) and **autoimmunity** when it fails (type 1 diabetes, rheumatoid arthritis, Hashimoto's thyroiditis).
- **Immunodeficiency:** primary (congenital) or secondary — malnutrition, HIV, steroids, chemotherapy, extremes of age.

### Part B — आयुर्वेदीय correlation: व्याधिक्षमत्व, बल, ओज

#### 4.6 व्याधिक्षमत्व — not every body resists disease equally

{shloka("च. सू. २८/७", "ca28", ["न हि सर्वाण्यपथ्यानि तुल्यदोषाणि, न च सर्वे दोषास्तुल्यबलाः, न च सर्वाणि शरीराणि व्याधिक्षमत्वे समर्थानि भवन्ति"], "सभी अपथ्य समान रूप से दोषकारक नहीं होते, सभी दोष समान बल वाले नहीं होते, और सभी शरीर व्याधि का प्रतिरोध [व्याधिक्षमत्व] करने में समर्थ नहीं होते।", part=True)}

{shloka("च. सू. २८/७", "ca28", ["शरीराणि चातिस्थूलान्यतिकृशान्यनिविष्टमांसशोणितास्थीनि दुर्बलान्यसात्म्याहारोपचितान्यल्पाहाराण्यल्पसत्त्वानि च भवन्त्यव्याधिसहानि, विपरीतानि पुनर्व्याधिसहानि"], "अति स्थूल, अति कृश, जिनके मांस-रक्त-अस्थि ठीक से सुगठित न हों, दुर्बल, असात्म्य आहार से पुष्ट, अल्प आहार लेने वाले और अल्प सत्त्व [कमज़ोर मन] वाले शरीर व्याधि को सहन नहीं कर पाते [अव्याधिसह]; इनके विपरीत शरीर व्याधिसह होते हैं।", part=True)}

चक्रपाणि's commentary on this passage explains व्याधिक्षमत्व as two-fold — the power to **check the strength of a disease** (व्याधिबल-विरोधित्व) and the power to **prevent its arising** (व्याधि-उत्पाद-प्रतिबन्धकत्व). *(Paraphrased in English from the commentary; the commentary text itself is not quoted because no witness is saved.)*

{box("key", "Read it in modern words: ==व्याधि-उत्पाद-प्रतिबन्धकत्व ≈ preventing infection== (barriers, innate immunity, vaccination) and ==व्याधिबल-विरोधित्व ≈ limiting disease once it starts== (effective immune response, recovery). चरक's list of अव्याधिसह bodies — obese, wasted, malnourished, mentally weak — matches modern risk groups for poor immunity: malnutrition, obesity, chronic stress.")}

#### 4.7 त्रिविध बल

{shloka("च. सू. ११/३६", "ca11", ["त्रिविधं बलमिति --- सहजं, कालजं, युक्तिकृतं च । सहजं यच्छरीरसत्त्वयोः प्राकृतं, कालकृतमृतुविभागजं वयःकृतं च, युक्तिकृतं पुनस्तद्यदाहारचेष्टायोगजम्"], "बल तीन प्रकार का है — सहज, कालज और युक्तिकृत। सहज वह है जो शरीर और सत्त्व [मन] में स्वाभाविक [जन्म से] हो; कालकृत ऋतु-विभाग और आयु से उत्पन्न होता है; युक्तिकृत वह है जो उचित आहार और चेष्टा [व्यायाम-विश्राम आदि] के योग से उत्पन्न हो।")}

| बल | Meaning | Modern parallel (teaching bridge) |
|---|---|---|
| सहज | inborn, from प्रकृति and parents' शुक्र-शोणित | innate immunity, genetic make-up (HLA type) |
| कालज | by season (strongest in हेमन्त-शिशिर, least in ग्रीष्म-वर्षा) and by age (best in youth) | low immunity in neonates and elderly (immunosenescence); seasonal infections |
| युक्तिकृत | built by diet, exercise, sleep, रसायन | acquired immunity incl. vaccination; nutrition and lifestyle |

#### 4.8 बल = ओज (सुश्रुत) and ओज in the heart (चरक)

{shloka("सु. सू. १५/१९", "su15", ["तत्र रसादीनां शुक्रान्तानां धातूनां यत् परं तेजस्तत् खल्वोजस्तदेव बलमित्युच्यते स्वशास्त्रसिद्धान्तात्"], "रस से लेकर शुक्र तक के धातुओं का जो परम तेज [सार] है, वही ओज है; और अपने शास्त्र के सिद्धान्त से उसी को बल कहा जाता है।")}

{shloka("सु. सू. १५/२०", "su15", ["तत्र बलेन स्थिरोपचितमांसता सर्वचेष्टास्वप्रतिघातः स्वरवर्णप्रसादो", "बाह्यानामाभ्यन्तराणां च करणानामात्मकार्यप्रतिपत्तिर्भवति"], "बल से मांस स्थिर और पुष्ट होता है, सब चेष्टाओं में रुकावट नहीं होती, स्वर और वर्ण प्रसन्न [निर्मल] होते हैं, तथा बाह्य [इन्द्रियाँ] और आभ्यन्तर [मन-बुद्धि] करण अपना-अपना कार्य ठीक से करते हैं।")}

{shloka("च. सू. १७/७४", "ca17", ["हृदि तिष्ठति यच्छुद्धं रक्तमीषत्सपीतकम्", "ओजः शरीरे सङ्ख्यातं तन्नाशान्ना विनश्यति"], "जो हृदय में स्थित, शुद्ध, कुछ लाल और कुछ पीला-सा है, उसे शरीर में ओज कहा गया है; उसके नाश से मनुष्य नष्ट हो जाता है।")}

**ओज-क्षय causes (सु. सू. १५/२३):** अभिघात (injury), धातु-क्षय, कोप (anger), शोक (grief), ध्यान (worry), श्रम (exhaustion), क्षुधा (hunger). Its three stages — विस्रंस, व्यापत्, क्षय — are in the Ojas note (Unit 10).

{box("mem", "**बल-वर्धक in चरक's words** — वीर्यं बलवर्धनानाम् (च. सू. ३०/१५): of all things that increase बल, वीर्य [vigour, potency] is the best. Practical युक्तिकृत बल: सात्म्य balanced diet, timely sleep, regular moderate exercise, ब्रह्मचर्य, प्रसन्न मन, रसायन (आमलकी, गुडूची, अश्वगन्धा are the classroom examples).")}""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ```
>                    IMMUNITY / व्याधिक्षमत्व
>          ┌──────────────────┴──────────────────┐
>   INNATE (सहज-like)                     ACQUIRED (युक्तिकृत-like)
>   barriers · phagocytes ·              ┌──────────┴──────────┐
>   NK · complement · fever        HUMORAL (B → plasma     CELL-MEDIATED
>                                  cell → IgG/A/M/E/D)     (CD4 help, CD8 kill)
>   prevents onset ≈ व्याधि-उत्पाद-प्रतिबन्धकत्व   limits disease ≈ व्याधिबल-विरोधित्व
>   kept up by ओज (सु. सू. १५/१९) — lowered by अभिघात, क्षय, कोप, शोक, ध्यान, श्रम, क्षुधा
> ```""",
    clinical="""
**Malnutrition is the commonest secondary immunodeficiency** worldwide — matching चरक's अल्पाहार, अनिविष्टमांसशोणितास्थि (poorly built tissue) bodies being अव्याधिसह.
**Obesity** impairs immunity (chronic low-grade inflammation, worse outcomes in infections) — the अतिस्थूल body is also अव्याधिसह.
**Stress (शोक, ध्यान, कोप)** raises cortisol, which suppresses lymphocytes — consistent with ओज-क्षय from mental causes.
**Age:** neonates depend on maternal IgG and breast-milk IgA; the elderly show immunosenescence — कालज बल.
**Vaccination** is the clearest modern example of युक्तिकृत (acquired) बल; रसायन is studied as immunomodulation, but clinical claims need trial evidence — do not equate रसायन with vaccination in an exam.""",
    exam=dict(
        weight="Classification of immunity, humoral vs cell-mediated immunity and immunoglobulins are standard modern questions; व्याधिक्षमत्व with त्रिविध बल is the classical long answer, often combined with ओज.",
        long=["Classify immunity. Describe humoral and cell-mediated immunity.",
              "Define व्याधिक्षमत्व. Describe त्रिविध बल and the relation of ओज and बल, and correlate with modern immunity."],
        short=["Immunoglobulins — types and functions", "Primary and secondary immune response", "Hypersensitivity reactions", "Innate immunity", "त्रिविध बल", "अव्याधिसह शरीर (च. सू. २८/७)"],
        viva=["Which immunoglobulin crosses the placenta?", "Which is the first antibody in a primary response?", "Which cells does HIV destroy?", "Name the three types of बल.", "According to सुश्रुत, what is बल?", "Which bodies are अव्याधिसह according to चरक?"],
    ),
    mistakes=[
        "Calling vaccination passive immunity. A vaccine makes the body produce its own antibodies and memory cells — **active artificial** immunity; ready-made antibodies (antiserum, immunoglobulin) are passive.",
        "Treating सहज बल as 'immunity from birth by vaccination'. सहज बल is inborn constitutional strength of body and mind; vaccination and diet belong to युक्तिकृत बल.",
        "Writing that ओज and immunity are the same thing. ओज is the essence of all धातु that underlies बल and व्याधिक्षमत्व; the link with immunity is a teaching correlation.",
    ],
    q=[
        ("Which immunoglobulin crosses the placenta?", ["IgG", "IgM", "IgA", "IgE"], 0, "Passive natural immunity of the newborn"),
        ("चरक के अनुसार आहार और चेष्टा के योग से उत्पन्न बल", ["युक्तिकृत", "सहज", "कालज", "ऋतुज"], 0, "युक्तिकृतं पुनस्तद्यदाहारचेष्टायोगजम् — च. सू. ११/३६"),
        ("सुश्रुत के अनुसार 'तदेव बलमित्युच्यते' — यह किसके लिए कहा गया है?", ["ओज", "रक्त", "मांस", "शुक्र"], 0, "धातूनां यत् परं तेजस्तत् खल्वोजस्तदेव बलम् — सु. सू. १५/१९"),
    ],
))
