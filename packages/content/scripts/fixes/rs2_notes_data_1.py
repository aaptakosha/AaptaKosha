"""AyUG-RS Paper II notes, units 1–5 (प्रमाण, कोष्ठ-आशय, सिरा, धमनी, स्रोतस्). AaptaKosha editorial, AI-drafted."""
from rs2_notes_lib import box, shloka, table

NOTES = []

# ------------------------------------------------------------------ 1 प्रमाण शारीर
NOTES.append(dict(
    n=10, unit_no=1, slug="pramana-sharira-anguli-anjali",
    title="प्रमाण शारीर (अङ्गुलि प्रमाण, अञ्जलि प्रमाण)",
    unit="y1-rs2-1 — Pramana Sharira · Paper II · term 2 · 2 marks",
    glance="""
प्रमाण शारीर (body measurement) studies the size of the body and its parts, measured with the person's **own** finger (स्वाङ्गुलि) and **own** cupped hands (स्वाञ्जलि), so that the standard fits every body.
चरक gives the whole body as **८४ अङ्गुलि-पर्व** in height, equal to its arm span (च. वि. ८/११७); सुश्रुत gives **१२० अङ्गुल** (सु. सू. ३५/१२). Teachers usually explain the gap by a difference in the unit (चरक's अङ्गुलि-पर्व vs सुश्रुत's अङ्गुल) — an editorial explanation, not stated in either text.
अष्टाङ्गहृदय says the body is **साढ़े तीन हाथ** (3½ हस्त = 84 अङ्गुल) of one's own hand.
अञ्जलि प्रमाण gives the volume of body fluids and tissues: उदक १०, रस ९, रक्त ८ … down to ½ अञ्जलि for मस्तिष्क, शुक्र and श्लैष्मिक ओज (च. शा. ७/१५).
Clinically, a body within प्रमाण predicts long life, strength and prosperity; too small or too large predicts the reverse.""",
    objectives=[
        "Define प्रमाण शारीर and explain why स्व-अङ्गुलि and स्व-अञ्जलि are used.",
        "Give the अङ्गुलि प्रमाण of the whole body and its main parts as per चरक and सुश्रुत.",
        "List the अञ्जलि प्रमाण of body constituents (च. शा. ७/१५; अ. हृ. शा. ३/८०–८१).",
        "Relate प्रमाण to आयु and बल (आतुर परीक्षा) and to modern anthropometry and body-fluid volumes.",
    ],
    terms=[
        ("प्रमाण", "measure; standard size", "च. वि. ८/११७; सु. सू. ३५"),
        ("स्वाङ्गुलि / स्वैरङ्गुलैः", "by one's own finger-breadth", "सु. सू. ३५/१२"),
        ("अङ्गुलि पर्व", "finger-joint unit used by चरक", "च. वि. ८/११७"),
        ("उत्सेध · विस्तार · आयाम", "height (thickness) · breadth · length", "च. वि. ८/११७"),
        ("परिणाह / परिक्षेप", "circumference", "सु. सू. ३५/१२; च. वि. ८/११७"),
        ("अञ्जलि", "the two cupped palms joined — a volume unit", "च. शा. ७/१५"),
        ("प्रसृत", "one cupped palm (half an अञ्जलि)", "अ. हृ. शा. ३/८१"),
        ("हस्त", "forearm-length unit (= 24 अङ्गुल)", "अ. हृ. शा. ३/१०६; सु. सू. ३५/१२"),
    ],
    core=f"""
### 4.1 Why measure the body?

{shloka("susu35", "१२", ["अथ पुनरायुषो विज्ञानार्थमङ्गप्रत्यङ्गप्रमाणसारानुपदेक्ष्यामः"], "अब फिर आयु को जानने के लिए अङ्ग-प्रत्यङ्गों के प्रमाण और सार का उपदेश करेंगे।", part=True)}

{shloka("chvi8", "११७", ["तत्रायुर्बलमोजः सुखमैश्वर्यं वित्तमिष्टाश्चापरे भावा भवन्त्यायत्ताः प्रमाणवति शरीरे;", "विपर्ययस्त्वतो हीनेऽधिके वा॥"], "प्रमाणयुक्त शरीर में आयु, बल, ओज, सुख, ऐश्वर्य, धन और अन्य इष्ट भाव आश्रित रहते हैं; इससे कम या अधिक [प्रमाण वाले शरीर] में इसके विपरीत होता है।", part=True)}

{box("key", "प्रमाण is part of दशविध आतुर परीक्षा (चरक) and of आयु परीक्षा (सुश्रुत). The unit is always the person's **own** finger or palm, so a short and a tall person are judged by the same proportion, not the same centimetres.")}

### 4.2 अङ्गुलि प्रमाण — चरक (८४)

{shloka("chvi8", "११७", ["शरीरप्रमाणं पुनर्यथास्वेनाङ्गुलिप्रमाणेनोपदेक्ष्यते उत्सेधविस्तारायामैर्यथाक्रमम्", "केवलं पुनः शरीरमङ्गुलिपर्वाणि चतुरशीतिः।", "तदायामविस्तारसमं समुच्यते।"], "शरीर का प्रमाण अपने-अपने अङ्गुलि-प्रमाण से उत्सेध, विस्तार और आयाम के क्रम से बताया जाता है। सम्पूर्ण शरीर [की लम्बाई] चौरासी अङ्गुलि-पर्व है; और वह लम्बाई तथा [फैलाई हुई भुजाओं के] विस्तार के बराबर कहा गया है।", part=True)}

{shloka("chvi8", "११७", ["दशाङ्गुलविस्तारं द्वादशाङ्गुलमुदरं,", "चतुर्विशत्यङ्गुलविशालं द्वादशाङ्गुलोत्सेधमुरः,", "षोडशाङ्गुलोत्सेधं द्वात्रिंशदङ्गुलपरिणाहं शिरः;"], "उदर दस अङ्गुल चौड़ा और बारह अङ्गुल [लम्बा]; उरः (छाती) चौबीस अङ्गुल चौड़ी और बारह अङ्गुल ऊँची (मोटी); सिर सोलह अङ्गुल ऊँचा और बत्तीस अङ्गुल परिधि वाला।", part=True)}

### 4.3 अङ्गुलि प्रमाण — सुश्रुत (१२०)

{shloka("susu35", "१२", ["चतुर्दशाङ्गुलायतः पादः", "चतुर्विंशत्यङ्गुलो हस्तः", "अष्टादशाङ्गुलविस्तारमुरः", "सविंशमङ्गुलशतं पुरुषायाम इति"], "पैर चौदह अङ्गुल लम्बा; हाथ चौबीस अङ्गुल; छाती अठारह अङ्गुल चौड़ी; पुरुष की [पूरी] लम्बाई एक सौ बीस अङ्गुल है।", part=True)}

{shloka("susu35", "१३–१५", ["पञ्चविंशे ततो वर्षे पुमान् नारी तु षोडशे।", "समत्वागतवीर्यौ तौ जानीयात् कुशलो भिषक्॥", "देहः स्वैरङ्गुलैरेष यथावदनुकीर्तितः।", "युक्तः प्रमाणेनानेन पुमान् वा यदि वाऽङ्गना॥", "दीर्घमायुरवाप्नोति वित्तं च महदृच्छति।", "मध्यमं मध्यमैरायुर्वित्तं हीनैस्तथाऽवरम्॥"], "पच्चीसवें वर्ष में पुरुष और सोलहवें में स्त्री — कुशल वैद्य इन्हें समान (पूर्ण) वीर्य वाला जाने। अपने अङ्गुलों से यह देह यथावत् बताया गया; इस प्रमाण से युक्त पुरुष हो या स्त्री, दीर्घ आयु और महान् धन पाता है; मध्यम [प्रमाण] से मध्यम आयु-धन और हीन से अल्प।")}

### 4.4 अष्टाङ्गहृदय — साढ़े तीन हाथ

{shloka("ah3", "१०६", ["स्वं स्वं हस्त-त्रयं सार्धं वपुः पात्रं सुखायुषोः ।"], "अपने-अपने साढ़े तीन हाथ का शरीर सुख और आयु का पात्र है।", part=True)}

{box("mem", "**८४ = ३½ हस्त × २४ अङ्गुल** (चरक = वाग्भट). सुश्रुत's **१२०** uses a smaller अङ्गुल unit. Exam line: चरक ८४ अङ्गुलि-पर्व, सुश्रुत १२० अङ्गुल, अ. हृ. ३½ हस्त; height = arm span (आयाम = विस्तार).")}

### 4.5 अञ्जलि प्रमाण (volume of body constituents)

{shloka("chsha7", "१५", ["यत्त्वञ्जलिसङ्ख्येयं तदुपदेक्ष्यामः; तत् परं प्रमाणमभिज्ञेयं, तच्च वृद्धिह्रासयोगि, तर्क्यमेव।", "तद्यथा- दशोदकस्याञ्जलयः शरीरे स्वेनाञ्जलिप्रमाणेन,", "नवाञ्जलयः पूर्वस्याहारपरिणामधातोः, यं ‘रस’ इत्याचक्षते;", "अष्टौ शोणितस्य, सप्त पुरीषस्य, षट् श्लेष्मणः, पञ्च पित्तस्य, चत्वारो मूत्रस्य, त्रयो वसायाः, द्वौ मेदसः, एको मज्जायाः, मस्तिष्कस्यार्धाञ्जलिः,", "शुक्रस्य तावदेव प्रमाणं, तावदेव श्लैष्मिकस्यौजस इति।"], "जो अञ्जलि से गिना जाता है उसे बताएँगे; उसे उत्कृष्ट (अधिकतम) प्रमाण जानना चाहिए, और वह घटता-बढ़ता है, अतः अनुमान से ही [जाना जाता है]। जैसे — शरीर में अपनी अञ्जलि के प्रमाण से उदक दस अञ्जलि; आहार-परिणाम की पहली धातु, जिसे 'रस' कहते हैं, नौ अञ्जलि; शोणित आठ, पुरीष सात, श्लेष्मा छह, पित्त पाँच, मूत्र चार, वसा तीन, मेद दो, मज्जा एक, मस्तिष्क आधी अञ्जलि; शुक्र भी उतना ही (आधी अञ्जलि) और श्लैष्मिक ओज भी उतना ही।", part=True)}

{shloka("ah3", "८०–८१", ["मज्ज-मेदो-वसा-मूत्र-पित्त-श्लेष्म-शकृन्त्य् असृक् ।", "रसो जलं च देहे ऽस्मिन्न् एकैकाञ्जलि-वर्धितम् ॥", "पृथक् स्व-प्रसृतं प्रोक्तम् ओजो-मस्तिष्क-रेतसाम् ।", "द्वाव् अञ्जली तु स्तन्यस्य चत्वारो रजसः स्त्रियाः ॥"], "इस देह में मज्जा, मेद, वसा, मूत्र, पित्त, श्लेष्मा, पुरीष, रक्त, रस और जल — [क्रम से] एक-एक अञ्जलि बढ़ते हुए हैं। ओज, मस्तिष्क और रेतस् (शुक्र) का अलग-अलग अपना एक प्रसृत (आधी अञ्जलि) कहा गया है। स्तन्य दो अञ्जलि और स्त्री का रज चार अञ्जलि।")}

{table(["भाव", "अञ्जलि (च. शा. ७/१५)", "अञ्जलि (अ. हृ. शा. ३/८०–८१)"], [
    ("उदक (जल)", "१०", "१०"), ("रस", "९", "९"), ("रक्त (शोणित)", "८", "८"), ("पुरीष", "७", "७"),
    ("श्लेष्मा", "६", "६"), ("पित्त", "५", "५"), ("मूत्र", "४", "४"), ("वसा", "३", "३"), ("मेद", "२", "२"),
    ("मज्जा", "१", "१"), ("मस्तिष्क", "½", "½ (प्रसृत)"), ("शुक्र", "½", "½ (प्रसृत)"), ("श्लैष्मिक ओज", "½", "½ (प्रसृत)"),
    ("स्तन्य", "—", "२"), ("रज (आर्तव)", "—", "४"),
])}

{box("key", "चरक stresses that अञ्जलि figures are the **उत्कृष्ट (upper) limit** and **vary (वृद्धि-ह्रास-योगी)**, so they are known by तर्क (inference), unlike the countable त्वक्, अस्थि etc. वाग्भट adds स्तन्य and रज. A neat rule: from मज्जा (१) to जल (१०), each step adds one अञ्जलि.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **अङ्गुलि प्रमाण:** चरक ८४ अङ्गुलि-पर्व (height = arm span) · वाग्भट ३½ हस्त (= ८४) · सुश्रुत १२० अङ्गुल
> **सुश्रुत parts:** पाद १४ · जङ्घा १८ · हस्त २४ · भुज ३२ · उरः १८ (विस्तार) · कटी १८ · मुख-ग्रीवा २४ (परिणाह)
> **अञ्जलि ladder:** जल १० → रस ९ → रक्त ८ → पुरीष ७ → श्लेष्मा ६ → पित्त ५ → मूत्र ४ → वसा ३ → मेद २ → मज्जा १ → मस्तिष्क · शुक्र · ओज ½
> **वाग्भट extra:** स्तन्य २ · रज ४""",
    clinical="""
**Anthropometry** is the modern prमाण शारीर: height, weight, BMI (kg/m²), arm span, sitting height, head/chest/mid-arm circumference, skin-fold thickness. In a normally proportioned adult the **arm span ≈ height** (चरक's आयाम = विस्तार); a span clearly greater than height is a clue in Marfan syndrome.
Growth charts (WHO), head circumference in infants and mid-upper-arm circumference (MUAC) in malnutrition screening are प्रमाण used for prognosis — the same logic as सुश्रुत's आयु परीक्षा.
**Body fluids (70 kg adult, textbook figures):** total body water ≈ 60% of body weight (~42 L; ICF ~28 L, ECF ~14 L); blood volume ≈ 7–8% of body weight (~5 L). The classical अञ्जलि order (जल > रस > रक्त) matches the modern order total water > ECF/plasma-lymph > blood, though one should not convert अञ्जलि to litres exactly — the unit is the person's own palms and was meant as a proportion.""",
    exam=dict(
        weight="Unit weight 2 marks: usually a short note (अञ्जलि प्रमाण table) or MCQs on the ८४ / १२० / ३½ हस्त figures.",
        long=["Describe प्रमाण शारीर: अङ्गुलि प्रमाण as per चरक and सुश्रुत and अञ्जलि प्रमाण, with clinical significance."],
        short=["अञ्जलि प्रमाण (च. शा. ७/१५)", "स्वाङ्गुलि प्रमाण", "प्रमाण परीक्षा का महत्त्व"],
        viva=["How many अङ्गुल is the body according to चरक and सुश्रुत?", "Why is one's own finger used?", "Which three are ½ अञ्जलि?", "What does वाग्भट add to the अञ्जलि list?"],
    ),
    mistakes=[
        "Mixing up the two figures. चरक: **८४ अङ्गुलि-पर्व** (= वाग्भट's ३½ हस्त); सुश्रुत: **१२० अङ्गुल**. The usual reconciliation is a difference of unit (editorial); quote each author with his own number.",
        "Treating अञ्जलि figures as fixed. चरक calls them the upper limit, varying (वृद्धि-ह्रास-योगी) and known by inference.",
        "Giving रस 10 and जल 9. It is **जल १०, रस ९**, रक्त ८.",
    ],
    q=[
        ("चरक के अनुसार शरीर की लम्बाई", ["८४ अङ्गुलि-पर्व", "१२० अङ्गुल", "१०८ अङ्गुल", "९६ अङ्गुल"], 0, "शरीरमङ्गुलिपर्वाणि चतुरशीतिः — च. वि. ८/११७"),
        ("रक्त का अञ्जलि प्रमाण (चरक)", ["८", "९", "१०", "७"], 0, "अष्टौ शोणितस्य — च. शा. ७/१५"),
        ("स्तन्य और रज का अञ्जलि प्रमाण किसने बताया?", ["वाग्भट", "चरक", "सुश्रुत", "भावप्रकाश"], 0, "अ. हृ. शा. ३/८१"),
        ("सुश्रुत के अनुसार हस्त का प्रमाण", ["२४ अङ्गुल", "१४ अङ्गुल", "३२ अङ्गुल", "१८ अङ्गुल"], 0, "चतुर्विंशत्यङ्गुलो हस्तः — सु. सू. ३५/१२"),
    ],
))

# ------------------------------------------------------------------ 2 कोष्ठ एवं आशय शारीर
NOTES.append(dict(
    n=11, unit_no=2, slug="koshtha-ashaya-sharira-koshthanga",
    title="कोष्ठ एवं आशय शारीर (कोष्ठाङ्ग, आशय, अङ्गों की उत्पत्ति)",
    unit="y1-rs2-2 — Koshtha Evam Ashaya Sharira · Paper II · term 1 · 4 marks",
    glance="""
कोष्ठ (trunk cavity) is the hollow of the trunk that holds the viscera; the organs lying in it are कोष्ठाङ्ग (visceral organs) and the hollow reservoirs among them are आशय (receptacles).
चरक lists **१५ कोष्ठाङ्ग** — नाभि, हृदय, क्लोम, यकृत्, प्लीहा, वृक्क, बस्ति, पुरीषाधार, आमाशय, पक्वाशय, उत्तरगुद, अधरगुद, क्षुद्रान्त्र, स्थूलान्त्र, वपावहन (च. शा. ७/१०).
सुश्रुत lists **७ आशय** in men and an **८th, गर्भाशय, in women** (सु. शा. ५/८); वाग्भट names them as the seats of रक्त, कफ, आम, पित्त, पक्व, वायु and मूत्र, with गर्भाशय between पित्ताशय and पक्वाशय (अ. हृ. शा. ३/१०–११).
सुश्रुत also explains the embryonic origin of each organ — यकृत्-प्लीहा from शोणित, फुप्फुस from शोणित-फेन, उण्डुक from शोणित-किट्ट, हृदय from शोणित-कफ प्रसाद, वृक्क from रक्त-मेद प्रसाद (सु. शा. ४/२५–३१).
The intestines measure **३½ व्याम** in men and half a व्याम less in women (सु. शा. ५/९).""",
    objectives=[
        "Define कोष्ठ, कोष्ठाङ्ग and आशय.",
        "List the १५ कोष्ठाङ्ग of चरक with their modern correlation.",
        "List the आशय of सुश्रुत and वाग्भट, with location of गर्भाशय.",
        "Explain the origin (उत्पत्ति) of हृदय, यकृत्, प्लीहा, फुप्फुस, उण्डुक, वृक्क, वृषण, आन्त्र, गुद, बस्ति, जिह्वा (सु. शा. ४).",
        "Describe the gross anatomy of the abdominal and thoracic viscera as modern correlation.",
    ],
    terms=[
        ("कोष्ठ", "trunk cavity (thorax + abdomen + pelvis)", "च. शा. ७/१०; सु. शा. ५"),
        ("कोष्ठाङ्ग", "visceral organ lying in the कोष्ठ", "च. शा. ७/१०"),
        ("आशय", "receptacle / reservoir (hollow organ or seat)", "सु. शा. ५/८"),
        ("क्लोम", "organ of thirst — pancreas / gall bladder / trachea (disputed)", "च. शा. ७/१०; च. वि. ५/८"),
        ("उण्डुक", "caecum (seat of मल-विभाग)", "सु. शा. ४/१७, २५"),
        ("वपावहन", "omentum (fat-bearing fold)", "च. शा. ७/१०"),
        ("उत्तरगुद / अधरगुद", "rectum / anal canal", "च. शा. ७/१०"),
        ("व्याम", "fathom — span of both outstretched arms", "सु. शा. ५/९"),
        ("पुण्डरीक", "lotus bud (shape of हृदय)", "सु. शा. ४/३२"),
    ],
    core=f"""
### 4.1 चरक — पञ्चदश कोष्ठाङ्ग

{shloka("chsha7", "१०", ["पञ्चदश कोष्ठाङ्गानि; तद्यथा- नाभिश्च, हृदयं च, क्लोम च, यकृच्च, प्लीहा च, वृक्कौ च, बस्तिश्च, पुरीषाधारश्च, आमाशयश्च, पक्वाशयश्च, उत्तरगुदं च, अधरगुदं च, क्षुद्रान्त्रं च, स्थूलान्त्रं च, वपावहनं चेति॥"], "पन्द्रह कोष्ठाङ्ग हैं — नाभि, हृदय, क्लोम, यकृत्, प्लीहा, दो वृक्क, बस्ति, पुरीषाधार, आमाशय, पक्वाशय, उत्तरगुद, अधरगुद, क्षुद्रान्त्र, स्थूलान्त्र और वपावहन।")}

{table(["कोष्ठाङ्ग", "Usual modern correlation", "Note"], [
    ("नाभि", "umbilicus / mesentery (root)", "as कोष्ठाङ्ग, a visceral (not body-wall) structure is meant — debated"),
    ("हृदय", "heart", "seat of चेतना, ओज"),
    ("क्लोम", "pancreas (also read as gall bladder, trachea)", "मूल of उदकवह स्रोतस् (च. वि. ५/८) — disputed"),
    ("यकृत्", "liver", "मूल of रक्तवह स्रोतस्"),
    ("प्लीहा", "spleen", "मूल of रक्तवह स्रोतस्"),
    ("वृक्क (2)", "kidneys", "मूल of मेदोवह स्रोतस्"),
    ("बस्ति", "urinary bladder", "मूत्राशय; also a मर्म"),
    ("पुरीषाधार", "sigmoid colon / rectum", "where faeces collect"),
    ("आमाशय", "stomach (with duodenum by some)", "seat of कफ, आम"),
    ("पक्वाशय", "caecum and colon (duodenum by some)", "seat of वात"),
    ("उत्तरगुद", "rectum", "चक्रपाणि: where पुरीष stays"),
    ("अधरगुद", "anal canal", "चक्रपाणि: through which it leaves"),
    ("क्षुद्रान्त्र", "small intestine", ""),
    ("स्थूलान्त्र", "large intestine", ""),
    ("वपावहन", "greater omentum (fat)", "चक्रपाणि: मेदःस्थान, तैलवर्तिका"),
])}

### 4.2 सुश्रुत — सप्त (अष्ट) आशय

{shloka("su5", "८", ["आशयास्तु वाताशयः पित्ताशयः श्लेष्माशयो रक्ताशय आमाशयः पक्वाशयो मूत्राशयः स्त्रीणां गर्भाशयोऽष्टम इति"], "आशय [सात] हैं — वाताशय, पित्ताशय, श्लेष्माशय, रक्ताशय, आमाशय, पक्वाशय, मूत्राशय; स्त्रियों में गर्भाशय आठवाँ है।")}

{shloka("ah3", "१०–१२", ["ताः सप्त सप्त चाधारा रक्तस्याद्यः क्रमात् परे ॥", "कफाम-पित्त-पक्वानां वायोर् मूत्रस्य च स्मृताः ।", "गर्भाशयो ऽष्टमः स्त्रीणां पित्त-पक्वाशयान्तरे ॥", "कोष्ठाङ्गानि स्थितान्य् एषु हृदयं क्लोम फुप्फुसम् ।", "यकृत्-प्लीहोण्डुकं वृक्कौ नाभि-डिम्बान्त्र-वस्तयः ॥"], "वे [कलाएँ] सात हैं और आधार (आशय) भी सात — पहला रक्त का, फिर क्रम से कफ, आम, पित्त, पक्व, वायु और मूत्र के। स्त्रियों में आठवाँ गर्भाशय पित्ताशय और पक्वाशय के बीच है। इन [आशयों] में कोष्ठाङ्ग स्थित हैं — हृदय, क्लोम, फुप्फुस, यकृत्, प्लीहा, उण्डुक, दो वृक्क, नाभि, डिम्ब, आन्त्र और बस्ति।", part=True)}

{table(["आशय", "Probable location / correlation (editorial)"], [
    ("रक्ताशय", "liver–spleen (and heart)"), ("श्लेष्माशय", "chest — lungs/upper stomach"), ("आमाशय", "stomach"),
    ("पित्ताशय", "duodenum–small intestine (ग्रहणी region); gall bladder by some"), ("पक्वाशय", "large intestine"),
    ("वाताशय", "pelvic colon / rectum (some: lungs)"), ("मूत्राशय", "urinary bladder"), ("गर्भाशय (स्त्री)", "uterus — between पित्ताशय and पक्वाशय"),
])}

{box("key", "चरक counts **organs** (१५ कोष्ठाङ्ग); सुश्रुत counts **receptacles** (७ + गर्भाशय) and separately lists यकृत्, प्लीहा, फुप्फुस, उण्डुक, हृदय, वृक्क among countable parts (सु. शा. ५/५). वाग्भट puts the organs inside the आशय and adds फुप्फुस, उण्डुक and डिम्ब. The आशय order (रक्त → कफ → आम → पित्त → पक्व → वायु → मूत्र) runs from chest downwards.")}

### 4.3 Origin of the organs (सुश्रुत)

{shloka("su4", "२५", ["गर्भस्य यकृत्प्लीहानौ शोणितजौ शोणितफेनप्रभवः फुप्फुसः शोणितकिट्टप्रभव उण्डुकः"], "गर्भ के यकृत् और प्लीहा शोणित से उत्पन्न होते हैं; फुप्फुस शोणित के फेन से और उण्डुक शोणित के किट्ट (मल) से उत्पन्न होता है।")}

{shloka("su4", "२६–२७", ["असृजः श्लेष्मणश्चापि यः प्रसादः परो मतः।", "तं पच्यमानं पित्तेन वायुश्चाप्यनुधावति॥", "ततोऽस्यान्त्राणि जायन्ते गुदं बस्तिश्च देहिनः।", "उदरे पच्यमानानामाध्मानाद्रुक्मसारवत्॥"], "रक्त और श्लेष्मा का जो उत्तम प्रसाद (सार) है, उसके पित्त से पकते समय वायु भी उसके पीछे दौड़ता है; तब देहधारी के आन्त्र, गुद और बस्ति उत्पन्न होते हैं — जैसे [धौंकनी से] फूँकने पर सोने का सार [खोखला आकार लेता है], वैसे उदर में पकते हुए [भावों के] आध्मान से।")}

{shloka("su4", "३१", ["रक्तमेदःप्रसादाद्वृक्कौ मांसासृक्कफमेदःप्रसादाद्वृषणौ शोणितकफप्रसादजं हृदयं यदाश्रया हि धमन्यः प्राणवहाः", "तस्याधो वामतः प्लीहा फुप्फुसश्च दक्षिणतो यकृत् क्लोम च"], "रक्त और मेद के प्रसाद से दोनों वृक्क; मांस, रक्त, कफ और मेद के प्रसाद से दोनों वृषण; शोणित और कफ के प्रसाद से हृदय बनता है, जिसके आश्रय में प्राणवह धमनियाँ हैं। उसके नीचे बाईं ओर प्लीहा और फुप्फुस, दाहिनी ओर यकृत् और क्लोम हैं।", part=True)}

{shloka("su4", "३२", ["पुण्डरीकेण सदृशं हृदयं स्यादधोमुखम्।", "जाग्रतस्तद्विकसति स्वपतश्च निमीलति॥"], "हृदय नीचे की ओर मुख वाले कमल की कली के समान है; जागते हुए वह खिलता है और सोते हुए बन्द हो जाता है।")}

{shloka("su5", "९", ["सार्धत्रिव्यामान्यन्त्राणि पुंसां स्त्रीणामर्धव्यामहीनानि"], "पुरुषों के आन्त्र साढ़े तीन व्याम [लम्बे] होते हैं, स्त्रियों के आधा व्याम कम।")}

{box("mem", "**उत्पत्ति quick list (सु. शा. ४):** यकृत्-प्लीहा ← शोणित · फुप्फुस ← शोणित-फेन · उण्डुक ← शोणित-किट्ट · आन्त्र-गुद-बस्ति ← रक्त-श्लेष्म प्रसाद + पित्त + वायु · जिह्वा ← कफ-शोणित-मांस सार · वृक्क ← रक्त-मेद प्रसाद · वृषण ← मांस-असृक्-कफ-मेद प्रसाद · हृदय ← शोणित-कफ प्रसाद.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **कोष्ठ, top to bottom:** उरः — हृदय · फुप्फुस · क्लोम(?) ‖ उदर — यकृत् (दक्षिण) · प्लीहा (वाम) · आमाशय · पित्ताशय/ग्रहणी · क्षुद्रान्त्र · उण्डुक · स्थूलान्त्र · वपावहन · वृक्क ‖ श्रोणि — बस्ति · गर्भाशय · पुरीषाधार · उत्तरगुद · अधरगुद
> **आशय ladder (वाग्भट):** रक्त → कफ → आम → पित्त → [गर्भाशय, स्त्री] → पक्व → वायु → मूत्र""",
    clinical="""
**Modern splanchnology** (Gray's grouping of viscera) parallels चरक's कोष्ठाङ्ग list.
- **Thorax:** heart in the middle mediastinum, apex in the left 5th intercostal space ~9 cm from midline (चरक/सुश्रुत: हृदय between the breasts — स्तनयोर्मध्ये); lungs right 3 lobes, left 2 lobes.
- **Abdomen:** liver — right hypochondrium, largest gland (~1.5 kg); spleen — left hypochondrium along the 9th–11th ribs; stomach — J-shaped, cardia–fundus–body–pylorus; small intestine ~6 m (duodenum 25 cm, jejunum, ileum); large intestine ~1.5 m (caecum, appendix, colon, rectum ~12 cm, anal canal ~4 cm); pancreas — retroperitoneal at L1–L2; kidneys — retroperitoneal T12–L3, right lower than left; greater omentum — fat apron from the greater curvature.
- **Pelvis:** urinary bladder behind the pubis; uterus between bladder and rectum (cf. गर्भाशय between पित्ताशय and पक्वाशय — the classical seat is described by organ order, not exact topography).
**Intestinal length:** total gut ~7.5–9 m in the living (longer in cadavers); ३½ व्याम (a व्याम ≈ the person's height) is of the same order — a teaching comparison, not an exact equation.
**Embryology:** liver and spleen are blood-forming organs in fetal life (hepatic and splenic haemopoiesis), which echoes 'यकृत्-प्लीहा शोणितज'; the lungs bud from the foregut, the gut from the endoderm.""",
    exam=dict(
        weight="Unit weight 4 marks: short notes on कोष्ठाङ्ग (१५) or आशय (७/८) are standard; MCQs on क्लोम, उण्डुक, वपावहन and the उत्पत्ति list.",
        long=["Enumerate the कोष्ठाङ्ग of चरक and the आशय of सुश्रुत and वाग्भट with modern correlation.", "Describe the उत्पत्ति of कोष्ठाङ्ग as per सुश्रुत शारीर ४."],
        short=["पञ्चदश कोष्ठाङ्ग", "आशय", "क्लोम — controversy", "हृदय (classical description)"],
        viva=["How many कोष्ठाङ्ग does चरक list?", "Which is the eighth आशय and where is it?", "फुप्फुस arises from what?", "What is उत्तरगुद and अधरगुद?", "Length of आन्त्र in men and women?"],
    ),
    mistakes=[
        "Including फुप्फुस and उण्डुक in चरक's १५ कोष्ठाङ्ग — they are in सुश्रुत/वाग्भट, not in च. शा. ७/१०.",
        "Writing गर्भाशय among the 7 common आशय. It is the **8th, only in women** (सु. शा. ५/८).",
        "Stating क्लोम = pancreas as settled fact. It is the commonest modern reading, but gall bladder and trachea are also proposed; say 'disputed'.",
    ],
    q=[
        ("चरक के कोष्ठाङ्गों की संख्या", ["१५", "७", "८", "१३"], 0, "पञ्चदश कोष्ठाङ्गानि — च. शा. ७/१०"),
        ("फुप्फुस की उत्पत्ति", ["शोणित फेन", "शोणित किट्ट", "रक्त-मेद प्रसाद", "कफ-शोणित प्रसाद"], 0, "शोणितफेनप्रभवः फुप्फुसः — सु. शा. ४/२५"),
        ("वाग्भट के अनुसार गर्भाशय की स्थिति", ["पित्ताशय और पक्वाशय के बीच", "आमाशय और पित्ताशय के बीच", "मूत्राशय के नीचे", "वाताशय के ऊपर"], 0, "पित्त-पक्वाशयान्तरे — अ. हृ. शा. ३/११"),
        ("पुरुष के आन्त्र की लम्बाई (सुश्रुत)", ["३½ व्याम", "३ व्याम", "४ व्याम", "२½ व्याम"], 0, "सार्धत्रिव्यामान्यन्त्राणि पुंसां — सु. शा. ५/९"),
    ],
))

# ------------------------------------------------------------------ 3 सिरा शारीर
NOTES.append(dict(
    n=12, unit_no=3, slug="sira-sharira-sapta-shata-avedhya",
    title="सिरा शारीर (७०० सिरा, मूल सिरा, वर्ण, अवेध्य सिरा)",
    unit="y1-rs2-3 — Sira Sharir · Paper II · term 2 · 4 marks",
    glance="""
सिरा (vessels that 'flow'; mostly veins and their branches) are **७००** (सु. शा. ७/३; च. शा. ७/१४). They nourish the body like water-channels in a garden and help movements like flexion and extension.
सुश्रुत places their **मूल (root) at the नाभि**, from where they spread up, down and sideways like spokes from a hub; वाग्भट gives **१० मूल सिरा in the हृदय** (अ. हृ. शा. ३/१८).
There are **४० मूल सिरा** — 10 each for वात, पित्त, कफ and रक्त — which branch into **१७५** each (= 700); each दोष's सिरा has its own colour (अरुण, नील, गौर, रोहिणी) and texture.
Yet no सिरा carries one दोष alone — all are **सर्ववहा** (सु. शा. ७/१६–१७).
**९८ सिरा are अवेध्य** (not to be punctured): 16 in the limbs, 32 in the trunk, 50 above the clavicle (सु. शा. ७/२१); सिरावेध is a major therapy (सु. शा. ८), so this list is a safety list.""",
    objectives=[
        "Define सिरा and give its number, मूल and distribution (सुश्रुत, चरक, वाग्भट).",
        "Describe the ४० मूल सिरा and the ७०० सिरा by दोष (वातवह, पित्तवह, कफवह, रक्तवह) with their वर्ण and functions.",
        "Explain why सिरा are called सर्ववहा.",
        "List the अवेध्य सिरा (९८) by region, and relate them to मर्म.",
        "Correlate with the venous system and common venepuncture sites.",
    ],
    terms=[
        ("सिरा", "vessel (√सृ, to flow); vein-like channel", "सु. शा. ७"),
        ("मूल सिरा", "root vessels (४०; वाग्भट: १० in हृदय)", "सु. शा. ७/६; अ. हृ. शा. ३/१८"),
        ("सर्ववहा", "carrying all (दोष) together", "सु. शा. ७/१६"),
        ("अवेध्य / अशस्त्रकृत्य", "not to be punctured / cut", "सु. शा. ७/१९–२२"),
        ("जालन्धरा", "a limb सिरा not to be punctured", "सु. शा. ७/२२; अ. हृ. शा. ३/२१"),
        ("सिरावेध / सिराव्यध", "venesection (bloodletting)", "सु. शा. ८"),
        ("रोहिणी", "red (colour of रक्तवह सिरा)", "सु. शा. ७/१८"),
        ("प्रतान", "branching network (like a leaf's veins)", "सु. शा. ७/३"),
    ],
    core=f"""
### 4.1 Number, function and root

{shloka("su7", "३", ["सप्त सिराशतानि भवन्ति याभिरिदं शरीरमाराम इव जलहारिणीभिः केदार इव च कुल्याभिरुपस्निह्यतेऽनुगृह्यते चाकुञ्चनप्रसारणादिभिर्विशेषैः", "तासां नाभिर्मूलं ततश्च प्रसरन्त्यूर्ध्वमधस्तिर्यक् च"], "सात सौ सिराएँ हैं, जिनसे यह शरीर — जैसे बाग जल ले जाने वाली नालियों से और खेत कुल्याओं से — सींचा जाता है और आकुञ्चन, प्रसारण आदि विशेष [कर्मों] से अनुगृहीत होता है। उनका मूल नाभि है, वहाँ से वे ऊपर, नीचे और तिरछी फैलती हैं।", part=True)}

{shloka("su7", "४–५", ["यावत्यस्तु सिराः काये संभवन्ति शरीरिणाम्।", "नाभ्यां सर्वा निबद्धास्ताः प्रतन्वन्ति समन्ततः॥", "नाभिस्थाः प्राणिनां प्राणाः प्राणान्नाभिर्व्युपाश्रिता।", "सिराभिरावृता नाभिश्चक्रनाभिरिवारकैः॥"], "शरीरधारियों के शरीर में जितनी सिराएँ हैं, वे सब नाभि में बँधी हैं और चारों ओर फैलती हैं। प्राणियों के प्राण नाभि में स्थित हैं और नाभि प्राणों पर आश्रित है; नाभि सिराओं से वैसे घिरी है जैसे पहिये की नाभि (धुरी) अरों से।")}

{shloka("chsha7", "१४", ["नव स्नायुशतानि, सप्त सिराशतानि, द्वे धमनीशते, चत्वारि पेशीशतानि, सप्तोत्तरं मर्मशतं, द्वे सन्धिशते,"], "नौ सौ स्नायु, सात सौ सिरा, दो सौ धमनी, चार सौ पेशी, एक सौ सात मर्म और दो सौ सन्धि [तर्क्य — अनुमान से गिने जाने वाले] हैं।", part=True)}

{shloka("ah3", "१८–२०", ["दश मूल-सिरा हृत्-स्थास् ताः सर्वं सर्वतो वपुः ।", "रसात्मकं वहन्त्य् ओजस् तन्-निबद्धं हि चेष्टितम् ।", "स्थूल-मूलाः सु-सूक्ष्माग्राः पत्त्र-रेखा-प्रतान-वत् ॥", "भिद्यन्ते तास् ततः सप्त-शतान्य् आसां भवन्ति तु ।"], "दस मूल सिराएँ हृदय में स्थित हैं; वे सारे शरीर में सब ओर रसरूप ओज को ले जाती हैं, जिससे [शरीर की] चेष्टा बँधी है। मोटे मूल और अति सूक्ष्म अग्र वाली वे पत्ते की रेखाओं के प्रतान की तरह बँटती हैं; तब इनकी संख्या सात सौ हो जाती है।", part=True)}

{box("key", "**Root of सिरा:** सुश्रुत — नाभि (embryological: umbilical vessels feed the fetus); वाग्भट/चरक school — हृदय (१० मूल सिरा = the great vessels of the heart). Both are asked; write both with references.")}

### 4.2 ४० मूल सिरा → ७००

{shloka("su7", "६", ["तासां मूलसिराश्चत्वारिंशत् तासां वातवाहिन्यो दश पित्तवाहिन्यो दश कफ वाहिन्यो दश दशरक्तवाहिन्यः", "तासां तु वातवाहिनीनां वातस्थानगतानां पञ्चसप्ततिशतं भवति"], "उनमें मूल सिराएँ चालीस हैं — दस वातवाहिनी, दस पित्तवाहिनी, दस कफवाहिनी और दस रक्तवाहिनी। वातस्थान में जाने वाली वातवाहिनी सिराएँ [बँटकर] एक सौ पचहत्तर होती हैं [ऐसे ही प्रत्येक की १७५]।", part=True)}

{table(["सिरा", "मूल", "शाखा", "वर्ण / स्पर्श (सु. शा. ७/१८)", "कर्म (प्राकृत)"], [
    ("वातवहा", "१०", "१७५ (वातस्थान)", "अरुण, वायु से भरी", "क्रियाओं का अप्रतिघात, बुद्धिकर्म में अमोह (७/८)"),
    ("पित्तवहा", "१०", "१७५ (पित्तस्थान)", "उष्ण, नील", "भ्राजिष्णुता, अन्नरुचि, अग्निदीप्ति, अरोगता (७/१०)"),
    ("कफवहा", "१०", "१७५ (कफस्थान)", "शीत, गौर, स्थिर", "अङ्गों में स्नेह, सन्धि-स्थैर्य, बल (७/१२)"),
    ("रक्तवहा", "१०", "१७५ (यकृत्-प्लीहा)", "रोहिणी (लाल), न अति उष्ण न शीत", "धातु-पूरण, वर्ण, स्पर्शज्ञान (७/१४)"),
])}

{shloka("su7", "१८", ["तत्रारुणा वातवहाः पूर्यन्ते वायुना सिराः।", "पित्तादुष्णाश्च नीलाश्च शीता गौर्यः स्थिराः कफात्।", "असृग्वहास्तु रोहिण्यः सिरा नात्युष्ण शीतलाः॥"], "वातवह सिराएँ अरुण (लालिमायुक्त भूरी) होती हैं और वायु से भरी रहती हैं; पित्त से [सिराएँ] उष्ण और नीली; कफ से शीत, गौर (श्वेत) और स्थिर; रक्तवह सिराएँ रोहिणी (लाल) और न अति उष्ण न अति शीतल होती हैं।")}

{shloka("su7", "१६–१७", ["न हि वातं सिराः काश्चिन्न पित्तं केवलं तथा।", "श्लेष्माणं वा वहन्त्येता अतः सर्ववहाः स्मृताः॥", "प्रदुष्टानां हि दोषाणां मूर्च्छितानां प्रधावताम्।", "ध्रुवमुन्मार्गगमनमतः सर्ववहाः स्मृताः॥"], "कोई भी सिरा केवल वात, केवल पित्त या केवल श्लेष्मा को नहीं ले जाती; इसलिए [सब] सिराएँ सर्ववहा कही गई हैं। प्रकुपित, मिश्रित होकर दौड़ते दोषों का उन्मार्ग-गमन निश्चित होता है, इसलिए भी वे सर्ववहा हैं।")}

### 4.3 अवेध्य सिरा (९८)

{shloka("su7", "२०–२१", ["सिराशतानि चत्वारि विद्याच्छाखासु बुद्धिमान्।", "षट्त्रिंशच्च शतं कोष्ठे चतुःषष्टं च मूर्धनि॥", "शाखासु षोडश सिराः कोष्ठे द्वात्रिंशदेव तु।", "पञ्चाशज्जत्रुणश्चोर्ध्वमव्यध्याः परिकीर्तिताः॥"], "बुद्धिमान् जाने कि शाखाओं (चारों अंगों) में चार सौ सिराएँ हैं, कोष्ठ में एक सौ छत्तीस और सिर [-ग्रीवा] में एक सौ चौंसठ। शाखाओं में सोलह, कोष्ठ में बत्तीस और जत्रु के ऊपर पचास सिराएँ अवेध्य कही गई हैं।")}

{table(["क्षेत्र", "सिरा (as listed)", "अवेध्य", "Which (सु. शा. ७/२२, summary)"], [
    ("एक शाखा (×4)", "१००", "४ (×4 = १६)", "जालन्धरा १, अभ्यन्तर ३ — उर्वी २, लोहिताक्ष १"),
    ("श्रोणि", "३२", "८", "विटप २+२, कटीकतरुण २+२"),
    ("पार्श्व (दोनों)", "१६", "२", "एक-एक ऊर्ध्वगा — पार्श्वसन्धिगत"),
    ("पृष्ठ", "२४", "४", "बृहती (ऊर्ध्वगामी) २+२"),
    ("उदर", "२४", "४", "मेढ्र के ऊपर रोमराजी के दोनों ओर २+२"),
    ("वक्ष", "४०", "१४", "हृदय २, स्तनमूल ४, स्तनरोहित-अपलाप-अपस्तम्भ ८"),
    ("ग्रीवा", "५६", "१६", "मर्मसंज्ञा १२ (नीला-मन्या ४, मातृका ८) + कृकाटिका २ + विधुर २"),
    ("हनु", "१६", "४", "सन्धिधमनी २+२"),
    ("जिह्वा", "३६", "४", "नीचे की १६ में से रसवहा २, वाग्वहा २"),
    ("नासा", "२४", "५", "औपनासिकी ४, तालु की १"),
    ("नेत्र", "३८", "२", "अपाङ्ग १+१"),
    ("कर्ण", "१०", "२", "शब्दवाहिनी १+१"),
    ("ललाट", "६० (नासा-नेत्रगत)", "७", "केशान्त ४, आवर्त १+१, स्थपनी १"),
    ("शङ्ख", "१०", "२", "शङ्खसन्धिगता १+१"),
    ("मूर्धा", "१२", "८", "उत्क्षेप २, सीमन्त ५, अधिपति १"),
])}

{box("mem", "**७०० = ४०० शाखा + १३६ कोष्ठ + १६४ ऊर्ध्वजत्रु.** **अवेध्य ९८ = १६ + ३२ + ५०.** Almost every अवेध्य सिरा lies under a **मर्म** — learn them with the मर्म table (वाग्भट also gives ९८, अ. हृ. शा. ३/३४).")}

{box("key", "सिराव्यध (venesection) is called half of शल्य treatment by सुश्रुत (शा. ८). Puncturing an अवेध्य सिरा causes वैकल्य (disability) or death (सु. शा. ७/१९) — the classical rule is a vascular-safety map.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> नाभि (मूल) ⟶ ४० मूल सिरा ⟶ १०×4 दोष ⟶ १७५×4 = ७००
> 🔵 वात — अरुण · 🔴 पित्त — नील, उष्ण · 🟢 कफ — गौर, शीत, स्थिर · रक्त — रोहिणी
> Distribution: शाखा ४०० · कोष्ठ १३६ · ऊर्ध्वजत्रु १६४ ‖ अवेध्य: १६ · ३२ · ५० = ९८""",
    clinical="""
**Veins and venous return.** Systemic veins return blood to the right atrium through the superior and inferior venae cavae; the **hepatic portal vein** drains the gut and spleen to the liver (cf. रक्तवह सिरा rooted in यकृत्-प्लीहा). Superficial limb veins: cephalic, basilic, **median cubital** (commonest venepuncture site), great and small saphenous veins.
**Why 'सिरा' ≈ veins:** they are numerous, branch like leaf veins, are punctured in सिरावेध (veins, not arteries, are opened in phlebotomy) and their colours read like venous blood (bluish-red). Some सिरा descriptions (e.g. pulsating vessels) fit arteries or lymphatics too — the classical term is wider than 'vein'.
**Fetal circulation:** the umbilical vein carries oxygenated blood from the placenta to the fetus — a useful link for सुश्रुत's नाभि as the मूल of सिरा.
**Safety:** avoid the femoral vessels in the groin (cf. लोहिताक्ष/विटप), the internal jugular–carotid region in the neck (नीला, मन्या, मातृका) and the temporal region (शङ्ख) — modern surgical danger zones overlap the अवेध्य list.
**Therapeutic phlebotomy** today is used for polycythaemia vera and haemochromatosis.""",
    exam=dict(
        weight="Unit weight 4 marks: short notes on सिरा संख्या/वर्ण, सर्ववहा, अवेध्य सिरा; MCQs on ७००, ४०, १७५, ९८, नाभि as मूल.",
        long=["Describe सिरा शारीर: number, मूल, types according to दोष with वर्ण and functions, and अवेध्य सिरा."],
        short=["मूल सिरा", "सिराओं का वर्ण", "सर्ववहा सिरा", "अवेध्य सिरा"],
        viva=["What is the मूल of सिरा per सुश्रुत and per वाग्भट?", "How many सिरा carry each दोष?", "Colour of कफवहा सिरा?", "Total अवेध्य सिरा?", "Name the commonest venepuncture vein."],
    ),
    mistakes=[
        "Writing that each सिरा carries only one दोष. सुश्रुत himself calls them **सर्ववहा** (७/१६–१७); the दोष-wise naming is by predominance.",
        "Saying सुश्रुत places the मूल of सिरा in the हृदय. सुश्रुत: **नाभि**; हृदय is वाग्भट's (and the root of चरक's महामूल धमनी, the ओजोवह vessels).",
        "Adding up अवेध्य as १६+३२+५४. The third figure is **५० (ऊर्ध्वजत्रु)**, total **९८**.",
    ],
    q=[
        ("सुश्रुत के अनुसार सिराओं की संख्या", ["७००", "२००", "९००", "५००"], 0, "सप्त सिराशतानि — सु. शा. ७/३"),
        ("पित्तवह सिरा का वर्ण", ["नील, उष्ण", "अरुण", "गौर, शीत", "रोहिणी"], 0, "पित्तादुष्णाश्च नीलाश्च — सु. शा. ७/१८"),
        ("ऊर्ध्वजत्रु में अवेध्य सिरा", ["५०", "१६", "३२", "९८"], 0, "पञ्चाशज्जत्रुणश्चोर्ध्वमव्यध्याः — सु. शा. ७/२१"),
        ("वाग्भट के अनुसार मूल सिराएँ कहाँ स्थित हैं?", ["हृदय", "नाभि", "यकृत्", "मूर्धा"], 0, "दश मूल-सिरा हृत्-स्थाः — अ. हृ. शा. ३/१८"),
    ],
))

# ------------------------------------------------------------------ 4 धमनी शारीर
NOTES.append(dict(
    n=13, unit_no=4, slug="dhamani-sharira-chaturvimshati",
    title="धमनी शारीर (२४ धमनी — ऊर्ध्वग, अधोग, तिर्यग्ग; सिरा-धमनी-स्रोतस् भेद)",
    unit="y1-rs2-4 — Dhamani Sharir · Paper II · term 2 · 2 marks",
    glance="""
धमनी (from √ध्मा, 'to blow / pulsate') are the pulsating vessels. सुश्रुत describes **२४ धमनी arising from the नाभि**: **१० ऊर्ध्वगामी**, **१० अधोगामी** and **४ तिर्यग्गामी** (सु. शा. ९/३–४).
The ऊर्ध्वगा reach the हृदय and branch to 30; they carry the senses (शब्द, स्पर्श, रूप, रस, गन्ध), breathing, yawning, speech, sleep and waking, tears and breast milk. The अधोगा reach the पित्ताशय, separate the nourishing रस from waste, carry वात, मूत्र, पुरीष, शुक्र, आर्तव downward. The तिर्यग्गा divide into countless branches opening at the रोमकूप — sweat goes out, अभ्यङ्ग-लेप goes in, and touch is felt through them.
सुश्रुत insists सिरा, धमनी and स्रोतस् are **different** (by appearance, root, function and authority) though they look alike because they lie close and are fine (सु. शा. ९/३).
चरक gives **२०० धमनी** (च. शा. ७/१४) and roots the great vessels (१० महामूल धमनी) in the **हृदय** (च. सू. ३०/३–८); वाग्भट follows सुश्रुत's 24 from the नाभि (अ. हृ. शा. ३/३९).""",
    objectives=[
        "Define धमनी and give its number and मूल as per सुश्रुत, चरक and वाग्भट.",
        "Describe the ऊर्ध्वगामी, अधोगामी and तिर्यग्गामी धमनी with their functions.",
        "Distinguish सिरा, धमनी and स्रोतस् with the four reasons of सुश्रुत.",
        "Correlate with the arterial system, pulse points and the skin's absorptive/sensory role.",
    ],
    terms=[
        ("धमनी", "pulsating vessel (√ध्मा, to blow)", "सु. शा. ९"),
        ("ऊर्ध्वगामी / अधोगामी / तिर्यग्गामी", "going upward / downward / sideways", "सु. शा. ९/४"),
        ("नाभिप्रभवा", "arising from the नाभि", "सु. शा. ९/३"),
        ("व्यञ्जनान्यत्व", "difference in appearance", "सु. शा. ९/३"),
        ("मूलसन्नियम", "difference in root", "सु. शा. ९/३"),
        ("कर्मवैशेष्य", "difference in function", "सु. शा. ९/३"),
        ("गवाक्षित", "latticed (like a window grill)", "सु. शा. ९/९"),
        ("महामूल", "the ten great roots (vessels of हृदय)", "च. सू. ३०/३"),
    ],
    core=f"""
### 4.1 Number and root

{shloka("su9", "३", ["चतुर्विंशतिर्धमन्यो नाभिप्रभवा अभिहिताः", "अन्या एव हि धमन्यः स्रोतांसि च सिराभ्यः कस्मात्", "व्यञ्जनान्यत्वान् मूलसन्नियमात् कर्मवैशेष्यात् आगमाच्च", "केवलं तु परस्परसन्निकर्षात् सदृशागमकर्मत्वात् सौक्ष्म्याच्च विभक्तकर्मणामप्यविभाग इव कर्मसु भवति"], "नाभि से उत्पन्न चौबीस धमनियाँ कही गई हैं। … धमनियाँ और स्रोतस् सिराओं से भिन्न ही हैं — क्यों? लक्षणों (रूप) की भिन्नता, मूल के नियम, कर्म की विशेषता और आगम (शास्त्र-प्रमाण) से। केवल परस्पर निकटता, समान आगम-कर्म और सूक्ष्मता के कारण, अलग कर्म वाली होने पर भी कर्मों में अभेद-सा [दिखता] है।", part=True)}

{shloka("su9", "४", ["तासां तु खलु नाभिप्रभवाणां धमनीनामूर्ध्वगा दश दश चाधोगामिन्यः चतस्रस्तिर्यग्गाः"], "नाभि से उत्पन्न उन धमनियों में दस ऊर्ध्वगामी, दस अधोगामी और चार तिर्यग्गामी हैं।")}

{shloka("ah3", "३९–४०", ["धमन्यो नाभि-संबद्धा विंशतिश् चतुर्-उत्तरा ।", "ताभिः परिवृता नाभिश् चक्र-नाभिर् इवारकैः ॥", "ताभिश् चोर्ध्वम् अधस् तिर्यग् देहो ऽयम् अनुगृह्यते ।"], "नाभि से बँधी धमनियाँ चौबीस हैं; उनसे नाभि वैसे घिरी है जैसे पहिये की धुरी अरों से। उनके द्वारा ऊपर, नीचे और तिरछे यह देह अनुगृहीत (पोषित) होता है।", part=True)}

{shloka("chsu30", "७–८", ["तत् परस्यौजसः स्थानं तत्र चैतन्यसङ्ग्रहः।", "हृदयं महदर्थश्च तस्मादुक्तं चिकित्सकैः॥", "तेन मूलेन महता महामूला मता दश।", "ओजोवहाः शरीरेऽस्मिन् विधम्यन्ते समन्ततः॥"], "वह (हृदय) पर ओज का स्थान है और वहाँ चैतन्य का संग्रह है; इसलिए चिकित्सकों ने हृदय को 'महत्' और 'अर्थ' कहा है। उस महान् मूल (हृदय) से [जुड़ी] दस [धमनियाँ] महामूला मानी गई हैं, जो ओज को ले जाती हुई इस शरीर में सब ओर धड़कती (स्पन्दित होती) हैं।")}

{box("key", "**Number:** सुश्रुत/वाग्भट २४ (नाभि-प्रभव) · चरक २०० (च. शा. ७/१४) with १० महामूल धमनी from हृदय (च. सू. ३०). 'विधम्यन्ते' (pulsate) gives the name धमनी.")}

### 4.2 Functions of the three groups

{shloka("su9", "५", ["ऊर्ध्वगाः शब्दस्पर्शरूपरसगन्धप्रश्वासोच्छ्वासजृम्भितक्षुद्धसितकथितरुदितादीन् विशेषानभिवहन्त्यः शरीरं धारयन्ति", "तास्तु हृदयमभिप्रपन्नास्त्रिधा जायन्ते तास्त्रिंशत्"], "ऊर्ध्वगामी [धमनियाँ] शब्द, स्पर्श, रूप, रस, गन्ध, प्रश्वास, उच्छ्वास, जम्हाई, छींक, हँसना, बोलना, रोना आदि विशेषों को ले जाती हुई शरीर को धारण करती हैं। वे हृदय में पहुँचकर तीन-तीन भागों में बँटकर तीस हो जाती हैं।", part=True)}

{shloka("su9", "७", ["अधोगमास्तु वातमूत्रपुरीषशुक्रार्तवादीन्यधो वहन्ति", "तास्तु पित्ताशयमभिप्रपन्नास्तत्रस्थमेवान्नपानरसं विपक्वमौष्ण्याद्विवेचयन्त्योऽभिवहन्त्यः शरीरं तर्पयन्ति"], "अधोगामी [धमनियाँ] वात, मूत्र, पुरीष, शुक्र, आर्तव आदि को नीचे ले जाती हैं। वे पित्ताशय में पहुँचकर वहाँ स्थित, ऊष्मा से पके अन्न-पान-रस को [मल से] अलग करती हुई ले जाकर शरीर का तर्पण करती हैं।", part=True)}

{shloka("su9", "९", ["तिर्यग्गाणां तु चतसृणां धमनीनामेकैका शतधा सहस्रधा चोत्तरोत्तरं विभज्यन्ते तास्त्वसङ्ख्येयाः", "तासां मुखानि रोमकूपप्रतिबद्धानि यैः स्वेदमभिवहन्ति रसं चाभितर्पयन्त्यन्तर्बहिश्च", "तैरेव चाभ्यङ्गपरिषेकावगाहालेपनवीर्याण्यन्तः शरीरमभिप्रतिपद्यन्ते त्वचि विपक्वानि", "तैरेव च स्पर्शं सुखमसुखं वा गृह्णीते"], "चार तिर्यग्गामी धमनियों में से प्रत्येक आगे-आगे सौ और हज़ार भागों में बँटती है; वे असंख्य हैं। उनके मुख रोमकूपों से जुड़े हैं, जिनसे वे स्वेद बाहर ले जाती हैं और रस से भीतर-बाहर तर्पण करती हैं। उन्हीं से अभ्यङ्ग, परिषेक, अवगाह और आलेप के वीर्य त्वचा में पककर शरीर के भीतर पहुँचते हैं; और उन्हीं से [व्यक्ति] सुखद या दुःखद स्पर्श को ग्रहण करता है।", part=True)}

{table(["ऊर्ध्वगा (१० → ३०)", "अधोगा (१० → ३०)", "तिर्यग्गा (४ → असंख्य)"], [
    ("वात, पित्त, कफ, शोणित, रस — 2 each (10)", "वात, पित्त, कफ, शोणित, रस — 2 each (10)", "रोमकूप में खुलती हैं"),
    ("शब्द, रूप, रस, गन्ध ग्रहण — 8", "अन्नवाहिनी 2 (आन्त्र)", "स्वेद बाहर"),
    ("भाषण 2 · घोष 2", "तोयवहा 2 · मूत्रवहा 2", "अभ्यङ्ग-लेप आदि का वीर्य भीतर"),
    ("स्वप्न 2 · प्रबोध 2", "शुक्रवहा 2 + शुक्र-विसर्ग 2 (स्त्री: आर्तव)", "सुख-दुःख स्पर्श ग्रहण"),
    ("अश्रुवहा 2 · स्तन्यवहा 2 (पुरुष: शुक्र)", "वर्चोनिरसनी 2 · तिर्यग्गा को स्वेद देने वाली 8", "शरीर गवाक्षित (जाल-सा)"),
])}

{shloka("su9", "१०", ["यथा स्वभावतः खानि मृणालेषु बिसेषु च।", "धमनीनां तथा खानि रसो यैरुपचीयते॥"], "जैसे कमल-नाल और बिस में स्वभाव से छिद्र होते हैं, वैसे ही धमनियों में छिद्र होते हैं, जिनसे रस [धातुओं का] पोषण करता है।")}

{box("mem", "**२४ = 10 ↑ + 10 ↓ + 4 ↔.** ↑ = senses, speech, sleep, tears, milk (30 branches at हृदय). ↓ = रस separation at पित्ताशय, मूत्र-पुरीष-शुक्र-आर्तव, sweat supply (30 branches between आम-पक्वाशय). ↔ = skin: sweat out, अभ्यङ्ग in, touch.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> नाभि ⟶ ↑ १० → हृदय → ३० (इन्द्रिय, वाक्, निद्रा, अश्रु, स्तन्य)
> नाभि ⟶ ↓ १० → पित्ताशय / आम-पक्वाशयान्तर → ३० (अन्न, जल, मूत्र, शुक्र-आर्तव, वर्चस्, स्वेद)
> नाभि ⟶ ↔ ४ → शत-सहस्र → रोमकूप (स्वेद ↗, अभ्यङ्ग-वीर्य ↘, स्पर्श)
> सिरा ≠ धमनी ≠ स्रोतस् — व्यञ्जन · मूल · कर्म · आगम""",
    clinical="""
**Arteries.** The aorta arises from the left ventricle: ascending aorta (coronary arteries) → arch (brachiocephalic, left common carotid, left subclavian — 'upward' supply to head, neck, upper limbs) → descending thoracic and abdominal aorta (coeliac trunk, superior and inferior mesenteric, renal, gonadal) → common iliac arteries ('downward' supply). Branches go to every tissue and end in capillaries — fitting the तिर्यग्गा 'countless branches'.
**Pulse points** (where 'धमनी pulsate'): radial, carotid, brachial, femoral, popliteal, posterior tibial, dorsalis pedis, superficial temporal, facial.
**Fetal link:** two umbilical arteries leave the fetus at the umbilicus — another reading of 'नाभिप्रभवा'.
**Skin:** transdermal absorption (nicotine, fentanyl, oestrogen patches; topical NSAIDs) and the sweat glands (≈2–4 million) are the modern picture of the तिर्यग्गा's two-way traffic; cutaneous receptors carry touch, pain and temperature.
Note: the classical धमनी also carry functions modern anatomy gives to nerves (शब्द, रूप, स्वप्न, प्रबोध) — teach धमनी as 'vessels + some nerve pathways', not as arteries alone.""",
    exam=dict(
        weight="Unit weight 2 marks: one short note (ऊर्ध्वग/अधोग/तिर्यग्ग धमनी or सिरा-धमनी-स्रोतस् भेद) or MCQs.",
        long=["Describe धमनी शारीर as per सुश्रुत and distinguish सिरा, धमनी and स्रोतस्."],
        short=["तिर्यग्गामी धमनी", "सिरा-धमनी-स्रोतस् भेद", "ऊर्ध्वगामी धमनी के कर्म"],
        viva=["How many धमनी per सुश्रुत and per चरक?", "Through which धमनी is अभ्यङ्ग absorbed?", "Four reasons why धमनी differ from सिरा?", "Name four pulse points."],
    ),
    mistakes=[
        "Equating धमनी only with arteries. सुश्रुत's धमनी also carry sense-impressions, speech and sleep — functions of nerves.",
        "Writing 24 धमनी arise from हृदय. सुश्रुत: from **नाभि**; the ऊर्ध्वगा later reach the हृदय.",
        "Forgetting चरक's number — **२००** (च. शा. ७/१४).",
    ],
    q=[
        ("ऊर्ध्वगामी धमनियों की संख्या", ["१०", "४", "२४", "३०"], 0, "ऊर्ध्वगा दश — सु. शा. ९/४"),
        ("चरक के अनुसार धमनियों की संख्या", ["२००", "२४", "७००", "१०"], 0, "द्वे धमनीशते — च. शा. ७/१४"),
        ("सुश्रुत के अनुसार सिरा-धमनी भेद का कारण नहीं", ["वर्ण की समानता", "व्यञ्जनान्यत्व", "मूलसन्नियम", "कर्मवैशेष्य"], 0, "सु. शा. ९/३"),
        ("धमनियों के छिद्रों की उपमा", ["मृणाल-बिस", "चक्र-नाभि", "पत्र-रेखा", "केदार-कुल्या"], 0, "यथा स्वभावतः खानि मृणालेषु बिसेषु च — सु. शा. ९/१०"),
    ],
))

# ------------------------------------------------------------------ 5 स्रोतस् शारीर
NOTES.append(dict(
    n=14, unit_no=5, slug="srotas-sharira-mula-viddha-lakshana",
    title="स्रोतस् शारीर (परिभाषा, १३ स्रोतस्, मूल, विद्ध लक्षण, दुष्टि)",
    unit="y1-rs2-5 — Strotas Shaarira · Paper II · term 2 · 7 marks",
    glance="""
स्रोतस् (channels; from √स्रु, to flow) are the hollow pathways through which धातु being transformed are carried: there are as many स्रोतस् as there are structures in the body (च. वि. ५/३).
चरक counts **१३ स्रोतस्** — प्राण, उदक, अन्न, रस, रक्त, मांस, मेद, अस्थि, मज्जा, शुक्र, मूत्र, पुरीष, स्वेदवह — and gives the **मूल** (root/main seat) and **दुष्टि लक्षण** of each (च. वि. ५/७–८).
सुश्रुत describes **११ pairs of योगवाह स्रोतस्** (प्राण, अन्न, उदक, रस, रक्त, मांस, मेद, मूत्र, पुरीष, शुक्र, आर्तववह), with the मूल and the **विद्ध लक्षण** (signs of injury) of each, and defines स्रोतस् as a channel other than सिरा and धमनी (सु. शा. ९/१२–१३).
Bahirmukha स्रोतस् are **९ in men** and **१२ in women** (सु. शा. ५/१०).
स्रोतोदुष्टि shows as अतिप्रवृत्ति, सङ्ग, सिराग्रन्थि or विमार्गगमन (च. वि. ५/२४).""",
    objectives=[
        "Define स्रोतस् (निरुक्ति, परिभाषा) and list its synonyms.",
        "Enumerate the स्रोतस् of चरक and सुश्रुत with their मूल (table).",
        "Describe the विद्ध लक्षण of सुश्रुत's योगवाह स्रोतस्.",
        "Explain स्रोतोदुष्टि हेतु and the four दुष्टि लक्षण; describe the आकृति of स्रोतस्.",
        "Name the बहिर्मुख स्रोतस् and correlate स्रोतस् with modern systems.",
    ],
    terms=[
        ("स्रोतस्", "channel of flow (√स्रु)", "च. वि. ५; सु. शा. ९"),
        ("मूल", "root / principal seat and controlling organ", "च. वि. ५/८; सु. शा. ९/१२"),
        ("योगवाह स्रोतस्", "internal channels in pairs (सुश्रुत, २२)", "सु. शा. ५/६; ९/१२"),
        ("बहिर्मुख स्रोतस्", "external openings (९ / १२)", "सु. शा. ५/१०"),
        ("अयन", "carrying, conveyance", "च. वि. ५/३"),
        ("अतिप्रवृत्ति · सङ्ग · विमार्गगमन", "excess flow · obstruction · wrong-way flow", "च. वि. ५/२४"),
        ("विद्ध लक्षण", "signs of injury to a स्रोतस्", "सु. शा. ९/१२"),
        ("प्रत्याख्याय", "after declaring a poor prognosis", "सु. शा. ९/१२"),
    ],
    core=f"""
### 4.1 Definition

{shloka("chvi5", "३", ["यावन्तः पुरुषे मूर्तिमन्तो भावविशेषास्तावन्त एवास्मिन् स्रोतसां प्रकारविशेषाः।", "स्रोतांसि खलु परिणाममापद्यमानानां धातूनामभिवाहीनि भवन्त्ययनार्थेन॥"], "पुरुष में जितने मूर्तिमान् भाव-विशेष हैं, उतने ही उसमें स्रोतसों के प्रकार हैं। … स्रोतस् परिणाम (रूपान्तरण) को प्राप्त हो रही धातुओं को ले जाने वाले हैं — 'अयन' (वहन) के अर्थ में।", part=True)}

{shloka("su9", "१३", ["मूलात् खादन्तरं देहे प्रसृतं त्वभिवाहि यत्।", "स्रोतस्तदिति विज्ञेयं सिराधमनिवर्जितम्॥"], "मूल से निकला हुआ, देह में फैला हुआ, [द्रव्यों को] ले जाने वाला जो खाली अवकाश है, सिरा और धमनी को छोड़कर, उसे 'स्रोतस्' जानना चाहिए।")}

{shloka("chvi5", "९", ["स्रोतांसि, सिराः, धमन्यः, रसायन्यः, रसवाहिन्यः, नाड्यः, पन्थानः, मार्गाः, शरीरच्छिद्राणि, संवृतासंवृतानि, स्थानानि, आशयाः, निकेताश्चेति शरीरधात्ववकाशानां लक्ष्यालक्ष्याणां नामानि भवन्ति।"], "स्रोतस्, सिरा, धमनी, रसायनी, रसवाहिनी, नाडी, पन्था, मार्ग, शरीरछिद्र, संवृत-असंवृत, स्थान, आशय और निकेत — ये दिखने और न दिखने वाले शरीर-धातुओं के अवकाशों के नाम हैं।", part=True)}

{box("key", "चरक uses सिरा, धमनी, नाडी … as **synonyms** of स्रोतस् (च. वि. ५/९); सुश्रुत insists स्रोतस् is **सिराधमनिवर्जित** (सु. शा. ९/१३). Write both views — it is a favourite question.")}

### 4.2 The स्रोतस् and their मूल

{shloka("chvi5", "८", ["तत्र प्राणवहानां स्रोतसां हृदयं मूलं महास्रोतश्च,", "उदकवहानां स्रोतसां तालुमूलं क्लोम च,", "अन्नवहानां स्रोतसामामाशयो मूलं वामं च पार्श्वं,", "रसवहानां स्रोतसां हृदयं मूलं दश च धमन्यः।", "शोणितवहानां स्रोतसां यकृन्मूलं प्लीहा च।", "मांसवहानां च स्रोतसां स्नायुर्मूलं त्वक् च।", "मेदोवहानां स्रोतसां वृक्कौ मूलं वपावहनं च।", "अस्थिवहानां स्रोतसां मेदो मूलं जघनं च।", "मज्जवहानां स्रोतसामस्थीनि मूलं सन्धयश्च।", "शुक्रवहानां स्रोतसां वृषणौ मूलं शेफश्च।", "मूत्रवहानां स्रोतसां बस्तिर्मूलं वङ्क्षणौ च,", "पुरीषवहानां स्रोतसां पक्वाशयो मूलं स्थूलगुदं च,", "स्वेदवहानां स्रोतसां मेदो मूलं लोमकूपाश्च,"], "प्राणवह स्रोतसों का मूल हृदय और महास्रोतस्; उदकवह का तालुमूल और क्लोम; अन्नवह का आमाशय और वाम पार्श्व; रसवह का हृदय और दस धमनियाँ; शोणितवह का यकृत् और प्लीहा; मांसवह का स्नायु और त्वचा; मेदोवह का वृक्क और वपावहन; अस्थिवह का मेद और जघन; मज्जवह का अस्थियाँ और सन्धियाँ; शुक्रवह का वृषण और शेफ; मूत्रवह का बस्ति और वङ्क्षण; पुरीषवह का पक्वाशय और स्थूलगुद; स्वेदवह का मेद और लोमकूप।", part=True)}

{table(["स्रोतस्", "मूल — चरक (वि. ५/८)", "मूल — सुश्रुत (शा. ९/१२)", "विद्ध लक्षण — सुश्रुत"], [
    ("प्राणवह", "हृदय, महास्रोतस्", "हृदय, रसवाहिनी धमनी", "आक्रोशन, विनमन, मोह, भ्रमण, वेपन, मरण"),
    ("उदकवह", "तालुमूल, क्लोम", "तालु, क्लोम", "पिपासा, सद्योमरण"),
    ("अन्नवह", "आमाशय, वाम पार्श्व", "आमाशय, अन्नवाहिनी धमनी", "आध्मान, शूल, अन्नद्वेष, छर्दि, पिपासा, आन्ध्य, मरण"),
    ("रसवह", "हृदय, दश धमनी", "हृदय, रसवाहिनी धमनी", "शोष; प्राणवह-विद्ध जैसा मरण"),
    ("रक्तवह", "यकृत्, प्लीहा", "यकृत्, प्लीहा, रक्तवाहिनी धमनी", "श्यावाङ्गता, ज्वर, दाह, पाण्डुता, रक्तस्राव, रक्तनेत्रता"),
    ("मांसवह", "स्नायु, त्वक्", "स्नायु, त्वक्, रक्तवहा धमनी", "श्वयथु, मांसशोष, सिराग्रन्थि, मरण"),
    ("मेदोवह", "वृक्क, वपावहन", "कटी, वृक्क", "स्वेद, स्निग्धाङ्गता, तालुशोष, स्थूलशोफ, पिपासा"),
    ("अस्थिवह", "मेद, जघन", "—", "—"),
    ("मज्जवह", "अस्थि, सन्धि", "—", "—"),
    ("शुक्रवह", "वृषण, शेफ", "स्तन, वृषण", "क्लीबता, चिरात् प्रसेक, रक्तशुक्रता"),
    ("मूत्रवह", "बस्ति, वङ्क्षण", "बस्ति, मेढ्र", "आनद्धबस्तिता, मूत्रनिरोध, स्तब्धमेढ्रता"),
    ("पुरीषवह", "पक्वाशय, स्थूलगुद", "पक्वाशय, गुद", "आनाह, दुर्गन्धता, ग्रथितान्त्रता"),
    ("स्वेदवह", "मेद, लोमकूप", "—", "—"),
    ("आर्तववह (स्त्री)", "—", "गर्भाशय, आर्तववाहिनी धमनी", "वन्ध्यात्व, मैथुनासहिष्णुता, आर्तवनाश"),
])}

{shloka("su9", "१२", ["तत्र प्राणवहे द्वे तयोर्मूलं हृदयं रसवाहिन्यश्च धमन्यः", "उदकवहे द्वे तयोर्मूलं तालु क्लोम च तत्र विद्धस्य पिपासा सद्योमरणं च", "स्रोतोविद्धं तु प्रत्याख्यायोपचरेत् उद्धृतशल्यं तु क्षतविधानेनोपचरेत्"], "उनमें प्राणवह दो हैं, उनका मूल हृदय और रसवाहिनी धमनियाँ हैं; उदकवह दो हैं, उनका मूल तालु और क्लोम है, वहाँ विद्ध होने पर प्यास और तुरन्त मृत्यु होती है। … स्रोतस् के विद्ध रोगी की प्रत्याख्यान (कठिन/असाध्य कहकर) करके ही चिकित्सा करे; शल्य निकालकर क्षत की विधि से उपचार करे।", part=True)}

{shloka("ah3", "४०–४१", ["स्रोतांसि नासिके कर्णौ नेत्रे पाय्व्-आस्य-मेहनम् ।", "स्तनौ रक्त-पथश् चेति नारीणाम् अधिकं त्रयम् ।", "जीवितायतनान्य् अन्तः स्रोतांस्य् आहुस् त्रयो-दश ॥"], "[बाह्य] स्रोतस् हैं — दो नासिका, दो कर्ण, दो नेत्र, पायु, मुख और मेहन (मूत्रमार्ग) [= ९]; स्त्रियों में दो स्तन और रक्तपथ — तीन अधिक। भीतर के स्रोतस् तेरह हैं, जिन्हें जीवन के आयतन कहा गया है।", part=True)}

{box("mem", "**चरक १३** (प्राण-उदक-अन्न · रस-रक्त-मांस-मेद-अस्थि-मज्जा-शुक्र · मूत्र-पुरीष-स्वेद) + मनोवह (चरक elsewhere). **सुश्रुत ११ pairs = २२ योगवाह** (no अस्थि, मज्जा, स्वेद; adds आर्तव). **बहिर्मुख ९ / स्त्री १२** (+२ स्तन, १ रक्तपथ).")}

### 4.3 स्रोतोदुष्टि — causes, signs, shape

{shloka("chvi5", "२३–२५", ["आहारश्च विहारश्च यः स्याद्दोषगुणैः समः।", "धातुभिर्विगुणश्चापि स्रोतसां स प्रदूषकः॥", "अतिप्रवृत्तिः सङ्गो वा सिराणां ग्रन्थयोऽपि वा।", "विमार्गगमनं चापि स्रोतसां दुष्टिलक्षणम्॥", "स्वधातुसमवर्णानि वृत्तस्थूलान्यणूनि च।", "स्रोतांसि दीर्घाण्याकृत्या प्रतानसदृशानि च॥"], "जो आहार और विहार दोषों के गुणों के समान और धातुओं के विपरीत गुण वाला हो, वह स्रोतसों को दूषित करता है। अतिप्रवृत्ति, सङ्ग (रुकावट), सिराओं में ग्रन्थियाँ, अथवा विमार्ग-गमन — ये स्रोतसों की दुष्टि के लक्षण हैं। स्रोतस् अपनी धातु के समान वर्ण वाले, गोल, स्थूल और अणु (सूक्ष्म), लम्बे और लता-प्रतान जैसे आकार के होते हैं।")}

{shloka("chvi5", "१०", ["क्षयात् सन्धारणाद्रौक्ष्याद्व्यायामात् क्षुधितस्य च।", "प्राणवाहीनि दुष्यन्ति स्रोतांस्यन्यैश्च दारुणैः॥"], "क्षय, [वेगों के] सन्धारण, रूक्षता, भूखे रहकर व्यायाम करने से तथा अन्य दारुण कारणों से प्राणवह स्रोतस् दूषित होते हैं।")}

{box("key", "**4 दुष्टि लक्षण** = अतिप्रवृत्ति · सङ्ग · सिराग्रन्थि · विमार्गगमन. वाग्भट repeats the same verse (अ. हृ. शा. ३/४४–४५). Detailed हेतु for each स्रोतस् are in च. वि. ५/१०–२२ (see the SA-2 note on स्रोतोविमान).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **Intake:** प्राण (हृदय) · उदक (तालु, क्लोम) · अन्न (आमाशय)
> **धातु:** रस (हृदय) → रक्त (यकृत्-प्लीहा) → मांस (स्नायु-त्वक्) → मेद (वृक्क-वपावहन) → अस्थि (मेद-जघन) → मज्जा (अस्थि-सन्धि) → शुक्र (वृषण-शेफ)
> **मल:** मूत्र (बस्ति-वङ्क्षण) · पुरीष (पक्वाशय-स्थूलगुद) · स्वेद (मेद-लोमकूप)
> **दुष्टि:** ⬆ अतिप्रवृत्ति · ⛔ सङ्ग · ● सिराग्रन्थि · ↪ विमार्गगमन""",
    clinical="""
**स्रोतस् as body systems (editorial correlation):** प्राणवह — respiratory system (with heart–lung unit); उदकवह — water regulation (thirst centre, palate, pancreas/kidney by some); अन्नवह — upper GIT; रसवह — lymph, plasma and the heart; रक्तवह — blood, liver, spleen (haemopoiesis, RBC destruction); मांसवह — muscles, tendons, skin; मेदोवह — adipose tissue (omental/perirenal fat); अस्थि/मज्जावह — skeleton, marrow; शुक्र/आर्तववह — reproductive system; मूत्रवह — urinary tract; पुरीषवह — colon, rectum; स्वेदवह — sweat glands.
**Cellular level:** the 'channel' idea covers capillaries, lymphatics, ducts and even membrane transport channels — the classical स्रोतस् is a functional pathway, not one anatomical tube.
**दुष्टि लक्षण in modern terms:** अतिप्रवृत्ति — diarrhoea, polyuria, haemorrhage; सङ्ग — obstruction (stone, stricture, thrombosis, constipation); सिराग्रन्थि — varicosity, aneurysm, lymph nodes; विमार्गगमन — reflux, fistula, haematemesis.
**विद्ध लक्षण** read like injury to major organs: abdominal penetrating trauma (bowel → distension, peritonitis), urethral/bladder injury (retention), testicular trauma (infertility) — सुश्रुत's rule to 'treat after declaring prognosis' (प्रत्याख्याय) is the medico-legal caution of trauma care.""",
    exam=dict(
        weight="Unit weight 7 marks (second highest in Paper II): a long answer on स्रोतस् (definition, types, मूल, दुष्टि) is common; the मूल table is a must.",
        long=["Define स्रोतस्. Enumerate the स्रोतस् with their मूल as per चरक and सुश्रुत and describe स्रोतोदुष्टि लक्षण.", "Describe the योगवाह स्रोतस् of सुश्रुत with मूल and विद्ध लक्षण."],
        short=["स्रोतस् की परिभाषा और पर्याय", "स्रोतोदुष्टि लक्षण", "बहिर्मुख स्रोतस्", "मेदोवह / मूत्रवह स्रोतस्"],
        viva=["Root of उदकवह स्रोतस्?", "Which स्रोतस् has मेद as मूल (two answers)?", "How many बहिर्मुख स्रोतस् in women?", "सुश्रुत's स्रोतस् definition?", "Shape of स्रोतस्?"],
    ),
    mistakes=[
        "Mixing the मूल of चरक and सुश्रुत (e.g. मेदोवह: चरक वृक्क-वपावहन, सुश्रुत कटी-वृक्क; शुक्रवह: चरक वृषण-शेफ, सुश्रुत स्तन-वृषण). Label the author.",
        "Saying सुश्रुत lists अस्थिवह, मज्जवह and स्वेदवह — he does not (his 11 pairs include आर्तववह instead).",
        "Writing मेद is the मूल of मज्जवह. मेद is the मूल of **अस्थिवह** and **स्वेदवह**; मज्जवह's मूल is अस्थि-सन्धि.",
    ],
    q=[
        ("चरक के अनुसार अस्थिवह स्रोतस् का मूल", ["मेद और जघन", "अस्थि और सन्धि", "वृक्क और वपावहन", "स्नायु और त्वक्"], 0, "अस्थिवहानां स्रोतसां मेदो मूलं जघनं च — च. वि. ५/८"),
        ("उदकवह स्रोतस् विद्ध होने पर (सुश्रुत)", ["पिपासा, सद्योमरण", "आनाह", "क्लीबता", "श्वयथु"], 0, "सु. शा. ९/१२"),
        ("स्त्रियों में बहिर्मुख स्रोतस्", ["१२", "९", "१३", "११"], 0, "सु. शा. ५/१०; अ. हृ. शा. ३/४१"),
        ("स्रोतोदुष्टि लक्षण में नहीं", ["वर्णभेद", "अतिप्रवृत्ति", "सङ्ग", "विमार्गगमन"], 0, "च. वि. ५/२४"),
    ],
))
