#!/usr/bin/env python3
"""AyUG-DG: Bhavaprakasha Nighantu overview note + MCQ set of 10.

Shlokas are quoted verbatim (whitespace only) from the Bhavaprakasha Nighantu chapters
built by 2026-12-bhavaprakasha-nighantu.py (Sanskrit Wikisource rev. 321662), with
their AaptaKosha Hindi अनुवाद. Everything else is AaptaKosha editorial, AI-drafted Dec 2026.
Run after 2026-12-bhavaprakasha-nighantu.py.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data")
CH = {n: json.load(open(os.path.join(DATA, "samhita", "bhavaprakasha", f"bhavaprakasha.nighantu.0{n}.json"), encoding="utf8")) for n in (1, 2, 3)}
VNAME = {1: "हरीतक्यादि वर्ग", 2: "कर्पूरादि वर्ग", 3: "गुडूच्यादि वर्ग"}
DIG = str.maketrans("0123456789", "०१२३४५६७८९")
NOTE_ID = "note.dg.bp-01-bhavaprakasha-nighantu-parichaya"
SET_ID = "dg.bhavaprakasha-nighantu.set-1"


def shloka(ch, labels):
    vs = {v["label"]: v for v in CH[ch]["verses"]}
    labels = [str(l) for l in (labels if isinstance(labels, list) else [labels])]
    rng = labels[0] if len(labels) == 1 else f"{labels[0]}–{labels[-1]}"
    ref = f"भा. प्र. नि., {VNAME[ch]} {rng.translate(DIG)}"
    sa = "\n>\n".join("> " + " ".join(vs[l]["sanskrit"].split("\n")) for l in labels)
    an = " ".join(vs[l]["anuvad_hi"] for l in labels)
    return f"> 📜 **SHLOKA** — {ref}\n>\n{sa}\n>\n> **अनुवाद:** {an}\n"


BODY = f"""# Dravyaguna, Bhavaprakasha Nighantu: भावप्रकाश निघण्टु — परिचय और प्रमुख वर्ग (introduction and key vargas)

**NCISM subject:** AyUG-DG — Dravyaguna Vijnana · Second Professional BAMS
**Syllabus link:** Paper I · Unit 13 (Nomenclature of dravya as per Nighantu) · Paper II (dravya, the reference nighantu for गुण-कर्म and पर्याय)

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from the भावप्रकाश निघण्टु chapters in this app (Sanskrit Wikisource rev. 321662, cross-checked with GRETIL); the Hindi अनुवाद and everything else is AaptaKosha's own writing. For academic study only, not self-treatment.

## 1. At a glance

भावप्रकाश (Bhavaprakasha) is a 16th-century compendium by भावमिश्र (Bhavamishra), counted with माधवनिदान and शार्ङ्गधरसंहिता as the लघुत्रयी (three lesser classics).
Its निघण्टु (drug lexicon) section in the पूर्वखण्ड (first part) is the standard Dravyaguna reference: पर्याय (synonyms), रस-गुण-वीर्य-विपाक, कर्म and uses of herbs, minerals and foods in 23 वर्ग (chapters).
हरीतक्यादि, कर्पूरादि and गुडूच्यादि वर्ग hold most of the high-yield drugs — त्रिफला, त्रिकटु, पञ्चकोल, अष्टवर्ग, लवण-पञ्चक, गुग्गुलु, चातुर्जातक, दशमूल, जीवनीय गण.
It records new drugs and diseases of its time, e.g. फिरङ्ग (syphilis) and अहिफेन (opium).
The full Sanskrit with Hindi अनुवाद of वर्ग 1–2 and the first 104 verses of वर्ग 3 is in the Samhita library.

## 2. Learning objectives

1. State the author, period and structure of भावप्रकाश and place its निघण्टु in the history of nighantus.
2. List the 23 वर्ग of भावप्रकाश निघण्टु in order.
3. Quote and explain the key verses on हरीतकी, आमलकी, त्रिफला, त्रिकटु, पञ्चकोल, गुग्गुलु, चातुर्जातक, पञ्चमूल-दशमूल and जीवनीय गण.
4. Use भावप्रकाश पर्याय and गुण-कर्म when writing Paper II drug monographs.

## 3. Sanskrit terms

| Term | Meaning | Where it is used |
|---|---|---|
| निघण्टु | drug lexicon | post-samhita literature |
| वर्ग | chapter / group of drugs | arrangement of a nighantu |
| पर्याय | synonym | every drug entry |
| जाति | variety, type | e.g. सात जातियाँ of हरीतकी |
| अनुपान | vehicle taken with a drug | हरीतकी with लवण, शर्करा, घृत, गुड |
| प्रतिनिधि | substitute | अष्टवर्ग substitutes |
| लघुत्रयी | the three lesser classics | माधवनिदान, शार्ङ्गधर, भावप्रकाश |
| फिरङ्ग | syphilis ("Firangi disease") | first described by भावमिश्र |

## 4. Core content

### 4.1 Author, period, structure

- **Author:** भावमिश्र, son of लटकन मिश्र — every वर्ग colophon reads "इति श्रीमिश्रलटकन तनय श्रीमिश्रभाव विरचिते भावप्रकाशे …".
- **Period:** 16th century CE (textbooks give c. 1550–1600 CE).
- **Parts:** पूर्वखण्ड (basics, सृष्टि, शरीर, दिनचर्या, the निघण्टु in the मिश्रप्रकरण, परिभाषा and पञ्चकर्म), मध्यखण्ड (चिकित्सा, ज्वर onward), उत्तरखण्ड (रसायन, वाजीकरण).
- **Place in history:** after धन्वन्तरि, सोढल, मदनपाल and कैयदेव निघण्टु; before राज निघण्टु is finalised and शालिग्राम निघण्टु (see Note 11 on nighantus).

### 4.2 The 23 वर्ग (order as in the text)

| No. | वर्ग | Typical content |
|---|---|---|
| 1 | हरीतक्यादि | हरीतकी, त्रिफला, कटु द्रव्य, अष्टवर्ग, लवण, क्षार |
| 2 | कर्पूरादि | सुगन्धित द्रव्य: कर्पूर, कस्तूरी, चन्दन, गुग्गुलु, एला, कुङ्कुम |
| 3 | गुडूच्यादि | गुडूची, पञ्चमूल, दशमूल, एरण्ड, अर्क, निम्ब, and many more herbs |
| 4 | पुष्प | flowers (कमल, मालती …) |
| 5 | वटादि | क्षीरी वृक्ष (वट, अश्वत्थ …) |
| 6 | आम्रादिफल | fruits |
| 7 | धातु-उपधातु-रस-उपरस-रत्न-उपरत्न-विष-उपविष | minerals, metals, gems, poisons |
| 8 | धान्य | cereals and pulses |
| 9 | शाक | vegetables |
| 10 | मांस | meats |
| 11 | कृतान्न | prepared foods |
| 12 | वारि | water |
| 13 | दुग्ध | milk |
| 14 | दधि | curd |
| 15 | तक्र | buttermilk |
| 16 | नवनीत | butter |
| 17 | घृत | ghee |
| 18 | मूत्र | urines |
| 19 | तैल | oils |
| 20 | सन्धान | fermented preparations |
| 21 | मधु | honey |
| 22 | इक्षु | sugarcane products |
| 23 | अनेकार्थ | words with many meanings |

> 🧠 **MEMORY**
>
> First three वर्ग = "**ह-क-गु**" (हरीतकी, कर्पूर, गुडूची): plants first, then flowers–trees–fruits, then minerals, then the food groups from धान्य to इक्षु, and अनेकार्थ last.

### 4.3 हरीतक्यादि वर्ग — हरीतकी

{shloka(1, 5)}
{shloka(1, 8)}
{shloka(1, 19)}
{shloka(1, 23)}
{shloka(1, 30)}
{shloka(1, 33)}
{shloka(1, 34)}
{shloka(1, 35)}
> 🔑 **KEY**
>
> हरीतकी: पञ्चरस (==अलवण==), कषाय प्रधान, उष्ण वीर्य, ==मधुर विपाक==, रसायन. Seven जाति — विजया (best overall), रोहिणी (व्रण), पूतना (प्रलेप), अमृता (शोधन), अभया (अक्षिरोग), जीवन्ती (सर्वरोग), चेतकी (चूर्ण, सुखविरेचन). ऋतु-हरीतकी from वर्षा: सैन्धव, शर्करा, शुण्ठी, पिप्पली, मधु, गुड.

### 4.4 आमलकी, त्रिफला, त्रिकटु, पञ्चकोल

{shloka(1, 40)}
{shloka(1, 42)}
{shloka(1, 62)}
{shloka(1, 72)}
{shloka(1, 108)}
### 4.5 कर्पूरादि वर्ग — गुग्गुलु and चातुर्जातक

{shloka(2, 41)}
{shloka(2, 72)}
> ⚠️ **MISTAKE**
>
> त्रिजातक = त्वक् + एला + पत्रक; ==नागकेशर== added makes चातुर्जातक. Do not put लवङ्ग or जातीफल in either.

### 4.6 गुडूच्यादि वर्ग — गुडूची, पञ्चमूल, दशमूल, जीवनीय

{shloka(3, 8)}
{shloka(3, 29)}
{shloka(3, 47)}
{shloka(3, 49)}
{shloka(3, 57)}
## 5. Infographic — high-yield drugs of the first three वर्ग (AaptaKosha editorial table)

Botanical names and families as on the AaptaKosha Dravya cards (API / current accepted names). The Dravya cards for हरीतकी, बिभीतकी, आमलकी, शुण्ठी, पिप्पली, मरिच, चित्रक, वचा, हिङ्गु, विडङ्ग, यष्टीमधु, आरग्वध, कटुकी, किराततिक्त, रास्ना, हरिद्रा, दारुहरिद्रा, मञ्जिष्ठा, लोध्र, अतिविषा, भल्लातक, श्वेतचन्दन, गुग्गुलु, एला, लवङ्ग, जटामांसी, मुस्ता, उशीर, गुडूची, बिल्व, गोक्षुर, वासा, निम्ब and एरण्ड carry the full rasa-panchaka.

| Dravya | Latin name | Family | वर्ग (BPN) | One-line गुण-कर्म (from the verse) |
|---|---|---|---|---|
| हरीतकी | *Terminalia chebula* Retz. | Combretaceae | हरीतक्यादि | पञ्चरस अलवण, उष्ण, मधुर विपाक, रसायन, अनुलोमन |
| बिभीतक | *Terminalia bellirica* (Gaertn.) Roxb. | Combretaceae | हरीतक्यादि | कषाय, उष्णवीर्य, शीतस्पर्श, भेदन, कासनाशन |
| आमलकी | *Phyllanthus emblica* L. | Phyllanthaceae | हरीतक्यादि | त्रिदोषजित्, रक्तपित्त-प्रमेहघ्न, वृष्य, रसायन |
| शुण्ठी | *Zingiber officinale* Roscoe | Zingiberaceae | हरीतक्यादि | कटु, उष्ण, मधुर विपाक, आमवातघ्न, ग्राही |
| पिप्पली | *Piper longum* L. | Piperaceae | हरीतक्यादि | दीपन, वृष्य, मधुर विपाक, रसायन, अनुष्ण |
| मरिच | *Piper nigrum* L. | Piperaceae | हरीतक्यादि | कटु, तीक्ष्ण, उष्ण, कफवातजित् |
| चित्रक | *Plumbago zeylanica* L. | Plumbaginaceae | हरीतक्यादि | कटु विपाक, अग्निकृत्, ग्रहणी-अर्शोघ्न |
| वचा | *Acorus calamus* L. | Acoraceae | हरीतक्यादि | उग्रगन्धा, वमनकृत्, अपस्मार-उन्मादघ्न |
| यष्टीमधु | *Glycyrrhiza glabra* L. | Fabaceae | हरीतक्यादि | शीत, मधुर, चक्षुष्य, स्वर्य, वर्ण्य |
| आरग्वध | *Cassia fistula* L. | Fabaceae | हरीतक्यादि | शीत, मधुर, स्रंसनोत्तम, ज्वर में पथ्य |
| कटुकी | *Picrorhiza kurroa* Royle ex Benth. | Plantaginaceae | हरीतक्यादि | तिक्त, भेदिनी, कफपित्तज्वरापहा |
| हरिद्रा | *Curcuma longa* L. | Zingiberaceae | हरीतक्यादि | कटु-तिक्त, उष्ण, वर्ण्य, प्रमेह-त्वग्दोषघ्न |
| भल्लातक | *Semecarpus anacardium* L.f. | Anacardiaceae | हरीतक्यादि | तीक्ष्ण, उष्ण, मेध्य, अर्शोघ्न |
| गुग्गुलु | *Commiphora wightii* (Arn.) Bhandari | Burseraceae | कर्पूरादि | सर्वदोषहर, भग्नसन्धानकृत्, मेदोघ्न |
| श्वेतचन्दन | *Santalum album* L. | Santalaceae | कर्पूरादि | शीत, तिक्त, दाह-पित्तघ्न |
| लवङ्ग | *Syzygium aromaticum* (L.) Merr. & L.M.Perry | Myrtaceae | कर्पूरादि | शीत (BPN), दीपन, कास-श्वास-हिक्काघ्न |
| मुस्ता | *Cyperus rotundus* L. | Cyperaceae | कर्पूरादि | शीत, ग्राही, दीपन-पाचन |
| गुडूची | *Tinospora cordifolia* (Willd.) Miers | Menispermaceae | गुडूच्यादि | तिक्त-कटु, मधुर विपाक, रसायन, ज्वरघ्न |
| गोक्षुर | *Tribulus terrestris* L. | Zygophyllaceae | गुडूच्यादि | शीत, मधुर, बस्तिशोधन, अश्मरीहर |
| वासा | *Justicia adhatoda* L. | Acanthaceae | गुडूच्यादि | तिक्त, शीत, रक्तपित्त-कास-श्वासघ्न |
| निम्ब | *Azadirachta indica* A. Juss. | Meliaceae | गुडूच्यादि | तिक्त, शीत, कटु विपाक, कुष्ठ-कृमिघ्न |
| एरण्ड | *Ricinus communis* L. | Euphorbiaceae | गुडूच्यादि | मधुर, उष्ण, गुरु, वातारि |

## 6. Modern correlation

> 🩺 **CLINICAL**
>
> - त्रिफला is among the most studied Ayurvedic formulations (laxative, antioxidant, ophthalmic washes); हरीतकी's anthraquinone-type and tannin constituents fit its अनुलोमन/कषाय profile.
> - त्रिकटु's piperine (पिप्पली, मरिच) is a known bio-enhancer — a modern reading of योगवाही/दीपन use with other drugs.
> - The अष्टवर्ग drugs are rare Himalayan orchids and lilies (several are threatened); the text itself allows substitutes (शतावरी, विदारी, अश्वगन्धा, वाराही) — compare with the course's Abhava-Pratinidhi unit and RET plant conservation.
> - अहिफेन (opium) and भङ्गा (cannabis) appear with clear warnings (मोह, मद, पुंस्त्वनाश) — today they fall under the NDPS Act and Schedule E(1).
> Correlations are for study; they are not dosing guidance.

## 7. Exam section

> 📝 **EXAM**
>
> 5–10 marks long answers on भावप्रकाश निघण्टु and on single drugs (हरीतकी, गुग्गुलु, गुडूची) are routine in Paper II; MCQs often test पर्याय, जाति, अनुपान, ऋतु-हरीतकी and group formulas (त्रिकटु, पञ्चकोल, चातुर्जातक, दशमूल).

**Long questions**
1. Write the contribution of भावमिश्र to Dravyaguna, with the structure of भावप्रकाश निघण्टु.
2. Describe हरीतकी as per भावप्रकाश: पर्याय, जाति, रस-गुण, सेवन-विधि, अनुपान, ऋतु-हरीतकी and contraindications.
3. Describe गुग्गुलु as per भावप्रकाश with its five जाति and नव-पुराण difference.

**Short questions**
1. Seven जाति of हरीतकी with their uses.
2. त्रिफला, त्रिकटु, पञ्चकोल, षडूषण — ingredients.
3. अष्टवर्ग and its प्रतिनिधि.
4. त्रिजातक and चातुर्जातक.
5. बृहत् पञ्चमूल, लघु पञ्चमूल, दशमूल, जीवनीय गण.

**Viva**
- Who wrote भावप्रकाश and whose son was he? — भावमिश्र, son of लटकन मिश्र.
- Which रस is absent in हरीतकी? — लवण.
- Which ऋतु-हरीतकी goes with गुड? — ग्रीष्म (last of the six, starting from वर्षा).
- Which new disease does भावप्रकाश name? — फिरङ्ग.

**MCQs** (answers below)
1. Number of वर्ग in भावप्रकाश निघण्टु — (a) 7 (b) 13 (c) 23 (d) 27
2. हरीतकी जाति best for अक्षिरोग — (a) विजया (b) अभया (c) चेतकी (d) पूतना
3. पञ्चकोल excludes — (a) चव्य (b) चित्रक (c) मरिच (d) नागर
4. Ingredient that converts त्रिजातक to चातुर्जातक — (a) लवङ्ग (b) नागकेशर (c) जातीफल (d) कुङ्कुम

Answers: 1-c, 2-b, 3-c, 4-b.

## 8. Common mistakes

> ⚠️ **MISTAKE**
>
> - Writing हरीतकी as षड्रस — it is ==पञ्चरस, अलवण==.
> - Mixing up बृहत् and लघु पञ्चमूल — बृहत् = trees (बिल्व, अग्निमन्थ, श्योनाक, पाटला, गम्भारी); लघु = small plants (शालपर्णी, पृश्निपर्णी, बृहती, कण्टकारी, गोक्षुर).
> - Adding मरिच to पञ्चकोल — that makes ==षडूषण==.
> - Quoting verse numbers from one edition as universal — Wikisource, GRETIL and the Chaukhambha editions number some verses differently; give the वर्ग and the drug.
"""

note = {"schema_version": 1, "content_id": NOTE_ID, "kind": "study_note", "subject_id": "AyUG-DG",
        "title": "Dravyaguna — भावप्रकाश निघण्टु: परिचय, वर्ग और प्रमुख श्लोक (Bhavaprakasha Nighantu introduction)",
        "body_md": BODY,
        "related": {"samhita": "bhavaprakasha.nighantu.01", "assessment": SET_ID, "dravya": "dravya.starter"}}

V1 = lambda l: f"bhavaprakasha.nighantu.01.{l:03d}"
V2 = lambda l: f"bhavaprakasha.nighantu.02.{l:03d}"
V3 = lambda l: f"bhavaprakasha.nighantu.03.{l:03d}"
QS = [
    ("भावप्रकाश के रचयिता भावमिश्र किसके पुत्र थे (वर्ग-समाप्ति वाक्य के अनुसार)?", ["लटकन मिश्र", "वाग्भट", "शार्ङ्गधर", "नरहरि पण्डित"], 0, "हर वर्ग का समाप्ति-वाक्य: इति श्रीमिश्रलटकन तनय श्रीमिश्रभाव विरचिते…", [NOTE_ID]),
    ("भावप्रकाश के अनुसार हरीतकी में कौन-सा रस नहीं है?", ["कषाय", "अम्ल", "लवण", "मधुर"], 2, "हरीतकी पञ्चरसाऽलवणा — पाँच रस, लवण नहीं; कषाय प्रधान।", [V1(19)]),
    ("भावप्रकाश के अनुसार 'स्विन्ना' (उबाली हुई) हरीतकी का कर्म है —", ["अग्निवर्धन", "मलशोधन", "संग्राहिणी", "त्रिदोषनुत्"], 2, "चर्विता — अग्नि; पेषिता — मलशोधिनी; स्विन्ना — संग्राहिणी; भृष्टा — त्रिदोषनुत्।", [V1(30)]),
    ("ऋतु-हरीतकी में वर्षा ऋतु का अनुपान है —", ["शर्करा", "गुड", "मधु", "सैन्धव लवण"], 3, "वर्षा से क्रम: सैन्धव, शर्करा, शुण्ठी, कणा, मधु, गुड।", [V1(34)]),
    ("हरीतकी की सात जातियों में 'प्रलेप' के लिए कौन-सी जाति बताई गई है?", ["पूतना", "रोहिणी", "अमृता", "विजया"], 0, "प्रलेपे पूतना योज्या; रोहिणी व्रण में, अमृता शोधन में, विजया सब रोगों में।", [V1(11)]),
    ("पञ्चकोल में निम्न में से कौन सम्मिलित नहीं है?", ["चव्य", "मरिच", "चित्रक", "पिप्पलीमूल"], 1, "पञ्चकोल = पिप्पली, पिप्पलीमूल, चव्य, चित्रक, नागर; मरिच मिलाने पर षडूषण।", [V1(72), V1(74)]),
    ("भावप्रकाश के अनुसार गुग्गुलु तिक्त रस से किस दोष को जीतता है?", ["वात", "पित्त", "रक्त", "कफ"], 3, "माधुर्य से वात, कषाय से पित्त, तिक्त से कफ — अतः सर्वदोषहर।", [V2(41)]),
    ("चातुर्जातक बनाने के लिए त्रिजातक में क्या मिलाया जाता है?", ["लवङ्ग", "जातीफल", "नागकेशर", "कर्पूर"], 2, "त्वक्-एला-पत्रक = त्रिजातक; नागकेशर सहित चातुर्जातक।", [V2(72)]),
    ("भावप्रकाश के अनुसार लघु (कनिष्ठ) पञ्चमूल का घटक नहीं है —", ["गोक्षुर", "शालपर्णी", "कण्टकारी", "पाटला"], 3, "पाटला बृहत् पञ्चमूल में है; लघु = शालपर्णी, पृश्निपर्णी, बृहती, कण्टकारी, गोक्षुर।", [V3(29), V3(47)]),
    ("भावप्रकाश के अनुसार अष्टवर्ग में मेदा-महामेदा न मिलने पर प्रतिनिधि है —", ["विदारी", "शतावरी (वरी)", "अश्वगन्धा", "वाराही"], 1, "क्रम से — मेदा: वरी (शतावरी), जीवक: विदारी, काकोली: अश्वगन्धा, ऋद्धि: वाराही।", [V1(144)]),
]
questions = []
for i, (p, opts, c, ex, refs) in enumerate(QS, 1):
    questions.append({"question_id": f"{SET_ID}.q{i:02d}", "prompt_hi": p,
                      "options": [{"option_id": f"o{j}", "text_hi": t} for j, t in enumerate(opts, 1)],
                      "correct_option_ids": [f"o{c + 1}"], "explanation_hi": ex, "refs": refs, "points": 1})
pos = [q["correct_option_ids"][0] for q in questions]
assert max(pos.count(o) for o in set(pos)) <= 3 and len(set(pos)) == 4, pos
aset = {"schema_version": 1, "content_id": SET_ID, "kind": "assessment",
        "title_hi": "द्रव्यगुण — भावप्रकाश निघण्टु अभ्यास सेट 1: हरीतक्यादि, कर्पूरादि, गुडूच्यादि वर्ग (AaptaKosha editorial)",
        "subject_id": "AyUG-DG", "mode": "chapter_revision", "status": "published", "curriculum_refs": ["AyUG-DG"],
        "questions": questions}

for rel, doc in ((f"notes/{NOTE_ID}.json", note), (f"assessments/{SET_ID}.json", aset)):
    with open(os.path.join(DATA, rel), "w", encoding="utf8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

# registry
rp = os.path.join(DATA, "registry.json")
reg = json.load(open(rp, encoding="utf8"))
reg["entries"] = [e for e in reg["entries"] if e["content_id"] not in (NOTE_ID, SET_ID)]
reg["entries"].append({"content_id": NOTE_ID, "kind": "study_note", "path": f"notes/{NOTE_ID}.json", "title": note["title"], "subject_ids": ["AyUG-DG"], "order": 9010})
reg["entries"].append({"content_id": SET_ID, "kind": "assessment", "path": f"assessments/{SET_ID}.json", "title_hi": aset["title_hi"], "subject_ids": ["AyUG-DG"], "question_count": 10, "order": 9011})
with open(rp, "w", encoding="utf8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

# curriculum links (y2 AyUG-DG)
cp = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y2.json")
cur = json.load(open(cp, encoding="utf8"))
want = {"y2-dg1-13": [NOTE_ID, "bhavaprakasha.nighantu.01"],
        "y2-dg-paper2": [NOTE_ID, "bhavaprakasha.nighantu.01", "bhavaprakasha.nighantu.02", "bhavaprakasha.nighantu.03", SET_ID]}


def walk(n):
    if isinstance(n, dict):
        if n.get("node_id") in want:
            ids = n.setdefault("content_ids", [])
            for c in want[n["node_id"]]:
                if c not in ids:
                    ids.append(c)
        for v in n.values():
            walk(v)
    elif isinstance(n, list):
        for v in n:
            walk(v)


walk(cur)
with open(cp, "w", encoding="utf8") as f:
    json.dump(cur, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("ok", pos)
