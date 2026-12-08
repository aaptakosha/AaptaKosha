"""AyUG-RB notes 19-25 (Paper I: uparasa/sadharana rasa, dhatu, sudha & ratna, desirable and nice-to-know drugs,
kalpana III, chaturvidha rasayana). AaptaKosha editorial, AI-drafted (Dec 2026)."""
from rb_notes_lib import shloka, box, table

NOTES = []

# ------------------------------------------------------------------ 19 uparasa, sadharana rasa
NOTES.append(dict(
    n=19, units=["y2-rb1-8"], slug="uparasa-sadharana-rasa", srcs=["rrs", "sg"],
    title="उपरस और साधारण रस — गन्धक, गैरिक, काङ्क्षी, हरताल, मनःशिला, हिङ्गुल, कम्पिल्लक, नवसादर, टङ्कण",
    unit="Paper I · Unit 8 — Rasa Dravya Parichaya I (must-know drugs) · 10 marks · term 2",
    glance="""
The must-know उपरस are गन्धक (sulphur), गैरिक (red ochre), काङ्क्षी (alum), हरताल (orpiment) and मनःशिला (realgar); the must-know साधारण रस are हिङ्गुल (cinnabar), कम्पिल्लक and नवसादर; टङ्कण (borax) is a क्षार.
हरताल and मनःशिला are arsenic sulphides and हिङ्गुल is mercuric sulphide — toxic raw, used only after शोधन and in small doses.
शोधन methods are mostly दोला स्वेदन (हरताल, मनःशिला) or भावना (गैरिक, हिङ्गुल, काङ्क्षी, टङ्कण by roasting).
हिङ्गुल is also the cleanest source of mercury (हिङ्गुलोत्थ पारद) by ऊर्ध्वपातन.""",
    objectives=[
        "Give synonyms, identity, types, ग्राह्य लक्षण and शोधन of गन्धक, गैरिक, काङ्क्षी, हरताल, मनःशिला, हिङ्गुल.",
        "Describe कम्पिल्लक, नवसादर and टङ्कण with शोधन and uses.",
        "State dose, important योग and toxicity (अशुद्ध सेवन जन्य विकार) of the arsenicals and mercurials.",
    ],
    terms=[
        ("आमलसार गन्धक", "the best, yellow, glossy variety of sulphur", "textbook"),
        ("स्वर्ण गैरिक / पाषाण गैरिक", "soft deep-red / hard copper-red ochre", "र. र. स. ३/४६–४७"),
        ("तुवरी / स्फटिका", "alum", "र. र. स. ३/६४"),
        ("पत्र तालक / पिण्ड तालक", "layered / lumpy orpiment", "र. र. स. ३/६६–६७"),
        ("श्यामाङ्गी / कणवीरका / खण्डाख्या", "three varieties of मनःशिला", "र. र. स. ३/८८"),
        ("हंसपाक / शुकतुण्ड (चर्मार)", "best / inferior हिङ्गुल", "र. र. स. ३/१३९–१४०"),
        ("चूलिका लवण", "नवसादर (ammonium chloride)", "र. र. स. ३/१२७"),
        ("फुल्लिका (फूला) टङ्कण", "roasted, puffed borax", "textbook"),
    ],
    core=f"""
### 4.1 गन्धक (sulphur)

Varieties by colour: रक्त (धातुवाद), पीत / आमलसार (medicine — best), श्वेत (external), कृष्ण (rare). शोधन — melt in an equal weight of hot घृत and pour into milk (शा. म. १२/१३–१४, quoted in Note 11). Dose of शुद्ध गन्धक 125–500 mg; uses: कुष्ठ, कण्डू, आमवात, रसायन; it is the base of कज्जली and गन्धक रसायन.

### 4.2 गैरिक, काङ्क्षी and other उपरस

{shloka("rrs", "३/४९", ["गैरिकं तु गवां दुग्धैर्भावितं शुद्धिमृच्छति"], "गैरिक गोदुग्ध से भावना देने पर शुद्ध हो जाता है।", part=True)}

{shloka("rrs", "३/६४", ["तुवरी काञ्जिके क्षिप्त्वा त्रिदिनाच्छुद्धिमृच्छति"], "तुवरी [फिटकरी] को काञ्जी में डालकर रखने से तीन दिन में शुद्ध हो जाती है।", part=True)}

{shloka("sg-m11", "७१–७२", ["नीलाञ्जनं चूर्णयित्वा जम्बीरद्रवभावितम्", "दिनैकमातपे शुद्धं भवेत्कार्येषु योजयेत्", "एवं गैरिककासीसटङ्कणानि वराटिका", "तौरी शङ्खं च कङ्कुष्ठं शुद्धिमायाति निश्चितम्"], "नीलाञ्जन को चूर्ण करके जम्बीर के रस में एक दिन धूप में भावना देने से वह शुद्ध हो जाता है, फिर कार्यों में प्रयोग करें। इसी प्रकार गैरिक, कासीस, टङ्कण, वराटिका, तौरी [फिटकरी], शङ्ख और कङ्कुष्ठ निश्चय ही शुद्ध हो जाते हैं।")}

Textbook practice: काङ्क्षी and टङ्कण are also purified by roasting until they puff and lose water (स्फटिका / टङ्कण फुल्लिका). गैरिक uses: रक्तपित्त, नेत्ररोग, दाह, हिक्का, छर्दि (र. र. स. ३/४७–४८); काङ्क्षी: रक्तस्राव, व्रण, नेत्र, श्वित्र.

### 4.3 हरताल and मनःशिला (arsenic sulphides)

{shloka("rrs", "३/६६–६७", ["हरितालं द्विधा प्रोक्तं प्रत्याद्यं पिण्डसंज्ञकम्", "स्वर्णवर्ण गुरु स्निग्धं तनुपत्रं च भासुरम्", "तत्पत्रतालकं प्रोक्तं बहुपत्रं रसायनम्"], "हरताल दो प्रकार का कहा गया है — [पत्र] और पिण्ड। सोने जैसे रंग का, भारी, स्निग्ध, पतले पत्रों वाला और चमकीला — वह पत्र-तालक है, बहुत पत्रों वाला, रसायन।", part=True)}

{shloka("sg-m11", "७४–७५", ["तालकं कणशः कृत्वा तच्चूर्णं काञ्जिके क्षिपेत्", "दोलायन्त्रेण यामैकं ततः कूष्माण्डजैर्द्रवैः", "तिलतैले पचेद्यामं यामं च त्रिफलाजलैः", "एवं यन्त्रे चतुर्यामं पाच्यं शुद्ध्य्ति तालकम्"], "हरताल के छोटे-छोटे कण करके [पोटली में] काञ्जी में डालें और दोलायन्त्र से एक याम पकाएँ; फिर कूष्माण्ड के रस में, तिल-तैल में एक याम और त्रिफला-जल में एक याम — इस प्रकार यन्त्र में चार याम पकाने से हरताल शुद्ध होता है।")}

{shloka("sg-m11", "७३", ["पचेत्त्र्यहमजामूत्रैर्दोलायन्त्रे मनःशिलाम्", "भावयेत्सप्तधा पित्तैरजायाः शुद्धिमृच्छति"], "मनःशिला को दोलायन्त्र में अजा-मूत्र में तीन दिन पकाएँ और बकरी के पित्त की सात भावनाएँ दें — तब वह शुद्ध होती है।")}

{shloka("rrs", "३/९२", ["अश्मरीं मूत्रकृच्छ्रं च अशुद्धा कुरुते शिला", "मन्दाग्निं मलबन्धं च शुद्धा सर्वरुजापहा"], "अशुद्ध मनःशिला अश्मरी, मूत्रकृच्छ्र, मन्दाग्नि और मलबन्ध करती है; शुद्ध मनःशिला सब रोगों को हरती है।")}

Uses: हरताल — कुष्ठ, वातरक्त, श्वास, विषमज्वर (तालसिन्दूर, समीरपन्नग); मनःशिला — कास, श्वास, कण्डू (external and in श्वासकुठार). Dose (textbook): 15–30 mg (⅛–¼ रत्ती) only, under supervision.

### 4.4 हिङ्गुल (cinnabar), कम्पिल्लक, नवसादर

{shloka("rrs", "३/१४०–१४१", ["श्वेतरेषः प्रवालाभो हंसपाकः स ईरितः", "हिङ्गुलः सर्वदोषघ्नो दीपनो ऽतिरसायनः", "सर्वरोगहरो वृष्यो जारणायातिशस्यते", "एतस्मादाहृतः सूतो जीर्णगन्धसमो गुणैः"], "सफ़ेद रेखाओं वाला, प्रवाल-जैसा [लाल] हिङ्गुल हंसपाक कहलाता है। हिङ्गुल सब दोषों को नष्ट करने वाला, दीपन, अत्यन्त रसायन, सब रोग हरने वाला और वृष्य है; जारण के लिए अत्यन्त प्रशस्त है। इससे निकाला गया पारद गुणों में गन्धक-जारित पारद के समान होता है।")}

{shloka("rrs", "३/१२२", ["इष्टिकाचूर्णसंकाशश्चन्द्रिकाढ्यो ऽतिरेचनः", "सौराष्ट्रदेशे चोत्पन्नः स हि कम्पिल्लकः स्मृतः"], "ईंट के चूर्ण-जैसा [लाल], चमकदार, अत्यन्त रेचक और सौराष्ट्र देश में उत्पन्न — वह कम्पिल्लक कहलाता है।")}

{shloka("rrs", "३/१२७", ["करीरपीलुकाष्ठेषु पच्यमानेषु चोद्भवः", "क्षारो ऽसौ नवसारः स्याच्चूलिकालवणाभिधः"], "करीर और पीलु की लकड़ियाँ जलने पर जो क्षार उत्पन्न होता है, वह नवसार [नवसादर] है, जिसे चूलिका लवण भी कहते हैं।")}

{table(["Drug", "Identity", "शोधन", "Uses / dose (textbook)"], [
    ["हिङ्गुल", "HgS (cinnabar)", "भावना ×7 with आर्द्रक or निम्बू रस (शा. म. १२/१६: मेषी क्षीर + अम्ल वर्ग)", "source of पारद; ज्वर, श्वास; 30–60 mg in योग"],
    ["कम्पिल्लक", "Mallotus philippensis glands", "none / sieving", "कृमि (tapeworm), विरेचन; 0.5–1 g"],
    ["नवसादर", "NH₄Cl", "dissolve in water, filter, crystallise (textbook)", "पारद मर्दन (शा. म. १२/८), अजीर्ण, कास; 125–500 mg"],
    ["टङ्कण", "borax Na₂B₄O₇·10H₂O", "roast on iron pan till puffed (फुल्लिका)", "कास, श्वास, कफ; flux in सत्त्वपातन; 125–250 mg"],
])}

{box("mem", "Arsenic pair: **हरताल = As₂S₃ (पीला), मनःशिला = As₄S₄ (लाल)** — both दोला स्वेदन. Mercury: **हिङ्गुल = HgS** → ऊर्ध्वपातन → हिङ्गुलोत्थ पारद.")}""",
    infographic="""
गन्धक → घृत में पिघलाकर दूध में · गैरिक → गोदुग्ध भावना · काङ्क्षी → काञ्जी / भूनकर फूला
हरताल → दोला: काञ्जी → कूष्माण्ड → तिल तैल → त्रिफला (१-१ याम) · मनःशिला → दोला अजामूत्र ३ दिन + अजापित्त ७ भावना
हिङ्गुल → निम्बू/आर्द्रक भावना ×७ → (ऊर्ध्वपातन → पारद)""",
    clinical="""
Arsenic compounds cause skin pigmentation, keratosis, neuropathy and cancer on chronic exposure; mercury sulphide is poorly absorbed but not harmless. Products containing हरताल, मनःशिला, हिङ्गुल, रससिन्दूर etc. fall under Schedule E(1) and must carry "Caution: to be taken under medical supervision". Modern शोधन studies show reduced soluble arsenic after दोला स्वेदन — one rationale for the classical step.""",
    exam=dict(
        weight="Within Unit 8 (10 marks), हरताल / मनःशिला शोधन and हिङ्गुल are common 5-mark notes; identity–formula matching is a frequent MCQ.",
        long=["Describe हरताल under types, ग्राह्य लक्षण, शोधन, मारण, uses and toxicity."],
        short=["मनःशिला शोधन", "हिङ्गुल and हिङ्गुलोत्थ पारद", "गैरिक", "टङ्कण", "नवसादर"],
        viva=["Formula of हरताल?", "Best variety of हिङ्गुल?", "Liquid for मनःशिला दोला स्वेदन?", "Diseases from अशुद्ध मनःशिला?"],
    ),
    q=[
        ("मनःशिला शोधन (शार्ङ्गधर) uses", ["अजामूत्र", "गोदुग्ध", "काञ्जी", "तिल तैल"], 0, "पचेत्त्र्यहमजामूत्रैः — शा. म. ११/७३"),
        ("Best हिङ्गुल", ["हंसपाक", "शुकतुण्ड", "चर्मार", "पिण्ड"], 0, "र. र. स. ३/१४०"),
        ("नवसादर is chemically", ["NH₄Cl", "NaCl", "Na₂CO₃", "K₂CO₃"], 0, "चूलिका लवण — र. र. स. ३/१२७"),
        ("अशुद्ध मनःशिला causes", ["अश्मरी, मूत्रकृच्छ्र", "कुष्ठ", "प्रमेह", "अर्श"], 0, "र. र. स. ३/९२"),
    ],
    mistakes=[
        "Swapping हरताल (yellow, As₂S₃) and मनःशिला (red-orange, As₄S₄).",
        "Using raw हिङ्गुल or arsenicals in an unsupervised dose — always शोधित, in mg doses, under a physician.",
    ],
))

# ------------------------------------------------------------------ 20 dhatu
NOTES.append(dict(
    n=20, units=["y2-rb1-8", "y2-rb2-3"], slug="dhatu-swarna-rajata-tamra-loha-naga-vanga-yashada", srcs=["rrs", "sg"],
    title="धातु वर्ग — स्वर्ण, रजत, ताम्र, लौह, मण्डूर, वङ्ग, नाग, यशद",
    unit="Paper I · Unit 8 — Rasa Dravya Parichaya I · 10 marks · term 2 (also Paper II · Unit 3 — single drug भस्म)",
    glance="""
रसरत्नसमुच्चय classes metals as शुद्ध लोह (स्वर्ण, रजत, ताम्र, लौह), पूति लोह (नाग, वङ्ग) and मिश्र लोह (पित्तल, कांस्य, वर्त).
Each metal goes through सामान्य शोधन (heat and quench in तैल, तक्र, काञ्जी, गोमूत्र, कुलत्थ — Note 12), विशेष शोधन, then मारण with पुट until निरुत्थ.
Soft, low-melting metals (नाग, वङ्ग, यशद) need जारण in an iron pan with plant powders before मारण; ताम्र must be perfectly incinerated or it causes vomiting and giddiness.
मण्डूर is iron rust (smithy scale) — the mildest iron preparation.""",
    objectives=[
        "Classify metals (शुद्ध, पूति, मिश्र लोह) and give English names and ores.",
        "Describe विशेष शोधन, मारण and भस्म properties of स्वर्ण, रजत, ताम्र, लौह, नाग, वङ्ग, यशद.",
        "Describe मण्डूर शोधन and uses; know dose and अनुपान of each भस्म.",
        "Recognise अशुद्ध / अपक्व भस्म सेवन जन्य विकार and their remedy.",
    ],
    terms=[
        ("शुद्ध लोह", "noble/pure metals: gold, silver, copper, iron", "र. र. स. ५/१"),
        ("पूति लोह", "foul-smelling metals: lead, tin", "र. र. स. ५/१"),
        ("मिश्र लोह", "alloys: brass, bronze, वर्तलोह", "र. र. स. ५/१"),
        ("जारण", "roasting a molten metal with plant powders to make a powder", "नाग, वङ्ग"),
        ("मुण्ड / तीक्ष्ण / कान्त", "cast / steel / magnetic iron", "textbook"),
        ("मण्डूर", "iron rust / smithy scale", "शा. म. ११/१००"),
        ("वान्ति, भ्रान्ति", "vomiting, giddiness — signs of bad ताम्र भस्म", "शा. म. ११/३५"),
    ],
    core=f"""
### 4.1 Classification

{shloka("rrs", "५/१", ["शुद्धं लोहं कनकरजतं भानुलोहाश्मसारं पूतीलोहं द्वितयमुदितं नागवङ्गाभिधानम्", "मिश्रं लोहं त्रितयमुदितं पित्तलं कांस्यवर्तं धातुर्लोहे लुह इति मतः सो ऽपि कर्षार्थवाची"], "कनक [स्वर्ण], रजत, भानुलोह [ताम्र] और अश्मसार [लौह] — शुद्ध लोह हैं; नाग और वङ्ग — दो पूति लोह कहे गए हैं; पित्तल, कांस्य और वर्त — तीन मिश्र लोह कहे गए हैं। 'लोह' शब्द 'लुह्' धातु से है, जो 'कर्षण' [खींचने] के अर्थ में है।", part=True)}

### 4.2 स्वर्ण and रजत

{shloka("sg-m11", "२०", ["सुवर्णं च भवेत्स्वादु तिक्तं स्निग्धं हिमं गुरु", "बुद्धिविद्यास्मृतिकरं विषहारि रसायनम्"], "सुवर्ण मधुर, तिक्त, स्निग्ध, शीत और गुरु होता है; बुद्धि, विद्या और स्मृति बढ़ाने वाला, विष हरने वाला और रसायन है।")}

स्वर्ण मारण (शा. म. ११/५–६): twice its weight of पारद, triturated with अम्ल, made into a ball; equal गन्धक above and below in a शराव सम्पुट; 14 पुट of 30 वनोपल → निरुत्थ भस्म. रजत (शा. म. ११/२१–२२): thin sheets smeared with हरताल ground in lemon juice, 14 पुट.

### 4.3 ताम्र

{shloka("sg-m11", "३५", ["स्वाङ्गशीतं समुद्धृत्य मृतं ताम्रं शुभं भवेत्", "वांतिं भ्रांतिं क्लमं मूर्च्छां न करोति कदाचन"], "स्वाङ्गशीत होने पर निकाली गई मृत [भस्म] ताम्र शुभ होती है; वह कभी वमन, भ्रम, क्लम और मूर्च्छा नहीं करती।")}

{box("key", "ताम्र has 8 दोष in रस texts (वान्ति, भ्रान्ति, मूर्च्छा, विदाह, स्वेद, उत्क्लेद, रेचन, अरुचि). Test for complete मारण: **दधि परीक्षा / अम्ल परीक्षा** — curd or lemon juice must not turn blue-green. Bad ताम्र भस्म is treated with धान्यक + मिश्री, or शुद्ध गन्धक / आमलकी (textbook).")}

### 4.4 लौह and मण्डूर

लौह मारण (शा. म. ११/४४–४७): शुद्ध iron powder triturated with पातालगरुडी, कुमारी, कुठारच्छिन्ना रस and given many पुट; another method with कज्जली and कुमारी kept in a heap of grain gives वारितर भस्म (११/४८–५१).

{shloka("sg-m11", "१००–१०१", ["अक्षाङ्गारैर्धमेत्किट्टं लोहजं तद्गवां जलैः", "सेचयेत्तप्ततप्तं तत्सप्तवारं पुनः पुनः", "चूर्णयित्वा ततः क्वाथैर्द्विगुणैस्त्रिफलाभवैः", "आलोड्य भर्जयेद्वह्नौ मण्डूरं जायते वरम्"], "बहेड़े के अङ्गारों में लोह-किट्ट को तपाएँ और तपे-तपे को सात बार गोमूत्र में बुझाएँ; फिर चूर्ण करके दुगुने त्रिफला क्वाथ में घोलकर अग्नि पर भूनें — इस प्रकार उत्तम मण्डूर बनता है।")}

### 4.5 नाग, वङ्ग, यशद

{shloka("sg-m11", "४०–४१", ["मृत्पात्रे द्राविते वङ्गे चिञ्चाऽश्वत्थत्वचो रजः", "क्षिप्त्वा तेन चतुर्थांशमयोदर्व्या प्रचालयेत्", "ततो द्वियाममात्रेण वङ्गभस्म प्रजायते"], "मिट्टी के पात्र में वङ्ग को पिघलाकर उसमें चौथाई भाग इमली और पीपल की छाल का चूर्ण डालें और लोहे की कलछी से चलाएँ; दो याम में वङ्ग-भस्म बन जाती है।")}

नाग: same जारण with अश्वत्थ-चिञ्चा त्वक् चूर्ण, then मनःशिला and काञ्जी with up to 60 पुट (शा. म. ११/३७–३९). यशद (zinc) is not in शार्ङ्गधर's seven धातु; later texts purify it by ढालन in milk/चूर्णोदक and incinerate with निम्ब or कुमारी.

{table(["भस्म", "Colour (expected)", "Dose (textbook / AFI)", "Main uses"], [
    ["स्वर्ण", "reddish-brown", "15–30 mg", "रसायन, मेध्य, क्षय, विष"],
    ["रजत", "grey-black", "30–125 mg", "वात-पित्त विकार, स्मृति, प्रमेह"],
    ["ताम्र", "black", "15–30 mg", "अम्लपित्त, शूल, यकृत्-प्लीहा, कृमि"],
    ["लौह", "reddish-brown", "60–250 mg", "पाण्डु, कामला, रसायन"],
    ["मण्डूर", "reddish", "250–500 mg", "पाण्डु, शोथ, यकृत्"],
    ["वङ्ग", "white", "125–250 mg", "प्रमेह, शुक्रदोष, श्वेतप्रदर"],
    ["नाग", "black/grey", "30–60 mg", "प्रमेह, अर्श, ग्रहणी"],
    ["यशद", "yellowish-white", "60–125 mg", "प्रमेह, नेत्ररोग, व्रण"],
])}""",
    infographic="""
धातु पत्र → सामान्य शोधन (तैल · तक्र · काञ्जी · गोमूत्र · कुलत्थ ×3) → विशेष शोधन → [नाग/वङ्ग/यशद: पिघलाकर जारण] → मर्दन (पारद/गन्धक/हरताल/वनस्पति रस) → पुट ×n → निरुत्थ · अपुनर्भव · वारितर · (ताम्र: दधि परीक्षा) → भस्म""",
    clinical="""
Characterisation studies describe लौह भस्म as mainly iron oxides (Fe₂O₃/Fe₃O₄), ताम्र भस्म as copper sulphide/oxide, वङ्ग भस्म as SnO₂, यशद भस्म as ZnO and नाग भस्म as lead sulphide/oxide. लौह and मण्डूर preparations are used for iron-deficiency anaemia; lead and copper preparations need strict dose and duration control, and blood lead should be monitored in long courses.""",
    exam=dict(
        weight="Paper I Unit 8 (10 marks) and Paper II Unit 3 (15 marks): लौह, ताम्र, वङ्ग and मण्डूर are repeated long/short questions.",
        long=["Describe लौह under types, शोधन, मारण, भस्म परीक्षा, dose, अनुपान and uses.", "Describe ताम्र शोधन and मारण; add its दोष and remedy for अपक्व ताम्र भस्म सेवन."],
        short=["मण्डूर", "वङ्ग भस्म", "जारण of नाग/वङ्ग", "Classification of लोह"],
        viva=["What are पूति लोह?", "Test for incomplete ताम्र भस्म?", "Fuel for मण्डूर शोधन?", "Chemical nature of वङ्ग भस्म?"],
    ),
    q=[
        ("पूति लोह", ["नाग, वङ्ग", "स्वर्ण, रजत", "पित्तल, कांस्य", "ताम्र, लौह"], 0, "र. र. स. ५/१"),
        ("मण्डूर is quenched (शार्ङ्गधर) in", ["गोमूत्र", "तैल", "काञ्जी", "दुग्ध"], 0, "गवां जलैः … सप्तवारं — शा. म. ११/१००"),
        ("वङ्ग जारण uses powder of", ["चिञ्चा-अश्वत्थ त्वक्", "निम्ब पत्र", "हरिद्रा", "त्रिफला"], 0, "शा. म. ११/४०"),
        ("Well-made ताम्र भस्म does not cause", ["वान्ति, भ्रान्ति", "बल", "दीपन", "रुचि"], 0, "शा. म. ११/३५"),
    ],
    mistakes=[
        "Listing यशद among शार्ङ्गधर's seven धातु — his list is स्वर्ण, तार, आर, ताम्र, नाग, वङ्ग, तीक्ष्ण.",
        "Treating मण्डूर as a separate metal — it is iron oxide scale (लोह किट्ट).",
    ],
))

# ------------------------------------------------------------------ 21 sudha varga, ratna (must know), pishti
NOTES.append(dict(
    n=21, units=["y2-rb1-8", "y2-rb2-3"], slug="sudha-varga-ratna-pishti", srcs=["sg"],
    title="सुधा वर्ग, मुक्ता-प्रवाल-वज्र और पिष्टी (calcium drugs, gems, levigated powders)",
    unit="Paper I · Unit 8 — Rasa Dravya Parichaya I · 10 marks · term 2 (also Paper II · Unit 3 — भस्म, शुद्ध, पिष्टी)",
    glance="""
सुधा वर्ग drugs — मुक्ता, प्रवाल, शुक्ति, शङ्ख, कपर्द, समुद्रफेन, कुक्कुटाण्डत्वक् — are mostly calcium carbonate; गोदन्ती is gypsum (calcium sulphate).
They are purified by boiling in जयन्ती रस or acidic liquids (दोला स्वेदन) and made either into भस्म by पुट or into पिष्टी by long trituration with rose water and moonlight (चन्द्रपुट) — no fire.
भस्म is hotter and more alkaline; पिष्टी is cooler and is preferred in पित्त conditions.
वज्र (diamond) is the hardest रत्न; its शोधन and मारण in शार्ङ्गधर use repeated heating and quenching in urine of animals.""",
    objectives=[
        "Give identity and शोधन of मुक्ता, प्रवाल, शङ्ख, शुक्ति, कपर्द, गोदन्ती, समुद्रफेन, कुक्कुटाण्डत्वक् and वज्र.",
        "Describe पिष्टी कल्पना and compare पिष्टी with भस्म.",
        "State dose and uses of the important भस्म / पिष्टी of this group.",
    ],
    terms=[
        ("सुधा", "lime / calcium drugs", "सुधा वर्ग"),
        ("जयन्ती", "Sesbania sesban — liquid for शोधन of मुक्ता-प्रवाल", "शा. म. ११/८९"),
        ("पिष्टी", "fine levigated powder made without fire", "textbook"),
        ("चन्द्रपुट", "drying/triturating under moonlight", "पिष्टी"),
        ("गुलाब जल / अर्क", "rose water — usual liquid for पिष्टी", "पिष्टी"),
        ("वराटिका / कपर्द", "cowrie shell", "शा. म. ११/७२"),
    ],
    core=f"""
### 4.1 शोधन of मुक्ता, प्रवाल and other रत्न

{shloka("sg-m11", "८९", ["स्वेदयेद्दोलिकायन्त्रे जयन्त्याः स्वरसेन च", "मणिमुक्ताप्रवालानां यामकं शोधनं भवेत्"], "मणि, मुक्ता और प्रवाल को दोलायन्त्र में जयन्ती के स्वरस से एक याम स्वेदन करने पर उनका शोधन होता है।")}

{shloka("sg-m11", "९०–९१", ["कुमार्यास्तण्डुलीयेन स्तन्येन च निषेचयेत्", "प्रत्येकं सप्तवेलं च तप्ततप्तानि कृत्स्नशः", "मौक्तिकानि प्रवालानि तथा रत्नान्यशेषतः", "क्षणाद्विविधवर्णानि म्रियन्ते नात्र संशयः"], "मोती, प्रवाल और सब रत्नों को तपा-तपाकर कुमारी, तण्डुलीय और स्तन्य [माता के दूध] में — प्रत्येक में सात-सात बार — बुझाने से वे शीघ्र ही विविध वर्णों वाले [भस्म] हो जाते हैं, इसमें संशय नहीं।")}

{shloka("sg-m11", "७९", ["कुलत्थकोद्रवक्वाथैर्दोलायन्त्रे विपाचयेत्", "व्याघ्रीकन्दगतं वज्रं त्रिदिनं शुद्धिमृच्छति"], "व्याघ्री [कण्टकारी] के कन्द में रखे वज्र को कुलत्थ और कोद्रव के क्वाथ में दोलायन्त्र में तीन दिन पकाने से वह शुद्ध होता है।")}

शङ्ख, कपर्द (वराटिका), कासीस, टङ्कण etc. are purified by जम्बीर रस भावना (शा. म. ११/७२, Note 19). Textbook practice for सुधा वर्ग: boil in निम्बू रस or काञ्जी in दोला यन्त्र for 3 hours, wash, dry.

### 4.2 The सुधा वर्ग at a glance

{table(["Drug", "Identity", "Main chemistry", "Form used · dose (textbook)", "Uses"], [
    ["मुक्ता", "pearl", "CaCO₃ (aragonite) + conchiolin", "पिष्टी/भस्म · 125–250 mg", "पित्तज रोग, दाह, हृद्रोग, उन्माद"],
    ["प्रवाल", "red coral", "CaCO₃ (calcite)", "पिष्टी/भस्म · 125–250 mg", "रक्तपित्त, कास, अम्लपित्त, अस्थिक्षय"],
    ["शुक्ति (मुक्ताशुक्ति)", "pearl-oyster shell", "CaCO₃", "भस्म · 250–500 mg", "अम्लपित्त, परिणामशूल"],
    ["शङ्ख", "conch shell", "CaCO₃", "भस्म · 250–500 mg", "अग्निमान्द्य, शूल, अम्लपित्त"],
    ["कपर्द", "cowrie", "CaCO₃", "भस्म · 125–250 mg", "परिणामशूल, कर्णस्राव, ग्रहणी"],
    ["गोदन्ती", "gypsum", "CaSO₄·2H₂O", "भस्म · 250–500 mg", "ज्वर, शिरःशूल, श्वेतप्रदर"],
    ["समुद्रफेन", "cuttlefish bone", "CaCO₃", "शुद्ध चूर्ण · 125–500 mg", "कर्णरोग, नेत्ररोग, त्वक्"],
    ["कुक्कुटाण्डत्वक्", "hen's egg shell", "CaCO₃", "भस्म/पिष्टी · 125–250 mg", "श्वेतप्रदर, अस्थि"],
    ["वज्र", "diamond", "C", "भस्म · 2–4 mg (rare)", "रसायन (textbook)"],
])}

### 4.3 पिष्टी vs भस्म

{table(["Point", "पिष्टी", "भस्म"], [
    ["Heat", "no fire (चन्द्रपुट / sun-dry)", "पुट (गज / कुक्कुट etc.)"],
    ["Liquid", "गुलाब जल / अर्क, केवड़ा, चन्दनादि", "कुमारी रस, निम्बू रस etc."],
    ["Time", "trituration for days (≈ 7–21 days)", "a few पुट"],
    ["Chemistry", "carbonate stays (CaCO₃)", "may form oxide/hydroxide (CaO) — more alkaline"],
    ["वीर्य (textbook)", "शीत — पित्तज रोग", "relatively उष्ण, quicker acid neutraliser"],
    ["Examples", "मुक्ता पिष्टी, प्रवाल पिष्टी, जहरमोहरा पिष्टी, अकीक पिष्टी", "मुक्ता, प्रवाल, शङ्ख, कपर्द भस्म"],
])}

{box("mem", "पिष्टी = **पीसना, आग नहीं, गुलाब जल, चाँदनी**. भस्म = **पुट**. सुधा वर्ग → mostly **CaCO₃**; गोदन्ती = **CaSO₄**.")}""",
    infographic="""
मुक्ता / प्रवाल → दोला स्वेदन (जयन्ती रस / निम्बू रस, १ याम) → धोना → सुखाना →
   (a) गुलाब जल में ७–२१ दिन घोटना + चन्द्रपुट → पिष्टी
   (b) कुमारी रस मर्दन → चक्रिका → गजपुट → भस्म""",
    clinical="""
Calcium-carbonate भस्म and पिष्टी act as antacids and calcium sources; studies show biogenic calcium preparations are well tolerated. In kidney stone formers or with high doses, calcium intake should be watched; preparations made from marine shells must be checked for heavy metals.""",
    exam=dict(
        weight="Paper II Unit 3 (15 marks) asks मुक्ता/प्रवाल पिष्टी and भस्म; Unit 8 asks identity, शोधन and the पिष्टी–भस्म difference.",
        long=["Describe पिष्टी कल्पना with मुक्ता पिष्टी and प्रवाल पिष्टी; compare with भस्म."],
        short=["प्रवाल पिष्टी", "शङ्ख भस्म", "गोदन्ती भस्म", "मुक्ता शोधन"],
        viva=["Liquid for मुक्ता शोधन (शार्ङ्गधर)?", "Chemistry of गोदन्ती?", "Which is cooler — पिष्टी or भस्म?", "Liquid used for पिष्टी?"],
    ),
    q=[
        ("Liquid for दोला स्वेदन of मुक्ता-प्रवाल (शार्ङ्गधर)", ["जयन्ती स्वरस", "गोमूत्र", "कुलत्थ क्वाथ", "अजामूत्र"], 0, "शा. म. ११/८९"),
        ("गोदन्ती is", ["calcium sulphate", "calcium carbonate", "magnesium silicate", "sodium borate"], 0, "gypsum CaSO₄·2H₂O"),
        ("पिष्टी is prepared with", ["no fire", "गजपुट", "कुक्कुट पुट", "वालुका यन्त्र"], 0, "trituration + चन्द्रपुट"),
        ("वज्र शोधन (शार्ङ्गधर) is done in the कन्द of", ["व्याघ्री", "सूरण", "कदली", "कुमारी"], 0, "व्याघ्रीकन्दगतं वज्रं — शा. म. ११/७९"),
    ],
    mistakes=[
        "Calling गोदन्ती a calcium carbonate drug — it is gypsum (calcium sulphate).",
        "Giving पिष्टी a पुट — पिष्टी is made without fire; heating turns it into भस्म.",
    ],
))

# ------------------------------------------------------------------ 22 desirable-to-know drugs + visha shodhana
NOTES.append(dict(
    n=22, units=["y2-rb1-9"], slug="rasa-dravya-desirable-sasyaka-kasisa-gauripashana", srcs=["rrs", "sg"],
    title="रस द्रव्य परिचय II — सस्यक, कासीस, गौरीपाषाण, तृणकान्त, अकीक, सुधा, खटिका, अजास्थि, जहरमोहरा, दुग्धपाषाण; विष-उपविष शोधन",
    unit="Paper I · Unit 9 — Rasa Dravya Parichaya II (desirable-to-know drugs) · 5 marks · term 2",
    glance="""
These ten drugs are 'desirable to know': learn identity, one शोधन method, one use and one योग for each.
सस्यक (copper sulphate) is an emetic and कासीस (ferrous sulphate) a haematinic and hair dye; गौरीपाषाण (arsenic trioxide) is highly toxic and used only in tiny doses after शोधन.
अकीक and जहरमोहरा are mostly used as पिष्टी (हृद्य, पित्तशामक); सुधा, खटिका and अजास्थि are calcium sources.
The विष-उपविष वर्ग (Note 17) is purified mainly by गोमूत्र or दुग्ध — शार्ङ्गधर's वत्सनाभ शोधन is given below.""",
    objectives=[
        "Identify the ten desirable-to-know रस द्रव्य with English name and composition.",
        "Describe one शोधन and one main use/योग of each.",
        "Describe विष (वत्सनाभ) शोधन and the general rule for उपविष शोधन.",
    ],
    terms=[
        ("सस्यक / तुत्थ / मयूरतुत्थ", "copper sulphate (peacock ore)", "र. र. स. २/१"),
        ("कासीस (पुष्प / वालुका)", "ferrous sulphate", "र. र. स. ३/५१"),
        ("गौरीपाषाण / सङ्खिया", "arsenic trioxide", "र. र. स. ३/१२४"),
        ("तृणकान्त", "amber (attracts straw)", "textbook"),
        ("अकीक", "agate", "textbook"),
        ("खटिका", "chalk", "textbook"),
        ("जहरमोहरा", "serpentine", "textbook"),
        ("दुग्धपाषाण", "talc", "textbook"),
    ],
    core=f"""
### 4.1 कासीस and सस्यक

{shloka("rrs", "३/५१–५२", ["कासीसं वालुकाद्येकं पुष्पपुर्वमथापरम्", "क्षाराम्लागरुधूमाभं सोष्णवीर्यं विषापहम्", "बालुकापुष्पकासीसं श्वित्रघ्नं केशरञ्जनम्"], "कासीस एक वालुका-कासीस और दूसरा पुष्प-कासीस है; यह क्षार-अम्ल [स्वाद वाला], अगरु के धुएँ-जैसे रंग का, उष्णवीर्य और विषनाशक है; वालुका और पुष्प कासीस श्वित्रनाशक और केशों को रँगने वाला है।")}

{shloka("sg-m11", "५८–५९", ["विष्ठया मर्दयेत् तुत्थं मार्जारककपोतयोः", "दशांशं टङ्कणं दत्त्वा पचेन्मृदुपुटे ततः", "पुटं दध्ना तथा क्षौद्रैर्देयं तुत्थविशुद्धये"], "तुत्थ को बिल्ली और कबूतर की विष्ठा के साथ मर्दन करें; फिर दसवाँ भाग टङ्कण मिलाकर मृदु पुट में पकाएँ; तुत्थ-शुद्धि के लिए दही और मधु के साथ भी पुट दें।")}

### 4.2 गौरीपाषाण

{shloka("rrs", "३/१२४–१२५", ["गौरीपाषाणकः पीतो विकटो हतचूर्णकः", "स्फटिकाभश् च शुङ्खाभो हरिद्राभस्त्रयः स्मृताः", "पूर्वं पूर्वं गुणैः श्रेष्ठः कारवल्लीफले क्षिपेत्", "स्वेदयेद्धण्डिकामध्ये शुद्धो भवति मूषकः"], "गौरीपाषाण … स्फटिक-जैसा, शङ्ख-जैसा और हल्दी-जैसा — ये तीन प्रकार कहे गए हैं; पहला-पहला गुणों में श्रेष्ठ है। इसे कारवेल्ली [करेले] के फल में रखकर हण्डी में स्वेदन करने से मूषक [गौरीपाषाण] शुद्ध होता है।", part=True)}

### 4.3 The ten drugs

{table(["Drug", "Identity / composition", "शोधन (textbook unless cited)", "Use · योग"], [
    ["सस्यक", "CuSO₄·5H₂O", "विष्ठा मर्दन + टङ्कण पुट (शा. म. ११/५८–५९)", "वमन, विषघ्न, नेत्र; तुत्थ भस्म"],
    ["कासीस", "FeSO₄·7H₂O", "भृङ्गराज स्वरस भावना; जम्बीर भावना (शा. म. ११/७२)", "पाण्डु, श्वित्र, केशरञ्जन; कासीसादि तैल, कासीस भस्म"],
    ["गौरीपाषाण", "As₂O₃", "करेले के फल में स्वेदन (र. र. स. ३/१२५)", "विषमज्वर, श्वास (≈1–2 mg, supervised); मल्ल सिन्दूर"],
    ["तृणकान्त", "amber (fossil resin)", "—", "रक्तस्राव; कहरवा पिष्टी"],
    ["अकीक", "agate (SiO₂ variety)", "गुलाब जल में पिष्टी", "हृद्रोग, रक्तपित्त; अकीक पिष्टी/भस्म"],
    ["सुधा", "limestone CaCO₃ / चूना", "चूर्णोदक", "अम्लपित्त, अस्थि; चूर्णोदक"],
    ["खटिका", "chalk CaCO₃", "जल में घोलकर नितारना", "दाह, व्रण (external), अम्लपित्त"],
    ["अजास्थि", "goat bone — Ca₃(PO₄)₂", "boiling, भस्म", "अस्थिभग्न, अस्थिक्षय"],
    ["जहरमोहरा", "serpentine (Mg silicate)", "गुलाब जल पिष्टी", "हृद्रोग, छर्दि, विष; जहरमोहरा पिष्टी"],
    ["दुग्धपाषाण", "talc Mg₃Si₄O₁₀(OH)₂", "भस्म", "अतिसार, रक्तस्राव"],
])}

### 4.4 विष-उपविष शोधन

{shloka("sg-m12", "२९०–२९१", ["विषं तु खण्डशः कृत्वा वस्त्रखण्डेन बन्धयेत्", "गोमूत्रमध्ये निक्षिप्य स्थापयेदातपे त्र्यहम्", "गोमूत्रं च प्रदातव्यं नूतनं प्रत्यहं बुधैः", "त्र्यहेऽतीते समुद्धृत्य शोषयेन्मृदु पेषयेत्"], "विष [वत्सनाभ] के टुकड़े करके कपड़े में बाँधें, गोमूत्र में डालकर तीन दिन धूप में रखें; प्रतिदिन नया गोमूत्र दें; तीन दिन बीतने पर निकालकर सुखाएँ और धीरे से पीसें।", part=True)}

{table(["द्रव्य", "Usual शोधन (textbook)"], [
    ["वत्सनाभ", "गोमूत्र ३ दिन (शा. म. १२/२९०–२९१) or दोला in अजादुग्ध/गोदुग्ध (१२/२९२–२९३)"],
    ["कुपीलु (कुचला)", "गोमूत्र ७ दिन, then घृत में भूनना / दुग्ध दोला"],
    ["धत्तूर बीज", "गोमूत्र भिगोना, then दोला in दुग्ध"],
    ["भल्लातक", "ईंट-चूर्ण में घर्षण, छिलका-टोपी हटाना"],
    ["अहिफेन", "आर्द्रक स्वरस भावना"],
    ["गुञ्जा", "काञ्जी / दुग्ध दोला"],
    ["जयपाल", "दोला in दुग्ध, embryo removed (शा. म. १२/२८९)"],
    ["अर्क, स्नुही क्षीर", "used fresh in small doses; external mostly"],
])}""",
    infographic="""
सस्यक (Cu) — वामक · कासीस (Fe) — पाण्डु, केशरञ्जन · गौरीपाषाण (As) — अत्यन्त विषैला
पिष्टी group: अकीक · जहरमोहरा · तृणकान्त · Calcium group: सुधा · खटिका · अजास्थि · Mg silicates: दुग्धपाषाण · जहरमोहरा
विष शोधन: गोमूत्र (वत्सनाभ, कुचला) · दुग्ध दोला (धत्तूर, जयपाल, गुञ्जा)""",
    clinical="""
Arsenic trioxide is today an approved anticancer drug (acute promyelocytic leukaemia) — a reminder that the classical idea "योगादपि विषं तीक्ष्णमुत्तमं भेषजं भवेत्" (च. सू. १/१२६) holds when dose and purity are controlled. Copper sulphate is a gastric irritant (hence emetic) and dangerous in overdose. Ferrous sulphate remains a first-line iron supplement.""",
    exam=dict(
        weight="Unit 9 carries 5 marks — mostly MCQs and one short note (कासीस, सस्यक or गौरीपाषाण).",
        long=["Describe कासीस and सस्यक with identification, शोधन, मारण and uses."],
        short=["गौरीपाषाण", "जहरमोहरा पिष्टी", "वत्सनाभ शोधन", "अकीक"],
        viva=["Chemical name of कासीस?", "Which drug is called मयूरतुत्थ?", "How is गौरीपाषाण purified?", "Which drug is purified in गोमूत्र for three days?"],
    ),
    q=[
        ("कासीस is", ["ferrous sulphate", "copper sulphate", "arsenic trioxide", "talc"], 0, "र. र. स. ३/५१"),
        ("गौरीपाषाण is purified inside", ["करेले का फल", "कुमारी पत्र", "सूरण कन्द", "व्याघ्री कन्द"], 0, "कारवल्लीफले क्षिपेत् — र. र. स. ३/१२५"),
        ("वत्सनाभ शोधन (शार्ङ्गधर) — गोमूत्र is", ["changed daily for 3 days", "boiled once", "used for 21 days", "not used"], 0, "शा. म. १२/२९०–२९१"),
        ("दुग्धपाषाण is", ["talc", "gypsum", "chalk", "agate"], 0, "Mg silicate"),
    ],
    mistakes=[
        "Confusing सस्यक (CuSO₄, blue) with कासीस (FeSO₄, green).",
        "Treating गौरीपाषाण like an ordinary mineral — it is arsenic trioxide, used only in milligram doses under supervision.",
    ],
))

# ------------------------------------------------------------------ 23 nice-to-know + ratna/uparatna
NOTES.append(dict(
    n=23, units=["y2-rb1-10"], slug="rasa-dravya-nice-to-know-ratna-uparatna", srcs=["rrs", "sg"],
    title="रस द्रव्य परिचय III — वैक्रान्त, विमल, चपल, रसक, अञ्जन, कङ्कुष्ठ, गिरिसिन्दूर, मृद्दारशृङ्ग, कांस्य, पित्तल, रत्न-उपरत्न",
    unit="Paper I · Unit 10 — Rasa Dravya Parichaya III (nice-to-know drugs) · 5 marks · term 2",
    glance="""
'Nice-to-know' drugs: learn the name, identity and one fact each; a few (मृद्दारशृङ्ग, गिरिसिन्दूर) are toxic lead/mercury compounds.
The नवरत्न (माणिक्य, मुक्ता, प्रवाल, तार्क्ष्य, पुष्पराग, वज्र, नील, गोमेद, वैदूर्य) are linked to the nine planets in रसरत्नसमुच्चय and each has its own शोधन liquid.
उपरत्न and stones — वैक्रान्त, सूर्यकान्त, चन्द्रकान्त, स्फटिक, व्योमाश्म (jade), कौशेयाश्म (asbestos), बदराश्म, सिकता, मृगशृङ्ग — are mostly silicates or calcium compounds.
Know the हेतु and शान्ति उपाय of अशुद्ध / अपक्व भस्म सेवन — a regular syllabus line.""",
    objectives=[
        "List the nice-to-know रस द्रव्य with identity and one use each.",
        "Recite the नवरत्न with their planets and शोधन liquids (र. र. स. ४).",
        "State the general effects of अशुद्ध/अपक्व भस्म सेवन and their शान्ति उपाय.",
    ],
    terms=[
        ("नवरत्न", "nine gems", "र. र. स. ४/५"),
        ("उपरत्न", "semi-precious stones", "textbook"),
        ("मृद्दारशृङ्ग", "litharge (PbO)", "र. र. स. ३/१२०–१२१"),
        ("गिरिसिन्दूर", "red oxide of mercury (HgO)", "र. र. स. ३/१२०"),
        ("वर्तलोह", "alloy of five metals (textbook)", "र. र. स. ५/१"),
        ("मृगशृङ्ग", "stag horn (calcium phosphate)", "textbook"),
        ("सिकता", "silica sand", "सिकता वर्ग"),
    ],
    core=f"""
### 4.1 नवरत्न and their शोधन

{shloka("rrs", "४/६०–६१", ["शुध्यत्यम्लेन माणिक्यं जयन्त्या मौक्तिकं तथा", "विद्रुमं क्षारवर्गेण तार्क्ष्यं गोदुग्धकैस्तथा", "पुष्परागं च संधानैः कुलत्थक्वाथसंपुतैः", "तन्दुलीयजलैर्वज्रं नीलं नीलीरसेन च"], "माणिक्य अम्ल से, मौक्तिक जयन्ती से, विद्रुम [प्रवाल] क्षार-वर्ग से और तार्क्ष्य [पन्ना] गोदुग्ध से शुद्ध होता है; पुष्पराग सन्धान [काञ्जी] और कुलत्थ क्वाथ से, वज्र तण्डुलीय-जल से और नील नीली-रस से।", part=True)}

{shloka("rrs", "४/६२", ["रोचनाभिश् च गोमेदं वैदूर्यं त्रिफलाजलैः"], "गोमेद गोरोचना से और वैदूर्य त्रिफला-जल से [शुद्ध होता है]।")}

{table(["रत्न", "English", "Planet (र. र. स. ४/५)", "शोधन liquid (४/६०–६२)"], [
    ["माणिक्य", "ruby (Al₂O₃ + Cr)", "सूर्य", "अम्ल"],
    ["मुक्ता", "pearl", "चन्द्र", "जयन्ती"],
    ["प्रवाल / विद्रुम", "coral", "मङ्गल", "क्षार वर्ग"],
    ["तार्क्ष्य (मरकत)", "emerald (beryl)", "बुध", "गोदुग्ध"],
    ["पुष्पराग", "topaz", "गुरु", "सन्धान + कुलत्थ क्वाथ"],
    ["वज्र", "diamond", "शुक्र", "तण्डुलीय जल"],
    ["नील", "sapphire", "शनि", "नीली रस"],
    ["गोमेद", "hessonite / zircon", "राहु", "गोरोचना"],
    ["वैदूर्य", "cat's-eye (chrysoberyl)", "केतु", "त्रिफला जल"],
])}

### 4.2 Other nice-to-know drugs

{shloka("sg-m11", "८६", ["वैक्रान्तं वज्रवच्छोद्ध्यं नीलं वा लोहितं तथा", "हयमूत्रेण तत्सेच्यं तप्तं तप्तं द्विसप्तधा"], "नीला या लाल वैक्रान्त वज्र की भाँति शुद्ध करना चाहिए — तपा-तपाकर घोड़े के मूत्र में चौदह बार बुझाएँ।")}

{table(["Drug", "Identity", "One fact / use"], [
    ["वैक्रान्त", "tourmaline (disputed)", "वज्र प्रतिनिधि; रसायन, क्षय (र. र. स. २/७४)"],
    ["विमल", "iron pyrite FeS₂", "a महारस; source of iron-sulphur भस्म"],
    ["चपल", "disputed (bismuth?)", "named for its 'restlessness' when heated; rarely used"],
    ["रसक / खर्पर", "zinc carbonate ore", "यशद source; नेत्र रोग, प्रमेह"],
    ["अञ्जन (सौवीर, स्रोतो, रस, पुष्प, नील)", "stibnite / galena / रसाञ्जन (दारुहरिद्रा extract) / ZnO etc.", "नेत्र रोग (अञ्जन)"],
    ["कङ्कुष्ठ", "disputed (a purgative exudate)", "विरेचन; RRS: विषनाशाय (३/११९)"],
    ["अग्निजार / वह्निजार", "ambergris", "वाजीकरण, वात रोग"],
    ["गिरिसिन्दूर", "HgO", "toxic; रस योग only"],
    ["मृद्दारशृङ्ग", "litharge PbO", "external व्रण, मलहर"],
    ["कांस्य", "bronze (Cu + Sn)", "भस्म like आर (शा. म. ११/२६); vessel metal"],
    ["पित्तल (आरकूट)", "brass (Cu + Zn)", "भस्म in कृमि, कुष्ठ"],
    ["वर्तलोह", "alloy of five metals (textbook)", "rarely used"],
    ["मृगशृङ्ग", "stag horn — Ca₃(PO₄)₂", "हृच्छूल, कास, श्वास (शृङ्ग भस्म)"],
    ["सिकता", "silica SiO₂", "मूत्रकृच्छ्र, अश्मरी (textbook)"],
    ["व्योमाश्म (संगेयशब)", "jade (nephrite)", "हृद्य; पिष्टी"],
    ["कौशेयाश्म", "asbestos", "historical only — carcinogenic, not used"],
    ["बदराश्म", "silicate of lime", "अश्मरी (textbook)"],
])}

### 4.3 अशुद्ध / अपक्व भस्म सेवन — effects and remedies (textbook summary)

{table(["भस्म", "Effects if impure / under-processed", "शान्ति उपाय (classical remedy)"], [
    ["ताम्र", "वमन, भ्रम, मूर्च्छा, दाह, अतिसार", "धान्यक + मिश्री; आमलकी"],
    ["नाग", "कुष्ठ, प्रमेह, पाण्डु, शोथ", "स्वर्ण भस्म / हरीतकी + मिश्री"],
    ["वङ्ग", "गुल्म, कुष्ठ, प्रमेह, पाण्डु", "मेषशृङ्गी + मिश्री"],
    ["अभ्रक (सचन्द्र)", "प्रमेह, मन्दाग्नि", "गोक्षुर / त्रिफला"],
    ["पारद (अशुद्ध)", "त्वक् विकार, जडता, मृत्यु", "गन्धक रसायन"],
    ["हरताल / मनःशिला", "कुष्ठ, अश्मरी, मूत्रकृच्छ्र, दाह", "जीरक + मिश्री; कूष्माण्ड रस"],
])}""",
    infographic="""
नवरत्न ↔ नवग्रह: माणिक्य-सूर्य · मुक्ता-चन्द्र · प्रवाल-मङ्गल · पन्ना-बुध · पुष्पराग-गुरु · वज्र-शुक्र · नील-शनि · गोमेद-राहु · वैदूर्य-केतु
शोधन: अम्ल · जयन्ती · क्षार · गोदुग्ध · सन्धान/कुलत्थ · तण्डुलीय · नीली · रोचना · त्रिफला""",
    clinical="""
Several drugs here are hazardous in modern terms: asbestos (कौशेयाश्म) is a proven carcinogen and must not be used; litharge and red mercuric oxide are lead and mercury poisons. Gem भस्म are costly and rarely standardised — adulteration (glass, dyed stones) is common, so identity testing (refractive index, specific gravity, XRD) matters.""",
    exam=dict(
        weight="Unit 10 carries 5 marks — usually MCQs (identity, planet, शोधन liquid) and a short note on रत्न or on अशुद्ध भस्म सेवन.",
        long=["Write the नवरत्न with their English names, planets and शोधन."],
        short=["वैक्रान्त", "अशुद्ध भस्म सेवन जन्य विकार", "मृद्दारशृङ्ग", "मृगशृङ्ग भस्म"],
        viva=["Gem of शनि?", "शोधन liquid for तार्क्ष्य?", "What is वर्तलोह?", "Why is कौशेयाश्म not used now?"],
    ),
    q=[
        ("मौक्तिक शोधन liquid (र. र. स.)", ["जयन्ती", "अम्ल", "क्षार", "गोदुग्ध"], 0, "र. र. स. ४/६०"),
        ("Gem of राहु", ["गोमेद", "वैदूर्य", "नील", "पुष्पराग"], 0, "र. र. स. ४/५"),
        ("वैक्रान्त is quenched (शार्ङ्गधर) in", ["हयमूत्र", "गोमूत्र", "तक्र", "काञ्जी"], 0, "शा. म. ११/८६"),
        ("मृद्दारशृङ्ग is", ["lead oxide", "mercuric oxide", "zinc carbonate", "silica"], 0, "litharge PbO"),
    ],
    mistakes=[
        "Pairing वैदूर्य with राहु and गोमेद with केतु — it is the other way round (गोमेद-राहु, वैदूर्य-केतु).",
        "Listing asbestos (कौशेयाश्म) as a usable drug today — it is a known carcinogen.",
    ],
))

# ------------------------------------------------------------------ 24 kalpana III
NOTES.append(dict(
    n=24, units=["y2-rb1-11"], slug="kalpana-sharkara-gudapaka-lavana-kshara-ayaskriti-lepa", srcs=["sg"],
    title="कल्पना निर्माण III — शर्करा, गुडपाक, लवण, क्षार, अयस्कृति, लेप कल्पना",
    unit="Paper I · Unit 11 — Kalpana Nirman III (method of preparation of different dosage forms) · 10 marks · term 2",
    glance="""
Six dosage forms with one example each: शर्करा (herbal syrup — तुलसी अर्क शर्करा), गुडपाक (jaggery confection — मणिभद्र गुड, गुड पिप्पली), लवण (salt calcined with herbs — नारिकेल लवण), क्षार (alkali from plant ash — कदली, चिञ्चा क्षार), अयस्कृति (fermented iron preparation) and लेप (paste for external use — अवल्गुजादि, केशवर्धक लेप).
Each has a temperature step and a confirmatory test: शर्करा and गुडपाक by thread (तन्तु) consistency, क्षार by white crystalline residue, लेप by thickness and fresh use.
शार्ङ्गधर gives the method of क्षार (one part ash to four of water, filtered and evaporated) and the three kinds and thickness of लेप.""",
    objectives=[
        "Describe the general method, temperature control, confirmatory tests, packing and shelf life of शर्करा, गुडपाक, लवण, क्षार, अयस्कृति and लेप.",
        "Differentiate शर्करा कल्पना from a modern syrup.",
        "Give one classical example of each.",
    ],
    terms=[
        ("शर्करा कल्पना", "herbal syrup made with sugar", "unit 11"),
        ("तन्तु / एकतार", "one-thread consistency of syrup", "पाक परीक्षा"),
        ("गुडपाक", "drug cooked in jaggery to a set mass", "मणिभद्र गुड"),
        ("अन्तर्धूम", "calcination in a closed vessel (no smoke escapes)", "लवण / मसी"),
        ("क्षार", "alkali obtained from plant ash", "शा. म. ११/१०२–१०४"),
        ("पानीय / प्रतिसारणीय क्षार", "for drinking / for local application", "शा. म. ११/१०४"),
        ("अयस्कृति", "iron sheets fermented in a herbal decoction", "unit 11"),
        ("लेप / प्रलेप / प्रदेह / आलेप", "external pastes of different thickness", "शा. उ. ११/१–२"),
    ],
    core=f"""
### 4.1 क्षार कल्पना

{shloka("sg-m11", "१०२–१०३", ["क्षीरवृक्षस्य काष्ठानि शुष्काण्यग्नौ प्रदीपयेत्", "नीत्वा तद्भस्म मृत्पात्रे क्षिप्त्वा नीरे चतुर्गुणे", "तन्नीरं क्वाथयेद्वह्नौ यावत्सर्वं विशुष्यति", "ततः पात्रात्समुल्लिख्य क्षारो ग्राह्यः सितप्रभः"], "क्षीरी वृक्ष की सूखी लकड़ियाँ अग्नि में जलाएँ; उसकी भस्म मिट्टी के पात्र में चार गुने जल में डालें [रात भर रखकर ऊपर का स्वच्छ जल लें]; उस जल को अग्नि पर तब तक पकाएँ जब तक सब सूख न जाए; फिर पात्र से खुरचकर श्वेत चमक वाला क्षार लें।", part=True)}

{shloka("sg-m11", "१०४", ["चूर्णाभः प्रतिसार्यः स्यात्पेयः स्यात्क्वाथवत्स्थितः", "इति क्षारद्वयं धीमानुक्तकार्येषु योजयेत्"], "चूर्ण-जैसा [क्षार] प्रतिसारणीय होता है, और क्वाथ की तरह [घोल में] रहने वाला पेय होता है; इस प्रकार दो प्रकार के क्षार को बुद्धिमान बताए कार्यों में प्रयोग करे।")}

Modern AFI method: dry plant (e.g. कदली stem, चिञ्चा bark, अपामार्ग पञ्चाङ्ग) → burn to white ash → ash + 4–6 parts water, stir, stand overnight → decant through 7-fold cloth (21 times) → evaporate the clear liquid → white crystalline क्षार. Shelf life: 5 years (AYUSH 2016). क्षारसूत्र is thread coated 21 times with स्नुही क्षीर, अपामार्ग क्षार and हरिद्रा (AFI Part III).

### 4.2 लेप कल्पना

{shloka("sg-u11", "१–२", ["आलेपस्य च नामानि लिप्तो लेपश्च लेपनम्", "दोषघ्नो विषहा वर्ण्यो मुखलेपस्त्रिधा मतः", "चतुर्भागस्त्रिभागोऽधाङ्गुलोन्नतः", "आर्द्रो व्याधिहरः स स्याच्छुष्को दूषयतिच्छविम्"], "आलेप के नाम हैं — लिप्त, लेप और लेपन; [मुख-]लेप तीन प्रकार का है — दोषघ्न, विषघ्न और वर्ण्य। [लेप की मोटाई] अङ्गुल का चौथाई, तिहाई और आधा होती है; गीला लेप रोग हरता है, सूखा लेप त्वचा को दूषित करता है।", part=True)}

{box("key", "Rules for लेप: apply against the direction of hair (प्रतिलोम), remove as soon as it dries, never re-use, do not apply at night (except some), and use fresh. Examples (syllabus): **अवल्गुजादि लेप** (श्वित्र) and **केशवर्धक लेप** (इन्द्रलुप्त / hair growth). Modern forms: ointment, cream, gel, paste.")}

### 4.3 शर्करा, गुडपाक, लवण, अयस्कृति (textbook / AFI)

{table(["Form", "General method", "Temperature / test", "Example · shelf life"], [
    ["शर्करा", "drug liquid (अर्क, स्वरस, क्वाथ) + sugar (≈ 2–3 parts), heated till dissolved and concentrated", "one-thread (एकतार) consistency; ≈ 105–110 °C; no crystallisation on cooling", "तुलसी अर्क शर्करा · 3 years (AYUSH 2016)"],
    ["गुडपाक", "गुड melted with drug liquid, cooked to पाक, then powders, ghee, honey added", "तन्तुवत्, sinks in water and does not dissolve, sets on cooling", "मणिभद्र गुड, गुड पिप्पली · 3 years"],
    ["लवण", "salt + drug (e.g. नारिकेल filled with सैन्धव) sealed and given अन्तर्धूम पुट", "black, uniform ash-salt mixture", "नारिकेल लवण, अर्क लवण · 5 years"],
    ["क्षार", "as above (शा. म. ११/१०२–१०४)", "white, crystalline, alkaline; dissolves in water", "कदली क्षार, चिञ्चा क्षार · 5 years"],
    ["अयस्कृति", "red-hot iron sheets dipped in herbal क्वाथ, then fermented with honey/jaggery in a sealed jar for months", "iron dissolves; sour-astringent fermented liquid", "अयस्कृति (च. चि. / सु. चि.) · as आसव"],
    ["लेप", "fine powder of drugs ground with water, ghee, oil or juice", "thickness ¼–½ अङ्गुल; apply wet", "अवल्गुजादि, केशवर्धक लेप · fresh use (powder 3 years)"],
])}

{table(["शर्करा कल्पना", "Modern syrup (IP)"], [
    ["sugar added to herbal liquid by eye/पाक परीक्षा", "simple syrup ≈ 66.7% w/w sucrose"],
    ["thread consistency test", "specific gravity, viscosity, pH tests"],
    ["preservation by sugar concentration", "preservatives allowed (e.g. parabens, sodium benzoate within limits)"],
])}""",
    infographic="""
क्षार: पौधा → श्वेत भस्म → ×4 जल → रात भर → नितारना/छानना (21×) → उबालकर सुखाना → श्वेत क्षार (पेय / प्रतिसारणीय)
शर्करा / गुडपाक: द्रव + शर्करा/गुड → मन्द अग्नि → तन्तु परीक्षा → (प्रक्षेप) → भरना
लेप: सूक्ष्म चूर्ण + द्रव → ¼–½ अङ्गुल → गीला रहते ही हटाना""",
    clinical="""
क्षार preparations are strongly alkaline (potassium/sodium carbonates) and corrosive — the basis of क्षार कर्म and क्षारसूत्र (an evidence-backed treatment for anal fistula). Sugar-based शर्करा and गुडपाक must be used carefully in diabetes. लेप correspond to topical semisolids; patch testing reduces contact dermatitis.""",
    exam=dict(
        weight="Unit 11 carries 10 marks; क्षार कल्पना and शर्करा कल्पना are the most asked; लेप types appear as short notes.",
        long=["Describe क्षार कल्पना with its classical and modern method, types and examples."],
        short=["शर्करा कल्पना vs syrup", "गुडपाक — पाक परीक्षा", "लवण कल्पना (नारिकेल लवण)", "लेप — types and rules", "अयस्कृति"],
        viva=["Water ratio for dissolving ash in क्षार?", "Two kinds of क्षार?", "Thickness of लेप?", "Why must लेप be removed when dry?"],
    ),
    q=[
        ("Water for dissolving the ash in क्षार (शार्ङ्गधर)", ["4 times", "equal", "8 times", "16 times"], 0, "नीरे चतुर्गुणे — शा. म. ११/१०२"),
        ("Powder-like क्षार is used as", ["प्रतिसारणीय", "पानीय", "नस्य", "अञ्जन"], 0, "चूर्णाभः प्रतिसार्यः — शा. म. ११/१०४"),
        ("A dry लेप", ["spoils the skin", "is most effective", "cures दोष", "should be re-wetted and kept"], 0, "शुष्को दूषयति छविम् — शा. उ. ११/२"),
        ("Example of लवण कल्पना", ["नारिकेल लवण", "कदली क्षार", "तुलसी अर्क शर्करा", "मणिभद्र गुड"], 0, "NCISM unit 11"),
    ],
    mistakes=[
        "Calling every plant ash a क्षार — क्षार is the water-soluble alkaline salt recovered from the ash, not the ash itself.",
        "Leaving a लेप on till it dries and cracks — remove it while still moist.",
    ],
))

# ------------------------------------------------------------------ 25 chaturvidha rasayana
NOTES.append(dict(
    n=25, units=["y2-rb1-12"], slug="chaturvidha-rasayana-kharaliya-parpati-kupipakva-pottali", srcs=["sg"],
    title="चतुर्विध रसायन — खरलीय, पर्पटी, कूपीपक्व, पोट्टली",
    unit="Paper I · Unit 12 — Chaturvidha Rasayana · 10 marks · term 2",
    glance="""
Mercurial (रस) preparations are grouped by the heat they receive: खरलीय (only trituration in a खरल, no or little heat), पर्पटी (कज्जली melted and pressed into flakes), कूपीपक्व (heated in a sealed glass flask in a वालुका यन्त्र, so the product sublimes to the neck or stays at the bottom) and पोट्टली (कज्जली melted and cast around a drug into a bolus).
Examples (syllabus): श्वासकुठार, वातविध्वंसन (खरलीय); लौह पर्पटी, रस/सुधा पर्पटी (पर्पटी); रससिन्दूर, रसकर्पूर (कूपीपक्व); ताम्रगर्भ, लौहगर्भ / हेमगर्भ पोट्टली (पोट्टली).
शार्ङ्गधर's mercury preparation in a काचकूपी on a sand bath for 12 याम is the classical model of कूपीपक्व; his मृगाङ्क and हेमगर्भ पोट्टली describe the पोट्टली idea.""",
    objectives=[
        "Define and classify चतुर्विध रसायन with examples.",
        "Describe the procedure, equipment, सिद्धि लक्षण and shelf life of each group.",
        "Explain कूपीपक्व रसायन — कूपी preparation, अग्नि क्रम (मृदु, मध्य, तीव्र), गल / तल स्थायी products.",
    ],
    terms=[
        ("खरलीय रसायन", "made by trituration in a खरल", "श्वासकुठार रस"),
        ("पर्पटी", "flake made by pressing molten कज्जली", "रस पर्पटी"),
        ("कूपीपक्व", "cooked in a sealed glass flask", "शा. म. १२/३०–३४"),
        ("पोट्टली", "bolus of कज्जली cast around a drug", "शा. म. १२/८१–८२"),
        ("काचकूपी", "glass flask wrapped in clay-cloth", "कूपीपक्व"),
        ("गलस्थ / तलस्थ", "product at the neck (sublimed) / at the bottom", "रससिन्दूर / स्वर्णवङ्ग"),
        ("क्रमाग्नि", "gradually raised heat", "शा. म. ११/३३, १२/३३"),
    ],
    core=f"""
### 4.1 The four groups

{table(["Group", "Process", "Heat", "Syllabus examples · other"], [
    ["खरलीय", "drugs (often with कज्जली) triturated with भावना liquids, then pills", "nil / sun-dry", "श्वासकुठार, वातविध्वंसन · आनन्दभैरव, आरोग्यवर्धिनी"],
    ["पर्पटी", "कज्जली melted on a greased iron pan over mild fire, poured on a plantain leaf over cow-dung, pressed flat", "mild (just to melt)", "लौह पर्पटी, सुधा/रस पर्पटी · पञ्चामृत, बोल पर्पटी"],
    ["कूपीपक्व", "कज्जली (± metals) in a sealed glass कूपी, heated in वालुका यन्त्र with मृदु → मध्य → तीव्र अग्नि", "high, prolonged (12–48 h)", "रससिन्दूर, रसकर्पूर · मकरध्वज, समीरपन्नग, स्वर्णवङ्ग"],
    ["पोट्टली", "molten कज्जली cast into a bolus around a metal/mineral core, then cooked (e.g. in a sand-filled pot or गन्धक)", "moderate", "ताम्रगर्भ, लौहगर्भ पोट्टली · हेमगर्भ, मृगाङ्क, लोकनाथ"],
])}

### 4.2 कूपीपक्व रसायन — शार्ङ्गधर's model

{shloka("sg-m12", "३०–३१", ["काचकूप्यां विनिक्षिप्य तां च मृद्वस्त्रमुद्रया", "विलिप्य परितो वक्त्रे मुद्रा दत्त्वा च शोषयेत्", "अधः सच्छिद्रपिठरीमध्ये कूपीं निवेशयेत्"], "[मर्दित द्रव्य] काँच की कूपी में डालकर उसे चारों ओर मिट्टी-लिपे वस्त्र से लपेटें, मुख पर मुद्रा देकर सुखाएँ; फिर नीचे छिद्र वाली हाँडी के बीच कूपी रखें।", part=True)}

{shloka("sg-m12", "३२–३३", ["पिठरीं वालुकापूरैर्भृत्वा चाकूपिकागलम्", "निवेश्य चुल्ल्यां तदधः कुर्याद्वह्निं शनैः शनैः", "तस्मादप्यधिकं किञ्चित्पावकं ज्वालयेत्क्रमात्", "एवं द्वादशभिर्यामैर्म्रियते सूतकोत्तमः"], "हाँडी को कूपी के गले तक बालू से भरकर चूल्हे पर रखें और नीचे धीरे-धीरे अग्नि दें; फिर क्रम से उससे कुछ अधिक अग्नि जलाएँ — इस प्रकार बारह याम में उत्तम पारद मारित [भस्म] होता है।")}

{shloka("sg-m12", "३४", ["स्फोटयेत्स्वाङ्गशीतं तमूर्ध्वगं गन्धकं त्यजेत्", "अधः स्थं मृतसूतं च सर्वकर्मसु योजयेत्"], "स्वाङ्गशीत होने पर उसे फोड़ें; ऊपर गए गन्धक को त्याग दें और नीचे स्थित मृत पारद को सब कर्मों में प्रयोग करें।")}

{box("key", "Textbook steps for रससिन्दूर: कज्जली (+ भावना with वटाङ्कुर रस) → कूपी 7 layers of कपड़मिट्टी, filled to ⅓ → वालुका यन्त्र → मृदु अग्नि (≈ 150–250 °C, sulphur melts and fumes) → मध्य (≈ 250–450 °C, fumes; clear the neck with a hot शलाका) → तीव्र (≈ 450–650 °C, flame at the mouth stops — cork the कूपी) → स्वाङ्गशीत → break the कूपी → red crystalline HgS at the neck (गलस्थ). Temperatures vary by study.")}

### 4.3 पोट्टली — शार्ङ्गधर's rule

{shloka("sg-m12", "८१–८२", ["मधुना लेहयेच्छर्दिहिक्काकोपस्य शान्तये विधिरेष प्रयोज्यस्तु सर्वस्मिन्पोट्टलीरसे", "मृगाङ्के हेमगर्भे च मौक्तिकाख्ये रसेषु च"], "छर्दि और हिक्का के प्रकोप की शान्ति के लिए मधु के साथ चटाएँ; यह विधि सब पोट्टली रसों में — मृगाङ्क, हेमगर्भ और मौक्तिक नाम के रसों में — प्रयोग करनी चाहिए।", part=True)}

शार्ङ्गधर's लोकनाथ / मृगाङ्क / हेमगर्भ पोट्टली (म. १२/५८–११२) are cooked in a sealed सम्पुट or salt-filled pot by गजपुट or भूधर यन्त्र; textbook ताम्रगर्भ / लौहगर्भ पोट्टली cast molten कज्जली around a ताम्र or लौह core and cook it in melted गन्धक until the bolus sinks (सिद्धि).

### 4.4 पर्पटी — key points

- कज्जली is melted at low heat (just above sulphur's melting point); overheating burns sulphur and spoils the पर्पटी.
- सिद्धि लक्षण: shiny black, brittle flakes that break with a sound; no free mercury globules.
- Used mainly in ग्रहणी, अतिसार, पाण्डु, शोथ with a graded dose schedule (वर्धमान / हीयमान) and strict पथ्य (तक्र, दुग्ध).
- Shelf life of रस योग, पर्पटी, कूपीपक्व: no expiry ("better with age"), AYUSH 2016.""",
    infographic="""
खरलीय (घोटना) → पर्पटी (पिघलाकर दबाना) → पोट्टली (पिघलाकर गोला ढालना) → कूपीपक्व (बन्द कूपी, बालू-यन्त्र, १२–४८ घण्टे)
कूपीपक्व अग्नि: मृदु → मध्य → तीव्र → मुख-बन्द → स्वाङ्गशीत → गलस्थ (रससिन्दूर) / तलस्थ (स्वर्णवङ्ग)""",
    clinical="""
Most mercurial रसायन are mercury sulphide (HgS) in different crystal forms — red (रससिन्दूर, cinnabar) or black (कज्जली, पर्पटी, metacinnabar). HgS is poorly absorbed, but chronic or high-dose use can still raise mercury levels; रसकर्पूर (mercurous chloride) is more toxic. All are Schedule E(1) products: prescription use, short courses, and monitoring.""",
    exam=dict(
        weight="Unit 12 carries 10 marks; कूपीपक्व रसायन (रससिन्दूर) is a regular long question; पर्पटी and पोट्टली are short notes.",
        long=["Describe कूपीपक्व रसायन with रससिन्दूर — equipment, अग्नि क्रम, सिद्धि लक्षण, uses.", "Classify चतुर्विध रसायन with examples."],
        short=["पर्पटी कल्पना", "पोट्टली कल्पना", "खरलीय रसायन", "रसकर्पूर"],
        viva=["Where does रससिन्दूर collect in the कूपी?", "Why is the कूपी mouth corked late?", "Example of a तलस्थ कूपीपक्व?", "Base material of पर्पटी?"],
    ),
    q=[
        ("शार्ङ्गधर's कूपी पाक of पारद lasts", ["12 याम", "3 याम", "1 दिन", "7 दिन"], 0, "द्वादशभिर्यामैः — शा. म. १२/३३"),
        ("In that method the upper portion (ऊर्ध्वग) discarded is", ["गन्धक", "पारद", "अभ्रक", "ताम्र"], 0, "ऊर्ध्वगं गन्धकं त्यजेत् — शा. म. १२/३४"),
        ("Example of पर्पटी रसायन", ["लौह पर्पटी", "रससिन्दूर", "श्वासकुठार", "हेमगर्भ"], 0, "NCISM unit 12"),
        ("रससिन्दूर collects at the", ["neck of the कूपी", "bottom of the कूपी", "sand bath", "cork"], 0, "गलस्थ product"),
    ],
    mistakes=[
        "Corking the कूपी at the start — the mouth is closed only after sulphur fumes stop; early sealing can burst the कूपी.",
        "Calling पर्पटी a कूपीपक्व preparation — पर्पटी needs only enough heat to melt कज्जली.",
    ],
))
