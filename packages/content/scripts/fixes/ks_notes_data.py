"""Kriya Sharir (AyUG-KS) Year 1 notes 10-16 — data for 2026-12-ks-sanskrit-y1-notes.py.
AaptaKosha editorial, AI-drafted (Dec 2026); every shloka line is checked against a saved witness."""
from ks_sn_notes_lib import shloka, box

KS = []

# ------------------------------------------------------------------ 10 Basic principles
KS.append(dict(
    n=10, slug="ayurveda-mool-siddhanta", unit="y1-ks-2", seed=1,
    title="Kriya Sharir, Chapter 10: आयुर्वेद के मूल सिद्धान्त (Basic principles of Ayurveda)",
    unit_label="Paper I · Unit 2 — Basic principles of Ayurveda",
    glance="""
Kriya Sharir reads the body through a few root principles of Ayurveda, and every later chapter (दोष, धातु, मल, अग्नि, मन) leans on them.
पञ्चमहाभूत (five great elements) build every substance, so the body and its food are made of the same five, and सर्वं द्रव्यं पाञ्चभौतिकम्.
लोक-पुरुष साम्य (universe–person likeness) says whatever exists in the outer world has a counterpart in the person: पृथिवी is the body's मूर्ति, वायु is its प्राण.
सामान्य-विशेष (sameness and difference) explains how a tissue grows or shrinks: like increases like, unlike decreases it.
The goal of the whole science is धातुसाम्य (equilibrium of the body's components), and life itself is the union of शरीर, इन्द्रिय, सत्त्व and आत्मा (त्रिदण्ड).""",
    objectives=[
        "Define आयुर्वेद and आयु with their shlokas (च. सू. १/४१–४२).",
        "Explain पञ्चमहाभूत सिद्धान्त and its use in physiology (दोष, धातु, इन्द्रिय all पाञ्चभौतिक).",
        "Describe लोक-पुरुष साम्य सिद्धान्त with examples from च. शा. ४ and ५.",
        "Explain सामान्य-विशेष सिद्धान्त and apply it to धातु वृद्धि-क्षय.",
        "State त्रिदण्ड, त्रिसूत्र and the aim धातुसाम्य, and link them to the त्रिदोष and त्रिगुण frameworks.",
    ],
    terms=[
        ("सिद्धान्त", "established principle", "throughout the subject"),
        ("पञ्चमहाभूत", "five great elements — आकाश, वायु, अग्नि (तेज), जल, पृथ्वी", "च. सू. २६/१०"),
        ("लोक-पुरुष साम्य", "likeness of the universe and the person", "च. शा. ४/१३, ५/३–५"),
        ("सामान्य", "sameness, the cause of increase", "च. सू. १/४४–४५"),
        ("विशेष", "difference, the cause of decrease", "च. सू. १/४४–४५"),
        ("धातुसाम्य", "equilibrium of दोष-धातु-मल; health", "च. सू. १/५३"),
        ("त्रिदण्ड", "the tripod of सत्त्व (mind), आत्मा and शरीर", "च. सू. १/४६"),
        ("त्रिसूत्र", "three pillars: हेतु, लिङ्ग, औषध", "च. सू. १/२४"),
        ("आयु", "life: union of body, senses, mind and self", "च. सू. १/४२"),
    ],
    core="\n\n".join([
        """### 4.1 What Ayurveda studies
आयुर्वेद (science of life) is defined by what it describes: wholesome and unwholesome life, happy and unhappy life, what helps and harms it, and its measure. Kriya Sharir takes the "measure of life" part: how the living body keeps working.""",
        shloka("cs1", "च. सू. १/४१", ["हिताहितं सुखं दुःखमायुस्तस्य हिताहितम्", "मानं च तच्च यत्रोक्तमायुर्वेदः स उच्यते"],
               "हित आयु, अहित आयु, सुख आयु और दुःख आयु, उस [आयु] के लिए हित और अहित [द्रव्य-गुण-कर्म], तथा आयु का मान (प्रमाण) — ये सब जिसमें कहे गए हैं, वह आयुर्वेद कहलाता है।"),
        shloka("cs1", "च. सू. १/४२", ["शरीरेन्द्रियसत्त्वात्मसंयोगो धारि जीवितम्", "नित्यगश्चानुबन्धश्च पर्यायैरायुरुच्यते"],
               "शरीर, इन्द्रिय, सत्त्व (मन) और आत्मा का संयोग आयु है; धारि, जीवित, नित्यग और अनुबन्ध — ये इसके पर्याय हैं।"),
        box("key", "आयु = शरीर + इन्द्रिय + सत्त्व + आत्मा का संयोग. Physiology in Ayurveda therefore covers all four, not only the body: that is why इन्द्रिय, मन, आत्मा and निद्रा are units of this subject."),
        """### 4.2 पञ्चमहाभूत सिद्धान्त (five-element principle)
Every material substance — food, drug and body tissue — is made of the five महाभूत in different proportions. This is why food can become tissue at all: like builds like.""",
        shloka("cs26", "च. सू. २६/१०", ["सर्वं द्रव्यं पाञ्चभौतिकमस्मिन्नर्थे; तच्चेतनावदचेतनं च,"],
               "इस [चिकित्सा के] प्रसंग में सब द्रव्य पाञ्चभौतिक हैं; वह चेतन भी है और अचेतन भी।", part=True),
        """| महाभूत | Key गुण | Physiological expression (editorial summary) |
|---|---|---|
| आकाश | शब्द, सूक्ष्म, विशद | spaces, channels (स्रोतस्), hollows; hearing |
| वायु | स्पर्श, चल, रूक्ष, लघु | all movement, respiration, impulse; touch |
| अग्नि (तेज) | रूप, उष्ण, तीक्ष्ण | digestion, metabolism, heat, colour, vision |
| जल | रस, स्निग्ध, शीत, द्रव | fluids, cohesion, lubrication; taste |
| पृथ्वी | गन्ध, गुरु, स्थिर, कठिन | solid structure, bulk, stability; smell |

त्रिदोष are the functional groupings of these elements: वात (वायु + आकाश), पित्त (अग्नि, with जल), कफ (जल + पृथ्वी). The five ज्ञानेन्द्रिय are also पाञ्चभौतिक, each dominated by one भूत (see Chapter 13).""",
        """### 4.3 लोक-पुरुष साम्य सिद्धान्त (universe–person likeness)
चरक states that the person is a miniature of the universe: as many distinct embodied things as are in the world, so many are in the person. It is the reason outer factors (season, food, place) act on inner ones.""",
        shloka("csha4", "च. शा. ४/१३", ["एवमयं लोकसम्मितः पुरुषः।", "यावन्तो हि लोके मूर्तिमन्तो भावविशेषास्तावन्तः पुरुषे, यावन्तः पुरुषे तावन्तो लोके इति;"],
               "इस प्रकार यह पुरुष लोक के समान है। लोक में जितने मूर्त भाव-विशेष हैं, उतने पुरुष में हैं, और जितने पुरुष में हैं उतने लोक में।", part=True),
        shloka("csha5", "च. शा. ५/५", ["तस्य पुरुषस्य पृथिवी मूर्तिः, आपः क्लेदः, तेजोऽभिसन्तापः, वायुः प्राणः, वियत् सुषिराणि, ब्रह्म अन्तरात्मा।"],
               "उस पुरुष में पृथ्वी [शरीर की] मूर्ति (ठोस आकार) है, जल क्लेद (नमी) है, तेज अभिसन्ताप (ऊष्मा) है, वायु प्राण है, आकाश सुषिर (छिद्र/खाली स्थान) हैं और ब्रह्म अन्तरात्मा है।", part=True),
        """**Applications in physiology:** the सूर्य-चन्द्र-वायु of the world (heat, cooling, movement) mirror पित्त, कफ and वात of the body; ऋतु change alters दोष; day-night rhythms are reflected in दोष-काल (Chapter 3 tables).""",
        """### 4.4 सामान्य-विशेष सिद्धान्त (principle of sameness and difference)""",
        shloka("cs1", "च. सू. १/४४–४५", ["सर्वदा सर्वभावानां सामान्यं वृद्धिकारणम्", "ह्रासहेतुर्विशेषश्च प्रवृत्तिरुभयस्य तु",
                                         "सामान्यमेकत्वकरं विशेषस्तु पृथक्त्वकृत्", "तुल्यार्थता हि सामान्यं विशेषस्तु विपर्ययः"],
               "सब भावों की वृद्धि का कारण सदा सामान्य है और ह्रास (घटने) का कारण विशेष है; [परन्तु फल तभी होता है जब] दोनों का प्रयोग हो। सामान्य एकत्व करता है, विशेष पृथक्त्व करता है; समान अर्थ (प्रयोजन) होना सामान्य है, उसका उलटा विशेष।"),
        box("key", "Like increases like (मांस eaten builds मांस धातु; दूध builds शुक्र and ओज); unlike decreases (रूक्ष-लघु diet reduces मेद). This is the logic of every धातु वृद्धि-क्षय chikitsa and of diet in physiology."),
        """### 4.5 त्रिदण्ड, त्रिसूत्र and धातुसाम्य""",
        shloka("cs1", "च. सू. १/४६", ["सत्त्वमात्मा शरीरं च त्रयमेतत्त्रिदण्डवत्", "लोकस्तिष्ठति संयोगात्तत्र सर्वं प्रतिष्ठितम्"],
               "सत्त्व (मन), आत्मा और शरीर — ये तीन त्रिदण्ड की तरह हैं; इनके संयोग से लोक (जीव) टिका है और उसी में सब प्रतिष्ठित है।"),
        shloka("cs1", "च. सू. १/२४", ["हेतुलिङ्गौषधज्ञानं स्वस्थातुरपरायणम्", "त्रिसूत्रं शाश्वतं पुण्यं बुबुधे यं पितामहः"],
               "हेतु, लिङ्ग और औषध का ज्ञान, जो स्वस्थ और आतुर दोनों के लिए परम आश्रय है — ऐसे त्रिसूत्र, शाश्वत और पुण्य [आयुर्वेद] को पितामह (ब्रह्मा) ने जाना।"),
        shloka("cs1", "च. सू. १/५३", ["इत्युक्तं कारणं कार्यं धातुसाम्यमिहोच्यते", "धातुसाम्यक्रिया चोक्ता तन्त्रस्यास्य प्रयोजनम्"],
               "इस प्रकार कारण [षट् पदार्थ] कहे गए; यहाँ कार्य धातुसाम्य कहा जाता है, और धातुसाम्य की क्रिया इस तन्त्र का प्रयोजन है।"),
        shloka("cs1", "च. सू. १/५७", ["वायुः पित्तं कफश्चोक्तः शारीरो दोषसंग्रहः", "मानसः पुनरुद्दिष्टो रजश्च तम एव च"],
               "वायु, पित्त और कफ — यह शारीरिक दोषों का संग्रह कहा गया है; और मानस दोष रज तथा तम बताए गए हैं।"),
        box("mem", "Five roots of Kriya Sharir = **P-L-S-T-D**: पञ्चमहाभूत · लोक-पुरुष साम्य · सामान्य-विशेष · त्रिदोष/त्रिदण्ड · धातुसाम्य."),
        """The links between त्रिगुण, पञ्चमहाभूत and त्रिदोष are drawn in detail in Chapter 1 (शरीर); this chapter gives the principles that make those links work.""",
    ]),
    infographic="""
```
                आयु = शरीर + इन्द्रिय + सत्त्व + आत्मा   (च. सू. १/४२)
                               │
          ┌────────────────────┼─────────────────────┐
   पञ्चमहाभूत            लोक-पुरुष साम्य          सामान्य-विशेष
 आकाश वायु अग्नि जल पृथ्वी   पृथिवी→मूर्ति  आपः→क्लेद    सामान्य → वृद्धि
     │                    तेज→सन्ताप   वायु→प्राण     विशेष  → ह्रास
     ▼                    वियत्→सुषिर  ब्रह्म→अन्तरात्मा        │
 वात (blue)  पित्त (red)  कफ (green)                          ▼
     └──────────────► धातुसाम्य (health) = goal of the tantra ◄─┘
```""",
    clinical="""
**Homeostasis** (Claude Bernard's *milieu intérieur*, Cannon's homeostasis) is the nearest modern idea to धातुसाम्य: internal variables are kept within a range by feedback.
**Mass balance**: intake that resembles a tissue (protein for muscle, calcium for bone) supports that tissue — a teaching parallel to सामान्य-विशेष, not a proof of it.
**Chronobiology** (circadian and seasonal rhythms in hormones and immunity) parallels लोक-पुरुष साम्य at the level of rhythm.
These are correlations for understanding; पञ्चमहाभूत are categories of quality and function, not chemical elements.""",
    exam=dict(
        weight="Basic principles usually come as a 10-mark long answer on लोक-पुरुष साम्य or सामान्य-विशेष, plus 5-mark notes on पञ्चमहाभूत in physiology.",
        long=["Describe लोक-पुरुष साम्य सिद्धान्त and its application in Kriya Sharir.",
              "Explain सामान्य-विशेष सिद्धान्त with examples of धातु वृद्धि-क्षय."],
        short=["Panchamahabhuta siddhanta in physiology", "धातुसाम्य", "त्रिदण्ड", "Definition of आयु and its synonyms"],
        viva=["Which सूत्र says 'सामान्यं वृद्धिकारणम्'?", "In the person, what is the counterpart of वायु in the world?",
              "Name the four components whose union is आयु."]),
    mistakes=[
        "Writing that सामान्य always increases and विशेष always decreases 'automatically'. The shloka adds प्रवृत्तिरुभयस्य तु — the effect follows only when they are applied.",
        "Equating पञ्चमहाभूत with the periodic table. They are classes of qualities (गुण) and functions.",
        "Quoting लोक-पुरुष साम्य from सूत्रस्थान. चरक gives it in शारीरस्थान ४ and ५ (पुरुषविचय).",
    ],
    q=[
        ("सर्वदा सर्वभावानां ____ वृद्धिकारणम्", ["सामान्यं", "विशेषः", "समवायः", "कर्म"], 0, "च. सू. १/४४"),
        ("लोक-पुरुष साम्य में पृथिवी का पुरुष में प्रतिरूप", ["मूर्ति", "क्लेद", "प्राण", "सुषिर"], 0, "च. शा. ५/५"),
        ("आयु के घटक नहीं है", ["दोष", "शरीर", "इन्द्रिय", "आत्मा"], 0, "शरीरेन्द्रियसत्त्वात्मसंयोगो — च. सू. १/४२"),
        ("तन्त्र का प्रयोजन", ["धातुसाम्यक्रिया", "रसायन", "मोक्ष", "दोष-वृद्धि"], 0, "च. सू. १/५३"),
    ],
))

# ------------------------------------------------------------------ 11 Ashraya-ashrayi bhava
KS.append(dict(
    n=11, slug="ashraya-ashrayi-bhava", unit="y1-ks2-9", seed=2,
    title="Kriya Sharir, Chapter 11: आश्रय-आश्रयी भाव (Dosha–Dhatu abode relationship)",
    unit_label="Paper II · Unit 9 — Concept of Ashraya-Ashrayi bhava",
    glance="""
आश्रय (abode, container) and आश्रयी (the one who dwells there) describe where each दोष lives among the धातु and मल.
वाग्भट: वात dwells in अस्थि, पित्त in स्वेद and रक्त, कफ in the remaining (रस, मांस, मेद, मज्जा, शुक्र, मूत्र, पुरीष).
Because they share a home, what increases or decreases one usually does the same to the other — so treatment of one helps the other.
The classic exception is अस्थि and वात: they move in opposite directions (अस्थि-क्षय with वात-वृद्धि), because the तर्पण that builds bone pacifies वात.
The rule guides prediction of disease and choice of लङ्घन (reducing) or बृंहण (nourishing) therapy.""",
    objectives=[
        "Define आश्रय and आश्रयी with the अष्टाङ्गहृदय shloka.",
        "List the आश्रय of वात, पित्त and कफ among धातु and मल.",
        "Explain why वृद्धि-क्षय of आश्रय and आश्रयी run together, and the अस्थि-वात exception.",
        "Apply the concept to treatment (लङ्घन, बृंहण) and to ageing.",
    ],
    terms=[
        ("आश्रय", "abode, container (here the धातु/मल)", "अ. हृ. सू. ११/२६"),
        ("आश्रयी", "the one residing (here the दोष)", "अ. हृ. सू. ११/२६"),
        ("वर्धन / क्षपण", "increasing / decreasing therapy", "अ. हृ. सू. ११/२७"),
        ("तर्पण", "nourishing, saturating therapy", "अ. हृ. सू. ११/२७"),
        ("लङ्घन / बृंहण", "lightening / nourishing therapy", "अ. हृ. सू. ११/२९"),
    ],
    core="\n\n".join([
        """### 4.1 The rule""",
        shloka("ah11", "अ. हृ. सू. ११/२६", ["तत्रास्थनि स्थितो वायुः पित्तं तु स्वेद-रक्तयोः ।", "श्लेष्मा शेषेषु तेनैषाम् आश्रयाश्रयिणां मिथः ॥"],
               "उनमें वायु अस्थि में स्थित है, पित्त स्वेद और रक्त में, और श्लेष्मा (कफ) शेष [धातु-मलों] में; इसलिए इन आश्रय और आश्रयी का परस्पर [सम्बन्ध है]।"),
        shloka("ah11", "अ. हृ. सू. ११/२७", ["यद् एकस्य तद् अन्यस्य वर्धन-क्षपणौषधम् ।", "अस्थि-मारुतयोर् नैवं प्रायो वृद्धिर् हि तर्पणात् ॥"],
               "जो एक को बढ़ाने या घटाने वाली औषध है, वही दूसरे के लिए भी [वैसी ही] है; परन्तु अस्थि और वायु में ऐसा नहीं है, क्योंकि [अस्थि की] वृद्धि प्रायः तर्पण से होती है [और तर्पण वायु को घटाता है]।"),
        shloka("ah11", "अ. हृ. सू. ११/२८", ["श्लेष्मणानुगता तस्मात् संक्षयस् तद्-विपर्ययात् ।", "वायुनानुगतो ऽस्माच् च वृद्धि-क्षय-समुद्भवान् ॥"],
               "इसलिए [अस्थि की वृद्धि] श्लेष्मा के साथ चलती है, और उसका उलटा होने से [अस्थि का] क्षय वायु के साथ चलता है; अतः वृद्धि-क्षय से उत्पन्न [विकारों को — अगले श्लोक में]..."),
        """| दोष (आश्रयी) | आश्रय (धातु / मल) | Same-direction rule |
|---|---|---|
| वात | अस्थि | **Exception** — अस्थि-क्षय ⇄ वात-वृद्धि (inverse) |
| पित्त | रक्त, स्वेद | रक्त-वृद्धि with पित्त-वृद्धि (e.g. रक्तपित्त) |
| कफ | रस, मांस, मेद, मज्जा, शुक्र, मूत्र, पुरीष | मेद-वृद्धि with कफ-वृद्धि (e.g. स्थौल्य) |""",
        box("key", "आश्रय-आश्रयी = 'tenant and house grow and shrink together', except वात and अस्थि, which are inverse: as वात rises (old age, रूक्ष diet), bone thins."),
        """### 4.2 Why the exception
Bone is built by तर्पण (nourishing, स्निग्ध, गुरु — कफ-like) measures; the same measures pacify वात. Conversely, रूक्ष, लघु, खर factors that increase वात dry and thin the bone. So अस्थि travels with कफ, and its loss travels with वात (11/28).""",
        """### 4.3 Applications
1. **Prediction**: in पित्त-वृद्धि, expect रक्त disturbances and abnormal स्वेद; in कफ-वृद्धि, expect मेद, मांस and मूत्र changes.
2. **Treatment**: one measure serves both — लङ्घन reduces कफ and मेद together; रक्तमोक्षण and विरेचन reduce पित्त with रक्त.
3. **अस्थि-क्षय**: treated with क्षीर, घृत and तिक्त-संयुक्त बस्ति (अ. हृ. सू. ११/३१) — the classical basis for using बस्ति in bone disorders.
4. **Ageing**: वृद्धावस्था is वात-काल; the inverse rule explains brittle bones in old age.""",
        box("mem", "**वात-अस्थि · पित्त-रक्त-स्वेद · कफ-शेष** — 'Bones are the wind's house; blood and sweat the fire's; the rest is water's.'"),
    ]),
    infographic="""
```
   वात (blue)  ── lives in ──►  अस्थि        ⇅ inverse  (वात↑ = अस्थि↓)
   पित्त (red) ── lives in ──►  रक्त, स्वेद   ⇈ together
   कफ (green)  ── lives in ──►  रस मांस मेद मज्जा शुक्र मूत्र पुरीष   ⇈ together
                    treatment of one = treatment of the other (except वात-अस्थि)
```""",
    clinical="""
**Osteoporosis in the elderly** — bone loss rises with age, a period classically dominated by वात: a teaching example of the अस्थि-वात inverse rule.
**Obesity and dyslipidaemia** travel with sluggish metabolism and fluid retention — a parallel to कफ-मेद moving together.
**Bilirubin and haemolysis** (jaundice after RBC breakdown) and inflammatory skin/sweat changes are used in class as parallels to पित्त-रक्त-स्वेद.
These are correlations for understanding; they are not claims that each modern disease is a single दोष disorder.""",
    exam=dict(
        weight="Usually a 5-mark short note; sometimes part of a long answer on दोष-धातु सम्बन्ध.",
        long=["Explain दोष-धातु आश्रय-आश्रयी भाव with its exception and clinical application."],
        short=["आश्रय-आश्रयी भाव", "Why अस्थि and वात are inversely related", "दोष-धातु सम्बन्ध"],
        viva=["Where does पित्त reside as per आश्रय-आश्रयी?", "What builds अस्थि according to वाग्भट?",
              "Which reference describes आश्रय-आश्रयी भाव?"]),
    mistakes=[
        "Writing that वात resides in पक्वाशय for this concept. पक्वाशय is वात's स्थान (site); in आश्रय-आश्रयी its आश्रय is अस्थि.",
        "Forgetting स्वेद in पित्त's आश्रय — the shloka says स्वेद-रक्तयोः (both).",
        "Stating the rule without the अस्थि-वात exception; examiners expect it.",
    ],
    q=[
        ("आश्रय-आश्रयी भाव में वात का आश्रय", ["अस्थि", "रक्त", "मेद", "मांस"], 0, "तत्रास्थनि स्थितो वायुः — अ. हृ. सू. ११/२६"),
        ("पित्त के आश्रय", ["स्वेद और रक्त", "रस और मांस", "अस्थि और मज्जा", "मूत्र और पुरीष"], 0, "अ. हृ. सू. ११/२६"),
        ("जिनमें वृद्धि-क्षय विपरीत चलते हैं", ["अस्थि-वात", "रक्त-पित्त", "मेद-कफ", "मांस-कफ"], 0, "अ. हृ. सू. ११/२७"),
        ("अस्थि की वृद्धि प्रायः होती है", ["तर्पण से", "लङ्घन से", "रूक्षण से", "विरेचन से"], 0, "प्रायो वृद्धिर् हि तर्पणात् — अ. हृ. सू. ११/२७"),
    ],
))

# ------------------------------------------------------------------ 12 Upadhatu
KS.append(dict(
    n=12, slug="upadhatu-stanya-artava-tvak", unit="y1-ks2-11", seed=3,
    title="Kriya Sharir, Chapter 12: उपधातु — स्तन्य, आर्तव, त्वक् (Secondary tissues)",
    unit_label="Paper II · Unit 11 — Upadhatu: Stanya, Artava, Tvak",
    glance="""
उपधातु (secondary tissues) are formed from a धातु during its metabolism; they support the body (धारण) but do not nourish the next धातु.
स्तन्य (breast milk) and आर्तव (menstrual blood) are उपधातु of रस धातु; त्वक् (skin) is an उपधातु of मांस धातु (चरक's list, Chi. 15).
शार्ङ्गधर lists seven उपधातु: स्तन्य, रज, वसा, स्वेद, दन्त, केश, ओज.
सुश्रुत gives the function, क्षय and वृद्धि signs of स्तन्य and आर्तव (सू. १५) and the timing of रज (12 to 50 years, सू. १४); चरक describes healthy milk (स्तन्यसम्पत्).
Skin has six layers in चरक and seven in सुश्रुत, each with diseases rooted in it.""",
    objectives=[
        "Define उपधातु and distinguish it from धातु and मल.",
        "List उपधातु as per चरक and शार्ङ्गधर.",
        "Describe स्तन्य — formation, qualities of healthy milk, function, वृद्धि-क्षय.",
        "Describe आर्तव — formation, age of onset/cessation, function, वृद्धि-क्षय.",
        "Describe त्वक् — its layers in चरक and सुश्रुत and the diseases seated in each.",
    ],
    terms=[
        ("उपधातु", "secondary tissue formed from a धातु", "शा. पू. ५/१६–१७"),
        ("स्तन्य", "breast milk", "सु. सू. १५/५; च. शा. ८/५४"),
        ("आर्तव / रज", "menstrual blood; also the ovum-related factor in conception", "सु. सू. १४/६"),
        ("त्वक्", "skin", "च. शा. ७/४; सु. शा. ४/४"),
        ("स्तन्यसम्पत्", "qualities of healthy breast milk", "च. शा. ८/५४"),
        ("उदकधरा", "outermost, water-holding layer of skin (चरक)", "च. शा. ७/४"),
        ("अवभासिनी", "outermost layer of skin (सुश्रुत)", "सु. शा. ४/४"),
    ],
    core="\n\n".join([
        """### 4.1 What is an उपधातु
During धात्वग्नि पाक each धातु yields (1) its पोषक portion for the next धातु, (2) its मल and (3) its उपधातु. चक्रपाणि's explanation, followed by most textbooks, is that उपधातु only support (धारण) the body and do not nourish further tissues.

**चरक's list** (Chikitsa 15, given here from textbooks; the verse is not quoted because its source is not yet saved in AaptaKosha): रस → स्तन्य, आर्तव; रक्त → कण्डरा, सिरा; मांस → वसा, षट् त्वचा; मेद → स्नायु (also सन्धि in some readings).""",
        shloka("sgp5", "शा. पू. ५/१६–१७", ["स्तन्यं रजश्च नारीणां काले भवति गच्छति", "शुद्धमांसभवः स्नेहः सा वसा परिकीर्त्तिता",
                                            "स्वेदो दन्तास्तथा केशास्तथैवौजश्च सप्तमम्", "इति धातुभवा ज्ञेया एते सप्तोपधातवः"],
               "स्त्रियों में स्तन्य और रज [उचित] समय पर उत्पन्न होते और चले जाते हैं; शुद्ध मांस से उत्पन्न स्नेह वसा कहलाता है। स्वेद, दन्त, केश और सातवाँ ओज — ये धातुओं से उत्पन्न सात उपधातु जानने चाहिए।"),
        box("key", "उपधातु = धारण only, no पोषण of the next धातु. स्तन्य and आर्तव both come from रस; त्वक् from मांस (चरक)."),
        """### 4.2 स्तन्य (breast milk)
**Formation:** the प्रसाद (essence) of रस धातु reaches the breasts and, after delivery, under the stimulus of affection, touch and suckling, flows as milk. It is formed in women in its time (काले भवति) — after childbirth — and stops later (गच्छति).""",
        shloka("csha8", "च. शा. ८/५४", ["स्तन्यसम्पत्तु प्रकृतिवर्णगन्धरसस्पर्शम्, उदपात्रे च दुह्यमानमुदकं व्येति प्रकृतिभूतत्वात्; तत् पुष्टिकरमारोग्यकरं चेति"],
               "स्तन्य की सम्पत् (उत्तम दूध): उसका वर्ण, गन्ध, रस और स्पर्श प्राकृत होता है; जल-पात्र में दुहने पर वह प्राकृत होने के कारण जल में घुल जाता है; ऐसा दूध पुष्टि और आरोग्य देने वाला है।", part=True),
        shloka("ss15", "सु. सू. १५/५", ["स्तन्यं स्तनयोरापीनत्वजननं जीवनं चेति"],
               "स्तन्य स्तनों में पीनता (भराव) उत्पन्न करता है और [शिशु का] जीवन है।", part=True),
        """**Note:** in च. सू. १/१०७ the word स्तन्य describes cow's milk as *galactagogue* (increasing breast milk), not breast milk itself — a common confusion.
**स्तन्य दुष्टि** (च. शा. ८/५४ onwards): वात-दुष्ट milk is श्याव-अरुण, कषाय, फेनिल, does not satisfy; पित्त-दुष्ट is yellowish, तिक्त-अम्ल-कटु, very hot; कफ-दुष्ट is very white, very sweet, slimy, sinks in water.""",
        """### 4.3 आर्तव (menstrual blood)""",
        shloka("ss14", "सु. सू. १४/६", ["रसादेव स्त्रिया रक्तं रजःसंज्ञं प्रवर्तते", "तद्वर्षाद्द्वादशादूर्ध्वं याति पञ्चाशतः क्षयम्"],
               "रस से ही स्त्री में 'रज' नाम का रक्त प्रवृत्त होता है; वह बारह वर्ष के बाद [आरम्भ होता है] और पचास वर्ष पर क्षय को प्राप्त होता है।"),
        shloka("ss15", "सु. सू. १५/५", ["रक्तलक्षणमार्तवं गर्भकृच्च"],
               "आर्तव रक्त के लक्षणों वाला है और गर्भ उत्पन्न करने वाला है।", part=True),
        """**Normal आर्तव** (textbook summary of सुश्रुत शारीर २): cycle of about one मास, flow for 3–5 days, colour like गुञ्जा फल, लाक्षा रस or शशक-रक्त, stain washes off cloth, not excessive, not painful.
**आग्नेय nature**: सुश्रुत calls आर्तव आग्नेय (शुक्र being सौम्य), the basis of the अग्नीषोमीय theory of conception.""",
        shloka("ss15", "सु. सू. १५/१२", ["आर्तवक्षये यथोचितकालादर्शनमल्पता वा योनिवेदना च", "स्तनक्षये स्तनयोर्म्लानता स्तन्यासंभवोऽल्पता वा"],
               "आर्तव क्षय में यथोचित समय पर [आर्तव का] न दिखना या अल्पता, और योनि में वेदना होती है। स्तन्य क्षय में स्तनों की म्लानता, दूध का न बनना या कम बनना होता है।", part=True),
        shloka("ss15", "सु. सू. १५/१६", ["आर्तवमङ्गमर्दमतिप्रवृत्तिं दौर्गन्ध्यं च स्तन्यं स्तनयोरापीनत्वं मुहुर्मुहुः प्रवृत्तिं तोदं च"],
               "[बढ़ा हुआ] आर्तव अङ्गमर्द, अधिक प्रवृत्ति और दुर्गन्ध [करता है]; [बढ़ा हुआ] स्तन्य स्तनों में भराव, बार-बार स्राव और तोद (सुई चुभने जैसी पीड़ा) [करता है]।", part=True),
        """### 4.4 त्वक् (skin)
चरक counts six layers and names the diseases seated in each; सुश्रुत counts seven, forming as the शुक्र-शोणित ripens "like cream on boiling milk".""",
        shloka("csha7", "च. शा. ७/४", ["शरीरे षट् त्वचः; तद्यथा- उदकधरा त्वग्बाह्या, द्वितीया त्वसृग्धरा, तृतीया सिध्मकिलाससम्भवाधिष्ठाना, चतुर्थी दद्रूकुष्ठसम्भवाधिष्ठाना, पञ्चमी त्वलजीविद्रधिसम्भवाधिष्ठाना,"],
               "शरीर में छह त्वचाएँ हैं — पहली बाहरी उदकधरा, दूसरी असृग्धरा, तीसरी सिध्म और किलास का अधिष्ठान, चौथी दद्रु और कुष्ठ का अधिष्ठान, पाँचवीं अलजी और विद्रधि का अधिष्ठान; [छठी वह है जिसके कटने पर व्यक्ति अँधेरे में जाता-सा लगता है और जहाँ अरुंषि होती हैं]।", part=True),
        shloka("ssha4", "सु. शा. ४/४", ["तस्य खल्वेवंप्रवृत्तस्य शुक्रशोणितस्याभिपच्यमानस्य क्षीरस्येव सन्तानिकाः सप्त त्वचो भवन्ति"],
               "इस प्रकार प्रवृत्त होकर पकते हुए शुक्र-शोणित में, दूध पर मलाई की तरह, सात त्वचाएँ बनती हैं।", part=True),
        """| # | सुश्रुत (सु. शा. ४/४) | Thickness (व्रीहि fraction) | Diseases seated |
|---|---|---|---|
| 1 | अवभासिनी | 1/18 | सिध्म, पद्मकण्टक |
| 2 | लोहिता | 1/16 | तिलकालक, न्यच्छ, व्यङ्ग |
| 3 | श्वेता | 1/12 | चर्मदल, अजगल्ली, मषक |
| 4 | ताम्रा | 1/8 | किलास, कुष्ठ |
| 5 | वेदिनी | 1/5 | कुष्ठ, विसर्प |
| 6 | रोहिणी | 1 व्रीहि | ग्रन्थि, अपची, अर्बुद, श्लीपद, गलगण्ड |
| 7 | मांसधरा | 2 व्रीहि | भगन्दर, विद्रधि, अर्शस् |

All seven rows follow the same सुश्रुत passage (सु. शा. ४/४); the thickness is for fleshy parts, not the forehead or fingers, as सुश्रुत himself adds.

**Functions of त्वक्**: covering (आवरण), स्पर्श-ज्ञान (seat of स्पर्शनेन्द्रिय, वायु-dominant), स्वेद elimination (पित्त's आश्रय), वर्ण and छाया (भ्राजक पित्त), absorption of अभ्यङ्ग and लेप.""",
        box("mem", "**Charaka 6, Sushruta 7** for skin layers; **12 to 50** for रज; स्तन्य and आर्तव both = रस उपधातु."),
    ]),
    infographic="""
```
  रस धातु ──► स्तन्य (after delivery)  ·  आर्तव (12–50 yrs, monthly)
  रक्त ────► कण्डरा, सिरा
  मांस ────► वसा, षट् त्वचा   ── त्वक्: चरक 6 layers / सुश्रुत 7 layers
  मेद ─────► स्नायु
        उपधातु = धारण (support), no पोषण of the next धातु
```""",
    clinical="""
**Lactation**: prolactin drives milk synthesis and oxytocin its ejection (let-down) — the reflex triggered by suckling and emotion, a parallel to milk flowing with affection and touch. WHO recommends exclusive breastfeeding for 6 months.
**Menstrual cycle**: menarche commonly at 10–15 years and menopause around 45–55 years in Indian women — close to सुश्रुत's 12–50. A normal cycle is about 21–35 days with 2–7 days of flow (modern ranges).
**Skin histology**: epidermis (5 strata), dermis, hypodermis. The classical layers are clinical-pathological levels, not histological strata; match them only loosely.""",
    exam=dict(
        weight="Upadhatu is a frequent 5–10 mark question; स्तन्य and आर्तव are often asked separately; skin layers are a favourite MCQ.",
        long=["Define उपधातु. Describe स्तन्य and आर्तव — formation, normal features, वृद्धि-क्षय.",
              "Describe त्वक् as per चरक and सुश्रुत with the diseases seated in each layer."],
        short=["स्तन्यसम्पत्", "आर्तव", "Differences between धातु, उपधातु and मल", "उपधातु as per शार्ङ्गधर"],
        viva=["How many skin layers according to चरक?", "At what age does रज start and stop according to सुश्रुत?",
              "Which धातु gives स्तन्य?", "What is the test of pure breast milk in water?"]),
    mistakes=[
        "Writing that उपधातु nourish the next धातु. They only support (धारण).",
        "Mixing the counts: चरक gives 6 त्वचा, सुश्रुत 7. Name the author with the number.",
        "Calling ओज an उपधातु in every text. Only शार्ङ्गधर lists ओज among the seven उपधातु; चरक treats it as the essence of all धातु.",
    ],
    q=[
        ("स्तन्य और आर्तव किस धातु के उपधातु हैं?", ["रस", "रक्त", "मांस", "मेद"], 0, "चरक चि. १५ (textbook); शा. पू. ५/१६"),
        ("सुश्रुत के अनुसार रज की प्रवृत्ति", ["१२ वर्ष के बाद, ५० पर क्षय", "१६ से ६० वर्ष", "८ से ४० वर्ष", "१४ से ७० वर्ष"], 0, "सु. सू. १४/६"),
        ("चरक के अनुसार त्वचा की संख्या", ["छह", "सात", "पाँच", "चार"], 0, "शरीरे षट् त्वचः — च. शा. ७/४"),
        ("आर्तव क्षय का लक्षण", ["योनिवेदना और अल्पता", "अङ्गमर्द और दौर्गन्ध्य", "स्तनों का आपीनत्व", "अतिप्रवृत्ति"], 0, "सु. सू. १५/१२"),
    ],
))

# ------------------------------------------------------------------ 13 Indriya
KS.append(dict(
    n=13, slug="indriya-vigyan", unit="y1-ks2-13", seed=0,
    title="Kriya Sharir, Chapter 13: इन्द्रिय विज्ञान (Physiology of the sense and motor faculties)",
    unit_label="Paper II · Unit 13 — Indriya Vijnana",
    glance="""
इन्द्रिय (faculties) are the instruments through which आत्मा, led by मन, perceives and acts; they are not the visible organs themselves.
चरक teaches them as इन्द्रिय पञ्चपञ्चक (five fives): five इन्द्रिय, five इन्द्रिय द्रव्य (महाभूत), five अधिष्ठान (seats), five अर्थ (objects) and five बुद्धि (perceptions).
Each ज्ञानेन्द्रिय is पाञ्चभौतिक but dominated by one भूत, and it grasps the object of the same भूत: चक्षु is तेजस् and sees रूप.
Perception needs a four-way contact — आत्मा, मन, इन्द्रिय and अर्थ — and the mind must be present (मनःपुरःसर).
Five कर्मेन्द्रिय (hands, feet, anus, genitals, speech) carry out action; अतियोग, अयोग and मिथ्यायोग of objects damage the इन्द्रिय.""",
    objectives=[
        "Define इन्द्रिय and classify ज्ञानेन्द्रिय and कर्मेन्द्रिय with their functions.",
        "Describe इन्द्रिय पञ्चपञ्चक with the shlokas of च. सू. ८.",
        "Explain the पाञ्चभौतिकत्व of इन्द्रिय and why each grasps its own object.",
        "Explain the process of perception (इन्द्रिय-अर्थ-मन-आत्मा सन्निकर्ष) and the role of मन.",
        "List the causes of इन्द्रिय विकृति and the measures for इन्द्रिय स्वास्थ्य.",
    ],
    terms=[
        ("इन्द्रिय", "faculty of perception or action", "च. सू. ८/८"),
        ("ज्ञानेन्द्रिय / बुद्धीन्द्रिय", "sense faculties", "च. शा. १/२४"),
        ("कर्मेन्द्रिय", "motor faculties", "च. शा. १/२५"),
        ("इन्द्रिय द्रव्य", "the महाभूत an इन्द्रिय is made of", "च. सू. ८/९"),
        ("इन्द्रिय अधिष्ठान", "physical seat (eye, ear…) of the faculty", "च. सू. ८/१०"),
        ("इन्द्रियार्थ", "object of the sense (शब्द, स्पर्श, रूप, रस, गन्ध)", "च. सू. ८/११"),
        ("इन्द्रिय बुद्धि", "perception produced by each sense", "च. सू. ८/१२"),
        ("सन्निकर्ष", "contact (of आत्मा, मन, इन्द्रिय, अर्थ)", "च. सू. ८/१२"),
        ("अतीन्द्रिय", "beyond the senses (said of मन)", "च. सू. ८/४"),
    ],
    core="\n\n".join([
        """### 4.1 पञ्चपञ्चक""",
        shloka("cs8", "च. सू. ८/३", ["इह खलु पञ्चेन्द्रियाणि, पञ्चेन्द्रियद्रव्याणि, पञ्चेन्द्रियाधिष्ठानानि, पञ्चेन्द्रियार्थाः,", "पञ्चेन्द्रियबुद्धयो भवन्ति,इत्युक्तमिन्द्रियाधिकारे"],
               "यहाँ पाँच इन्द्रियाँ, पाँच इन्द्रिय-द्रव्य, पाँच इन्द्रिय-अधिष्ठान, पाँच इन्द्रियार्थ और पाँच इन्द्रिय-बुद्धियाँ हैं — यह इन्द्रियों के प्रसंग में कहा गया है।"),
        shloka("cs8", "च. सू. ८/८–११", ["तत्र चक्षुः श्रोत्रं घ्राणं रसनं स्पर्शनमिति पञ्चेन्द्रियाणि", "पञ्चेन्द्रियद्रव्याणि- खं वायुर्ज्योतिरापो भूरिति",
                                         "पञ्चेन्द्रियाधिष्ठानानि- अक्षिणी कर्णौ नासिके जिह्वा त्वक् चेति", "पञ्चेन्द्रियार्थाः- शब्दस्पर्शरूपरसगन्धाः"],
               "चक्षु, श्रोत्र, घ्राण, रसन और स्पर्शन — ये पाँच इन्द्रियाँ हैं। आकाश, वायु, ज्योति (तेज), जल और पृथ्वी — ये पाँच इन्द्रिय-द्रव्य हैं। दोनों आँखें, दोनों कान, नासिका, जिह्वा और त्वचा — ये पाँच अधिष्ठान हैं। शब्द, स्पर्श, रूप, रस और गन्ध — ये पाँच इन्द्रियार्थ हैं।"),
        shloka("cs8", "च. सू. ८/१२", ["पञ्चेन्द्रियबुद्धयः- चक्षुर्बुद्ध्यादिकाः; ताः पुनरिन्द्रियेन्द्रियार्थसत्त्वात्मसन्निकर्षजाः, क्षणिका, निश्चयात्मिकाश्च, इत्येतत्पञ्चपञ्चकम्"],
               "पाँच इन्द्रिय-बुद्धियाँ चक्षु-बुद्धि आदि हैं; वे इन्द्रिय, इन्द्रियार्थ, सत्त्व (मन) और आत्मा के सन्निकर्ष से उत्पन्न होती हैं, क्षणिक हैं और निश्चयात्मक हैं — यह पञ्चपञ्चक है।"),
        """| इन्द्रिय | द्रव्य (dominant भूत) | अधिष्ठान | अर्थ | बुद्धि |
|---|---|---|---|---|
| श्रोत्र | आकाश (खं) | कर्ण | शब्द | श्रोत्र-बुद्धि |
| स्पर्शन | वायु | त्वक् | स्पर्श | स्पर्श-बुद्धि |
| चक्षु | तेज (ज्योति) | अक्षि | रूप | चक्षु-बुद्धि |
| रसन | जल (आपः) | जिह्वा | रस | रस-बुद्धि |
| घ्राण | पृथ्वी (भू) | नासिका | गन्ध | घ्राण-बुद्धि |""",
        """### 4.2 Why each sense grasps its own object""",
        shloka("cs8", "च. सू. ८/१४", ["तत्रानुमानगम्यानां पञ्चमहाभूतविकारसमुदायात्मकानामपि सतामिन्द्रियाणां तेजश्चक्षुषि, खं श्रोत्रे, घ्राणे क्षितिः, आपो रसने,स्पर्शनेऽनिलो विशेषेणोपपद्यते", "तत्र यद्यदात्मकमिन्द्रियं विशेषात्तत्तदात्मकमेवार्थमनुगृह्णाति, तत्स्वभावाद्विभुत्वाच्च"],
               "इन्द्रियाँ अनुमान से जानी जाती हैं; वे पाँचों महाभूतों के विकारों का समुदाय होते हुए भी चक्षु में तेज, श्रोत्र में आकाश, घ्राण में पृथ्वी, रसन में जल और स्पर्शन में वायु विशेष रूप से रहता है। जो इन्द्रिय जिस [भूत] से विशेष रूप से बनी है, वह उसी स्वभाव वाले अर्थ को ग्रहण करती है — [समान] स्वभाव और व्यापकता के कारण।"),
        box("key", "इन्द्रिय are अनुमानगम्य (known by inference, from their effect) and अतीन्द्रिय is the mind. The eye-ball is only the अधिष्ठान; the faculty of sight is the तेजस् इन्द्रिय."),
        """### 4.3 Perception needs the mind""",
        shloka("cs8", "च. सू. ८/७", ["मनःपुरःसराणीन्द्रियाण्यर्थग्रहणसमर्थानि भवन्ति"],
               "मन को आगे रखकर (मन के साथ) ही इन्द्रियाँ अर्थ-ग्रहण में समर्थ होती हैं।", part=True),
        shloka("csha1", "च. शा. १/२२–२३", ["इन्द्रियेणेन्द्रियार्थो हि समनस्केन गृह्यते।", "कल्प्यते मनसा तूर्ध्वं गुणतो दोषतोऽथवा॥",
                                             "जायते विषये तत्र या बुद्धिर्निश्चयात्मिका।", "व्यवस्यति तया वक्तुं कर्तुं वा बुद्धिपूर्वकम्॥"],
               "मन से युक्त इन्द्रिय द्वारा इन्द्रियार्थ ग्रहण किया जाता है; उसके बाद मन उसे गुण या दोष के रूप में कल्पित करता है। उस विषय में जो निश्चयात्मक बुद्धि उत्पन्न होती है, उससे व्यक्ति सोच-समझकर बोलने या करने का निश्चय करता है।"),
        """**Sequence of perception:** अर्थ → इन्द्रिय (with मन) → ऊह/विचार by मन (good or bad?) → निश्चयात्मिका बुद्धि → वाक्/कर्म through कर्मेन्द्रिय. Since मन is one and अणु, only one sense works at a given instant (Chapter 14).""",
        """### 4.4 कर्मेन्द्रिय (motor faculties)""",
        shloka("csha1", "च. शा. १/२५–२६", ["हस्तौ पादौ गुदोपस्थं वागिन्द्रियमथापि च।", "कर्मेन्द्रियाणि पञ्चैव पादौ गमनकर्मणि॥",
                                             "पायूपस्थं विसर्गार्थं हस्तौ ग्रहणधारणे।", "जिह्वा वागिन्द्रियं वाक् च सत्या ज्योतिस्तमोऽनृता॥"],
               "हाथ, पैर, गुद, उपस्थ और वाक्-इन्द्रिय — ये पाँच कर्मेन्द्रियाँ हैं; पैर चलने के कर्म में, पायु और उपस्थ विसर्ग (त्याग) के लिए, हाथ पकड़ने और धारण करने में; जिह्वा वाक्-इन्द्रिय है, और सत्य वाणी ज्योति (प्रकाश) तथा असत्य वाणी तम है।"),
        """### 4.5 इन्द्रिय विकृति and care""",
        shloka("cs8", "च. सू. ८/१५", ["तदर्थातियोगायोगमिथ्यायोगात् समनस्कमिन्द्रियं विकृतिमापद्यमानं यथास्वं बुद्ध्युपघाताय सम्पद्यते, सामर्थ्ययोगात् पुनः प्रकृतिमापद्यमानं यथास्वं बुद्धिमाप्याययति"],
               "अपने अर्थ के अतियोग, अयोग और मिथ्यायोग से मन सहित इन्द्रिय विकृत होकर अपनी-अपनी बुद्धि (ज्ञान) का उपघात करती है; और सम्यक् योग से प्रकृति में रहकर अपनी बुद्धि को पुष्ट करती है।"),
        """Examples: अतियोग of रूप — staring at very bright light; अयोग — not using the eyes at all; मिथ्यायोग — seeing very near or frightening objects. इन्द्रिय-स्वास्थ्य: सद्वृत्त, नस्य, अञ्जन, कर्णपूरण, अभ्यङ्ग (Swasthavritta).""",
        box("mem", "**खं वायुः ज्योतिः आपः भूः** = श्रोत्र स्पर्शन चक्षु रसन घ्राण = शब्द स्पर्श रूप रस गन्ध — same order in all three lists."),
    ]),
    infographic="""
```
   अर्थ (object) ──► इन्द्रिय (तेजस् eye …) ──► मन (ऊह, विचार) ──► बुद्धि (निश्चय) ──► कर्मेन्द्रिय (act)
                          ▲                        ▲
                     अधिष्ठान (eye-ball)        आत्मा (knower)
   Five-fives: इन्द्रिय · द्रव्य · अधिष्ठान · अर्थ · बुद्धि
```""",
    clinical="""
**Sensory physiology**: receptor (rod/cone, hair cell, olfactory neuron, taste bud, skin mechanoreceptor) → transduction → afferent nerve → thalamus (smell excepted) → cortex. The अधिष्ठान is the receptor organ; the इन्द्रिय is closer to the whole functional pathway.
**Attention**: perception requires cortical attention — unattended stimuli are not consciously perceived (inattentional blindness), a parallel to मनःपुरःसराणि इन्द्रियाणि.
**Sensory overload and deprivation** (noise-induced hearing loss, screen-related eye strain, sensory deprivation states) illustrate अतियोग, मिथ्यायोग and अयोग.""",
    exam=dict(
        weight="इन्द्रिय पञ्चपञ्चक is a frequent 10-mark question; the five-column table alone often earns most of the marks.",
        long=["Describe इन्द्रिय पञ्चपञ्चक with its physiological significance.",
              "Explain the process of perception according to Ayurveda with the role of मन and आत्मा."],
        short=["Panchabhautikatva of indriya", "कर्मेन्द्रिय", "इन्द्रिय-बुद्धि", "Causes of इन्द्रिय विकृति"],
        viva=["Which महाभूत dominates चक्षु?", "Why are इन्द्रिय called अनुमानगम्य?",
              "Name the five इन्द्रिय-अधिष्ठान.", "What are the three features of इन्द्रिय-बुद्धि?"]),
    mistakes=[
        "Calling the eye-ball the इन्द्रिय. It is the अधिष्ठान; the इन्द्रिय is the subtle faculty.",
        "Matching स्पर्शन with पृथ्वी. स्पर्शन is वायु-dominant; घ्राण is पृथ्वी-dominant.",
        "Leaving मन out of perception. Without मन the contact of इन्द्रिय and अर्थ gives no knowledge.",
    ],
    q=[
        ("चक्षु इन्द्रिय में विशेष रूप से कौन-सा भूत?", ["तेज", "जल", "आकाश", "वायु"], 0, "तेजश्चक्षुषि — च. सू. ८/१४"),
        ("इन्द्रिय-बुद्धि का लक्षण नहीं", ["नित्य", "क्षणिक", "निश्चयात्मिका", "सन्निकर्षजा"], 0, "क्षणिका, निश्चयात्मिकाश्च — च. सू. ८/१२"),
        ("स्पर्शनेन्द्रिय का अधिष्ठान", ["त्वक्", "जिह्वा", "नासिका", "कर्ण"], 0, "च. सू. ८/१०"),
        ("पायु और उपस्थ का कर्म", ["विसर्ग", "ग्रहण", "गमन", "वाक्"], 0, "पायूपस्थं विसर्गार्थं — च. शा. १/२६"),
    ],
))

# ------------------------------------------------------------------ 14 Manas
KS.append(dict(
    n=14, slug="manas", unit="y1-ks2-14", seed=1,
    title="Kriya Sharir, Chapter 14: मनस् (Mind)",
    unit_label="Paper II · Unit 14 — Manas",
    glance="""
मनस् (mind), also called सत्त्व and चेतस्, is अतीन्द्रिय (beyond the senses) and is the link between आत्मा and the इन्द्रिय.
Its लक्षण is the presence or absence of knowledge: even when आत्मा, इन्द्रिय and अर्थ meet, nothing is known if the mind is away.
It has two गुण — अणुत्व (minuteness) and एकत्व (oneness) — so only one perception happens at an instant.
Its objects (विषय) are चिन्त्य, विचार्य, ऊह्य, ध्येय, सङ्कल्प्य; its actions (कर्म) are इन्द्रियाभिग्रह, स्वनिग्रह, ऊह and विचार, after which बुद्धि decides.
सत्त्व, रज, तम are its गुण; रज and तम are its दोष; मानस रोग are treated by ज्ञान, विज्ञान, धैर्य, स्मृति and समाधि.""",
    objectives=[
        "Give the synonyms and nature of मन (अतीन्द्रिय, उभयात्मक).",
        "Explain मनो-लक्षण, मनो-गुण, मनो-विषय and मनो-कर्म with the shlokas of च. शा. १.",
        "Describe the role of मन in perception and action.",
        "Explain त्रिगुण as the qualities of मन and रज-तम as मानस दोष; outline मानस प्रकृति.",
        "Discuss the seat of मन (हृदय / शिर) and the treatment of मानस विकार.",
    ],
    terms=[
        ("मनस् / सत्त्व / चेतस्", "mind", "च. सू. ८/४"),
        ("अतीन्द्रिय", "beyond the senses", "च. सू. ८/४"),
        ("अणुत्व", "minuteness (गुण of मन)", "च. शा. १/१९"),
        ("एकत्व", "oneness (गुण of मन)", "च. शा. १/१९"),
        ("चिन्त्य, विचार्य, ऊह्य, ध्येय, सङ्कल्प्य", "objects of the mind: to be thought, analysed, guessed, meditated, resolved", "च. शा. १/२०"),
        ("इन्द्रियाभिग्रह", "directing the senses", "च. शा. १/२१"),
        ("स्वनिग्रह", "self-control of the mind", "च. शा. १/२१"),
        ("ऊह / विचार", "conjecture / deliberation", "च. शा. १/२१"),
        ("मानस दोष", "रज and तम", "च. सू. १/५७"),
    ],
    core="\n\n".join([
        """### 4.1 Nature of मन""",
        shloka("cs8", "च. सू. ८/४", ["अतीन्द्रियं पुनर्मनः सत्त्वसञ्ज्ञकं, ‘चेतः’ इत्याहुरेके, तदर्थात्मसम्पदायत्तचेष्टं चेष्टाप्रत्ययभूतमिन्द्रियाणाम्"],
               "मन अतीन्द्रिय है, उसे सत्त्व कहते हैं, कुछ लोग उसे 'चेतस्' कहते हैं; उसकी चेष्टा अपने अर्थ (विषय) और आत्मा की सम्पत् पर निर्भर है, और वह इन्द्रियों की चेष्टा का कारण है।"),
        shloka("cs8", "च. सू. ८/५", ["स्वार्थेन्द्रियार्थसङ्कल्पव्यभिचरणाच्चानेकमेकस्मिन् पुरुषे सत्त्वं, रजस्तमःसत्त्वगुणयोगाच्च; न चानेकत्वं, नह्येकं ह्येककालमनेकेषु प्रवर्तते ; तस्मान्नैककाला सर्वेन्द्रियप्रवृत्तिः"],
               "अपने विषय, इन्द्रियार्थ और सङ्कल्प के बदलते रहने से तथा रज, तम और सत्त्व गुण के योग से एक ही पुरुष में मन अनेक-सा [दिखता] है; पर वास्तव में वह अनेक नहीं है, क्योंकि एक [मन] एक समय में अनेक [विषयों] में प्रवृत्त नहीं होता; इसलिए सब इन्द्रियों की प्रवृत्ति एक साथ नहीं होती।"),
        shloka("csha1", "च. शा. १/१८–१९", ["लक्षणं मनसो ज्ञानस्याभावो भाव एव च।", "सति ह्यात्मेन्द्रियार्थानां सन्निकर्षे न वर्तते॥",
                                              "वैवृत्त्यान्मनसो ज्ञानं सान्निध्यात्तच्च वर्तते।", "अणुत्वमथ चैकत्वं द्वौ गुणौ मनसः स्मृतौ॥"],
               "ज्ञान का होना और न होना ही मन का लक्षण है; क्योंकि आत्मा, इन्द्रिय और अर्थ का सन्निकर्ष रहते हुए भी [मन के न होने पर] ज्ञान नहीं होता। मन के हट जाने से ज्ञान नहीं होता और उसके पास होने से ज्ञान होता है। अणुत्व और एकत्व — ये मन के दो गुण कहे गए हैं।"),
        box("key", "मनो-लक्षण = ज्ञान का भाव-अभाव. मनो-गुण = अणुत्व + एकत्व. So the mind is one, very subtle, and moves rapidly from sense to sense — it only seems that we see and hear at once."),
        """### 4.2 विषय and कर्म of मन""",
        shloka("csha1", "च. शा. १/२०–२१", ["चिन्त्यं विचार्यमूह्यं च ध्येयं सङ्कल्प्यमेव च।", "यत्किञ्चिन्मनसो ज्ञेयं तत् सर्वं ह्यर्थसञ्ज्ञकम्॥",
                                              "इन्द्रियाभिग्रहः कर्म मनसः स्वस्य निग्रहः।", "ऊहो विचारश्च, ततः परं बुद्धिः प्रवर्तते॥"],
               "चिन्त्य, विचार्य, ऊह्य, ध्येय और सङ्कल्प्य — मन से जो कुछ जानने योग्य है, वह सब [मन का] 'अर्थ' कहलाता है। इन्द्रियों को [विषयों में] लगाना, अपना निग्रह, ऊह और विचार — ये मन के कर्म हैं; उसके बाद बुद्धि प्रवृत्त होती है।"),
        """| Aspect | Content |
|---|---|
| लक्षण | ज्ञानस्य भाव-अभाव |
| गुण | अणुत्व, एकत्व |
| विषय (अर्थ) | चिन्त्य, विचार्य, ऊह्य, ध्येय, सङ्कल्प्य |
| कर्म | इन्द्रियाभिग्रह, स्वनिग्रह, ऊह, विचार |
| उभयात्मकत्व | works with both ज्ञानेन्द्रिय and कर्मेन्द्रिय (textbook term) |""",
        """### 4.3 त्रिगुण and मानस दोष
सत्त्व, रज, तम are the qualities of मन. सत्त्व is pure, giving knowledge and restraint; रज brings activity, desire and restlessness; तम brings inertia, delusion and sleepiness. रज and तम, when excessive, are the मानस दोष.""",
        shloka("cs1", "च. सू. १/५७–५८", ["वायुः पित्तं कफश्चोक्तः शारीरो दोषसंग्रहः", "मानसः पुनरुद्दिष्टो रजश्च तम एव च",
                                         "प्रशाम्यत्यौषधैः पूर्वो दैवयुक्तिव्यपाश्रयैः", "मानसो ज्ञानविज्ञानधैर्यस्मृतिसमाधिभिः"],
               "वायु, पित्त और कफ शारीरिक दोषों का संग्रह है; रज और तम मानस [दोष] बताए गए हैं। पहला (शारीरिक) दैवव्यपाश्रय और युक्तिव्यपाश्रय औषधों से शान्त होता है; मानस [दोष] ज्ञान, विज्ञान, धैर्य, स्मृति और समाधि से।"),
        """**मानस प्रकृति** (च. शा. ४/३६–४०, see the Samhita Adhyayan-2 note on शारीर ४): 16 सत्त्व types — 7 शुद्ध सात्त्विक (ब्राह्म, आर्ष, ऐन्द्र, याम्य, वारुण, कौबेर, गान्धर्व), 6 राजस (आसुर, राक्षस, पैशाच, सार्प, प्रैत, शाकुन), 3 तामस (पाशव, मात्स्य, वानस्पत्य). सत्त्व बल is graded प्रवर, मध्य, अवर (च. वि. ८).""",
        """### 4.4 Seat of मन
चरक places चेतस् (mind) with the senses and आत्मा in हृदय (च. सू. ३०, the heart as the seat of ओज and चेतना); सुश्रुत calls हृदय the चेतनास्थान (सु. शा. ४/३४, see Chapter 16). भेल places मन in the head, between शिर and तालु (as quoted in textbooks; the भेल verse is not yet in AaptaKosha's saved sources). Textbooks therefore give both views; write both with their authorities.""",
        box("mem", "**मन = अणु + एक**, its five objects **चि-वि-ऊ-ध्ये-स** (चिन्त्य, विचार्य, ऊह्य, ध्येय, सङ्कल्प्य), its four actions **इ-स्व-ऊ-वि** (इन्द्रियाभिग्रह, स्वनिग्रह, ऊह, विचार)."),
    ]),
    infographic="""
```
              आत्मा (knower)
                  │
   सत्त्व ─── मन (अणु, एक) ─── रज / तम  (मानस दोष)
                  │  इन्द्रियाभिग्रह · स्वनिग्रह · ऊह · विचार
        ┌─────────┴──────────┐
   ज्ञानेन्द्रिय (perceive)   कर्मेन्द्रिय (act)
                  │
             बुद्धि (decides)
```""",
    clinical="""
**Attention and working memory**: the brain's limited-capacity attention (one focus at a time, rapid switching) parallels मन's अणुत्व and एकत्व.
**Executive function** (prefrontal cortex: planning, inhibition, decision) parallels स्वनिग्रह, ऊह, विचार and बुद्धि.
**Psychiatric care**: counselling, CBT and mindfulness work through knowledge, reasoning and attention — close to ज्ञान, विज्ञान, धैर्य, स्मृति, समाधि as मानस चिकित्सा.
Mind in Ayurveda is not the same as the brain; the brain is better seen as one अधिष्ठान through which मन works.""",
    exam=dict(
        weight="Manas is a regular 10-mark question (लक्षण, गुण, विषय, कर्म); त्रिगुण and मानस दोष come as short notes.",
        long=["Describe मनस् — लक्षण, गुण, विषय, कर्म and its role in perception.",
              "Explain त्रिगुण, मानस दोष and मानस प्रकृति."],
        short=["मनो-गुण", "उभयात्मक मन", "Seat of मन", "मानस चिकित्सा (च. सू. १/५८)"],
        viva=["What are the two गुण of मन?", "Why can't all senses work at the same moment?",
              "Name the मानस दोष.", "What is the लक्षण of मन?"]),
    mistakes=[
        "Writing सत्त्व as a मानस दोष. Only रज and तम are दोष; सत्त्व is the pure गुण.",
        "Saying the mind is many because thoughts change. चरक says it only appears many (च. सू. ८/५).",
        "Confusing मन's विषय (objects) with its कर्म (actions).",
    ],
    q=[
        ("मन के गुण", ["अणुत्व और एकत्व", "विभुत्व और नित्यत्व", "गुरुत्व और स्थिरत्व", "चलत्व और रूक्षत्व"], 0, "च. शा. १/१९"),
        ("मन का लक्षण", ["ज्ञान का भाव-अभाव", "प्राणापान", "इच्छा-द्वेष", "निमेष"], 0, "च. शा. १/१८"),
        ("मन का कर्म नहीं", ["ध्येय", "इन्द्रियाभिग्रह", "ऊह", "स्वनिग्रह"], 0, "ध्येय मन का विषय है, कर्म नहीं — च. शा. १/२०–२१"),
        ("मानस दोषों का शमन", ["ज्ञान, विज्ञान, धैर्य, स्मृति, समाधि", "वमन, विरेचन", "लङ्घन, बृंहण", "रक्तमोक्षण"], 0, "च. सू. १/५८"),
    ],
))

# ------------------------------------------------------------------ 15 Atma
KS.append(dict(
    n=15, slug="atma", unit="y1-ks2-15", seed=2,
    title="Kriya Sharir, Chapter 15: आत्मा (The self)",
    unit_label="Paper II · Unit 15 — Atma",
    glance="""
आत्मा (the self) is the conscious element — चेतनाधातु — without which the body is an empty house.
It is निर्विकार (unchanging), नित्य (eternal, without beginning) and the cause of consciousness; it knows only through its instruments (करण): मन, बुद्धि and इन्द्रिय.
चरक distinguishes the परम आत्मा (pure, unchanging) from the राशि पुरुष (the embodied aggregate) that suffers and is treated.
Its presence is inferred from आत्मलिङ्ग: breathing, blinking, life, movement of mind, desire, aversion, pleasure, pain, effort, consciousness, memory and ego.
When it departs, only the five भूत remain — death is called पञ्चत्व.""",
    objectives=[
        "Define आत्मा and its synonyms (चेतनाधातु, क्षेत्रज्ञ, पुरुष).",
        "Describe the qualities of आत्मा (निर्विकार, नित्य, ज्ञ, विभु) with shlokas.",
        "Distinguish परम आत्मा (अव्यक्त) and राशि पुरुष (embodied self).",
        "List the आत्मलिङ्ग and explain their physiological meaning.",
        "Explain why the self needs करण (मन, इन्द्रिय) to know, and the meaning of पञ्चत्व.",
    ],
    terms=[
        ("आत्मा", "the self, the conscious principle", "च. सू. १/५६"),
        ("चेतनाधातु", "the conscious element", "च. शा. १/१६"),
        ("क्षेत्रज्ञ", "knower of the field (body-mind)", "च. शा. १"),
        ("राशि पुरुष", "embodied aggregate person (24 तत्त्व)", "च. शा. १/५३"),
        ("करण", "instruments of knowing — मन, बुद्धि, इन्द्रिय", "च. शा. १/५४"),
        ("आत्मलिङ्ग", "signs that show the self is present", "च. शा. १/७०–७२"),
        ("पञ्चत्व", "death; return to the five भूत", "च. शा. १/७४"),
    ],
    core="\n\n".join([
        """### 4.1 Nature of आत्मा""",
        shloka("cs1", "च. सू. १/५६", ["निर्विकारः परस्त्वात्मा सत्त्वभूतगुणेन्द्रियैः", "चैतन्ये कारणं नित्यो द्रष्टा पश्यति हि क्रियाः"],
               "परम आत्मा निर्विकार है; वह सत्त्व (मन), भूतों के गुणों और इन्द्रियों के साथ चैतन्य का कारण है; वह नित्य है और द्रष्टा है, [वही] क्रियाओं को देखता है।"),
        shloka("csha1", "च. शा. १/५९", ["अनादिः पुरुषो नित्यो विपरीतस्तु हेतुजः।", "सदकारणवन्नित्यं दृष्टं हेतुजमन्यथा॥"],
               "[परम] पुरुष अनादि और नित्य है; उससे विपरीत [राशि पुरुष] हेतु से उत्पन्न है। जो सत् और अकारण है वह नित्य देखा गया है, और जो हेतु से उत्पन्न है वह अन्यथा (अनित्य)।"),
        shloka("csha1", "च. शा. १/५३", ["प्रभवो न ह्यनादित्वाद्विद्यते परमात्मनः।", "पुरुषो राशिसञ्ज्ञस्तु मोहेच्छाद्वेषकर्मजः॥"],
               "अनादि होने के कारण परमात्मा का कोई प्रभव (उत्पत्ति-कारण) नहीं है; परन्तु 'राशि' नाम का पुरुष मोह, इच्छा, द्वेष और कर्म से उत्पन्न होता है।"),
        box("key", "Two levels: **परम आत्मा** — अनादि, नित्य, निर्विकार; **राशि पुरुष** — the 24-तत्त्व aggregate born of मोह-इच्छा-द्वेष-कर्म. Physiology and treatment concern the राशि पुरुष; the परम आत्मा does not fall ill."),
        """### 4.2 The self knows only through instruments""",
        shloka("csha1", "च. शा. १/५४–५५", ["आत्मा ज्ञः करणैर्योगाज् ज्ञानं त्वस्य प्रवर्तते।", "करणानामवैमल्यादयोगाद्वा न वर्तते॥",
                                              "पश्यतोऽपि यथाऽऽदर्शे सङ्क्लिष्टे नास्ति दर्शनम्।", "तत्त्वं जले वा कलुषे चेतस्युपहते तथा॥"],
               "आत्मा ज्ञ (ज्ञाता) है; करणों (मन, इन्द्रिय) के योग से उसका ज्ञान प्रवृत्त होता है; करणों के मलिन होने से या उनके योग न होने से ज्ञान नहीं होता। जैसे मैले दर्पण में या गंदे जल में देखने वाले को भी ठीक दर्शन नहीं होता, वैसे ही चित्त के उपहत होने पर [ज्ञान नहीं होता]।"),
        shloka("csha4", "च. शा. ४/३३", ["निर्विकारः परस्त्वात्मा सर्वभूतानां निर्विशेषः; सत्त्वशरीरयोस्तु विशेषाद्विशेषोपलब्धिः॥"],
               "परम आत्मा निर्विकार है और सब प्राणियों में एक-सा (निर्विशेष) है; [प्राणियों में] जो भेद दिखता है वह सत्त्व (मन) और शरीर के भेद से है।"),
        """**Clinical sense of the mirror simile**: a disturbed mind or damaged sense organ (cataract, deafness, intoxication, unconsciousness) blocks knowledge though the self is unchanged. Hence treatment aims at the करण — मन, इन्द्रिय, शरीर.""",
        """### 4.3 आत्मलिङ्ग (signs of the living self)""",
        shloka("csha1", "च. शा. १/७०–७२", ["प्राणापानौ निमेषाद्या जीवनं मनसो गतिः।", "इन्द्रियान्तरसञ्चारः प्रेरणं धारणं च यत्॥",
                                              "देशान्तरगतिः स्वप्ने पञ्चत्वग्रहणं तथा।", "दृष्टस्य दक्षिणेनाक्ष्णा सव्येनावगमस्तथा॥",
                                              "इच्छा द्वेषः सुखं दुःखं प्रयत्नश्चेतना धृतिः।", "बुद्धिः स्मृतिरहङ्कारो लिङ्गानि परमात्मनः॥"],
               "प्राण और अपान (श्वास-प्रश्वास), निमेष आदि, जीवन, मन की गति, एक इन्द्रिय से दूसरी में सञ्चार, [इन्द्रियों का] प्रेरण और धारण, स्वप्न में दूसरे देश में जाना, मृत्यु का ज्ञान, दाहिनी आँख से देखे को बाईं से पहचानना, इच्छा, द्वेष, सुख, दुःख, प्रयत्न, चेतना, धृति, बुद्धि, स्मृति और अहङ्कार — ये परमात्मा के लिङ्ग हैं।"),
        shloka("csha1", "च. शा. १/७३–७४", ["यस्मात् समुपलभ्यन्ते लिङ्गान्येतानि जीवतः।", "न मृतस्यात्मलिङ्गानि तस्मादाहुर्महर्षयः॥",
                                              "शरीरं हि गते तस्मिञ् शून्यागारमचेतनम्।", "पञ्चभूतावशेषत्वात् पञ्चत्वं गतमुच्यते॥"],
               "क्योंकि ये लिङ्ग जीवित में मिलते हैं, मृत में नहीं, इसलिए महर्षि इन्हें आत्मलिङ्ग कहते हैं। उस [आत्मा] के चले जाने पर शरीर सूने घर की तरह अचेतन हो जाता है; केवल पाँच भूत शेष रहने के कारण उसे 'पञ्चत्व को प्राप्त' कहते हैं।"),
        """| आत्मलिङ्ग group | Examples | Physiological reading (editorial) |
|---|---|---|
| Vital | प्राणापान, निमेष, जीवन | respiration, reflexes, vital signs |
| Mental | मनसो गति, इन्द्रियान्तरसञ्चार, प्रेरण, धारण | attention shifting, motor drive |
| Cognitive | बुद्धि, स्मृति, धृति, चेतना, अहङ्कार | cognition, memory, self-awareness |
| Affective | इच्छा, द्वेष, सुख, दुःख, प्रयत्न | motivation, emotion, volition |""",
        box("mem", "Living vs dead = **लिङ्ग present vs absent**. शरीर without आत्मा = शून्यागार (empty house) = पञ्चत्व."),
    ]),
    infographic="""
```
          परम आत्मा (नित्य · निर्विकार · ज्ञ · द्रष्टा)
                 │ knows only through करण
        मन ──── बुद्धि ──── इन्द्रिय   ← if clouded: "dirty mirror" → no knowledge
                 │
        राशि पुरुष (24 तत्त्व) = the patient
                 │
   आत्मलिङ्ग: breath · blink · desire · pain · memory …  → present = alive
                 └── absent = पञ्चत्व (only five भूत remain)
```""",
    clinical="""
**Signs of life and death**: modern death certification relies on irreversible loss of circulation, respiration and brainstem reflexes — overlapping with प्राणापान, निमेष and चेतना among the आत्मलिङ्ग.
**Consciousness assessment** (Glasgow Coma Scale: eye opening, verbal, motor responses) checks several आत्मलिङ्ग together.
The concept of आत्मा itself is philosophical (साङ्ख्य-न्याय-वेदान्त influenced) and is not tested by physiology; study it as the text's model of the knower.""",
    exam=dict(
        weight="Atma is usually a 5-mark note; आत्मलिङ्ग is a common short answer and viva.",
        long=["Describe आत्मा — nature, qualities, the knowing process through करण, and आत्मलिङ्ग."],
        short=["आत्मलिङ्ग", "परम आत्मा vs राशि पुरुष", "पञ्चत्व", "आत्मा ज्ञः — explain the mirror simile"],
        viva=["Is आत्मा सविकार or निर्विकार?", "Name four आत्मलिङ्ग.", "Why is death called पञ्चत्व?"]),
    mistakes=[
        "Writing that आत्मा itself gets diseased. Disease belongs to शरीर and सत्त्व (च. सू. १/५५); the परम आत्मा is निर्विकार.",
        "Listing आत्मलिङ्ग as 'signs of the mind'. They are signs of the self acting through mind and body.",
        "Confusing राशि पुरुष (born of मोह-इच्छा-द्वेष-कर्म) with the eternal परम आत्मा.",
    ],
    q=[
        ("चरक के अनुसार परम आत्मा", ["निर्विकार", "सविकार", "अनित्य", "हेतुज"], 0, "च. सू. १/५६"),
        ("राशि पुरुष उत्पन्न होता है", ["मोह, इच्छा, द्वेष, कर्म से", "केवल शुक्र से", "आकाश से", "काल से"], 0, "च. शा. १/५३"),
        ("आत्मलिङ्ग नहीं है", ["केश-वृद्धि", "प्राणापान", "इच्छा", "स्मृति"], 0, "च. शा. १/७०–७२"),
        ("आत्मा के चले जाने पर शरीर को कहते हैं", ["पञ्चत्व को प्राप्त", "अव्यक्त", "क्षेत्रज्ञ", "राशि पुरुष"], 0, "च. शा. १/७४"),
    ],
))

# ------------------------------------------------------------------ 16 Nidra and Swapna
KS.append(dict(
    n=16, slug="nidra-swapna", unit="y1-ks2-16", seed=3,
    title="Kriya Sharir, Chapter 16: निद्रा और स्वप्न (Sleep and dreams)",
    unit_label="Paper II · Unit 16 — Nidra & Swapna",
    glance="""
निद्रा (sleep) is one of the three उपस्तम्भ (sub-pillars) of life with आहार and ब्रह्मचर्य; happiness, nourishment, strength, potency, knowledge and life itself depend on it.
चरक: sleep comes when the mind is tired and the senses, tired too, withdraw from their objects.
सुश्रुत: हृदय is the चेतनास्थान; when तम covers it, sleep enters; तम causes sleep and सत्त्व waking.
चरक gives seven kinds of निद्रा; the one born of the night's nature (रात्रिस्वभावप्रभवा) is the भूतधात्री (nurse of all beings).
स्वप्न (dreams) are seen by a person not deeply asleep through the mind; चरक lists seven types, of which only भाविक and दोषज carry meaning.""",
    objectives=[
        "Define निद्रा and explain its mechanism according to चरक and सुश्रुत.",
        "Explain the importance of निद्रा (च. सू. २१/३६) and its place among the त्रय उपस्तम्भ.",
        "Classify निद्रा (चरक 7 types; सुश्रुत तामसी, स्वाभाविकी, वैकारिकी).",
        "Describe दिवास्वप्न — who may sleep by day, who may not, and its harms.",
        "Describe निद्रानाश and अतिनिद्रा with causes and measures; classify स्वप्न.",
    ],
    terms=[
        ("निद्रा", "sleep", "च. सू. २१/३५"),
        ("उपस्तम्भ", "sub-pillar of life (आहार, स्वप्न, ब्रह्मचर्य)", "च. सू. ११/३५"),
        ("दिवास्वप्न", "day sleep", "च. सू. २१/४१–४९"),
        ("निद्रानाश / अनिद्रा", "loss of sleep", "च. सू. २१/५५–५७"),
        ("भूतधात्री", "nurse of beings — natural night sleep", "च. सू. २१/५९"),
        ("चेतनास्थान", "seat of consciousness (हृदय)", "सु. शा. ४/३४"),
        ("स्वप्न", "dream (also used for sleep in चरक)", "च. इ. ५/४१–४४"),
        ("मनोवह स्रोतस्", "channels carrying the mind", "च. इ. ५/४१"),
    ],
    core="\n\n".join([
        """### 4.1 Importance""",
        shloka("cs11", "च. सू. ११/३५", ["त्रय उपस्तम्भा इति --- आहारः, स्वप्नो, ब्रह्मचर्यमिति;"],
               "तीन उपस्तम्भ हैं — आहार, स्वप्न (निद्रा) और ब्रह्मचर्य।", part=True),
        shloka("cs21", "च. सू. २१/३६", ["निद्रायत्तं सुखं दुःखं पुष्टिः कार्श्यं बलाबलम्।", "वृषता क्लीबता ज्ञानमज्ञानं जीवितं न च॥"],
               "सुख और दुःख, पुष्टि और कृशता, बल और अबल, वृषता (पुंस्त्व) और क्लीबता, ज्ञान और अज्ञान, जीवन और मृत्यु — [ये सब] निद्रा के अधीन हैं।"),
        shloka("cs21", "च. सू. २१/३८", ["सैव युक्ता पुनर्युङ्क्ते निद्रा देहं सुखायुषा।", "पुरुषं योगिनं सिद्ध्या सत्या बुद्धिरिवागता॥"],
               "वही निद्रा उचित रूप से ली जाए तो शरीर को सुख और आयु से जोड़ती है, जैसे योगी पुरुष को आई हुई सत्य बुद्धि सिद्धि से जोड़ती है।"),
        """### 4.2 Mechanism""",
        shloka("cs21", "च. सू. २१/३५", ["यदा तु मनसि क्लान्ते कर्मात्मानः क्लमान्विताः।", "विषयेभ्यो निवर्तन्ते तदा स्वपिति मानवः॥"],
               "जब मन थक जाता है और कर्मेन्द्रियाँ-ज्ञानेन्द्रियाँ (कर्मात्मा) भी थकान से युक्त होकर विषयों से हट जाती हैं, तब मनुष्य सोता है।"),
        shloka("ssha4", "सु. शा. ४/३४–३५", ["हृदयं चेतनास्थानमुक्तं सुश्रुत देहिनाम्", "तमोभिभूते तस्मिंस्तु निद्रा विशति देहिनम्",
                                             "निद्रा हेतुस्तमः सत्त्वं बोधने हेतुरुच्यते", "स्वभाव एव वा हेतुर्गरीयान् परिकीर्त्यते"],
               "हे सुश्रुत! प्राणियों का हृदय चेतना का स्थान कहा गया है; उसके तम से आच्छादित होने पर निद्रा प्राणी में प्रवेश करती है। निद्रा का हेतु तम है और जागने का हेतु सत्त्व कहा जाता है; अथवा स्वभाव ही सबसे बड़ा हेतु कहा गया है।"),
        box("key", "चरक: tired मन + tired इन्द्रिय withdraw → sleep. सुश्रुत: तम covers हृदय (चेतनास्थान) → sleep; सत्त्व → waking; स्वभाव is the strongest cause. Both make sleep a state of the mind, with कफ and तम as its bodily and mental drivers."),
        """### 4.3 Types of निद्रा""",
        shloka("cs21", "च. सू. २१/५८–५९", ["तमोभवा श्लेष्मसमुद्भवा च मनःशरीरश्रमसम्भवा च।", "आगन्तुकी व्याध्यनुवर्तिनी च रात्रिस्वभावप्रभवा च निद्रा॥",
                                             "रात्रिस्वभावप्रभवा मता या तां भूतधात्रीं प्रवदन्ति तज्ज्ञाः।", "तमोभवामाहुरघस्य मूलं शेषाः पुनर्व्याधिषु निर्दिशन्ति॥"],
               "निद्रा [सात प्रकार की है] — तम से उत्पन्न, श्लेष्मा से उत्पन्न, मन के श्रम से, शरीर के श्रम से, आगन्तुकी, व्याधि के साथ आने वाली, और रात्रि के स्वभाव से उत्पन्न। जो रात्रि-स्वभाव से उत्पन्न मानी गई है, उसे जानकार भूतधात्री कहते हैं; तम से उत्पन्न को पाप का मूल कहते हैं, और शेष [निद्राओं] को व्याधियों में गिनते हैं।"),
        """| चरक (च. सू. २१/५८) | सुश्रुत (सु. शा. ४/३३) |
|---|---|
| तमोभवा, श्लेष्मसमुद्भवा, मनःश्रमसम्भवा, शरीरश्रमसम्भवा, आगन्तुकी, व्याध्यनुवर्तिनी, रात्रिस्वभावप्रभवा (7; मनः- and शरीर-श्रम counted separately) | तामसी (तम-dominant, at प्रलय), स्वाभाविकी (natural), वैकारिकी (from disease) |""",
        shloka("sgp6", "शा. पू. ६/२४", ["तमः कफाभ्यां निद्रा स्यान्मूर्च्छा पित्ततमोभवा"],
               "तम और कफ से निद्रा होती है; मूर्च्छा पित्त और तम से।", part=True),
        """### 4.4 दिवास्वप्न (day sleep)
**Allowed in all seasons** (च. सू. २१/३९–४२) for those exhausted by singing, study, wine, sex, physical work, load or walking; those with indigestion, injury, wasting; the old, children, the weak; patients of तृष्णा, अतिसार, शूल, श्वास, हिक्का; the emaciated, fallen, injured, insane; those tired by travel or night-waking; those overcome by anger, grief or fear; and those habituated to day sleep. In them it restores धातुसाम्य and strength.
**Allowed for all in ग्रीष्म** (२१/४३), as nights are short and वात rises from आदान-रूक्षता.""",
        shloka("cs21", "च. सू. २१/४४–४५", ["ग्रीष्मवर्ज्येषु कालेषु दिवास्वप्नात् प्रकुप्यतः।", "श्लेष्मपित्ते दिवास्वप्नस्तस्मात्तेषु न शस्यते॥",
                                             "मेदस्विनः स्नेहनित्याः श्लेष्मलाः श्लेष्मरोगिणः।", "दूषीविषार्ताश्च दिवा न शयीरन् कदाचन॥"],
               "ग्रीष्म के अतिरिक्त ऋतुओं में दिन में सोने से कफ और पित्त कुपित होते हैं, इसलिए उनमें दिवास्वप्न प्रशस्त नहीं। मेदस्वी, नित्य स्नेह सेवन करने वाले, श्लेष्मल प्रकृति वाले, कफ रोगी और दूषीविष से पीड़ित — इन्हें दिन में कभी नहीं सोना चाहिए।"),
        """**Harms of improper day sleep** (२१/४६–४९): हलीमक, शिरःशूल, स्तैमित्य, गुरुगात्रता, अङ्गमर्द, अग्निनाश, हृदय-प्रलेप, शोफ, अरोचक, हृल्लास, पीनस, अर्धावभेदक, कोठ, पिडका, कण्डू, तन्द्रा, कास, गलरोग, स्मृति-बुद्धि-प्रमोह, स्रोतोरोध, ज्वर, इन्द्रिय-असामर्थ्य.""",
        shloka("cs21", "च. सू. २१/५०", ["रात्रौ जागरणं रूक्षं स्निग्धं प्रस्वपनं दिवा।", "अरूक्षमनभिष्यन्दि त्वासीनप्रचलायितम्॥"],
               "रात में जागना रूक्ष [करता] है, दिन में सोना स्निग्ध [करता] है, और बैठे-बैठे झपकी लेना न रूक्ष है न अभिष्यन्दी।"),
        """### 4.5 निद्रानाश and अतिनिद्रा
**Measures that bring sleep** (२१/५२–५४): अभ्यङ्ग, उत्सादन, स्नान; ग्राम्य-आनूप-औदक मांसरस; शालि अन्न with दधि, क्षीर; स्नेह, मद्य; pleasant smells and sounds, संवाहन; अक्षि-तर्पण, शिरो-लेप and मुख-लेप; a well-spread bed, comfortable house and proper time.
**Measures that check excess sleep** (२१/५५–५६): कायविरेचन, शिरोविरेचन, वमन, fear, worry, anger, धूम, व्यायाम, रक्तमोक्षण, उपवास, uncomfortable bed, सत्त्व-औदार्य and conquest of तम — these, in excess, are also the causes of निद्रानाश, together with कार्य, काल, विकार, प्रकृति and वायु (२१/५७).""",
        """### 4.6 स्वप्न (dreams)""",
        shloka("ci5", "च. इ. ५/४१–४३", ["मनोवहानां पूर्णत्वाद्दोषैरतिबलैस्त्रिभिः", "स्रोतसां दारुणान् स्वप्नान् काले पश्यति दारुणे",
                                         "नातिप्रसुप्तः पुरुषः सफलानफलांस्तथा", "इन्द्रियेशेन मनसा स्वप्नान् पश्यत्यनेकधा",
                                         "दृष्टं श्रुतानुभूतं च प्रार्थितं कल्पितं तथा", "भाविकं दोषजं चैव स्वप्नं सप्तविधं विदुः"],
               "तीनों अति-बलवान् दोषों से मनोवह स्रोतों के भर जाने पर [व्यक्ति] दारुण समय में दारुण स्वप्न देखता है। जो पुरुष बहुत गहरी नींद में नहीं है, वह इन्द्रियों के स्वामी मन से फलवान् और निष्फल अनेक प्रकार के स्वप्न देखता है। दृष्ट, श्रुत, अनुभूत, प्रार्थित, कल्पित, भाविक और दोषज — स्वप्न सात प्रकार का माना गया है।"),
        shloka("ci5", "च. इ. ५/४४", ["तत्र पञ्चविधं पूर्वमफलं भिषगादिशेत्", "दिवास्वप्नमतिह्रस्वमतिदीर्घं च बुद्धिमान्"],
               "उनमें पहले पाँच प्रकार के स्वप्न, दिन में देखा स्वप्न, बहुत छोटा और बहुत लम्बा स्वप्न — इन्हें बुद्धिमान् वैद्य निष्फल बताए।"),
        shloka("ssha4", "सु. शा. ४/३६", ["पूर्वदेहानुभूतांस्तु भूतात्मा स्वपतः प्रभुः", "रजोयुक्तेन मनसा गृह्णात्यर्थाञ् शुभाशुभान्"],
               "सोते हुए व्यक्ति का प्रभु भूतात्मा रज से युक्त मन के द्वारा पूर्व देह में अनुभव किए हुए शुभ-अशुभ विषयों को ग्रहण करता है।"),
        box("mem", "Seven dreams **दृ-श्रु-अनु-प्रा-क-भा-दो**; first five अफल, only **भाविक** (prophetic) and **दोषज** (from दोष) have फल."),
    ]),
    infographic="""
```
   मन क्लान्त + इन्द्रिय withdraw (चरक)      तम covers हृदय (सुश्रुत)
                     └───────────► निद्रा ◄──────────┘        सत्त्व → जागरण
   7 types (चरक): तम · श्लेष्म · मनःश्रम · शरीरश्रम · आगन्तुकी · व्याधि · रात्रिस्वभाव (= भूतधात्री)
   दिवास्वप्न: ✔ ग्रीष्म, exhausted, old, young, weak   ✘ मेदस्वी, श्लेष्मल, कफ रोगी, दूषीविष
   स्वप्न (7): दृष्ट श्रुत अनुभूत प्रार्थित कल्पित | भाविक दोषज  ← only these two have फल
```""",
    clinical="""
**Sleep physiology**: NREM (stages N1–N3) and REM cycles of about 90 minutes; sleep is driven by the homeostatic sleep pressure (adenosine — parallel to श्रम-जन्य निद्रा) and the circadian clock in the suprachiasmatic nucleus with melatonin at night (parallel to रात्रिस्वभावप्रभवा).
**Dreams** occur mostly in REM; vivid dreams in fever, drug use or sleep deprivation parallel दोषज स्वप्न.
**Sleep and health**: short sleep is linked with obesity, diabetes, hypertension, poor immunity and impaired memory — echoing निद्रायत्तं सुखं दुःखं…
**Day sleep**: long daytime naps are associated with metabolic risk in several cohort studies, while a short afternoon nap may help — consistent with the classical limits (verify with current evidence before advising).""",
    exam=dict(
        weight="Nidra is one of the commonest 10-mark questions in Kriya Sharir Paper II; दिवास्वप्न and स्वप्न types are frequent short notes and MCQs.",
        long=["Define निद्रा. Describe its mechanism, types and importance according to चरक and सुश्रुत.",
              "Describe दिवास्वप्न — indications, contra-indications and harms; add निद्रानाश and its management."],
        short=["भूतधात्री निद्रा", "स्वप्न भेद", "Mechanism of निद्रा (च. सू. २१/३५)", "त्रय उपस्तम्भ"],
        viva=["Which निद्रा is called भूतधात्री?", "In which season is day sleep allowed for all?",
              "What is the चेतनास्थान according to सुश्रुत?", "Which two dream types are फलवान्?"]),
    mistakes=[
        "Writing सुश्रुत's निद्रा types as seven. सुश्रुत gives three (तामसी, स्वाभाविकी, वैकारिकी); seven is चरक.",
        "Saying day sleep is always forbidden. It is allowed in ग्रीष्म and for the exhausted, old, young and weak.",
        "Calling all dreams prognostic. Only भाविक and दोषज carry meaning; the first five types are अफल.",
    ],
    q=[
        ("भूतधात्री निद्रा", ["रात्रिस्वभावप्रभवा", "तमोभवा", "श्लेष्मसमुद्भवा", "आगन्तुकी"], 0, "च. सू. २१/५९"),
        ("सभी के लिए दिवास्वप्न किस ऋतु में प्रशस्त", ["ग्रीष्म", "हेमन्त", "वसन्त", "वर्षा"], 0, "च. सू. २१/४३"),
        ("सुश्रुत के अनुसार चेतनास्थान", ["हृदय", "शिर", "नाभि", "वस्ति"], 0, "सु. शा. ४/३४"),
        ("फलवान् स्वप्न", ["भाविक", "दृष्ट", "श्रुत", "कल्पित"], 0, "च. इ. ५/४४"),
    ],
))
