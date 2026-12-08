"""Sanskrit evam Ayurved Itihas (AyUG-SN-AI) Year 1 notes — data for 2026-12-ks-sanskrit-y1-notes.py.
AaptaKosha editorial, AI-drafted (Dec 2026); every shloka line is checked against a saved witness."""
from ks_sn_notes_lib import shloka, box

SN = []

# ------------------------------------------------------------------ Paper I unit 11 विशेषण-विशेष्य
SN.append(dict(
    cid="note.sanskrit.13-visheshana-visheshya", unit="y1-snai1-11", seed=0,
    title="Sanskrit, Chapter 13: विशेषण-विशेष्यम् (Adjective and the qualified noun)",
    unit_label="Paper I · Unit 11 — विशेषण-विशेष्यम्",
    glance="""
विशेषण (qualifier, adjective) describes or limits a word; विशेष्य (the qualified) is the noun it describes.
The core rule: a विशेषण takes the same लिङ्ग (gender), वचन (number) and विभक्ति (case) as its विशेष्य.
Ayurveda verses are full of such strings — रूक्षः शीतो लघुः… describes मारुतः; सस्नेहमुष्णं तीक्ष्णं… describes पित्तम्.
Spotting the विशेष्य first, then matching every adjective by ending, is the quickest way to translate a shloka correctly.
Numerals, pronouns and participles also act as विशेषण, with a few exceptions (e.g. विंशतिः keeps its own gender).""",
    objectives=[
        "Define विशेषण and विशेष्य and state the agreement rule (लिङ्ग, वचन, विभक्ति).",
        "Identify types of विशेषण — गुणवाचक, संख्यावाचक, सार्वनामिक, कृदन्त (participial).",
        "Find the विशेष्य of each adjective in Ayurveda shlokas.",
        "Distinguish attributive (उद्देश्य-विशेषण) and predicative (विधेय-विशेषण) use.",
        "Translate adjective-heavy shlokas into Hindi without changing their sense.",
    ],
    terms=[
        ("विशेषण", "qualifier, adjective", "this chapter"),
        ("विशेष्य", "the qualified noun", "this chapter"),
        ("लिङ्ग", "grammatical gender (पुं, स्त्री, नपुं)", "agreement"),
        ("वचन", "number (एक, द्वि, बहु)", "agreement"),
        ("विभक्ति", "case ending (प्रथमा…सप्तमी, सम्बोधन)", "agreement"),
        ("विधेय", "predicate", "predicative adjective"),
        ("कृदन्त", "word formed with a कृत् suffix, e.g. participle", "क्लान्ते, मतम्"),
        ("सर्वनाम", "pronoun, also used as adjective (सः, यः, अयम्)", "सार्वनामिक विशेषण"),
    ],
    core="\n\n".join([
        """### 4.1 The rule
A विशेषण agrees with its विशेष्य in **लिङ्ग, वचन and विभक्ति**. If the विशेष्य is पुंलिङ्ग प्रथमा एकवचन (मारुतः), every adjective describing it will also be पुंलिङ्ग प्रथमा एकवचन (रूक्षः, शीतः, लघुः). Many grammar books quote a short traditional maxim for this rule; learn it from your prescribed textbook (it is not quoted here because AaptaKosha has no saved source for it yet).""",
        box("key", "Find the noun → note its gender, number, case → every word with the same ending pattern that describes it is its विशेषण. Word order in verse does not matter; the endings do."),
        """### 4.2 Example 1 — पुंलिङ्ग: the गुण of वात""",
        shloka("cs1", "च. सू. १/५९", ["रूक्षः शीतो लघुः सूक्ष्मश्चलोऽथ विशदः खरः", "विपरीतगुणैर्द्रव्यैर्मारुतः संप्रशाम्यति"],
               "मारुत (वात) रूक्ष, शीत, लघु, सूक्ष्म, चल, विशद और खर है; वह विपरीत गुण वाले द्रव्यों से शान्त होता है।"),
        """| विशेषण | लिङ्ग-वचन-विभक्ति | विशेष्य |
|---|---|---|
| रूक्षः, शीतः (शीतो), लघुः, सूक्ष्मः, चलः, विशदः, खरः | पुं · एक · प्रथमा | मारुतः |
| विपरीतगुणैः | नपुं · बहु · तृतीया | द्रव्यैः |

Note the sandhi: शीतः → शीतो before a soft letter, सूक्ष्मः → सूक्ष्मश्च before च. Undo the sandhi before matching endings.""",
        """### 4.3 Example 2 — नपुंसकलिङ्ग: the गुण of पित्त""",
        shloka("cs1", "च. सू. १/६०", ["सस्नेहमुष्णं तीक्ष्णं च द्रवमम्लं सरं कटु", "विपरीतगुणैः पित्तं द्रव्यैराशु प्रशाम्यति"],
               "पित्त स्नेहयुक्त, उष्ण, तीक्ष्ण, द्रव, अम्ल, सर और कटु है; वह विपरीत गुण वाले द्रव्यों से शीघ्र शान्त होता है।"),
        """सस्नेहम्, उष्णम्, तीक्ष्णम्, द्रवम्, अम्लम्, सरम्, कटु — all नपुं · एक · प्रथमा, agreeing with **पित्तम्**. कटु is a उकारान्त adjective, so its neuter form is कटु (no म्) — don't mistake it for a different case.""",
        """### 4.4 Example 3 — the same idea in ओजस्""",
        shloka("sgp5", "शा. पू. ५/१८", ["ओजः सर्वशरीरस्थं शीतं स्निग्धं स्थिरं मतम्", "सोमात्मकं शरीरस्य बलपुष्टिकरं मतम्"],
               "ओज पूरे शरीर में रहने वाला, शीत, स्निग्ध और स्थिर माना गया है; वह सोमात्मक है और शरीर के बल और पुष्टि को करने वाला माना गया है।"),
        """ओजस् is a सकारान्त **neuter** noun, so सर्वशरीरस्थम्, शीतम्, स्निग्धम्, स्थिरम्, सोमात्मकम्, बलपुष्टिकरम् are neuter. **मतम्** (participle of मन्, 'is considered') is a विधेय-विशेषण (predicative): it completes the statement rather than describing the noun.""",
        """### 4.5 Example 4 — a हल-looking trap: masculine accusative""",
        shloka("cs1", "च. सू. १/२४", ["हेतुलिङ्गौषधज्ञानं स्वस्थातुरपरायणम्", "त्रिसूत्रं शाश्वतं पुण्यं बुबुधे यं पितामहः"],
               "पितामह (ब्रह्मा) ने जिस [आयुर्वेद] को हेतु-लिङ्ग-औषध के ज्ञान वाला, स्वस्थ और आतुर का परम आश्रय, त्रिसूत्र, शाश्वत और पुण्य जाना।"),
        """त्रिसूत्रम्, शाश्वतम्, पुण्यम् look neuter, but their विशेष्य is **यम्** (masc. accusative, referring to आयुर्वेदम्, a masculine noun). In पुंलिङ्ग द्वितीया एकवचन the ending is also -म्. Always check the विशेष्य before deciding the gender.""",
        """### 4.6 Example 5 — स्त्रीलिङ्ग and participial adjectives""",
        shloka("cs21", "च. सू. २१/५८", ["तमोभवा श्लेष्मसमुद्भवा च मनःशरीरश्रमसम्भवा च।", "आगन्तुकी व्याध्यनुवर्तिनी च रात्रिस्वभावप्रभवा च निद्रा॥"],
               "निद्रा तम से उत्पन्न, श्लेष्मा से उत्पन्न, मन और शरीर के श्रम से उत्पन्न, आगन्तुकी, व्याधि के साथ आने वाली और रात्रि-स्वभाव से उत्पन्न [— इस प्रकार सात तरह की] है।"),
        """All six adjectives are स्त्री · एक · प्रथमा like **निद्रा**: आकारान्त (-भवा, -समुद्भवा, -सम्भवा, -प्रभवा) and ईकारान्त (आगन्तुकी, अनुवर्तिनी).""",
        shloka("cs21", "च. सू. २१/३५", ["यदा तु मनसि क्लान्ते कर्मात्मानः क्लमान्विताः।", "विषयेभ्यो निवर्तन्ते तदा स्वपिति मानवः॥"],
               "जब मन थक जाता है और इन्द्रियाँ थकान से युक्त होकर विषयों से हट जाती हैं, तब मनुष्य सोता है।"),
        """- **क्लान्ते** (participle, नपुं · एक · सप्तमी) qualifies **मनसि** — a सति-सप्तमी (locative absolute): "when the mind is tired".
- **क्लमान्विताः** (पुं · बहु · प्रथमा) qualifies **कर्मात्मानः**.""",
        """### 4.7 Example 6 — numerals""",
        shloka("ah1", "अ. हृ. सू. १/१८", ["गुरुमन्दहिमस्निग्धश्लक्ष्णसान्द्रमृदुस्थिराः|", "गुणाः ससूक्ष्मविशदा विंशतिः सविपर्ययाः|"],
               "गुरु, मन्द, हिम, स्निग्ध, श्लक्ष्ण, सान्द्र, मृदु, स्थिर, सूक्ष्म और विशद — ये अपने विपरीतों सहित बीस गुण हैं।"),
        """The long compound ending in -स्थिराः, and ससूक्ष्मविशदाः (→ विशदा before a soft letter), सविपर्ययाः are पुं · बहु · प्रथमा like **गुणाः**. But **विंशतिः** is a numeral noun (स्त्री · एक) and keeps its own gender and number — numerals from एकोनविंशति upward do not agree like ordinary adjectives.""",
        """### 4.8 Types of विशेषण (summary)
| Type | Example from Ayurveda | Agrees? |
|---|---|---|
| गुणवाचक (quality) | रूक्षः मारुतः; उष्णं पित्तम् | yes, fully |
| संख्यावाचक (number) | त्रयः दोषाः; सप्त धातवः; विंशतिः गुणाः | 1–4 agree in gender; 5–19 not in gender; 20+ are nouns |
| सार्वनामिक (pronoun) | यः पुरुषः; तत् द्रव्यम् | yes |
| कृदन्त (participle) | मनसि क्लान्ते; मतम् | yes |
| समास-विशेषण (bahuvrihi) | सस्नेहम्; रात्रिस्वभावप्रभवा | yes (takes the gender of what it describes) |""",
        box("mem", "**Noun first, then L-V-V** (लिङ्ग, वचन, विभक्ति). If the ending matches and the meaning fits, it's the विशेषण."),
    ]),
    infographic="""
```
      विशेष्य (noun)  ─── decides ───►  लिङ्ग · वचन · विभक्ति
           │                                   │
     मारुतः (पुं·एक·प्र)            रूक्षः शीतः लघुः … (same)
     पित्तम्  (नपुं·एक·प्र)          उष्णम् तीक्ष्णम् … कटु (same)
     निद्रा   (स्त्री·एक·प्र)        तमोभवा … आगन्तुकी (same)
     exception: विंशतिः गुणाः — numeral keeps its own gender
```""",
    clinical="""
**Why this matters in practice**: a single mismatched adjective changes a drug or dosha description. Reading उष्णम् with पित्तम् (not with the next noun) or शीतम् with ओजः decides the therapeutic logic (विपरीत गुण चिकित्सा). Correct parsing is the basis of faithful अनुवाद and of reading prescriptions in classical texts.""",
    exam=dict(
        weight="Usually 5 marks: define विशेषण-विशेष्य with the rule and give 4–5 examples, or 'identify the विशेष्य' in a given shloka.",
        long=["Explain विशेषण-विशेष्य सम्बन्ध with the rule of agreement and examples from Ayurveda texts."],
        short=["Types of विशेषण", "विधेय-विशेषण", "Agreement of संख्यावाचक विशेषण"],
        viva=["In 'रूक्षः शीतो लघुः…', what is the विशेष्य?", "Why is त्रिसूत्रं masculine in च. सू. १/२४?",
              "Does विंशतिः agree in gender with गुणाः?"]),
    mistakes=[
        "Deciding gender from the -म् ending alone. -म् is both नपुं प्रथमा/द्वितीया and पुं द्वितीया; check the विशेष्य.",
        "Matching an adjective to the nearest noun. In verse, word order is free; match by ending and sense.",
        "Treating every numeral as an agreeing adjective. From twenty upward numerals are nouns with their own gender.",
    ],
    q=[
        ("'रूक्षः शीतो लघुः…' (च. सू. १/५९) का विशेष्य", ["मारुतः", "द्रव्यैः", "गुणैः", "शीतः"], 0, "पुं·एक·प्रथमा — मारुतः"),
        ("विशेषण किसमें विशेष्य के समान होता है?", ["लिङ्ग, वचन, विभक्ति", "केवल लिङ्ग", "केवल विभक्ति", "धातु और लकार"], 0, "agreement rule"),
        ("'ओजः … शीतं स्निग्धं स्थिरं मतम्' में विशेषणों का लिङ्ग", ["नपुंसक", "पुंलिङ्ग", "स्त्रीलिङ्ग", "अव्यय"], 0, "ओजस् नपुं — शा. पू. ५/१८"),
        ("'मनसि क्लान्ते' में क्लान्ते की विभक्ति", ["सप्तमी", "प्रथमा", "चतुर्थी", "षष्ठी"], 0, "सति-सप्तमी — च. सू. २१/३५"),
    ],
))

# ------------------------------------------------------------------ Paper II part B Ayurved Itihas
SN.append(dict(
    cid="note.sanskrit.paper-2.part-b.01-ayurveda-itihas", unit="y1-snai2-b", seed=2,
    title="Sanskrit Paper II, Part B, Chapter 1: आयुर्वेद इतिहास (History of Ayurveda)",
    unit_label="Paper II · Part B — Ayurved Itihas",
    glance="""
आयुर्वेद is called an उपाङ्ग (subsidiary limb) of the अथर्ववेद; its tradition traces knowledge from ब्रह्मा through दक्ष प्रजापति, the अश्विनीकुमार and इन्द्र to the sages (आत्रेय and धन्वन्तरि schools).
**Vedic period** (roughly 1500–500 BCE, dates disputed): medicinal hymns, herbs, healing deities, especially in the अथर्ववेद.
**Samhita period** (roughly 1000 BCE–500 CE for composition and redaction, disputed): चरक (कायचिकित्सा), सुश्रुत (शल्य), काश्यप (कौमारभृत्य), भेल.
**Sangraha and commentary period** (c. 500–1500 CE): वाग्भट, माधव, चक्रपाणि, डल्हण, शार्ङ्गधर; then रसशास्त्र and भावप्रकाश (16th c.).
**Modern period**: colleges, committees, councils (CCIM 1971 → NCISM 2021), CCRAS (1978), the AYUSH department (1995/2003) and Ministry of Ayush (2014).""",
    objectives=[
        "Describe the mythological lineage (आयुर्वेद अवतरण) of the आत्रेय and धन्वन्तरि schools with shlokas.",
        "Outline Ayurveda in the Vedic period.",
        "Give the authors, periods and contributions of the major संहिता and संग्रह ग्रन्थ, marking disputed dates.",
        "Describe the medieval period — commentators, रसशास्त्र and निघण्टु.",
        "Describe modern Ayurveda — committees, regulators (CCIM, NCISM), research councils (CCRAS), Ministry of Ayush and national institutes.",
    ],
    terms=[
        ("इतिहास", "history", "this chapter"),
        ("अवतरण", "descent (of Ayurveda from the gods to humans)", "च. सू. १/३–५; सु. सू. १/२०"),
        ("उपाङ्ग", "subsidiary limb (of a वेद)", "सु. सू. १/६"),
        ("अष्टाङ्ग", "eight branches of Ayurveda", "सु. सू. १/७"),
        ("संहिता", "compiled treatise", "चरक, सुश्रुत, काश्यप"),
        ("प्रतिसंस्कार", "revision and redaction of an earlier text", "चरक on अग्निवेश तन्त्र"),
        ("संग्रह", "compendium", "अष्टाङ्ग संग्रह / हृदय"),
        ("टीका / व्याख्या", "commentary", "चक्रपाणि, डल्हण, अरुणदत्त"),
        ("निघण्टु", "lexicon of drugs", "भावप्रकाश निघण्टु"),
    ],
    core="\n\n".join([
        """### 4.1 Origin and the two lineages
**आत्रेय सम्प्रदाय (physicians):** ब्रह्मा → दक्ष प्रजापति → अश्विनीकुमार → इन्द्र → भरद्वाज → the sages, and through पुनर्वसु आत्रेय to his six disciples.""",
        shloka("cs1", "च. सू. १/४–५", ["ब्रह्मणा हि यथाप्रोक्तमायुर्वेदं प्रजापतिः", "जग्राह निखिलेनादावश्विनौ तु पुनस्ततः",
                                       "अश्विभ्यां भगवाञ्छक्रः प्रतिपेदे ह केवलम्", "ऋषिप्रोक्तो भरद्वाजस्तस्माच्छक्रमुपागमत्"],
               "ब्रह्मा ने जैसा कहा था, उस आयुर्वेद को पहले प्रजापति ने पूरा-पूरा ग्रहण किया, फिर उनसे अश्विनीकुमारों ने। अश्विनीकुमारों से भगवान् शक्र (इन्द्र) ने उसे सम्पूर्ण प्राप्त किया; ऋषियों के कहने पर भरद्वाज उन शक्र के पास गए।"),
        shloka("cs1", "च. सू. १/३०–३१", ["अथ मैत्रीपरः पुण्यमायुर्वेदं पुनर्वसुः", "शिष्येभ्यो दत्तवान् षड्भ्यः सर्वभूतानुकम्पया",
                                         "अग्निवेशश्च भेलश्च जतूकर्णः पराशरः", "हारीतः क्षारपाणिश्च जगृहुस्तन्मुनेर्वचः"],
               "तब मैत्री में तत्पर पुनर्वसु ने सब प्राणियों पर अनुकम्पा से पुण्य आयुर्वेद अपने छह शिष्यों को दिया — अग्निवेश, भेल, जतूकर्ण, पराशर, हारीत और क्षारपाणि ने उस मुनि का वचन ग्रहण किया।"),
        """**धन्वन्तरि सम्प्रदाय (surgeons):** ब्रह्मा → प्रजापति → अश्विनीकुमार → इन्द्र → धन्वन्तरि (as काशिराज दिवोदास) → सुश्रुत and fellow pupils.""",
        shloka("ss1", "सु. सू. १/२०–२१", ["ब्रह्मा प्रोवाच ततः प्रजापतिरधिजगे तस्मादश्विनौ अश्विभ्यामिन्द्रः इन्द्रादहं मया त्विह प्रदेयमर्थिभ्यः प्रजाहितहेतोः",
                                         "अहं हि धन्वन्तरिरादिदेवो जरारुजामृत्युहरोऽमराणाम्", "शल्याङ्गमङ्गैरपरैरुपेतं प्राप्तोऽस्मि गां भूय इहोपदेष्टुम्"],
               "ब्रह्मा ने [आयुर्वेद] कहा, उनसे प्रजापति ने सीखा, उनसे अश्विनीकुमारों ने, अश्विनीकुमारों से इन्द्र ने, इन्द्र से मैंने; और मुझे यहाँ प्रजा के हित के लिए इसे चाहने वालों को देना है। मैं ही आदिदेव धन्वन्तरि हूँ, जिसने देवताओं के जरा, रोग और मृत्यु को हरा; शल्य प्रधान और अन्य अङ्गों से युक्त [आयुर्वेद] का फिर से यहाँ उपदेश देने के लिए मैं पृथ्वी पर आया हूँ।"),
        shloka("ss1", "सु. सू. १/६", ["इह खल्वायुर्वेदं नामोपाङ्गमथर्ववेदस्यानुत्पाद्यैव प्रजाः श्लोकशतसहस्रमध्यायसहस्रं च कृतवान् स्वयम्भूः"],
               "आयुर्वेद अथर्ववेद का उपाङ्ग है; प्रजा की उत्पत्ति से पहले ही स्वयम्भू (ब्रह्मा) ने इसे एक लाख श्लोकों और एक हज़ार अध्यायों में बनाया।", part=True),
        shloka("ss1", "सु. सू. १/७", ["शल्यं शालाक्यं कायचिकित्सा भूतविद्या कौमारभृत्यम् अगदतन्त्रं रसायनतन्त्रं वाजीकरणतन्त्रमिति"],
               "शल्य, शालाक्य, कायचिकित्सा, भूतविद्या, कौमारभृत्य, अगदतन्त्र, रसायनतन्त्र और वाजीकरणतन्त्र — [ये आठ अङ्ग हैं]।", part=True),
        box("key", "Two schools, one source: आत्रेय (medicine, through अग्निवेश → चरक) and धन्वन्तरि (surgery, through सुश्रुत). Both trace back to ब्रह्मा; सुश्रुत adds that Ayurveda is the उपाङ्ग of अथर्ववेद."),
        """### 4.2 Vedic period (dates approximate and disputed)
| Text | Approx. period (disputed) | Ayurveda-related content |
|---|---|---|
| ऋग्वेद | c. 1500–1200 BCE | अश्विनीकुमार as healers; ओषधि सूक्त (praise of plants); सोम |
| यजुर्वेद | c. 1200–800 BCE | anatomy-related terms, ओषधि references |
| अथर्ववेद | c. 1200–800 BCE | most medical: fever (तक्मन्), कृमि, wounds, herbs, charms; basis for the उपाङ्ग claim |
| उपनिषद, ब्राह्मण | c. 800–500 BCE | प्राण, अन्न, पञ्चभूत ideas; early anatomy (bones counted in शतपथ ब्राह्मण) |

Dates of the वेद differ widely between scholars (some place the ऋग्वेद much earlier); in exams, write "approximately" and name the period, not a single year.""",
        """### 4.3 Samhita period
| Text | Author / redactor | Period (approx., disputed) | Notes |
|---|---|---|---|
| चरक संहिता | अग्निवेश (original तन्त्र) → चरक (प्रतिसंस्कार) → दृढबल (completed) | चरक c. 2nd c. BCE–2nd c. CE; दृढबल c. 4th–5th c. CE | 8 स्थान, 120 अध्याय; दृढबल added 17 चिकित्सा chapters, कल्प and सिद्धि स्थान |
| सुश्रुत संहिता | सुश्रुत (pupil of दिवोदास धन्वन्तरि); redaction often linked to नागार्जुन | core c. 1st millennium BCE; present form c. 3rd–4th c. CE | 6 स्थान incl. उत्तरतन्त्र, 186 अध्याय; surgery, 8 शस्त्रकर्म, यन्त्र-शस्त्र, rhinoplasty |
| काश्यप संहिता | वृद्ध जीवक (teaching of मारीच कश्यप), revised by वात्स्य | uncertain | कौमारभृत्य; fragmentary manuscript from Nepal |
| भेल संहिता | भेल (co-pupil of अग्निवेश) | uncertain | incomplete single manuscript (Thanjavur) |

**Buddhist period** (c. 6th c. BCE onward): जीवक कौमारभृत्य, physician to the Buddha; monastic hospitals; अशोक's Rock Edict II records medical care for humans and animals and planting of medicinal herbs (3rd c. BCE). Universities of तक्षशिला and नालन्दा taught medicine.""",
        """### 4.4 Sangraha and commentary period (c. 500–1500 CE)
| Author | Work | Period (approx.) |
|---|---|---|
| वाग्भट | अष्टाङ्ग संग्रह, अष्टाङ्ग हृदय | c. 6th–7th c. CE (whether one or two वाग्भट is debated) |
| माधवकर | माधव निदान (रोगविनिश्चय) | c. 7th–8th c. CE |
| चक्रपाणिदत्त | आयुर्वेददीपिका (चरक टीका), चक्रदत्त | 11th c. CE |
| डल्हण | निबन्धसंग्रह (सुश्रुत टीका) | 12th c. CE |
| अरुणदत्त, हेमाद्रि | सर्वाङ्गसुन्दरा, आयुर्वेदरसायन (हृदय टीका) | 13th c. CE |
| शार्ङ्गधर | शार्ङ्गधर संहिता (नाडी परीक्षा, कल्पना) | c. 13th–14th c. CE |

**Medieval period** (c. 8th–17th c.): rise of रसशास्त्र (पारद, धातु भस्म; रसरत्नसमुच्चय c. 13th c.), निघण्टु literature (धन्वन्तरि, राज, मदनपाल), and भावमिश्र's भावप्रकाश (16th c.) with new diseases such as फिरङ्ग; योगरत्नाकर (c. 17th c.). Arabic–Persian (Unani) contact and translation of Indian texts into Arabic.""",
        """### 4.5 Modern period (verified dates from government sources, Dec 2026)
| Year | Milestone |
|---|---|
| 1946–48 | Chopra Committee on indigenous systems (Col. R. N. Chopra) recommends integration and training |
| 1969 | Central Council for Research in Indian Medicine and Homoeopathy (CCRIMH) set up |
| 1970 | Indian Medicine Central Council Act; CCIM regulates Ayurveda education |
| 30 Mar 1978 | CCRIMH split; Central Council for Research in Ayurveda and Siddha (CCRAS) registered (renamed Central Council for Research in Ayurvedic Sciences in 2011) |
| Mar 1995 | Department of Indian Systems of Medicine and Homoeopathy (ISM&H) in the Health Ministry |
| Nov 2003 | Renamed Department of AYUSH |
| 9 Nov 2014 | Ministry of AYUSH created (renamed Ministry of Ayush, 13 Apr 2021) |
| 2016 | First Ayurveda Day (on धन्वन्तरि जयन्ती / धनतेरस) |
| 21 Sep 2020 | NCISM Act, 2020 notified |
| 11 Jun 2021 | IMCC Act repealed; NCISM and its four autonomous boards constituted |
| 2025 onward | Ayurveda Day fixed on 23 September every year (gazette, March 2025) |

**Institutions to know**: National Institute of Ayurveda, Jaipur (1976); Gujarat Ayurved University, Jamnagar (1967) and ITRA Jamnagar (Institution of National Importance, 2020); All India Institute of Ayurveda, New Delhi (2017); Pharmacopoeia Commission for Indian Medicine & Homoeopathy (PCIM&H, Ghaziabad); WHO Global Centre for Traditional Medicine, Jamnagar (2022). See also the Dravyaguna note on NMPB, CCRAS and the API.""",
        box("mem", "**Modern chain:** Chopra '46 → CCRIMH '69 → CCIM '70 → CCRAS '78 → ISM&H '95 → AYUSH '03 → Ministry '14 → NCISM '21 → Ayurveda Day 23 Sept ('25)."),
    ]),
    infographic="""
```
 ब्रह्मा → दक्ष प्रजापति → अश्विनीकुमार → इन्द्र ─┬─► भरद्वाज → पुनर्वसु आत्रेय → अग्निवेश … → चरक → दृढबल
                                              └─► धन्वन्तरि (दिवोदास) → सुश्रुत
 Vedic (अथर्ववेद) ─► Samhita (चरक, सुश्रुत, काश्यप, भेल) ─► Sangraha (वाग्भट, माधव) ─►
 Commentary (चक्रपाणि, डल्हण, अरुणदत्त) ─► Medieval (रस, निघण्टु, भावप्रकाश) ─► Modern (CCIM/NCISM, CCRAS, Ministry of Ayush)
```""",
    clinical="""
**Why history matters for a physician**: knowing which text a rule comes from (चरक vs सुश्रुत vs वाग्भट) explains why textbooks give different counts (e.g. 6 vs 7 skin layers) and why later works add diseases (फिरङ्ग in भावप्रकाश) or drugs (रस-औषध).
**Regulation today**: practice and education are governed by NCISM regulations; drug standards by the Ayurvedic Pharmacopoeia of India (PCIM&H) and the Drugs and Cosmetics Act; evidence generation by CCRAS. Check current regulations on the NCISM and Ministry of Ayush websites.""",
    exam=dict(
        weight="Itihas carries short notes (5 marks each) on authors and texts, and one long answer on a period or lineage; dates are asked as 'approximate period'.",
        long=["Describe आयुर्वेद अवतरण according to चरक and सुश्रुत.",
              "Write the history of Ayurveda in the Samhita period with the contributions of चरक and सुश्रुत.",
              "Describe the development of Ayurveda after independence, with regulatory and research bodies."],
        short=["Contributions of वाग्भट", "चक्रपाणिदत्त", "NCISM", "CCRAS", "Ayurveda in the अथर्ववेद", "Contributions of दृढबल"],
        viva=["Who completed चरक संहिता?", "Of which वेद is Ayurveda an उपाङ्ग?", "When was NCISM constituted?",
              "Name the six disciples of पुनर्वसु आत्रेय."]),
    mistakes=[
        "Giving one exact year for चरक or सुश्रुत. Their dates are disputed — write an approximate period and say so.",
        "Saying चरक wrote the original text. अग्निवेश wrote the तन्त्र; चरक revised it; दृढबल completed it.",
        "Mixing CCIM and NCISM. CCIM (from the 1970 Act) was dissolved on 11 June 2021 when NCISM was constituted.",
    ],
    q=[
        ("आयुर्वेद किस वेद का उपाङ्ग है?", ["अथर्ववेद", "ऋग्वेद", "सामवेद", "यजुर्वेद"], 0, "सु. सू. १/६"),
        ("पुनर्वसु आत्रेय के छह शिष्यों में नहीं", ["सुश्रुत", "अग्निवेश", "भेल", "क्षारपाणि"], 0, "च. सू. १/३१"),
        ("NCISM कब गठित हुआ?", ["११ जून २०२१", "९ नवम्बर २०१४", "१९७०", "३० मार्च १९७८"], 0, "ncismindia.org"),
        ("चरक संहिता को पूर्ण करने वाले", ["दृढबल", "चक्रपाणि", "वाग्भट", "डल्हण"], 0, "दृढबल added 17 चिकित्सा chapters, कल्प, सिद्धि"),
    ],
))
