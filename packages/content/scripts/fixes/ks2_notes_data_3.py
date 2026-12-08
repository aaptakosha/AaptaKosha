"""AyUG-KS Paper II notes 21-22: adipose tissue, reproductive physiology (AaptaKosha editorial, AI-drafted)."""
from ks2_notes_lib import shloka, box

NOTES = []

# ------------------------------------------------------------ 21 adipose tissue
NOTES.append(dict(
    n=21, slug="adipose-tissue-meda-dhatu",
    title="Adipose tissue — white and brown fat, fat metabolism, adipokines, obesity and मेद धातु",
    unit="Paper II · Unit 21 — Adipose tissue",
    glance="""
Adipose tissue is loose connective tissue specialised to store energy as triglyceride; white fat stores, brown fat burns energy to make heat (UCP-1, non-shivering thermogenesis).
Insulin drives fat storage (lipoprotein lipase, lipogenesis); fasting, exercise and stress hormones release it (hormone-sensitive lipase → free fatty acids + glycerol).
Fat is also an endocrine organ — leptin, adiponectin, resistin, cytokines, oestrogen — and excess visceral fat drives insulin resistance and metabolic syndrome.
In आयुर्वेद, मेद धातु (fat tissue) forms from मांस; its function is स्नेहन (unctuousness), and सुश्रुत adds स्वेद, दृढत्व and अस्थि-पुष्टि; मेदोवह स्रोतस् have वृक्क (kidneys) and वपावहन (omentum) as मूल.
चरक's अतिस्थूल (the obese) is one of the eight निन्दित (censured) persons, with eight defects including shortened life.""",
    objectives=[
        "Describe the structure, distribution and types of adipose tissue (white, brown, beige).",
        "Explain lipogenesis and lipolysis and their hormonal control.",
        "Describe adipose tissue as an endocrine organ — leptin, adiponectin and others — and the regulation of food intake.",
        "Define obesity (BMI, waist circumference with Asian-Indian cut-offs) and outline its metabolic consequences.",
        "Explain मेद धातु — formation, कर्म, मेदोवह स्रोतस्, अञ्जलि प्रमाण, वृद्धि-क्षय, स्थौल्य (च. सू. २१) — and correlate with adipose physiology.",
    ],
    terms=[
        ("मेद / मेदस्", "fat tissue", "सु. सू. १४/१०"),
        ("स्नेहन", "unctuousness, lubrication — कर्म of मेद", "धातुकर्म (textbook)"),
        ("वसा", "muscle fat (उपधातु of मांस); ३ अञ्जलि", "च. शा. ७/१५"),
        ("मेदोवह स्रोतस्", "channels of मेद; मूल वृक्क and वपावहन", "च. वि. ५/७"),
        ("वपावहन", "omentum (fat-bearing peritoneal fold)", "च. वि. ५/७"),
        ("स्थौल्य / अतिस्थूल", "obesity / the obese person", "च. सू. २१/४, ९"),
        ("मेदोधात्वग्नि", "the अग्नि that forms मेद from मांस", "च. चि. १५/१५ (concept)"),
        ("स्वेद", "sweat — मल of मेद", "च. चि. १५/१८"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Types and distribution
| | White adipose tissue (WAT) | Brown adipose tissue (BAT) |
|---|---|---|
| Cell | **unilocular** — one large fat droplet, nucleus pushed to the rim ("signet ring") | **multilocular** — many small droplets |
| Mitochondria | few | many, with **UCP-1 (thermogenin)** |
| Role | energy store, insulation, cushioning, endocrine | **non-shivering thermogenesis** — heat instead of ATP |
| Where | subcutaneous, visceral (omentum, mesentery, perirenal), bone marrow | prominent in **newborns** (interscapular, around neck and kidneys); small depots in adults |
| Control | insulin, catecholamines | **sympathetic (β₃) stimulation**, cold, thyroid hormone |

**Beige (brite) fat** — brown-like cells that appear within white depots on cold exposure or exercise.
Body fat is roughly 15–20% of body weight in lean young men and 25–30% in women *(verify — ranges vary with method)*. **Visceral (abdominal) fat** is metabolically more harmful than subcutaneous (gluteo-femoral) fat.

#### 4.2 Storage and release of fat
- **Storage (fed state):** dietary fat arrives as **chylomicrons**, liver fat as **VLDL**; **lipoprotein lipase** on capillary walls (activated by **insulin**) releases fatty acids that adipocytes re-esterify to triglyceride with glycerol-3-phosphate from glucose. Insulin also converts excess glucose into fat (**lipogenesis**).
- **Release (fasting, exercise, stress):** **hormone-sensitive lipase** (with adipose triglyceride lipase) splits triglyceride into **free fatty acids + glycerol**. Stimulated by **adrenaline/noradrenaline (cAMP), glucagon, cortisol, growth hormone, thyroid hormone**; **inhibited by insulin**.
- FFAs travel bound to **albumin** and are β-oxidised in muscle, heart and liver; in prolonged fasting or uncontrolled diabetes the liver turns them into **ketone bodies**.
- Fat yields about **9 kcal/g** (carbohydrate and protein ≈ 4 kcal/g) and is stored with little water — the most compact energy store.

#### 4.3 Adipose tissue as an endocrine organ
- **Leptin** — made in proportion to fat mass; acts on the **hypothalamus (arcuate nucleus)**: ↓ NPY/AgRP (hunger), ↑ POMC/α-MSH (satiety), ↑ energy expenditure. Obese people usually have **high leptin with leptin resistance**.
- **Adiponectin** — increases insulin sensitivity and fat oxidation; **low in obesity**.
- **Resistin, TNF-α, IL-6** — promote insulin resistance and low-grade inflammation.
- **Aromatase** converts androgens to oestrogen in fat — the main oestrogen source after menopause.
- **Regulation of appetite:** lateral hypothalamus (feeding centre) and ventromedial hypothalamus (satiety centre); **ghrelin** from the stomach rises before meals (hunger); PYY, GLP-1 and CCK signal satiety.

#### 4.4 Obesity
- **BMI** = weight (kg) ÷ height (m)². WHO: 18.5–24.9 normal, ≥ 25 overweight, ≥ 30 obese. **Asian-Indian consensus:** 18.0–22.9 normal, **23–24.9 overweight, ≥ 25 obese** *(verify against your textbook)*.
- **Waist circumference** (abdominal obesity, Indian cut-offs): **≥ 90 cm men, ≥ 80 cm women**; waist-to-hip ratio > 0.9 (men) / > 0.85 (women).
- **Consequences:** insulin resistance and type 2 diabetes, dyslipidaemia, hypertension, fatty liver, obstructive sleep apnoea, osteoarthritis, infertility (PCOS), some cancers — **metabolic syndrome**.
- **Causes:** positive energy balance (excess intake, low activity), genetics, sleep loss, drugs, endocrine disease (hypothyroidism, Cushing's).

### Part B — आयुर्वेदीय correlation: मेद धातु

#### 4.5 Formation, function, channels, quantity
- Formed from मांस by मेदोधात्वग्नि (सु. सू. १४/१०; च. चि. १५/१६). **उपधातु:** स्नायु; **मल:** स्वेद (मेदसः स्नायुसम्भवः … मलः स्वेदस्तु मेदसः — च. चि. १५/१७–१८).

{shloka("सु. सू. १५ (धातुकर्म-प्रकरण)", "su15", ["मेदः स्नेहस्वेदौ दृढत्वं पुष्टिमस्थ्नां च"], "मेद स्नेह [चिकनाई] और स्वेद, दृढ़ता तथा अस्थियों की पुष्टि करता है।", part=True)}

{shloka("च. वि. ५/७", "vi5", ["मेदोवहानां स्रोतसां वृक्कौ मूलं वपावहनं च"], "मेदोवह स्रोतसों का मूल दोनों वृक्क और वपावहन हैं।", part=True)}

{box("key", "==वृक्क + वपावहन== as मूल of मेदोवह is a striking match: **perirenal fat** and the **omentum** are classic visceral fat depots, and visceral fat is the metabolically active fat of modern physiology. Also remember स्वेदवह स्रोतस् has मेद as its मूल (च. वि. ५/८) — मेद and स्वेद are linked (obese people sweat more).")}

- **Quantity:** मेदसः द्वौ — **२ अञ्जलि**; वसा **३ अञ्जलि** (च. शा. ७/१५).

{shloka("च. शा. ७/१५", "csha7", ["चत्वारो मूत्रस्य, त्रयो वसायाः, द्वौ मेदसः, एको मज्जायाः, मस्तिष्कस्यार्धाञ्जलिः"], "मूत्र के चार [अञ्जलि], वसा के तीन, मेद के दो, मज्जा का एक और मस्तिष्क का आधा अञ्जलि [प्रमाण है]।", part=True)}

#### 4.6 स्थौल्य — चरक's अतिस्थूल

{shloka("च. सू. २१/३", "ca21", ["इह खलु शरीरमधिकृत्याष्टौ पुरुषा निन्दिता भवन्ति; तद्यथा- अतिदीर्घश्च, अतिह्रस्वश्च, अतिलोमा च, अलोमा च, अतिकृष्णश्च, अतिगौरश्च, अतिस्थूलश्च, अतिकृशश्चेति"], "शरीर के विषय में आठ पुरुष निन्दित हैं — अति लम्बा, अति नाटा, अति रोमयुक्त, रोमरहित, अति काला, अति गोरा, अति स्थूल और अति कृश।")}

{shloka("च. सू. २१/४", "ca21", ["अतिस्थूलस्य तावदायुषो ह्रासो जवोपरोधः कृच्छ्रव्यवायता दौर्बल्यं दौर्गन्ध्यं स्वेदाबाधः क्षुदतिमात्रं पिपासातियोगश्चेति भवन्त्यष्टौ दोषाः"], "अति स्थूल व्यक्ति के आठ दोष होते हैं — आयु का ह्रास, गति [फुर्ती] में रुकावट, मैथुन में कठिनाई, दुर्बलता, दुर्गन्ध, स्वेद की पीड़ा, अत्यधिक भूख और अत्यधिक प्यास।", part=True)}

{shloka("च. सू. २१/४", "ca21", ["तस्य ह्यतिमात्रमेदस्विनो मेद एवोपचीयते न तथेतरे धातवः, तस्मादस्यायुषो ह्रासः"], "अत्यधिक मेद वाले उस व्यक्ति में केवल मेद ही बढ़ता है, अन्य धातु उस तरह नहीं बढ़ते; इसलिए उसकी आयु घटती है।", part=True)}

{shloka("च. सू. २१/९", "ca21", ["मेदोमांसातिवृद्धत्वाच्चलस्फिगुदरस्तनः", "अयथोपचयोत्साहो नरोऽतिस्थूल उच्यते"], "मेद और मांस की अति वृद्धि के कारण जिसके नितम्ब, उदर और स्तन हिलते हों, और जिसका उपचय [शरीर-वृद्धि] उत्साह [कार्य-क्षमता] के अनुरूप न हो, वह 'अतिस्थूल' कहलाता है।")}

{shloka("च. सू. २१/५–६", "ca21", ["मेदसाऽऽवृतमार्गत्वाद्वायुः कोष्ठे विशेषतः", "चरन् सन्धुक्षयत्यग्निमाहारं शोषयत्यपि", "तस्मात् स शीघ्रं जरयत्याहारं चातिकाङ्क्षति"], "मेद से मार्ग ढक जाने के कारण वायु विशेष रूप से कोष्ठ में घूमती हुई अग्नि को प्रदीप्त करती है और आहार को सुखा देती है; इसलिए वह [स्थूल] आहार को शीघ्र पचा लेता है और अधिक भोजन चाहता है।", part=True)}

**Causes (च. सू. २१/४):** अति-सम्पूरण (over-eating), गुरु-मधुर-शीत-स्निग्ध food, अव्यायाम (no exercise), अव्यवाय, दिवास्वप्न (day sleep), हर्षनित्यत्व (constant ease), अचिन्तन (no mental effort) and **बीजस्वभाव (heredity)**.

#### 4.7 मेद क्षय

{shloka("सु. सू. १५ (क्षय-प्रकरण)", "su15", ["मेदःक्षये प्लीहाभिवृद्धिः सन्धिशून्यता रौक्ष्यं मेदुरमांसप्रार्थना च"], "मेद-क्षय में प्लीहा-वृद्धि, सन्धियों में शून्यता [खालीपन], रूक्षता और मेदयुक्त मांस की इच्छा होती है।", part=True)}

{box("mem", "**अतिस्थूल के ८ दोष** — आयु-ह्रास, जव-उपरोध, कृच्छ्र-व्यवाय, दौर्बल्य, दौर्गन्ध्य, स्वेदाबाध, क्षुत्-अतिमात्र, पिपासा-अतियोग. Mnemonic: **आ-ज-कृ-दौ-दौ-स्वे-क्षु-पि**. Note दौर्बल्य *despite* bulk: only मेद grows, other धातु are starved (मार्गावरोध).")}""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ```
>   FED: insulin ↑ → lipoprotein lipase → FFA into adipocyte → triglyceride (WAT)
>   FAST/STRESS: adrenaline, glucagon, cortisol, GH → hormone-sensitive lipase → FFA + glycerol
>   ENDOCRINE: leptin (satiety, high in obesity) · adiponectin (insulin-sensitising, low in obesity)
>
>   मांस ──मेदोधात्वग्नि──▶ मेद (स्नेहन, स्वेद, दृढत्व, अस्थि-पुष्टि) ──▶ अस्थि
>   मूल: वृक्क + वपावहन (≈ perirenal fat + omentum) · मल: स्वेद · प्रमाण: मेद २, वसा ३ अञ्जलि
>   स्थौल्य: मेद ↑, मार्गावरोध → कोष्ठगत वायु 🔵 + तीक्ष्ण अग्नि 🔴 → hunger ↑ → more मेद (vicious cycle)
> ```""",
    clinical="""
**चरक's स्थौल्य vicious cycle ↔ modern obesity physiology:** मेद blocks the channels, वायु in the कोष्ठ fans the अग्नि, so hunger and thirst rise (क्षुदतिमात्रं पिपासातियोग) — compare hyperinsulinaemia, leptin resistance and the polyphagia/polydipsia of the diabetic obese.
**आयु-ह्रास:** obesity shortens life through cardiovascular disease, diabetes and cancer; **कृच्छ्र-व्यवाय** ↔ erectile dysfunction and infertility (low testosterone, PCOS); **स्वेदाबाध, दौर्गन्ध्य** ↔ heat intolerance and intertrigo.
**बीजस्वभाव** ↔ genetic predisposition (FTO and other genes, family history).
**Asian-Indian phenotype:** more visceral fat at a lower BMI ("thin-fat Indian"), hence lower BMI and waist cut-offs — echoing वृक्क-वपावहन as the root of मेद.
**Management parallels:** गुरु-अतर्पण diet and व्यायाम (च. सू. २१/२०) ↔ calorie deficit with satiating, high-fibre food and regular exercise; dangerous rapid weight loss is also warned against.""",
    exam=dict(
        weight="Brown vs white fat, leptin and regulation of food intake, and obesity are the usual modern questions; मेद धातु with स्थौल्य (च. सू. २१) is a near-certain classical question.",
        long=["Describe the types of adipose tissue. Explain lipogenesis, lipolysis and the endocrine role of adipose tissue.",
              "Describe मेद धातु. Write the causes, symptoms (अष्ट दोष) and pathogenesis of अतिस्थौल्य according to चरक and correlate with obesity."],
        short=["Brown adipose tissue", "Leptin", "Regulation of food intake", "BMI and its Indian cut-offs", "मेदोवह स्रोतस्", "अष्टौ निन्दित पुरुष", "मेद क्षय लक्षण"],
        viva=["What is UCP-1?", "Which hormone inhibits hormone-sensitive lipase?", "Is leptin high or low in obesity?", "मूल of मेदोवह स्रोतस्?", "मल of मेद धातु?", "Name the eight defects of the अतिस्थूल."],
    ),
    mistakes=[
        "Saying brown fat stores energy. Brown fat **burns** fatty acids to produce **heat** (UCP-1 uncouples oxidative phosphorylation); white fat stores.",
        "Writing that obese people lack leptin. Most obese people have **high leptin** but **leptin resistance**; congenital leptin deficiency is rare.",
        "Confusing मेद and वसा. वसा is the उपधातु of मांस (muscle fat, ३ अञ्जलि); मेद is the धातु (२ अञ्जलि).",
    ],
    q=[
        ("Main site of brown adipose tissue in the newborn", ["Interscapular region", "Gluteal region", "Bone marrow", "Breast"], 0, "Non-shivering thermogenesis via UCP-1"),
        ("चरक के अनुसार मेदोवह स्रोतस् का मूल", ["वृक्क और वपावहन", "स्नायु और त्वक्", "हृदय और दश धमनी", "मेद और लोमकूप"], 0, "मेदोवहानां स्रोतसां वृक्कौ मूलं वपावहनं च — च. वि. ५/७"),
        ("अतिस्थूल का दोष नहीं है", ["अल्प क्षुधा", "आयु-ह्रास", "स्वेदाबाध", "कृच्छ्र-व्यवायता"], 0, "क्षुदतिमात्रं — अति क्षुधा होती है — च. सू. २१/४"),
    ],
))

# ------------------------------------------------------------ 22 reproductive physiology
NOTES.append(dict(
    n=22, slug="reproductive-physiology-shukra-artava",
    title="Physiology of the male and female reproductive systems — शुक्र and आर्तव",
    unit="Paper II · Unit 22 — Physiology of male and female reproductive system",
    glance="""
In the male, the testis makes sperm in the seminiferous tubules (Sertoli cells, FSH) and testosterone in the Leydig cells (LH); spermatogenesis takes about 74 days and needs a scrotal temperature about 2 °C below core.
In the female, the hypothalamic-pituitary-ovarian axis runs a ~28-day cycle: follicular phase (FSH, rising oestrogen) → LH surge and ovulation (~day 14) → luteal phase (progesterone, fixed ~14 days) → menstruation if no pregnancy.
The endometrium follows: menstrual → proliferative (oestrogen) → secretory (progesterone).
In आयुर्वेद, शुक्र (reproductive essence) is the last धातु, the one 'placed for conception'; its कर्म are धैर्य, च्यवन, प्रीति, देहबल, हर्ष and बीजार्थ. आर्तव (menstrual blood/female reproductive factor) arises from रस, starts after 12 years and ceases at about 50.
सुश्रुत: ऋतु (fertile period) is twelve nights; आर्तव collected over a month is carried by two धमनी to the योनि.""",
    objectives=[
        "Describe spermatogenesis, the functions of Sertoli and Leydig cells, the hypothalamo-pituitary-testicular axis and the actions of testosterone.",
        "State the composition and normal values of semen and the physiology of erection, emission and ejaculation.",
        "Describe the ovarian and uterine (menstrual) cycles with their hormonal control, ovulation and its markers.",
        "Outline fertilisation, the hormones of pregnancy, lactation, puberty and menopause.",
        "Explain शुक्र and आर्तव — formation, कर्म, शुद्ध लक्षण, स्रोतस्, ऋतुकाल, वृद्धि-क्षय — with references, and correlate them with reproductive physiology.",
    ],
    terms=[
        ("शुक्र", "male reproductive essence / semen", "च. शा. २/४"),
        ("आर्तव / रज", "menstrual blood; female reproductive factor (ovum in some readings)", "सु. सू. १४/६"),
        ("ऋतुकाल", "the fertile period after menstruation", "सु. शा. ३/६"),
        ("शुक्रवह स्रोतस्", "channels of शुक्र; मूल वृषण and शेफ (चरक), स्तन and वृषण (सुश्रुत)", "च. वि. ५/७; सु. शा. ९/१२"),
        ("आर्तववह स्रोतस्", "channels of आर्तव; मूल गर्भाशय and आर्तववाहिनी धमनी", "सु. शा. ९/१२"),
        ("बीज", "seed — शुक्र (पुरुष) and आर्तव/शोणित (स्त्री)", "सु. सू. १५"),
        ("रजोनिवृत्ति", "cessation of menstruation (menopause)", "सु. सू. १४/६ (concept)"),
        ("स्तन्य", "breast milk — उपधातु of रस", "च. चि. १५/१७"),
    ],
    core=f"""
### Part A — Modern physiology (NCISM unit content)

#### 4.1 Male: testis and spermatogenesis
- **Seminiferous tubules** (≈ 80% of testis) — germ cells + **Sertoli cells** (blood–testis barrier, nourish sperm, secrete **androgen-binding protein** and **inhibin**, respond to **FSH**). **Leydig (interstitial) cells** make **testosterone** under **LH**.
- **Spermatogenesis:** spermatogonia → primary spermatocyte (meiosis I) → secondary spermatocyte (meiosis II) → spermatids → **spermiogenesis** → spermatozoa; about **74 days**, starting at puberty and continuing lifelong. Sperm mature and gain motility in the **epididymis**; capacitation occurs in the female tract.
- **Temperature:** scrotal testes are about 2 °C below core temperature (pampiniform plexus, cremaster, dartos); cryptorchidism and heat impair spermatogenesis.
- **Axis:** GnRH (pulsatile) → FSH + LH; testosterone feeds back on hypothalamus and pituitary (LH), inhibin on FSH.
- **Testosterone actions:** male differentiation in the foetus; puberty — growth of genitalia, voice, hair, muscle (anabolic), bone growth and epiphyseal closure (via oestrogen), libido, spermatogenesis (with FSH), erythropoiesis. Converted to **DHT** (5α-reductase — prostate, external genitalia, hair) and to oestrogen (aromatase).

#### 4.2 Semen and the sexual act
- **Semen** ≈ 2–5 mL per ejaculate; **seminal vesicles ≈ 60%** (fructose, prostaglandins, fibrinogen), **prostate ≈ 20–30%** (citrate, acid phosphatase, PSA, zinc — makes semen slightly alkaline), testes/epididymis small fraction; pH ≈ 7.2–8.
- **WHO lower reference limits** (5th ed., 2010): volume 1.5 mL, concentration **15 million/mL**, total count 39 million, total motility 40%, progressive motility 32%, normal forms 4% — the 6th edition (2021) revised several slightly *(verify which edition your syllabus uses)*.
- **Erection** — parasympathetic (pelvic splanchnic S2–S4) → **nitric oxide** → cGMP → vasodilation (sildenafil blocks PDE-5). **Emission** — sympathetic (L1–L2). **Ejaculation** — spinal reflex with rhythmic contraction of bulbospongiosus (pudendal nerve).

#### 4.3 Female: the ovarian cycle
- **Oogenesis:** oogonia multiply only before birth; ≈ 1–2 million primary oocytes (arrested in prophase I) at birth, ≈ 3–4 lakh at puberty, and only ≈ 400–500 ever ovulate; meiosis II completes only after fertilisation.
- **Follicular phase** (days 1–14, variable): **FSH** recruits follicles; granulosa cells make **oestrogen** (two-cell theory: theca makes androgen under LH, granulosa aromatises under FSH); one **dominant (Graafian) follicle** survives.
- **Ovulation:** rising oestrogen switches to **positive feedback** → **LH surge** → ovulation about 10–12 h after the LH peak (≈ 34–36 h after the surge begins), around **day 14** of a 28-day cycle.
- **Luteal phase** (fairly constant ≈ 14 days): the corpus luteum secretes **progesterone** (+ oestrogen, inhibin); without hCG it regresses → hormone fall → menstruation.
- **Markers of ovulation:** basal body temperature rise of ≈ 0.3–0.5 °C (progesterone), clear stretchy cervical mucus (spinnbarkeit, ferning — oestrogen), mid-cycle pain (mittelschmerz), urinary LH kits, mid-luteal serum progesterone, follicular ultrasound.

#### 4.4 The uterine (menstrual) cycle
| Phase | Days (28-day cycle) | Hormone | Endometrium |
|---|---|---|---|
| Menstrual | 1–5 | fall of progesterone and oestrogen | functional layer shed (spiral artery constriction, prostaglandins) |
| Proliferative | 6–14 | **oestrogen** | regrows from the basal layer; glands straight |
| Secretory | 15–28 | **progesterone** | glands coiled, glycogen-rich, oedematous stroma — ready for implantation |

Normal cycle **21–35 days**, flow **2–7 days**, loss ≈ 30–40 mL (> 80 mL = menorrhagia). **Menarche** ≈ 12–13 years; **menopause** ≈ 45–55 years *(Indian average reported a little earlier — verify)*, with falling oestrogen and **high FSH/LH**.

#### 4.5 Fertilisation, pregnancy, lactation (brief)
- Fertilisation in the **ampulla** of the fallopian tube, usually within 12–24 h of ovulation (ovum viability); sperm survive up to about 3–5 days in good mucus — hence a "fertile window" of about six days ending on ovulation day.
- Implantation ≈ day 6–7 after fertilisation; **hCG** (detectable from about 8–10 days after ovulation) rescues the corpus luteum until the placenta takes over progesterone production (≈ 8–10 weeks). Placenta also makes oestriol, hPL (hCS), relaxin.
- **Lactation:** prolactin makes milk (inhibited during pregnancy by high oestrogen/progesterone); **oxytocin** ejects it (suckling reflex — milk let-down); suckling suppresses GnRH → lactational amenorrhoea.

### Part B — आयुर्वेदीय correlation: शुक्र and आर्तव

#### 4.6 शुक्र

{shloka("च. शा. २/४", "csha2", ["शुक्रं तदस्य प्रवदन्ति धीरा यद्धीयते गर्भसमुद्भवाय", "वाय्वग्निभूम्यब्गुणपादवत्तत् षड्भ्यो रसेभ्यः प्रभवश्च तस्य"], "धीर [ज्ञानी] उसे शुक्र कहते हैं जो गर्भ की उत्पत्ति के लिए [योनि में] स्थापित किया जाता है; उसमें वायु, अग्नि, पृथ्वी और जल के गुण चौथाई-चौथाई होते हैं, और उसकी उत्पत्ति छहों रसों से होती है।")}

{shloka("सु. सू. १५ (धातुकर्म-प्रकरण)", "su15", ["शुक्रं धैर्यं च्यवनं प्रीतिं देहबलं हर्षं बीजार्थं च"], "शुक्र धैर्य, च्यवन [स्खलन], प्रीति, देह-बल, हर्ष और बीज [सन्तानोत्पत्ति] का कार्य करता है।", part=True)}

{shloka("सु. शा. २/११–१२", "susha2", ["स्फटिकाभं द्रवं स्निग्धं मधुरं मधुगन्धि च", "शुक्रमिच्छन्ति केचित्तु तैलक्षौद्रनिभं तथा"], "स्फटिक के समान [स्वच्छ], द्रव, स्निग्ध, मधुर और मधु की गन्ध वाला शुक्र [शुद्ध माना जाता है]; कुछ आचार्य तेल और मधु के समान [वर्ण वाले] शुक्र को भी [शुद्ध] मानते हैं।")}

{shloka("च. वि. ५/७", "vi5", ["शुक्रवहानां स्रोतसां वृषणौ मूलं शेफश्च"], "शुक्रवह स्रोतसों का मूल दोनों वृषण और शेफ [शिश्न] हैं।", part=True)}

- सुश्रुत gives the मूल of शुक्रवह as **स्तनौ वृषणौ च** (breasts and testes — सु. शा. ९/१२); injury causes क्लीबता, delayed ejaculation and blood in semen.
- **Quantity:** शुक्र = ½ अञ्जलि (मस्तिष्कस्यार्धाञ्जलिः, शुक्रस्य तावदेव प्रमाणम् — च. शा. ७/१५).
- **शुक्रसार** (च. वि. ८/१०९): gentle, bright-eyed, with even, close-set white teeth, clear unctuous complexion and voice, large buttocks; strong, loved by women, blessed with health, wealth and offspring.

{shloka("सु. सू. १५ (क्षय-प्रकरण)", "su15", ["शुक्रक्षये मेढ्रवृषणवेदनाऽशक्तिर्मैथुने चिराद्वा प्रसेकः प्रसेके चाल्परक्तशुक्रदर्शनम्"], "शुक्र-क्षय में शिश्न और वृषण में पीड़ा, मैथुन में अशक्ति, देर से स्खलन, और स्खलन होने पर अल्प तथा रक्त-मिश्रित शुक्र दिखना होता है।", part=True)}

#### 4.7 आर्तव

{shloka("सु. सू. १४/६", "su14", ["रसादेव स्त्रिया रक्तं रजःसंज्ञं प्रवर्तते", "तद्वर्षाद्द्वादशादूर्ध्वं याति पञ्चाशतः क्षयम्"], "स्त्री में रस से ही 'रज' नाम का रक्त प्रवृत्त होता है; यह बारह वर्ष के बाद आरम्भ होकर पचास वर्ष में क्षय को प्राप्त होता है।")}

{shloka("सु. शा. ३/१०", "susha3", ["मासेनोपचितं काले धमनीभ्यां तदार्तवम्", "ईषत्कृष्णं विवर्णं च वायुर्योनिमुखं नयेत्"], "एक मास में संचित हुए उस आर्तव को, जो कुछ काला और विवर्ण होता है, समय आने पर वायु दो धमनियों द्वारा योनि-मुख तक ले जाती है।")}

{shloka("सु. शा. ३/६", "susha3", ["ऋतुस्तु द्वादशरात्रं भवति दृष्टार्तवः अदृष्टार्तवोऽप्यस्तीत्येके भाषन्ते"], "आर्तव दिखने के बाद ऋतु [गर्भधारण योग्य काल] बारह रात्रि का होता है; कुछ आचार्य कहते हैं कि बिना आर्तव दिखे भी ऋतु होता है।")}

{shloka("सु. शा. २/१७", "susha2", ["शशासृक्प्रतिमं यत्तु यद्वा लाक्षारसोपमम्", "तदार्तवं प्रशंसन्ति यद्वासो न विरञ्जयेत्"], "जो खरगोश के रक्त के समान अथवा लाक्षा-रस के समान हो, और जो वस्त्र पर दाग न छोड़े — उस आर्तव को प्रशस्त [शुद्ध] कहते हैं।")}

{shloka("सु. शा. ९/१२", "susha9", ["तयोर्मूलं गर्भाशय आर्तववाहिन्यश्च धमन्यः तत्र विद्धाया वन्ध्यात्वं मैथुनासहिष्णुत्वमार्तवनाशश्च"], "उन [दो आर्तववह स्रोतसों] का मूल गर्भाशय और आर्तववाहिनी धमनियाँ हैं; वहाँ वेधन [चोट] होने पर वन्ध्यत्व, मैथुन-असहिष्णुता और आर्तव-नाश होता है।", part=True)}

- सुश्रुत: आर्तवं शोणितं त्वाग्नेयम् — आर्तव is आग्नेय (fiery), शुक्र सौम्य; the embryo is अग्नीषोमीय (सु. सू. १४/७).
- आर्तव as an उपधातु of रस is also covered in the Unit 11 (उपधातु) note.
- **आर्तव क्षय** (सु. सू. १५): यथोचितकालादर्शनम् (not appearing at the proper time), अल्पता (scanty), योनिवेदना. **वृद्धि:** अङ्गमर्द, अतिप्रवृत्ति, दौर्गन्ध्य.

{box("key", "Two readings of आर्तव in textbooks: (1) ==बहिःपुष्प== — the visible menstrual blood (सु. सू. १४/६, सु. शा. ३/१०); (2) ==अन्तःपुष्प== — the female reproductive factor that unites with शुक्र (often correlated with the ovum and ovarian hormones). ऋतुकाल of १२ रात्रि after menstruation ≈ the follicular-to-ovulatory window; अदृष्टार्तव ऋतु = ovulation without visible bleeding.")}""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ```
>  MALE:  GnRH → FSH → Sertoli (sperm, inhibin ⟂FSH)      LH → Leydig → testosterone ⟂LH
>  FEMALE (28 d): day 1–5 menses │ 6–14 FSH, oestrogen ↑ (proliferative) │ ~14 LH surge → ovulation
>                 │ 15–28 corpus luteum → progesterone (secretory) │ no hCG → fall → menses
>
>  शुक्र: अन्तिम धातु · ½ अञ्जलि · सौम्य · कर्म: धैर्य, च्यवन, प्रीति, देहबल, हर्ष, बीज · मूल: वृषण, शेफ (च.)
>  आर्तव: रस से · आग्नेय · १२ वर्ष → ५० वर्ष · ऋतु १२ रात्रि · मूल: गर्भाशय, आर्तववाहिनी धमनी (सु.)
> ```""",
    clinical="""
**आर्तव timeline ↔ reproductive span:** onset after 12 years and cessation around 50 (सु. सू. १४/६) matches menarche ≈ 12–13 and menopause ≈ 45–55 years.
**आर्तव क्षय ↔ oligomenorrhoea/amenorrhoea** (PCOS, thyroid disease, hyperprolactinaemia, low weight); **आर्तव वृद्धि ↔ menorrhagia** (fibroids, dysfunctional bleeding); शुद्ध आर्तव (does not stain cloth, लाक्षा-coloured, no foul smell) ≈ normal, non-clotted, non-offensive flow.
**शुक्र क्षय ↔ hypogonadism / oligospermia / sexual dysfunction**; semen analysis and hormone profile (FSH, LH, testosterone, prolactin) are the work-up.
**शुक्रवह मूल स्तन (सुश्रुत)** — the breast–gonad link is reflected in gynaecomastia with testicular failure and in the shared hormonal (oestrogen-prolactin) control; a teaching correlation only.
**ऋतुकाल counselling:** the fertile window lies in the days before and on ovulation — consistent with conception advice within the ऋतुकाल.""",
    exam=dict(
        weight="Menstrual cycle with hormonal control is the commonest female long answer; spermatogenesis and functions of testosterone the commonest male one. शुक्र (कर्म, शुद्ध लक्षण) and आर्तव (onset, ऋतुकाल, शुद्ध लक्षण) are routine short notes.",
        long=["Describe the ovarian and uterine cycles with their hormonal regulation. Add a note on आर्तव and ऋतुकाल.",
              "Describe spermatogenesis and the functions of testosterone. Describe शुक्र धातु with its कर्म and शुद्ध लक्षण."],
        short=["Sertoli cells", "Tests of ovulation", "Composition of semen", "Hormones of pregnancy", "शुद्ध शुक्र लक्षण", "शुद्ध आर्तव लक्षण", "शुक्रवह and आर्तववह स्रोतस्"],
        viva=["Duration of spermatogenesis?", "Which hormone triggers ovulation?", "Which hormone dominates the secretory phase?", "At what age does आर्तव begin and end according to सुश्रुत?", "Duration of ऋतुकाल?", "मूल of शुक्रवह स्रोतस् according to चरक and सुश्रुत?"],
    ),
    mistakes=[
        "Writing that the luteal phase varies most between women. It is the **follicular** phase that varies; the luteal phase is fairly constant at about 14 days.",
        "Saying आर्तव is सौम्य. सुश्रुत: आर्तवं शोणितं त्वाग्नेयम् — आर्तव is **आग्नेय**; शुक्र is सौम्य; together the embryo is अग्नीषोमीय.",
        "Quoting only one मूल for शुक्रवह. चरक: वृषण + शेफ; सुश्रुत: स्तन + वृषण — write both with the author.",
    ],
    q=[
        ("Hormone surge that triggers ovulation", ["LH", "FSH", "Progesterone", "Prolactin"], 0, "LH surge from oestrogen positive feedback"),
        ("सुश्रुत के अनुसार ऋतुकाल की अवधि", ["१२ रात्रि", "७ रात्रि", "३ रात्रि", "१६ रात्रि"], 0, "ऋतुस्तु द्वादशरात्रं भवति — सु. शा. ३/६"),
        ("सुश्रुत के अनुसार रज [आर्तव] का क्षय किस आयु में", ["५० वर्ष", "४० वर्ष", "६० वर्ष", "७० वर्ष"], 0, "तद्वर्षाद्द्वादशादूर्ध्वं याति पञ्चाशतः क्षयम् — सु. सू. १४/६"),
    ],
))
