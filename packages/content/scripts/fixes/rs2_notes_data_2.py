"""AyUG-RS Paper II notes, units 6–9 (कला, इन्द्रिय, त्वचा, मर्म). AaptaKosha editorial, AI-drafted."""
from collections import Counter

from rs2_notes_lib import box, shloka, table

NOTES = []

# ------------------------------------------------------------------ 6 कला शारीर
NOTES.append(dict(
    n=15, unit_no=6, slug="kala-sharira-sapta-kala",
    title="कला शारीर (सप्त कला — मांसधरा से शुक्रधरा)",
    unit="y1-rs2-6 — Kala Shaarira · Paper II · term 3 · 4 marks",
    glance="""
कला (membranes; limiting layers) are the **सात** boundaries between धातु and आशय — 'धात्वाशयान्तरमर्यादा' (सु. शा. ४/५).
Like the heartwood seen when wood is cut, the धातु is seen when flesh is cut; the कला is covered by स्नायु, wrapped in जरायु-like sheath and coated with श्लेष्मा (सु. शा. ४/६–७).
The seven are **मांसधरा, रक्तधरा, मेदोधरा, श्लेष्मधरा, पुरीषधरा, पित्तधरा, शुक्रधरा** — each with a simile (lotus stalks in mud, milky sap from a cut tree, oiled axle, ghee in milk).
वाग्भट explains कला as the क्लेद between धातु and आशय, 'cooked' by its own ऊष्मा (अ. हृ. शा. ३/९–१०), and identifies **ग्रहणी with पित्तधरा कला**, the bolt at the door of the पक्वाशय (अ. हृ. शा. ३/५०–५२).
Modern correlation: fascia and connective-tissue sheaths, endothelium and vascular linings, adipose and marrow, synovial membrane, intestinal mucosa, and the genital tract.""",
    objectives=[
        "Define कला and explain its formation and nature (सु. शा. ४/५–७; अ. हृ. शा. ३/९–१०).",
        "Describe the seven कला with location, function and simile.",
        "Explain the relation of पित्तधरा कला and ग्रहणी, and of पुरीषधरा कला and उण्डुक.",
        "Correlate each कला with modern membranes/tissues.",
    ],
    terms=[
        ("कला", "membrane; limiting layer between धातु and आशय", "सु. शा. ४/५"),
        ("धात्वाशयान्तरमर्यादा", "the boundary between धातु and आशय", "सु. शा. ४/५"),
        ("जरायु", "chorion-like covering sheath", "सु. शा. ४/७"),
        ("प्रतान", "spreading network", "सु. शा. ४/८"),
        ("वसा", "fat of pure muscle (मांस-स्नेह)", "सु. शा. ४/१३"),
        ("उण्डुक", "caecum, where मल is separated", "सु. शा. ४/१७"),
        ("ग्रहणी", "duodenum (with upper small gut), seat of अग्नि", "अ. हृ. शा. ३/५०"),
        ("अर्गला", "bolt of a door", "अ. हृ. शा. ३/५१"),
    ],
    core=f"""
### 4.1 Definition and nature

{shloka("su4", "५–७", ["कलाः खल्वपि सप्त भवन्ति धात्वाशयान्तरमर्यादाः", "यथा हि सारः काष्ठेषु छिद्यमानेषु दृश्यते।", "तथाहि धातुर्मांसेषु छिद्यमानेषु दृश्यते॥", "स्नायुभिश्च प्रतिच्छन्नान् सन्ततांश्च जरायुणा।", "श्लेष्मणा वेष्टितांश्चापि कलाभागांस्तु तान् विदुः॥"], "कलाएँ भी सात हैं, जो धातु और आशय के बीच की मर्यादा (सीमा) हैं। जैसे काटी जाती लकड़ी में सार दिखता है, वैसे ही काटे जाते मांस में धातु दिखती है। स्नायुओं से ढके, जरायु से निरन्तर लिपटे और श्लेष्मा से वेष्टित उन भागों को कला जानते हैं।")}

{shloka("ah3", "९–१०", ["धात्व्-आशयान्तर-क्लेदो विपक्वः स्वं स्वम् ऊष्मणा ।", "श्लेष्म-स्नाय्व्-अपराच्छन्नः कलाख्यः काष्ठ-सार-वत् ।"], "धातु और आशय के बीच का क्लेद, अपनी-अपनी ऊष्मा से पककर, श्लेष्मा, स्नायु और अपरा (जरायु) से ढका हुआ, लकड़ी के सार की तरह 'कला' कहलाता है।", part=True)}

### 4.2 The seven कला

{shloka("su4", "८–९", ["तासां प्रथमा मांसधरा यस्यां मांसे सिरास्नायुधमनीस्रोतसां प्रताना भवन्ति", "यथा बिसमृणालानि विवर्धन्ते समन्ततः।", "भूमौ पङ्कोदकस्थानि यथा मांसे सिरादयः॥"], "उनमें पहली मांसधरा है, जिसमें मांस के भीतर सिरा, स्नायु, धमनी और स्रोतसों के प्रतान (जाल) होते हैं। जैसे कीचड़-पानी में स्थित बिस और मृणाल भूमि में चारों ओर बढ़ते हैं, वैसे ही मांस में सिरा आदि।")}

{shloka("su4", "१०–११", ["द्वितीया रक्तधरा मांसस्याभ्यन्तरतः तस्यां शोणितं", "विशेषतश्च सिरासु यकृत्प्लीह्नोश्च भवति", "वृक्षाद्यथाभिप्रहतात् क्षीरिणः क्षीरिमावहेत्।", "मांसादेवं क्षतात् क्षिप्रं शोणितं संप्रसिच्यते॥"], "दूसरी रक्तधरा है, मांस के भीतर; उसमें शोणित रहता है, विशेषकर सिराओं में और यकृत्-प्लीहा में। जैसे दूध वाले वृक्ष पर चोट लगने से दूध बहता है, वैसे ही क्षत मांस से शीघ्र रक्त बहता है।")}

{shloka("su4", "१२–१३", ["तृतीया मेदोधरा मेदो हि सर्वभूतानामुदरस्थमण्वस्थिषु च महत्सु च मज्जा", "स्थूलास्थिषु विशेषेण मज्जा त्वभ्यन्तराश्रितः।", "अथेतरेषु सर्वेषु सरक्तं मेद उच्यते।", "शुद्धमांसस्य यः स्नेहः सा वसा परिकीर्तिता॥"], "तीसरी मेदोधरा है; सब प्राणियों का मेद उदर में और छोटी अस्थियों में रहता है, और बड़ी अस्थियों में मज्जा। विशेषकर स्थूल अस्थियों के भीतर मज्जा होती है; अन्य सब [अस्थियों] में रक्तयुक्त [स्नेह] 'मेद' कहलाता है; शुद्ध मांस का जो स्नेह है, वह 'वसा' कही गई है।")}

{shloka("su4", "१४–१५", ["चतुर्थी श्लेष्मधरा सर्वसन्धिषु प्राणभृतां भवति", "स्नेहाभ्यक्ते यथा ह्यक्षे चक्रं साधु प्रवर्तते।", "सन्धयः साधु वर्तन्ते संश्लिष्टाः श्लेष्मणा तथा॥"], "चौथी श्लेष्मधरा प्राणियों की सब सन्धियों में होती है। जैसे स्नेह लगे धुरे पर पहिया ठीक घूमता है, वैसे श्लेष्मा से जुड़ी सन्धियाँ ठीक चलती हैं।")}

{shloka("su4", "१६–१७", ["पञ्चमी पुरीषधरा नाम याऽन्तकोष्ठे मलमभिविभजते पक्वाशयस्था", "यकृत्समन्तात् कोष्ठं च तथाऽन्त्राणि समाश्रिता।", "उण्डुकस्थं विभजते मलं मलधरा कला॥"], "पाँचवीं पुरीषधरा है, जो पक्वाशय में स्थित होकर अन्तःकोष्ठ में मल को अलग करती है। यकृत् के चारों ओर, कोष्ठ और आन्त्रों में आश्रित यह मलधरा कला उण्डुक में स्थित मल का विभाजन करती है।")}

{shloka("su4", "१८–१९", ["षष्ठी पित्तधरा या चतुर्विधमन्नपानमामाशयात्", "प्रच्युतं पक्वाशयोपस्थितं धारयति", "अशितं खादितं पीतं लीढं कोष्ठगतं नृणाम्।", "तज्जीर्यति यथाकालं शोषितं पित्ततेजसा॥"], "छठी पित्तधरा है, जो आमाशय से च्युत होकर पक्वाशय की ओर जाते चार प्रकार के अन्न-पान को धारण करती है। मनुष्यों का खाया, चबाया, पिया और चाटा हुआ, कोष्ठ में गया [आहार] पित्त के तेज से सुखाया जाकर समय पर पच जाता है।")}

{shloka("su4", "२०–२१", ["सप्तमी शुक्रधरा या सर्वप्राणिनां सर्वशरीरव्यापिनी", "यथा पयसि सर्पिस्तु गूढश्चेक्षौ रसो यथा।", "शरीरेषु तथा शुक्रं नृणां विद्याद्भिषग्वरः॥"], "सातवीं शुक्रधरा है, जो सब प्राणियों के सारे शरीर में व्याप्त है। जैसे दूध में घी और ईख में रस छिपा रहता है, वैसे ही श्रेष्ठ वैद्य मनुष्यों के शरीर में शुक्र को [व्याप्त] जाने।")}

{shloka("ah3", "५०–५२", ["तद्-अधिष्ठानम् अन्नस्य ग्रहणाद् ग्रहणी मता ।", "सैव धन्वन्तरि-मते कला पित्त-धराह्वया ॥", "आयुर्-आरोग्य-वीर्यौजो-भूत-धात्व्-अग्नि-पुष्टये ।", "स्थिता पक्वाशय-द्वारि भुक्त-मार्गार्गलेव सा ॥", "भुक्तम् आमाशये रुद्ध्वा सा विपाच्य नयत्य् अधः ।"], "वह (अग्नि) का अधिष्ठान, अन्न को ग्रहण करने से 'ग्रहणी' मानी गई है; धन्वन्तरि के मत में वही 'पित्तधरा' नाम की कला है। आयु, आरोग्य, वीर्य, ओज, भूत, धातु और अग्नि की पुष्टि के लिए वह पक्वाशय के द्वार पर, खाए हुए [अन्न] के मार्ग की अर्गला (सिटकनी) की तरह स्थित है। वह खाए हुए को आमाशय में रोककर, पकाकर नीचे ले जाती है।", part=True)}

{table(["कला", "स्थान / कर्म (सुश्रुत)", "उपमा", "Modern correlation (editorial)"], [
    ("१ मांसधरा", "मांस में सिरा-स्नायु-धमनी-स्रोतस् का प्रतान", "कीचड़ में बिस-मृणाल", "deep fascia, epimysium–perimysium with neurovascular bundles"),
    ("२ रक्तधरा", "मांस के भीतर; सिरा, यकृत्, प्लीहा में रक्त", "क्षीरी वृक्ष से क्षीर", "endothelium / tunica intima; sinusoids of liver and spleen"),
    ("३ मेदोधरा", "उदर, अणु-अस्थि में मेद; महत् अस्थि में मज्जा", "—", "adipose tissue, omentum; endosteum and bone marrow"),
    ("४ श्लेष्मधरा", "सब सन्धियों में", "स्नेहयुक्त अक्ष पर चक्र", "synovial membrane and synovial fluid"),
    ("५ पुरीषधरा", "पक्वाशय, उण्डुक — मल विभाजन", "—", "mucosa of caecum–colon (water absorption)"),
    ("६ पित्तधरा", "आमाशय-पक्वाशय के बीच अन्न धारण; = ग्रहणी", "पक्वाशय-द्वार की अर्गला", "mucosa of duodenum / small intestine (digestion, absorption)"),
    ("७ शुक्रधरा", "सर्वशरीरव्यापी", "दूध में घी, ईख में रस", "genital tract (and reproductive potential throughout the body)"),
])}

{box("mem", "**मा-र-मे-श्ले-पु-पि-शु** (मांस, रक्त, मेद, श्लेष्म, पुरीष, पित्त, शुक्र). Similes: मांस — lotus stalks; रक्त — milky tree; श्लेष्म — oiled axle; शुक्र — ghee in milk, juice in sugarcane; पित्तधरा = ग्रहणी (वाग्भट).")}

{box("key", "कला are seven, आशय are seven, त्वचा are seven (सुश्रुत) — all formed as the 'पाक' of शुक्र-शोणित like layers on boiling milk. Do not confuse the seventh **कला** (शुक्रधरा) with the seventh **त्वचा** (मांसधरा).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> धातु ║कला║ आशय
> मांसधरा (प्रतान) · रक्तधरा (यकृत्-प्लीहा, सिरा) · मेदोधरा (उदर / मज्जा) · श्लेष्मधरा (सन्धि) · पुरीषधरा (उण्डुक) · पित्तधरा = ग्रहणी (आम ↔ पक्व द्वार) · शुक्रधरा (सर्वशरीर)""",
    clinical="""
**Membranes in modern anatomy:** epithelial membranes (mucous — GI, respiratory, urogenital; serous — pleura, pericardium, peritoneum; cutaneous — skin) and connective-tissue membranes (synovial, fascial, periosteal/endosteal).
- **श्लेष्मधरा ↔ synovial membrane:** secretes hyaluronic-acid-rich synovial fluid that lubricates joints — exactly the oiled-axle simile. In osteoarthritis the fluid's lubricating quality falls (cf. श्लेषक कफ क्षय).
- **पित्तधरा / ग्रहणी ↔ duodenum and small-intestinal mucosa:** bile and pancreatic juice enter the 2nd part of the duodenum; villi and enzymes digest and absorb. **ग्रहणी रोग** (malabsorption, IBS-like states) is explained by the weakness of this कला–अग्नि.
- **पुरीषधरा ↔ caecum/colon mucosa:** absorbs water and electrolytes, forms faeces.
- **रक्तधरा ↔ vascular endothelium;** liver and spleen sinusoids.
- **मेदोधरा ↔ adipose tissue and bone marrow** (yellow marrow is fat).
- **मांसधरा ↔ fascia** carrying vessels and nerves into muscle.
These are teaching correlations; the classical कला is a functional boundary, not always a single microscopic layer.""",
    exam=dict(
        weight="Unit weight 4 marks: short note on सप्त कला (names + one line each) is standard; MCQs on पित्तधरा = ग्रहणी and the similes.",
        long=["Define कला. Describe the सप्त कला as per सुश्रुत with their modern correlation."],
        short=["पित्तधरा कला", "श्लेष्मधरा कला", "मेदोधरा कला", "कला की परिभाषा"],
        viva=["Who defined कला as धात्वाशयान्तरमर्यादा?", "Which कला is ग्रहणी?", "Simile for श्लेष्मधरा कला?", "Where is मज्जा according to मेदोधरा कला?"],
    ),
    mistakes=[
        "Listing पित्तधरा as 5th and पुरीषधरा as 6th. सुश्रुत's order: पुरीषधरा **५**, पित्तधरा **६**, शुक्रधरा **७**.",
        "Saying the seventh कला is मांसधरा — मांसधरा is the **first कला** and the **seventh त्वचा**.",
        "Writing that ग्रहणी is a separate organ unrelated to कला. वाग्भट says ग्रहणी is सुश्रुत's पित्तधरा कला.",
    ],
    q=[
        ("सन्धियों में रहने वाली कला", ["श्लेष्मधरा", "मेदोधरा", "पित्तधरा", "मांसधरा"], 0, "चतुर्थी श्लेष्मधरा सर्वसन्धिषु — सु. शा. ४/१४"),
        ("उण्डुक में मल का विभाजन करने वाली कला", ["पुरीषधरा", "पित्तधरा", "रक्तधरा", "शुक्रधरा"], 0, "सु. शा. ४/१६–१७"),
        ("'यथा पयसि सर्पिः' — किस कला की उपमा", ["शुक्रधरा", "मेदोधरा", "रक्तधरा", "श्लेष्मधरा"], 0, "सु. शा. ४/२१"),
        ("कलाओं की संख्या", ["७", "६", "८", "५"], 0, "कलाः खल्वपि सप्त — सु. शा. ४/५"),
    ],
))

# ------------------------------------------------------------------ 7 इन्द्रिय शारीर
NOTES.append(dict(
    n=16, unit_no=7, slug="indriya-sharira-pancha-panchaka",
    title="इन्द्रिय शारीर (पञ्चपञ्चक, ज्ञानेन्द्रिय-कर्मेन्द्रिय, अधिष्ठान, मन)",
    unit="y1-rs2-7 — Indriya Shaarira · Paper II · term 3 · 3 marks",
    glance="""
इन्द्रिय (sense faculties) are the instruments through which the आत्मा, with the मन (mind), perceives objects. चरक teaches them as **पञ्चपञ्चक** — 5 इन्द्रिय, 5 इन्द्रियद्रव्य (महाभूत), 5 अधिष्ठान (organ seats), 5 अर्थ (objects) and 5 बुद्धि (perceptions) (च. सू. ८/३–१२).
Each इन्द्रिय is made of all five भूत but one predominates: चक्षु — तेज, श्रोत्र — आकाश, घ्राण — पृथ्वी, रसन — जल, स्पर्शन — वायु (च. सू. ८/१४).
चरक's शारीर lists **5 अधिष्ठान** (त्वक्, जिह्वा, नासिका, अक्षिणी, कर्ण), **5 बुद्धीन्द्रिय** and **5 कर्मेन्द्रिय** (हस्त, पाद, पायु, उपस्थ, जिह्वा) and the हृदय as the one seat of चेतना (च. शा. ७/७–८).
मन is **अतीन्द्रिय** (beyond the senses) and the senses work only when led by the मन (च. सू. ८/४, ७).
For Rachana, the organs (eye, ear, nose, tongue, skin) and the nervous pathways behind them are the anatomical side of this unit.""",
    objectives=[
        "Explain the पञ्चपञ्चक of इन्द्रिय (च. सू. ८).",
        "List the ज्ञानेन्द्रिय, कर्मेन्द्रिय, इन्द्रियाधिष्ठान and the seat of चेतना (च. शा. ७/७–८).",
        "Explain the भौतिक constitution of each इन्द्रिय and the role of मन.",
        "Describe the gross anatomy of the eye, ear, nose, tongue and skin and give pointers to the cranial nerves and sensory cortex.",
    ],
    terms=[
        ("इन्द्रिय", "sense faculty / organ of action", "च. सू. ८; च. शा. ७/७"),
        ("इन्द्रियाधिष्ठान", "anatomical seat of the इन्द्रिय (eye, ear …)", "च. सू. ८/१०"),
        ("इन्द्रियद्रव्य", "the महाभूत an इन्द्रिय is made of", "च. सू. ८/९"),
        ("इन्द्रियार्थ", "object of a sense (शब्द, स्पर्श …)", "च. सू. ८/११"),
        ("इन्द्रियबुद्धि", "perception (चक्षुर्बुद्धि …)", "च. सू. ८/१२"),
        ("बुद्धीन्द्रिय / ज्ञानेन्द्रिय", "sense organs", "च. शा. ७/७"),
        ("कर्मेन्द्रिय", "organs of action", "च. शा. ७/७"),
        ("अतीन्द्रिय", "beyond the senses (मन)", "च. सू. ८/४"),
        ("चेतनाधिष्ठान", "seat of consciousness (हृदय)", "च. शा. ७/८"),
    ],
    core=f"""
### 4.1 पञ्चपञ्चक

{shloka("chsu8", "८–१२", ["तत्र चक्षुः श्रोत्रं घ्राणं रसनं स्पर्शनमिति पञ्चेन्द्रियाणि॥", "पञ्चेन्द्रियद्रव्याणि- खं वायुर्ज्योतिरापो भूरिति॥", "पञ्चेन्द्रियाधिष्ठानानि- अक्षिणी कर्णौ नासिके जिह्वा त्वक् चेति॥", "पञ्चेन्द्रियार्थाः- शब्दस्पर्शरूपरसगन्धाः॥", "पञ्चेन्द्रियबुद्धयः- चक्षुर्बुद्ध्यादिकाः; ताः पुनरिन्द्रियेन्द्रियार्थसत्त्वात्मसन्निकर्षजाः, क्षणिका, निश्चयात्मिकाश्च, इत्येतत्पञ्चपञ्चकम्॥"], "चक्षु, श्रोत्र, घ्राण, रसन और स्पर्शन — ये पाँच इन्द्रियाँ हैं। पाँच इन्द्रियद्रव्य — आकाश, वायु, तेज, जल और पृथ्वी। पाँच इन्द्रियाधिष्ठान — दोनों आँखें, दोनों कान, दोनों नासिका-छिद्र, जिह्वा और त्वचा। पाँच इन्द्रियार्थ — शब्द, स्पर्श, रूप, रस, गन्ध। पाँच इन्द्रियबुद्धियाँ — चक्षुर्बुद्धि आदि; वे इन्द्रिय, इन्द्रियार्थ, सत्त्व (मन) और आत्मा के सन्निकर्ष से उत्पन्न, क्षणिक और निश्चयात्मक हैं। यह पञ्चपञ्चक है।")}

{shloka("chsu8", "१४", ["तत्रानुमानगम्यानां पञ्चमहाभूतविकारसमुदायात्मकानामपि सतामिन्द्रियाणां तेजश्चक्षुषि, खं श्रोत्रे, घ्राणे क्षितिः, आपो रसने, स्पर्शनेऽनिलो विशेषेणोपपद्यते।", "तत्र यद्यदात्मकमिन्द्रियं विशेषात्तत्तदात्मकमेवार्थमनुगृह्णाति,"], "इन्द्रियाँ अनुमान से जानी जाती हैं और पाँचों महाभूतों के विकारों के समुदाय से बनी हैं, फिर भी चक्षु में तेज, श्रोत्र में आकाश, घ्राण में पृथ्वी, रसन में जल और स्पर्शन में वायु विशेष रूप से होता है। जो इन्द्रिय जिस [भूत] से विशेषतः बनी है, वह उसी स्वभाव वाले अर्थ को ग्रहण करती है।", part=True)}

{table(["इन्द्रिय", "द्रव्य (भूत)", "अधिष्ठान", "अर्थ", "बुद्धि"], [
    ("चक्षु", "तेज", "अक्षिणी", "रूप", "चक्षुर्बुद्धि"), ("श्रोत्र", "आकाश", "कर्णौ", "शब्द", "श्रोत्रबुद्धि"),
    ("घ्राण", "पृथ्वी", "नासिके", "गन्ध", "घ्राणबुद्धि"), ("रसन", "जल", "जिह्वा", "रस", "रसनबुद्धि"),
    ("स्पर्शन", "वायु", "त्वक्", "स्पर्श", "स्पर्शबुद्धि"),
])}

### 4.2 ज्ञानेन्द्रिय, कर्मेन्द्रिय, चेतनाधिष्ठान (चरक शारीर)

{shloka("chsha7", "७–८", ["पञ्चेन्द्रियाधिष्ठानानि; तद्यथा- त्वग्, जिह्वा, नासिका, अक्षिणी, कर्णौ च।", "पञ्च बुद्धीन्द्रियाणि; तद्यथा- स्पर्शनं, रसनं, घ्राणं, दर्शनं, श्रोत्रमिति।", "पञ्च कर्मेन्द्रियाणि; तद्यथा- हस्तौ, पादौ, पायुः, उपस्थः, जिह्वा चेति॥", "हृदयं चेतनाधिष्ठानमेकम्॥"], "पाँच इन्द्रियाधिष्ठान — त्वचा, जिह्वा, नासिका, दोनों आँखें और दोनों कान। पाँच बुद्धीन्द्रियाँ — स्पर्शन, रसन, घ्राण, दर्शन, श्रोत्र। पाँच कर्मेन्द्रियाँ — हाथ, पैर, पायु, उपस्थ और जिह्वा। हृदय चेतना का एक [मात्र] अधिष्ठान है।")}

{shloka("ah3", "३–४", ["तत्र खात् खानि देहे ऽस्मिन् श्रोत्रं शब्दो विविक्त-ता ।", "वातात् स्पर्श-त्वग्-उच्छ्वासा वह्नेर् दृग्-रूप-पक्तयः ॥", "आप्या जिह्वा-रस-क्लेदा घ्राण-गन्धास्थि पार्थिवम् ।"], "इस देह में आकाश से छिद्र, श्रोत्र, शब्द और विविक्तता (खालीपन); वायु से स्पर्श, त्वचा और उच्छ्वास; अग्नि से दृष्टि, रूप और पाचन; जल से जिह्वा, रस और क्लेद; और घ्राण, गन्ध तथा अस्थि पार्थिव हैं।", part=True)}

### 4.3 मन and the इन्द्रिय

{shloka("chsu8", "४", ["अतीन्द्रियं पुनर्मनः सत्त्वसञ्ज्ञकं, ‘चेतः’ इत्याहुरेके, तदर्थात्मसम्पदायत्तचेष्टं चेष्टाप्रत्ययभूतमिन्द्रियाणाम्॥"], "मन अतीन्द्रिय है, उसे 'सत्त्व' कहते हैं, कुछ लोग 'चेतस्' कहते हैं; उसकी चेष्टा अपने अर्थ (विषय) और आत्मा की सम्पत्ति पर निर्भर है और वह इन्द्रियों की चेष्टा का कारण है।")}

{shloka("chsu8", "७", ["मनःपुरःसराणीन्द्रियाण्यर्थग्रहणसमर्थानि भवन्ति॥"], "मन को आगे रखकर (मन से संयुक्त होकर) ही इन्द्रियाँ अर्थ को ग्रहण करने में समर्थ होती हैं।")}

{shloka("su4", "३", ["अग्निः सोमो वायुः सत्त्वं रजस्तमः पञ्चेन्द्रियाणि भूतात्मेति प्राणाः"], "अग्नि, सोम, वायु, सत्त्व, रज, तम, पाँच इन्द्रियाँ और भूतात्मा — ये प्राण हैं।")}

{box("key", "**जिह्वा is counted twice** — as अधिष्ठान of रसनेन्द्रिय and as a कर्मेन्द्रिय (speech). **हृदय** is the seat of चेतना (चरक), so the इन्द्रिय-मन-आत्मा chain ends at the हृदय in the classical model; modern anatomy places perception in the brain — teach both and keep them separate.")}

{box("mem", "**तेज-चक्षु, ख-श्रोत्र, क्षिति-घ्राण, आप-रसन, अनिल-स्पर्शन** (च. सू. ८/१४). Pairs to remember: अधिष्ठान is anatomy, इन्द्रिय is faculty, बुद्धि is perception.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> आत्मा ⇄ मन ⇄ इन्द्रिय ⇄ अर्थ ⟶ बुद्धि (क्षणिक, निश्चयात्मक)
> 👁 चक्षु–तेज–रूप · 👂 श्रोत्र–आकाश–शब्द · 👃 घ्राण–पृथ्वी–गन्ध · 👅 रसन–जल–रस · ✋ स्पर्शन–वायु–स्पर्श
> कर्मेन्द्रिय: हस्त · पाद · पायु · उपस्थ · जिह्वा(वाक्)""",
    clinical="""
**Special sense organs (gross anatomy, standard textbook):**
- **Eye:** three coats — fibrous (sclera, cornea), vascular (choroid, ciliary body, iris), nervous (retina: rods, cones, macula, optic disc); lens, aqueous and vitreous humour. Optic nerve (CN II) → optic chiasma → lateral geniculate body → visual cortex (occipital lobe, area 17).
- **Ear:** external (auricle, meatus), middle (tympanic membrane, malleus–incus–stapes, Eustachian tube), internal (cochlea for hearing, vestibule and semicircular canals for balance). CN VIII → auditory cortex (superior temporal gyrus, areas 41/42).
- **Nose:** nasal cavity, septum, conchae; olfactory epithelium in the roof; CN I → olfactory cortex (uncus, medial temporal lobe).
- **Tongue:** taste buds in fungiform, foliate and circumvallate papillae; taste from anterior ⅔ via chorda tympani (CN VII), posterior ⅓ via CN IX, epiglottic region via CN X; motor supply CN XII (cf. जिह्वा as कर्मेन्द्रिय of speech). Gustatory cortex — insula/frontal operculum.
- **Skin:** Meissner (touch), Pacinian (vibration/pressure), Ruffini (stretch), Merkel (pressure), free nerve endings (pain, temperature) → dorsal columns/spinothalamic tracts → postcentral gyrus (areas 3, 1, 2).
**Nervous system pointers:** 12 cranial nerves; 31 pairs of spinal nerves; motor cortex in the precentral gyrus (area 4) drives the कर्मेन्द्रिय; Broca's area (44, 45) for speech.
**Panchabhautika link** (editorial): तेज ↔ light-sensitive photoreceptors; आकाश ↔ air-filled spaces conducting sound; पृथ्वी ↔ solid odorant particles; जल ↔ tastants must dissolve in saliva; वायु ↔ mechanoreceptors.""",
    exam=dict(
        weight="Unit weight 3 marks: short note on पञ्चपञ्चक or ज्ञानेन्द्रिय-कर्मेन्द्रिय; MCQs on इन्द्रियद्रव्य and जिह्वा.",
        long=["Describe इन्द्रिय शारीर with पञ्चपञ्चक and correlate with the anatomy of the special sense organs."],
        short=["पञ्चपञ्चक", "कर्मेन्द्रिय", "इन्द्रियाधिष्ठान", "मन का इन्द्रियों से सम्बन्ध"],
        viva=["Which भूत predominates in घ्राणेन्द्रिय?", "Name the कर्मेन्द्रिय.", "Seat of चेतना per चरक?", "Which cranial nerves carry taste?", "What are the three coats of the eyeball?"],
    ),
    mistakes=[
        "Writing that the इन्द्रिय is the organ itself. The organ (eye) is the **अधिष्ठान**; the इन्द्रिय (चक्षु) is the faculty that works through it.",
        "Pairing घ्राण with वायु or स्पर्श with आकाश. Correct: घ्राण–पृथ्वी, स्पर्शन–वायु, श्रोत्र–आकाश.",
        "Omitting जिह्वा from the कर्मेन्द्रिय list (it replaces वाक् in चरक's list).",
    ],
    q=[
        ("चक्षुरिन्द्रिय में विशेष रूप से भूत", ["तेज", "वायु", "जल", "आकाश"], 0, "तेजश्चक्षुषि — च. सू. ८/१४"),
        ("चरक के अनुसार चेतना का अधिष्ठान", ["हृदय", "मूर्धा", "नाभि", "मस्तिष्क"], 0, "हृदयं चेतनाधिष्ठानमेकम् — च. शा. ७/८"),
        ("इन्द्रियबुद्धि का स्वरूप", ["क्षणिक, निश्चयात्मक", "नित्य", "अनुमानगम्य मात्र", "संशयात्मक"], 0, "च. सू. ८/१२"),
        ("Posterior one-third of tongue का taste किस nerve से", ["Glossopharyngeal (IX)", "Facial (VII)", "Hypoglossal (XII)", "Trigeminal (V)"], 0, "standard anatomy"),
    ],
))

# ------------------------------------------------------------------ 8 त्वचा शारीर
NOTES.append(dict(
    n=17, unit_no=8, slug="twacha-sharira-sapta-twak",
    title="त्वचा शारीर (सप्त त्वचा — सुश्रुत, षट् त्वचा — चरक)",
    unit="y1-rs2-8 — Twacha Sharir · Paper II · term 3 · 3 marks",
    glance="""
त्वचा (skin) forms as शुक्र-शोणित is 'cooked' in the womb, like the layers of cream on boiling milk (सु. शा. ४/४; अ. हृ. शा. ३/८–९).
सुश्रुत describes **७ layers** with names, thickness in fractions of a व्रीहि (rice grain) and the diseases seated in each: अवभासिनी, लोहिता, श्वेता, ताम्रा, वेदिनी, रोहिणी, मांसधरा (सु. शा. ४/४).
चरक describes **६ layers**, named mostly by their diseases: उदकधरा, असृग्धरा, then the seats of सिध्म-किलास, दद्रु-कुष्ठ, अलजी-विद्रधि, and a sixth whose cutting causes fainting (च. शा. ७/४).
The thickness figures hold for fleshy areas, not for the forehead or fingers — a practical note for surgery (सु. शा. ४/४).
The skin is the seat of स्पर्शनेन्द्रिय and of भ्राजक पित्त, and through the रोमकूप it lets out sweat and takes in अभ्यङ्ग-लेप (सु. शा. ९/९).""",
    objectives=[
        "Describe the formation of त्वचा (सन्तानिका उपमा).",
        "Describe the seven layers of त्वचा of सुश्रुत with प्रमाण and रोगाधिष्ठान, and the six layers of चरक.",
        "Compare the two views and correlate with the histology of skin.",
        "State the functions of skin in classical and modern terms (sensation, absorption, sweat, protection).",
    ],
    terms=[
        ("त्वचा / त्वक्", "skin", "सु. शा. ४/४; च. शा. ७/४"),
        ("सन्तानिका", "the skin (cream layer) that forms on boiling milk", "सु. शा. ४/४"),
        ("व्रीहि", "rice grain — unit of thickness", "सु. शा. ४/४"),
        ("अवभासिनी", "the shining (outermost) layer", "सु. शा. ४/४"),
        ("छाया", "complexion-shade (5 kinds)", "सु. शा. ४/४"),
        ("उदकधरा", "water-holding (outer) layer (चरक)", "च. शा. ७/४"),
        ("अधिष्ठान", "seat (of a disease)", "सु. शा. ४/४"),
        ("रोमकूप", "hair follicle / skin pore", "सु. शा. ९/९"),
    ],
    core=f"""
### 4.1 सुश्रुत — सप्त त्वचा

{shloka("su4", "४", ["तस्य खल्वेवंप्रवृत्तस्य शुक्रशोणितस्याभिपच्यमानस्य क्षीरस्येव सन्तानिकाः सप्त त्वचो भवन्ति", "तासां प्रथमाऽवभासिनी नाम या सर्वान् वर्णानवभासयति पञ्चविधां च छायां प्रकाशयति सा व्रीहेरष्टादशभागप्रमाणा सिध्मपद्मकण्टकाधिष्ठाना", "द्वितीया लोहिता नाम षोडशभागप्रमाणा तिलकालकन्यच्छव्यङ्गाधिष्ठाना", "तृतीया श्वेता नाम द्वादशभागप्रमाणा चर्मदलाजगल्लीमषकाधिष्ठाना", "चतुर्थी ताम्रा नामाष्टभागप्रमाणा विविधकिलासकुष्ठाधिष्ठाना", "पञ्चमी वेदिनी नाम पञ्चभागप्रमाणा कुष्ठविसर्पाधिष्ठाना", "षष्ठी रोहिणी नाम व्रीहिप्रमाणा ग्रन्थ्यपच्यर्बुदश्लीपदगलगण्डाधिष्ठाना", "सप्तमी मांसधरा नाम व्रीहिद्वयप्रमाणा भगन्दरविद्रध्यर्शोऽधिष्ठाना", "यदेतत् प्रमाणं निर्दिष्टं तन्मांसलेष्ववकाशेषु न ललाटे सूक्ष्माङ्गुल्यादिषु च"], "इस प्रकार प्रवृत्त होकर पकते हुए शुक्र-शोणित की, दूध की सन्तानिका (मलाई की परत) की भाँति, सात त्वचाएँ बनती हैं। उनमें पहली 'अवभासिनी' है, जो सब वर्णों को प्रकाशित करती है और पाँच प्रकार की छाया प्रकट करती है; वह व्रीहि के अठारहवें भाग जितनी मोटी है और सिध्म तथा पद्मकण्टक का अधिष्ठान है। दूसरी 'लोहिता' — सोलहवाँ भाग; तिलकालक, न्यच्छ और व्यङ्ग का अधिष्ठान। तीसरी 'श्वेता' — बारहवाँ भाग; चर्मदल, अजगल्ली और मषक का अधिष्ठान। चौथी 'ताम्रा' — आठवाँ भाग; विविध किलास और कुष्ठ का अधिष्ठान। पाँचवीं 'वेदिनी' — पाँचवाँ भाग; कुष्ठ और विसर्प का अधिष्ठान। छठी 'रोहिणी' — एक व्रीहि; ग्रन्थि, अपची, अर्बुद, श्लीपद और गलगण्ड का अधिष्ठान। सातवीं 'मांसधरा' — दो व्रीहि; भगन्दर, विद्रधि और अर्श का अधिष्ठान। यह जो प्रमाण बताया गया, वह मांसल स्थानों में है, ललाट और सूक्ष्म अङ्गुलियों आदि में नहीं।", part=True)}

{table(["#", "त्वचा (सुश्रुत)", "प्रमाण (व्रीहि)", "रोगाधिष्ठान", "Probable modern layer (editorial)"], [
    ("१", "अवभासिनी", "1/18", "सिध्म, पद्मकण्टक", "stratum corneum (+ lucidum)"),
    ("२", "लोहिता", "1/16", "तिलकालक, न्यच्छ, व्यङ्ग", "stratum granulosum"),
    ("३", "श्वेता", "1/12", "चर्मदल, अजगल्ली, मषक", "stratum spinosum"),
    ("४", "ताम्रा", "1/8", "किलास, कुष्ठ", "stratum basale (melanocytes)"),
    ("५", "वेदिनी", "1/5", "कुष्ठ, विसर्प", "papillary dermis (sensory endings)"),
    ("६", "रोहिणी", "1", "ग्रन्थि, अपची, अर्बुद, श्लीपद, गलगण्ड", "reticular dermis"),
    ("७", "मांसधरा", "2", "भगन्दर, विद्रधि, अर्श", "hypodermis / subcutaneous tissue"),
])}

### 4.2 चरक — षट् त्वचा

{shloka("chsha7", "४", ["शरीरे षट् त्वचः; तद्यथा- उदकधरा त्वग्बाह्या, द्वितीया त्वसृग्धरा, तृतीया सिध्मकिलाससम्भवाधिष्ठाना, चतुर्थी दद्रूकुष्ठसम्भवाधिष्ठाना, पञ्चमी त्वलजीविद्रधिसम्भवाधिष्ठाना, षष्ठी तु यस्यां छिन्नायां ताम्यत्यन्ध इव च तमः प्रविशति यां चाप्यधिष्ठायारूंषि जायन्ते पर्वसु कृष्णरक्तानि स्थूलमूलानि दुश्चिकित्स्यतमानि च; इति षट् त्वचः।", "एताः षडङ्गं शरीरमवतत्य तिष्ठन्ति॥"], "शरीर में छह त्वचाएँ हैं — बाहरी उदकधरा, दूसरी असृग्धरा, तीसरी सिध्म-किलास की उत्पत्ति का अधिष्ठान, चौथी दद्रु-कुष्ठ की उत्पत्ति का अधिष्ठान, पाँचवीं अलजी-विद्रधि की उत्पत्ति का अधिष्ठान, और छठी वह जिसके कटने पर [व्यक्ति] मूर्च्छित होता है और अन्धे की तरह अन्धकार में प्रवेश करता है, और जिसमें पर्वों (सन्धियों) पर काले-लाल, मोटी जड़ वाले, अत्यन्त कठिन-चिकित्स्य व्रण (अरूंषि) होते हैं। ये छह त्वचाएँ षडङ्ग शरीर को ढककर स्थित हैं।")}

{shloka("ah3", "८–९", ["इति भूत-मयो देहस् तत्र सप्त त्वचो ऽसृजः ।", "पच्यमानात् प्रजायन्ते क्षीरात् संतानिका इव ।"], "इस प्रकार देह भूतमय है; उसमें पकते हुए रक्त से सात त्वचाएँ उत्पन्न होती हैं, जैसे [उबलते] दूध से सन्तानिका (मलाई)।", part=True)}

{table(["चरक (६)", "सुश्रुत (७)"], [
    ("१ उदकधरा", "१ अवभासिनी"), ("२ असृग्धरा", "२ लोहिता"), ("३ सिध्म-किलास अधिष्ठान", "३ श्वेता"),
    ("४ दद्रु-कुष्ठ अधिष्ठान", "४ ताम्रा"), ("५ अलजी-विद्रधि अधिष्ठान", "५ वेदिनी"),
    ("६ प्राणधरा-like (छेदन से तम-प्रवेश; अरूंषि)", "६ रोहिणी"), ("—", "७ मांसधरा"),
])}

### 4.3 Skin as a gateway

{shloka("su9", "९", ["तासां मुखानि रोमकूपप्रतिबद्धानि यैः स्वेदमभिवहन्ति रसं चाभितर्पयन्त्यन्तर्बहिश्च", "तैरेव चाभ्यङ्गपरिषेकावगाहालेपनवीर्याण्यन्तः शरीरमभिप्रतिपद्यन्ते त्वचि विपक्वानि", "तैरेव च स्पर्शं सुखमसुखं वा गृह्णीते"], "उन [तिर्यग्गामी धमनियों] के मुख रोमकूपों से जुड़े हैं, जिनसे वे स्वेद को ले जाती हैं और भीतर-बाहर रस से तर्पण करती हैं; उन्हीं से अभ्यङ्ग, परिषेक, अवगाह और आलेपन के वीर्य त्वचा में पककर शरीर के भीतर पहुँचते हैं; और उन्हीं से [व्यक्ति] सुखद या दुःखद स्पर्श को ग्रहण करता है।", part=True)}

{box("key", "**सुश्रुत ७ (anatomical names + thickness) vs चरक ६ (clinical names).** Both describe the skin as a layered structure from which diseases arise at characteristic depths — the deeper the layer, the deeper the disease (सिध्म in अवभासिनी → भगन्दर/अर्श in मांसधरा).")}

{box("mem", "**अ-लो-श्वे-ता-वे-रो-मां** — अवभासिनी, लोहिता, श्वेता, ताम्रा, वेदिनी, रोहिणी, मांसधरा. Thickness ladder: 1/18 → 1/16 → 1/12 → 1/8 → 1/5 → 1 → 2 व्रीहि.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ▁ अवभासिनी 1/18 — सिध्म
> ▂ लोहिता 1/16 — तिलकालक, व्यङ्ग
> ▃ श्वेता 1/12 — चर्मदल, मषक
> ▄ ताम्रा 1/8 — किलास, कुष्ठ
> ▅ वेदिनी 1/5 — कुष्ठ, विसर्प
> ▆ रोहिणी 1 — ग्रन्थि, अर्बुद, गलगण्ड
> █ मांसधरा 2 — भगन्दर, विद्रधि, अर्श""",
    clinical="""
**Histology of skin:**
- **Epidermis** (keratinised stratified squamous epithelium, ectoderm): stratum basale (stem cells, melanocytes), spinosum, granulosum, lucidum (thick skin only), corneum. Avascular; 0.05–1.5 mm.
- **Dermis** (mesoderm): papillary layer (loose, capillary loops, Meissner corpuscles) and reticular layer (dense, collagen, hair follicles, sweat and sebaceous glands, Pacinian corpuscles).
- **Hypodermis** (superficial fascia, fat) — not part of skin proper but the seat of abscesses, lipomas and fistula tracks (cf. मांसधरा: विद्रधि, भगन्दर).
Total skin thickness ~0.5 mm (eyelid) to ~4 mm (back, palms, soles) — सुश्रुत's caveat that the figures do not apply to the forehead and fingers fits this variation.
**Clinical depth correlation (editorial):** superficial fungal infections (pityriasis versicolor ≈ सिध्म) are in the stratum corneum; pigmentary changes (vitiligo ≈ किलास) involve basal melanocytes; erysipelas/cellulitis (≈ विसर्प) involve dermis; goitre, tumours and lymphatic filariasis (≈ गलगण्ड, अर्बुद, श्लीपद) lie deeper. These layer-equations are proposals in the literature, not settled facts.
**Functions:** protection, thermoregulation (sweat), sensation, vitamin D synthesis, absorption (transdermal drugs; cf. अभ्यङ्ग), excretion. Skin is ~15–16% of body weight, the largest organ.""",
    exam=dict(
        weight="Unit weight 3 marks: short note on सप्त त्वचा (names, प्रमाण, रोग) is the classic question; MCQs on layer names and the चरक–सुश्रुत difference.",
        long=["Describe त्वचा शारीर as per सुश्रुत and चरक with modern correlation."],
        short=["सप्त त्वचा", "चरक की षट् त्वचा", "अवभासिनी त्वचा", "त्वचा की उत्पत्ति"],
        viva=["Thickness of रोहिणी?", "Which layer shows five छाया?", "Which layer is seat of भगन्दर?", "How many layers per चरक?", "Name the five strata of the epidermis."],
    ),
    mistakes=[
        "Swapping वेदिनी and रोहिणी. Order: …ताम्रा (४), **वेदिनी (५)**, **रोहिणी (६)**, मांसधरा (७).",
        "Giving thickness in अङ्गुल. सुश्रुत uses fractions of a **व्रीहि** (rice grain).",
        "Saying चरक also has 7 layers. चरक: **६** (च. शा. ७/४).",
    ],
    q=[
        ("सुश्रुत के अनुसार त्वचा के स्तर", ["७", "६", "५", "८"], 0, "सप्त त्वचो भवन्ति — सु. शा. ४/४"),
        ("कुष्ठ-विसर्प का अधिष्ठान", ["वेदिनी", "ताम्रा", "रोहिणी", "श्वेता"], 0, "पञ्चमी वेदिनी … कुष्ठविसर्पाधिष्ठाना — सु. शा. ४/४"),
        ("मांसधरा त्वचा का प्रमाण", ["दो व्रीहि", "एक व्रीहि", "व्रीहि का पाँचवाँ भाग", "व्रीहि का आठवाँ भाग"], 0, "व्रीहिद्वयप्रमाणा — सु. शा. ४/४"),
        ("चरक के अनुसार बाहरी त्वचा", ["उदकधरा", "असृग्धरा", "अवभासिनी", "लोहिता"], 0, "उदकधरा त्वग्बाह्या — च. शा. ७/४"),
    ],
))

# ------------------------------------------------------------------ 9 मर्म शारीर
# Full 107-मर्म table. Columns: name, count, region, रचना (सुश्रुत), परिणाम, प्रमाण, स्थान, विद्ध लक्षण.
# Region / structure / prognosis / size from सु. शा. ६/५–१४, २४–२९. Doubtful points are flagged with † (see review).
SAKTHI, BAHU, URA, PRISHTHA, URDHVA = "सक्थि", "बाहु", "उदर-उरः", "पृष्ठ", "ऊर्ध्वजत्रु"
PANI = "स्वपाणितल"
MARMA = [
    # name, count, region, रचना, परिणाम, प्रमाण, स्थान, विद्ध लक्षण
    ("क्षिप्र", 4, "सक्थि-बाहु", "स्नायु", "कालान्तरप्राणहर", "½ अङ्गुल", "अङ्गुष्ठ और अङ्गुलि के बीच", "आक्षेपक से मरण"),
    ("तलहृदय", 4, "सक्थि-बाहु", "मांस", "कालान्तरप्राणहर", "½ अङ्गुल", "तल के मध्य, मध्यमा अङ्गुली की सीध में", "रुजा से मरण"),
    ("कूर्च", 4, "सक्थि-बाहु", "स्नायु", "वैकल्यकर", PANI, "क्षिप्र के ऊपर दोनों ओर", "पाद/हस्त का भ्रमण, वेपन"),
    ("कूर्चशिर", 4, "सक्थि-बाहु", "स्नायु", "रुजाकर", "१ अङ्गुल", "गुल्फ/मणिबन्ध सन्धि के नीचे दोनों ओर", "रुजा, शोफ"),
    ("गुल्फ", 2, SAKTHI, "सन्धि", "रुजाकर", "२ अङ्गुल", "पाद-जङ्घा सन्धि (ankle)", "रुजा, स्तब्धपादता, खञ्जता"),
    ("मणिबन्ध", 2, BAHU, "सन्धि", "रुजाकर", "२ अङ्गुल", "हस्त-प्रकोष्ठ सन्धि (wrist)", "कुण्ठता"),
    ("इन्द्रबस्ति", 4, "सक्थि-बाहु", "मांस", "कालान्तरप्राणहर", "½ अङ्गुल", "जङ्घा (प्रकोष्ठ) के मध्य, पार्ष्णि की ओर", "शोणितक्षय से मरण"),
    ("जानु", 2, SAKTHI, "सन्धि", "वैकल्यकर", "३ अङ्गुल", "जङ्घा-ऊरु सन्धि (knee)", "खञ्जता"),
    ("कूर्पर", 2, BAHU, "सन्धि", "वैकल्यकर", "३ अङ्गुल", "elbow", "कुणि"),
    ("आणि", 4, "सक्थि-बाहु", "स्नायु", "वैकल्यकर †", "½ अङ्गुल", "जानु/कूर्पर से ३ अङ्गुल ऊपर दोनों ओर", "शोफवृद्धि, स्तब्धसक्थिता"),
    ("उर्वी", 4, "सक्थि-बाहु", "सिरा", "वैकल्यकर", "१ अङ्गुल", "ऊरु (बाहु) के मध्य", "शोणितक्षय से सक्थिशोष"),
    ("लोहिताक्ष", 4, "सक्थि-बाहु", "सिरा", "वैकल्यकर", "½ अङ्गुल", "उर्वी के ऊपर, वङ्क्षण (कक्षा) सन्धि के नीचे ऊरुमूल में", "लोहितक्षय से मरण या पक्षाघात"),
    ("विटप", 2, SAKTHI, "स्नायु", "वैकल्यकर", "१ अङ्गुल", "वङ्क्षण और वृषण के बीच", "षाण्ढ्य, अल्पशुक्रता"),
    ("कक्षधर", 2, BAHU, "स्नायु", "वैकल्यकर", "१ अङ्गुल", "वक्ष और कक्षा के बीच", "पक्षाघात"),
    ("गुद", 1, URA, "मांस", "सद्यःप्राणहर", PANI, "स्थूलान्त्र से बँधा, वात-वर्च निकालने वाला", "सद्योमरण"),
    ("बस्ति", 1, URA, "स्नायु", "सद्यःप्राणहर", PANI, "कटी के भीतर मूत्राशय, अल्प मांस-शोणित", "सद्योमरण (अश्मरी-व्रण छोड़कर); एक ओर भिन्न — मूत्रस्रावी व्रण"),
    ("नाभि", 1, URA, "सिरा", "सद्यःप्राणहर", PANI, "आमाशय-पक्वाशय के बीच, सिराओं का प्रभव", "सद्योमरण"),
    ("हृदय", 1, URA, "सिरा", "सद्यःप्राणहर", PANI, "स्तनों के बीच, आमाशय-द्वार, सत्त्व-रज-तम का अधिष्ठान", "सद्योमरण"),
    ("स्तनमूल", 2, URA, "सिरा", "कालान्तरप्राणहर", "१ अङ्गुल †", "स्तन के नीचे २ अङ्गुल, दोनों ओर", "कफपूर्ण कोष्ठ, कास-श्वास से मरण"),
    ("स्तनरोहित", 2, URA, "मांस", "कालान्तरप्राणहर", "½ अङ्गुल", "स्तनचूचुक के ऊपर २ अङ्गुल", "लोहितपूर्ण कोष्ठ, कास-श्वास से मरण"),
    ("अपलाप", 2, URA, "सिरा", "कालान्तरप्राणहर", "½ अङ्गुल", "अंसकूट के नीचे, पार्श्व के ऊपरी भाग में", "रक्त पूय बनकर मरण"),
    ("अपस्तम्भ", 2, URA, "सिरा", "कालान्तरप्राणहर", "½ अङ्गुल", "उरः के दोनों ओर वातवह नाडी", "वातपूर्ण कोष्ठ, कास-श्वास से मरण"),
    ("कटीकतरुण", 2, PRISHTHA, "अस्थि", "कालान्तरप्राणहर", "½ अङ्गुल", "पृष्ठवंश के दोनों ओर, श्रोणिकाण्ड पर", "शोणितक्षय — पाण्डु, विवर्ण, मरण"),
    ("कुकुन्दर", 2, PRISHTHA, "सन्धि", "वैकल्यकर", "½ अङ्गुल", "जघन के बाहरी भाग में पृष्ठवंश के दोनों ओर", "अधःकाय में स्पर्शाज्ञान, चेष्टोपघात"),
    ("नितम्ब", 2, PRISHTHA, "अस्थि", "कालान्तरप्राणहर", "½ अङ्गुल", "श्रोणिकाण्ड के ऊपर, आशय को ढकने वाले", "अधःकाय-शोष, दौर्बल्य से मरण"),
    ("पार्श्वसन्धि", 2, PRISHTHA, "सिरा", "कालान्तरप्राणहर", "१ अङ्गुल", "जघन और पार्श्व के बीच", "लोहितपूर्ण कोष्ठ से मरण"),
    ("बृहती", 2, PRISHTHA, "सिरा", "कालान्तरप्राणहर", "½ अङ्गुल", "स्तनमूल की सीध में पृष्ठवंश के दोनों ओर", "शोणितातिप्रवृत्ति के उपद्रवों से मरण"),
    ("अंसफलक", 2, PRISHTHA, "अस्थि", "वैकल्यकर", "½ अङ्गुल", "पृष्ठ के ऊपर, पृष्ठवंश के दोनों ओर, त्रिक से जुड़े", "बाहु का स्वाप, शोष"),
    ("अंस", 2, PRISHTHA, "स्नायु", "वैकल्यकर", "½ अङ्गुल", "बाहुमूर्धा और ग्रीवा के बीच, अंसपीठ-स्कन्ध बन्धन", "स्तब्धबाहुता"),
    ("नीला", 2, URDHVA, "सिरा (धमनी)", "वैकल्यकर", PANI + " †", "कण्ठनाडी के दोनों ओर", "मूकता, स्वरवैकृत, अरसग्राहिता"),
    ("मन्या", 2, URDHVA, "सिरा (धमनी)", "वैकल्यकर", PANI + " †", "कण्ठनाडी के दोनों ओर", "मूकता, स्वरवैकृत, अरसग्राहिता"),
    ("मातृका", 8, URDHVA, "सिरा", "सद्यःप्राणहर", PANI + " †", "ग्रीवा में दोनों ओर चार-चार सिरा", "सद्योमरण"),
    ("कृकाटिका", 2, URDHVA, "सन्धि", "वैकल्यकर", "½ अङ्गुल", "शिर-ग्रीवा सन्धि", "चलमूर्धता"),
    ("विधुर", 2, URDHVA, "स्नायु", "वैकल्यकर", "½ अङ्गुल", "कर्ण के पीछे नीचे", "बाधिर्य"),
    ("फण", 2, URDHVA, "सिरा", "वैकल्यकर", "½ अङ्गुल", "घ्राणमार्ग के दोनों ओर भीतर", "गन्धाज्ञान"),
    ("अपाङ्ग", 2, URDHVA, "सिरा", "वैकल्यकर", "½ अङ्गुल", "भ्रू-पुच्छ के नीचे, आँख के बाहर", "आन्ध्य, दृष्ट्युपघात"),
    ("आवर्त", 2, URDHVA, "सन्धि", "वैकल्यकर", "½ अङ्गुल", "भ्रुवों के ऊपर निम्न भाग में", "आन्ध्य, दृष्ट्युपघात"),
    ("शङ्ख", 2, URDHVA, "अस्थि", "सद्यःप्राणहर", "½ अङ्गुल", "भ्रू-अन्त के ऊपर, कर्ण और ललाट के बीच", "सद्योमरण"),
    ("उत्क्षेप", 2, URDHVA, "स्नायु", "विशल्यघ्न", "½ अङ्गुल", "शङ्ख के ऊपर केशान्त में", "शल्य रहते जीवित; निकालने पर मरण"),
    ("स्थपनी", 1, URDHVA, "सिरा", "विशल्यघ्न", "½ अङ्गुल", "भ्रुवों के मध्य", "उत्क्षेप के समान"),
    ("सीमन्त", 5, URDHVA, "सन्धि", "कालान्तरप्राणहर", PANI, "शिर की पाँच सन्धियाँ (sutures)", "उन्माद, भय, चित्तनाश से मरण"),
    ("शृङ्गाटक", 4, URDHVA, "सिरा", "सद्यःप्राणहर", PANI, "घ्राण-श्रोत्र-अक्षि-जिह्वा को तर्पण करने वाली सिराओं का सन्निपात", "सद्योमरण"),
    ("अधिपति", 1, URDHVA, "सन्धि", "सद्यःप्राणहर", "½ अङ्गुल", "मस्तक के भीतर ऊपर सिरा-सन्धि-सन्निपात, रोमावर्त", "सद्योमरण"),
]


def _check_marma():
    tot = sum(m[1] for m in MARMA)
    assert tot == 107, tot

    def per_limb(m):  # four-limb marmas are listed as 4 (2 सक्थि + 2 बाहु)
        return m[1]
    struct = Counter()
    prog = Counter()
    size = Counter()
    region = Counter()
    for name, c, reg, r, p, s, _, _ in MARMA:
        struct[r.split(" ")[0]] += c
        prog[p.replace(" †", "")] += c
        size[s.replace(" †", "")] += c
        if reg == "सक्थि-बाहु":
            region[SAKTHI] += c // 2
            region[BAHU] += c // 2
        else:
            region[reg] += c
    assert struct == Counter({"मांस": 11, "सिरा": 41, "स्नायु": 27, "अस्थि": 8, "सन्धि": 20}), struct
    assert prog == Counter({"सद्यःप्राणहर": 19, "कालान्तरप्राणहर": 33, "विशल्यघ्न": 3, "वैकल्यकर": 44, "रुजाकर": 8}), prog
    assert region == Counter({SAKTHI: 22, BAHU: 22, URA: 12, PRISHTHA: 14, URDHVA: 37}), region
    assert size == Counter({PANI: 29, "१ अङ्गुल": 16, "२ अङ्गुल": 4, "३ अङ्गुल": 4, "½ अङ्गुल": 54}), size
    return struct, prog, region, size


_STRUCT, _PROG, _REGION, _SIZE = _check_marma()
MARMA_TABLE = table(["#", "मर्म", "सं.", "क्षेत्र", "रचना", "परिणाम", "प्रमाण", "स्थान", "विद्ध लक्षण"],
                    [(i, *m) for i, m in enumerate(MARMA, 1)])

NOTES.append(dict(
    n=18, unit_no=9, slug="marma-sharira-saptottara-shata",
    title="मर्म शारीर (१०७ मर्म — परिभाषा, रचना, स्थान, परिणाम, प्रमाण भेद)",
    unit="y1-rs2-9 — Marma Sharira · Paper II · term 2 · 15 marks",
    glance="""
मर्म (vital points) are the meeting places of मांस, सिरा, स्नायु, अस्थि and सन्धि where प्राण specially resides, so injury there brings death or disability (सु. शा. ६/१५). There are **१०७ मर्म** (सु. शा. ६/३; च. शा. ७/१४; अ. हृ. शा. ४/१).
सुश्रुत classifies them five ways: by **रचना** (मांस ११, सिरा ४१, स्नायु २७, अस्थि ८, सन्धि २०), by **क्षेत्र** (each limb ११ = ४४, उदर-उरः १२, पृष्ठ १४, ऊर्ध्वजत्रु ३७), by **परिणाम** (सद्यःप्राणहर १९, कालान्तरप्राणहर ३३, विशल्यघ्न ३, वैकल्यकर ४४, रुजाकर ८) and by **प्रमाण** (size, from ½ अङ्गुल to one's own palm).
The परिणाम follows the dominant भूत/गुण: सद्यःप्राणहर are आग्नेय, कालान्तर सौम्य-आग्नेय, विशल्यघ्न वायव्य, वैकल्यकर सौम्य, रुजाकर अग्नि-वायु (सु. शा. ६/१६).
चरक stresses the **त्रिमर्म** (हृदय, बस्ति, शिर) and counts the first six प्राणायतन as मर्म (च. शा. ७/९); वाग्भट adds a sixth रचना group, **धमनी मर्म** (अ. हृ. शा. ४/३८–४४).
This is the heaviest unit of Paper II (15 marks): learn the table below and the five classifications with their numbers.""",
    objectives=[
        "Define मर्म (सुश्रुत, वाग्भट) and explain why injury there is dangerous.",
        "Classify the १०७ मर्म by रचना, क्षेत्र (स्थान), परिणाम and प्रमाण, with numbers and names.",
        "Explain the पाञ्चभौतिक basis of the परिणाम groups and the time to death.",
        "Locate each मर्म and state its विद्ध लक्षण; give probable modern correlation of important मर्म.",
        "Compare सुश्रुत's and वाग्भट's रचना classification; state चरक's त्रिमर्म.",
        "Apply मर्म knowledge in surgery, trauma and मर्म चिकित्सा.",
    ],
    terms=[
        ("मर्म", "vital point; site where प्राण specially resides", "सु. शा. ६/१५"),
        ("सन्निपात", "confluence / meeting place", "सु. शा. ६/१५"),
        ("सद्यःप्राणहर", "kills quickly (within 7 days)", "सु. शा. ६/८, २३"),
        ("कालान्तरप्राणहर", "kills after an interval (15 days–1 month)", "सु. शा. ६/८, २३"),
        ("विशल्यघ्न", "kills when the foreign body is removed", "सु. शा. ६/८, १६"),
        ("वैकल्यकर", "causes deformity / disability", "सु. शा. ६/८"),
        ("रुजाकर", "causes pain", "सु. शा. ६/८"),
        ("मर्माभिघात", "injury to a मर्म", "सु. शा. ६/४२"),
        ("त्रिमर्म", "the three chief मर्म: हृदय, बस्ति, शिर (चरक)", "च. सि. ९ (not quoted)"),
        ("ऊर्ध्वजत्रु", "above the clavicle", "सु. शा. ६/५"),
    ],
    core=f"""
### 4.1 Definition and number

{shloka("su6", "१५", ["मर्माणि मांससिरास्नाय्वस्थिसन्धिसन्निपाताः तेषु स्वभावत एव विशेषेण", "प्राणास्तिष्ठन्ति तस्मान्मर्मस्वभिहतास्तांस्तान् भावानापद्यन्ते"], "मर्म मांस, सिरा, स्नायु, अस्थि और सन्धि के सन्निपात (मिलन-स्थल) हैं; उनमें स्वभाव से ही विशेष रूप से प्राण रहते हैं; इसलिए मर्मों पर आघात होने पर [व्यक्ति] उन-उन [मरण, वैकल्य आदि] भावों को प्राप्त होता है।")}

{shloka("ah4", "३७–३८", ["विषमं स्पन्दनं यत्र पीडिते रुक् च मर्म तत् ॥", "मांसास्थि-स्नायु-धमनी-सिरा-संधि-समागमः ।", "स्यान् मर्मेति च तेनात्र सु-तरां जीवितं स्थितम् ॥"], "जहाँ विषम (असामान्य) स्पन्दन हो और दबाने पर पीड़ा हो, वह मर्म है। मांस, अस्थि, स्नायु, धमनी, सिरा और सन्धि का समागम मर्म होता है, और इसीलिए यहाँ जीवन विशेष रूप से स्थित है।", part=True)}

{shloka("su6", "३–४", ["सप्तोत्तरं मर्मशतम्", "तानि मर्माणि पञ्चात्मकानिभवन्ति तद्यथामांसमर्माणि सिरामर्माणि स्नायुमर्माणि अस्थिमर्माणि सन्धिमर्माणि चेति", "तत्रैकादश मांसमर्माणि एकचत्वारिंशत् सिरामर्माणि सप्तविंशतिः स्नायुमर्माणि अष्टावस्थिमर्माणि विंशतिः सन्धिमर्माणि चेति तदेतत् सप्तोत्तरं मर्मशतम्"], "मर्म एक सौ सात हैं। वे पाँच प्रकार के हैं — मांस मर्म, सिरा मर्म, स्नायु मर्म, अस्थि मर्म और सन्धि मर्म। उनमें ग्यारह मांस मर्म, इकतालीस सिरा मर्म, सत्ताईस स्नायु मर्म, आठ अस्थि मर्म और बीस सन्धि मर्म हैं — यह एक सौ सात मर्म हैं।", part=True)}

{shloka("chsha7", "९", ["दश प्राणायतनानि; तद्यथा- मूर्धा, कण्ठः, हृदयं, नाभिः, गुदं, बस्तिः, ओजः, शुक्रं, शोणितं, मांसमिति।", "तेषु षट् पूर्वाणि मर्मसङ्ख्यातानि॥"], "दस प्राणायतन हैं — मूर्धा, कण्ठ, हृदय, नाभि, गुद, बस्ति, ओज, शुक्र, शोणित और मांस। उनमें पहले छह मर्मों में गिने गए हैं।")}

### 4.2 Classification by region (क्षेत्र)

{shloka("su6", "५", ["तेषामेकादशैकस्मिन् सन्क्थि भवन्ति एतेनेतरसक्थि बाहू च व्याख्यातौ उदरोरसोर्द्वादश चतुर्दश पृष्ठे ग्रीवां प्रत्यूर्ध्वं सप्तत्रिंशत्"], "उनमें ग्यारह एक सक्थि (टाँग) में हैं; इसी से दूसरी सक्थि और दोनों बाहुओं का भी वर्णन हो गया। उदर-उरः में बारह, पृष्ठ में चौदह और ग्रीवा से ऊपर सैंतीस हैं।")}

{shloka("ah4", "१", ["सप्तोत्तरं मर्म-शतं तेषाम् एका-दशादिशेत् ।", "पृथक् सक्थ्नोस् तथा बाह्वोस् त्रीणि कोष्ठे नवोरसि ॥"], "मर्म एक सौ सात हैं; उनमें ग्यारह-ग्यारह प्रत्येक सक्थि और बाहु में बताए; कोष्ठ में तीन और उरः में नौ।")}

{table(["क्षेत्र", "संख्या", "मर्म"], [
    ("एक सक्थि (×2 = 22)", "११", "क्षिप्र, तलहृदय, कूर्च, कूर्चशिर, गुल्फ, इन्द्रबस्ति, जानु, आणि, उर्वी, लोहिताक्ष, विटप"),
    ("एक बाहु (×2 = 22)", "११", "क्षिप्र, तलहृदय, कूर्च, कूर्चशिर, मणिबन्ध, इन्द्रबस्ति, कूर्पर, आणि, उर्वी, लोहिताक्ष, कक्षधर"),
    ("उदर-उरः", "१२", "गुद, बस्ति, नाभि, हृदय, स्तनमूल २, स्तनरोहित २, अपलाप २, अपस्तम्भ २"),
    ("पृष्ठ", "१४", "कटीकतरुण २, कुकुन्दर २, नितम्ब २, पार्श्वसन्धि २, बृहती २, अंसफलक २, अंस २"),
    ("ऊर्ध्वजत्रु", "३७", "धमनी ४ (नीला २, मन्या २), मातृका ८, कृकाटिका २, विधुर २, फण २, अपाङ्ग २, आवर्त २, उत्क्षेप २, शङ्ख २, स्थपनी १, सीमन्त ५, शृङ्गाटक ४, अधिपति १"),
    ("कुल", "१०७", "44 शाखा + 12 + 14 + 37"),
])}

### 4.3 Classification by रचना (structure)

{shloka("su6", "७", ["तत्र तलहृदयेन्द्रबस्तिगुदस्तनरोहितानि मांसमर्माणि", "कटीकतरुण नितम्बांसफलकशङ्खास्त्वस्थिमर्माण", "जानु कूर्परसीमन्ताधिपतिगुल्फमणिबन्धकुकुन्दरावर्तकृकाटिकाश्चेति सन्धिमर्माणि"], "उनमें तलहृदय, इन्द्रबस्ति, गुद और स्तनरोहित मांस मर्म हैं; … कटीकतरुण, नितम्ब, अंसफलक और शङ्ख अस्थि मर्म हैं; जानु, कूर्पर, सीमन्त, अधिपति, गुल्फ, मणिबन्ध, कुकुन्दर, आवर्त और कृकाटिका सन्धि मर्म हैं।", part=True)}

{table(["रचना", "सुश्रुत (शा. ६/४, ७)", "मर्म (सुश्रुत)", "वाग्भट (शा. ४/४०–४४)"], [
    ("मांस", "११", "तलहृदय ४, इन्द्रबस्ति ४, गुद १, स्तनरोहित २", "१० (गुद नहीं)"),
    ("सिरा", "४१", "नीला-मन्या ४, मातृका ८, शृङ्गाटक ४, अपाङ्ग २, स्थपनी १, फण २, स्तनमूल २, अपलाप २, अपस्तम्भ २, हृदय १, नाभि १, पार्श्वसन्धि २, बृहती २, लोहिताक्ष ४, उर्वी ४", "३७"),
    ("स्नायु", "२७", "आणि ४, विटप २, कक्षधर २, कूर्च ४, कूर्चशिर ४, बस्ति १, क्षिप्र ४, अंस २, विधुर २, उत्क्षेप २", "२३"),
    ("अस्थि", "८", "कटीकतरुण २, नितम्ब २, अंसफलक २, शङ्ख २", "८"),
    ("सन्धि", "२०", "जानु २, कूर्पर २, सीमन्त ५, अधिपति १, गुल्फ २, मणिबन्ध २, कुकुन्दर २, आवर्त २, कृकाटिका २", "२०"),
    ("धमनी", "—", "—", "९ (गुद, अपस्तम्भ २, विधुर २, शृङ्गाटक ४)"),
])}

{shloka("ah4", "४०–४२", ["मांस-जानि दशेन्द्राख्य-तल-हृत्-स्तन-रोहिताः ।", "शङ्खौ कटीक-तरुणे नितम्बाव् अंसयोः फले ॥", "अस्थ्न्य् अष्टौ स्नाव-मर्माणि त्रयो-विंशतिर् आणयः ।", "कूर्च-कूर्च-शिरो-ऽपाङ्ग-क्षिप्रोत्क्षेपांस-वस्तयः ॥", "गुदापस्तम्भ-विधुर-शृङ्गाटानि नवादिशेत् ।", "मर्माणि धमनी-स्थानि सप्त-त्रिंशत् सिराश्रयाः ॥"], "इन्द्रबस्ति, तलहृदय और स्तनरोहित — ये दस मांसज [मर्म] हैं। दो शङ्ख, कटीकतरुण, नितम्ब और अंसफलक — ये आठ अस्थि [मर्म] हैं। आणि, कूर्च, कूर्चशिर, अपाङ्ग, क्षिप्र, उत्क्षेप, अंस और बस्ति — तेईस स्नायु मर्म हैं। गुद, अपस्तम्भ, विधुर और शृङ्गाटक — इन नौ को धमनी में स्थित मर्म कहे; सैंतीस सिरा-आश्रित हैं।", part=True)}

### 4.4 Classification by परिणाम (effect of injury)

{shloka("su6", "८", ["तान्येतानि पञ्चविकल्पानि भवन्ति तद्यथासद्यःप्राणहराणि कालान्तरप्राणहराणि विशल्यघ्नानि वैकल्यकराणि रुजाकराणि चेति", "तत्र सद्यःप्राणहराण्येकोनविंशतिः कालान्तरप्राणहराणि त्रयस्त्रिंशत् त्रीणि विशल्यघ्नानि चतुश्चत्वारिंशद्वैकल्यकराणि अष्टौ रुजाकराणीति"], "वे ही [मर्म परिणाम से] पाँच प्रकार के हैं — सद्यःप्राणहर, कालान्तरप्राणहर, विशल्यघ्न, वैकल्यकर और रुजाकर। उनमें सद्यःप्राणहर उन्नीस, कालान्तरप्राणहर तैंतीस, विशल्यघ्न तीन, वैकल्यकर चौवालीस और रुजाकर आठ हैं।")}

{shloka("su6", "९–१४", ["शृङ्गाटकान्यधिपतिः शङ्खौ कण्ठसिरा गुदम्।", "हृदयं बस्तिनाभी च घ्नन्ति सद्योहतानि तु॥", "वक्षोमर्माणि सीमन्ततलक्षिप्रेन्द्रबस्तयः।", "कटीकतरुणे सन्धी पार्श्वजौ बृहती च या॥", "नितम्बाविति चैतानि कालान्तरहराणि तु।", "उत्क्षेपौ स्थपनी चैव विशल्यघ्नानि निर्दिशेत्॥", "लोहिताक्षाणि जानूर्वीकूर्चविटपकूर्पराः।", "कुकुन्दरे कक्षधरे विधुरे सकृकाटिके॥", "अंसांसफलकापाङ्गा नीले मन्ये फणौ तथा।", "वैकल्यकरणान्याहुरावर्तौ द्वौ तथैव च॥", "गुल्फौ द्वौ मणिबन्धौ द्वौ द्वे द्वे कूर्चशिरांसि च।", "रुजाकराणि जानीयादष्टावेतानि बुद्धिमान्।", "क्षिप्राणि विद्धमात्राणि घ्नन्ति कालान्तरेण च॥"], "शृङ्गाटक, अधिपति, दो शङ्ख, कण्ठसिरा (मातृका), गुद, हृदय, बस्ति और नाभि — आहत होने पर ये तुरन्त मारते हैं। वक्ष के मर्म, सीमन्त, तलहृदय, क्षिप्र, इन्द्रबस्ति, कटीकतरुण, पार्श्व की दो सन्धियाँ, बृहती और नितम्ब — ये कालान्तर में प्राण हरते हैं। दो उत्क्षेप और स्थपनी को विशल्यघ्न कहे। लोहिताक्ष, जानु, उर्वी, कूर्च, विटप, कूर्पर, कुकुन्दर, कक्षधर, विधुर, कृकाटिका, अंस, अंसफलक, अपाङ्ग, नीला, मन्या, फण और दो आवर्त — इन्हें वैकल्यकर कहते हैं। दो गुल्फ, दो मणिबन्ध और दो-दो कूर्चशिर — बुद्धिमान् इन आठ को रुजाकर जाने। क्षिप्र मर्म विद्ध होते ही [कभी] या कालान्तर में मारते हैं।")}

{table(["परिणाम", "सं.", "मर्म", "भूत / गुण (शा. ६/१६)", "Time (शा. ६/२३)"], [
    ("सद्यःप्राणहर", "१९", "शृङ्गाटक ४, अधिपति १, शङ्ख २, मातृका ८, गुद, हृदय, बस्ति, नाभि", "आग्नेय", "७ दिन के भीतर"),
    ("कालान्तरप्राणहर", "३३", "वक्षोमर्म ८ (स्तनमूल, स्तनरोहित, अपलाप, अपस्तम्भ), सीमन्त ५, तलहृदय ४, क्षिप्र ४, इन्द्रबस्ति ४, कटीकतरुण २, पार्श्वसन्धि २, बृहती २, नितम्ब २", "सौम्य-आग्नेय", "पक्ष या मास में"),
    ("विशल्यघ्न", "३", "उत्क्षेप २, स्थपनी १", "वायव्य", "शल्य निकालते ही"),
    ("वैकल्यकर", "४४", "लोहिताक्ष ४, जानु २, उर्वी ४, कूर्च ४, विटप २, कूर्पर २, कुकुन्दर २, कक्षधर २, विधुर २, कृकाटिका २, अंस २, अंसफलक २, अपाङ्ग २, नीला २, मन्या २, फण २, आवर्त २ (+ आणि ४ †)", "सौम्य", "—"),
    ("रुजाकर", "८", "गुल्फ २, मणिबन्ध २, कूर्चशिर ४", "अग्नि-वायु", "—"),
])}

{shloka("su6", "१६", ["तत्र सद्यःप्राणहराण्याग्नेयानि अग्निगुणेष्वाशु क्षीणेषु क्षपयन्ति", "विशल्यप्राणहराणि वायव्यानि शल्यमुखावरुद्धो यावदन्तर्वायुस्तिष्ठति तावज्जवीति उद्धृतमात्रे तु शल्ये मर्मस्थानाश्रितो वायुर्निष्क्रामति तस्मात् सशल्यो जीवत्युद्धृतशल्यो म्रियते", "वैकल्यकराणि सौम्यानि सोमो हि स्थिरत्वाच्छत्याच्च प्राणावलम्बनं करोति"], "सद्यःप्राणहर [मर्म] आग्नेय हैं — अग्नि के गुण शीघ्र क्षीण होने से तुरन्त नष्ट करते हैं। … विशल्यप्राणहर वायव्य हैं — जब तक शल्य के मुख से रुका हुआ वायु भीतर रहता है तब तक [व्यक्ति] जीता है; शल्य निकालते ही मर्मस्थान में आश्रित वायु निकल जाता है, इसलिए शल्य सहित जीता है और शल्य निकालने पर मरता है। … वैकल्यकर सौम्य हैं, क्योंकि सोम अपनी स्थिरता और शीतलता से प्राण का अवलम्बन करता है। [Wikisource witness prints तावज्जवीति (= तावज्जीवति) and स्थिरत्वाच्छत्याच्च (= °च्छैत्याच्च); अनुवाद मानक पाठ के अनुसार।]", part=True)}

{shloka("su6", "२३", ["तत्र सद्यःप्राणहराणि सप्तरात्राभ्यन्तरान्मारयन्ति कालान्तरप्राणहराणि पक्षान्मासाद्वा", "तेष्वपि तु क्षिप्राणि कदाचिदाशु मारयन्ति विशल्यप्राणहराणि वैकल्यकराणि च कदाचिदत्यभिहतानि मारयन्ति"], "उनमें सद्यःप्राणहर सात रात के भीतर मारते हैं, कालान्तरप्राणहर पक्ष या मास में। उनमें भी क्षिप्र कभी-कभी शीघ्र मार देते हैं; विशल्यप्राणहर और वैकल्यकर भी अत्यधिक आहत होने पर कभी-कभी मार देते हैं।")}

{shloka("su6", "२२", ["तत्र सद्यःप्राणहरमन्ते विद्धं कालान्तरेण मारयति कालान्तरप्राणहरमन्ते विद्धं वैकल्यमापादयति"], "सद्यःप्राणहर [मर्म] किनारे पर विद्ध होने पर कालान्तर में मारता है; कालान्तरप्राणहर किनारे पर विद्ध होने पर वैकल्य उत्पन्न करता है।", part=True)}

### 4.5 Classification by प्रमाण (size)

{shloka("su6", "२८–२९", ["उर्व्यः शिरांसि विटपे च सकक्षपार्श्वे एकैकमङ्गुलमितं स्तनपूर्वमूलम्", "विद्ध्य्ङ्गुलद्वयमितं मणिबन्धगुल्फं त्रीण्येव जानुसपरं सह कूर्पराभ्याम्", "हृद्बस्तिकूर्चगुदनाभि वदन्ति मूर्ध्नि चत्वारि पञ्च च गले दश यानि च द्वे", "तानि स्वपाणितलकुञ्चितसंमितानि शेषाण्यवेहि परिविस्तरतोऽङ्गुलार्धम्"], "उर्वी, [कूर्च-]शिर, विटप, कक्षधर, पार्श्वसन्धि और स्तनमूल — एक-एक अङ्गुल प्रमाण के हैं। मणिबन्ध और गुल्फ को दो अङ्गुल जानो; जानु और कूर्पर तीन [अङ्गुल]। हृदय, बस्ति, कूर्च, गुद, नाभि, सिर के चार (शृङ्गाटक) और पाँच (सीमन्त), तथा गले के दस और दो — इन्हें अपनी हथेली को मोड़ने (कुञ्चित पाणितल) के बराबर कहते हैं; शेष को फैलाव में आधा अङ्गुल जानो।")}

{table(["प्रमाण", "सं.", "मर्म"], [
    ("स्वपाणितल (own cupped palm)", "२९", "हृदय, बस्ति, कूर्च ४, गुद, नाभि, शृङ्गाटक ४, सीमन्त ५, गले १२ (मातृका ८ + नीला २ + मन्या २) †"),
    ("१ अङ्गुल", "१६", "उर्वी ४, कूर्चशिर ४, विटप २, कक्षधर २, पार्श्वसन्धि २, स्तनमूल २ †"),
    ("२ अङ्गुल", "४", "मणिबन्ध २, गुल्फ २"),
    ("३ अङ्गुल", "४", "जानु २, कूर्पर २"),
    ("½ अङ्गुल", "५४", "शेष सब"),
])}

{box("mem", "**रचना:** मां-११, सि-४१, स्ना-२७, अ-८, स-२० · **परिणाम:** १९ · ३३ · ३ · ४४ · ८ · **क्षेत्र:** ११×४ + १२ + १४ + ३७ · **प्रमाण:** पाणितल २९ · १ अङ्गुल १६ · २ अङ्गुल ४ · ३ अङ्गुल ४ · ½ अङ्गुल ५४. Every group adds to **१०७**.")}

### 4.6 Importance

{shloka("su6", "३०", ["एतत्प्रमाणमभिवीक्ष्य वदन्ति तज्ज्ञाः शस्त्रेण कर्मकरणं परिहृत्य कार्यम्", "पार्श्वाभिघातितमपीह निहन्ति मर्म तस्माद्धि मर्मसदनं परिवर्जनीयम्"], "इस प्रमाण को देखकर, जानकार कहते हैं कि [मर्म को] बचाकर ही शस्त्र-कर्म करना चाहिए; क्योंकि बगल में लगी चोट भी मर्म को नष्ट कर देती है, इसलिए मर्म-स्थान को [शस्त्रकर्म में] सर्वथा बचाना चाहिए।")}

{shloka("su6", "३३", ["मर्माणि शल्यविषयार्धमुदाहरन्ति यस्माच्च मर्मसु हता न भवन्ति सद्यः"], "मर्मों को शल्य-विषय का आधा कहते हैं, क्योंकि मर्मों पर आहत [व्यक्ति] तुरन्त नहीं बचते।", part=True)}

{shloka("su6", "३५", ["सोममारुततेजांसि रजःसत्त्वतमांसि च।", "मर्मसु प्रायशः पुंसां भूतात्मा चावतिष्ठते॥"], "मनुष्यों के मर्मों में प्रायः सोम, मारुत, तेज, रज, सत्त्व, तम और भूतात्मा स्थित रहते हैं।")}

### 4.7 The complete table of १०७ मर्म

† = doubtful / interpretive point (see the review list): आणि is not named in the वैकल्यकर verse but is counted there to reach ४४; the प्रमाण of स्तनमूल and of the गले १२ depends on how 'स्तनपूर्वमूलम्' and 'गले दश यानि च द्वे' are read. Four-limb मर्म are shown with count ४ (2 in the legs + 2 in the arms).

{MARMA_TABLE}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **१०७** = शाखा ४४ (11 × 4) + उदर-उरः १२ + पृष्ठ १४ + ऊर्ध्वजत्रु ३७
> रचना: 🥩 मांस ११ · 🩸 सिरा ४१ · 🧵 स्नायु २७ · 🦴 अस्थि ८ · ⚙ सन्धि २० (वाग्भट: +धमनी ९)
> परिणाम: ☠ सद्यः १९ (आग्नेय) · ⏳ कालान्तर ३३ (सौम्याग्नेय) · 🗡 विशल्यघ्न ३ (वायव्य) · ♿ वैकल्यकर ४४ (सौम्य) · ⚡ रुजाकर ८ (अग्नि-वायु)
> सद्यःप्राणहर head-to-pelvis: अधिपति · शृङ्गाटक · शङ्ख · मातृका · हृदय · नाभि · बस्ति · गुद""",
    clinical="""
**Probable modern correlation of key मर्म (editorial; for orientation, not one-to-one):**
- **हृदय** — heart and great vessels (penetrating chest trauma, cardiac tamponade → rapid death).
- **शृङ्गाटक** — cavernous sinus / circle of Willis region where vessels supplying eye, ear, nose and tongue meet; **अधिपति** — vertex, superior sagittal sinus / brainstem region; **शङ्ख** — pterion, middle meningeal artery (extradural haematoma — classic 'talk-and-die' injury).
- **मातृका, नीला, मन्या** — carotid and jugular vessels in the neck (bleeding, carotid injury; नीला-मन्या injury → aphonia, loss of taste fits recurrent laryngeal / glossopharyngeal nerve injury).
- **लोहिताक्ष, उर्वी** — femoral (and brachial/axillary) vessels: haemorrhage → shock, limb wasting; **विटप** — inguinal canal, spermatic cord (infertility); **कक्षधर** — brachial plexus (paralysis of the arm).
- **इन्द्रबस्ति** — posterior tibial / radial-ulnar vessels; **क्षिप्र** — first web space (tetanus after punctured wounds → आक्षेपक).
- **कुकुन्दर** — sacro-iliac / sciatic region (loss of sensation and movement of the lower body); **कटीकतरुण, नितम्ब** — iliac crest / gluteal vessels.
- **बस्ति** — urinary bladder (intraperitoneal rupture is lethal if untreated; सुश्रुत's one-side injury → urinary fistula); **गुद** — anorectum; **नाभि** — abdominal aorta/IVC behind the umbilicus.
- **अपस्तम्भ, स्तनमूल, स्तनरोहित, अपलाप** — chest: haemothorax, pneumothorax, empyema ('कोष्ठ filled with blood/air/कफ, death by कास-श्वास').
- **विधुर** — mastoid / facial nerve and inner ear (deafness); **फण** — olfactory region; **अपाङ्ग, आवर्त** — orbit (blindness).
**Applications:** surgical incisions avoid मर्म (सु. शा. ६/३०) — the basis of 'danger zones' in surgery; trauma triage; मर्म चिकित्सा/मर्म थेरपी (gentle stimulation for pain and rehabilitation) and कलरिपयट्टु traditions use the same points; Advanced Trauma Life Support (airway, breathing, circulation, head) targets the same vital areas as सद्यःप्राणहर मर्म.""",
    exam=dict(
        weight="Unit weight 15 marks — the largest in Paper II. Expect one long answer (definition + classifications + सद्यःप्राणहर मर्म with location and modern correlation) plus short notes on any group and several MCQs on the numbers.",
        long=["Define मर्म. Classify the १०७ मर्म according to रचना, स्थान, परिणाम and प्रमाण with examples.", "Describe the सद्यःप्राणहर मर्म with their location, विद्ध लक्षण and modern correlation.", "Write on the पाञ्चभौतिक basis of मर्म परिणाम and the importance of मर्म in शल्य कर्म."],
        short=["विशल्यघ्न मर्म", "हृदय मर्म", "शृङ्गाटक मर्म", "शङ्ख मर्म", "रुजाकर मर्म", "मर्म का प्रमाण भेद", "वाग्भट का धमनी मर्म"],
        viva=["How many मर्म are there in one lower limb? Name them.", "Which मर्म are विशल्यघ्न and why?", "Which मर्म is both सन्धि मर्म and सद्यःप्राणहर?", "Time to death in सद्यःप्राणहर?", "Size of हृदय मर्म?", "What happens on injury to विटप?"],
    ),
    mistakes=[
        "Counting the four-limb मर्म once. क्षिप्र, तलहृदय, कूर्च, कूर्चशिर, इन्द्रबस्ति, आणि, उर्वी, लोहिताक्ष occur in **all four limbs** (count ४ each).",
        "Writing शङ्ख as a सन्धि मर्म. शङ्ख is an **अस्थि** मर्म (सद्यःप्राणहर); अधिपति and सीमन्त are the सन्धि मर्म of the head.",
        "Listing हृदय as मांस मर्म. सुश्रुत counts हृदय among **सिरा** मर्म.",
        "Confusing विशल्यघ्न (3: उत्क्षेप २, स्थपनी) with वैकल्यकर. The patient lives while the शल्य stays; removal kills.",
        "Forgetting that वाग्भट's रचना groups differ (धमनी ९, मांस १०, स्नायु २३, सिरा ३७) — write the author with the numbers.",
    ],
    q=[
        ("सुश्रुत के अनुसार मर्मों की संख्या", ["१०७", "१०८", "१०५", "१०९"], 0, "सप्तोत्तरं मर्मशतम् — सु. शा. ६/३"),
        ("कालान्तरप्राणहर मर्मों का भौतिक स्वरूप", ["सौम्य-आग्नेय", "आग्नेय", "वायव्य", "सौम्य"], 0, "सु. शा. ६/१६"),
        ("जानु और कूर्पर मर्म का प्रमाण", ["३ अङ्गुल", "२ अङ्गुल", "१ अङ्गुल", "स्वपाणितल"], 0, "त्रीण्येव जानुसपरं सह कूर्पराभ्याम् — सु. शा. ६/२८"),
        ("ऊर्ध्वजत्रु मर्मों की संख्या", ["३७", "१४", "१२", "४४"], 0, "ग्रीवां प्रत्यूर्ध्वं सप्तत्रिंशत् — सु. शा. ६/५"),
        ("विटप मर्म विद्ध होने पर", ["षाण्ढ्य, अल्पशुक्रता", "बाधिर्य", "चलमूर्धता", "कुणि"], 0, "सु. शा. ६/२४"),
    ],
))
