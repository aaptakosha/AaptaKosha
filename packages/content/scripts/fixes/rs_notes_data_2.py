"""AyUG-RS Paper I notes 05-08 (सन्धि, स्नायु, पेशी, केश-दन्त-नख). AaptaKosha editorial, AI-drafted."""
from rs_notes_lib import shloka, box

NOTES = []

_CA7_14 = ["नव स्नायुशतानि, सप्त सिराशतानि, द्वे धमनीशते, चत्वारि पेशीशतानि, सप्तोत्तरं मर्मशतं, द्वे सन्धिशते"]
_CA7_14_HI = "नौ सौ स्नायु, सात सौ सिरा, दो सौ धमनी, चार सौ पेशी, एक सौ सात मर्म और दो सौ सन्धियाँ [हैं]।"

# ------------------------------------------------------------ 05 sandhi
NOTES.append(dict(
    n=5, slug="sandhi-sharira",
    title="सन्धि शारीर — सन्धि सङ्ख्या, चेष्टावन्त / स्थिर, आठ आकृति-भेद, श्लेष्मधरा कला, सन्धि-रोग (joints)",
    unit="Paper I · Unit 5 — Sandhi Shaarira (with the Arthrology unit of Paper I)",
    glance="""
सन्धि (a joint) is where two bones meet; सुश्रुत counts only the joints of bones — those of पेशी, स्नायु and सिरा are innumerable (सु. शा. ५/२८).
By movement there are two kinds: चेष्टावन्त (movable — limbs, jaw, waist) and स्थिर (fixed — all the rest).
By count सुश्रुत gives **210** (limbs 68, trunk 59, above the neck 83); चरक gives **200**.
By shape there are eight kinds — कोर, उलूखल, सामुद्ग, प्रतर, तुन्नसेवनी, वायसतुण्ड, मण्डल, शङ्खावर्त — which partly match hinge, ball-and-socket, plane, suture, TMJ and ring-like structures.
श्लेष्मधरा कला lubricates every joint like oil on an axle; its loss and वात give सन्धिगत वात — compare synovial fluid and osteoarthritis.""",
    objectives=[
        "Define सन्धि and give its count according to सुश्रुत (210) and चरक (200), with regional distribution.",
        "Classify सन्धि by movement (2) and by shape (8) with sites and modern correlation.",
        "Explain the role of श्लेष्मधरा कला and relate it to the synovial membrane and fluid.",
        "Introduce the सन्धि-रोग of Ayurveda: सन्धिगत वात, आमवात, वातरक्त, क्रोष्टुकशीर्ष, सन्धिमुक्त.",
        "Classify joints structurally and functionally; describe a typical synovial joint and its seven subtypes with examples.",
    ],
    terms=[
        ("सन्धि", "joint", "सु. शा. ५/२४–२८"),
        ("चेष्टावन्त / चल", "movable", "सु. शा. ५/२४"),
        ("स्थिर", "fixed, immovable", "सु. शा. ५/२४"),
        ("कोर", "hinge-like (the edge of a door / bud)", "अङ्गुलि, मणिबन्ध, गुल्फ, जानु, कूर्पर"),
        ("उलूखल", "mortar (ball-and-socket / socket)", "कक्षा, वङ्क्षण, दशन"),
        ("सामुद्ग", "box with a lid", "अंसपीठ, गुद, भग, नितम्ब"),
        ("प्रतर", "raft, flat surfaces", "ग्रीवा, पृष्ठवंश"),
        ("तुन्नसेवनी", "sewn seam (suture)", "शिरःकपाल, कटीकपाल"),
        ("वायसतुण्ड", "crow's beak", "हनु (temporomandibular)"),
        ("मण्डल", "ring-shaped", "कण्ठ, हृदय, नेत्र, क्लोमनाडी"),
        ("शङ्खावर्त", "conch-spiral", "श्रोत्र, शृङ्गाटक"),
        ("श्लेष्मधरा कला", "kapha-holding membrane of joints", "सु. शा. ४/१४–१५"),
    ],
    core=f"""
### 4.1 Types by movement
{shloka("su5", "२४–२५", ["सन्धयस्तु द्विविधाश्चेष्टावन्तः स्थिराश्च", "शाखासु हन्वोः कट्यां च चेष्टावन्तस्तु सन्धयः", "शेषास्तु सन्धयः सर्वे विज्ञेया हि स्थिरा बुधैः"], "सन्धियाँ दो प्रकार की हैं — चेष्टावान् (गतिशील) और स्थिर। शाखाओं (हाथ-पैर), हनु और कटि की सन्धियाँ चेष्टावान् हैं; शेष सब सन्धियों को विद्वान् स्थिर जानें।")}

### 4.2 Count — 210 (सुश्रुत) vs 200 (चरक)
{shloka("su5", "२६", ["सङ्ख्यातस्तु दशोत्तरे द्वे शते तेषां शाखास्वष्टषष्टिः एकोनषष्टिः कोष्ठे"], "संख्या में ये दो सौ दस हैं — उनमें अड़सठ शाखाओं में, उनसठ कोष्ठ में [और शेष तिरासी ग्रीवा से ऊपर]।", part=True)}

{shloka("ca7", "१४", _CA7_14, _CA7_14_HI, part=True)}

| Region | सुश्रुत (सु. शा. ५/२६) | Details |
|---|---|---|
| शाखा | **68** (17 × 4) | each digit 3 (thumb / great toe 2) = 14 + जानु / कूर्पर, गुल्फ / मणिबन्ध, वङ्क्षण / कक्षा 1 each |
| कोष्ठ | **59** | कटीकपाल 3 · पृष्ठवंश 24 · पार्श्व 24 · उरस् 8 |
| ग्रीवा से ऊपर | **83** | ग्रीवा 8 · कण्ठ 3 · हृदय-क्लोम नाडी 18 · दन्तमूल 32 · काकलक 1 · नासा 1 · वर्त्ममण्डल 2 · हनु 2 · शिरःकपाल 5 · मूर्धा 1 and others |
| **Total** | **210** | चरक 200; शार्ङ्गधर 210 (शा. सं. पू. ५/२) |

### 4.3 Eight types by shape
{shloka("su5", "२७", ["त एते सन्धयोऽष्टविधाः कोरोलूखलसामुद्गप्रतरतुन्नसेवनीवायसतुण्डमण्डलशङ्खावर्त्ताः", "तेषामङ्गुलिमणिबन्धगुल्फजानुकूर्परेषु कोराः सन्धयः कक्षावङ्क्षणदशनेषूलूखलाः अंसपीठगुदभगनितम्बेषु सामुद्गाः ग्रीवापृष्ठवंशयोः प्रतराः शिरःकटीकपालेषु तुन्नसेवन्यः हन्वोरुभयतस्तु वायस्तुण्डाः कण्ठहृदयनेत्रक्लोमनाडीषु मण्डलाः श्रोत्रशृङ्गाटकेषु शङ्खावर्ताः", "तेषां नामभिरेवाकृतयः प्रायेण व्याख्याताः"], "ये सन्धियाँ आठ प्रकार की हैं — कोर, उलूखल, सामुद्ग, प्रतर, तुन्नसेवनी, वायसतुण्ड, मण्डल और शङ्खावर्त। इनमें अङ्गुलि, मणिबन्ध, गुल्फ, जानु और कूर्पर में कोर; कक्षा, वङ्क्षण और दाँतों में उलूखल; अंसपीठ, गुद, भग और नितम्ब में सामुद्ग; ग्रीवा और पृष्ठवंश में प्रतर; शिर और कटि के कपालों में तुन्नसेवनी; हनु के दोनों ओर वायसतुण्ड; कण्ठ, हृदय, नेत्र और क्लोम-नाडी में मण्डल; श्रोत्र और शृङ्गाटक में शङ्खावर्त सन्धियाँ हैं। इनकी आकृतियाँ प्रायः इनके नामों से ही स्पष्ट हैं।")}

| Type | Sites (सु. शा. ५/२७) | Modern correlation (editorial; some disputed) |
|---|---|---|
| कोर | अङ्गुलि, मणिबन्ध, गुल्फ, जानु, कूर्पर | hinge — interphalangeal, elbow, ankle, knee (modified hinge); wrist is ellipsoid in modern terms |
| उलूखल | कक्षा, वङ्क्षण, दशन | ball-and-socket — shoulder, hip; teeth = gomphosis (peg-in-socket) |
| सामुद्ग | अंसपीठ, गुद, भग, नितम्ब | box-and-lid — acromioclavicular / glenoid region, sacrococcygeal, pubic symphysis, sacro-iliac (*disputed*) |
| प्रतर | ग्रीवा, पृष्ठवंश | flat — intervertebral (symphysis) and facet (plane synovial) joints |
| तुन्नसेवनी | शिरःकपाल, कटीकपाल | sutures of the skull; sacral / sacro-iliac junctions |
| वायसतुण्ड | हनु (both sides) | temporomandibular joint |
| मण्डल | कण्ठ, हृदय, नेत्र, क्लोमनाडी | ring-like — tracheal / laryngeal cartilage rings, valve rings of heart, limbus of eye (*disputed*) |
| शङ्खावर्त | श्रोत्र, शृङ्गाटक | spiral — cochlea, ear-ossicle joints (*disputed*) |

{shloka("su5", "२८", ["अन्स्थां तु सन्धयो ह्येते केवलाः परिकीर्तिताः", "पेशीस्नायुसिराणां तु सन्धिसङ्ख्या न विद्यते"], "ये केवल अस्थियों की सन्धियाँ कही गई हैं; पेशी, स्नायु और सिराओं की सन्धियों की कोई गिनती नहीं है।")}

> Note: the first word is printed as the Wikisource witness has it, `अन्स्थां` — read अस्थ्नां (of bones). The same slip occurs in सु. शा. ५/१८; it is on the review list.

### 4.4 श्लेष्मधरा कला — the lubricating layer
{shloka("su4", "१४–१५", ["चतुर्थी श्लेष्मधरा सर्वसन्धिषु प्राणभृतां भवति", "स्नेहाभ्यक्ते यथा ह्यक्षे चक्रं साधु प्रवर्तते", "सन्धयः साधु वर्तन्ते संश्लिष्टाः श्लेष्मणा तथा"], "चौथी श्लेष्मधरा कला प्राणियों की सब सन्धियों में होती है। जैसे स्नेह (तेल) लगी धुरी पर पहिया भली-भाँति घूमता है, वैसे ही श्लेष्मा से युक्त सन्धियाँ भली-भाँति चलती हैं।")}

{box("clin", '''श्लेष्मधरा कला ≈ **synovial membrane**; the श्लेष्मा it holds ≈ **synovial fluid** (lubrication, nutrition of articular cartilage). Loss of this स्नेह with वात-वृद्धि is the classical picture of सन्धिगत वात — compare cartilage loss in **osteoarthritis**.''')}

### 4.5 सन्धि and प्रकृति / क्षय
{shloka("vi8", "९६", ["विज्जलत्वात्सुश्लिष्टसारसन्धिबन्धनाः"], "[कफ के] विज्जल (चिपचिपे) गुण से कफ-प्रकृति वालों के सन्धि-बन्धन सुश्लिष्ट और दृढ़ होते हैं।", part=True)}

{shloka("vi8", "९८", ["वैशद्यात्स्फुटिताङ्गावयवाः सततसन्धिशब्दगामिनश्च भवन्ति"], "[वात के] विशद गुण से वात-प्रकृति वालों के अङ्ग फटे-से रहते हैं और चलते समय उनकी सन्धियों से सदा आवाज़ आती है।", part=True)}

अस्थि-क्षय also shows सन्धि-शैथिल्य (looseness of joints) — च. सू. १७/६७ (see Note 4).

### 4.6 Introduction to सन्धि-रोग (overview; details come in कायचिकित्सा and शल्य)
| Disease | Classical picture (in brief) | Modern comparison |
|---|---|---|
| सन्धिगत वात | swelling like an air-filled bag, pain on movement, crepitus | osteoarthritis |
| आमवात | आम + वात in joints; swelling, pain, stiffness, fever, scorpion-sting-like pain moving joint to joint | rheumatoid arthritis (approximate) |
| वातरक्त | वात + रक्त; starts in small joints of feet/hands, burning | gout / inflammatory arthritis |
| क्रोष्टुकशीर्ष | knee swelling like a jackal's head | knee effusion, synovitis |
| सन्धिमुक्त | dislocation — सुश्रुत describes six kinds (उत्पिष्ट, विश्लिष्ट, विवर्तित, अवक्षिप्त, अतिक्षिप्त, तिर्यक्क्षिप्त) | dislocation / subluxation |

(These summaries are textbook statements without quoted verse here; the verses live in the चिकित्सा and निदान chapters not yet in this app.)""",
    infographic="""
```
 सन्धि (अस्थि-सन्धि only; पेशी-स्नायु-सिरा सन्धि असंख्य)
 ├─ गति से: चेष्टावन्त (शाखा, हनु, कटि)  |  स्थिर (शेष)
 ├─ संख्या: सुश्रुत 210 = शाखा 68 + कोष्ठ 59 + ऊर्ध्व 83 ;  चरक 200
 └─ आकृति से (8):
    कोर(hinge) · उलूखल(ball-socket) · सामुद्ग(box-lid) · प्रतर(plane)
    तुन्नसेवनी(suture) · वायसतुण्ड(TMJ) · मण्डल(ring) · शङ्खावर्त(spiral)

 श्लेष्मधरा कला  ≈ synovial membrane   ──► oil on the axle
```""",
    clinical="""
**Structural classification:** (1) **Fibrous** — sutures (skull), syndesmosis (inferior tibiofibular, interosseous membranes), gomphosis (tooth in socket). (2) **Cartilaginous** — primary / synchondrosis (epiphyseal plate, spheno-occipital, 1st sternocostal) and secondary / symphysis (pubic symphysis, intervertebral discs, manubriosternal). (3) **Synovial**.
**Functional classification:** synarthrosis (immovable) · amphiarthrosis (slightly movable) · diarthrosis (freely movable).
**Typical synovial joint:** articular (hyaline) cartilage, fibrous capsule, synovial membrane (lines all non-articular surfaces), synovial fluid, ligaments; sometimes articular discs / menisci, labrum, bursae, fat pads.
**Seven synovial subtypes:** plane (intercarpal, acromioclavicular, facet joints) · hinge (elbow, interphalangeal, ankle) · pivot (median atlanto-axial, superior radio-ulnar) · condylar / bicondylar (knee, temporomandibular) · ellipsoid (radiocarpal, metacarpophalangeal) · saddle (first carpometacarpal) · ball-and-socket (shoulder, hip).
**Movements:** flexion–extension, abduction–adduction, rotation, circumduction, pronation–supination, inversion–eversion.
**Hilton's law:** the nerve that supplies a joint also supplies the muscles that move it and the skin over their insertions.
**TMJ:** synovial, condylar, with an articular disc dividing it into upper (gliding) and lower (hinge) compartments; dislocates forward.
**Clinical:** sprain, dislocation (shoulder commonest, anteroinferior), osteoarthritis (knee commonest), rheumatoid arthritis (small joints of hands, symmetrical), gout (first MTP joint).""",
    exam=dict(
        weight="Sandhi Sharir with Arthrology is a 17-mark theme; long questions are allowed. The eight आकृति-भेद with modern correlation is the commonest 10-mark answer; श्लेष्मधरा कला and the two movement types are short notes.",
        long=["Classify सन्धि according to सुश्रुत (by movement, number and shape) and correlate with the modern classification of joints.", "Describe a typical synovial joint and its types with examples; add the role of श्लेष्मधरा कला."],
        short=["आठ आकृति-भेद of सन्धि", "चेष्टावन्त and स्थिर सन्धि", "श्लेष्मधरा कला", "Cartilaginous joints", "Temporomandibular joint", "सन्धिगत वात — introduction"],
        viva=["How many सन्धि according to सुश्रुत? चरक?", "Where is वायसतुण्ड सन्धि?", "Which सन्धि is in the दशन?", "Are पेशी-स्नायु सन्धि counted?", "Name a pivot joint.", "What is a gomphosis?"],
    ),
    mistakes=[
        "Writing 'उलूखल = hinge'. उलूखल (mortar) = **ball-and-socket** (कक्षा, वङ्क्षण) and the tooth socket; **कोर** is the hinge type.",
        "Giving 210 for चरक. चरक says **द्वे सन्धिशते (200)**; 210 is सुश्रुत (and शार्ङ्गधर).",
        "Putting the jaw among स्थिर सन्धि. सुश्रुत names **हनु** with शाखा and कटि as चेष्टावन्त.",
    ],
    q=[
        ("सुश्रुत के अनुसार सन्धियों की संख्या", ["२१०", "२००", "३००", "१०७"], 0, "दशोत्तरे द्वे शते — सु. शा. ५/२६।"),
        ("वायसतुण्ड सन्धि का स्थान", ["हनु", "कक्षा", "ग्रीवा", "श्रोत्र"], 0, "हन्वोरुभयतः — सु. शा. ५/२७।"),
        ("उलूखल सन्धि नहीं है", ["जानु", "कक्षा", "वङ्क्षण", "दशन"], 0, "जानु में कोर सन्धि है — सु. शा. ५/२७।"),
        ("सन्धियों को स्नेहन देने वाली कला", ["श्लेष्मधरा", "मांसधरा", "पित्तधरा", "पुरीषधरा"], 0, "सु. शा. ४/१४।"),
        ("Pivot joint का उदाहरण", ["Median atlanto-axial", "Knee", "Hip", "First carpometacarpal"], 0, "Standard arthrology."),
    ],
))

# ------------------------------------------------------------ 06 snayu
NOTES.append(dict(
    n=6, slug="snayu-sharira",
    title="स्नायु शारीर — नौ सौ स्नायु, चार प्रकार, नौका-दृष्टान्त, स्नायु-ज्ञान का महत्त्व (ligaments and tendons)",
    unit="Paper I · Unit 6 — Snayu Sharir",
    glance="""
स्नायु are the binding cords of the body — mostly ligaments, tendons, aponeuroses and fasciae in modern terms (not nerves, as in modern Hindi usage).
सुश्रुत and चरक both count **900**: 600 in the limbs, 230 in the trunk and 70 above the neck (सु. शा. ५/२९).
There are four kinds: प्रतानवती (branching — limbs and all joints), वृत्त (round — the कण्डरा), पृथु (broad — flanks, chest, back, head) and शुषिर (hollow — ends of the stomach and intestine, bladder).
Like planks bound by many ropes make a boat that carries a load in water, joints bound by स्नायु let the body bear weight (सु. शा. ५/३३–३४).
An injured स्नायु is more dangerous than an injured bone, muscle, vessel or joint (सु. शा. ५/३५) — compare slow ligament healing and tendon rupture.""",
    objectives=[
        "Give the number and region-wise distribution of स्नायु.",
        "Describe the four types of स्नायु with sites and modern correlation.",
        "Explain the नौका (boat) simile and the clinical importance of स्नायु-ज्ञान.",
        "Describe the formation of सिरा and स्नायु from मेद (सु. शा. ४/२९–३०).",
        "Describe ligaments, tendons, aponeuroses and fascia and their common injuries.",
    ],
    terms=[
        ("स्नायु", "binding cord — ligament / tendon / fascia", "सु. शा. ५/२९–३६"),
        ("प्रतानवती", "spreading, branching", "शाखा, सर्वसन्धि"),
        ("वृत्त", "round, cord-like (= कण्डरा)", "सु. शा. ५/३१"),
        ("पृथु / पृथुल", "broad, flat", "पार्श्व, उरस्, पृष्ठ, शिर"),
        ("शुषिर", "hollow", "आमाशय-पक्वाशय के अन्त, बस्ति"),
        ("नौ", "boat", "simile, सु. शा. ५/३३"),
        ("फलक", "plank", "simile"),
        ("गूढ शल्य", "hidden foreign body", "सु. शा. ५/३६"),
        ("खर पाक", "hard 'cooking' (firmer maturation)", "स्नायु formation, सु. शा. ४/३०"),
    ],
    core=f"""
### 4.1 Number and distribution
{shloka("su5", "२९", ["नव स्नायुशतानि तासां शाखासु षट्शतानि द्वे शते त्रिंशच्च कोष्ठे ग्रीवां प्रत्यूर्ध्वं सप्ततिः"], "स्नायु नौ सौ हैं — उनमें छः सौ शाखाओं में, दो सौ तीस कोष्ठ में और ग्रीवा से ऊपर सत्तर।", part=True)}

{shloka("ca7", "१४", _CA7_14, _CA7_14_HI, part=True)}

| Region | Count (सु. शा. ५/२९) |
|---|---|
| Each limb: digits 30 (6 each) · तल-कूर्च-गुल्फ 30 · जङ्घा 30 · जानु 10 · ऊरु 40 · वङ्क्षण 10 | 150 × 4 = **600** |
| कोष्ठ: कटि 60 · पृष्ठ 80 · पार्श्व 60 · उरस् 30 | **230** |
| ऊर्ध्वजत्रु: ग्रीवा 36 · मूर्धा 34 | **70** |
| **Total** (सुश्रुत, चरक and शार्ङ्गधर agree) | **900** |

### 4.2 Four types
{shloka("su5", "३०–३२", ["स्नायूश्चतुर्विधा विद्यात्तास्तु सर्वा निबोध मे", "प्रतानवत्यो वृत्ताश्च पृथ्व्यश्च शुषिरास्तथा", "प्रतानवत्यः शाखासु सर्वसन्धिषु चाप्यथ", "वृत्तास्तु कण्डराः सर्वा विज्ञेयाः कुशलैरिह", "आमपक्वाशयान्तेषु बस्तौ च शुषिराः खलु", "पार्श्वोरसि तथा पृष्ठे पृथुलाश्च शिरस्यथ"], "स्नायु चार प्रकार की जानो — उन सबको मुझसे सुनो: प्रतानवती, वृत्त, पृथु और शुषिर। प्रतानवती शाखाओं में और सब सन्धियों में होती हैं; सब कण्डराओं को कुशल जन वृत्त स्नायु जानें। आमाशय और पक्वाशय के छोरों पर तथा बस्ति में शुषिर स्नायु होती हैं; पार्श्व, उरस्, पृष्ठ और शिर में पृथुल (चौड़ी) स्नायु होती हैं।")}

| Type | Sites | Modern correlation (editorial) |
|---|---|---|
| प्रतानवती | limbs and all joints | ligaments (capsular, collateral) and fascial sheets that branch around joints |
| वृत्त | all कण्डरा | tendons (round, cord-like) — tendo calcaneus, flexor tendons |
| पृथु | flanks, chest, back, head | aponeuroses and broad fasciae — external oblique aponeurosis, thoracolumbar fascia, galea aponeurotica |
| शुषिर | ends of आमाशय and पक्वाशय, बस्ति | sphincteric / ring-like fibromuscular bands — pyloric, ileocaecal, anal, vesical sphincters (*disputed*) |

### 4.3 The boat simile — why स्नायु matter
{shloka("su5", "३३–३४", ["नौर्यथा फलकास्तीर्णा बन्धनैर्बहुभिर्युता", "भारक्षमा भवेदप्सु नृयुक्ता सुसमाहिता", "एवमेव शरीरेऽस्मिन् यावन्तः सन्धयः स्मृताः", "स्नायुभिर्बहुभिर्बद्धास्तेन भारसहा नराः"], "जैसे तख्तों से बनी, अनेक बन्धनों से बँधी, भली-भाँति जुड़ी नाव मनुष्यों सहित पानी में भार सह लेती है, वैसे ही इस शरीर में जितनी सन्धियाँ कही गई हैं, वे अनेक स्नायुओं से बँधी हैं; इसी से मनुष्य भार सह पाते हैं।")}

{shloka("su5", "३५–३६", ["न ह्यस्थीनि न वा पेश्यो न सिरा न च सन्धयः", "व्यापादितास्तथा हन्युर्यथा स्नायुः शरीरिणाम्", "यः स्नायूः प्रविजानाति बाह्याश्चाभ्यन्तरास्तथा", "स गूढं शल्यमाहर्त्तुं देहाच्छक्नोति देहिनाम्"], "न अस्थियाँ, न पेशियाँ, न सिराएँ और न सन्धियाँ क्षतिग्रस्त होकर उतना मारती (हानि करती) हैं जितना [क्षतिग्रस्त] स्नायु। जो बाहरी और भीतरी स्नायुओं को भली-भाँति जानता है, वही शरीर से छिपे शल्य (गूढ बाहरी वस्तु) को निकाल सकता है।")}

{box("key", '''Three reasons स्नायु-ज्ञान matters: (1) **support** — they make the body भारसह (load-bearing); (2) **danger** — a cut स्नायु disables more than a broken bone (compare permanent instability after a torn ligament or tendon); (3) **surgery** — knowing the planes of स्नायु lets the surgeon find a गूढ शल्य safely. 27 of the 107 मर्म are स्नायु-मर्म (details in Paper II, मर्म शारीर).''')}

### 4.4 Formation of स्नायु
{shloka("su4", "२९–३०", ["मेदसः स्नेहमादाय सिरास्नायुत्वमाप्नुयात्", "सिराणां तु मृदुः पाकः स्नायूनां च ततः खरः"], "[वायु] मेद का स्नेह लेकर सिरा और स्नायु का रूप प्राप्त करता है; सिराओं का पाक मृदु होता है और स्नायुओं का उससे खर (कठोर)।", part=True)}

So in सुश्रुत's embryology सिरा and स्नायु share an origin (मेद-स्नेह shaped by वायु); स्नायु are simply the tougher product. In modern embryology both blood vessels and ligaments/tendons are **mesodermal**.""",
    infographic="""
```
 स्नायु 900 = शाखा 600 (150 × 4) + कोष्ठ 230 + ऊर्ध्वजत्रु 70
 ┌──────────────┬──────────────────────────┬────────────────────────┐
 │ प्रतानवती     │ शाखा, सर्वसन्धि             │ ligaments, joint fascia │
 │ वृत्त (कण्डरा) │ hands, feet, neck, back   │ tendons                 │
 │ पृथु           │ पार्श्व, उरस्, पृष्ठ, शिर        │ aponeuroses, fasciae    │
 │ शुषिर          │ आमाशय-पक्वाशय अन्त, बस्ति   │ sphincter bands (?)     │
 └──────────────┴──────────────────────────┴────────────────────────┘
   नौका = फलक (bones) + बन्धन (स्नायु)  →  भारसह शरीर
```""",
    clinical="""
**Ligament:** dense regular connective tissue joining bone to bone; mainly collagen (some elastic — e.g., ligamentum flavum is elastic). Types: capsular, extracapsular (collateral ligaments), intracapsular (cruciate ligaments of knee).
**Tendon:** joins muscle to bone; parallel collagen bundles, poor vascularity, slow healing; synovial tendon sheaths where tendons cross joints.
**Aponeurosis:** flat tendon (palmar, plantar, bicipital, external oblique, galea).
**Fascia:** superficial (subcutaneous, fatty) and deep (investing; forms retinacula, intermuscular septa and compartments — compartment syndrome).
**Injuries:** sprain = ligament injury (grades I–III); ankle inversion sprain injures the **anterior talofibular ligament** most often; ACL tear of the knee; Achilles tendon rupture; rotator-cuff tears; de Quervain's tenosynovitis.
**Why ligaments heal slowly:** low blood supply and few cells — in line with सुश्रुत's warning that स्नायु injury is the most troublesome.
**Note on words:** in modern Hindi 'स्नायु' is often used for nerves; in classical anatomy it means **binding fibrous tissue**. Use the classical meaning in exams.""",
    exam=dict(
        weight="Snayu Sharir carries about 3 marks — MCQs and short notes only. The four types with sites and the boat simile are the expected answers.",
        long=["(Not asked as a long question in the NCISM blueprint.)"],
        short=["Types of स्नायु", "Importance of स्नायु with the नौका simile", "स्नायु सङ्ख्या and distribution", "Ligaments — types and injuries"],
        viva=["How many स्नायु?", "Which स्नायु are called कण्डरा?", "Where are शुषिर स्नायु?", "Why is स्नायु injury considered most serious?", "Which ligament is commonly injured in an ankle sprain?"],
    ),
    mistakes=[
        "Translating स्नायु as 'nerve'. In शारीर it means **ligament / tendon / fascia** — the binding cords.",
        "Mixing the sites of पृथु and शुषिर: **पृथु** — पार्श्व, उरस्, पृष्ठ, शिर; **शुषिर** — ends of आमाशय-पक्वाशय and बस्ति.",
        "Giving different counts for सुश्रुत and चरक. Both say **900** (नव स्नायुशतानि).",
    ],
    q=[
        ("स्नायु की कुल संख्या", ["९००", "५००", "७००", "३००"], 0, "नव स्नायुशतानि — सु. शा. ५/२९, च. शा. ७/१४।"),
        ("कण्डरा किस प्रकार की स्नायु हैं?", ["वृत्त", "प्रतानवती", "पृथु", "शुषिर"], 0, "वृत्तास्तु कण्डराः सर्वाः — सु. शा. ५/३१।"),
        ("शुषिर स्नायु का स्थान", ["बस्ति", "पार्श्व", "शिर", "शाखा"], 0, "सु. शा. ५/३२।"),
        ("स्नायु-महत्त्व के लिए सुश्रुत का दृष्टान्त", ["नौका", "वृक्ष", "पहिया", "घर"], 0, "नौर्यथा फलकास्तीर्णा — सु. शा. ५/३३।"),
        ("शाखाओं में स्नायु", ["६००", "२३०", "७०", "४००"], 0, "सु. शा. ५/२९।"),
    ],
))

# ------------------------------------------------------------ 07 peshi
NOTES.append(dict(
    n=7, slug="peshi-sharira",
    title="पेशी शारीर — पेशी उत्पत्ति, सङ्ख्या (५०० / ४००), स्त्रियों की २० अधिक पेशी, स्वरूप, कर्म (muscles)",
    unit="Paper I · Unit 7 — Peshi Shaarira (with the Myology unit of Paper I)",
    glance="""
पेशी (muscle) forms when वायु with ऊष्मा enters the मांस (flesh) and divides it into separate muscles (सु. शा. ४/२८–२९).
सुश्रुत counts **500** (limbs 400, trunk 66, above the neck 34); women have **20 more** — 10 in the breasts and 10 around the reproductive tract. चरक says **400** (*disputed* — he counts differently).
पेशी differ in thickness, size, shape and texture according to their site; they cover and strengthen bones, joints, vessels and स्नायु (सु. शा. ५/३८, ४०).
शार्ङ्गधर gives their purpose in one line: मांसपेश्यो बलाय स्युरवष्टम्भाय देहिनाम् — strength and support.
Modern anatomy describes more than 600 skeletal muscles (counts vary with convention), with origin, insertion, action, nerve supply and fibre architecture.""",
    objectives=[
        "Explain पेशी उत्पत्ति according to सुश्रुत.",
        "Give the number and distribution of पेशी (सुश्रुत 500, चरक 400) and the 20 extra पेशी in women.",
        "Describe the स्वरूप (shapes, textures) and कर्म (functions) of पेशी.",
        "Classify muscles (skeletal, smooth, cardiac); describe parts of a skeletal muscle and fibre architecture.",
        "Explain origin, insertion, action, nerve supply and the muscles stretched or contracted in common yoga postures.",
    ],
    terms=[
        ("पेशी", "muscle", "सु. शा. ५/३७–४१"),
        ("मांस / पिशित", "flesh", "पेशी is divided from it"),
        ("ऊष्मा", "heat", "with वायु in पेशी formation"),
        ("बहल / पेलव", "thick / thin", "सु. शा. ५/४०"),
        ("स्थूल / अणु", "large / small", "सु. शा. ५/४०"),
        ("पृथु / वृत्त / ह्रस्व / दीर्घ", "broad / round / short / long", "सु. शा. ५/४०"),
        ("स्थिर / मृदु / श्लक्ष्ण / कर्कश", "firm / soft / smooth / rough", "सु. शा. ५/४०"),
        ("प्रच्छादक", "covering", "पेशी cover सन्धि, अस्थि, सिरा, स्नायु"),
        ("अवष्टम्भ", "support, stability", "शा. सं. पू. ५/४२"),
        ("गर्भशय्या", "the bed of the fetus (uterus)", "सु. शा. ५/३९"),
    ],
    core=f"""
### 4.1 उत्पत्ति (formation)
{shloka("su4", "२८–२९", ["यथार्थमूष्मणा युक्तो वायुः स्रोतांसि दारयेत्", "अनुप्रविश्य पिशितं पेशीर्विभजते तथा"], "जैसे ऊष्मा से युक्त वायु [गर्भ में] स्रोतों को खोलता (बनाता) है, वैसे ही मांस में प्रवेश करके उसे अलग-अलग पेशियों में बाँटता है।", part=True)}

### 4.2 Number — 500 (सुश्रुत) vs 400 (चरक)
{shloka("su5", "३७", ["पञ्च पेशीशतानि भवन्ति तासां चत्वारि शतानि शाखासु कोष्ठे षट्षष्टिः ग्रीवां प्रत्यूर्ध्वं चतुस्त्रिंशत्"], "पेशियाँ पाँच सौ हैं — उनमें चार सौ शाखाओं में, कोष्ठ में छियासठ और ग्रीवा से ऊपर चौंतीस।", part=True)}

{shloka("ca7", "१४", _CA7_14, _CA7_14_HI, part=True)}

{shloka("sg5", "४", ["मांसपेश्यः समाख्याता नृणां पञ्चशतं बुधैः", "स्त्रीणां च विंशत्यधिकाः कण्डराश्चैव षोडश"], "विद्वानों ने मनुष्यों में मांसपेशियाँ पाँच सौ कही हैं; स्त्रियों में बीस अधिक; और कण्डराएँ सोलह।")}

| Region | सुश्रुत (सु. शा. ५/३७) |
|---|---|
| Each lower limb: toes 15 (3 each) · प्रपद 10 · कूर्च above the foot 10 · गुल्फ-तल 10 · गुल्फ-जानु between 20 · जानु 5 · ऊरु 20 · वङ्क्षण 10 = 100 | 4 limbs × 100 = **400** |
| कोष्ठ: पायु 3 · मेढ्र 1 · सेवनी 1 · वृषण 2 · स्फिक् 5+5 · बस्तिशिर 2 · उदर 5 · नाभि 1 · पृष्ठ 10 long · पार्श्व 6 · वक्ष 10 · अक्षक-अंस 7 · हृदय-आमाशय 2 · यकृत-प्लीहा-उण्डुक 6 | **66** |
| ऊर्ध्वजत्रु: ग्रीवा 4 · हनु 8 · काकलक-गल 2 · तालु 2 · जिह्वा 1 · ओष्ठ 2 · नासा 2 · नेत्र 2 · गण्ड 4 · कर्ण 2 · ललाट 4 · शिर 1 | **34** |
| **Total** | **500** (+20 in women) |

{box("key", '''Why 500 vs 400 vs 600+ (*disputed*): सुश्रुत counts by region and includes visceral muscle masses (heart, stomach, liver area); चरक's 400 likely groups them differently; modern counts (~600–650, some lists over 800) depend on whether paired muscles, muscle heads and small muscles are counted separately. Write all three and say that the counting conventions differ.''')}

### 4.3 The 20 extra पेशी of women
{shloka("su5", "३९", ["स्त्रीणां तु विंशतिरधिका दश तासां स्तनयोरेकैकस्मिन् पञ्च पञ्चेति यौवने तासां परिवृद्धिः अपत्यपथे चतस्रः"], "स्त्रियों में बीस [पेशियाँ] अधिक होती हैं — उनमें दस स्तनों में, प्रत्येक में पाँच-पाँच, जो यौवन में बढ़ती हैं; अपत्यपथ (योनि) में चार …", part=True)}

The verse continues: of the अपत्यपथ पेशी two are inside, two outside at the opening; three are around the गर्भच्छिद्र (cervical opening) and three carry शुक्र and आर्तव in; the गर्भशय्या (uterus) lies between the पित्ताशय and पक्वाशय. So: breasts 10 + अपत्यपथ 4 + गर्भच्छिद्र 3 + शुक्रार्तवप्रवेशिनी 3 = **20**.

{shloka("su5", "४१", ["पुंसां पेश्यः पुरस्ताद्याः प्रोक्ता लक्षणमुष्कजाः", "स्त्रीणामावृत्य तिष्ठन्ति फलमन्तर्गतं हि ताः"], "पुरुषों में जो पेशियाँ आगे (बाहर) लिङ्ग-वृषण से सम्बन्धित कही गई हैं, स्त्रियों में वे [अङ्ग] भीतर स्थित फल (गर्भाशय/अण्डाशय) को घेरकर रहती हैं।")}

### 4.4 स्वरूप (form) and कर्म (function)
{shloka("su5", "४०", ["तासां बहलपेलवस्थूलाणुपृथुवृत्तह्रस्वदीर्घस्थिरमृदुश्लक्ष्णकर्कशभावाः सन्ध्यस्थिसिरास्नायुप्रच्छादका यथाप्रदेशं स्वभावत एव भवन्ति"], "उन पेशियों के मोटे-पतले, बड़े-छोटे, चौड़े-गोल, छोटे-लम्बे, स्थिर-मृदु, चिकने-खुरदुरे रूप, स्थान के अनुसार स्वभाव से ही होते हैं; वे सन्धि, अस्थि, सिरा और स्नायु को ढकती हैं।")}

{shloka("su5", "३८", ["सिरास्नाय्वस्थिपर्वाणि सन्धयश्च शरीरिणाम्", "पेशीभिः संवृतान्यत्र बलवन्ति भवन्त्यतः"], "देहधारियों की सिराएँ, स्नायु, अस्थि-पर्व और सन्धियाँ पेशियों से ढकी रहती हैं, इसी से वे बलवान् होती हैं।")}

{shloka("sg5", "४२", ["मांसपेश्यो बलाय स्युरवष्टम्भाय देहिनाम्"], "मांसपेशियाँ देहधारियों के बल और अवष्टम्भ (आधार, स्थिरता) के लिए हैं।")}

| स्वरूप pair (सु. शा. ५/४०) | Modern example (editorial) |
|---|---|
| बहल / पेलव (thick / thin) | gluteus maximus / platysma |
| स्थूल / अणु (large / small) | quadriceps / stapedius |
| पृथु / वृत्त (broad / round) | latissimus dorsi / biceps belly |
| ह्रस्व / दीर्घ (short / long) | suboccipital muscles / sartorius |
| स्थिर / मृदु (firm / soft) | masseter / facial muscles |
| श्लक्ष्ण / कर्कश (smooth / rough) | smooth muscle / skeletal muscle with tendinous intersections (rectus abdominis) |

**कर्म of पेशी (summary):** प्रच्छादन (covering), बल (strength), अवष्टम्भ (support / posture), protection of मर्म, movement (with कण्डरा and सन्धि), shape and beauty of the body. 11 of the 107 मर्म are मांस-मर्म (Paper II).""",
    infographic="""
```
 वायु + ऊष्मा ──► पिशित (मांस) में प्रवेश ──► पेशी विभाग
 पेशी 500 = शाखा 400 (100 × 4) + कोष्ठ 66 + ऊर्ध्वजत्रु 34      चरक 400 · modern 600+
 स्त्री +20 = स्तन 10 + अपत्यपथ 4 + गर्भच्छिद्र 3 + शुक्रार्तवप्रवेशिनी 3
 स्वरूप: बहल/पेलव · स्थूल/अणु · पृथु/वृत्त · ह्रस्व/दीर्घ · स्थिर/मृदु · श्लक्ष्ण/कर्कश
 कर्म:   प्रच्छादन · बल · अवष्टम्भ · गति
```""",
    clinical="""
**Three types:** skeletal (striated, voluntary, multinucleate), smooth (non-striated, involuntary — viscera, vessels), cardiac (striated, involuntary, intercalated discs).
**Parts of a skeletal muscle:** fleshy belly + tendon / aponeurosis; **origin** (usually proximal, fixed) and **insertion** (usually distal, mobile); epimysium, perimysium, endomysium; motor unit; motor point (where the nerve enters).
**Fibre architecture:** parallel — strap (sartorius), fusiform (biceps brachii), quadrilateral (thyrohyoid); pennate — unipennate (flexor pollicis longus), bipennate (rectus femoris, dorsal interossei), multipennate (deltoid, middle part), circumpennate (tibialis anterior); convergent / triangular (temporalis, pectoralis major); circular / sphincteric (orbicularis oculi, orbicularis oris). Pennate muscles are stronger; parallel ones give a larger range.
**Functional roles:** prime mover (agonist), antagonist, fixator, synergist.
**Naming:** by shape (deltoid, trapezius), size (maximus, minimus), position (tibialis anterior), number of heads (biceps, triceps, quadriceps), action (flexor, extensor, supinator), attachments (sternocleidomastoid).
**Records (textbook):** largest — gluteus maximus; longest — sartorius; smallest — stapedius; broadest — latissimus dorsi.
**Muscles in common yoga postures (NCISM asks this):** भुजङ्गासन — erector spinae and back extensors contract, rectus abdominis stretched; पश्चिमोत्तानासन — hamstrings and calf stretched; ताडासन — calf (gastrocnemius-soleus) and back extensors maintain posture; वृक्षासन — gluteus medius and hip abductors of the standing leg stabilise; धनुरासन — gluteus maximus, hamstrings and back extensors contract, quadriceps and abdominals stretched; नौकासन — rectus abdominis and hip flexors (iliopsoas, rectus femoris) contract.
**Clinical:** muscle strain, compartment syndrome, myopathies, muscle wasting in disuse (compare मांस-क्षय).""",
    exam=dict(
        weight="Peshi Sharir is grouped with Myology and Kesha-Danta-Nakha in an 11-mark theme; MCQs and short notes only. The 20 extra पेशी of women and the 500/400 counts are the favourite questions.",
        long=["(Not asked as a long question in the NCISM blueprint.)"],
        short=["पेशी उत्पत्ति and सङ्ख्या", "Extra पेशी in women", "स्वरूप and कर्म of पेशी", "Fibre architecture of skeletal muscle", "Muscles involved in भुजङ्गासन / पश्चिमोत्तानासन"],
        viva=["How many पेशी according to सुश्रुत? चरक?", "How many extra पेशी in women, and where?", "Who divides मांस into पेशी?", "Smallest muscle of the body?", "Give an example of a multipennate muscle."],
    ),
    mistakes=[
        "Writing 'स्त्रियों में २० पेशी स्तनों में'. Only **10** are in the breasts (5 each); the other 10 are in the reproductive tract.",
        "Stating चरक's count as 500. चरक (च. शा. ७/१४) says **चत्वारि पेशीशतानि — 400**.",
        "Writing one fixed modern number. Say **'more than 600' and that counts vary**.",
    ],
    q=[
        ("सुश्रुत के अनुसार पेशियों की संख्या", ["५००", "४००", "९००", "६००"], 0, "पञ्च पेशीशतानि — सु. शा. ५/३७।"),
        ("स्त्रियों में अतिरिक्त पेशियाँ", ["२०", "१०", "३०", "५"], 0, "स्त्रीणां तु विंशतिरधिका — सु. शा. ५/३९।"),
        ("चरक के अनुसार पेशियों की संख्या", ["४००", "५००", "३६०", "७००"], 0, "चत्वारि पेशीशतानि — च. शा. ७/१४।"),
        ("पेशी-विभाग करने वाला", ["ऊष्मा-युक्त वायु", "कफ", "रक्त", "मेद"], 0, "सु. शा. ४/२८–२९।"),
        ("Multipennate muscle का उदाहरण", ["Deltoid", "Sartorius", "Biceps brachii", "Orbicularis oris"], 0, "Standard myology."),
    ],
))

# ------------------------------------------------------------ 08 kesha danta nakha
NOTES.append(dict(
    n=8, slug="kesha-danta-nakha-sharira",
    title="केश, दन्त, नख शारीर — पाञ्चभौतिकत्व, पितृज स्वभाव, प्राकृत-वैकृत स्वरूप, परीक्षा (hair, teeth, nails)",
    unit="Paper I · Unit 8 — Kesha, Danta, Nakha Sharir",
    glance="""
केश (hair), दन्त (teeth) and नख (nails) are पितृज (derived from the father's बीज) and स्थिर (firm) parts of the body (सु. शा. ३/३३; च. शा. ३/७).
All three are पार्थिव (earth-dominant): heavy, firm, hard and rough (च. शा. ७/१६).
They are tied to अस्थि: दन्त are counted among the bones (रुचक), नख are the tip-growths of the कण्डरा, and loss of hair, nails and teeth is a sign of अस्थि-क्षय; शार्ङ्गधर makes नख-रोम the मल of अस्थि and केश-दन्त उपधातु.
प्रकृति shows in them: वात-प्रकृति — rough hair, nails and teeth; पित्त-प्रकृति — early greying and baldness, soft scanty tawny hair; अस्थिसार — thick bones, nails and teeth.
Their changes are diagnostic and even prognostic (अरिष्ट) — compare koilonychia, clubbing, alopecia, enamel defects and dental caries in modern clinical examination.""",
    objectives=[
        "Explain the पाञ्चभौतिक स्वरूप of केश, दन्त and नख and its applied value.",
        "Explain their पितृज स्वभाव and relate it to inheritance.",
        "Describe their relation to अस्थि (as अस्थि, उपधातु, मल) with references.",
        "Describe प्राकृत and वैकृत स्वरूप — प्रकृति, सार, क्षय, प्रदोष and अरिष्ट signs.",
        "Describe modern structure, growth and development of hair, teeth and nails, and their examination as a diagnostic tool.",
    ],
    terms=[
        ("केश / लोम / श्मश्रु", "scalp hair / body hair / beard", "च. शा. ३/७"),
        ("दन्त / दशन / द्विज", "teeth ('twice-born')", "सु. शा. ५/२०, च. सू. १७/६७"),
        ("दन्तोलूखल", "tooth socket", "च. शा. ७/६"),
        ("नख", "nail", "च. शा. ७/६, सु. शा. ५/११"),
        ("पितृज", "derived from the father", "सु. शा. ३/३३"),
        ("पार्थिव", "earth-dominant", "च. शा. ७/१६"),
        ("उपधातु", "secondary tissue", "शा. सं. पू. ५/१७"),
        ("मल", "waste product of a धातु", "शा. सं. पू. ५/१५"),
        ("पलित / खालित्य", "greying / baldness", "च. वि. ८/९७"),
        ("अधिदन्त", "supernumerary tooth", "च. सू. २८/१६"),
        ("अरिष्ट", "fatal sign", "च. इ. १, ८"),
    ],
    core=f"""
### 4.1 पितृज स्वभाव
{shloka("su3", "३३", ["गर्भस्य केशश्मश्रुलोमास्थिनखदन्तसिरास्नायुधमनीरेतः प्रभृतीनि स्थिराणि पितृजानि"], "गर्भ के केश, श्मश्रु, लोम, अस्थि, नख, दन्त, सिरा, स्नायु, धमनी, रेतस् (शुक्र) आदि स्थिर भाव पितृज हैं।", part=True)}

{box("key", '''Applied value of पितृज: hair pattern, tooth form and nail form tend to run in families — the classical text puts the hard, stable parts on the father's side. Modern genetics gives both parents' genes to every tissue; patterns such as male-pattern baldness and some enamel / nail disorders are inherited. Present the पितृज idea as the classical explanation of heredity, not as a one-parent rule.''')}

### 4.2 पाञ्चभौतिक स्वरूप
{shloka("ca7", "१६", ["तत्र यद्विशेषतः स्थूलं स्थिरं मूर्तिमद्गुरुखरकठिनमङ्गं नखास्थिदन्तमांसचर्मवर्चःकेशश्मश्रुलोमकण्डरादि तत् पार्थिवं गन्धो घ्राणं च"], "शरीर में जो विशेष रूप से स्थूल, स्थिर, मूर्त, गुरु, खर और कठिन अङ्ग हैं — नख, अस्थि, दन्त, मांस, चर्म, मल, केश, श्मश्रु, लोम, कण्डरा आदि — वे पार्थिव हैं; गन्ध और घ्राण भी [पार्थिव हैं]।", part=True)}

Applied value: being पार्थिव, these parts are nourished by गुरु, स्थिर, पार्थिव आहार (dairy, sesame, grains — calcium- and protein-rich food) and wasted by excess रूक्ष, लघु and वात-वर्धक factors; their loss is a sign of deep (अस्थि-level) depletion.

### 4.3 Relation with अस्थि
{shloka("ca7", "६", ["द्वात्रिंशद्दन्ताः, द्वात्रिंशद्दन्तोलूखलानि, विंशतिर्नखाः"], "बत्तीस दाँत, बत्तीस दन्तोलूखल (दाँतों के गड्ढे) और बीस नख [चरक की अस्थि-गणना में हैं]।", part=True)}

{shloka("sg5", "१५", ["कफः पित्तं मलं खेषु प्रस्वेदो नखरोम च", "नेत्रविट् त्वक्षु च स्नेहो धातूनां क्रमशो मलाः"], "कफ, पित्त, खों (छिद्रों) का मल, पसीना, नख-रोम, नेत्र-मल और त्वचा की चिकनाई — ये क्रमशः [रस आदि] धातुओं के मल हैं। (नख-रोम = अस्थि का मल)")}

{shloka("sg5", "१६–१७", ["स्तन्यं रजश्च नारीणां काले भवति गच्छति", "शुद्धमांसभवः स्नेहः सा वसा परिकीर्त्तिता", "स्वेदो दन्तास्तथा केशास्तथैवौजश्च सप्तमम्", "इति धातुभवा ज्ञेया एते सप्तोपधातवः"], "स्त्रियों का स्तन्य और रज (आर्तव) — जो समय पर आते और जाते हैं; शुद्ध मांस से बनने वाला स्नेह — वसा; स्वेद, दन्त, केश और सातवाँ ओज — ये धातुओं से बने सात उपधातु जानने चाहिए।")}

| Structure | As अस्थि | As उपधातु | As मल | Other |
|---|---|---|---|---|
| दन्त | yes — 32 (सुश्रुत, चरक); रुचक type | yes (शार्ङ्गधर) | — | उलूखल सन्धि in दशन (सु. शा. ५/२७) |
| नख | yes — 20 (चरक only) | — | of अस्थि (नख-रोम, शार्ङ्गधर) | अग्रप्ररोह of कण्डरा (सु. शा. ५/११) |
| केश | — | yes (शार्ङ्गधर) | रोम as मल of अस्थि | count = सिरा-धमनी मुख (चरक) |

(Textbooks differ on whether केश is उपधातु of अस्थि or of मज्जा and on the exact upadhatu list — *disputed*; quote your source.)

{shloka("ca7", "१४", ["एकोनत्रिंशत्सहस्राणि नव च शतानि षट्पञ्चाशत्कानि सिराधमनीनामणुशः प्रविभज्यमानानां मुखाग्रपरिमाणं, तावन्ति चैव केशश्मश्रुलोमानीति।"], "सूक्ष्म रूप से विभाजित होने पर सिरा-धमनियों के मुखों का परिमाण उनतीस हज़ार नौ सौ छप्पन है, और उतने ही केश, श्मश्रु और लोम हैं।", part=True)}

### 4.4 प्राकृत स्वरूप — प्रकृति and सार
{shloka("vi8", "९७", ["क्षिप्रवलीपलितखालित्यदोषाः, प्रायो मृद्वल्पकपिलश्मश्रुलोमकेशाश्च"], "[पित्त-प्रकृति वालों में] झुर्रियाँ, बाल सफ़ेद होना और गंजापन जल्दी आते हैं, और प्रायः उनके श्मश्रु, लोम और केश मृदु, थोड़े और कपिल (भूरे) होते हैं।", part=True)}

{shloka("vi8", "९८", ["पारुष्यात्परुषकेशश्मश्रुरोमनखदशनवदनपाणिपादाः"], "[वात के] परुष गुण से वात-प्रकृति वालों के केश, श्मश्रु, रोम, नख, दाँत, मुख, हाथ और पैर खुरदुरे होते हैं।", part=True)}

{shloka("vi8", "१०७", ["स्थूलास्थिनखदन्ताश्चास्थिसाराः"], "जिनकी अस्थि, नख और दाँत स्थूल (पुष्ट) हों, वे अस्थिसार हैं।", part=True)}

| प्रकृति / सार | केश | दन्त | नख |
|---|---|---|---|
| वात | rough, dry, split ends (परुष) | rough, uneven | rough, cracked |
| पित्त | soft, scanty, tawny; early greying and baldness | (yellowish — textbook) | coppery-red, soft |
| कफ | thick, dark, glossy (textbook — from स्निग्ध / श्लक्ष्ण गुण) | white, firm | smooth, glossy |
| अस्थिसार | — | thick, strong | thick, strong |
| मेदसार | glossy (स्नेह in hair, nails, teeth — च. वि. ८/१०६) | glossy | glossy |

### 4.5 वैकृत स्वरूप — क्षय, प्रदोष and अरिष्ट
{shloka("cs17", "६७", ["केशलोमनखश्मश्रुद्विजप्रपतनं श्रमः|", "ज्ञेयमस्थिक्षये लिङ्गं सन्धिशैथिल्यमेव च||"], "केश, लोम, नख, श्मश्रु और दाँतों का गिरना, थकान और सन्धियों का ढीलापन — अस्थि-क्षय के लक्षण हैं।")}

{shloka("cs28", "१६", ["अध्यस्थिदन्तौ दन्तास्थिभेदशूलं विवर्णता । केशलोमनखश्मश्रुदोषाश्चास्थिप्रदोषजाः"], "अध्यस्थि, अधिदन्त, दाँत और अस्थि में फटने जैसी पीड़ा, विवर्णता तथा केश, लोम, नख और श्मश्रु के विकार — अस्थि-प्रदोषज रोग हैं।")}

{shloka("in8", "८–९", ["आयम्योत्पाटितान् केशान् यो नरो नावबुध्यते", "अनातुरो वा रोगी वा षड्रात्रं नातिवर्तते", "यस्य केशा निरभ्यङ्गा दृश्यन्तेऽभ्यक्तसन्निभाः", "उपरुद्धायुषं ज्ञात्वा तं धीरः परिवर्जयेत्"], "जो मनुष्य खींचकर उखाड़े गए बालों का अनुभव (पीड़ा) नहीं करता — चाहे स्वस्थ हो या रोगी — वह छः रातें पार नहीं करता। जिसके बाल बिना तेल लगाए भी तेल लगे जैसे दिखें, उसकी आयु रुकी हुई जानकर धीर वैद्य उसे [चिकित्सा हेतु] छोड़ दे।")}

{shloka("in1", "२१–२२", ["पुष्पाणि नखदन्तेषु पङ्को वा दन्तसंश्रितः", "चूर्णको वाऽपि दन्तेषु लक्षणं मरणस्य तत्", "ओष्ठयोः पादयोः पाण्योरक्ष्णोर्मूत्रपुरीषयोः", "नखेष्वपि च वैवर्ण्यमेतत् क्षीणबलेऽन्तकृत्"], "नखों और दाँतों पर पुष्प (सफ़ेद धब्बे), दाँतों पर कीचड़-सा मैल या चूर्ण-सा जमाव — यह मृत्यु का लक्षण है। होंठ, पैर, हाथ, आँख, मूत्र-पुरीष और नखों में भी विवर्णता — क्षीण-बल रोगी में यह अन्तकारी है।")}

{box("exam", '''Examination of केश-दन्त-नख as a diagnostic tool: look at **colour, lustre, texture, thickness, number / loss, shape, and attachment**. Classical uses: प्रकृति and सार परीक्षा (constitution and tissue quality), अस्थि-क्षय / प्रदोष (depletion and disease of bone), and अरिष्ट (prognosis). Modern uses: nutritional deficiency, systemic disease, poisoning (arsenic — Mees' lines), age estimation from teeth in forensic medicine.''')}""",
    infographic="""
```
            केश · दन्त · नख
   ┌────────────┼─────────────┐
 पितृज (स्थिर)   पार्थिव (गुरु, खर, कठिन)   अस्थि से सम्बन्ध
                                   ├─ दन्त = अस्थि (रुचक), उपधातु
                                   ├─ नख = अस्थि (चरक), कण्डरा-अग्रप्ररोह, अस्थि-मल
                                   └─ केश = उपधातु; रोम = अस्थि-मल
 प्राकृत: वात — परुष · पित्त — पलित/खालित्य, कपिल · अस्थिसार — स्थूल
 वैकृत: अस्थिक्षय — प्रपतन · अस्थिप्रदोष — अधिदन्त, केशनख दोष · अरिष्ट — पुष्प, पङ्क, चूर्णक
```""",
    clinical="""
**Hair:** keratinised structure from the hair follicle (epidermal down-growth; ectoderm). Parts: shaft, root, bulb with dermal papilla, arrector pili muscle, sebaceous gland. Layers of the shaft: cuticle, cortex (pigment), medulla. Growth ~0.3–0.4 mm/day (~1 cm/month). Cycle: anagen (2–7 years; ~85–90% of scalp hairs), catagen (2–3 weeks), telogen (~3 months); losing 50–100 scalp hairs a day is normal. Scalp has ~100,000 hairs; the whole body ~5 million follicles (estimates vary).
**Teeth:** deciduous **20** (formula i2 c1 m2 per quadrant); permanent **32** (I2 C1 PM2 M3 per quadrant). Eruption (approximate): deciduous — central incisors ~6 months, lateral incisors ~7–9 months, first molars ~12–16 months, canines ~16–20 months, second molars ~20–30 months; permanent — first molar ~6 years, central incisors 6–7, lateral incisors 7–8, premolars 10–12, canines 11–12 (lower 9–10), second molars 12–13, third molars 17–25. Structure: enamel (ectoderm; hardest tissue), dentine and pulp (neural-crest ectomesenchyme), cementum and periodontal ligament; tooth-socket joint = **gomphosis**.
**Nails:** hard keratin plates from the nail matrix (ectoderm). Parts: nail plate, nail bed, matrix, lunula, proximal fold with cuticle (eponychium), hyponychium. Fingernails grow ~3 mm/month (replaced in ~6 months); toenails ~1 mm/month (12–18 months).
**Examination signs:** **koilonychia** — iron-deficiency anaemia; **clubbing** — chronic lung disease, cyanotic heart disease, liver cirrhosis; **leukonychia** — hypoalbuminaemia; **Beau's lines** — past severe illness; **splinter haemorrhages** — infective endocarditis; **pitting** — psoriasis; **half-and-half nails** — chronic kidney disease; **Mees' lines** — arsenic poisoning. Hair: diffuse loss (telogen effluvium after illness, thyroid disease, iron deficiency), alopecia areata, premature greying, brittle hair in protein–energy malnutrition (flag sign in kwashiorkor). Teeth: caries, fluorosis (mottled enamel), Hutchinson's teeth (congenital syphilis), tetracycline staining.""",
    exam=dict(
        weight="Kesha-Danta-Nakha Sharir carries about 4 marks — MCQs and short notes only. पितृज nature, पार्थिव स्वरूप and diagnostic examination are the usual questions; dental formula and eruption dates come as MCQs.",
        long=["(Not asked as a long question in the NCISM blueprint.)"],
        short=["पाञ्चभौतिक and पितृज स्वरूप of केश-दन्त-नख", "Relation of केश-दन्त-नख with अस्थि", "Examination of nails as a diagnostic tool", "Dentition — deciduous and permanent"],
        viva=["Are दन्त पितृज or मातृज?", "Which महाभूत dominates नख?", "Which प्रकृति shows early greying?", "Nail sign of iron deficiency?", "How many deciduous teeth?", "Hardest tissue of the body?"],
    ),
    mistakes=[
        "Calling केश, दन्त, नख मातृज. They are **पितृज** (with अस्थि, सिरा, स्नायु, धमनी, शुक्र); मातृज are the soft parts.",
        "Writing that सुश्रुत counts nails among bones. Only **चरक** (20 नख); सुश्रुत's 300 includes the **32 teeth** but not nails.",
        "Treating the upadhatu / mala assignment as uniform. शार्ङ्गधर: दन्त, केश = उपधातु; नख-रोम = अस्थि-मल. Other texts differ — say whose view you write.",
    ],
    q=[
        ("सुश्रुत के अनुसार केश, नख, दन्त", ["पितृज", "मातृज", "रसज", "सात्म्यज"], 0, "सु. शा. ३/३३।"),
        ("चरक के अनुसार नख, अस्थि, दन्त, केश का प्रधान महाभूत", ["पृथ्वी", "जल", "तेज", "आकाश"], 0, "तत् पार्थिवम् — च. शा. ७/१६।"),
        ("शार्ङ्गधर के अनुसार अस्थि का मल", ["नख-रोम", "स्वेद", "कफ", "नेत्रविट्"], 0, "शा. सं. पू. ५/१५।"),
        ("पलित और खालित्य शीघ्र होना किस प्रकृति का लक्षण है?", ["पित्त", "वात", "कफ", "सम"], 0, "क्षिप्रवलीपलितखालित्यदोषाः — च. वि. ८/९७।"),
        ("Koilonychia सामान्यतः किसका संकेत है?", ["Iron-deficiency anaemia", "Infective endocarditis", "Psoriasis", "Arsenic poisoning"], 0, "Spoon-shaped nails."),
        ("Permanent teeth की संख्या", ["32", "20", "28", "36"], 0, "I2 C1 PM2 M3 × 4."),
    ],
))
