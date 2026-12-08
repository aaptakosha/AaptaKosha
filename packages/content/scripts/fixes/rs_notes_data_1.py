"""AyUG-RS Paper I notes 01-04 (शरीरोपक्रमणीय, परिभाषा, गर्भ, अस्थि). AaptaKosha editorial, AI-drafted."""
from rs_notes_lib import shloka, box

NOTES = []

# ------------------------------------------------------------ 01 shariropakramaniya
NOTES.append(dict(
    n=1, slug="shariropakramaniya",
    title="शरीरोपक्रमणीय शारीर — शरीर, शारीर, षडङ्ग, अङ्ग-प्रत्यङ्ग, शरीर-ज्ञान प्रयोजन (introduction to the body)",
    unit="Paper I · Unit 1 — Shariropkramaniya Shaarira",
    glance="""
शरीर (the body) is defined by चरक as the seat of consciousness made of the products of the five महाभूत (great elements), which carries life while its धातु (tissues) stay in balance.
शारीर (the science of the body) has two parts: रचना शारीर (structure, anatomy) and क्रिया शारीर (function, physiology).
Both सुश्रुत and चरक divide the body into षडङ्ग (six major parts): four limbs, the trunk and the head-with-neck; the smaller parts are प्रत्यङ्ग (sub-parts).
सुश्रुत insists that a surgeon must see the body for himself on a properly prepared dead body (शव) and also learn it from the शास्त्र (texts) — the first recorded dissection method in the world.
Modern anatomy adds the anatomical position, planes and terms of position, and divides the subject into gross, microscopic, developmental, surface, radiological and clinical anatomy.""",
    objectives=[
        "Define शरीर and शारीर with the चरक definition and its four parts.",
        "Describe षडङ्ग शरीर as given by सुश्रुत and चरक, and list the main प्रत्यङ्ग.",
        "Explain the purpose (प्रयोजन) of शरीर-ज्ञान with the relevant shlokas.",
        "Describe सुश्रुत's method of preparing and examining a dead body (शवच्छेदन / शव-संशोधन).",
        "List the branches of modern anatomy and the anatomical position, planes and terms of position.",
        "Relate the classical method to modern dissection, embalming and the Anatomy Act / body donation.",
    ],
    terms=[
        ("शरीर", "the body — from शीर्यते (that which decays)", "definition, च. शा. ६"),
        ("शारीर", "the study of the body", "name of the स्थान and of the subject"),
        ("रचना शारीर", "structural study — anatomy", "subject name"),
        ("क्रिया शारीर", "functional study — physiology", "sister subject"),
        ("षडङ्ग", "the six major parts of the body", "सु. शा. ५/३, च. शा. ७/५"),
        ("अङ्ग / प्रत्यङ्ग", "major part / sub-part", "सु. शा. ५/४"),
        ("शाखा", "limb (literally 'branch')", "षडङ्ग"),
        ("मध्य / अन्तराधि", "trunk", "सुश्रुत / चरक"),
        ("शव", "dead body, cadaver", "सु. शा. ५/४७–४९"),
        ("कोथन / अवघर्षण", "letting the body soften (decompose) in water / gentle scraping", "सुश्रुत's method"),
        ("चेतनाधिष्ठान", "seat of consciousness", "च. शा. ६/४"),
        ("समयोगवाहि", "that which carries (life) while its constituents are in balance", "च. शा. ६/४"),
    ],
    core=f"""
### 4.1 शरीर — definition and derivation
The word शरीर is derived from the root शॄ (to wither): *शीर्यते तत् शरीरम्* — that which decays every moment. (Derivation as given in standard texts; AaptaKosha editorial.) देह (from दिह्, to grow / to build up) and काय (from चि, to collect) are common synonyms.

{shloka("ca6", "४", ["तत्र शरीरं नाम चेतनाधिष्ठानभूतं पञ्चमहाभूतविकारसमुदायात्मकं समयोगवाहि।"], "शरीर वह है जो चेतना (आत्मा) का अधिष्ठान (आश्रय) है, पञ्चमहाभूतों के विकारों का समुदाय-रूप है, और [धातुओं के] सम-योग में रहते हुए [जीवन को] वहन करता है।")}

{box("key", '''चरक's definition has four parts — learn them as four marks:
1. चेतनाधिष्ठानभूत — the seat where consciousness (आत्मा with मन) is expressed.
2. पञ्चमहाभूतविकारसमुदायात्मक — built from the products of पृथ्वी, जल, तेज, वायु, आकाश.
3. समयोगवाहि — it works normally only while the धातु are in balance.
4. The very next line says: when the धातु become unequal (वैषम्य), the body meets disease or death.''')}

सुश्रुत gives the developmental definition: the embryo, built up by the five elements, is called शरीर once it has hands, feet, tongue, nose, ears, buttocks and the other parts.

{shloka("su5", "३", ["एवं विवर्धितः स यदा हस्तपादजिह्वघ्राणकर्णनितम्बादिभिरङ्गैरुपेतस्तदा शरीर इति संज्ञां लभते", "तच्च षडङ्गं शाखाश्चतस्रो मध्यं पञ्चमं षष्ठं शिर इति"], "इस प्रकार बढ़ा हुआ वह [गर्भ] जब हाथ, पैर, जिह्वा, नाक, कान, नितम्ब आदि अङ्गों से युक्त हो जाता है तब 'शरीर' संज्ञा पाता है। वह छः अङ्गों वाला है — चार शाखाएँ (हाथ-पैर), पाँचवाँ मध्य (धड़) और छठा शिर।", part=True)}

### 4.2 शारीर and its two divisions
- **रचना शारीर** — the structure: number, shape, position and relations of the parts (अस्थि, सन्धि, पेशी, सिरा, मर्म …). सुश्रुत's शारीरस्थान is the main classical source.
- **क्रिया शारीर** — the function: दोष, धातु, मल, अग्नि, ओज, प्रकृति.
- Both together are needed: चरक names a chapter शरीरविचय (analysis of the body) and says the analysis exists for the body's benefit.

{shloka("ca6", "३", ["शरीरविचयः शरीरोपकारार्थमिष्यते।", "ज्ञात्वा हि शरीरतत्त्वं शरीरोपकारकरेषु भावेषु ज्ञानमुत्पद्यते।", "तस्माच्छरीरविचयं प्रशंसन्ति कुशलाः॥"], "शरीर का विश्लेषण (विचय) शरीर के उपकार (हित) के लिए किया जाता है। शरीर के तत्त्व को जानकर ही शरीर का हित करने वाले भावों (आहार, औषध आदि) का ज्ञान उत्पन्न होता है। इसलिए कुशल जन शरीर-विचय की प्रशंसा करते हैं।")}

### 4.3 षडङ्ग शरीर (six major parts)
{shloka("ca7", "५", ["तत्रायं शरीरस्याङ्गविभागः; तद्यथा- द्वौ बाहू, द्वे सक्थिनी, शिरोग्रीवम्, अन्तराधिः, इति षडङ्गमङ्गम्॥"], "शरीर का अङ्ग-विभाग यह है — दो बाहु, दो सक्थि (टाँगें), शिर-ग्रीवा (सिर सहित गर्दन) और अन्तराधि (धड़) — यह छः अङ्गों वाला शरीर है।")}

| # | सुश्रुत (सु. शा. ५/३) | चरक (च. शा. ७/५) | Modern region |
|---|---|---|---|
| 1–2 | ऊर्ध्व शाखा × 2 | बाहु × 2 | upper limbs |
| 3–4 | अधः शाखा × 2 | सक्थि × 2 | lower limbs |
| 5 | मध्य | अन्तराधि | trunk — thorax, abdomen, pelvis, back |
| 6 | शिर | शिरोग्रीव | head and neck |

### 4.4 प्रत्यङ्ग (sub-parts)
{shloka("su5", "४", ["अतः परं प्रत्यङ्गानि वक्ष्यन्ते मस्तकोदरपृष्ठनाभिललाटनासाचिबुकबस्तिग्रीवा इत्येता एकैकाः"], "अब प्रत्यङ्ग कहे जाते हैं — मस्तक, उदर, पृष्ठ, नाभि, ललाट, नासा, चिबुक, बस्ति और ग्रीवा — ये एक-एक हैं।", part=True)}

The same verse continues: ears, eyes, eyebrows, temples (शङ्ख), shoulders, cheeks, axillae, breasts, groins (वङ्क्षण), testes, flanks, buttocks, knees, elbows, arms and thighs are paired; the fingers and toes are twenty; the स्रोतस् are described later. चरक (च. शा. ७/११) counts **56 प्रत्यङ्ग** separately (calves, thighs, buttocks, lips, cheeks, eyelids …).

### 4.5 Purpose of knowing the body (शरीर-ज्ञान प्रयोजन)
{shloka("ca7", "१९", ["शरीरसङ्ख्यां यो वेद सर्वावयवशो भिषक्।", "तदज्ञाननिमित्तेन स मोहेन न युज्यते॥"], "जो वैद्य शरीर की सङ्ख्या (गणना) को सब अवयवों सहित जानता है, वह उसके अज्ञान से होने वाले मोह (भ्रम) से युक्त नहीं होता।")}

{shloka("su5", "४७–४८", ["तस्मान्निःसंशयं ज्ञानं हर्त्रा शल्यस्य वाञ्छता", "शोधयित्वा मृतं सम्यग्द्रष्टव्योऽङ्गविनिश्चयः", "प्रत्यक्षतो हि यद्दृष्टं शास्त्रदृष्टं च यद्भवेत्", "समासतस्तदुभयं भूयो ज्ञानविवर्द्धनम्"], "इसलिए जो शल्य (बाहरी वस्तु) निकालने वाला निःसंशय ज्ञान चाहता है, उसे मृत शरीर को भली-भाँति शुद्ध (तैयार) करके अङ्गों का निश्चय स्वयं देखना चाहिए। जो प्रत्यक्ष देखा गया और जो शास्त्र में देखा (पढ़ा) गया — ये दोनों मिलकर ज्ञान को बहुत बढ़ाते हैं।")}

{shloka("su5", "५१", ["शरीरे चैव शास्त्रे च दृष्टार्थः स्याद्विशारदः", "दृष्टश्रुताभ्यां संदेहमवापोह्याचरेत् क्रियाः"], "शरीर में और शास्त्र में — दोनों में विषय को देख चुका व्यक्ति ही विशारद (निपुण) होता है; देखे और सुने (पढ़े) ज्ञान से सन्देह दूर करके ही [चिकित्सा] कर्म करे।")}

### 4.6 सुश्रुत's method of preparing a dead body (शव-संशोधन)
{shloka("su5", "४९", ["तस्मात् समस्तगात्रमविषोपहतमदीर्घव्याधिपीडितमवर्षशतिकं निःसृष्टान्त्रपुरीषं पुरुषमावहन्त्यामापगायां निबद्धं पञ्जरस्थं मुञ्जवल्कलकुशशणादीनामन्यतमेनावेष्टिताङ्गमप्रकाशे देशे कोथयेत्", "सम्यक्प्रकुथितं चोद्धृत्य ततो देहं सप्तरात्रादुशीरबालवेणुबल्वजकूर्चानामन्यतमेन शनैः शनैरवघर्षयंस्त्वगादीन् सर्वानेव बाह्याभ्यन्तरानङ्गप्रत्यङ्गविशेषान् यथोक्तान् लक्षयेच्चक्षुषा"], "इसलिए सब अङ्गों वाला, विष से न मरा, लम्बे रोग से पीड़ित न रहा, सौ वर्ष से कम आयु का, आँतों का मल निकाला हुआ पुरुष-शरीर लेकर, उसे मुञ्ज, वल्कल, कुश, सन आदि में से किसी से लपेटकर, पिंजरे में रखकर बहती नदी में बाँधकर, अन्धेरे (छाया वाले) स्थान में सड़ने (गलने) दे। सात रात के बाद भली-भाँति गले हुए शरीर को निकालकर उशीर, बाल, बाँस या बल्वज की कूँची से धीरे-धीरे रगड़ते हुए त्वचा आदि सभी बाहरी-भीतरी अङ्ग-प्रत्यङ्गों को, जैसा कहा गया है, आँख से देखे।", part=True)}

| Step | सुश्रुत's requirement | Why (editorial reading) |
|---|---|---|
| Selection | all parts intact, not poisoned, no long illness, under 100 years | normal anatomy, safe to handle |
| Preparation | intestines emptied of faeces | less putrefaction, cleaner viscera |
| Wrapping | मुञ्ज / वल्कल / कुश / शण, inside a cage (पञ्जर) | protects from fish and animals, keeps parts together |
| Site | flowing river (आवहन्ती आपगा), shaded place | continuous washing, slow even softening |
| Time | 7 nights | soft enough for layer-by-layer study |
| Examination | scrape gently with brushes of उशीर, bamboo etc. | layers (skin → deeper) separate without a knife |

This is a **maceration-and-scraping** method: no cutting instruments, so layers are revealed in their natural planes.""",
    infographic="""
```
                 शरीर (षडङ्ग)
   ┌──────────────┬──────────┬──────────────┐
 शाखा ×4         मध्य       शिर (+ग्रीवा)
 (2 बाहु, 2 सक्थि) (अन्तराधि)
   │                │            │
 प्रत्यङ्ग: अङ्गुलि, कूर्पर, जानु … उदर, पृष्ठ, नाभि, बस्ति …  ललाट, नासा, नेत्र, कर्ण …

 शारीर ──► रचना (structure)  +  क्रिया (function)
 Knowledge ──► प्रत्यक्ष (dissection)  +  शास्त्र (texts)  = विशारद
```""",
    clinical="""
**Anatomy** is the science of the structure of the body (Greek *ana-tome*, cutting up).
**Branches:** gross (regional / systemic) anatomy · microscopic anatomy (histology) · developmental anatomy (embryology) · surface anatomy · radiological / imaging anatomy · clinical (applied) anatomy · comparative anatomy · genetics and molecular anatomy.
**Milestones:** Herophilus (Alexandria) dissected human bodies; Galen's animal-based anatomy dominated for centuries; Andreas Vesalius, *De humani corporis fabrica* (1543), restored human dissection; William Harvey described the circulation (1628). सुश्रुत's description is much older than all except the Alexandrians (dating of the सुश्रुत संहिता layers is debated).
**Anatomical position:** body erect, eyes looking forward, arms by the side, palms facing forward, feet together with toes pointing forward.
**Planes:** median (mid-sagittal) · sagittal (paramedian) · coronal (frontal) · transverse (horizontal).
**Terms of position:** anterior/ventral – posterior/dorsal · superior/cranial – inferior/caudal · medial – lateral · proximal – distal · superficial – deep · palmar, plantar.
**Today's cadavers** come mainly through voluntary **body donation** under State Anatomy Acts and are **embalmed** (formalin-based fluid, with glycerine, phenol and alcohol) — the opposite of सुश्रुत's softening method, which prepared the body for scraping, not cutting.""",
    exam=dict(
        weight="Unit 1 carries about 6 marks: MCQs and short answers only (no long question in the NCISM blueprint). The चरक definition of शरीर and सुश्रुत's शव-संशोधन method are the favourite 5-mark answers.",
        long=["Define शरीर and शारीर. Describe षडङ्ग शरीर and the importance of शरीर-ज्ञान with references. (useful as a 10-mark answer in university papers that still ask it)"],
        short=["चरक's definition of शरीर", "षडङ्ग शरीर — सुश्रुत and चरक", "सुश्रुत's method of preparing a dead body", "Branches of anatomy", "Anatomical position and planes"],
        viva=["Who said 'शोधयित्वा मृतं सम्यग्द्रष्टव्योऽङ्गविनिश्चयः'?", "For how many nights is the body kept in water?", "Which brushes are used for scraping?", "Name the six अङ्ग.", "What does समयोगवाहि mean?", "Who wrote *De humani corporis fabrica*?"],
    ),
    mistakes=[
        "Writing that सुश्रुत dissected with a knife. The method is **कोथन (softening in flowing water) + अवघर्षण (scraping with brushes)** — no cutting is described.",
        "Forgetting the conditions on the body: **not poisoned, not long-diseased, under 100 years, intestines emptied**. Examiners ask them one by one.",
        "Mixing the two lists: चरक's षडङ्ग has **शिरोग्रीव** and **अन्तराधि**; सुश्रुत says **मध्य** and **शिर**.",
    ],
    q=[
        ("चरक के अनुसार शरीर की परिभाषा में नहीं है", ["सप्तधातुमय", "चेतनाधिष्ठानभूत", "पञ्चमहाभूतविकारसमुदायात्मक", "समयोगवाहि"], 0, "च. शा. ६/४ में तीन विशेषण हैं; 'सप्तधातुमय' उसमें नहीं।"),
        ("सुश्रुत के शव-संशोधन में शव को जल में कितनी रात रखा जाता है?", ["सात", "तीन", "पन्द्रह", "एक मास"], 0, "सप्तरात्रात् — सु. शा. ५/४९।"),
        ("षडङ्ग में 'अन्तराधि' का अर्थ", ["धड़ (trunk)", "शिर", "बाहु", "ग्रीवा"], 0, "च. शा. ७/५।"),
        ("सुश्रुत के अनुसार शव की आयु होनी चाहिए", ["सौ वर्ष से कम", "पचास वर्ष से कम", "बालक", "कोई भी"], 0, "अवर्षशतिकम् — सु. शा. ५/४९।"),
        ("Anatomical position में हथेलियाँ", ["आगे की ओर", "पीछे की ओर", "शरीर की ओर", "नीचे की ओर"], 0, "Palms face forward."),
    ],
))

# ------------------------------------------------------------ 02 paribhasha
NOTES.append(dict(
    n=2, slug="paribhasha-sharira",
    title="परिभाषा शारीर — कूर्च, कण्डरा, जाल, अस्थिसङ्घात, सीमन्त, सेवनी, रज्जु, लसीका (defined anatomical terms)",
    unit="Paper I · Unit 2 — Paribhasha Shaarira",
    glance="""
परिभाषा शारीर (defined terms of the body) covers the special structures that सुश्रुत counts in his summary of the body (सु. शा. ५/६): 16 कण्डरा, 16 जाल, 6 कूर्च, 4 रज्जु, 7 सेवनी, 14 अस्थिसङ्घात and 14 सीमन्त.
Each term is then defined with its sites in सु. शा. ५/११–१७; लसीका (lymph / serous fluid) comes from चरक's account of body water (च. शा. ७/१५).
These are mostly connective-tissue structures — tendons, networks, ligament bundles, long muscle bands, sutures and raphes, and bony complexes with their junction lines.
Modern correlations (tendon, plexus, retinaculum, suture, raphe, lymph) are useful but several are *disputed* among teachers — write "may be correlated with".
The unit also includes the modern terminology of the six regions (planes, positions, movements).""",
    objectives=[
        "Enumerate the परिभाषा structures with their numbers from सुश्रुत.",
        "Define कूर्च, कण्डरा, जाल, अस्थिसङ्घात, सीमन्त, सेवनी, रज्जु and लसीका with their sites.",
        "Correlate each with a modern anatomical structure, noting where correlations differ.",
        "Apply the clinical warning about सेवनी in surgery.",
        "Use modern terms of position and movement for the six regions (षडङ्ग).",
    ],
    terms=[
        ("कण्डरा", "large tendon-like cords", "सु. शा. ५/११"),
        ("जाल", "network (of मांस, सिरा, स्नायु, अस्थि)", "सु. शा. ५/१२"),
        ("कूर्च", "brush-like bundle", "सु. शा. ५/१३"),
        ("रज्जु", "rope — long muscle band", "सु. शा. ५/१४"),
        ("सेवनी", "seam, suture line", "सु. शा. ५/१५"),
        ("अस्थिसङ्घात", "cluster / complex of bones", "सु. शा. ५/१६"),
        ("सीमन्त", "boundary line (where a सङ्घात joins)", "सु. शा. ५/१७"),
        ("लसीका", "watery fluid under the skin / of a wound — lymph, serum", "च. शा. ७/१५"),
        ("गवाक्षित", "lattice-like, with windows", "जाल definition"),
        ("अग्रप्ररोह", "outgrowth at the tip", "nails as the end of कण्डरा"),
    ],
    core=f"""
### 4.1 The numbers (सुश्रुत's summary)
{shloka("su5", "६", ["षोडश कण्डराः षोडश जालानि षट् कूर्चाः चतस्रो रज्जवः सप्त सेवन्यः चतुर्दश सङ्घाताः चतुर्दशसीमन्ताः"], "सोलह कण्डराएँ, सोलह जाल, छः कूर्च, चार रज्जु, सात सेवनी, चौदह [अस्थि]-सङ्घात और चौदह सीमन्त [होते हैं]।", part=True)}

{box("mem", '''"16-16-6-4-7-14-14" → कण्डरा 16 · जाल 16 · कूर्च 6 · रज्जु 4 · सेवनी 7 · सङ्घात 14 · सीमन्त 14.''')}

### 4.2 कण्डरा (16)
{shloka("su5", "११", ["षोडश कण्डराः तासां चतस्रः पादयोः तावत्यो हस्तग्रीवापृष्ठेषु तत्र हस्तपादगतानां कण्डराणां नखा अग्रप्ररोहाः"], "कण्डराएँ सोलह हैं — उनमें चार पैरों में, उतनी ही (चार-चार) हाथों, ग्रीवा और पृष्ठ में। हाथ-पैर में जाने वाली कण्डराओं के अग्र भाग की उपज (अग्रप्ररोह) नख हैं।", part=True)}

The verse goes on: the कण्डरा of the neck and heart end below in the penis, those of the back and hips in the buttocks and thighs. शार्ङ्गधर gives their function:

{shloka("sg5", "४३", ["प्रसारणाकुञ्चनयोरङ्गानां कण्डरा मताः"], "अङ्गों के फैलाने (प्रसारण) और सिकोड़ने (आकुञ्चन) में कण्डराएँ [सहायक] मानी गई हैं।")}

### 4.3 जाल (16)
{shloka("su5", "१२", ["मांससिरास्नाय्वस्थिजालानि प्रत्येकं चत्वारि तानि मणिबन्धगुल्फसंश्रितानि परस्परनिबद्धानि परस्परगवाक्षितानि चेति यैर्गवाक्षितमिदं शरीरम्"], "मांस, सिरा, स्नायु और अस्थि के जाल — प्रत्येक चार-चार हैं; वे मणिबन्ध (कलाई) और गुल्फ (टखने) में आश्रित हैं, आपस में बँधे और आपस में जालीदार (खिड़कीनुमा) हैं; इन्हीं से यह शरीर जालीदार बना है।")}

### 4.4 कूर्च (6)
{shloka("su5", "१३", ["षट् कूर्चाः ते हस्तपादग्रीवामेढ्रेषु हस्तयोर्द्वौ पादयोर्द्वौ ग्रीवामेढ्रयोरेकैकः"], "कूर्च छः हैं — हाथ, पैर, ग्रीवा और मेढ्र में; दोनों हाथों में दो, दोनों पैरों में दो, ग्रीवा और मेढ्र में एक-एक।")}

### 4.5 रज्जु (4)
{shloka("su5", "१४", ["महत्यो मांसरज्जवश्चतस्रः पृष्ठवंशमुभयतः पेशीनिबन्धनार्थं द्वे बाह्ये आभ्यन्तरे च द्वे"], "चार बड़ी मांस-रज्जु हैं, पृष्ठवंश (रीढ़) के दोनों ओर, पेशियों को बाँधने के लिए — दो बाहरी और दो भीतरी।")}

### 4.6 सेवनी (7)
{shloka("su5", "१५", ["सप्त सेवन्यः शिरसि विभक्ताः पञ्च जिह्वाशेफसोरेकैका ताः परिहर्त्तव्याः शस्त्रेण"], "सेवनी सात हैं — शिर में पाँच विभक्त हैं, जिह्वा और शेफ (लिङ्ग) में एक-एक; शस्त्र-कर्म में इन्हें बचाना चाहिए।")}

### 4.7 अस्थिसङ्घात (14) and सीमन्त (14)
{shloka("su5", "१६", ["चतुर्दशास्थ्नां संघाताः तेषां त्रयो गुल्फजानुवङ्क्षणेषु एतेनेतरसक्थिबाहू च व्याख्यातौ त्रिकशिरसोरेकैकः"], "अस्थियों के सङ्घात चौदह हैं — उनमें तीन [एक टाँग के] गुल्फ, जानु और वङ्क्षण में; इसी से दूसरी टाँग और दोनों बाहुओं के [सङ्घात] भी समझ लें; त्रिक और शिर में एक-एक।")}

{shloka("su5", "१७", ["चतुर्दशैव सीमन्ताः ते चास्थिसङ्घातवद्गणनीयाः यतस्तैर्युक्ता अस्थिसंघाताः", "ये ह्युक्ताः संघातास्ते खल्वष्टादशैकेषाम्"], "सीमन्त भी चौदह ही हैं; उन्हें अस्थि-सङ्घातों की तरह गिनना चाहिए, क्योंकि अस्थि-सङ्घात उन्हीं से जुड़े हैं। कुछ आचार्यों के मत में ये सङ्घात अठारह हैं।")}

### 4.8 लसीका
{shloka("ca7", "१५", ["यत्तु त्वगन्तरे व्रणगतं लसीकाशब्दं लभते"], "[शरीर के दस अञ्जलि जल में] जो त्वचा के भीतर व्रण में स्थित होकर 'लसीका' नाम पाता है।", part=True)}

### 4.9 Correlation table (editorial; several are disputed)
| Term | No. | Sites (सुश्रुत) | Commonly correlated with |
|---|---|---|---|
| कण्डरा | 16 | 4 each: feet, hands, neck, back | large tendons — tendo calcaneus, long flexor/extensor tendons; some teachers include strong ligaments |
| जाल | 16 | 4 each of मांस, सिरा, स्नायु, अस्थि — at wrist and ankle | networks: dorsal venous / arterial arches, fascial and ligament networks around carpus and tarsus |
| कूर्च | 6 | hands 2, feet 2, neck 1, penis 1 | brush-like bundles — flexor/extensor retinacula and tendon groups at wrist and ankle; *disputed* for neck and penis |
| रज्जु | 4 | both sides of the spine, 2 outer + 2 inner | long paravertebral muscles — erector spinae (outer), deep / psoas group (inner) — *disputed* |
| सेवनी | 7 | 5 in head, 1 tongue, 1 penis | skull sutures (coronal, sagittal, lambdoid, squamous …), median raphe of tongue, raphe of penis / scrotum |
| अस्थिसङ्घात | 14 | ankle, knee, hip × 2; wrist, elbow, shoulder × 2; त्रिक; शिर | bony complexes at major joints, sacral region and skull |
| सीमन्त | 14 | lines joining the सङ्घात | joint lines / sutural boundaries |
| लसीका | — | under skin, in wounds | lymph and serous exudate |
""",
    infographic="""
```
 परिभाषा शारीर — numbers at a glance
 ┌────────┬────┬──────────────────────────────┐
 │ कण्डरा  │ 16 │ पाद 4 · हस्त 4 · ग्रीवा 4 · पृष्ठ 4 │
 │ जाल     │ 16 │ मांस 4 · सिरा 4 · स्नायु 4 · अस्थि 4 │
 │ कूर्च    │  6 │ हस्त 2 · पाद 2 · ग्रीवा 1 · मेढ्र 1  │
 │ रज्जु    │  4 │ पृष्ठवंश — 2 बाह्य + 2 आभ्यन्तर      │
 │ सेवनी   │  7 │ शिर 5 · जिह्वा 1 · शेफ 1            │
 │ सङ्घात  │ 14 │ शाखा 12 · त्रिक 1 · शिर 1           │
 │ सीमन्त  │ 14 │ सङ्घातों के जोड़                     │
 └────────┴────┴──────────────────────────────┘
```""",
    clinical="""
**Tendon:** dense regular connective tissue joining muscle to bone; poor blood supply, so it heals slowly. Rupture of the tendo calcaneus (Achilles) is the classic कण्डरा injury.
**Aponeurosis:** a flat sheet-like tendon (e.g., palmar aponeurosis, galea aponeurotica, external oblique aponeurosis).
**Retinaculum:** a thickened band of deep fascia that holds tendons in place at wrist and ankle — compression under the flexor retinaculum causes **carpal tunnel syndrome**.
**Raphe:** a seam-like line where two halves meet (median raphe of tongue, penile and scrotal raphe, pterygomandibular raphe). Surgical incisions are planned along or away from such lines — the same caution as "ताः परिहर्त्तव्याः शस्त्रेण".
**Sutures:** fibrous joints of the skull; fontanelles in the newborn (anterior closes ~18 months, posterior ~2–3 months). Premature fusion = craniosynostosis.
**Lymph:** tissue fluid inside lymph vessels; serous exudate oozes from wounds and blisters.
**Terms of movement (for the six regions):** flexion–extension, abduction–adduction, medial–lateral rotation, circumduction, pronation–supination, inversion–eversion, dorsiflexion–plantar flexion, protraction–retraction, elevation–depression.""",
    exam=dict(
        weight="Unit 2 carries about 4 marks: MCQs and short notes only. The numbers and sites of कूर्च, कण्डरा, जाल and सेवनी are the most frequently asked.",
        long=["(Not asked as a long question in the NCISM blueprint.)"],
        short=["कूर्च", "कण्डरा", "जाल", "सेवनी and its surgical importance", "अस्थिसङ्घात and सीमन्त", "लसीका"],
        viva=["How many कूर्च, and where?", "What is the अग्रप्ररोह of the कण्डरा of hands and feet?", "Why must सेवनी be avoided by the knife?", "Four types of जाल?", "How many सङ्घात according to 'some' (एकेषाम्)?", "What is a retinaculum?"],
    ),
    mistakes=[
        "Writing जाल as 4. There are **four kinds** (मांस, सिरा, स्नायु, अस्थि) and **four of each** — 16 in all, at the wrist and ankle.",
        "Saying सेवनी are seven in the skull. The skull has **five**; tongue and penis have one each.",
        "Presenting रज्जु = erector spinae or कूर्च = retinaculum as settled facts. These are teaching correlations; textbooks differ.",
    ],
    q=[
        ("सुश्रुत के अनुसार कूर्च की संख्या", ["६", "४", "७", "१६"], 0, "षट् कूर्चाः — सु. शा. ५/१३।"),
        ("हस्त-पाद की कण्डराओं का अग्रप्ररोह", ["नख", "केश", "दन्त", "अस्थि"], 0, "नखा अग्रप्ररोहाः — सु. शा. ५/११।"),
        ("जाल किन स्थानों में आश्रित हैं?", ["मणिबन्ध और गुल्फ", "जानु और कूर्पर", "ग्रीवा और पृष्ठ", "शिर और त्रिक"], 0, "सु. शा. ५/१२।"),
        ("शिर में सेवनी की संख्या", ["५", "७", "२", "१"], 0, "सप्त सेवन्यः शिरसि विभक्ताः पञ्च — सु. शा. ५/१५।"),
        ("'एकेषाम्' मत में अस्थिसङ्घात", ["१८", "१४", "१२", "२०"], 0, "ते खल्वष्टादशैकेषाम् — सु. शा. ५/१७।"),
    ],
))

# ------------------------------------------------------------ 03 garbha
NOTES.append(dict(
    n=3, slug="garbha-sharira",
    title="गर्भ शारीर — गर्भ, शुक्र-आर्तव, गर्भावक्रान्ति, मासानुमासिक वृद्धि, गर्भपोषण, अपरा, अङ्गप्रत्यङ्गोत्पत्ति, बीज-दोष (embryology)",
    unit="Paper I · Unit 3 — Garbha Shaarira (with the Embryology unit of Paper I)",
    glance="""
गर्भ (the embryo) is formed when शुक्र (sperm/semen), शोणित/आर्तव (ovum/menstrual blood) and जीव (the soul) unite inside the womb (च. शा. ४/५); शुक्र is सौम्य (cool), आर्तव is आग्नेय (hot).
The five महाभूत build it: वायु divides, तेज cooks, जल moistens, पृथ्वी compacts and आकाश expands (सु. शा. ५/३).
Month by month: कलल (1st), घन / पेशी / अर्बुद (2nd), limb-buds and fine division (3rd), clear organs and the heart with consciousness (4th), मन (5th), बुद्धि (6th), complete parts (7th), unstable ओज (8th), birth in the 9th–12th month (सुश्रुत).
The embryo is nourished first by उपस्नेह (seepage) and later through the नाभिनाडी (umbilical cord) joined to the mother's रसवहा नाडी; the अपरा (placenta) forms from the obstructed आर्तव.
Defects of बीज, बीजभाग and बीजभागावयव explain infertility and congenital disorders — compare genes, chromosomes and teratogens.""",
    objectives=[
        "Define गर्भ (चरक) and explain the roles of शुक्र, आर्तव, आत्मा and पञ्चमहाभूत in its formation.",
        "Describe गर्भावक्रान्ति and the determinants of sex in सुश्रुत.",
        "Write the मासानुमासिक गर्भवृद्धि of सुश्रुत and चरक and compare it with modern month-wise development.",
        "Explain गर्भपोषण, अपरा and गर्भनाभिनाडी.",
        "Compare the views on which organ forms first (अङ्गप्रत्यङ्गोत्पत्ति) and the six मातृजादि भाव.",
        "Explain बीज, बीजभाग, बीजभागावयव and गर्भ-विकृति; relate to modern genetics and teratology.",
        "Summarise modern embryology: fertilisation, cleavage, implantation, germ layers, placenta, cord, fetal circulation, sex determination.",
    ],
    terms=[
        ("गर्भ", "embryo / fetus", "च. शा. ४/५"),
        ("शुक्र", "male reproductive element", "सौम्य"),
        ("आर्तव / शोणित", "female reproductive element; menstrual blood", "आग्नेय"),
        ("गर्भावक्रान्ति", "descent (entry) of the soul into the embryo; conception", "सु. शा. ३"),
        ("कलल", "jelly-like mass of the first month", "सु. शा. ३/१८"),
        ("घन / पिण्ड / पेशी / अर्बुद", "solid mass of the second month (shapes)", "सु. शा. ३/१८, च. शा. ४/१०"),
        ("दौहृद / द्विहृदया", "cravings of pregnancy / woman with 'two hearts' (4th month)", "सु. शा. ३/१८"),
        ("गर्भनाभिनाडी", "umbilical cord", "सु. शा. ३/३१"),
        ("अपरा", "placenta", "सु. शा. ४/२४"),
        ("उपस्नेह", "nourishment by seepage", "सु. शा. ३/३१"),
        ("बीज / बीजभाग / बीजभागावयव", "germ cell / its part (organ-forming) / sub-part", "च. शा. ४/३०"),
        ("मातृज, पितृज, आत्मज, सात्म्यज, रसज, सत्त्वज", "six sources of fetal features", "सु. शा. ३/३३"),
    ],
    core=f"""
### 4.1 गर्भ — definition
{shloka("ca4", "५", ["शुक्रशोणितजीवसंयोगे तु खलु कुक्षिगते गर्भसञ्ज्ञा भवति॥"], "शुक्र, शोणित और जीव का संयोग जब कुक्षि (गर्भाशय) में होता है, तब उसे 'गर्भ' संज्ञा प्राप्त होती है।")}

{shloka("su5", "३", ["शुक्रशोणितं गर्भाशयस्थमात्मप्रकृतिविकारसंमूर्च्छितं गर्भं इत्युच्यते", "तं चेतनावस्थितं वायुर्विभजति तेज एनं पचति आपः क्लेदयन्ति पृथिवी संहन्ति आकाशं विवर्धयति"], "गर्भाशय में स्थित, आत्मा, प्रकृति और विकारों से मिश्रित शुक्र-शोणित 'गर्भ' कहलाता है। चेतना से युक्त उसको वायु विभाजित करता है, तेज पकाता है, जल गीला (क्लिन्न) रखता है, पृथ्वी ठोस (संहत) बनाती है और आकाश बढ़ाता है।", part=True)}

| महाभूत | Action on गर्भ | Modern parallel (editorial) |
|---|---|---|
| वायु | विभजति — divides | cell division, cleavage, differentiation |
| तेज | पचति — cooks, transforms | metabolism, maturation |
| जल | क्लेदयति — keeps moist | amniotic fluid, tissue fluid |
| पृथ्वी | संहन्ति — compacts | solid tissues, ossification |
| आकाश | विवर्धयति — makes room to grow | cavities, lumen formation, growth space |

### 4.2 शुक्र and आर्तव; garbhavakranti
{shloka("su3", "३", ["सौम्यं शुक्रमार्तवमाग्नेयमितरेषामप्यत्र भूतानां सान्निध्यमस्त्यणुना विशेषेण"], "शुक्र सौम्य (जल-प्रधान) है, आर्तव आग्नेय; पर इनमें अन्य भूतों की उपस्थिति भी सूक्ष्म अंश में रहती है।", part=True)}

{shloka("su3", "४", ["तत्र स्त्रीपुंसयोः संयोगे तेजः शरीराद्वायुरुदीरयति ततस्तेजोनिलसन्निपाताच्छुक्रं च्युतं योनिमभिप्रतिपद्यते संसृज्यते चार्तवेन"], "स्त्री-पुरुष के संयोग में वायु शरीर से तेज को उभारता है; फिर तेज और वायु के मेल से च्युत हुआ शुक्र योनि में पहुँचता है और आर्तव से मिल जाता है।", part=True)}

{shloka("su3", "५", ["तत्र शुक्रबाहुल्यात् पुमान् आर्तवबाहुल्यात् स्त्री साम्यादुभयोर्नपुंसकमिति"], "शुक्र की अधिकता से पुरुष, आर्तव की अधिकता से स्त्री और दोनों के बराबर होने से नपुंसक [गर्भ] होता है।")}

{box("clin", '''Modern sex determination is chromosomal: an X-bearing sperm gives XX (female), a Y-bearing sperm gives XY (male); the SRY gene on Y starts testis formation in week 7. The सुश्रुत rule is a classical theory — present it as such, not as a modern fact.''')}

### 4.3 मासानुमासिक गर्भवृद्धि (month-wise development)
{shloka("su3", "१८", ["तत्र प्रथमे मासि कललं जायते द्वितीये शीतोष्मानिलैरभिप्रपच्यमानानां महाभूतानां संघातो घनः संजायते यदि पिण्डः पुमान् स्त्री चेत् पेशी नपुंसकं चेदर्बुदमिति", "चतुर्थे सर्वाङ्गप्रत्यङ्गविभागः प्रव्यक्तो भवति गर्भहृदयप्रव्यक्तिभावाच्चेतनाधातुरभिव्यक्तो भवति कस्मात् तत्स्थानत्वात्"], "पहले मास में कलल बनता है। दूसरे में शीत, उष्ण और वायु से पकते हुए महाभूतों का सङ्घात 'घन' बनता है — यदि पिण्ड (गोल) हो तो पुरुष, पेशी (लम्बा) हो तो स्त्री, अर्बुद (उभरा गोल) हो तो नपुंसक। चौथे में सब अङ्ग-प्रत्यङ्गों का विभाग स्पष्ट हो जाता है; गर्भ के हृदय के प्रकट होने से चेतना-धातु प्रकट होती है — क्योंकि वही उसका स्थान है।", part=True)}

The same verse says that in the 3rd month five पिण्डक (buds) for the two hands, two feet and head appear, with a subtle division of parts; in the 4th month the woman is called द्विहृदया (with two hearts) and her दौहृद (cravings) must be met.

{shloka("su3", "३०", ["पञ्चमे मनः प्रतिबुद्धतरं भवति षष्ठे बुद्धिः सप्तमे सर्वाङ्गप्रत्यङ्गविभागः प्रव्यक्ततरः अष्टमेऽस्थिरीभवत्योजः"], "पाँचवें मास में मन अधिक जाग्रत होता है, छठे में बुद्धि, सातवें में सब अङ्ग-प्रत्यङ्गों का विभाग और स्पष्ट होता है, आठवें में ओज अस्थिर रहता है।", part=True)}

{shloka("ca4", "११", ["तृतीये मासि सर्वेन्द्रियाणि सर्वाङ्गावयवाश्च यौगपद्येनाभिनिर्वर्तन्ते॥"], "तीसरे मास में सब इन्द्रियाँ और सब अङ्ग-अवयव एक साथ (यौगपद्य से) बनते हैं।")}

{shloka("ca4", "२०–२३", ["चतुर्थे मासि स्थिरत्वमापद्यते गर्भः, तस्मात्तदा गर्भिणी गुरुगात्रत्वमधिकमापद्यते विशेषेण॥", "पञ्चमे मासि गर्भस्य मांसशोणितोपचयो भवत्यधिकमन्येभ्यो मासेभ्यः, तस्मात्तदा गर्भिणी कार्श्यमापद्यते विशेषेण॥", "षष्ठे मासि गर्भस्य बलवर्णोपचयो भवत्यधिकमन्येभ्यो मासेभ्यः, तस्मात्तदा गर्भिणी बलवर्णहानिमापद्यते विशेषेण॥", "सप्तमे मासि गर्भः सर्वैर्भावैराप्याय्यते, तस्मात्तदा गर्भिणी सर्वाकारैः क्लान्ततमा भवति॥"], "चौथे मास में गर्भ स्थिर (ठोस) होता है, इसलिए गर्भिणी का शरीर विशेष भारी होता है। पाँचवें में गर्भ का मांस-शोणित अन्य मासों से अधिक बढ़ता है, इसलिए गर्भिणी विशेष दुबली होती है। छठे में गर्भ का बल-वर्ण अधिक बढ़ता है, इसलिए गर्भिणी के बल-वर्ण घटते हैं। सातवें में गर्भ सब भावों से पुष्ट होता है, इसलिए गर्भिणी सब प्रकार से अत्यन्त क्लान्त (थकी) होती है।")}

| Month | सुश्रुत (सु. शा. ३/१८, ३०) | चरक (च. शा. ४) | Modern (post-fertilisation) |
|---|---|---|---|
| 1 | कलल | खेटभूत, अव्यक्तविग्रह (४/९) | zygote → blastocyst, implantation (day 6–10); bilaminar disc (wk 2); gastrulation (wk 3); heart beats ~day 22; neural tube closes ~day 28 |
| 2 | घन — पिण्ड / पेशी / अर्बुद | घन / पेशी / अर्बुद (४/१०) | embryonic period: limb buds, face, all organ primordia; ~3 cm by week 8 |
| 3 | 5 पिण्डक (hands, feet, head); fine division | all इन्द्रिय and अङ्ग at once (४/११) | fetal period begins (wk 9); external genitalia distinguishable ~wk 12 |
| 4 | parts distinct; heart → चेतना; दौहृद | स्थिरता; mother heavy (४/२०) | rapid growth; ossification spreads; fetal movements felt 16–20 wk |
| 5 | मन प्रतिबुद्धतर | मांस-शोणित उपचय; mother thin (४/२१) | lanugo, vernix; quickening in first pregnancy ~20 wk |
| 6 | बुद्धि | बल-वर्ण उपचय (४/२२) | skin wrinkled, red; viability limit ~22–24 wk |
| 7 | parts more distinct | all भाव nourished; mother most tired (४/२३) | eyelids open; surfactant begins; survival improves |
| 8 | ओज अस्थिर — a baby born now rarely lives | 8th month अगण्य (४/२४) | fat deposition; lungs maturing |
| 9–10 | birth in 9th–12th month | प्रसवकाल (४/२५) | term: 38 wk from fertilisation (40 wk from LMP); ~3 kg, ~50 cm |

### 4.4 गर्भपोषण and गर्भनाभिनाडी
{shloka("su3", "३१", ["मातुस्तु खलु रसवहायां नाड्यां गर्भनाभिनाडीप्रतिबद्धा साऽस्य मातुराहाररसवीर्यमभिवहति तेनोपस्नेहेनास्याभिवृद्धिर्भवति", "असंजाताङ्गप्रत्यङ्गप्रविभागमानिषेकात् प्रभृति सर्वशरीरावयवानुसारिणीनां रसवहानां तिर्यग्गतानां धमनीनामुपस्नेहो जीवयति"], "माता की रसवहा नाडी से गर्भ की नाभिनाडी बँधी रहती है; वह माता के आहार-रस का वीर्य (सार) गर्भ तक ले जाती है; उसी उपस्नेह से उसकी वृद्धि होती है। जब तक अङ्ग-प्रत्यङ्गों का विभाग नहीं हुआ, तब तक निषेक (गर्भाधान) से लेकर सारे शरीर में फैली, तिरछी जाने वाली रसवहा धमनियों का उपस्नेह (रिसाव) उसे जीवित रखता है।", part=True)}

{box("key", '''Two stages of nutrition: (1) **उपस्नेह** — before organs form, by seepage from the mother's tissues (compare histotrophic nutrition from uterine glands before the placenta works); (2) **नाभिनाडी** — after that, through the umbilical cord tied to the mother's रसवहा नाडी (compare haemotrophic nutrition through the placenta).''')}

### 4.5 अपरा (placenta)
{shloka("su4", "२४", ["गृहीतगर्भाणामार्तववहानां स्रोतसां वर्त्मान्यवरुध्यन्ते गर्भेण तस्माद्गृहीतगर्भाणामार्तवं न दृश्यते", "ततस्तदधः प्रतिहतमूर्ध्वमागतमपरं चोपचीयमानमपरेत्यभिधीयते"], "गर्भ धारण करने वाली स्त्रियों में आर्तववह स्रोतों के मार्ग गर्भ से रुक जाते हैं, इसलिए उनमें आर्तव नहीं दिखता। तब नीचे से रुका हुआ वह [आर्तव] ऊपर आता है और [कुछ भाग] इकट्ठा होकर 'अपरा' कहलाता है।", part=True)}

The rest of the same verse says the remainder rises further to the breasts, so pregnant women have full breasts.

### 4.6 अङ्गप्रत्यङ्गोत्पत्ति — which part forms first?
{shloka("su3", "३२", ["गर्भस्य खलु संभवतः पूर्वं शिरः संभवतीत्याह शौनकः शिरोमूलत्वात् प्रधानेन्द्रियाणां", "सर्वाण्यङ्गप्रत्यङ्गानि युगपत् संभवन्तीत्याह धन्वन्तरिः"], "शौनक कहते हैं कि गर्भ में पहले शिर बनता है, क्योंकि प्रधान इन्द्रियों का मूल शिर है। … धन्वन्तरि कहते हैं कि सब अङ्ग-प्रत्यङ्ग एक साथ बनते हैं।", part=True)}

| Teacher (सु. शा. ३/३२) | First part | Reason given |
|---|---|---|
| शौनक | शिर | root of the chief senses |
| कृतवीर्य | हृदय | seat of बुद्धि and मन |
| पाराशर्य | नाभि | the body grows from it |
| मार्कण्डेय | पाणि-पाद | root of movement |
| सुभूति गौतम | मध्य शरीर | all limbs are attached to it |
| **धन्वन्तरि (accepted)** | **all at once** | too subtle to see — like the mango fruit or bamboo shoot, whose parts become visible only with time |

चरक's यौगपद्य (४/११) agrees with धन्वन्तरि. Modern view: the neural plate and heart tube appear first (week 3), but all germ layers and organ fields are laid down together in weeks 3–8.

### 4.7 Organ formation from प्रसाद (सुश्रुत)
{shloka("su4", "२५", ["गर्भस्य यकृत्प्लीहानौ शोणितजौ शोणितफेनप्रभवः फुप्फुसः शोणितकिट्टप्रभव उण्डुकः"], "गर्भ के यकृत और प्लीहा शोणित से बनते हैं, फुप्फुस शोणित के फेन से और उण्डुक (caecum) शोणित के किट्ट (मल-भाग) से।")}

The following verses add: आन्त्र, गुद and बस्ति from the essence of रक्त and कफ cooked by पित्त with वायु; जिह्वा from the essence of कफ, रक्त and मांस; वृक्क from रक्त-मेदस्; वृषण from मांस-रक्त-कफ-मेदस्; हृदय from शोणित-कफ (सु. शा. ४/२६–३१).

### 4.8 The six sources of fetal features (मातृजादि भाव)
{shloka("ca3", "७", ["यानि खल्वस्य गर्भस्य पितृजानि, यानि चास्य पितृतः सम्भवतः सम्भवन्ति, तान्यनुव्याख्यास्यामः; तद्यथा- केशश्मश्रुनखलोमदन्तास्थिसिरास्नायुधमन्यः शुक्रं चेति"], "गर्भ के जो भाव पितृज हैं — जो पिता से उत्पन्न होते हैं — उन्हें कहते हैं: केश, श्मश्रु, नख, लोम, दन्त, अस्थि, सिरा, स्नायु, धमनी और शुक्र।", part=True)}

| भाव | Examples (सु. शा. ३/३३; च. शा. ३/६–७) | Nature |
|---|---|---|
| पितृज | केश, श्मश्रु, लोम, अस्थि, नख, दन्त, सिरा, स्नायु, धमनी, शुक्र | स्थिर (firm) |
| मातृज | मांस, शोणित, मेद, मज्जा, हृदय, नाभि, यकृत, प्लीहा, आन्त्र, गुद | मृदु (soft) |
| रसज | शरीर-उपचय, बल, वर्ण, स्थिति, हानि | from the mother's nutrition |
| आत्मज | इन्द्रिय, ज्ञान, विज्ञान, आयु, सुख-दुःख | from the soul |
| सत्त्वज | mental traits | described later in the text |
| सात्म्यज | वीर्य, आरोग्य, बल, वर्ण, मेधा | from habituated wholesome things |

### 4.9 बीज, बीजभाग, बीजभागावयव and गर्भ-विकृति
{shloka("ca4", "३०", ["यदा ह्यस्याः शोणिते गर्भाशयबीजभागः प्रदोषमापद्यते, तदा वन्ध्यां जनयति; यदा पुनरस्याः शोणिते गर्भाशयबीजभागावयवः प्रदोषमापद्यते, तदा पूतिप्रजां जनयति"], "जब [माता के] शोणित (बीज) में गर्भाशय बनाने वाला बीजभाग दूषित होता है, तब वह वन्ध्या (बाँझ) [कन्या] को जन्म देती है; जब गर्भाशय के बीजभाग का अवयव दूषित होता है, तब पूतिप्रजा (जिसकी सन्तान जीवित न रहे) [कन्या] को जन्म देती है।", part=True)}

| Level | Meaning | Defect (च. शा. ४/३०–३१) | Modern analogy (editorial) |
|---|---|---|---|
| बीज | शुक्र / शोणित (germ cell) | — | gamete |
| बीजभाग | part of the बीज that forms one organ | वन्ध्या / वन्ध्य (infertile offspring) | gene / chromosome segment for that organ |
| बीजभागावयव | a sub-part of that | पूतिप्रजा (offspring whose children die) | partial gene defect, mutation |
| + part of the sex-forming बीजभाग | — | वार्ता (female, incomplete) / तृणपुत्रिक (male, incomplete) | disorders of sex development |

{shloka("su3", "१८", ["दौहृदविमाननात् कुब्जं कुणिं खञ्जं जडं वामनं विकृताक्षमनक्षं वा नारी सुतं जनयति"], "दौहृद (गर्भिणी की इच्छा) की अवहेलना से स्त्री कुबड़े, लूले, लंगड़े, जड़ (मन्दबुद्धि), बौने, विकृत आँख वाले या अन्धे पुत्र को जन्म दे सकती है।", part=True)}

चरक adds that suppressed longing provokes वात, which can destroy or deform the fetus (च. शा. ४/१९), and lists गर्भोपघातकर भाव to avoid: very heavy, hot or sharp things, violent activity, intoxicating drinks, riding in vehicles (च. शा. ४/१८).

### 4.10 Position of the fetus
{shloka("su5", "४५", ["आभुग्नोऽभिमुखः शेते गर्भो गर्भाशये स्त्रियाः", "स योनिं शिरसा याति स्वभावात् प्रसवं प्रति"], "स्त्री के गर्भाशय में गर्भ झुका हुआ (मुड़ा हुआ) और [माता की पीठ की ओर] मुख किए सोता है; प्रसव के समय स्वभाव से वह सिर के बल योनि की ओर आता है।")}

Compare: the normal fetal attitude is **flexion**, and the commonest presentation at term is **vertex (cephalic)** — about 95%.""",
    infographic="""
```
 शुक्र (सौम्य) + आर्तव (आग्नेय) + जीव ──► गर्भ (कुक्षिगत)
          │
  पञ्चमहाभूत:  वायु विभजति · तेज पचति · जल क्लेदयति · पृथ्वी संहन्ति · आकाश विवर्धयति
          │
 मास:  1 कलल → 2 घन (पिण्ड♂/पेशी♀/अर्बुद) → 3 पाँच पिण्डक → 4 हृदय, चेतना, दौहृद
        → 5 मन → 6 बुद्धि → 7 सब अङ्ग स्पष्ट → 8 ओज अस्थिर → 9–12 प्रसव
          │
 पोषण:  उपस्नेह (early) ──► नाभिनाडी ↔ माता की रसवहा नाडी ;  अपरा = रुका हुआ आर्तव
```""",
    clinical="""
**Gametes:** sperm (head with acrosome, middle piece with mitochondria, tail) and secondary oocyte arrested in metaphase II at ovulation.
**Fertilisation** in the **ampulla** of the uterine tube, usually within 24 h of ovulation → zygote (46 chromosomes; sex fixed).
**Cleavage:** 2-cell (~30 h) → morula (16 cells, day 3–4) → blastocyst (day 4–5: inner cell mass + trophoblast).
**Implantation** begins day 6–7 in the posterior wall of the uterine body; complete by ~day 10–12. Commonest ectopic site: ampulla of the tube.
**Week 2 (bilaminar):** epiblast + hypoblast; amniotic cavity, yolk sac; syncytio- and cytotrophoblast.
**Week 3 (trilaminar):** primitive streak → gastrulation; notochord; neural plate.
**Germ-layer derivatives:** ectoderm — epidermis, **hair, nails, tooth enamel**, nervous system, lens; mesoderm — **bone, cartilage, muscle, ligaments, tendons**, dermis, heart and vessels, kidney, gonads; endoderm — lining of gut and respiratory tract, liver, pancreas, thyroid, bladder epithelium. Neural crest — dentine-forming cells, melanocytes, ganglia.
**Embryonic period** = weeks 3–8 (organogenesis; most sensitive to **teratogens** — thalidomide, alcohol, isotretinoin, TORCH infections, radiation). **Fetal period** = week 9 to birth.
**Placenta** at term: discoid, haemochorial, ~500 g, ~15–20 cm, fetal surface with the cord, maternal surface with cotyledons. **Umbilical cord:** ~50–60 cm, **two arteries and one vein** in Wharton's jelly.
**Fetal circulation:** oxygenated blood in the umbilical vein → ductus venosus → IVC → right atrium → **foramen ovale** → left heart; pulmonary trunk → **ductus arteriosus** → aorta. All three shunts close after birth.
**Heredity:** Mendel's laws — dominance, segregation, independent assortment.""",
    exam=dict(
        weight="Garbha Sharir with Embryology is the heaviest Paper I theme (about 15–20 marks) and the only Paper I unit here that regularly gets a 10-mark question: मासानुमासिक वृद्धि, गर्भ definition with पञ्चमहाभूत roles, or गर्भपोषण.",
        long=["Describe मासानुमासिक गर्भवृद्धि according to सुश्रुत and चरक and compare it with modern month-wise development.", "Define गर्भ. Describe the role of पञ्चमहाभूत and the मातृजादि भाव in its formation.", "Describe गर्भपोषण, अपरा and गर्भनाभिनाडी with modern placenta and fetal circulation."],
        short=["Views on अङ्गप्रत्यङ्गोत्पत्ति", "बीज, बीजभाग, बीजभागावयव", "दौहृद", "Germ layers and derivatives", "Fetal circulation", "Implantation"],
        viva=["शुक्र is सौम्य or आग्नेय?", "In which month is the woman called द्विहृदया?", "Which month is अगण्य in चरक?", "Who said all parts form together?", "Number of vessels in the umbilical cord?", "Where does fertilisation take place?", "From which layer do nails develop?"],
    ),
    mistakes=[
        "Copying the **8th month** as 'ओज stable'. सुश्रुत says अष्टमे **अस्थिरी**भवत्योजः — ओज is unstable, which is why an 8th-month baby is at risk.",
        "Writing that चरक forms the organs in the 4th month. चरक says the इन्द्रिय and अङ्ग form **together in the 3rd month** (यौगपद्य); the 4th month is **स्थिरता**.",
        "Presenting शुक्र-बाहुल्य → male as modern science. Sex is decided by the **X or Y sperm**; keep the classical rule as theory.",
        "Calling अपरा the umbilical cord. अपरा = **placenta**; the cord is **गर्भनाभिनाडी**.",
    ],
    q=[
        ("सुश्रुत के अनुसार गर्भ में वायु का कार्य", ["विभजति", "पचति", "संहन्ति", "विवर्धयति"], 0, "वायुर्विभजति — सु. शा. ५/३।"),
        ("दूसरे मास में 'पेशी' आकार का घन होने पर गर्भ", ["स्त्री", "पुरुष", "नपुंसक", "यमल"], 0, "स्त्री चेत् पेशी — सु. शा. ३/१८।"),
        ("चरक के अनुसार सब इन्द्रियाँ और अङ्ग एक साथ किस मास में बनते हैं?", ["तृतीय", "द्वितीय", "चतुर्थ", "पञ्चम"], 0, "च. शा. ४/११।"),
        ("सुश्रुत के अनुसार अपरा बनती है", ["रुके हुए आर्तव से", "शुक्र से", "स्तन्य से", "मेद से"], 0, "सु. शा. ४/२४।"),
        ("Umbilical cord में सामान्यतः होते हैं", ["2 arteries, 1 vein", "1 artery, 2 veins", "2 arteries, 2 veins", "1 artery, 1 vein"], 0, "Standard embryology."),
        ("शौनक के मत में गर्भ में पहले बनता है", ["शिर", "हृदय", "नाभि", "पाणि-पाद"], 0, "सु. शा. ३/३२।"),
    ],
))

# ------------------------------------------------------------ 04 asthi
_CHARAKA_360 = [("दन्त", 32), ("दन्तोलूखल", 32), ("नख", 20), ("पाणिपादाङ्गुल्यस्थि", 60), ("पाणिपादशलाका", 20),
                ("शलाकाधिष्ठान", 4), ("पार्ष्णि", 2), ("गुल्फ", 4), ("मणिक", 2), ("अरत्नि", 4), ("जङ्घा", 4),
                ("जानु", 2), ("जानुकपालिका", 2), ("ऊरुनलक", 2), ("बाहुनलक", 2), ("अंस", 2), ("अंसफलक", 2),
                ("अक्षक", 2), ("जत्रु", 1), ("तालुक", 2), ("श्रोणिफलक", 2), ("भगास्थि", 1), ("पृष्ठगत", 45),
                ("ग्रीवा", 15), ("उरस्", 14), ("पर्शुका", 24), ("स्थालक", 24), ("स्थालकार्बुद", 24), ("हन्वस्थि", 1),
                ("हनुमूलबन्धन", 2), ("नासिका-गण्ड-कूट-ललाट", 1), ("शङ्ख", 2), ("शिरःकपाल", 4)]
assert sum(n for _, n in _CHARAKA_360) == 360, sum(n for _, n in _CHARAKA_360)
_C360_ROWS = "\n".join(f"| {a} | {n} |" for a, n in _CHARAKA_360)

NOTES.append(dict(
    n=4, slug="asthi-sharira",
    title="अस्थि शारीर — अस्थि सङ्ख्या (३०० / ३६० / २०६), पाँच प्रकार, अस्थि-सार, अस्थि-क्षय (bones)",
    unit="Paper I · Unit 4 — Asthi Shaarira (with the Osteology unit of Paper I)",
    glance="""
अस्थि (bone) is the सार (inner core) of the body: muscles hang on it like a tree on its heartwood, and it outlasts skin and flesh after death (सु. शा. ५/२१–२३).
सुश्रुत counts **300** bones (शल्यतन्त्र view) and notes that the वेदवादी count **360**; चरक counts **360**, because he includes 32 teeth, 32 tooth sockets and 20 nails.
Modern anatomy counts **206** in the adult — teeth, nails and cartilages are not counted, and many small bones fuse.
सुश्रुत's five types — कपाल, रुचक, तरुण, वलय, नलक — map roughly onto flat bones, teeth, cartilage, curved bones and long bones.
Bone loss shows as falling hair, nails and teeth, fatigue and loose joints (च. सू. १७/६७).""",
    objectives=[
        "Give the अस्थि सङ्ख्या of सुश्रुत, चरक and modern anatomy and explain why they differ.",
        "Write सुश्रुत's region-wise distribution of 300 bones.",
        "Classify अस्थि into five types with sites and modern correlation.",
        "Explain अस्थि as शरीर-सार and the signs of अस्थि-क्षय and अस्थि-प्रदोष.",
        "Classify bones by shape, development and structure; describe parts of a young long bone and ossification.",
        "Count the 206 bones region by region.",
    ],
    terms=[
        ("अस्थि", "bone", "सु. शा. ५"),
        ("कपाल", "flat, plate-like bone", "सु. शा. ५/२०"),
        ("रुचक", "shining (teeth)", "सु. शा. ५/२०"),
        ("तरुण", "tender (cartilage)", "सु. शा. ५/२०"),
        ("वलय", "curved / ring-like", "सु. शा. ५/२०"),
        ("नलक", "tube-like (long bone)", "सु. शा. ५/२०"),
        ("शाखा / कोष्ठ / ऊर्ध्वजत्रु", "limbs / trunk / above the clavicle", "distribution"),
        ("दन्तोलूखल", "tooth socket", "च. शा. ७/६"),
        ("शलाका", "rod-like bones of palm and sole (metacarpals, metatarsals)", "च. शा. ७/६"),
        ("जत्रु", "clavicle region", "च. शा. ७/६"),
        ("अस्थिसार", "person with excellent bone tissue", "च. वि. ८/१०७"),
        ("मज्जा", "marrow", "सु. शा. ४/१२–१३"),
    ],
    core=f"""
### 4.1 Total count — 300 vs 360
{shloka("su5", "१८", ["त्रीणि सषष्टान्यस्थिशतानि वेदवादिनो भाषन्ते शल्यतन्त्रेषु तु त्रीण्येव शतानि", "तेषां सविंशमस्थिशतं शाखासु सप्तदशोत्तरं शतं श्रोणिपार्श्वपृष्ठोरःसु ग्रीवां प्रत्यूर्ध्वं त्रिषष्टिः"], "वेदवादी तीन सौ साठ अस्थियाँ कहते हैं, पर शल्यतन्त्र में तीन सौ ही हैं। उनमें एक सौ बीस शाखाओं में, एक सौ सत्रह श्रोणि, पार्श्व, पृष्ठ और उरस् में, और ग्रीवा से ऊपर तिरसठ हैं।", part=True)}

{shloka("ca7", "६", ["त्रीणि सषष्टीनि शतान्यस्थ्नां सह दन्तोलूखलनखेन", "तद्यथा- द्वात्रिंशद्दन्ताः, द्वात्रिंशद्दन्तोलूखलानि, विंशतिर्नखाः, षष्टिः पाणिपादाङ्गुल्यस्थीनि"], "दन्त, दन्तोलूखल और नखों सहित अस्थियाँ तीन सौ साठ हैं — जैसे बत्तीस दाँत, बत्तीस दन्तोलूखल (दाँतों के गड्ढे), बीस नख, साठ हाथ-पैर की अङ्गुलियों की अस्थियाँ …", part=True)}

{shloka("sg5", "२", ["त्रयो दोषा नवशतं स्नायूनां सन्धयस्तथा", "दशाधिकं च द्विशतमस्थ्नां च त्रिशतं तथा"], "तीन दोष हैं; स्नायु नौ सौ; सन्धियाँ दो सौ दस; और अस्थियाँ तीन सौ।")}

| Source | Count | What makes the difference |
|---|---|---|
| सुश्रुत (शल्यतन्त्र) | **300** | surgical count; includes 32 teeth, excludes nails and sockets |
| वेदवादी (quoted by सुश्रुत) | 360 | Vedic tradition |
| चरक | **360** | adds 32 दन्तोलूखल and 20 नख; counts the trunk differently (45 पृष्ठ, 24 पर्शुका + 24 स्थालक + 24 स्थालकार्बुद) |
| शार्ङ्गधर | 300 | follows सुश्रुत |
| अष्टाङ्गहृदय | 360 | follows चरक (textbook statement — verify against the अ. हृ. शारीर ३ text) |
| Modern adult | **206** | no teeth, nails or cartilages; fused bones counted once (sacrum = 5, hip bone = 3, skull) |
| Modern newborn | ~270–300 (*disputed*) | many ossification centres not yet fused |

{box("key", '''Why 300 ≠ 206 (examiner's favourite): (1) सुश्रुत counts teeth (32) and चरक also nails (20) and sockets (32); (2) cartilages (तरुण — nose, ear, neck, eyelid) are counted as अस्थि; (3) bones that fuse in adults (sacrum, coccyx, hip bone, skull) were counted as separate pieces; (4) bony prominences were sometimes counted separately. Even after these adjustments the lists do not match one-to-one — say so.''')}

### 4.2 सुश्रुत's distribution of 300
{shloka("su5", "१९", ["एकैकस्यां तु पादाङ्गुल्यां त्रीणि त्रीणि तानि पञ्चदश तलकूर्चगुल्फसंश्रितानि दश पार्ष्ण्यामेकं जङ्घायां द्वे जानुन्येकम् एकमूराविति त्रिंशदेवमेकस्मिन् सन्क्थि भवन्ति"], "एक-एक पैर की अङ्गुली में तीन-तीन, ये पन्द्रह; तल, कूर्च और गुल्फ में दस; पार्ष्णि में एक, जङ्घा में दो, जानु में एक, ऊरु में एक — इस प्रकार एक सक्थि (टाँग) में तीस होती हैं।", part=True)}

| Region | सुश्रुत (सु. शा. ५/१९) | Total |
|---|---|---|
| Each limb | toes/fingers 15 · तल-कूर्च-गुल्फ 10 · पार्ष्णि 1 · जङ्घा 2 · जानु 1 · ऊरु 1 = 30 | 4 × 30 = **120** |
| श्रोणि | गुद, भग, नितम्ब 4 + त्रिक 1 | 5 |
| पार्श्व | 36 each side | 72 |
| पृष्ठ | | 30 |
| उरस् | | 8 |
| अंसफलक | | 2 → कोष्ठ total **117** |
| ग्रीवा | | 9 |
| कण्ठनाडी | | 4 |
| हनु | | 2 |
| दन्त | | 32 |
| नासा | | 3 |
| तालु | | 1 |
| गण्ड, कर्ण, शङ्ख | 1 each side | 6 |
| शिर | | 6 → ऊर्ध्वजत्रु total **63** |
| **Grand total** | | **300** |

### 4.3 चरक's list of 360 (च. शा. ७/६)
| Item | No. |
|---|---|
{_C360_ROWS}
| **Total** | **360** |

### 4.4 Five types of अस्थि (सुश्रुत)
{shloka("su5", "२०", ["एतानि पञ्चविधानि भवन्ति तद्यथा कपालरुचकतरुणवलयनलकसंज्ञानि", "तेषां जानुनितम्बांसगण्डतालुशङ्खशिरःसु कपालानि दशनास्तु रुचकानि घ्राणकर्णग्रीवाक्षिकोषेषु तरुणानि पाश्वर्पृष्ठोरःसु वलयानि शेषाणि नलकसंज्ञानि"], "ये पाँच प्रकार की हैं — कपाल, रुचक, तरुण, वलय और नलक। इनमें जानु, नितम्ब, अंस, गण्ड, तालु, शङ्ख और शिर में कपाल; दाँत रुचक; नाक, कान, ग्रीवा और आँख के कोष (पलक) में तरुण; पार्श्व, पृष्ठ और उरस् में वलय; शेष नलक कहलाती हैं।")}

| Type | Sites | Modern correlation |
|---|---|---|
| कपाल | जानु, नितम्ब, अंस, गण्ड, तालु, शङ्ख, शिर | flat bones — patella, hip bone, scapula, zygomatic, palatine, temporal, skull vault |
| रुचक | दशन (teeth) | teeth |
| तरुण | घ्राण, कर्ण, ग्रीवा, अक्षिकोष | cartilage — nasal, auricular, laryngeal/tracheal, tarsal plates of eyelids |
| वलय | पार्श्व, पृष्ठ, उरस् | curved / irregular — ribs, vertebrae, sternum |
| नलक | the rest | long and short tubular bones — humerus, femur, metacarpals, phalanges |

{box("mem", '''"कपाल-रुचक-तरुण-वलय-नलक" = **Flat – Teeth – Cartilage – Curved – Long**.''')}

### 4.5 अस्थि as सार (core) of the body
{shloka("su5", "२१–२३", ["अभ्यन्तरगतैः सारैर्यथा तिष्ठन्ति भूरुहाः", "अस्थिसारैस्तथा देहा ध्रियन्ते देहिनां ध्रुवम्", "तस्माच्चिरविनष्टेषु त्वङ्मांसेषु शरीरिणाम्", "अस्थीनि न विनश्यन्ति साराण्येतानि देहिनाम्"], "जैसे वृक्ष भीतर के सार (हीर-काष्ठ) से खड़े रहते हैं, वैसे ही देहधारियों के शरीर अस्थि रूपी सार से निश्चय ही धारण किए जाते हैं। इसलिए त्वचा और मांस के बहुत पहले नष्ट हो जाने पर भी अस्थियाँ नष्ट नहीं होतीं — ये शरीर का सार हैं।")}

The next verse adds that मांस, bound by सिरा and स्नायु, hangs on the अस्थि as its support and so neither wastes nor falls. Inside, the large bones hold मज्जा (marrow) and the others hold blood-mixed मेद (सु. शा. ४/१२–१३).

### 4.6 Applied — अस्थि-क्षय, अस्थि-प्रदोष, अस्थि-सार
{shloka("cs17", "६७", ["केशलोमनखश्मश्रुद्विजप्रपतनं श्रमः|", "ज्ञेयमस्थिक्षये लिङ्गं सन्धिशैथिल्यमेव च||"], "केश, लोम, नख, श्मश्रु और दाँतों का गिरना, थकान और सन्धियों का ढीलापन — ये अस्थि-क्षय के लक्षण हैं।")}

{shloka("cs28", "१६", ["अध्यस्थिदन्तौ दन्तास्थिभेदशूलं विवर्णता । केशलोमनखश्मश्रुदोषाश्चास्थिप्रदोषजाः"], "अध्यस्थि (अतिरिक्त अस्थि-वृद्धि), अधिदन्त (अतिरिक्त दाँत), दाँत और अस्थि में फटने जैसा शूल, विवर्णता तथा केश, लोम, नख, श्मश्रु के दोष — ये अस्थि के दूषित होने से होने वाले रोग हैं।")}

{shloka("vi8", "१०७", ["पार्ष्णिगुल्फजान्वरत्निजत्रुचिबुकशिरःपर्वस्थूलाः स्थूलास्थिनखदन्ताश्चास्थिसाराः"], "जिनकी एड़ी, टखने, घुटने, कोहनी, जत्रु, ठोड़ी, सिर और पर्व (जोड़) स्थूल हों तथा अस्थि, नख और दाँत मोटे (पुष्ट) हों — वे अस्थिसार हैं।", part=True)}
""",
    infographic="""
```
              अस्थि सङ्ख्या
  सुश्रुत 300 ─┬─ शाखा 120 (30 × 4)
              ├─ कोष्ठ 117 (श्रोणि 5 · पार्श्व 72 · पृष्ठ 30 · उरस् 8 · अंसफलक 2)
              └─ ऊर्ध्वजत्रु 63 (incl. 32 दन्त)
  चरक   360 = 300-type count + 32 दन्तोलूखल + 20 नख (trunk counted differently)
  Modern 206 = axial 80 (skull 22 · ossicles 6 · hyoid 1 · vertebrae 26 · sternum 1 · ribs 24)
             + appendicular 126 (upper limbs 64 · lower limbs 62)

  पाँच प्रकार:  कपाल(flat) · रुचक(teeth) · तरुण(cartilage) · वलय(curved) · नलक(long)
```""",
    clinical="""
**Functions of bone:** support, protection, movement (levers), haemopoiesis (red marrow), mineral store (calcium, phosphate), fat store (yellow marrow).
**Classification by shape:** long (humerus, femur; *miniature long* — metacarpals, phalanges), short (carpals, tarsals), flat (skull vault, sternum, scapula, ribs), irregular (vertebrae, hip bone), pneumatic (maxilla, frontal, sphenoid, ethmoid), sesamoid (patella, pisiform).
**By development:** membrane bones (skull vault, facial bones, clavicle — partly), cartilage bones (limb bones, vertebrae, base of skull), membrano-cartilaginous (clavicle, mandible, occipital, temporal, sphenoid).
**Structure:** compact bone (Haversian systems / osteons) outside, cancellous (spongy) bone inside; periosteum (osteogenic layer), endosteum, marrow.
**Parts of a young long bone:** epiphysis · epiphyseal (growth) plate · metaphysis (most active growth zone, richest blood supply — commonest site of osteomyelitis in children) · diaphysis.
**Ossification:** intramembranous (directly in mesenchyme) and endochondral (cartilage model replaced by bone). Primary centres appear from the 7th–8th week of intra-uterine life; the **clavicle** is the first bone to start ossifying (5th–6th week). Secondary centres mostly after birth.
**Blood supply:** nutrient artery (enters through the nutrient foramen, directed away from the growing end), periosteal, metaphyseal and epiphyseal arteries.
**206 bones:** axial 80 = skull 22 (cranium 8 + face 14), ear ossicles 6, hyoid 1, vertebrae 26 (7 C, 12 T, 5 L, sacrum 1, coccyx 1), sternum 1, ribs 24. Appendicular 126 = upper limbs 64 (clavicle, scapula, humerus, radius, ulna, 8 carpals, 5 metacarpals, 14 phalanges — × 2) + lower limbs 62 (hip bone, femur, patella, tibia, fibula, 7 tarsals, 5 metatarsals, 14 phalanges — × 2).
**Clinical:** fracture healing (haematoma → granulation → callus → remodelling), osteoporosis, rickets/osteomalacia (vitamin D), osteomyelitis. **Largest/longest bone:** femur; **smallest:** stapes.""",
    exam=dict(
        weight="Asthi Sharir with Osteology is a 16-mark theme with long questions allowed. The 300/360/206 comparison and the five types are the commonest 10-mark and 5-mark answers.",
        long=["Write अस्थि सङ्ख्या according to सुश्रुत and चरक, compare with modern anatomy and explain the difference.", "Classify अस्थि according to सुश्रुत with sites and modern correlation; describe the classification and ossification of bones."],
        short=["Five types of अस्थि", "Why सुश्रुत's count differs from 206", "अस्थि as शरीर-सार", "अस्थि-क्षय लक्षण", "Parts of a young long bone", "Ossification"],
        viva=["How many bones in शल्यतन्त्र?", "Who counts nails as bones?", "रुचक अस्थि are?", "Name the तरुण अस्थि sites.", "How many bones in the trunk according to सुश्रुत?", "First bone to ossify?", "Number of bones in the axial skeleton?"],
    ),
    mistakes=[
        "Saying सुश्रुत counts 360. सुश्रुत **quotes** 360 as the वेदवादी view; **his own (शल्यतन्त्र) count is 300**. चरक gives 360.",
        "Listing रुचक as 'small bones of hand and foot'. रुचक = **teeth (दशन)**.",
        "Writing 206 for a newborn. 206 is the **adult** count; the newborn has many more separate centres (textbook figures vary, ~270–300).",
    ],
    q=[
        ("शल्यतन्त्र के अनुसार अस्थियों की संख्या", ["३००", "३६०", "२०६", "२१०"], 0, "शल्यतन्त्रेषु तु त्रीण्येव शतानि — सु. शा. ५/१८।"),
        ("चरक की अस्थि-गणना में सम्मिलित", ["नख और दन्तोलूखल", "केश", "कण्डरा", "स्नायु"], 0, "सह दन्तोलूखलनखेन — च. शा. ७/६।"),
        ("तरुण अस्थि का स्थान नहीं है", ["जानु", "घ्राण", "कर्ण", "अक्षिकोष"], 0, "जानु में कपाल अस्थि है — सु. शा. ५/२०।"),
        ("सुश्रुत के अनुसार ग्रीवा से ऊपर अस्थियाँ", ["६३", "११७", "१२०", "३२"], 0, "ग्रीवां प्रत्यूर्ध्वं त्रिषष्टिः — सु. शा. ५/१८।"),
        ("Adult axial skeleton में अस्थियाँ", ["80", "126", "64", "62"], 0, "Skull 22 + ossicles 6 + hyoid 1 + vertebrae 26 + sternum 1 + ribs 24."),
    ],
))
