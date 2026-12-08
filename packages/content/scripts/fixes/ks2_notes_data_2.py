"""AyUG-KS Paper II notes 19-20: cardiovascular physiology, muscle physiology (AaptaKosha editorial, AI-drafted)."""
from ks2_notes_lib import shloka, box

NOTES = []

# ------------------------------------------------------------ 19 CVS
NOTES.append(dict(
    n=19, slug="cardiovascular-physiology-hridaya-rasa-samvahana",
    title="Physiology of the cardiovascular system — cardiac cycle, ECG, blood pressure and हृदय-रस संवहन",
    unit="Paper II · Unit 19 — Physiology of cardio-vascular system",
    glance="""
The heart is a two-sided pump: the right side drives the pulmonary circulation, the left side the systemic circulation; cardiac output ≈ 5 L/min at rest (stroke volume ~70 mL × heart rate ~72/min).
Each beat starts in the SA node, is delayed in the AV node and spreads through the His-Purkinje system; the ECG records this electrical sequence.
Blood pressure (≈ 120/80 mmHg) is cardiac output × peripheral resistance, held steady minute to minute by the baroreceptor reflex and long term by the kidney and the renin-angiotensin-aldosterone system.
In आयुर्वेद, हृदय (heart) is the मूल (root) of रसवह स्रोतस् and of the दश महामूल धमनी; from it रस is driven through the whole body by व्यान वायु, continuously and simultaneously.
हृदय is also the seat of पर ओज and चेतना (consciousness) — injury to it causes मूर्च्छा (fainting), its rupture death (च. सू. ३०).""",
    objectives=[
        "Describe the properties of cardiac muscle and the conducting system of the heart.",
        "Describe the phases of the cardiac cycle with pressure–volume events and heart sounds.",
        "Explain the normal ECG and its intervals.",
        "Define cardiac output, stroke volume and blood pressure; explain their regulation (Frank-Starling law, baroreceptor reflex, RAAS).",
        "Explain हृदय, रसवह स्रोतस्, धमनी-सिरा-स्रोतस् and व्यान-driven रस संवहन with references, and correlate them with the circulation.",
    ],
    terms=[
        ("हृदय", "heart; seat of पर ओज and चेतना", "च. सू. ३०/३–७"),
        ("महामूल", "great root — हृदय as root of the ten धमनी", "च. सू. ३०/३, ८"),
        ("धमनी", "vessel that pulsates (ध्मान)", "च. सू. ३०/१२"),
        ("सिरा", "vessel that flows/moves (सरण)", "च. सू. ३०/१२"),
        ("स्रोतस्", "channel that oozes/transports (स्रवण)", "च. सू. ३०/१२"),
        ("रसवह स्रोतस्", "channels carrying रस; मूल हृदय and ten धमनी", "च. वि. ५/७"),
        ("व्यान वायु", "the वायु that spreads रस through the body", "च. चि. १५/३६"),
        ("विक्षेप", "throwing/propelling (of रस by व्यान)", "च. चि. १५/३६"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Properties of cardiac muscle
- **Autorhythmicity** — pacemaker cells depolarise spontaneously (funny current Iƒ, then Ca²⁺ channels). Intrinsic rates: **SA node 70–80/min**, AV node 40–60/min, Purkinje fibres 15–40/min.
- **Conductivity** — gap junctions make the atria and the ventricles each a functional syncytium.
- **Excitability with a long refractory period** (≈ 0.25–0.30 s in ventricles, almost as long as systole) — so **cardiac muscle cannot be tetanised**.
- **Contractility** — follows the **Frank-Starling law**: within limits, the greater the end-diastolic stretch, the stronger the contraction ("the heart pumps what it receives").
- Ventricular action potential: phase 0 (fast Na⁺ entry) → 1 → **2 plateau (slow Ca²⁺ entry)** → 3 (K⁺ exit) → 4 (resting ≈ −90 mV).

#### 4.2 Conducting system
SA node (pacemaker, right atrium near the SVC) → atrial muscle and internodal pathways → **AV node (delay ≈ 0.1 s, so the atria empty before the ventricles contract)** → bundle of His → right and left bundle branches → Purkinje fibres (fastest conduction, 1.5–4 m/s).

#### 4.3 Cardiac cycle (heart rate 75/min → cycle 0.8 s)

| Phase | Valves | Key event |
|---|---|---|
| Atrial systole (≈ 0.1 s) | AV open, semilunar shut | tops up the ventricles (~20–25% of filling at rest); **S4** if audible |
| Isovolumetric contraction | all closed | ventricular pressure rises; **S1** (AV valves close) |
| Ejection — rapid then reduced | semilunar open | stroke volume leaves (~70 mL) |
| Isovolumetric relaxation | all closed | pressure falls; **S2** (aortic + pulmonary valves close) |
| Filling — rapid, diastasis | AV open | most filling is passive; **S3** in rapid filling (normal in children) |

Ventricular systole ≈ 0.3 s, diastole ≈ 0.5 s; at fast heart rates **diastole shortens most** — and the left ventricle gets most of its coronary flow in diastole.

**Volumes:** EDV ≈ 120 mL, ESV ≈ 50 mL, SV ≈ 70 mL, **ejection fraction ≈ 55–70%**. **Cardiac output** = SV × HR ≈ 5 L/min; cardiac index ≈ 3 L/min/m².

#### 4.4 The normal ECG (lead II, paper speed 25 mm/s)

| Wave / interval | Meaning | Normal |
|---|---|---|
| P wave | atrial depolarisation | < 0.12 s |
| PR interval | SA → AV → His conduction | **0.12–0.20 s** |
| QRS complex | ventricular depolarisation (atrial repolarisation hidden) | **0.06–0.10 s** (< 0.12) |
| ST segment | ventricles fully depolarised | isoelectric |
| T wave | ventricular repolarisation | upright in lead II |
| QT interval | total ventricular electrical systole | ≈ 0.35–0.44 s (rate-dependent; use QTc) |

Heart rate from the ECG = 1500 ÷ number of small squares between two R waves (or 300 ÷ big squares).

#### 4.5 Blood pressure and its regulation
- Normal adult ≈ **120/80 mmHg**; pulse pressure ≈ 40 mmHg; **mean arterial pressure ≈ diastolic + ⅓ pulse pressure ≈ 93 mmHg**. Hypertension thresholds depend on the guideline (≥ 140/90 in JNC-7/ISH; ≥ 130/80 in ACC/AHA 2017 — *verify which your university follows*).
- **BP = cardiac output × total peripheral resistance**; resistance is set mainly by the **arterioles** (Poiseuille: resistance ∝ 1/r⁴).
- **Short term (seconds):** **baroreceptor reflex** — carotid sinus (IX nerve) and aortic arch (X nerve) → vasomotor centre in the medulla → ↑ vagal and ↓ sympathetic outflow when BP rises. Chemoreceptor and CNS-ischaemic responses act at low pressures.
- **Intermediate:** capillary fluid shift, stress-relaxation of vessels.
- **Long term (hours to days):** **renal–body fluid mechanism** (pressure natriuresis) and **renin–angiotensin–aldosterone system** (angiotensin II vasoconstricts; aldosterone retains Na⁺ and water); ADH; natriuretic peptides (ANP from atria) oppose them.

#### 4.6 Circulation and capillary exchange
- Distribution of blood volume: about **84% in the systemic circulation (≈ 64% in veins — capacitance vessels)**, 9% in the lungs, 7% in the heart.
- Pulmonary artery pressure ≈ 25/8 mmHg — a low-pressure, low-resistance circuit.
- Velocity is highest in the aorta and slowest in the capillaries (largest total cross-section) — time for exchange.
- **Starling forces** across the capillary: hydrostatic pressure pushes fluid out at the arterial end; plasma colloid osmotic pressure (≈ 28 mmHg, mainly albumin) pulls it back; the small excess returns as **lymph** (≈ 2–3 L/day). Low albumin or raised venous pressure → **oedema**.
- Coronary flow ≈ 225–250 mL/min (≈ 4–5% of cardiac output); myocardium extracts ~70% of delivered O₂ even at rest.

### Part B — आयुर्वेदीय correlation: हृदय and रस संवहन

#### 4.7 हृदय — the great root

{shloka("च. सू. ३०/३–४", "ca30", ["अर्थे दश महामूलाः समासक्ता महाफलाः", "महच्चार्थश्च हृदयं पर्यायैरुच्यते बुधैः", "षडङ्गमङ्गं विज्ञानमिन्द्रियाण्यर्थपञ्चकम्", "आत्मा च सगुणश्चेतश्चिन्त्यं च हृदि संश्रितम्"], "महान् फल देने वाले दश महामूल [धमनी] 'अर्थ' [हृदय] से जुड़े हैं; विद्वान हृदय को 'महत्' और 'अर्थ' — इन पर्यायों से कहते हैं। छह अंगों वाला शरीर, विज्ञान [बुद्धि], इन्द्रियाँ, पाँच इन्द्रियार्थ, गुणों सहित आत्मा, मन और चिन्त्य [मन का विषय] — ये सब हृदय पर आश्रित हैं।")}

{shloka("च. सू. ३०/७–८", "ca30", ["तत् परस्यौजसः स्थानं तत्र चैतन्यसङ्ग्रहः", "हृदयं महदर्थश्च तस्मादुक्तं चिकित्सकैः", "तेन मूलेन महता महामूला मता दश", "ओजोवहाः शरीरेऽस्मिन् विधम्यन्ते समन्ततः"], "वह [हृदय] पर ओज का स्थान है और वहीं चेतना का संग्रह है; इसलिए चिकित्सक हृदय को 'महत्' और 'अर्थ' कहते हैं। उस महान् मूल से जुड़े दश [धमनी] 'महामूल' माने गए हैं; ये ओजोवह [धमनी] इस शरीर में चारों ओर स्पन्दित होती [फैलती] हैं।")}

{shloka("च. सू. ३०/१२", "ca30", ["ध्मानाद्धमन्यः स्रवणात् स्रोतांसि सरणात्सिराः"], "ध्मान [स्पन्दन, पम्पिंग] के कारण 'धमनी', स्रवण [रिसना, बहाना] के कारण 'स्रोतस्' और सरण [गति] के कारण 'सिरा' कहलाती हैं।", part=True)}

{box("key", "The three vessel words are defined by **function**, not anatomy: ==धमनी — ध्मान (pulsation)==, ==सिरा — सरण (flow)==, ==स्रोतस् — स्रवण (oozing/exchange)==. A neat bridge: arteries pulsate, veins conduct flow, capillaries and tissue channels exchange. Note also च. सू. ३०/६ — injury to हृदय causes मूर्च्छा, its rupture causes death.")}

#### 4.8 रसवह स्रोतस् and the circulation of रस

{shloka("च. वि. ५/७", "vi5", ["रसवहानां स्रोतसां हृदयं मूलं दश च धमन्यः"], "रसवह स्रोतसों का मूल हृदय और दश धमनियाँ हैं।", part=True)}

{shloka("सु. सू. १४/३", "su14", ["तस्य हृदयं स्थानं स हृदयाच्चतुर्विंशतिधमनीरनुप्रविश्योर्ध्वगा दश दशाधोगामिन्यश्चतस्रश्च तिर्यग्गाः कृत्स्नं शरीरमहरहस्तर्पयति वर्धयति धारयति यापयति चादृष्टहेतुकेन कर्मणा"], "उस [रस] का स्थान हृदय है। वह हृदय से चौबीस धमनियों में — दस ऊर्ध्वगामी, दस अधोगामी और चार तिर्यग्गामी — प्रवेश करके अदृष्ट-हेतुक कर्म से सम्पूर्ण शरीर को प्रतिदिन तृप्त करता है, बढ़ाता है, धारण करता है और जीवित रखता है।", part=True)}

{shloka("च. चि. १५/३६", "ci15", ["व्यानेन रसधातुर्हि विक्षेपोचितकर्मणा", "युगपत् सर्वतोऽजस्रं देहे विक्षिप्यते सदा"], "विक्षेप [फेंकने-फैलाने] के उचित कर्म वाले व्यान वायु द्वारा रस धातु एक साथ, सब ओर, निरन्तर और सदा पूरे शरीर में फैलाया जाता है।")}

{shloka("सु. सू. १४/१६", "su14", ["स शब्दार्चिर्जलसन्तानवदणुना विशेषेणानुधावत्येवं शरीरं केवलम्"], "वह [रस] शब्द, अग्नि-ज्वाला [अर्चि] और जल के प्रवाह की भाँति सूक्ष्म [मार्गों] से विशेष रूप से पूरे शरीर में दौड़ता है।")}

{box("mem", "**Three गति of रस** (सु. सू. १४/१६, as taught): ==शब्द-सन्तान== (like sound — in all directions, across), ==अर्चि-सन्तान== (like a flame — upward), ==जल-सन्तान== (like water — downward). Textbooks map these to the spread of the circulation in all directions; it is a teaching analogy.")}

{shloka("च. सू. १७/६४", "ca17", ["घट्टते सहते शब्दं नोच्चैर्द्रवति शूल्यते", "हृदयं ताम्यति स्वल्पचेष्टस्यापि रसक्षये"], "रस-क्षय में [व्यक्ति] बेचैन रहता है, ऊँचा शब्द सहन नहीं कर पाता, हृदय धड़कता है, शूल होता है, और थोड़े से परिश्रम में भी हृदय थक [डूब] जाता है।")}

सुश्रुत's रस-क्षय list is similar: हृत्पीडा (cardiac discomfort), कम्प (tremor), शून्यता (emptiness) and तृष्णा (thirst) (सु. सू. १५, क्षय-प्रकरण) — a fair description of **hypovolaemia/dehydration**: tachycardia, palpitation, exertional breathlessness, thirst.""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ```
>  SA node ──0.1 s delay──▶ AV node ──▶ His ──▶ bundle branches ──▶ Purkinje
>   (P wave)                 (PR 0.12–0.20 s)          (QRS 0.06–0.10 s)   (T = repolarisation)
>
>  हृदय (मूल) ──व्यान वायु 🔵 विक्षेप──▶ २४ धमनी: १० ऊर्ध्वग · १० अधोग · ४ तिर्यग्
>        │                                       │
>   पर ओज · चेतना                    रस → तर्पण, वर्धन, धारण, यापन (सु. सू. १४/३)
>   धमनी = ध्मान · सिरा = सरण · स्रोतस् = स्रवण (च. सू. ३०/१२)
> ```""",
    clinical="""
**Heart as root of रस:** cardiac failure produces breathlessness, oedema and fatigue — the "रस does not reach the tissues" picture; low cardiac output first shows as exertional fatigue (हृदयं ताम्यति स्वल्पचेष्टस्य).
**रस-क्षय ↔ dehydration / hypovolaemia:** tachycardia, palpitation, intolerance of noise and exertion, thirst; treated with fluids — the classical line is स्वयोनिवर्धन (replenish with like substance).
**हृदय and मूर्च्छा:** syncope from arrhythmia or low cardiac output matches च. सू. ३०/६ (तस्योपघातान्मूर्च्छायं भेदान्मरणमृच्छति).
**Mind–heart link (हृदय as seat of चेतना, मन):** emotional stress triggers tachycardia, hypertension and even stress cardiomyopathy — used in class to illustrate why चरक asks to avoid मनसो दुःखहेतवः (च. सू. ३०/१३).
**Blood pressure checks** in every patient: correct cuff size, seated, arm at heart level, two readings — a practical skill tested in practicals.""",
    exam=dict(
        weight="Cardiac cycle (with a diagram), conducting system + ECG, and regulation of blood pressure are the three high-frequency modern long answers; हृदय with दश महामूल and रसवह स्रोतस् is the classical short note.",
        long=["Describe the cardiac cycle with pressure and volume changes and heart sounds.",
              "Define blood pressure. Describe its short-term and long-term regulation.",
              "Describe हृदय according to आयुर्वेद — its synonyms, functions, relation with ओज and रस संवहन."],
        short=["Conducting system of the heart", "Normal ECG", "Frank-Starling law", "Baroreceptor reflex", "दश महामूल धमनी", "रसवह स्रोतस्", "व्यान वायु and रस विक्षेप"],
        viva=["Normal PR interval?", "What causes the first heart sound?", "Why can cardiac muscle not be tetanised?", "What is the pacemaker of the heart?", "मूल of रसवह स्रोतस्?", "Into how many धमनी does रस enter from हृदय according to सुश्रुत?", "धमनी, सिरा, स्रोतस् — derive each name."],
    ),
    mistakes=[
        "Saying S1 is caused by the closure of the aortic and pulmonary valves. **S1 = AV (mitral, tricuspid) valve closure**; S2 = semilunar valve closure.",
        "Writing that the QRS complex includes atrial repolarisation as a separate wave. Atrial repolarisation occurs at the same time and is hidden in the QRS.",
        "Quoting the 24 धमनी of सुश्रुत as the 10 महामूल of चरक. चरक's 10 महामूल are the ओजोवह धमनी from हृदय; सुश्रुत's 24 (10 + 10 + 4) carry रस — two different counts from two schools.",
    ],
    q=[
        ("Normal PR interval in the ECG", ["0.12–0.20 s", "0.06–0.10 s", "0.35–0.44 s", "0.20–0.30 s"], 0, "SA → AV → His conduction time"),
        ("चरक के अनुसार रसवह स्रोतस् का मूल", ["हृदय और दश धमनी", "यकृत् और प्लीहा", "आमाशय", "वृक्क और वपावहन"], 0, "रसवहानां स्रोतसां हृदयं मूलं दश च धमन्यः — च. वि. ५/७"),
        ("'ध्मानाद्धमन्यः' — 'सरणात्' से कौन?", ["सिरा", "धमनी", "स्रोतस्", "स्नायु"], 0, "ध्मानाद्धमन्यः स्रवणात् स्रोतांसि सरणात्सिराः — च. सू. ३०/१२"),
    ],
))

# ------------------------------------------------------------ 20 muscle
NOTES.append(dict(
    n=20, slug="muscle-physiology-mamsa-dhatu",
    title="Muscle physiology — skeletal, cardiac and smooth muscle, contraction, and मांस धातु",
    unit="Paper II · Unit 20 — Muscle physiology",
    glance="""
There are three muscle types: skeletal (voluntary, striated, multinucleated), cardiac (involuntary, striated, syncytial) and smooth (involuntary, non-striated); skeletal muscle is about 40% of body weight.
Contraction follows the **sliding filament** model: Ca²⁺ released from the sarcoplasmic reticulum binds troponin C, tropomyosin moves, myosin heads bind actin and pull — powered by ATP.
Motor units, summation and tetanus grade the force; type I (slow, red, oxidative) and type II (fast, white, glycolytic) fibres suit endurance and power.
In आयुर्वेद, मांस धातु (muscle tissue) forms from रक्त; its function is लेपन (plastering/covering the body) and शरीरपुष्टि; मांसवह स्रोतस् have स्नायु and त्वक् as मूल.
सुश्रुत counts ५०० पेशी (muscles) — २० more in women; चरक counts ४००.""",
    objectives=[
        "Compare skeletal, cardiac and smooth muscle.",
        "Describe the structure of the sarcomere and the neuromuscular junction.",
        "Explain excitation–contraction coupling and the sliding filament mechanism; the role of ATP, Ca²⁺ and rigor mortis.",
        "Describe motor unit, twitch, summation, tetanus, isotonic/isometric contraction, fibre types and sources of energy.",
        "Explain मांस धातु — formation, कर्म, पेशी संख्या, मांसवह स्रोतस्, सार, वृद्धि-क्षय — and correlate it with muscle physiology.",
    ],
    terms=[
        ("मांस धातु", "muscle tissue", "सु. सू. १४/१०"),
        ("पेशी", "a muscle (bundle of मांस)", "सु. शा. ५/३७"),
        ("लेपन", "plastering/covering — कर्म of मांस", "धातुकर्म (textbook, अ. हृ. सू. ११)"),
        ("स्नायु", "ligament/tendon-like binding tissue", "च. वि. ५/७; सु. शा. ५/३५"),
        ("कण्डरा", "large tendon (उपधातु of रक्त)", "च. चि. १५/१७"),
        ("मांसवह स्रोतस्", "channels of मांस; मूल स्नायु and त्वक्", "च. वि. ५/७"),
        ("मांससार", "person with excellent मांस", "च. वि. ८/१०५"),
        ("वसा", "muscle fat — उपधातु of मांस", "च. चि. १५/१७"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Three types compared

| Feature | Skeletal | Cardiac | Smooth |
|---|---|---|---|
| Control | voluntary (somatic nerves) | involuntary, autorhythmic | involuntary (autonomic, hormones, stretch) |
| Striations | yes | yes | no |
| Nuclei | many, peripheral | 1–2, central | 1, central |
| Cell junctions | none (each fibre has its own nerve ending) | intercalated discs, gap junctions | gap junctions (single-unit) |
| Ca²⁺ source | sarcoplasmic reticulum | SR + extracellular (plateau) | mainly extracellular + SR |
| Ca²⁺ receptor | **troponin C** | troponin C | **calmodulin → myosin light chain kinase** |
| Tetanus | possible | not possible (long refractory period) | sustained tone ("latch") |

#### 4.2 Structure of skeletal muscle
Muscle → fascicles → **muscle fibre** (cell) → **myofibrils** → repeating **sarcomeres** (Z line to Z line, ≈ 2–2.5 µm at rest).
- **A band** — length of thick (**myosin**) filaments; **does not change** during contraction.
- **I band** — thin (**actin**) filaments only; **shortens**. **H zone** — myosin only; **shortens**. **M line** — centre.
- Thin filament = actin + **tropomyosin** (covers myosin-binding sites) + **troponin** (T binds tropomyosin, I inhibits, C binds Ca²⁺).
- **T-tubules** (invaginations of the sarcolemma) lie next to the **sarcoplasmic reticulum** terminal cisternae → the **triad**.

#### 4.3 Neuromuscular junction
Nerve action potential → voltage-gated Ca²⁺ entry into the terminal → release of **acetylcholine** → **nicotinic receptors** on the motor end plate → end-plate potential → muscle action potential (resting potential ≈ −80 to −90 mV). **Acetylcholinesterase** ends the signal. Myasthenia gravis = antibodies against the ACh receptor; curare blocks the receptor; neostigmine inhibits the esterase.

#### 4.4 Excitation–contraction coupling and the cross-bridge cycle
1. Muscle AP travels down the T-tubule → **DHP receptor** (voltage sensor) → opens **ryanodine receptors** of the SR → Ca²⁺ floods the cytosol.
2. Ca²⁺ binds **troponin C** → tropomyosin shifts → actin sites exposed.
3. Energised myosin head (ADP + Pi) binds actin → **power stroke** (Pi, ADP released) → filaments slide toward the M line.
4. **New ATP binds → head detaches**; ATP hydrolysis re-cocks the head; cycle repeats while Ca²⁺ is high.
5. **Relaxation:** SERCA pump returns Ca²⁺ to the SR (also needs ATP).
- **Rigor mortis:** after death ATP runs out → heads stay attached → stiffness.

#### 4.5 Grading force, types of contraction, energy
- **Motor unit** = one motor neuron + all fibres it supplies (few fibres for fine control — eye muscles; many for power — gastrocnemius). Force is graded by **recruitment** of units and by **frequency summation → tetanus**.
- **Isotonic** (length changes, tension constant — lifting) vs **isometric** (tension rises, length constant — holding/pushing a wall).
- **Length–tension relation:** maximum force at the resting sarcomere length with optimal overlap.
- **Fibre types:** **Type I** — slow, red (myoglobin), many mitochondria, fatigue-resistant (posture, marathon). **Type II** — fast, white, glycolytic, fatigue quickly (sprint, power).
- **Energy:** stored ATP (a few seconds) → **phosphocreatine** (≈ 8–10 s of maximal effort) → **anaerobic glycolysis** (lactate; ≈ 1–1.5 min) → **aerobic oxidation** (for prolonged work). Training increases mitochondria (endurance) or fibre size (hypertrophy).
- **Muscle tone** — slight continuous contraction maintained by the stretch reflex (muscle spindles).

#### 4.6 Smooth and cardiac muscle in brief
- **Smooth:** Ca²⁺ + **calmodulin** → **myosin light chain kinase** → phosphorylated myosin binds actin; slow, economical, sustained ("latch") — ideal for gut, vessels, bladder, uterus. Single-unit (visceral, with gap junctions) and multi-unit (iris, vas deferens).
- **Cardiac:** see Unit 19 — syncytium, plateau, long refractory period, Frank-Starling.

### Part B — आयुर्वेदीय correlation: मांस धातु

#### 4.7 Formation, function and channels

{shloka("सु. सू. १४/१०", "su14", ["रसाद्रक्तं ततो मांसं मांसान्मेदः प्रजायते", "मेदसोऽस्थि ततो मज्जा मज्ज्ञः शुक्रं तु जायते"], "रस से रक्त, उससे मांस, मांस से मेद उत्पन्न होता है; मेद से अस्थि, उससे मज्जा और मज्जा से शुक्र उत्पन्न होता है।")}

- **कर्म:** लेपन (covering and shaping the body) — and in सुश्रुत's words मांसं शरीरपुष्टिं मेदसश्च (मांस nourishes the body and the next धातु, मेद — सु. सू. १५, धातुकर्म प्रकरण).
- **उपधातु:** वसा (muscle fat) and the six layers of त्वक् (skin); **मल:** ख-मल (excretions of the ear, nose, eyes etc.) — मांसाद्वसा त्वचः षट् च … मांसस्य खमलाः (च. चि. १५/१७–१८).

{shloka("च. वि. ५/७", "vi5", ["मांसवहानां च स्रोतसां स्नायुर्मूलं त्वक् च"], "मांसवह स्रोतसों का मूल स्नायु और त्वचा हैं।", part=True)}

{box("key", "Why स्नायु and त्वक् as मूल of मांसवह? Muscle is anchored by स्नायु (tendon/ligament-like tissue) and wrapped by त्वक् and fasciae. Modern parallel: muscle acts through tendons, and the muscle-tendon unit and fascia are one functional system.")}

#### 4.8 पेशी — number and role

{shloka("सु. शा. ५/३७", "susha5", ["पञ्च पेशीशतानि भवन्ति तासां चत्वारि शतानि शाखासु कोष्ठे षट्षष्टिः ग्रीवां प्रत्यूर्ध्वं चतुस्त्रिंशत्"], "पेशियाँ पाँच सौ हैं; उनमें चार सौ शाखाओं [हाथ-पैर] में, छियासठ कोष्ठ [धड़] में और चौंतीस ग्रीवा से ऊपर हैं।", part=True)}

{shloka("सु. शा. ५/३८", "susha5", ["सिरास्नाय्वस्थिपर्वाणि सन्धयश्च शरीरिणाम्", "पेशीभिः संवृतान्यत्र बलवन्ति भवन्त्यतः"], "देहधारियों की सिराएँ, स्नायु, अस्थियाँ, पर्व और सन्धियाँ पेशियों से ढकी रहती हैं, इसी कारण वे बलवान् होती हैं।")}

- **Women:** २० more पेशी — १० in the breasts (5 each, developing in youth) and others in the reproductive tract (सु. शा. ५/३९).
- **चरक:** चत्वारि पेशीशतानि — **४००** (च. शा. ७/१४).

{shloka("च. शा. ७/१४", "csha7", ["नव स्नायुशतानि, सप्त सिराशतानि, द्वे धमनीशते, चत्वारि पेशीशतानि, सप्तोत्तरं मर्मशतं, द्वे सन्धिशते"], "नौ सौ स्नायु, सात सौ सिराएँ, दो सौ धमनियाँ, चार सौ पेशियाँ, एक सौ सात मर्म और दो सौ सन्धियाँ [हैं]।", part=True)}

#### 4.9 मांस सार, वृद्धि, क्षय
- **मांससार** person (च. वि. ८/१०५): temples, forehead, nape, eyes, cheeks, jaws, neck, shoulders, abdomen, axillae, chest, hands, feet and joints firm, heavy and well covered with flesh; has क्षमा, धृति, अलौल्य, health, बल and long life.
- **वृद्धि** (सु. सू. १५): enlargement of buttocks, cheeks, lips, genitals, thighs, arms and calves, and heaviness of the body.
- **क्षय:**

{shloka("सु. सू. १५ (क्षय-प्रकरण)", "su15", ["मांसक्षये स्फिग्गण्डौष्ठोपस्थोरुवक्षः कक्षापिण्डिकोदरग्रीवाशुष्कता रौक्ष्यतोदौ गात्राणां सदनं धमनीशैथिल्यं च"], "मांस-क्षय में नितम्ब, गाल, ओठ, उपस्थ, जाँघें, छाती, कक्षा, पिण्डलियाँ, उदर और ग्रीवा सूख जाते हैं; रूक्षता और तोद [चुभन-सी पीड़ा], अंगों में शिथिलता-थकान और धमनियों की शिथिलता होती है।", part=True)}""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ```
>  Nerve AP → ACh → end plate → muscle AP → T-tubule (DHP) → SR (ryanodine) → Ca²⁺
>      → troponin C → tropomyosin moves → myosin–actin cross-bridge → power stroke
>      → ATP binds → detach → (repeat)      relax: SERCA pumps Ca²⁺ back (ATP)
>
>  रक्त ──मांस-धात्वग्नि──▶ मांस (लेपन, शरीरपुष्टि) ──▶ मेद
>          उपधातु: वसा, षट् त्वचा   ·   मल: ख-मल   ·   मूल: स्नायु, त्वक्
>          पेशी: सुश्रुत ५०० (+२० स्त्री) · चरक ४००
> ```""",
    clinical="""
**मांस-क्षय ↔ sarcopenia and wasting:** loss of muscle mass and strength in the elderly, cancer cachexia, tuberculosis and malnutrition — the buttocks, cheeks, calves and neck "dry up" exactly as listed in सु. सू. १५; mid-arm circumference and grip strength are bedside measures.
**धमनीशैथिल्य** in मांस-क्षय is read in class as loss of vascular/muscle tone in wasting states.
**Neuromuscular disorders:** myasthenia gravis (fatigable weakness, ptosis), muscular dystrophies (absent dystrophin), hypokalaemic weakness, tetany from low ionised Ca²⁺ (nerve hyper-excitability).
**Exercise:** regular व्यायाम builds मांस and बल — modern resistance training causes fibre hypertrophy; endurance training increases mitochondria and capillaries.
**Rigor mortis** (forensic): starts in about 2–3 h after death, complete by about 12 h *(verify; varies with temperature)* — an ATP-depletion phenomenon.""",
    exam=dict(
        weight="Mechanism of skeletal muscle contraction (with sarcomere diagram) and the neuromuscular junction are the most repeated modern questions; मांस धातु comes as a short note, often with पेशी संख्या.",
        long=["Describe the structure of a sarcomere and the molecular mechanism of skeletal muscle contraction.",
              "Describe मांस धातु — formation, कर्म, उपधातु, मल, मांसवह स्रोतस्, वृद्धि-क्षय लक्षण — and correlate with muscle physiology."],
        short=["Neuromuscular junction", "Excitation–contraction coupling", "Isotonic and isometric contraction", "Smooth vs skeletal muscle", "पेशी संख्या", "मांसवह स्रोतस्", "मांससार पुरुष"],
        viva=["Which band does not change length during contraction?", "Which protein binds Ca²⁺ in skeletal muscle? In smooth muscle?", "What causes rigor mortis?", "मूल of मांसवह स्रोतस्?", "How many पेशी according to सुश्रुत? According to चरक?", "कर्म of मांस धातु?"],
    ),
    mistakes=[
        "Saying the A band shortens. The **A band stays constant**; the I band and H zone shorten as filaments slide.",
        "Saying ATP is needed only for the power stroke. ATP is needed to **detach** the myosin head and to **pump Ca²⁺ back** into the SR — that is why lack of ATP causes rigor.",
        "Giving ५०० पेशी as चरक's count. ५०० is सुश्रुत's (with २० extra in women); चरक counts ४००.",
    ],
    q=[
        ("Ca²⁺-binding regulatory protein in skeletal muscle", ["Troponin C", "Calmodulin", "Tropomyosin", "Myoglobin"], 0, "Smooth muscle uses calmodulin"),
        ("सुश्रुत के अनुसार पेशियों की संख्या", ["५००", "४००", "३००", "७००"], 0, "पञ्च पेशीशतानि भवन्ति — सु. शा. ५/३७"),
        ("चरक के अनुसार मांसवह स्रोतस् का मूल", ["स्नायु और त्वक्", "वृक्क और वपावहन", "मेद और जघन", "वृषण और शेफ"], 0, "मांसवहानां च स्रोतसां स्नायुर्मूलं त्वक् च — च. वि. ५/७"),
    ],
))
