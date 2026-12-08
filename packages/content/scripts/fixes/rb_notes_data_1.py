"""AyUG-RB notes 13-18 (Paper I: history, adharbhuta siddhanta, yantra, puta/musha, varga paribhasha, maharasa).
AaptaKosha editorial, AI-drafted (Dec 2026)."""
from rb_notes_lib import shloka, box, table

NOTES = []

# ------------------------------------------------------------------ 13 history, rasashala
NOTES.append(dict(
    n=13, units=["y2-rb1-1"], slug="itihasa-rasashala", srcs=["rrs"],
    title="रसशास्त्र और भैषज्य कल्पना का इतिहास, रसशाला (history; the classical pharmacy)",
    unit="Paper I · Unit 1 — Chronological development of Ayurvediya Aushadhi Nirmana · 5 marks · term 1",
    glance="""
रसशास्त्र (Ayurvedic iatrochemistry: mercury, minerals, metals) and भैषज्य कल्पना (Ayurvedic pharmaceutics: dosage forms) together make up आयुर्वेदीय औषधि निर्माण (drug manufacture).
Herbal dosage forms are already standard in the संहिता period (चरक, सुश्रुत); metals appear there mostly as लोह preparations, while internal use of पारद (mercury) grows in the medieval रस period (roughly 8th–16th c. CE, per standard textbooks).
नागार्जुन is remembered as the great early teacher of रसशास्त्र; रसरत्नसमुच्चय, रसार्णव, रसेन्द्रचूडामणि and later रसतरङ्गिणी are the key रस texts; शार्ङ्गधर संहिता is the first systematic text on कल्पना.
रसशाला (the classical pharmacy) is planned direction by direction — a forerunner of today's GMP plant layout.""",
    objectives=[
        "Define रसशास्त्र, भैषज्य कल्पना and रस, with the निरुक्ति of रस and सूत.",
        "Outline the chronological development (वैदिक → संहिता → रस काल → आधुनिक) with key authors and texts.",
        "Describe the plan of the classical रसशाला and its modern counterpart (teaching pharmacy, GMP unit).",
        "Distinguish रस (mercurial preparation) from रसायन (rejuvenation therapy) and list recent developments.",
    ],
    terms=[
        ("रसशास्त्र", "science of mercury, minerals and metals in therapy", "whole subject"),
        ("भैषज्य कल्पना", "science of preparing dosage forms", "whole subject"),
        ("रस", "mercury (पारद); also the mercurial preparation", "र. र. स. १/७७"),
        ("रसेन्द्र / सूत", "names of पारद — king of रस; that which gives birth to siddhi", "र. र. स. १/७८"),
        ("देहसिद्धि / लोहसिद्धि", "perfection of the body / transformation of metals", "र. र. स. १/७८"),
        ("रसशाला", "classical pharmacy-cum-laboratory", "र. र. स. ७"),
        ("रसभैरव", "the deity-form of रस installed in the रसशाला", "र. र. स. ७/३"),
        ("भेषजागार", "medicine store / dispensary", "NCISM unit 1"),
        ("रसायन", "rejuvenation therapy", "चरक चिकित्सा १"),
    ],
    core=f"""
### 4.1 What रस means

{shloka("rrs", "१/७७", ["रसनात्सर्वधातूनां रस इत्यभिधीयते", "जरारुङ्मृत्युनाशाय रस्यते वा रसो मतः"], "सब धातुओं का रसन [ग्रास / भक्षण] करने के कारण इसे 'रस' कहा जाता है; अथवा जरा, रोग और मृत्यु के नाश के लिए इसका रसन [सेवन] किया जाता है, इसलिए यह 'रस' माना गया है।")}

{shloka("rrs", "१/७८", ["रसोपरसराजत्वाद्रसेन्द्र इति कीर्तितः", "देहलोहमयीं सिद्धिं सूते सूतस्ततः स्मृतः"], "रसों और उपरसों का राजा होने से [पारद] 'रसेन्द्र' कहलाता है; देह और लोह की सिद्धि को जन्म देता [सूते] है, इसलिए 'सूत' कहा गया है।")}

{box("key", "रस ≠ रसायन. **रस** = पारद and the mercurial (and broadly mineral) preparations; **रसायन** = rejuvenation therapy. A रसौषधि can be used as रसायन, but most रस योग are disease-specific medicines. Syllabus phrase 'रस-रसायन' means the रस school's twin aim: देहसिद्धि (health, long life) and लोहसिद्धि (alchemy).")}

### 4.2 Chronological development (outline)

{table(["Period", "What happens", "Key names / texts (approximate dates as given in standard textbooks)"], [
    ["वैदिक", "herbs, gold, lead and amulets mentioned", "ऋग्वेद, अथर्ववेद"],
    ["संहिता काल", "पञ्चविध कषाय, स्नेह, आसव-अरिष्ट, अवलेह; लोह भस्म-like preparations, few mineral drugs", "चरक, सुश्रुत, काश्यप; later अष्टाङ्ग संग्रह/हृदय"],
    ["रस काल (≈ 8th–16th c.)", "पारद संस्कार, कज्जली, कूपीपक्व, पर्पटी, पोट्टली; भस्म परीक्षा", "नागार्जुन (रसरत्नाकर), रसहृदयतन्त्र, रसार्णव, रसेन्द्रचूडामणि, रसप्रकाशसुधाकर, रसरत्नसमुच्चय (वाग्भट)"],
    ["संग्रह काल", "systematic कल्पना chapters; compound formulations", "शार्ङ्गधर संहिता, चक्रदत्त, योगरत्नाकर, आयुर्वेद प्रकाश, भैषज्य रत्नावली"],
    ["आधुनिक", "standard texts, pharmacopoeia, law, GMP", "रसतरङ्गिणी (सदानन्द शर्मा), रसामृत, AFI (1978 onwards), API, D&C Act 1940, Schedule T"],
])}

{box("mem", "रस-texts chain: **नागार्जुन → रसहृदय → रसार्णव → रसेन्द्रचूडामणि → रसरत्नसमुच्चय → रसेन्द्रसारसंग्रह → आयुर्वेद प्रकाश → रसतरङ्गिणी**. कल्पना-text: **शार्ङ्गधर** (मध्यम खण्ड = कल्पना).")}

### 4.3 रसशाला — the classical pharmacy

{shloka("rrs", "७/१", ["रसशालां प्रकुर्वीत सर्वबाधाविवर्जिते", "सर्वौषधिमये देशे रम्ये कूपसमन्विते"], "रसशाला ऐसे स्थान पर बनाएँ जो सब बाधाओं से रहित हो, जहाँ सब औषधियाँ मिलती हों, जो रमणीय हो और जहाँ कुआँ [जल-स्रोत] हो।")}

{shloka("rrs", "७/३–४", ["शालायाः पूर्वदिग्भागे स्थापयेद् रसभैरवम्", "वह्निकर्माणि चाग्नेये याम्ये पाषाणकर्म च", "नैरृत्ये शस्त्रकर्माणि वारुणे क्षालनादिकम्", "शोषणं वायुकोणे च वेधकर्मोत्तरे तथा", "स्थापनं सिद्धवस्तूनां प्रकुर्याद् ईशकोणके"], "शाला के पूर्व भाग में रसभैरव की स्थापना करें; आग्नेय [दक्षिण-पूर्व] में अग्नि-कर्म, दक्षिण में पाषाण-कर्म [पीसना-कूटना]; नैऋत्य [दक्षिण-पश्चिम] में शस्त्र-कर्म [काटना], पश्चिम में धोना आदि; वायव्य [उत्तर-पश्चिम] में सुखाना, उत्तर में वेध-कर्म; और ईशान [उत्तर-पूर्व] कोण में सिद्ध [तैयार] औषधियों का भण्डारण करें।")}

{table(["Direction", "Section (classical)", "Modern GMP counterpart"], [
    ["पूर्व", "रसभैरव (worship)", "—"],
    ["आग्नेय (SE)", "वह्निकर्म — furnaces, पुट", "heating / furnace section"],
    ["दक्षिण", "पाषाणकर्म — grinding, खल्व", "grinding & mixing room"],
    ["नैऋत्य (SW)", "शस्त्रकर्म — cutting", "raw-material processing"],
    ["पश्चिम", "क्षालन — washing", "washing area"],
    ["वायव्य (NW)", "शोषण — drying", "drying room / tray dryer"],
    ["उत्तर", "वेधकर्म", "—"],
    ["ईशान (NE)", "सिद्ध वस्तु स्थापन — store of finished drugs", "finished-goods store / quarantine"],
])}

रसशाला staff (र. र. स. ७/२४–३४): the रसाचार्य (teacher), the रस वैद्य (honest, learned, compassionate), helpers (strong, clean, hard-working) and people who know drug names in every regional language — an early idea of qualified personnel, a GMP requirement today.

### 4.4 Recent developments

- Pharmacopoeial standards: AFI (formulary) and API (monographs with identity, purity, assay).
- Legal control: Drugs & Cosmetics Act 1940, Rules 1945, Schedule T (GMP), Schedule E(1) (poisonous drugs); see Note 27.
- New dosage forms from classical ones: घन वटी (extract tablets), capsules, syrups, granules, gels, ointments, effervescent tablets.
- Analytical characterisation of भस्म (XRD, SEM, ICP-MS, particle size) and safety studies.""",
    infographic="""
वैदिक → संहिता (कल्पना base) → रस काल (पारद, भस्म, पर्पटी, कूपीपक्व) → शार्ङ्गधर (कल्पना systematised) → AFI / API → D&C Act + Schedule T (GMP)
रसशाला: E रसभैरव · SE अग्नि · S पीसना · SW काटना · W धोना · NW सुखाना · N वेध · NE भण्डार""",
    clinical="""
The रसशाला plan matches modern GMP thinking: separate areas for each operation, one-way flow from raw material to finished-goods store, ventilation for furnaces, and qualified staff. Schedule T today prescribes these areas in law (see Note 27).""",
    exam=dict(
        weight="Unit 1 carries 5 marks — usually MCQs and a 5-mark short note on रसशाला or on the history of रसशास्त्र.",
        long=["Describe the chronological development of रसशास्त्र with important authors and texts."],
        short=["रसशाला निर्माण", "Contribution of नागार्जुन", "Difference between रस and रसायन", "Recent developments in Ayurvedic pharmaceutics"],
        viva=["निरुक्ति of रस?", "Why is पारद called सूत?", "Which direction of the रसशाला stores finished medicines?", "Author of रसरत्नसमुच्चय?"],
    ),
    q=[
        ("In the रसशाला, वह्निकर्म is placed in which direction?", ["आग्नेय", "ईशान", "वायव्य", "नैऋत्य"], 0, "वह्निकर्माणि चाग्नेये — र. र. स. ७/३"),
        ("Finished (सिद्ध) medicines are stored in", ["ईशान कोण", "दक्षिण", "पश्चिम", "आग्नेय"], 0, "स्थापनं सिद्धवस्तूनां … ईशकोणके — र. र. स. ७/४"),
        ("पारद is called रसेन्द्र because it is", ["king of रस and उपरस", "born from इन्द्र", "used in इन्द्रिय diseases", "the heaviest metal"], 0, "रसोपरसराजत्वाद्रसेन्द्र — र. र. स. १/७८"),
        ("Author of रसतरङ्गिणी", ["सदानन्द शर्मा", "वाग्भट", "शार्ङ्गधर", "गोविन्ददास"], 0, "20th-century standard रस text"),
    ],
    mistakes=[
        "Treating रस and रसायन as synonyms — रस is the mercurial/mineral drug, रसायन the rejuvenation therapy.",
        "Writing शार्ङ्गधर as the author of रसरत्नसमुच्चय — RRS is ascribed to वाग्भट (a later रस author, not the अष्टाङ्गहृदय वाग्भट in most textbooks).",
    ],
))

# ------------------------------------------------------------------ 14 adharbhuta siddhanta
NOTES.append(dict(
    n=14, units=["y2-rb1-3"], slug="adharbhuta-siddhanta", srcs=["sg"],
    title="आधारभूत सिद्धान्त — द्रव्य संग्रह, अनुक्त, नामकरण, मात्रा, सेवन काल (fundamental principles of drug making)",
    unit="Paper I · Unit 3 — Adharbhuta Siddhanta (application of fundamental principles) · 5 marks · term 1",
    glance="""
Good medicine starts with the right raw drug: collected from the right land, season, part and stage, fresh (with stated exceptions), and dry or fresh as the formula needs (द्विगुण rule for आर्द्र).
When a text is silent, अनुक्त rules fill the gap (time → morning, part → root, proportion → equal, vessel → earthen, liquid → water, oil → sesame).
A formulation is named after its first-listed drug; dose has no fixed rule and is fixed by काल, अग्नि, वय, बल, प्रकृति, दोष and देश.
शार्ङ्गधर gives five times for taking medicine (औषध सेवन काल) and the सवीर्यता अवधि (shelf life) of each form.""",
    objectives=[
        "Describe द्रव्य संग्रह: place, season, time of day, part and stage of collection, and places to avoid.",
        "Apply the नवीन/पुराण, आर्द्र/शुष्क (द्विगुण) and अनुक्त rules with शार्ङ्गधर references.",
        "Explain औषध नामकरण, मात्रा, सेवन काल and the योगिक द्रव्य सिद्धान्त (rational drug combination).",
        "Recall सवीर्यता अवधि (shelf life) of major dosage forms.",
    ],
    terms=[
        ("द्रव्य संग्रह", "collection of raw drugs", "शा. पू. १/५५–६१"),
        ("आर्द्र / शुष्क", "fresh / dried drug", "शा. पू. १/४६–४७"),
        ("द्विगुण", "double quantity (rule for fresh drug)", "शा. पू. १/४७"),
        ("अनुक्त", "not stated in the formula", "शा. पू. १/४८"),
        ("नामकरण", "naming of a formulation", "शा. पू. १/३६"),
        ("मात्रा", "dose", "शा. पू. १/३७"),
        ("औषध सेवन काल", "time of administration", "शा. पू. २/२–१२"),
        ("सवीर्यता अवधि", "period of retained potency (shelf life)", "शा. पू. १/५१–५३"),
        ("गणोक्त", "listed in a drug group", "शा. पू. १/५४"),
    ],
    core=f"""
### 4.1 Where and how to collect (द्रव्य संग्रह)

{shloka("sg-p1", "५७", ["आदित्यसंमुखो मौनी नमस्कृत्य शिवं हृदि", "साधारणधराद्रव्यं गृह्णीयादुत्तराश्रितम्"], "सूर्य की ओर मुख करके, मौन रहकर, हृदय में शिव को नमस्कार करके, साधारण भूमि से उत्पन्न और उत्तर दिशा में स्थित द्रव्य का संग्रह करें।")}

{shloka("sg-p1", "५८", ["वल्मीककुत्सितानूपश्मशानोषरमार्गजाः", "जन्तुवह्निहिमव्याप्ता नौषध्यः कार्यसिद्धिदाः"], "दीमक की बाँबी, गन्दी भूमि, अनूप [दलदली] भूमि, श्मशान, ऊसर भूमि और मार्ग में उगी तथा कीड़ों, अग्नि या हिम से प्रभावित औषधियाँ कार्य-सिद्धि नहीं देतीं।")}

{shloka("sg-p1", "५९", ["शरद्यखिलकार्यार्थं ग्राह्यं सरसमौषधम्", "विरेकवमनार्थं च वसन्तान्ते समाहरेत्"], "सब कार्यों के लिए रसयुक्त [ताज़ी, रस-भरी] औषधि शरद् ऋतु में ग्रहण करें; विरेचन और वमन के लिए [द्रव्य] वसन्त के अन्त में एकत्र करें।")}

{shloka("sg-p1", "६१", ["न्यग्रोधादेस्त्वचो ग्राह्याः सारः स्याद्वीजकादितः", "तालीसादेश्च पत्राणि फलं स्यात्त्रिफलादितः", "धातक्यादेश्च पुष्पाणि स्नुह्यादेः क्षीरमाहरेत्"], "न्यग्रोध आदि की त्वचा, बीजक [असन] आदि का सार, तालीस आदि के पत्र, त्रिफला आदि के फल, धातकी आदि के पुष्प और स्नुही आदि का क्षीर ग्रहण करें।")}

{table(["Factor", "Rule (शार्ङ्गधर + textbooks)"], [
    ["भूमि", "आग्नेय गुण drugs from विन्ध्य-type (आग्नेय) land, सौम्य drugs from हिमालय-type (सौम्य) land (शा. पू. १/५५)"],
    ["दिशा / भूमि", "उत्तर दिशा, साधारण भूमि; avoid बाँबी, श्मशान, ऊसर, मार्ग, दलदल"],
    ["ऋतु", "general use — शरद्; वमन-विरेचन drugs — वसन्त के अन्त में"],
    ["समय", "प्रातः, शुभ दिन; collector clean and calm (शा. पू. १/५६)"],
    ["अङ्ग", "large-rooted plants → bark; thin roots → whole root; अनुक्त अङ्ग → मूल"],
    ["अवस्था", "mature, fully grown, free from insects, fire, frost"],
    ["प्राणिज द्रव्य", "from young, healthy animals; milk, urine etc. taken fresh (textbook)"],
])}

### 4.2 नवीन, आर्द्र and the द्विगुण rule

{shloka("sg-p1", "४४", ["नवान्येव हि योज्यानि द्रव्याण्यखिलकर्मसु", "विना विडङ्गकृष्णाभ्यां गुडधान्याज्यमाक्षिकैः"], "सब कर्मों में नये द्रव्य ही प्रयोग करें — विडङ्ग, पिप्पली, गुड़, धान्य, घृत और मधु को छोड़कर [ये पुराने श्रेष्ठ होते हैं]।")}

{shloka("sg-p1", "४७", ["शुष्कं नवीनं यद् द्रव्यं योज्यं सकलकर्मसु", "आर्द्रं च द्विगुणं युंज्यादेष सर्वत्र निश्चयः"], "जो सूखा और नया द्रव्य है, वह सब कर्मों में [बताई मात्रा में] लें; आर्द्र [गीला] द्रव्य दुगुना लें — यह सर्वत्र निश्चय है।")}

Exceptions (शा. पू. १/४५–४६): गुडूची, कुटज, वासा, कूष्माण्ड, शतावरी, अश्वगन्धा, सहचर, शतपुष्पा, प्रसारिणी — always used fresh, and **not** doubled.

### 4.3 अनुक्त rules

{shloka("sg-p1", "४८", ["कालेऽनुक्ते प्रभातं स्यादङ्गेऽनुक्ते जटा भवेत्", "भागेऽनुक्ते तु साम्यं स्यात्पात्रेऽनुक्ते च मृण्मयम्", "द्रवेऽनुक्ते जलं ग्राह्यं"], "काल न कहा हो तो प्रातःकाल, अङ्ग न कहा हो तो मूल; भाग न कहा हो तो समान भाग, पात्र न कहा हो तो मिट्टी का पात्र; द्रव न कहा हो तो जल लें [और तैल न कहा हो तो तिल-तैल]।", part=True)}

{shloka("sg-p1", "४९", ["एकमप्यौषधं योगे यस्मिन्यत्पुनरुच्यते", "मानतो द्विगुणं प्रोक्तं तद् द्रव्यं तत्त्वदर्शिभिः"], "किसी योग में एक ही औषधि दोबारा कही गई हो तो तत्त्वदर्शियों ने उस द्रव्य को मात्रा में दुगुना कहा है।")}

### 4.4 Naming, dose and drug combination

{shloka("sg-p1", "३६", ["यदौषधं तु प्रथमं यस्य योगस्य कथ्यते", "तन्नाम्नैव स योगो हि कथ्यतेऽत्र विनिश्चयः"], "जिस योग में जो औषधि सबसे पहले कही गई हो, वह योग उसी के नाम से कहा जाता है — यह निश्चय है।")}

Other bases of नामकरण (textbook): main drug (वासावलेह), number of ingredients (दशमूल क्वाथ), action (ज्वराङ्कुश), therapeutic target (कुष्ठकुठार), inventor or deity (च्यवनप्राश, आनन्दभैरव), appearance (चन्द्रप्रभा), process (कूपीपक्व रस).

{shloka("sg-p1", "३७", ["स्थितिर्नास्त्येव मात्रायाः कालमग्निं वयो बलम्", "प्रकृतिं दोषदेशौ च दृष्ट्वा मात्रां प्रकल्पयेत्"], "मात्रा की कोई निश्चित स्थिति नहीं है; काल, अग्नि, वय, बल, प्रकृति, दोष और देश को देखकर मात्रा निश्चित करें।")}

{shloka("sg-p1", "५४", ["व्याधेरयुक्तं यद् द्रव्यं गणोक्तमपि तत्त्यजेत्", "अनुक्तमपि यद्युक्तं योजयेत्तत्र तद् बुधः"], "जो द्रव्य रोग के लिए उपयुक्त न हो, वह गण में कहा होने पर भी छोड़ दें; और जो उपयुक्त हो, वह न कहा होने पर भी बुद्धिमान [वैद्य] जोड़ दे।")}

{box("key", "योगिक द्रव्य सिद्धान्त: a formulation is a rational combination — a main drug for the disease, supporting drugs, drugs that correct side effects (e.g. roasted हिङ्गु, शुद्ध द्रव्य), vehicle/preservative (मधु, गुड, घृत) and अनुपान. शा. पू. १/५४ lets the physician drop or add an ingredient for the patient.")}

### 4.5 Time of administration (औषध सेवन काल)

{shloka("sg-p2", "२", ["ज्ञेयः पञ्चविधः कालो भैषज्यग्रहणे नृणाम्", "किञ्चित् सूर्योदये जाते तथा दिवसभोजने", "सायन्तने भोजने च मुहुश्चापि तथा निशि"], "मनुष्यों के औषध-सेवन का काल पाँच प्रकार का जानना चाहिए — सूर्योदय होने पर कुछ समय बाद, दिन के भोजन के साथ, सायं-भोजन के साथ, बार-बार [मुहुर्मुहुः] और रात्रि में।")}

{table(["काल (शा. पू. २)", "Used for"], [
    ["१ सूर्योदय (खाली पेट)", "पित्त-कफ उद्रेक, वमन-विरेचन, लेखन"],
    ["२ दिवस भोजन (पहले/मध्य/अन्त)", "अपान विकृति (भोजनाग्रे), समान/मन्दाग्नि (मध्ये), व्यान (अन्ते)"],
    ["३ सायं भोजन", "उदान (ग्रास-ग्रासान्तर), प्राण (भोजन के अन्त में)"],
    ["४ मुहुर्मुहुः", "तृष्णा, छर्दि, हिक्का, श्वास, गर विष"],
    ["५ निशि", "ऊर्ध्वजत्रु विकार, लेखन, बृंहण, पाचन, शमन"],
])}

सवीर्यता अवधि (शा. पू. १/५१–५३): चूर्ण २ मास; गुटिका-अवलेह १ वर्ष; घृत-तैल ४ मास+; general herb १ वर्ष; आसव, धातु and रस — better with age. Details and the 2016 AYUSH shelf-life notification: Note 1. अनुपान: Note 34.""",
    infographic="""
भूमि + दिशा → ऋतु (शरद् / वसन्तान्त) → प्रातः → सही अङ्ग → नवीन (6 exceptions पुराण) → शुष्क ×1 / आर्द्र ×2
अनुक्त: काल-प्रातः · अङ्ग-मूल · भाग-सम · पात्र-मृण्मय · द्रव-जल · तैल-तिल
सेवन काल: सूर्योदय · दिवस भोजन · सायं भोजन · मुहुर्मुहुः · निशि""",
    clinical="""
These rules map onto modern Good Agricultural and Collection Practices (GACP): correct identity, harvest season (active-constituent content changes with season), clean sites away from roads and waste (heavy metals, pesticides), proper drying and storage. Chrono-pharmacology (time-of-day dosing) parallels the सेवन काल idea; dose individualisation by age, weight and organ function parallels शा. पू. १/३७.""",
    exam=dict(
        weight="Unit 3 carries 5 marks; अनुक्त परिभाषा, द्रव्य संग्रह and औषध सेवन काल are favourite short notes and MCQs.",
        long=["Describe the principles of द्रव्य संग्रह and संरक्षण according to शार्ङ्गधर."],
        short=["अनुक्त परिभाषा", "Five औषध सेवन काल", "Rules of आर्द्र and शुष्क द्रव्य", "औषध नामकरण"],
        viva=["Which drugs are always used fresh but not doubled?", "Which six drugs are better when old?", "Default vessel when not stated?", "In which season are वमन-विरेचन drugs collected?"],
    ),
    q=[
        ("When the part is not stated (अङ्गेऽनुक्ते), take", ["मूल", "पत्र", "फल", "त्वक्"], 0, "अङ्गेऽनुक्ते जटा भवेत् — शा. पू. १/४८"),
        ("Season for collecting वमन-विरेचन drugs", ["वसन्त के अन्त में", "शरद्", "वर्षा", "हेमन्त"], 0, "विरेकवमनार्थं च वसन्तान्ते — शा. पू. १/५९"),
        ("A drug repeated in the same formula is taken", ["double", "once only", "half", "four times"], 0, "मानतो द्विगुणं — शा. पू. १/४९"),
        ("Medicine for ऊर्ध्वजत्रु विकार is given", ["निशि", "सूर्योदय", "भोजनाग्रे", "मुहुर्मुहुः"], 0, "पञ्चम काल — शा. पू. २/११"),
    ],
    mistakes=[
        "Doubling गुडूची, वासा, कूष्माण्ड etc. when fresh — शार्ङ्गधर says they are always used fresh and **not** doubled.",
        "Saying all drugs should be fresh — विडङ्ग, पिप्पली, गुड, धान्य, घृत, मधु are preferred old (शा. पू. १/४४).",
    ],
))

# ------------------------------------------------------------------ 15 yantra
NOTES.append(dict(
    n=15, units=["y2-rb1-4"], slug="yantra-upakarana", srcs=["rrs", "sg"],
    title="यन्त्र — classical apparatus and modern pharmaceutical machinery",
    unit="Paper I · Unit 4 — Yantropakaranani I (equipment and machinery) · 5 marks · term 1",
    glance="""
यन्त्र (apparatus) is named because it controls (यन्त्रण) the mobile पारद during संस्कार; the रस texts describe dozens.
Each classical यन्त्र does one physical job: boil in a liquid (दोला), steam (स्वेदनी), heat in a sand bath (वालुका), sublime or distil (पातन, विद्याधर, डमरु), triturate (खल्व), pound (उलूखल).
Modern machines do the same jobs at scale: pulveriser and ball mill for खल्व-उलूखल, steam-jacketed kettles for स्वेदन, distillation plants for अर्क, tablet and capsule machines for वटी.
Know the principle, the use and one example kalpa for each.""",
    objectives=[
        "Give the निरुक्ति of यन्त्र and the construction, principle and use of दोला, स्वेदनी, वालुका, पातन (ऊर्ध्व, अधः, तिर्यक्), विद्याधर, डमरु, कच्छप, खल्व and उलूखल यन्त्र.",
        "Correlate classical यन्त्र with modern equipment.",
        "Describe the principle and use of major machines in large-scale Ayurvedic manufacture.",
    ],
    terms=[
        ("यन्त्र", "apparatus that controls पारद", "र. र. स. ९/२"),
        ("दोलायन्त्र", "pouch hung in a boiling liquid", "र. र. स. ९/३–४"),
        ("स्वेदनी यन्त्र", "steaming apparatus", "र. र. स. ९/५"),
        ("वालुका यन्त्र", "sand bath heating a sealed glass flask", "र. र. स. ९/३५–३६"),
        ("पातन यन्त्र", "sublimation / distillation apparatus (ऊर्ध्व, अधः, तिर्यक्)", "र. र. स. ९/४७–४९"),
        ("विद्याधर यन्त्र", "two-pot upward distillation (हिङ्गुल से पारद)", "र. र. स. ९/५६"),
        ("डमरु यन्त्र", "two pots mouth-to-mouth, drum-shaped", "र. र. स. ९/५७"),
        ("कच्छप यन्त्र", "tortoise apparatus for गन्धक जारण", "शा. म. १२/२४"),
        ("खल्व", "mortar for trituration", "all रस work"),
        ("अर्क यन्त्र", "distillation still for अर्क", "अर्क कल्पना"),
    ],
    core=f"""
### 4.1 Why "यन्त्र"

{shloka("rrs", "९/२", ["स्वेदादिकर्म निर्मातुं वार्त्तिकेन्द्रैः प्रयत्नतः", "यन्त्र्यते पारदो यस्मात्तस्माद्यन्त्रमिति स्मृतम्"], "स्वेदन आदि कर्म करने के लिए श्रेष्ठ रस-वैद्य जिससे पारद को प्रयत्नपूर्वक नियन्त्रित [यन्त्रित] करते हैं, उसे 'यन्त्र' कहा गया है।")}

### 4.2 Boiling and steaming

{shloka("rrs", "९/३–४", ["द्रवद्रव्येण भाण्डस्य पूरितार्धोदकस्य च", "मुखस्योभयतो द्वारद्वयं कृत्वा प्रयत्नतः", "तयोस्तु निक्षिपेद् दण्डं तन्मध्ये रसपोटलीम्", "बद्ध्वा तु स्वेदयेदेतद्दोलायन्त्रमिति स्मृतम्"], "पात्र को आधा द्रव-द्रव्य से भरकर, उसके मुख के दोनों ओर दो छेद करें; उनमें डण्डा डालकर उसके बीच में रस की पोटली बाँधकर स्वेदन करें — इसे दोलायन्त्र कहते हैं।")}

{shloka("rrs", "९/५", ["साम्बुस्थालीमुखे बद्धवस्त्रे पाक्यं निवेशयेत्", "पिधाय पच्यते यत्र स्वेदनीयन्त्रमुच्यते"], "जलयुक्त स्थाली के मुख पर बँधे वस्त्र पर पकाने योग्य द्रव्य रखकर, ढककर जहाँ पकाया जाए, उसे स्वेदनी यन्त्र कहते हैं।")}

### 4.3 Sand bath, sublimation and distillation

{shloka("rrs", "९/३६", ["पञ्चाढवालुकापूर्णभाण्डे निक्षिप्य यत्नतः", "पच्यते रसगोलाद्यं वालुकायन्त्रम् ईरितम्"], "बालू से भरे पात्र में रस-गोला आदि रखकर यत्नपूर्वक जहाँ पकाया जाए, उसे वालुका यन्त्र कहा गया है।")}

{shloka("rrs", "९/४९", ["इतरस्मिन्घटे तोयं प्रक्षिपेत्स्वादु शीतलम्", "तिर्यक्पातनम् एतद्धि वार्त्तिकैर् अभिधीयते"], "[पारद वाले घड़े की नली जिस] दूसरे घड़े [में जाती है], उसमें स्वच्छ, शीतल जल डालें — इसे रस-वैद्य तिर्यक् पातन कहते हैं।")}

{shloka("rrs", "९/५६", ["स्थालिकोपरि विन्यस्य स्थालीं सम्यङ् निरुध्य च", "ऊर्ध्वस्थाल्यां जलं क्षिप्त्वा वह्निं प्रज्वालयेद् अधः", "एतद् विद्याधरं यन्त्रं हिङ्गुलाकृष्टिहेतवे"], "एक स्थाली के ऊपर दूसरी स्थाली रखकर भली-भाँति सन्धि बन्द करें; ऊपर की स्थाली में जल डालकर नीचे अग्नि जलाएँ — यह विद्याधर यन्त्र है, हिङ्गुल से [पारद] निकालने के लिए।")}

{shloka("rrs", "९/५७", ["यन्त्रस्थाल्युपरि स्थालीं न्युब्जां दत्त्वा निरुन्धयेत्", "यन्त्रं डमरुकाख्यं तद्रसभस्मकृते हितम्"], "यन्त्र की स्थाली के ऊपर दूसरी स्थाली उलटी रखकर [सन्धि] बन्द करें — यह डमरुक यन्त्र है, रस-भस्म बनाने के लिए हितकर।")}

{shloka("sg-m12", "२४", ["अथ कच्छपयन्त्रेण गन्धजारणमुच्यते मृत्कुण्डे निक्षिपेत्तोयं तन्मध्ये च शरावकम्"], "अब कच्छप यन्त्र से गन्धक-जारण कहा जाता है — मिट्टी के कुण्ड में जल भरें और उसके बीच में शराव रखें…", part=True)}

{table(["यन्त्र", "Principle", "Use (example)", "Modern parallel"], [
    ["दोला", "wet heat, extraction into liquid", "पारद स्वेदन, विष/कुचला शोधन", "jacketed kettle, Soxhlet idea"],
    ["स्वेदनी", "steam", "शिलाजतु / गुग्गुलु शोधन", "steam bath, autoclave"],
    ["वालुका", "uniform indirect heat", "कूपीपक्व रस (रससिन्दूर)", "sand bath, electric kupi furnace"],
    ["ऊर्ध्वपातन / डमरु / विद्याधर", "sublimation, condensation on cooled top", "पारद शोधन, हिङ्गुलोत्थ पारद, रसकर्पूर", "sublimation apparatus"],
    ["अधःपातन", "downward distillation", "पारद पातन", "—"],
    ["तिर्यक्पातन", "sideways distillation into cold water", "पारद पातन", "distillation with condenser"],
    ["कच्छप", "slow जारण on water-cooled bed", "गन्धक जारण", "—"],
    ["खल्व (तप्त, साधारण)", "trituration, attrition", "कज्जली, भावना, मर्दन", "end-runner, ball mill"],
    ["उलूखल", "pounding (impact)", "कूटना, कल्क", "pulveriser, disintegrator"],
    ["पाताल यन्त्र", "downward distillation of oils", "भल्लातक तैल, ज्योतिष्मती तैल", "destructive distillation"],
    ["अर्क यन्त्र", "steam distillation", "अर्क", "distillation plant"],
    ["दर्विका / पालिका", "ladle / small iron cup", "गन्धक/बलि जारण", "—"],
    ["कूपी", "sealed glass flask", "कूपीपक्व रसायन", "borosilicate flask"],
])}

### 4.4 Modern machinery (large-scale production)

{table(["Machine", "Working principle", "Used for"], [
    ["Pulveriser / hammer mill", "impact of rotating hammers + screen", "coarse to fine चूर्ण"],
    ["Disintegrator", "high-speed impact", "dried herbs"],
    ["Ball mill", "impact + attrition of balls in a rotating drum (works below critical speed)", "fine powders, भस्म levigation"],
    ["End-runner mill", "rotating pestle in a rotating mortar (attrition + shear)", "मर्दन, कज्जली, भावना"],
    ["Edge-runner mill", "heavy stone wheels rolling on a bed (crushing + shear)", "कल्क, wet grinding, guggulu mass"],
    ["Mechanical sifter / sieves", "vibration through mesh (mesh number = openings per inch)", "चूर्ण grading (e.g. #80–#100)"],
    ["Powder mixer (double-cone, V, ribbon)", "tumbling / convective mixing", "चूर्ण, granule blends"],
    ["Granulator (oscillating, rapid-mixer)", "wet mass forced through mesh", "granules for tablets"],
    ["Tray dryer / fluid-bed dryer", "hot air", "granules, herbs"],
    ["Tablet compression machine (single / rotary)", "punch-and-die compression", "वटी"],
    ["Pill-making machine", "extrusion + rounding", "गुटिका"],
    ["Coating / polishing pan", "rotating pan with spray", "coated वटी"],
    ["Capsule filling machine", "dosator / tamping", "चूर्ण, घन capsules"],
    ["Ointment mixer, tube filler", "planetary mixing; filling and crimping", "मलहर"],
    ["Liquid filling, strip/pouch packing", "volumetric filling; heat sealing", "आसव, क्वाथ, चूर्ण sachets"],
    ["Distillation plant", "steam distillation + condenser", "अर्क"],
    ["Pyrometer", "thermocouple temperature reading", "पुट / furnace temperature"],
])}""",
    infographic="""
द्रव में पकाना → दोला · भाप → स्वेदनी · बालू-ताप → वालुका · ऊपर उड़ाना → ऊर्ध्वपातन / डमरु / विद्याधर · तिरछा आसवन → तिर्यक्पातन · घोटना → खल्व · कूटना → उलूखल
Modern: खल्व → end-runner / ball mill · उलूखल → pulveriser · अर्क यन्त्र → distillation plant · वटी हाथ से → tablet press""",
    clinical="""
Mechanisation improves uniformity and hygiene but can change the product: a ball mill gives finer particles than hand trituration, and high-speed mills heat the powder (loss of volatile oils). Processes are validated (time, speed, temperature) so the machine-made product matches the classical सिद्धि लक्षण.""",
    exam=dict(
        weight="Unit 4 carries 5 marks; दोला, वालुका and the three पातन यन्त्र are common short notes; machine-to-use matching appears as MCQs.",
        long=["Describe पातन यन्त्र (ऊर्ध्व, अधः, तिर्यक्) with diagrams and uses."],
        short=["दोला यन्त्र", "वालुका यन्त्र", "विद्याधर यन्त्र", "Ball mill vs end-runner"],
        viva=["निरुक्ति of यन्त्र?", "Which यन्त्र for कूपीपक्व रस?", "Which machine replaces the खल्व?", "What is a mesh number?"],
    ),
    q=[
        ("Apparatus in which a drug pouch hangs from a rod in a boiling liquid", ["दोला यन्त्र", "डमरु यन्त्र", "वालुका यन्त्र", "पातन यन्त्र"], 0, "र. र. स. ९/३–४"),
        ("विद्याधर यन्त्र is used for", ["हिङ्गुल से पारद निकालना", "गन्धक जारण", "चूर्ण छानना", "अर्क निकालना"], 0, "हिङ्गुलाकृष्टिहेतवे — र. र. स. ९/५६"),
        ("Machine based on a rotating pestle in a rotating mortar", ["End-runner", "Edge-runner", "Hammer mill", "Fluid-bed dryer"], 0, "attrition and shear — like खल्व"),
        ("कच्छप यन्त्र is used for", ["गन्धक जारण", "पारद स्वेदन", "क्वाथ", "भस्म परीक्षा"], 0, "शा. म. १२/२४"),
    ],
    mistakes=[
        "Mixing up डमरु (two pots mouth-to-mouth, used for रसभस्म / sublimation) with दोला (pouch in a liquid).",
        "Writing that a ball mill works above critical speed — at or above critical speed the balls cling to the wall and grinding stops.",
    ],
))

# ------------------------------------------------------------------ 16 puta, musha, koshthi
NOTES.append(dict(
    n=16, units=["y2-rb1-5"], slug="puta-musha-koshthi", srcs=["rrs"],
    title="पुट, मूषा, कोष्ठी and heating devices (measured heat, crucibles, furnaces)",
    unit="Paper I · Unit 5 — Yantropakaranani II (equipment, fuel and heating devices) · 5 marks · term 1",
    glance="""
पुट is a measured quantity of heat: the रस texts define it as the standard that tells how much पाक a drug needs — neither less nor more.
Classical पुट are named by pit size or number of cow-dung cakes (उपल): महा, गज, वराह, कुक्कुट, कपोत, लावक, गोवर, भाण्ड, वालुका, भूधर; चन्द्र and सूर्य पुट use moonlight and sunlight.
मूषा (crucible) "steals away the impurities"; कोष्ठी is a furnace for melting and सत्त्वपातन.
Today electric muffle furnaces reproduce पुट with controlled, recordable temperature.""",
    objectives=[
        "Define पुट and explain its purpose; describe महा, गज, वराह, कुक्कुट, कपोत, लावक, गोवर, भाण्ड, वालुका, भूधर, चन्द्र and सूर्य पुट.",
        "Define मूषा with its निरुक्ति, materials and types; describe मुद्रा and सन्धिबन्धन.",
        "Describe कोष्ठी (अङ्गार, पाताल, गार), चुल्लिका and the fuels; compare with modern heating devices.",
    ],
    terms=[
        ("पुट", "measured heating cycle", "र. र. स. १०/४७"),
        ("उपल / वनोपल / गोमयोपल", "dried cow-dung cake (fuel unit)", "र. र. स. १०/५२, ५७"),
        ("राजहस्त / अरत्नि / वितस्ति", "units of pit size (≈ hand-lengths)", "र. र. स. १०/५३–५६"),
        ("मूषा", "crucible", "र. र. स. १०/२"),
        ("शराव सम्पुट", "two earthen saucers sealed together", "मारण"),
        ("मुद्रा / सन्धिबन्धन", "seal of the joint (clay + cloth)", "र. र. स. १०/५"),
        ("कोष्ठी", "furnace", "र. र. स. १०/३८–४६"),
        ("स्वाङ्गशीत", "cooled by itself inside the fire", "र. र. स. ८/६०"),
        ("भस्त्रिका / वङ्कनाल", "bellows / bent blowpipe", "र. र. स. १०/४५"),
    ],
    core=f"""
### 4.1 पुट — definition and purpose

{shloka("rrs", "१०/४७", ["रसादिद्रव्यपाकानां प्रमाणज्ञापनं पुटम्", "नेष्टो न्यूनाधिकः पाकः सुपाकं हितम् औषधम्"], "रस आदि द्रव्यों के पाक का प्रमाण बताने वाला 'पुट' है; न्यून या अधिक पाक इष्ट नहीं — भली-भाँति पका औषध ही हितकर है।")}

{shloka("rrs", "१०/४८", ["लोहादेरपुनर्भावो गुणाधिक्यं ततो ऽग्रता", "अनप्सु मज्जनं रेखापूर्णता पुटतो भवेत्"], "पुट से लोह आदि का अपुनर्भव [फिर धातु न बनना], गुणों की अधिकता, श्रेष्ठता, जल में न डूबना [वारितर] और रेखापूर्णता होती है।")}

### 4.2 Types of पुट

{shloka("rrs", "१०/५३–५४", ["राजहस्तप्रमाणेन चतुरस्रं च निम्नकम्", "पूर्णं चोपलसाठीभिः कण्ठावध्यथ विन्यसेत्", "विन्यसेत्कुमुदीं तत्र पुटनद्रव्यपूरिताम्", "पूर्णच्छगणतो ऽर्धानि गिरिण्डानि विनिक्षिपेत्", "एतद्गजपुटं प्रोक्तं महागुणविधायकम्"], "एक राजहस्त लम्बा-चौड़ा-गहरा चौकोर गड्ढा उपलों से कण्ठ तक भरें; उस पर पुट-द्रव्य से भरी कुमुदी [मूषा/सम्पुट] रखें और ऊपर [पूरे गड्ढे के] आधे उपले डालें — यह गजपुट है, महान् गुण देने वाला।")}

{shloka("rrs", "१०/५६–५७", ["पुटं भूमितले तत्तद्वितस्तिद्वितयोच्छ्रेयम्", "तावच्च तलविस्तीर्णं तत्स्यात्कुक्कुटकं पुटम्", "यत्पुटं दीयते भूमावष्टसंख्यैर् वनोपलैः", "बद्ध्वा सूतार्कभस्मार्थं कपोतपुटमुच्यते"], "भूमि पर दो वितस्ति ऊँचा और उतना ही चौड़ा पुट कुक्कुट पुट है। भूमि पर आठ वनोपलों से जो पुट दिया जाए, वह कपोत पुट कहलाता है — पारद और ताम्र की भस्म के लिए।")}

{shloka("rrs", "१०/६२", ["वह्निमित्राः क्षितौ सम्यङ्निखन्याद्द्वयंगुलादधः", "उपरिष्टात्पुटं यत्र पुटं तद् भूधराह्वयम्"], "जहाँ मूषा को भूमि में दो अङ्गुल नीचे गाड़कर ऊपर पुट दिया जाए, वह भूधर पुट है।")}

{table(["पुट", "Size / fuel (र. र. स. १०)", "Heat", "Typical use"], [
    ["महापुट", "pit 2 हस्त deep and wide; 1000 उपल below, 500 above (१०/५१–५२)", "highest", "hard minerals, अभ्रक, वज्र"],
    ["गजपुट", "pit 1 राजहस्त cube, filled with उपल, half as much on top (१०/५३–५४)", "very high", "लोह, ताम्र, अभ्रक, स्वर्णमाक्षिक भस्म"],
    ["वराहपुट", "pit of 1 अरत्नि (१०/५५)", "high", "metals"],
    ["कुक्कुटपुट", "on ground, 2 वितस्ति high and wide (१०/५६)", "moderate", "नाग, वङ्ग, यशद"],
    ["कपोतपुट", "8 वनोपल on ground (१०/५७)", "mild", "पारद, ताम्र-type soft drugs"],
    ["लावकपुट", "16 तुष-पल / small गोवर heap above (१०/६३)", "very mild", "very soft drugs"],
    ["गोवर पुट", "dried cow-dung powder or husk (१०/५९)", "mild", "रस भस्म"],
    ["भाण्ड पुट", "big pot filled with husk (१०/६०)", "mild, slow", "soft drugs"],
    ["वालुका पुट", "crucible covered with hot sand (१०/६१)", "mild, uniform", "रस योग"],
    ["भूधर पुट", "crucible buried 2 अङ्गुल, fire above (१०/६२)", "mild", "पारद भस्म, हिङ्गुल"],
    ["चन्द्र / सूर्य पुट", "exposure to moonlight / sunlight (textbook)", "—", "भावना drying, मृदु द्रव्य"],
])}

{box("key", "No पुट size stated? र. र. स. १०/६४: choose the पुट from the strength or weakness of the drug being processed (साध्यद्रव्यबलाबलात्). Hard metals need गज/महा पुट; soft metals and पारद need कुक्कुट/कपोत/भूधर.")}

### 4.3 मूषा (crucible)

{shloka("rrs", "१०/२", ["मुष्णाति दोषान् मूषा या सा मूषेति निगद्यते"], "जो [द्रव्य के] दोषों को हर लेती [मुष्णाति] है, उसे मूषा कहते हैं।")}

Synonyms (र. र. स. १०/१): क्रौञ्चिका, कुमुदी, करहाटिका, पाचनी, वह्निमित्रा. Material (१०/३, ६–९): clay (पाण्डुर, sandy, fire-resistant; else वल्मीक or कुम्हार की मिट्टी) mixed with burnt husk, hemp fibre, horse dung, iron rust and charcoal; or iron. Types (textbook): सामान्य, वज्र (सत्त्वपातन, १०/९), योग, गोस्तनी, वर्त, मल्ल, पक्व, वृन्ताक, अन्ध, विड मूषा. Modern: silica, porcelain and graphite crucibles.

मुद्रा and सन्धिबन्धन: the joint of a शराव सम्पुट or कूपी mouth is sealed with clay-smeared cloth (कपड़मिट्टी, usually 3–7 layers) and dried, so no vapour escapes.

### 4.4 कोष्ठी, fuels and modern devices

{shloka("rrs", "१०/४६", ["कोष्ठी सिद्धरसादीनां विधानाय विधीयते", "द्वादशाङ्गुलकोत्सेधा सा बुध्ने चतुरङ्गुला", "तिर्यक्प्रधमनास्या च मृदुद्रव्यविशोधिनी"], "सिद्ध रस आदि बनाने के लिए कोष्ठी बनाई जाती है — बारह अङ्गुल ऊँची, तल में चार अङ्गुल, तिरछे धौंकने के मुख वाली; यह मृदु द्रव्यों का शोधन करती है।")}

{table(["Group", "Items"], [
    ["Classical furnaces", "अङ्गार कोष्ठी (सत्त्वपातन of hard minerals, १०/३८), पाताल कोष्ठी (मृदु द्रव्य, १०/४२), गार कोष्ठी (१०/४४), चुल्लिका (hearth), सत्त्वपातन भ्राष्ट्री"],
    ["Solid fuel", "काष्ठ, कोयला (wood / stone coal), उपल (cow-dung cakes), तुष, शकृत्, धान्य (indirect)"],
    ["Liquid media", "जल / steam, तैल (oil bath)"],
    ["Indirect heat", "धान्यराशि (buried in grain heap), भूगर्भ स्थापन (buried in earth)"],
    ["Modern", "gas stove, hot plate, heating mantle, induction stove, hot-air oven, muffle furnace (horizontal / vertical, PID-controlled), electric कूपी furnace, pyrometer"],
])}""",
    infographic="""
ताप ↑ : लावक < कपोत < कुक्कुट < वराह < गज < महा
सम्पुट → कपड़मिट्टी मुद्रा → सुखाना → पुट → स्वाङ्गशीत → मर्दन → अगला पुट
मूषा = दोष हरने वाली · कोष्ठी = भट्ठी · आज: muffle furnace + pyrometer""",
    clinical="""
Studies that record the temperature inside classical पुट report wide ranges (several hundred to around a thousand °C for गजपुट, depending on fuel and weather), which is why modern pharmacies shift to electric muffle furnaces with a temperature–time programme. The end-point is still checked with भस्म परीक्षा (रेखापूर्णता, वारितर, निरुत्थ) plus XRD and particle-size data.""",
    exam=dict(
        weight="Unit 5 carries 5 marks; पुट definition, गजपुट and मूषा are standard short notes and MCQs.",
        long=["Define पुट. Describe the types of पुट with their measurements and uses."],
        short=["गजपुट", "मूषा — निरुक्ति and types", "कोष्ठी", "Muffle furnace"],
        viva=["How many उपल in कपोत पुट?", "Which पुट buries the crucible in the earth?", "What is स्वाङ्गशीत?", "निरुक्ति of मूषा?"],
    ),
    q=[
        ("Number of वनोपल in कपोत पुट", ["8", "16", "100", "1000"], 0, "अष्टसंख्यैर् वनोपलैः — र. र. स. १०/५७"),
        ("Pit of one राजहस्त filled with उपल is", ["गजपुट", "कुक्कुटपुट", "लावकपुट", "भूधरपुट"], 0, "र. र. स. १०/५३–५४"),
        ("मूषा is so called because it", ["removes impurities", "is made of clay", "melts metals", "is round"], 0, "मुष्णाति दोषान् — र. र. स. १०/२"),
        ("Crucible buried 2 अङ्गुल under the ground with fire above", ["भूधर पुट", "वालुका पुट", "भाण्ड पुट", "गोवर पुट"], 0, "र. र. स. १०/६२"),
    ],
    mistakes=[
        "Reversing the heat order — कपोत (8 उपल) is mild, गजपुट is strong; soft metals burn off or fuse in too strong a पुट.",
        "Opening the सम्पुट while hot — the classical rule is स्वाङ्गशीत: let it cool inside the fire.",
    ],
))

# ------------------------------------------------------------------ 17 varga paribhasha
NOTES.append(dict(
    n=17, units=["y2-rb1-2"], slug="rasa-varga-paribhasha", srcs=["rrs", "sg"],
    title="द्रव्य / वर्ग परिभाषा — महारस, उपरस, साधारण रस, धातु, उपधातु, रत्न, सुधा, विष-उपविष",
    unit="Paper I · Unit 2 — Paribhasha (terminology): dravya/varga paribhasha · 10 marks · term 1",
    glance="""
रसशास्त्र sorts its mineral drugs into वर्ग (groups): महारस (8), उपरस (8), साधारण रस (8), धातु/लोह, उपधातु, रत्न-उपरत्न, सुधा, सिकता, लवण, क्षार, विष-उपविष.
NCISM asks students to recite the महारस, उपरस and साधारण रस shlokas of रसरत्नसमुच्चय — all three are given below from the GRETIL text.
Group terms like कज्जली, मित्रपञ्चक and द्रावक गण recur in every process, and some drugs are सन्दिग्ध (disputed), अनुपलब्ध (not available), कृत्रिम (artificial) or have a प्रतिनिधि (substitute).
Learn each drug with its English name and chemical formula.""",
    objectives=[
        "Recite and explain the महारस, उपरस and साधारण रस वर्ग of रसरत्नसमुच्चय.",
        "List धातु, उपधातु, रत्न, उपरत्न, सुधा, सिकता, लवण, क्षार and विष-उपविष वर्ग with English names and formulae.",
        "Define कज्जली, मित्रपञ्चक, द्रावक गण.",
        "Give examples of सन्दिग्ध, अनुपलब्ध, कृत्रिम and प्रतिनिधि द्रव्य.",
    ],
    terms=[
        ("महारस", "major minerals useful in पारद work", "र. र. स. २/१"),
        ("उपरस", "secondary minerals", "र. र. स. ३/१"),
        ("साधारण रस", "general / common minerals", "र. र. स. ३/१२०–१२१"),
        ("उपधातु", "ores and compounds related to metals", "शा. म. ११/५३"),
        ("कज्जली", "black mercury sulphide made by triturating पारद with गन्धक", "र. र. स. ८/५"),
        ("रसपङ्क", "कज्जली triturated with a liquid", "र. र. स. ८/६"),
        ("मित्रपञ्चक", "five 'friendly' substances aiding fusion", "भस्म परीक्षा"),
        ("द्रावक गण", "flux group that helps melting", "सत्त्वपातन"),
        ("प्रतिनिधि", "substitute drug", "शा. म. ११/८८"),
    ],
    core=f"""
### 4.1 The three रस वर्ग (रसरत्नसमुच्चय)

{shloka("rrs", "२/१", ["अभ्रवैक्रान्तमाक्षीकविमलाद्रिजसस्यकम्", "चपलो रसकश्चेति ज्ञात्वाष्टौ संग्रहेद्रसान्"], "अभ्रक, वैक्रान्त, माक्षिक, विमल, अद्रिज [शिलाजतु], सस्यक, चपल और रसक — इन आठ को [महा]रस जानकर संग्रह करें।")}

{shloka("rrs", "३/१", ["गन्धाश्मगैरिकासीसकाङ्क्षीतालशिलाञ्जनम्", "कङ्कुष्टं चेत्युपरसाश्चाष्टौ पारदकर्मणि"], "गन्धक, गैरिक, कासीस, काङ्क्षी [फिटकरी], ताल [हरताल], शिला [मनःशिला], अञ्जन और कङ्कुष्ठ — ये आठ पारद-कर्म में उपरस हैं।")}

{shloka("rrs", "३/१२०–१२१", ["कम्पिल्लश्चपलो गौरीपाषाणो नवसारकः", "कपर्दो वह्निजारश् च गिरिसिन्दूरहिङ्गुलौ", "मोदारशृङ्गमित्यष्टौ साधारणरसाः स्मृताः", "रससिद्धकराः प्रोक्ता नागार्जुनपुरःसरैः"], "कम्पिल्लक, चपल, गौरीपाषाण, नवसादर, कपर्द [कौड़ी], वह्निजार, गिरिसिन्दूर और हिङ्गुल, तथा मृद्दारशृङ्ग — ये आठ साधारण रस कहे गए हैं; नागार्जुन आदि ने इन्हें रस-सिद्धि करने वाला कहा है।")}

{box("mem", "महारस (8): **अभ्रक · वैक्रान्त · माक्षिक · विमल · शिलाजतु · सस्यक · चपल · रसक**. उपरस (8): **गन्धक · गैरिक · कासीस · काङ्क्षी · हरताल · मनःशिला · अञ्जन · कङ्कुष्ठ**. साधारण रस (8): **कम्पिल्ल · चपल · गौरीपाषाण · नवसादर · कपर्द · वह्निजार · गिरिसिन्दूर · हिङ्गुल · मृद्दारशृङ्ग** (the GRETIL text lists nine names for 'eight' — चपल also appears among महारस; textbooks resolve this differently, see review list).")}

{table(["वर्ग", "Drug — English — chemical (approx.)"], [
    ["महारस", "अभ्रक — biotite mica K(Mg,Fe)₃AlSi₃O₁₀(OH)₂ · वैक्रान्त — tourmaline (disputed) · माक्षिक — chalcopyrite CuFeS₂ · विमल — iron pyrite FeS₂ · शिलाजतु — asphaltum (humic/fulvic matter) · सस्यक — copper sulphate CuSO₄·5H₂O · चपल — disputed (bismuth/selenium ore?) · रसक — zinc ore (calamine ZnCO₃)"],
    ["उपरस", "गन्धक — sulphur S · गैरिक — red ochre Fe₂O₃ · कासीस — green vitriol FeSO₄·7H₂O · काङ्क्षी — potash alum K₂SO₄·Al₂(SO₄)₃·24H₂O · हरताल — orpiment As₂S₃ · मनःशिला — realgar As₄S₄ · अञ्जन — stibnite Sb₂S₃ / galena PbS (by type) · कङ्कुष्ठ — disputed"],
    ["साधारण रस", "कम्पिल्लक — Mallotus philippensis glands · गौरीपाषाण — arsenic oxide As₂O₃ · नवसादर — ammonium chloride NH₄Cl · कपर्द — cowrie CaCO₃ · वह्निजार — ambergris · गिरिसिन्दूर — red oxide of mercury HgO · हिङ्गुल — cinnabar HgS · मृद्दारशृङ्ग — litharge PbO"],
])}

### 4.2 धातु, उपधातु, रत्न

{shloka("rrs", "१०/६६", ["सुवर्णं रजतं ताम्रं त्रपु सीसकम् आयसम्", "षडेतानि च लोहानि कृत्रिमौ कांस्यपित्तलौ"], "सुवर्ण, रजत, ताम्र, त्रपु [वङ्ग], सीसक [नाग] और आयस [लौह] — ये छह लोह हैं; कांस्य और पित्तल कृत्रिम [मिश्र] हैं।")}

{shloka("sg-m11", "५३", ["माक्षिकं तुत्थकाभ्रौ च नीलाञ्जनशिलालकाः", "रसकञ्चेति विज्ञेया एते सप्तोपधातवः"], "माक्षिक, तुत्थ, अभ्रक, नीलाञ्जन, मनःशिला, हरताल और रसक — ये सात उपधातु जाननी चाहिए।")}

{shloka("rrs", "४/५", ["माणिक्यमुक्ताफलविद्रुमाणि तार्क्ष्यं च पुष्पं भिदुरं च नीलम्", "गोमेदकं चाथ विदूरकं च क्रमेण रत्नानि नवग्रहाणाम्"], "माणिक्य, मुक्ताफल, विद्रुम [प्रवाल], तार्क्ष्य [पन्ना], पुष्पराग, भिदुर [वज्र], नील, गोमेद और वैदूर्य — क्रम से ये नवग्रहों के रत्न हैं।")}

{table(["वर्ग", "Members"], [
    ["धातु (शुद्ध लोह)", "स्वर्ण Au, रजत Ag, ताम्र Cu, लौह Fe (मुण्ड, तीक्ष्ण, कान्त); पूति लोह: वङ्ग Sn, नाग Pb; यशद Zn (later texts); मिश्र लोह: पित्तल (brass), कांस्य (bronze), वर्तलोह"],
    ["रत्न (9)", "माणिक्य ruby · मुक्ता pearl · प्रवाल coral · तार्क्ष्य emerald · पुष्पराग topaz · वज्र diamond · नीलम sapphire · गोमेद hessonite · वैदूर्य cat's-eye"],
    ["उपरत्न (textbook)", "वैक्रान्त, सूर्यकान्त, चन्द्रकान्त, राजावर्त (lapis lazuli), पेरोज (turquoise), स्फटिक (quartz), तृणकान्त (amber), अकीक (agate), जहरमोहरा (serpentine)"],
    ["सुधा वर्ग", "सुधा (limestone), शुक्ति, शङ्ख, कपर्द, गोदन्ती (gypsum CaSO₄·2H₂O), समुद्रफेन (cuttlefish bone), कुक्कुटाण्डत्वक्, मुक्ता-शुक्ति, प्रवाल — mostly CaCO₃"],
    ["सिकता वर्ग", "सिकता (silica SiO₂), दुग्धपाषाण (talc), व्योमाश्म (jade), कौशेयाश्म (asbestos), बदराश्म, अकीक"],
    ["लवण वर्ग", "सैन्धव, सामुद्र, विड, सौवर्चल, रोमक (पञ्च लवण), नवसादर"],
    ["क्षार वर्ग", "यवक्षार (K₂CO₃), सर्जिक्षार (Na₂CO₃), टङ्कण (borax Na₂B₄O₇·10H₂O)"],
])}

### 4.3 विष-उपविष (शार्ङ्गधर)

{shloka("sg-m12", "१८–२०", ["कालकूटो वत्सनाभः शृङ्गकश्च प्रदीपकः हालाहलो ब्रह्मपुत्रो हारिद्रः सक्तुकस्तथा", "सौराष्ट्रिक इति प्रोक्ता विषभेदा अमी नव अर्कसेहुण्डधत्तूरलाङ्गलीकरवीरकम्", "गुञ्जाऽहिफेनावित्येताः सप्तोपविषजातयः"], "कालकूट, वत्सनाभ, शृङ्गक, प्रदीपक, हालाहल, ब्रह्मपुत्र, हारिद्र, सक्तुक और सौराष्ट्रिक — ये नौ विष-भेद कहे गए हैं। अर्क, सेहुण्ड [स्नुही], धत्तूर, लाङ्गली, करवीर, गुञ्जा और अहिफेन — ये सात उपविष की जातियाँ हैं।", part=True)}

### 4.4 Group terms and special categories

{shloka("rrs", "८/५", ["धातुभिर् गन्धकाद्यैश्च निर्द्रवैर् मर्दितो रसः", "सुश्लक्ष्णः कज्जलाभो ऽसौ कज्जलीत्यभिधीयते"], "धातुओं और गन्धक आदि के साथ बिना द्रव के मर्दन किया गया पारद, जब अत्यन्त महीन और काजल-जैसा हो जाए, तो 'कज्जली' कहलाता है।")}

{shloka("sg-m11", "८८", ["वैक्रान्तं भस्मतां याति वज्रस्थाने नियोजयेत्"], "वैक्रान्त भस्म बन जाता है; इसे वज्र के स्थान पर प्रयोग करें।")}

{table(["Category", "Examples"], [
    ["मित्रपञ्चक", "घृत, मधु, गुग्गुलु, गुञ्जा, टङ्कण (textbook list; र. र. स. ८/२९ uses गुड, गुञ्जा, टङ्कण, मधु, घृत for the अपुनर्भव test)"],
    ["द्रावक गण", "fluxes such as टङ्कण, गुञ्जा, मधु, गुड, घृत, गुग्गुलु, क्षार (textbook)"],
    ["सन्दिग्ध (disputed identity)", "वैक्रान्त, चपल, रसाञ्जन, पुष्पाञ्जन, वह्निजार, गिरिसिन्दूर, कङ्कुष्ठ"],
    ["अनुपलब्ध (not available)", "रसक (classical type), सौवीराञ्जन"],
    ["कृत्रिम (artificial)", "सस्यक, गन्धक (refined), कासीस, रसाञ्जन, हिङ्गुल"],
    ["प्रतिनिधि (substitute)", "वज्र के अभाव में वैक्रान्त; स्वर्ण के अभाव में स्वर्णमाक्षिक"],
])}""",
    infographic="""
महारस 8 → उपरस 8 → साधारण रस 8 → धातु 6+2 मिश्र → उपधातु 7 (शा.) → रत्न 9 → उपरत्न → सुधा · सिकता · लवण · क्षार → विष 9 · उपविष 7
कज्जली = पारद + गन्धक, बिना द्रव, काजल-सी · द्रव के साथ = रसपङ्क""",
    clinical="""
Several classical minerals are toxic as raw ores: हरताल, मनःशिला, गौरीपाषाण (arsenic), हिङ्गुल, गिरिसिन्दूर (mercury), मृद्दारशृङ्ग (lead). They are used only after शोधन and in formulations that carry the Schedule E(1) caution ("to be taken under medical supervision"). Correct mineral identity is checked today by XRD and elemental analysis — the reason सन्दिग्ध drugs are a research topic.""",
    exam=dict(
        weight="Paribhasha (Unit 2) carries 10 marks; महारस/उपरस/साधारण रस lists with recitation, कज्जली and सन्दिग्ध द्रव्य are frequent.",
        long=["Enumerate महारस, उपरस and साधारण रस with English names and chemical formulae, quoting रसरत्नसमुच्चय."],
        short=["कज्जली and रसपङ्क", "सन्दिग्ध द्रव्य", "प्रतिनिधि द्रव्य", "नवरत्न", "विष and उपविष (शार्ङ्गधर)"],
        viva=["Name the 8 उपरस.", "Formula of मनःशिला?", "Which drug substitutes वज्र?", "What is अद्रिज?"],
    ),
    q=[
        ("Which is a महारस (RRS)?", ["अभ्रक", "गन्धक", "हिङ्गुल", "गैरिक"], 0, "र. र. स. २/१"),
        ("काङ्क्षी is", ["alum", "borax", "orpiment", "talc"], 0, "potash alum — an उपरस, र. र. स. ३/१"),
        ("Substitute for वज्र", ["वैक्रान्त", "माक्षिक", "विमल", "सस्यक"], 0, "वज्रस्थाने नियोजयेत् — शा. म. ११/८८"),
        ("कज्जली is prepared", ["without liquid", "with lemon juice", "with ghee", "with water"], 0, "निर्द्रवैर् मर्दितो रसः — र. र. स. ८/५"),
    ],
    mistakes=[
        "Putting हिङ्गुल among उपरस — in रसरत्नसमुच्चय it is a साधारण रस; गन्धक heads the उपरस.",
        "Calling शार्ङ्गधर's सात उपधातु and RRS's महारस the same list — they overlap (माक्षिक, अभ्रक, रसक) but are different classifications.",
    ],
))

# ------------------------------------------------------------------ 18 maharasa
NOTES.append(dict(
    n=18, units=["y2-rb1-8"], slug="maharasa-abhraka-makshika-shilajatu", srcs=["rrs", "sg"],
    title="महारस — अभ्रक, स्वर्णमाक्षिक, शिलाजतु (with वैक्रान्त, विमल, सस्यक, रसक in brief)",
    unit="Paper I · Unit 8 — Rasa Dravya Parichaya I (must-know drugs) · 10 marks · term 2",
    glance="""
अभ्रक (biotite mica) is the most important महारस: four varieties by colour and four by behaviour in fire — only वज्राभ्रक is used.
अभ्रक is purified by heating and quenching, made into धान्याभ्रक, then incinerated with many पुट until निश्चन्द्र (no glitter).
स्वर्णमाक्षिक (chalcopyrite) is purified by roasting with सैन्धव and lemon juice in an iron pan until red-hot; शिलाजतु (asphaltum) by dissolving, filtering and sun-drying.
Test for genuine शिलाजतु: on fire it stands like a लिङ्ग without smoke; in water it dissolves.""",
    objectives=[
        "Describe अभ्रक: varieties, grahya lakshana, शोधन, धान्याभ्रक, मारण, निश्चन्द्र परीक्षा and uses.",
        "Describe स्वर्णमाक्षिक and शिलाजतु: identification, शोधन, मारण/use, dose.",
        "Outline वैक्रान्त, विमल, सस्यक (तुत्थ) and रसक.",
    ],
    terms=[
        ("वज्राभ्रक", "the variety that does not change on heating (best)", "र. र. स. २/९"),
        ("पिनाक / नाग / मण्डूक", "faulty varieties that flake, hiss or jump in fire", "र. र. स. २/६–८"),
        ("धान्याभ्रक", "अभ्रक rubbed out of a cloth bag with paddy in काञ्जी", "र. र. स. ८/३५"),
        ("निश्चन्द्र", "without glitter (end-point of अभ्रक भस्म)", "र. र. स. २/१४"),
        ("ताप्य / माक्षिक", "chalcopyrite", "र. र. स. २/७७"),
        ("अद्रिज / शिलाधातु", "शिलाजतु — exudate of rocks", "र. र. स. २/१"),
        ("सत्त्वपातन", "extracting the metallic essence", "र. र. स. ८/३६"),
    ],
    core=f"""
### 4.1 अभ्रक (biotite mica)

{shloka("rrs", "२/५", ["पिनाकं नागमण्डूकं वज्रमित्यभ्रकं मतम्", "श्वेतादिवर्णभेदेन प्रत्येकं तच्चतुर्विधम्"], "अभ्रक पिनाक, नाग, मण्डूक और वज्र — [चार प्रकार का] माना गया है; और श्वेत आदि वर्ण-भेद से प्रत्येक चार प्रकार का है।")}

{shloka("rrs", "२/९", ["वज्राभ्रं वह्निसंतप्तं निर्मुक्ताशेषवैकृतम्", "देहलोहकरं तच्च सर्वरोगहरं परम्"], "वज्राभ्रक अग्नि में तपाने पर भी किसी विकार को प्राप्त नहीं होता; वह देह और लोह [दोनों की सिद्धि] करने वाला और सब रोगों को हरने में श्रेष्ठ है।")}

{table(["Variety in fire", "Behaviour", "Effect if used (RRS २/६–८)"], [
    ["पिनाक", "flakes apart", "मलबन्ध, death"],
    ["नाग", "hisses like a snake", "मण्डल कुष्ठ"],
    ["मण्डूक", "jumps like a frog", "अश्मरी"],
    ["वज्र", "unchanged", "best — देह-लोह सिद्धि"],
])}

Colour: श्वेत, रक्त, पीत, कृष्ण — कृष्ण वज्राभ्रक is best for medicine (र. र. स. २/११).

{shloka("sg-m11", "६०", ["कृष्णाभ्रकं धमेद्वह्नौ ततः क्षीरे विनिक्षिपेत्"], "कृष्ण अभ्रक को अग्नि में तपाकर दूध में डालें [फिर पत्र अलग करके तण्डुलीय और अम्ल द्रवों में आठ प्रहर भावना दें — इस प्रकार अभ्रक शुद्ध होता है]।", part=True)}

{shloka("sg-m11", "६१–६२", ["कृत्वा धान्याभ्रकं तत्तु शोषयित्वाऽथ मर्दयेत्", "अर्कक्षीरैर्दिनं खल्वे चक्राकारं च कारयेत्", "वेष्टयेदर्कपत्रैश्च सम्यग्गजपुटे पचेत्", "पुनर्मर्द्यं पुनः पाच्यं सप्तवारं प्रयत्नतः"], "उसका धान्याभ्रक बनाकर सुखाएँ, फिर खल्व में अर्कक्षीर के साथ एक दिन मर्दन करके चक्राकार [टिकिया] बनाएँ; अर्क-पत्रों में लपेटकर गजपुट में पकाएँ — फिर मर्दन, फिर पाक — इस प्रकार सात बार यत्नपूर्वक करें।")}

{box("key", "धान्याभ्रक (र. र. स. ८/३५): powdered अभ्रक + शालि धान्य in a cloth bag, soaked in काञ्जी and rubbed — the fine particles that come out are धान्याभ्रक. It makes मारण quicker. End-point: **निश्चन्द्र** — a भस्म with glitter (सचन्द्र) causes प्रमेह and मन्दाग्नि (र. र. स. २/१४). Dose of अभ्रक भस्म (textbook/AFI): 125–250 mg with मधु, घृत or as per disease.")}

### 4.2 स्वर्णमाक्षिक (chalcopyrite)

{shloka("sg-m11", "५४–५५", ["माक्षिकस्य त्रयो भागा भागैकं सैन्धवस्य च", "मातुलुङ्गद्रवैर्वाऽथ जम्बीरोत्थद्रवैः पचेत्", "चालयेल्लोहजे पात्रे यावत्पात्रं सुलोहितम्", "भवेत्तप्तं तु संशुद्धिं स्वर्णमाक्षिकमृच्छति"], "माक्षिक तीन भाग और सैन्धव एक भाग लेकर मातुलुङ्ग या जम्बीर के रस के साथ लोहे के पात्र में पकाएँ और चलाते रहें, जब तक पात्र तपकर भली-भाँति लाल न हो जाए — तब स्वर्णमाक्षिक शुद्ध हो जाता है।")}

{shloka("sg-m11", "५६", ["कुलत्थस्य कषायेण घृष्ट्वा तैलेन वा पुटेत्", "तक्रेण वाजमूत्रेण म्रियते स्वर्णमाक्षिकम्"], "कुलत्थ के कषाय, तैल, तक्र या अजमूत्र के साथ घोटकर पुट देने से स्वर्णमाक्षिक की भस्म बनती है।")}

Uses: पाण्डु, कामला, प्रमेह, अनिद्रा, रसायन; it is the प्रतिनिधि of स्वर्ण. Dose 125–250 mg (textbook).

### 4.3 शिलाजतु (asphaltum)

{shloka("rrs", "२/११४", ["वह्नौ क्षिप्तं भवेद्यत्तल्लिङ्गाकारमधूमकम्", "सलिले ऽथ विलीनं च तच्छुद्धं हि शिलाजतु"], "जो अग्नि में डालने पर लिङ्ग के आकार का [खड़ा] हो जाए और धुआँ न दे, तथा जल में घुल जाए — वह शुद्ध [श्रेष्ठ] शिलाजतु है।", part=True)}

{shloka("sg-m11", "९३", ["शिलाजतु समानीय ग्रीष्मतप्तशिलाच्युतम्", "गोदुग्धैस्त्रिफलाक्वाथैर्भृङ्गद्रावैश्च मर्दयेत्", "आतपे दिनमेकैकं तच्छुष्कं शुद्धतां व्रजेत्"], "ग्रीष्म में तपी शिला से बहकर निकला शिलाजतु लाकर गोदुग्ध, त्रिफला क्वाथ और भृङ्गराज रस से एक-एक दिन धूप में मर्दन करें; सूखने पर वह शुद्ध हो जाता है।")}

Types (र. र. स. २/११२–११३ and textbooks): सौवर्ण, राजत, ताम्र, लौह — लौह (black, from iron-bearing rock) is most used. Second method (शा. म. ११/९४–९८): dissolve in hot water, filter, sun-dry and skim the top layer repeatedly (सूर्यतापी शिलाजतु). Uses: प्रमेह, मेदोरोग, अश्मरी, रसायन. Dose 250–500 mg.

### 4.4 Other महारस (brief)

{table(["Drug", "Identity", "Key point"], [
    ["वैक्रान्त", "tourmaline (disputed)", "विकृन्तयति लोहानि (र. र. स. २/६१); वज्र-प्रतिनिधि; शोधन like वज्र, quenching in horse urine (शा. म. ११/८६)"],
    ["विमल", "iron pyrite FeS₂", "भावना with कर्कोटी, मेषशृङ्गी and जम्बीर रस in hot sun (शा. म. ११/५७)"],
    ["सस्यक / तुत्थ", "copper sulphate", "वामक; शोधन with cat/pigeon droppings then टङ्कण पुट (शा. म. ११/५८–५९)"],
    ["रसक", "zinc ore (calamine)", "दोला स्वेदन in human or cow urine for 7 days (शा. म. ११/७६); यशद source"],
    ["चपल", "disputed (bismuth / selenium ore?)", "rarely used today"],
])}""",
    infographic="""
अभ्रक: कृष्ण वज्राभ्रक → निर्वाप (दूध) → धान्याभ्रक → अर्कक्षीर मर्दन → चक्रिका → गजपुट ×7… → निश्चन्द्र भस्म
माक्षिक: 3 भाग + सैन्धव 1 + निम्बू रस → लोह पात्र लाल होने तक → शुद्ध → कुलत्थ/तक्र/अजमूत्र पुट → भस्म
शिलाजतु: त्रिफला/दुग्ध/भृङ्गराज भावना या जल-घोलन → छानना → धूप → शुद्ध · परीक्षा: अग्नि में लिङ्ग, निर्धूम""",
    clinical="""
अभ्रक भस्म is mainly silicates and iron/magnesium oxides with very small particles; studies report haematinic, antioxidant and adaptogenic effects. Shilajit contains fulvic and humic acids and dibenzo-α-pyrones; commercial shilajit must be purified because raw material can carry heavy metals and fungal toxins. Chalcopyrite भस्म (iron-copper oxides) is studied for anaemia and sleep disorders.""",
    exam=dict(
        weight="Unit 8 carries 10 marks; अभ्रक (varieties, शोधन, मारण, धान्याभ्रक, निश्चन्द्र) is a near-certain long question.",
        long=["Describe अभ्रक under synonyms, varieties, ग्राह्य लक्षण, शोधन, मारण and therapeutic uses.", "Describe शिलाजतु under types, परीक्षा, शोधन and uses."],
        short=["धान्याभ्रक", "स्वर्णमाक्षिक शोधन", "शिलाजतु परीक्षा", "वज्राभ्रक"],
        viva=["Which अभ्रक causes अश्मरी?", "End-point of अभ्रक भस्म?", "Ratio of माक्षिक and सैन्धव in शोधन?", "Chemical name of स्वर्णमाक्षिक?"],
    ),
    q=[
        ("अभ्रक that jumps in fire and causes अश्मरी", ["मण्डूक", "पिनाक", "नाग", "वज्र"], 0, "र. र. स. २/८"),
        ("Liquid for quenching अभ्रक (शार्ङ्गधर)", ["दूध", "गोमूत्र", "काञ्जी", "तैल"], 0, "धमेद्वह्नौ ततः क्षीरे — शा. म. ११/६०"),
        ("स्वर्णमाक्षिक शोधन: सैन्धव is", ["1 part to 3 of माक्षिक", "equal", "double", "1/16"], 0, "शा. म. ११/५४"),
        ("Genuine शिलाजतु in fire", ["stands like a लिङ्ग, no smoke", "melts with smoke", "burns with blue flame", "turns red"], 0, "र. र. स. २/११४"),
    ],
    mistakes=[
        "Stopping अभ्रक मारण while the भस्म still glitters — सचन्द्र भस्म is harmful; continue पुट until निश्चन्द्र.",
        "Writing शिलाजतु as a plant product — it is a mineral exudate (अद्रिज), though largely of organic (humic) matter.",
    ],
))
