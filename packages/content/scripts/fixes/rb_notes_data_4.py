"""AyUG-RB notes 32-37 (Paper II units 5, 7-12). AaptaKosha editorial, AI-drafted (Dec 2026)."""
from rb_notes_lib import shloka, box, table

NOTES = []

# ------------------------------------------------------------------ 32 aushadhi kalpa II (herbal compounds)
NOTES.append(dict(
    n=32, units=["y2-rb2-5"], slug="aushadhi-kalpa-herbal-compound-formulations", srcs=["sg"],
    title="औषधि कल्प II — क्वाथ, चूर्ण, वटी, गुग्गुलु, अवलेह, घृत, तैल, आसव-अरिष्ट, मलहर योग",
    unit="Paper II · Unit 5 — Aushadhi Kalpa II (compound drugs / formulations) · 15 marks · term 3",
    glance="""
Unit 5 lists 25 mainly herbal compound formulations from AFI and classical texts; know each one's dosage form, key ingredients, dose, अनुपान and main use.
योगराज गुग्गुलु and कैशोर गुग्गुलु come straight from शार्ङ्गधर मध्यम खण्ड ७, which also gives their disease-wise अनुपान.
Group them by system to remember: ज्वर (सुदर्शन, संजीवनी), वात (योगराज, नारायण तैल, सिंहनाद), त्वक् (महामञ्जिष्ठादि, गन्धकाद्य मलहर), स्त्री रोग (अशोकारिष्ट, कुमार्यासव), ग्रहणी (कुटजारिष्ट, बिल्वादि), मानस (ब्राह्मी घृत, पञ्चगव्य घृत).""",
    objectives=[
        "Give dosage form, key ingredients, dose, अनुपान and indications of the Unit 5 formulations.",
        "Quote शार्ङ्गधर for योगराज and कैशोर गुग्गुलु.",
        "State precautions (alcohol in आसव-अरिष्ट, sugar in अवलेह, गुग्गुलु in pregnancy, etc.).",
    ],
    terms=[
        ("गुग्गुलु कल्पना", "pills with purified गुग्गुलु as the binder", "शा. म. ७/५६–९१"),
        ("मलहर", "ointment", "गन्धकाद्य मलहर"),
        ("लेपगुटी", "pill rubbed with water and applied as लेप", "AFI III"),
        ("रसायन", "rejuvenative", "योगराज (शा. म. ७/६२)"),
    ],
    core=f"""
### 4.1 योगराज and कैशोर गुग्गुलु (शार्ङ्गधर)

{shloka("sg-m7", "६२–६३", ["गुटिकाः शाणमात्रास्तु कृत्वा ग्राह्या यथोचिताः", "गुग्गुलुर्योगराजोऽय त्रिदोषघ्नो रसायनः", "मैथुनाहारपानानां त्यागो नैवात्र विद्यते"], "एक शाण की गुटिकाएँ बनाकर उचित मात्रा में लें; यह योगराज गुग्गुलु त्रिदोषनाशक और रसायन है; इसमें मैथुन, आहार और पान का त्याग [परहेज़] आवश्यक नहीं है।", part=True)}

{shloka("sg-m7", "७९", ["हन्ति सर्वामयान्नित्यमुपयुक्तो रसायनः", "केशोरकाभिधानोऽय गुग्गुलुः कान्तिकारकः"], "नित्य उपयोग करने पर यह रसायन सब रोगों को नष्ट करता है; यह कैशोरक नाम का गुग्गुलु कान्ति बढ़ाने वाला है।")}

### 4.2 Formulation table (AFI-based summary)

{table(["Formulation", "Key ingredients", "Dose · अनुपान", "Main uses"], [
    ["दशमूल क्वाथ", "बृहत् + लघु पञ्चमूल", "50–100 ml", "वात रोग, शोथ, सूतिका"],
    ["महामञ्जिष्ठादि क्वाथ", "मञ्जिष्ठा, निम्ब, गुडूची, त्रिफला आदि", "50–100 ml", "कुष्ठ, वातरक्त, रक्तदुष्टि"],
    ["पुष्यानुग चूर्ण", "पाठा, जम्बू-आम्र मज्जा, लोध्र, मोचरस आदि", "3–6 g · तण्डुलोदक + मधु", "प्रदर, रक्तस्राव"],
    ["सुदर्शन चूर्ण", "किराततिक्त + ~50 drugs", "3–6 g · जल", "ज्वर (विषमज्वर)"],
    ["लवण भास्कर चूर्ण", "पञ्च लवण, त्रिकटु, धान्यक, जीरक आदि", "3–6 g · तक्र", "अग्निमान्द्य, गुल्म, विबन्ध"],
    ["बिल्वादि गुटिका", "बिल्व, सुरसा, करञ्ज, त्रिकटु आदि; अजामूत्र", "250–500 mg", "विष, अजीर्ण, विसूचिका"],
    ["चित्रकादि गुटिका", "चित्रक, पिप्पलीमूल, लवण, हिङ्गु आदि", "250–500 mg", "आम, अग्निमान्द्य"],
    ["संजीवनी वटी", "विडङ्ग, त्रिकटु, त्रिफला, वत्सनाभ, भल्लातक; गोमूत्र", "125–250 mg · आर्द्रक", "सन्निपात ज्वर, अजीर्ण"],
    ["व्योषादि वटी", "त्रिकटु, तालीस, चव्य आदि", "250–500 mg · चूसने हेतु", "कास, प्रतिश्याय, स्वरभेद"],
    ["बाल चतुर्भद्र", "मुस्ता, पिप्पली, अतिविषा, कर्कटशृङ्गी", "125–250 mg · मधु", "बाल ज्वर, कास, अतिसार"],
    ["सिंहनाद गुग्गुलु", "गुग्गुलु, त्रिफला, गन्धक, एरण्ड तैल", "1–3 g · उष्णोदक", "आमवात"],
    ["योगराज गुग्गुलु", "गुग्गुलु + 20 herbs + त्रिफला; some versions bhasmas (शा. म. ७/५६–६२)", "1–2 g · रास्नादि क्वाथ आदि", "वात रोग, आमवात, संधिवात"],
    ["च्यवनप्राशावलेह", "आमलकी + दशमूल, अष्टवर्ग आदि", "10–20 g · दुग्ध", "कास, श्वास, रसायन"],
    ["दाडिमावलेह", "दाडिम स्वरस, शर्करा, त्रिजात", "10–20 g", "अतिसार, अरुचि, छर्दि"],
    ["पञ्चगव्य घृत", "गोमय रस, गोमूत्र, दुग्ध, दधि, घृत", "10–20 g", "अपस्मार, उन्माद, ज्वर"],
    ["ब्राह्मी घृत", "ब्राह्मी स्वरस, वचा, कुष्ठ, शङ्खपुष्पी", "10–20 g", "उन्माद, अपस्मार, मेधा"],
    ["नारायण तैल", "बिल्व, अश्वगन्धा, बृहती आदि + शतावरी, दुग्ध", "external; 5–10 drops", "वात रोग, पक्षाघात"],
    ["नीलीभृङ्गादि तैल", "नीली, भृङ्गराज, आमलकी, नारिकेल तैल", "external", "खालित्य, पालित्य"],
    ["पञ्चगुण तैल", "हरीतकी, बिभीतक, आमलकी, निम्ब, सिक्थक आदि", "external", "व्रण, कर्णशूल, सन्धिशूल"],
    ["अरविन्दासव", "अरविन्द, उशीर, मञ्जिष्ठा आदि", "5–10 ml (बाल)", "बालरोग, बलवर्धन"],
    ["अशोकारिष्ट", "अशोक त्वक्, धातकी, जीरक, मुस्ता आदि", "12–24 ml", "प्रदर, रक्तस्राव, कष्टार्तव"],
    ["कुमार्यासव", "कुमारी स्वरस + लौह आदि", "12–24 ml", "यकृत्, गुल्म, कष्टार्तव"],
    ["कुटजारिष्ट", "कुटज, मृद्वीका, धातकी आदि", "12–24 ml", "ग्रहणी, अतिसार"],
    ["गन्धकाद्य मलहर", "शुद्ध गन्धक, सिक्थक, तैल", "external", "पामा, कण्डू, दद्रु"],
    ["लेप गुटी", "रक्तचन्दन, गैरिक आदि (AFI III)", "external लेप", "शोथ, वेदना"],
])}

{box("key", "Precautions: आसव-अरिष्ट contain self-generated alcohol (≈ 5–10%); अवलेह and शर्करा-rich forms in diabetes; गुग्गुलु forms may irritate the stomach — avoid in pregnancy unless indicated; संजीवनी वटी contains वत्सनाभ and भल्लातक (Schedule E(1)).")}""",
    infographic="""
ज्वर: सुदर्शन · संजीवनी · बाल चतुर्भद्र | वात: योगराज · सिंहनाद · नारायण · दशमूल | त्वक्: महामञ्जिष्ठादि · गन्धकाद्य मलहर
स्त्री: अशोकारिष्ट · पुष्यानुग · कुमार्यासव | पाचन: लवण भास्कर · चित्रकादि · बिल्वादि · कुटजारिष्ट | मानस: ब्राह्मी · पञ्चगव्य | रसायन: च्यवनप्राश""",
    clinical="""
Several of these have modern evidence: Dashmool for inflammatory pain, Mahamanjishthadi for skin disease, Sudarshan for fever, Brahmi ghrita for cognition (studies of Bacopa). Interaction checks matter — e.g. गुग्गुलु with anticoagulants or thyroid drugs, alcohol-containing अरिष्ट with sedatives or metronidazole.""",
    exam=dict(
        weight="Paper II Unit 5 carries 15 marks: a long question on one formulation (योगराज गुग्गुलु, च्यवनप्राश, अशोकारिष्ट, सुदर्शन चूर्ण are common) plus short notes.",
        long=["Describe योगराज गुग्गुलु according to शार्ङ्गधर with अनुपान and indications.", "Describe च्यवनप्राश — ingredients, method, dose and uses."],
        short=["अशोकारिष्ट", "सुदर्शन चूर्ण", "नारायण तैल", "लवण भास्कर चूर्ण", "ब्राह्मी घृत"],
        viva=["अनुपान of लवण भास्कर?", "Which गुग्गुलु has no dietary restrictions per शार्ङ्गधर?", "Main ingredient of कुमार्यासव?", "Dose of अरिष्ट?"],
    ),
    q=[
        ("'मैथुनाहारपानानां त्यागो नैवात्र विद्यते' is said of", ["योगराज गुग्गुलु", "कैशोर गुग्गुलु", "त्रिफला गुग्गुलु", "गोक्षुरादि गुग्गुलु"], 0, "शा. म. ७/६३"),
        ("Main use of सुदर्शन चूर्ण", ["ज्वर", "प्रदर", "अर्श", "कुष्ठ"], 0, "AFI"),
        ("अनुपान of लवण भास्कर चूर्ण", ["तक्र", "दुग्ध", "मधु", "घृत"], 0, "AFI"),
    ],
    mistakes=[
        "Writing कैशोर गुग्गुलु's main use as मेदोरोग — its classical uses are वातरक्त, कुष्ठ, व्रण (शा. म. ७/७७–७८).",
    ],
))

# ------------------------------------------------------------------ 33 nutraceuticals
NOTES.append(dict(
    n=33, units=["y2-rb2-7"], slug="nutraceuticals-ayurveda", srcs=["none"],
    title="Nutraceuticals — Ayurvedic perspective, types, and eight classical examples",
    unit="Paper II · Unit 7 — Nutraceuticals · 5 marks · term 3",
    glance="""
A nutraceutical is a food or food component that gives health benefits beyond basic nutrition — the term joins 'nutrition' and 'pharmaceutical'.
Ayurveda's equivalents are पथ्य कल्पना (dietary preparations), रसायन and वाजीकरण preparations made from foods: अवलेह, मोदक, क्षीरपाक, मन्थ, घृत.
NCISM gives one example per health category: कूष्माण्ड अवलेह (general), प्रीणन मोदक (paediatric), च्यवनप्राश (geriatric), फल घृत (reproductive), सौभाग्य शुण्ठी पाक and शतावरी घृत (women), अर्जुन / रसोन क्षीरपाक (heart), खर्जूरादि मन्थ (sport), ब्रह्म रसायन (mental health).
In India such products are regulated by FSSAI (Nutraceuticals Regulations; Ayurveda Aahara Regulations 2022).""",
    objectives=[
        "Define nutraceutical; classify (dietary supplements, functional foods, medical foods, probiotics/prebiotics, etc.).",
        "Explain the Ayurvedic perspective (आहार as औषध, पथ्य, रसायन).",
        "Describe the eight syllabus examples with main ingredients, benefits and a basic nutritional-value calculation.",
    ],
    terms=[
        ("पथ्य कल्पना", "dietary preparations (मण्ड, पेया, यवागू, यूष …)", "Unit 7 (Paper I)"),
        ("क्षीरपाक", "drug boiled in milk and water till milk remains", "अर्जुन क्षीरपाक"),
        ("मन्थ", "churned drink", "खर्जूरादि मन्थ"),
        ("पाक", "confection cooked with sugar/jaggery", "सौभाग्य शुण्ठी पाक"),
        ("रसायन", "rejuvenative", "ब्रह्म रसायन"),
    ],
    core=f"""
### 4.1 Types (modern)

{table(["Type", "Example"], [
    ["Dietary supplements", "vitamin/mineral tablets, herbal capsules"],
    ["Functional foods", "fortified flour, omega-3 eggs, turmeric milk"],
    ["Medical foods", "formulas for specific diseases under supervision"],
    ["Probiotics / prebiotics", "curd, buttermilk (तक्र), inulin"],
    ["Phytochemicals / nutrients", "polyphenols, carotenoids, curcumin"],
    ["Non-Indian examples", "ginseng, spirulina, fish oil, glucosamine, green tea, echinacea"],
])}

### 4.2 Ayurvedic perspective

आहार is called महाभैषज्य; पथ्य decides the success of चिकित्सा; रसायन and वाजीकरण preparations are largely food-based (milk, ghee, honey, sugar, fruits). Dietary dosage forms — मण्ड, पेया, विलेपी, यवागू, यूष, कृशरा, तक्र, खड, काम्बलिक, राग, षाडव — are the classical 'functional foods'.

### 4.3 The eight syllabus examples

{table(["Category", "Preparation", "Key ingredients", "Benefit"], [
    ["General health", "कूष्माण्ड अवलेह", "कूष्माण्ड (ash gourd), घृत, शर्करा, त्रिकटु, त्रिजात", "बल, रक्तपित्त, क्षय"],
    ["Paediatric", "प्रीणन मोदक (काश्यप)", "cereals/pulses, घृत, गुड, nuts (as per text)", "growth, nourishment"],
    ["Geriatric", "च्यवनप्राश अवलेह", "आमलकी, दशमूल, अष्टवर्ग, घृत, मधु", "रसायन, immunity, श्वसन"],
    ["Reproductive", "फल घृत", "मञ्जिष्ठा, मधुयष्टी, त्रिफला, शतावरी … in घृत + दुग्ध", "वन्ध्यत्व, गर्भाशय दोष"],
    ["Women's health", "सौभाग्य शुण्ठी पाक; शतावरी घृत", "शुण्ठी, घृत, दुग्ध, शर्करा; शतावरी", "सूतिका, स्तन्यवर्धन; स्त्री रसायन"],
    ["Cardio-protective", "अर्जुन क्षीरपाक; रसोन क्षीरपाक", "अर्जुन त्वक् / रसोन + दुग्ध + जल", "हृद्रोग, lipid control"],
    ["Sports", "खर्जूरादि मन्थ", "खर्जूर, मृद्वीका, दाडिम, आमलकी … in water", "energy, rehydration, श्रमहर"],
    ["Mental health", "ब्रह्म रसायन", "हरीतकी, आमलकी, शङ्खपुष्पी, ब्राह्मी, घृत, मधु", "मेधा, stress, रसायन"],
])}

### 4.4 Nutritional-value calculation (method)

1. List each ingredient with its weight in one dose.
2. Take its energy, carbohydrate, protein, fat and key micronutrients per 100 g from Indian Food Composition Tables (NIN, 2017).
3. Multiply by (weight ÷ 100) and add up for the dose.
4. Example: 10 g च्यवनप्राश is mostly sugar and ghee — roughly 30–35 kcal per 10 g (manufacturer labels vary); a diabetic would count this carbohydrate.

{box("key", "क्षीरपाक rule (textbook): drug 1 part, milk 8 parts, water 32 parts, boil till only milk (8 parts) remains. Regulation: such foods are sold under FSSAI as 'Ayurveda Aahara' or health supplements, and may not claim to cure a disease.")}""",
    infographic="""
Nutraceutical = Nutrition + Pharmaceutical | आयुर्वेद: आहार = महाभैषज्य → पथ्य + रसायन + वाजीकरण
General कूष्माण्ड अवलेह · बाल प्रीणन मोदक · वृद्ध च्यवनप्राश · प्रजनन फल घृत · स्त्री शुण्ठी पाक / शतावरी घृत · हृदय अर्जुन/रसोन क्षीरपाक · खेल खर्जूरादि मन्थ · मन ब्रह्म रसायन""",
    clinical="""
Evidence exists for some: Arjuna bark in stable angina and lipid lowering (small trials), garlic for modest BP/lipid reduction, Shatavari as a galactagogue (limited data), Chyawanprash as an immunomodulator. Sugar-heavy अवलेह and पाक need caution in diabetes; garlic adds to anticoagulant effect.""",
    exam=dict(
        weight="Unit 7 carries 5 marks — a short note on nutraceuticals and one example, plus MCQs matching category to preparation.",
        long=["Define nutraceuticals. Describe the Ayurvedic perspective with examples for each health category."],
        short=["अर्जुन क्षीरपाक", "फल घृत", "खर्जूरादि मन्थ", "Nutritional-value calculation"],
        viva=["Example for paediatric health?", "क्षीरपाक ratio?", "Regulator for nutraceuticals in India?", "One non-Indian nutraceutical?"],
    ),
    q=[
        ("Syllabus example for sports endeavour", ["खर्जूरादि मन्थ", "फल घृत", "ब्रह्म रसायन", "कूष्माण्ड अवलेह"], 0, "NCISM Unit 7"),
        ("Regulator of nutraceuticals in India", ["FSSAI", "CDSCO", "NABH", "BIS"], 0, "FSS Act 2006"),
        ("क्षीरपाक: milk to water ratio", ["1 : 4", "1 : 1", "1 : 8", "4 : 1"], 0, "8 parts milk, 32 parts water"),
    ],
    mistakes=[
        "Marketing a nutraceutical with a disease-cure claim — that makes it a drug in law.",
    ],
))

# ------------------------------------------------------------------ 34 anupana
NOTES.append(dict(
    n=34, units=["y2-rb2-8"], slug="anupana-prayoga", srcs=["sg"],
    title="अनुपान प्रयोग — गुण, चयन, उद्देश्य, निषेध; एक कल्प, अनेक अनुपान (योगराज, कैशोर, काङ्कायन …)",
    unit="Paper II · Unit 8 — Anupana Prayoga for Aushadhi Kalpa · 5 marks · term 3",
    glance="""
अनुपान is the vehicle taken with or after a medicine; शार्ङ्गधर compares it to oil spreading on water — it carries the drug quickly through the body.
It is chosen by दोष, औषध, रोग/रोगी and आहार; the same formulation treats different diseases with different अनुपान (एक कल्प — व्याधि अनुसार अनेक अनुपान).
शार्ङ्गधर gives full अनुपान lists for योगराज गुग्गुलु, कैशोर गुग्गुलु and काङ्कायन गुटिका; रसतरङ्गिणी does the same for रससिन्दूर and रस पर्पटी (verses not yet in this app).""",
    objectives=[
        "Define अनुपान and explain its properties and purpose.",
        "List factors for selecting अनुपान and its contraindications.",
        "Give disease-wise अनुपान of योगराज गुग्गुलु, कैशोर गुग्गुलु, काङ्कायन गुटिका (शार्ङ्गधर) and of नारायण चूर्ण, रससिन्दूर, रस पर्पटी (textbook).",
    ],
    terms=[
        ("अनुपान", "vehicle taken after/with a medicine", "शा. म. ६/४–५"),
        ("सहपान", "vehicle taken together with the medicine", "textbook"),
        ("दोषानुसार अनुपान", "vehicle chosen by दोष", "शा. म. ६/४"),
        ("व्याधि अनुसार अनुपान", "vehicle chosen by disease", "शा. म. ७/६६–६९"),
    ],
    core=f"""
### 4.1 Meaning and quantity

{shloka("sg-m6", "५", ["यथा तैलं जले क्षिप्तं क्षणेनैव प्रसर्पति", "अनुपानबलादङ्गे तथा सर्पति भेषजम्"], "जैसे जल में डाला गया तैल क्षण भर में फैल जाता है, वैसे ही अनुपान के बल से औषध शरीर में फैल जाती है।")}

Quantity (शा. म. ६/४, Note 6): for चूर्ण, अवलेह, गुटिका, कल्क — ३, २, १ पल in वात, पित्त, कफ रोग.

### 4.2 Properties, selection, purpose, contraindications

{table(["Point", "Summary (textbook)"], [
    ["गुण of a good अनुपान", "opposite to the दोष but not to the धातु; compatible with the drug; palatable; promotes digestion and spread"],
    ["Selection — दोष", "वात: तैल, उष्णोदक, मांसरस · पित्त: घृत, दुग्ध, शर्करा जल · कफ: मधु, उष्णोदक, त्रिफला क्वाथ"],
    ["Selection — औषध", "must not neutralise or clash with the drug (e.g. गुग्गुलु with उष्णोदक)"],
    ["Selection — रोग / रोगी", "disease-specific क्वाथ; age, अग्नि, season, सात्म्य"],
    ["Selection — आहार", "after a meal of a given type (e.g. शीत जल after मधु-rich food is avoided)"],
    ["Purpose", "carries the drug (योगवाही), increases its action, masks taste, eases swallowing, directs it to the site, reduces side effects"],
    ["Contraindications (water as अनुपान)", "ऊर्ध्वजत्रु रोग, श्वास, कास, हिक्का, उरःक्षत, स्वरभेद — avoid water after meals; also after स्नेहपान etc. (textbook)"],
])}

### 4.3 एक कल्प — अनेक अनुपान (शार्ङ्गधर)

{shloka("sg-m7", "६६–६८", ["रास्नादिक्वाथसंयुक्तो विविधं हन्ति मारुतम्", "काकोल्यादिशृतात्पित्तं कफमारग्वधादिना", "दार्वीशृतेन मेहांश्च गोमूत्रेण च पाण्डुताम्", "मेदोवृद्धिं च मधुना कुष्ठं निम्बशृतेन वा", "छिन्नाक्वाथेन वातास्रं शोथं शूलं कणाशृतात्"], "[योगराज गुग्गुलु] रास्नादि क्वाथ के साथ अनेक वात-रोगों को, काकोल्यादि क्वाथ से पित्त को, आरग्वधादि से कफ को, दारुहरिद्रा क्वाथ से प्रमेहों को, गोमूत्र से पाण्डु को, मधु से मेदोवृद्धि को, निम्ब क्वाथ से कुष्ठ को, गुडूची क्वाथ से वातरक्त को और पिप्पली क्वाथ से शोथ और शूल को नष्ट करता है।", part=True)}

{shloka("sg-m7", "७६–७७", ["गुटिकाः शाणमात्रेण युञ्ज्याद् दोषाद्यपेक्षया", "अनुपाने भिषग्दद्यात्कोष्णं नीरं पयोऽथवा", "मञ्जिष्ठादिशृतं वाऽपि युक्तियुक्तमतः परम्"], "[कैशोर गुग्गुलु की] एक शाण की गुटिकाएँ दोष आदि का विचार करके दें; अनुपान में वैद्य गुनगुना जल या दूध, अथवा युक्तिपूर्वक मञ्जिष्ठादि क्वाथ दे।", part=True)}

{shloka("sg-m7", "५४–५५", ["पिबेत्काङ्कायनप्रोक्तां गुटिकां गुल्मनाशिनीम्", "मद्येन वातिकं गुल्मं गोक्षीरेण च पैत्तिकम्", "मूत्रेण कफगुल्मं च दशमूलैस्त्रिदोषजम्", "उष्ट्रीदुग्धेन नारीणां रक्तगुल्मं निवारयेत्"], "काङ्कायन द्वारा कही गई गुल्मनाशिनी गुटिका पिएँ — मद्य के साथ वातज गुल्म, गोदुग्ध से पित्तज, गोमूत्र से कफज, दशमूल [क्वाथ] से त्रिदोषज और ऊँटनी के दूध से स्त्रियों का रक्त-गुल्म दूर करती है।", part=True)}

{table(["योग", "Disease → अनुपान"], [
    ["योगराज गुग्गुलु (शा. म. ७/६६–६९)", "वात → रास्नादि क्वाथ · पित्त → काकोल्यादि · कफ → आरग्वधादि · प्रमेह → दार्वी क्वाथ · पाण्डु → गोमूत्र · मेदोवृद्धि → मधु · कुष्ठ → निम्ब क्वाथ · वातरक्त → गुडूची क्वाथ · शोथ-शूल → पिप्पली क्वाथ · मूषक विष → पाटला क्वाथ · नेत्ररोग → त्रिफला क्वाथ · उदर → पुनर्नवादि क्वाथ"],
    ["कैशोर गुग्गुलु (शा. म. ७/७६–८०)", "कोष्ण जल / दुग्ध / मञ्जिष्ठादि क्वाथ · नेत्र रोग → वासादि · गुल्म → वरुणादि · व्रण-कुष्ठ → खदिर क्वाथ"],
    ["काङ्कायन गुटिका (शा. म. ७/५३–५५)", "वातज गुल्म → मद्य · पित्तज → गोदुग्ध · कफज → गोमूत्र · त्रिदोषज → दशमूल · रक्तगुल्म → उष्ट्री दुग्ध"],
    ["नारायण चूर्ण (शा. म. ६, textbook)", "उदर → तक्र · गुल्म → बदर क्वाथ · आनाह → सुरा · वातरोग → प्रसन्ना · विबन्ध → दधि मण्ड · अर्श → दाडिम रस · अजीर्ण → उष्णोदक"],
    ["रससिन्दूर (र. त. ६, textbook)", "ज्वर → तुलसी/आर्द्रक रस · कास-श्वास → वासा रस + मधु · वाजीकरण → पान, मधु, दुग्ध · हृद्रोग → अर्जुन क्षीरपाक"],
    ["रस पर्पटी (र. त. ६, textbook)", "ग्रहणी → भुना जीरा + मधु, तक्र पथ्य · अतिसार → कुटज · शोथ → पुनर्नवा"],
])}""",
    infographic="""
अनुपान = वाहन: औषध → (तैल जल में जैसे) → शरीर में फैलाव
चयन: दोष · औषध · रोग/रोगी · आहार | मात्रा: वात ३ पल · पित्त २ · कफ १ (चूर्ण/अवलेह/गुटिका/कल्क)
योगराज: रास्नादि (वात) · काकोल्यादि (पित्त) · आरग्वधादि (कफ) · दार्वी (प्रमेह) · गोमूत्र (पाण्डु) · मधु (मेद) · निम्ब (कुष्ठ)""",
    clinical="""
Modern parallels: vehicles change absorption (fat-soluble drugs with ghee/milk; honey as a demulcent; warm water speeds gastric emptying). Some अनुपान carry their own risks — मद्य in liver disease, गोमूत्र and sugars in particular patients — so the physician adapts them, as शार्ङ्गधर himself allows (युक्तियुक्तम्).""",
    exam=dict(
        weight="Unit 8 carries 5 marks; the अनुपान list of योगराज or कैशोर गुग्गुलु and the purpose of अनुपान are the usual questions.",
        long=["Define अनुपान; describe its properties, selection and purpose with examples of one formulation used with different अनुपान."],
        short=["अनुपान of योगराज गुग्गुलु", "काङ्कायन गुटिका", "Contraindications of अनुपान"],
        viva=["Simile for अनुपान in शार्ङ्गधर?", "अनुपान of योगराज in पाण्डु?", "अनुपान of काङ्कायन in पित्तज गुल्म?", "अनुपान quantity in कफ रोग?"],
    ),
    q=[
        ("योगराज गुग्गुलु in प्रमेह is given with", ["दार्वी क्वाथ", "गोमूत्र", "मधु", "निम्ब क्वाथ"], 0, "दार्वीशृतेन मेहांश्च — शा. म. ७/६७"),
        ("काङ्कायन गुटिका in कफज गुल्म", ["मूत्र", "मद्य", "गोक्षीर", "दशमूल"], 0, "मूत्रेण कफगुल्मं — शा. म. ७/५५"),
        ("शार्ङ्गधर compares अनुपान to", ["oil spreading on water", "fire in grass", "wind in sails", "salt in water"], 0, "यथा तैलं जले क्षिप्तं — शा. म. ६/५"),
    ],
    mistakes=[
        "Reversing the ३-२-१ पल order — वात gets the most अनुपान (३ पल), कफ the least (१ पल).",
    ],
))

# ------------------------------------------------------------------ 35 aushadhi prayoga marga
NOTES.append(dict(
    n=35, units=["y2-rb2-9"], slug="aushadhi-prayoga-marga", srcs=["none"],
    title="औषधि प्रयोग मार्ग — routes of drug administration (मुख, नासा, कर्ण, अक्षि, त्वक्, गुद, मूत्र मार्ग, योनि)",
    unit="Paper II · Unit 9 — Aushadhi Prayoga Marga · 10 marks · term 3",
    glance="""
Ayurveda uses eight main routes: मुख (oral), नासा (nasal), कर्ण (ear), अक्षि (eye), त्वक् (skin), गुद (rectal), मूत्र मार्ग (urethral — उत्तर बस्ति) and योनि (vaginal).
Each route has its dosage forms: oral — वटी, चूर्ण, आसव, कषाय, अवलेह, स्नेह; nasal — चूर्ण, तैल, स्वरस, अर्क; skin — लेप, मलहर, अभ्यङ्ग, उपनाह; rectal — वर्ति, बस्ति.
Local routes act faster on the organ and spare digestion, but need sterile, correctly prepared forms; the oral route is simplest but depends on अग्नि.
NCISM lists specific examples: शिरोधारा with तक्र, अस्थिभग्न with मुरिवेण्ण तैल, व्रण with जात्यादि तैल, इन्द्रलुप्त with इच्छाभेदी रस (local) and more.""",
    objectives=[
        "List the routes of drug administration in Ayurveda with the dosage forms used for each.",
        "Explain advantages, disadvantages and probable mode of action for each route.",
        "Give the syllabus examples for the cutaneous route.",
    ],
    terms=[
        ("नस्य", "nasal administration", "नासा मार्ग"),
        ("कर्णपूरण", "filling the ear with oil", "कर्ण मार्ग"),
        ("तर्पण / अञ्जन / आश्च्योतन", "eye procedures", "अक्षि मार्ग"),
        ("लेप, आलेप, प्रलेप, प्रदेह", "external pastes", "त्वक् मार्ग"),
        ("उद्वर्तन", "dry powder massage upwards", "त्वक् मार्ग"),
        ("वर्ति", "suppository / wick", "गुद मार्ग"),
        ("उत्तर बस्ति", "urethral / vaginal-uterine enema", "मूत्र मार्ग"),
        ("योनि पिचु / धावन / धूपन", "vaginal tampon / douche / fumigation", "योनि मार्ग"),
    ],
    core=f"""
### 4.1 Routes, forms, merits

{table(["Route", "Dosage forms", "Advantages", "Disadvantages / mode of action"], [
    ["मुख (oral)", "वटी, गुटिका, चूर्ण, आसव-अरिष्ट, कषाय, अवलेह, खण्ड, घृत-तैल", "simple, self-administered, many forms", "depends on अग्नि; first-pass metabolism; taste; slow — absorbed from GIT (आमाशय-पक्वाशय)"],
    ["नासा", "चूर्ण (प्रधमन), तैल (मर्श, प्रतिमर्श), स्वरस (अवपीड), अर्क", "'नासा हि शिरसो द्वारम्' — direct to head; quick", "irritation; precise dose; absorbed through nasal mucosa, possibly olfactory pathway"],
    ["कर्ण", "तैल, घृत (कर्णपूरण)", "local action, ear and head", "contraindicated with perforation/discharge; absorbed locally"],
    ["अक्षि", "घृत (तर्पण), तैल, अञ्जन, आश्च्योतन, बिडालक", "direct to the eye", "must be sterile; irritation; corneal/conjunctival absorption"],
    ["त्वक्", "लेप, आलेप, प्रलेप, प्रदेह, मलहर, उपनाह, अभ्यङ्ग, उद्वर्तन", "local, avoids GIT, pleasant", "slow; allergy; transdermal absorption via hair follicles and sweat ducts (भ्राजक पित्त)"],
    ["गुद", "वर्ति, तैल, घृत, कल्क, चूर्ण, कषाय (बस्ति)", "बस्ति = 'अर्ध चिकित्सा'; bypasses stomach; good for वात", "needs skill; rectal mucosa absorption; partial first-pass avoidance"],
    ["मूत्र मार्ग", "तैल, घृत (उत्तर बस्ति)", "local in bladder/urethra, uterus", "strict asepsis; specialist procedure"],
    ["योनि", "योनि धारण (वर्ति/कल्क), धावन (क्वाथ), पिचु (तैल), धूपन", "local action in vaginal/uterine disease", "hygiene; local irritation"],
])}

### 4.2 Cutaneous route — syllabus examples

{table(["Purpose", "Preparation"], [
    ["शिरोधारा", "तक्र (तक्रधारा)"], ["अभ्यङ्ग", "सहचरादि तैल"], ["अस्थिभग्न", "मुरिवेण्ण तैल"],
    ["व्रण", "जात्यादि तैल"], ["श्मश्रु (beard growth)", "शङ्ख भस्म"], ["केश घनता", "भृङ्गराज तैल"],
    ["अकाल पलित", "हस्तिदन्त मसी"], ["इन्द्रलुप्त", "इच्छाभेदी रस (local application)"], ["लोमशातन", "लोमशातन लेप"],
])}

{box("key", "Route chooses the form: oral → solid/liquid; nose → fine powder, oil, juice; eye → sterile ghee/drops; skin → paste, oil, ointment; rectum → वर्ति / बस्ति; urethra and uterus → उत्तर बस्ति with sterile oil or ghee.")}""",
    infographic="""
मुख · नासा · कर्ण · अक्षि · त्वक् · गुद · मूत्र मार्ग · योनि
नासा = शिर का द्वार · बस्ति = अर्ध चिकित्सा · त्वक् = भ्राजक पित्त के द्वारा अवशोषण""",
    clinical="""
Modern pharmacology confirms several ideas: nasal delivery reaches the brain partly via olfactory/trigeminal pathways; rectal delivery partly avoids first-pass metabolism; transdermal absorption is enhanced by oils, heat and massage. Sterility is essential for eye, urethral and uterine routes; ear drops are not used with a perforated drum.""",
    exam=dict(
        weight="Unit 9 carries 10 marks — a long question on routes of administration or short notes on नस्य, उत्तर बस्ति, त्वक् मार्ग.",
        long=["Describe the routes of drug administration in Ayurveda with dosage forms, merits, demerits and probable mode of action."],
        short=["नासा मार्ग", "त्वक् मार्ग with examples", "गुद मार्ग — वर्ति and बस्ति", "योनि मार्ग"],
        viva=["Oil for अस्थिभग्न (syllabus)?", "Which route is called the door of the head?", "Dosage forms for अक्षि मार्ग?", "Preparation for अकाल पलित?"],
    ),
    q=[
        ("Syllabus preparation for अस्थिभग्न", ["मुरिवेण्ण तैल", "जात्यादि तैल", "भृङ्गराज तैल", "सहचरादि तैल"], 0, "NCISM Unit 9"),
        ("Dosage form for गुद मार्ग", ["वर्ति", "अञ्जन", "कर्णपूरण", "उद्वर्तन"], 0, "rectal route"),
        ("Preparation for अकाल पलित", ["हस्तिदन्त मसी", "शङ्ख भस्म", "लोमशातन लेप", "तक्र"], 0, "NCISM Unit 9"),
    ],
    mistakes=[
        "Putting उत्तर बस्ति under गुद मार्ग — it is given through the urethra (or vagina/uterus).",
    ],
))

# ------------------------------------------------------------------ 36 rational prescription + pharmacovigilance
NOTES.append(dict(
    n=36, units=["y2-rb2-10", "y2-rb2-12"], slug="rational-prescription-dispensing-pharmacovigilance", srcs=["ca"],
    title="Rational prescription, safe dispensing (NABH) and pharmacovigilance of ASU drugs",
    unit="Paper II · Unit 10 — Rational prescription & safe dispensing · 5 marks and Unit 12 — Pharmacovigilance for Ayurveda drugs · 5 marks · term 3",
    glance="""
A rational prescription gives the right drug, in the right form, dose, अनुपान, time and duration, to the right patient, at an affordable cost — चरक's ideal of the physician who fits the formula to देश, काल and पुरुष.
NABH standards for AYUSH hospitals require legible prescriptions with generic/classical names, dose and duration, safe storage, labelled dispensing, checks for look-alike/sound-alike drugs and patient counselling.
Pharmacovigilance is the detection, assessment, understanding and prevention of adverse drug reactions (ADR); India runs a National Pharmacovigilance Programme for ASU&H drugs (Central Sector Scheme, 2017–18) with a national centre at AIIA, New Delhi, intermediate and peripheral centres.
चरक: an unknown medicine is like poison, a weapon, fire or lightning; a known one is like nectar.""",
    objectives=[
        "Describe the elements of a rational Ayurvedic prescription and the steps of safe dispensing (NABH).",
        "Define pharmacovigilance and ADR; classify ADRs; describe causality assessment in outline.",
        "Describe the ASU&H pharmacovigilance programme — structure and reporting.",
    ],
    terms=[
        ("ADR", "a noxious, unintended response at normal doses", "WHO"),
        ("Pharmacovigilance", "science of detecting, assessing, understanding and preventing adverse effects", "WHO"),
        ("Signal", "new possible causal link between a drug and an event", "PV"),
        ("NPCC / IPVC / PPVC", "national / intermediary / peripheral pharmacovigilance centres", "ASU&H programme"),
        ("LASA", "look-alike sound-alike drugs", "NABH"),
        ("अविज्ञात औषध", "unknown (improperly known) medicine", "च. सू. १/१२४"),
    ],
    core=f"""
### 4.1 The classical warning

{shloka("ca1", "१२४", ["यथा विषं यथा शस्त्रं यथाग्निरशनिर्यथा", "तथौषधमविज्ञातं विज्ञातममृतं यथा"], "जैसे विष, जैसे शस्त्र, जैसे अग्नि और जैसे वज्र [घातक होते हैं], वैसे ही अविज्ञात [ठीक से न जानी गई] औषध है; और विज्ञात औषध अमृत के समान है।")}

### 4.2 Rational prescription

{table(["Element", "What to write / check"], [
    ["Patient", "name, age, sex, weight, prakriti, pregnancy/lactation, allergies, other medicines"],
    ["Diagnosis", "Ayurvedic and modern diagnosis"],
    ["Drug", "classical name with reference/AFI name, dosage form, strength"],
    ["Dose and schedule", "मात्रा, सेवन काल, frequency, duration (कालमर्यादा)"],
    ["अनुपान and पथ्य", "vehicle; diet and lifestyle advice"],
    ["Safety", "avoid duplication of metals; Schedule E(1) caution; review date; monitoring tests"],
    ["Signature", "physician's name, registration number, date"],
])}

### 4.3 Safe dispensing (NABH-based)

1. Store drugs by type with FIFO/FEFO; separate Schedule E(1) and expired stock; control temperature and humidity.
2. Read the prescription; clarify illegible or unusual orders with the physician.
3. Check LASA drugs, batch number and expiry; dispense in clean, labelled containers (name, dose, timing, अनुपान).
4. Counsel the patient: how and when to take it, diet, what side effects to report.
5. Record what was dispensed; handle returns and recalls.

### 4.4 Pharmacovigilance of ASU&H drugs

{table(["Topic", "Key points"], [
    ["Why", "herbs and minerals can cause ADRs (e.g. hepatotoxicity, dermatitis, heavy-metal toxicity), drug–drug and herb–drug interactions, adulteration and misleading ads"],
    ["Types of ADR", "Type A (augmented, dose-related), B (bizarre, idiosyncratic), C (chronic), D (delayed), E (end-of-use/withdrawal), F (failure of therapy)"],
    ["Causality", "WHO-UMC scale: certain, probable, possible, unlikely, conditional, unassessable (Naranjo scale also used)"],
    ["Programme", "National Pharmacovigilance Programme for ASU&H drugs — Ministry of AYUSH Central Sector Scheme (launched 2017, expanded 2018)"],
    ["Structure", "National Pharmacovigilance Co-ordination Centre (NPCC) at All India Institute of Ayurveda, New Delhi → Intermediary Pharmacovigilance Centres → Peripheral Pharmacovigilance Centres in AYUSH colleges/hospitals"],
    ["Also does", "monitoring of misleading advertisements of ASU&H drugs and reporting them to regulators"],
    ["How to report", "fill the suspected ADR reporting form (patient, drug with batch, reaction, dates, outcome) and send to the nearest peripheral centre; reporting is confidential and not an admission of fault"],
])}""",
    infographic="""
Rational Rx: सही रोगी → सही औषध (कल्पना) → सही मात्रा + काल + अनुपान → सही अवधि → सही पथ्य → monitor
Safe dispensing: store → read → check (LASA, expiry) → label → counsel → record
PV: suspect ADR → report form → PPVC → IPVC → NPCC (AIIA) → signal → regulator action""",
    clinical="""
Common Ayurvedic ADR signals reported in the literature: liver injury (some herbal extracts), dermatitis (भल्लातक, topical oils), heavy-metal toxicity (unlicensed or over-used रस औषधि), hypoglycaemia (with antidiabetic drugs), bleeding risk (गुग्गुलु, रसोन with anticoagulants). Always ask patients about all products they take, including supplements.""",
    exam=dict(
        weight="Units 10 and 12 carry 5 marks each — short notes on pharmacovigilance programme of ASU&H, rational prescription, or safe dispensing.",
        long=["Define pharmacovigilance. Describe the pharmacovigilance programme for ASU&H drugs in India."],
        short=["Rational prescription in Ayurveda", "Safe dispensing as per NABH", "Types of ADR", "WHO-UMC causality scale"],
        viva=["Where is the national PV centre for ASU&H?", "What is an ADR?", "What are LASA drugs?", "Reference of 'यथा विषं यथा शस्त्रं'?"],
    ),
    q=[
        ("National pharmacovigilance centre for ASU&H drugs", ["AIIA, New Delhi", "CDSCO HQ", "NIA Jaipur only", "AIIMS"], 0, "Central Sector Scheme"),
        ("'तथौषधमविज्ञातं' — reference", ["च. सू. १/१२४", "च. सू. ९/७", "शा. पू. १/३७", "अ. हृ. सू. १/२"], 0, "चरक सूत्र १"),
        ("Dose-related, predictable ADR", ["Type A", "Type B", "Type E", "Type F"], 0, "augmented reaction"),
    ],
    mistakes=[
        "Believing herbal or classical drugs need no ADR reporting — they are covered by the ASU&H pharmacovigilance programme.",
    ],
))

# ------------------------------------------------------------------ 37 traditional & local health practices
NOTES.append(dict(
    n=37, units=["y2-rb2-11"], slug="traditional-local-health-practices-tkdl", srcs=["none"],
    title="Traditional and local health practices — documentation, government initiatives and TKDL",
    unit="Paper II · Unit 11 — Traditional & Local Health Practices · 5 marks · term 3",
    glance="""
Local health traditions (LHT) are community-held practices — home remedies, folk healers (वैद्य, बोनसेटर, birth attendants, विष वैद्य), tribal medicine — often undocumented and passed orally.
They are a source of drug leads and primary health care, but face loss of knowledge, biopiracy and safety questions.
The Government protects them through documentation and validation (CCRAS tribal health projects, Biological Diversity Act 2002 with People's Biodiversity Registers, certification of prior learning of traditional healers via QCI) and the Traditional Knowledge Digital Library (TKDL).
TKDL (CSIR + Ministry of AYUSH, started 2001) translates classical Ayurveda, Unani, Siddha, Sowa-Rigpa and Yoga knowledge into patent-office formats to stop wrong patents (e.g. the turmeric and neem cases).""",
    objectives=[
        "Define traditional and local health practices with Indian examples.",
        "Describe government initiatives to preserve and validate them.",
        "Describe TKDL — origin, content, languages, purpose and impact.",
    ],
    terms=[
        ("LHT", "local health traditions", "unit 11"),
        ("TKDL", "Traditional Knowledge Digital Library", "CSIR–AYUSH"),
        ("Biopiracy", "patenting or using traditional knowledge without consent/benefit sharing", "TKDL context"),
        ("PBR", "People's Biodiversity Register", "Biological Diversity Act 2002"),
        ("Access and benefit sharing", "fair sharing of benefits with knowledge holders", "Nagoya Protocol"),
    ],
    core=f"""
### 4.1 What counts as a traditional / local health practice

{table(["Type", "Examples"], [
    ["Home remedies", "हरिद्रा-दुग्ध for cough, अजवाइन for colic, तुलसी-आर्द्रक for cold"],
    ["Folk specialists", "bone-setters, विष वैद्य (snakebite healers), traditional birth attendants, marma practitioners"],
    ["Tribal medicine", "plant knowledge of forest communities (e.g. the Kani tribe and Arogyapacha)"],
    ["Food traditions", "fermented foods, seasonal diets (ऋतुचर्या in practice)"],
])}

### 4.2 Government initiatives

{table(["Initiative", "Role"], [
    ["Ministry of AYUSH / CCRAS", "Tribal Health Care Research Programme; documentation and validation of folk claims"],
    ["Biological Diversity Act 2002 + National Biodiversity Authority", "access and benefit sharing; People's Biodiversity Registers at panchayat level"],
    ["Voluntary certification of traditional community health providers (QCI with AYUSH)", "recognition of prior learning of folk healers"],
    ["National Medicinal Plants Board (NMPB)", "conservation and cultivation of medicinal plants"],
    ["Patents Act provisions (Sec 3(p))", "traditional knowledge is not an invention"],
    ["TKDL", "prior-art database for patent examiners"],
])}

### 4.3 TKDL

{table(["Point", "Detail"], [
    ["Who", "CSIR and Ministry of AYUSH (earlier Dept of ISM&H); started 2001"],
    ["What", "classical formulations and practices from Ayurveda, Unani, Siddha, Sowa-Rigpa and Yoga, coded (Traditional Knowledge Resource Classification) and translated"],
    ["Languages", "English, French, German, Japanese, Spanish"],
    ["Access", "under non-disclosure agreements with patent offices (e.g. EPO, USPTO, JPO)"],
    ["Why", "prevent bad patents on Indian traditional knowledge (after the turmeric wound-healing and neem patent cases)"],
    ["Impact", "many patent applications withdrawn or rejected using TKDL prior-art evidence"],
])}

{box("key", "TKDL is a defensive database — it does not grant rights or royalties; benefit sharing comes through the Biological Diversity Act and contracts.")}""",
    infographic="""
Local health traditions → document (PBR, CCRAS) → validate (research) → protect (TKDL, Patents Act 3(p)) → share benefits (Biodiversity Act)""",
    clinical="""
Folk remedies can be valuable leads but are not automatically safe: snakebite, fractures and childbirth need modern emergency care alongside any traditional practice. Document dose, preparation and outcomes before recommending a remedy.""",
    exam=dict(
        weight="Unit 11 carries 5 marks — a short note on TKDL or on government initiatives; MCQs on TKDL facts.",
        long=["Describe traditional and local health practices and government initiatives to preserve them, with TKDL."],
        short=["TKDL", "Biopiracy", "People's Biodiversity Register"],
        viva=["Year TKDL started?", "Which agencies run TKDL?", "Two patent cases that led to TKDL?", "Does TKDL give royalties?"],
    ),
    q=[
        ("TKDL was started by", ["CSIR with AYUSH", "WHO", "FSSAI", "NABH"], 0, "2001"),
        ("Main purpose of TKDL", ["prevent wrong patents (prior art)", "license manufacturers", "set drug prices", "train healers"], 0, "defensive database"),
        ("Benefit sharing with knowledge holders is under", ["Biological Diversity Act 2002", "D&C Act 1940", "FSS Act 2006", "Patents Act 1970 Sec 3(d)"], 0, "access and benefit sharing"),
    ],
    mistakes=[
        "Thinking TKDL is open to everyone online — full access is given to patent offices under non-disclosure agreements.",
    ],
))
