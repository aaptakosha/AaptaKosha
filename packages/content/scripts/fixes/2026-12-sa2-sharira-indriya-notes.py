#!/usr/bin/env python3
"""AyUG-SA2 (Samhita Adhyayan-2) study notes: Charaka Sharirasthana 1-8 and Indriyasthana 1-12,
one note per chapter, + 2 MCQ sets of 10 (Sharira, Indriya).

Follows docs/CONTENT_RULES.md: English explanations, Sanskrit terms in Devanagari with the
meaning in brackets on first use, Hindi अनुवाद for every shloka, 🩺 modern-correlation boxes
kept separate from the classical text.

Shloka sources — every quoted line is asserted against a saved witness before it is written
(verbatim; only spacing, Wikisource footnote markers like [६] and verse numbers dropped):
  * चरक शारीरस्थान १–८ — Sanskrit Wikisource rev 332687 (मूल with चक्रपाणि's आयुर्वेददीपिका;
    only मूल lines are quoted): scripts/fixes/sources/charaka.sharira.sa-wikisource.json
  * चरक इन्द्रियस्थान १–१२ — Sanskrit Wikisource rev 210098 (मूल):
    scripts/fixes/sources/charaka.indriya.sa-wikisource.json
Verse numbers are the Wikisource page's own; they match the usual printed numbering for most
verses (see packages/content/review/content-review.md for the known differences).
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-sa2-sharira-indriya-notes.py
"""
import json, os, random, re

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "..", "data")
SRC = os.path.join(HERE, "sources")
DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def _norm(t):
    return re.sub(r"[\s|।॥:\-–—0-9०-९!,;.‘’'“”()\[\]]", "", t)


_W = {}
for k, v in json.load(open(os.path.join(SRC, "charaka.sharira.sa-wikisource.json"), encoding="utf8"))["chapters"].items():
    _W[f"sha{k}"] = _norm(v)
for k, v in json.load(open(os.path.join(SRC, "charaka.indriya.sa-wikisource.json"), encoding="utf8"))["chapters"].items():
    _W[f"in{k}"] = _norm(v)


def shloka(src, ref, lines, anuvad, part=False):
    """📜 SHLOKA box; every line must occur verbatim (spacing aside) in the saved witness."""
    for l in lines:
        assert _norm(l) in _W[src], (src, ref, l)
    book = "च. शा." if src.startswith("sha") else "च. इ."
    ch = re.sub(r"\D", "", src)
    head = f"{book} {ch}/{ref}".translate(DIGITS) + (" (अंश)" if part else "")
    return "\n".join([f"> 📜 **SHLOKA** — {head}", ">"] + [f"> {l}" for l in lines] + [">", f"> **अनुवाद:** {anuvad}"])


def box(kind, text):
    head = {"key": "🔑 **KEY**", "mem": "🧠 **MEMORY**", "mis": "⚠️ **MISTAKE**", "exam": "📝 **EXAM**",
            "clin": "🩺 **CLINICAL — modern correlation**"}[kind]
    return "\n".join([f"> {head}", ">"] + [f"> {l}" if l else ">" for l in text.strip().split("\n")])


HEADER = """**NCISM subject:** AyUG-SA2 — Samhita Adhyayan-2 (चरक संहिता) · Second Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from चरक संहिता as printed on Sanskrit Wikisource (verse numbers are that page's); the Hindi अनुवाद and everything else is AaptaKosha's own writing. For academic study only."""


def mcqs(items, seed=0):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        k = (i + seed) % 4  # rotate so the answer letter varies across notes
        opts = opts[k:] + opts[:k]
        ans = (ans - k) % 4
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


def note(s):
    book = "Sharirasthana" if s["book"] == "sha" else "Indriyasthana"
    md = [f"# Samhita Adhyayan-2, Charaka {book} {s['n']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
          "## 1. At a glance", "", s["glance"].strip(), "",
          "## 2. Learning objectives", "", "\n".join(f"{i}. {o}" for i, o in enumerate(s["objectives"], 1)), "",
          "## 3. Sanskrit terms", "", "| Term | Meaning | Where it is used |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in s["terms"]]
    md += ["", "## 4. Core content", "", s["core"].strip(), "",
           "## 5. Infographic", "", s["infographic"].strip(), "",
           "## 6. Modern correlation", "", box("clin", s["clinical"]), "",
           "## 7. Exam section", "", box("exam", s["exam"]["weight"]), "",
           "**Long answer**", "", "\n".join(f"- {x}" for x in s["exam"]["long"]), "",
           "**Short notes**", "", "\n".join(f"- {x}" for x in s["exam"]["short"]), "",
           "**Viva**", "", "\n".join(f"- {x}" for x in s["exam"]["viva"]), "",
           "**MCQs (with answers)**", "", mcqs(s["q"], s["n"] + (0 if s["book"] == "sha" else 2)), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    pre = "sha" if s["book"] == "sha" else "in"
    return f"note.sa2.{pre}{s['n']:02d}-{s['slug']}", "\n".join(md)


NOTES = []

# ------------------------------------------------------------ शारीर १ कतिधापुरुषीय
NOTES.append(dict(
    book="sha", n=1, slug="katidhapurushiya-purusha-chaturvimshati-tattva",
    title="कतिधापुरुषीय शारीर (पुरुष, चतुर्विंशति तत्त्व, मन, प्रज्ञापराध, मोक्ष)",
    unit="Cha.Sha.01 — Katithapurusheeya Adhyaya (y2-sa2-35) · Paper I · term 2",
    glance="""
शारीरस्थान opens not with anatomy but with the पुरुष (the living person who is treated): अग्निवेश asks 23 questions on how many kinds of पुरुष there are, what he is made of and how suffering ends.
पुनर्वसु answers with three counts: पुरुष as one धातु (चेतना), as षड्धातु (five महाभूत + चेतना) and as चतुर्विंशति तत्त्व (24 elements: मन, 10 इन्द्रिय, 5 अर्थ and the eightfold प्रकृति).
The chapter defines मन (mind) by its लक्षण, गुण, विषय and कर्म, lists the आत्मलिङ्ग (signs of the self) and separates क्षेत्र (field) from क्षेत्रज्ञ (knower).
Its clinical core is the cause of all दुःख: धी-धृति-स्मृति विभ्रंश (प्रज्ञापराध), काल-कर्म सम्प्राप्ति and असात्म्य इन्द्रियार्थ संयोग.
It closes with वेदना अधिष्ठान, योग, the eight योगी powers, the eight causes of स्मृति and मोक्ष as the end of all वेदना (नैष्ठिकी चिकित्सा).""",
    objectives=[
        "Explain the एकधातु, षड्धातु and चतुर्विंशति तत्त्व views of पुरुष with the shlokas.",
        "Describe मन — लक्षण, गुण (अणुत्व, एकत्व), विषय and कर्म.",
        "List the eight प्रकृति and sixteen विकार of चरक's साङ्ख्य model.",
        "Define प्रज्ञापराध and explain the three causes of दुःख (धीधृतिस्मृतिविभ्रंश, कालकर्म, असात्म्यार्थागम).",
        "Explain वेदनाधिष्ठान, योग, मोक्ष, नैष्ठिकी चिकित्सा and the eight causes of स्मृति.",
    ],
    terms=[
        ("पुरुष", "the living person; the field of treatment", "च. शा. १/१६"),
        ("चेतनाधातु", "the conscious element (आत्मा)", "च. शा. १/१६"),
        ("राशिपुरुष", "the aggregate person made of 24 तत्त्व", "च. शा. १/३५, ५३"),
        ("अव्यक्त", "the unmanifest — first of the eight प्रकृति", "च. शा. १/६३"),
        ("क्षेत्र / क्षेत्रज्ञ", "field (body-mind) / knower of the field (आत्मा)", "च. शा. १/६५"),
        ("प्रज्ञापराध", "intellectual error; wilful wrong action", "च. शा. १/१०२"),
        ("असात्म्येन्द्रियार्थसंयोग", "unwholesome contact of senses with their objects", "च. शा. १/१२७"),
        ("नैष्ठिकी चिकित्सा", "final therapy — renunciation of all उपधा (craving)", "च. शा. १/९४"),
        ("उपधा", "craving / grasping, root cause of दुःख", "च. शा. १/९५"),
    ],
    core=f"""
### 4.1 How many kinds of पुरुष? — एक, षड्, चतुर्विंशति

{shloka("sha1", "१६", ["खादयश्चेतनाषष्ठा धातवः पुरुषः स्मृतः।", "चेतनाधातुरप्येकः स्मृतः पुरुषसञ्ज्ञकः॥"], "आकाश आदि [पाँच महाभूत] और छठा चेतना — ये [छह] धातु पुरुष कहे गए हैं। अकेला चेतनाधातु भी 'पुरुष' नाम से कहा गया है।")}

{shloka("sha1", "१७", ["पुनश्च धातुभेदेन चतुर्विंशतिकः स्मृतः।", "मनो दशेन्द्रियाण्यर्थाः प्रकृतिश्चाष्टधातुकी॥"], "फिर धातुओं के भेद से [पुरुष] चौबीस [तत्त्वों] वाला कहा गया है — मन, दस इन्द्रियाँ, [पाँच] अर्थ और आठ धातुओं वाली प्रकृति।")}

{box("key", "One पुरुष, three counts: **१** (चेतनाधातु — आत्मा alone), **६** (पञ्चमहाभूत + चेतना — the clinician's पुरुष, also in च. सू. १), **२४** (साङ्ख्य model — मन १ + इन्द्रिय १० + अर्थ ५ + अव्यक्त-बुद्धि-अहङ्कार-पञ्चभूत ८). The षड्धातुज पुरुष is the one ayurveda treats (कर्मपुरुष).")}

### 4.2 मन — लक्षण, गुण, विषय, कर्म

{shloka("sha1", "१८–१९", ["लक्षणं मनसो ज्ञानस्याभावो भाव एव च।", "सति ह्यात्मेन्द्रियार्थानां सन्निकर्षे न वर्तते॥", "वैवृत्त्यान्मनसो ज्ञानं सान्निध्यात्तच्च वर्तते।", "अणुत्वमथ चैकत्वं द्वौ गुणौ मनसः स्मृतौ॥"], "ज्ञान का होना और न होना ही मन का लक्षण है; क्योंकि आत्मा, इन्द्रिय और अर्थ का सन्निकर्ष रहते हुए भी [मन के न होने पर] ज्ञान नहीं होता। मन के हट जाने से ज्ञान नहीं होता और उसके पास होने से ज्ञान होता है। अणुत्व और एकत्व — ये मन के दो गुण कहे गए हैं।")}

{shloka("sha1", "२०–२१", ["चिन्त्यं विचार्यमूह्यं च ध्येयं सङ्कल्प्यमेव च।", "यत्किञ्चिन्मनसो ज्ञेयं तत् सर्वं ह्यर्थसञ्ज्ञकम्॥", "इन्द्रियाभिग्रहः कर्म मनसः स्वस्य निग्रहः।", "ऊहो विचारश्च, ततः परं बुद्धिः प्रवर्तते॥"], "चिन्त्य, विचार्य, ऊह्य, ध्येय और सङ्कल्प्य — मन से जो कुछ जानने योग्य है, वह सब [मन का] 'अर्थ' कहलाता है। इन्द्रियों को [विषयों में] लगाना, अपना निग्रह, ऊह और विचार — ये मन के कर्म हैं; उसके बाद बुद्धि प्रवृत्त होती है।")}

{box("mem", "मन = **2 गुण** (अणु, एक) · **5 विषय** (चिन्त्य, विचार्य, ऊह्य, ध्येय, सङ्कल्प्य) · **4 कर्म** (इन्द्रियाभिग्रह, स्वनिग्रह, ऊह, विचार). Knowledge follows only when मन joins आत्मा-इन्द्रिय-अर्थ.")}

### 4.3 अष्ट प्रकृति, षोडश विकार; क्षेत्र-क्षेत्रज्ञ

{shloka("sha1", "६३–६४", ["खादीनि बुद्धिरव्यक्तमहङ्कारस्तथाऽष्टमः।", "भूतप्रकृतिरुद्दिष्टा विकाराश्चैव षोडश॥", "बुद्धीन्द्रियाणि पञ्चैव पञ्च कर्मेन्द्रियाणि च।", "समनस्काश्च पञ्चार्था विकारा इति सञ्ज्ञिताः॥"], "आकाश आदि [पाँच], बुद्धि, अव्यक्त और आठवाँ अहङ्कार — यह [अष्टधा] भूत-प्रकृति कही गई है; और विकार सोलह हैं — पाँच ज्ञानेन्द्रियाँ, पाँच कर्मेन्द्रियाँ और मन सहित पाँच अर्थ, ये 'विकार' कहे गए हैं।")}

{box("key", "चरक's प्रकृति list puts the **five सूक्ष्म भूत** (not तन्मात्रा by name) among the eight; the 16 विकार = 10 इन्द्रिय + मन + 5 अर्थ. The 23 व्यक्त तत्त्व are the क्षेत्र; अव्यक्त (here identified with the knower) is the क्षेत्रज्ञ (शा. १/६५). Sequence of creation: अव्यक्त → बुद्धि → अहङ्कार → ख आदि (शा. १/६६).")}

### 4.4 Causes of दुःख and प्रज्ञापराध

{shloka("sha1", "९८", ["धीधृतिस्मृतिविभ्रंशः सम्प्राप्तिः कालकर्मणाम्।", "असात्म्यार्थागमश्चेति ज्ञातव्या दुःखहेतवः॥"], "धी, धृति और स्मृति का विभ्रंश, काल और कर्म की सम्प्राप्ति [फल-काल का आ पहुँचना], और असात्म्य अर्थों का संयोग — ये दुःख के कारण जानने चाहिए।")}

{shloka("sha1", "१०२", ["धीधृतिस्मृतिविभ्रष्टः कर्म यत् कुरुतेऽशुभम्।", "प्रज्ञापराधं तं विद्यात् सर्वदोषप्रकोपणम्॥"], "धी, धृति और स्मृति से भ्रष्ट [व्यक्ति] जो अशुभ कर्म करता है, उसे प्रज्ञापराध जानना चाहिए; वह सब दोषों को कुपित करने वाला है।")}

The three विभ्रंश are defined one by one: **धी-विभ्रंश** — seeing नित्य as अनित्य, हित as अहित (शा. १/९९); **धृति-विभ्रंश** — the mind cannot be held back from harmful objects (१/१००); **स्मृति-विभ्रंश** — true knowledge is forgotten under रजस्-तमस् (१/१०१). Examples of प्रज्ञापराध (१/१०३–१०८): forcing or suppressing वेग, सहस, excess sex, missing the time for treatment, disrespect to elders, knowingly taking what harms, ईर्ष्या-मान-भय-क्रोध-लोभ-मोह.

{box("key", "**असात्म्येन्द्रियार्थ संयोग** = अतियोग, अयोग (हीनयोग) and मिथ्यायोग of each sense with its object (शा. १/११८–१२७). Disease born this way is called ऐन्द्रियक व्याधि (१/१२८). Only **समयोग** gives सुख (१/१२९–१३०).")}

### 4.5 Seat of वेदना; योग and मोक्ष

{shloka("sha1", "१३६–१३७", ["वेदनानामधिष्ठानं मनो देहश्च सेन्द्रियः।", "केशलोमनखाग्रान्नमलद्रवगुणैर्विना॥", "योगे मोक्षे च सर्वासां वेदनानामवर्तनम्।", "मोक्षे निवृत्तिर्निःशेषा योगो मोक्षप्रवर्तकः॥"], "वेदनाओं का अधिष्ठान मन और इन्द्रियों सहित देह है — केश, लोम, नखाग्र, अन्न, मल, द्रव और गुणों को छोड़कर। योग और मोक्ष में सब वेदनाओं की अप्रवृत्ति होती है; मोक्ष में [वेदना की] पूर्ण निवृत्ति होती है और योग मोक्ष का प्रवर्तक है।")}

{shloka("sha1", "१४२", ["मोक्षो रजस्तमोऽभावात् बलवत्कर्मसङ्क्षयात्।", "वियोगः सर्वसंयोगैरपुनर्भव उच्यते॥"], "रजस् और तमस् के अभाव से तथा बलवान् कर्मों के क्षय से सब संयोगों से जो वियोग होता है, वह अपुनर्भव [मोक्ष] कहलाता है।")}

{shloka("sha1", "१४८–१४९", ["वक्ष्यन्ते कारणान्यष्टौ स्मृतिर्यैरुपजायते।", "निमित्तरूपग्रहणात् सादृश्यात् सविपर्ययात्॥", "सत्त्वानुबन्धादभ्यासाज्ज्ञानयोगात् पुनः श्रुतात्।", "दृष्टश्रुतानुभूतानां स्मारणात् स्मृतिरुच्यते॥"], "जिन आठ कारणों से स्मृति उत्पन्न होती है, वे कहे जाते हैं — निमित्त-ग्रहण से, रूप-ग्रहण से, सादृश्य से, विपर्यय से, सत्त्व के अनुबन्ध [एकाग्रता] से, अभ्यास से, ज्ञानयोग से और पुनः सुनने से। देखे, सुने और अनुभव किए हुए का स्मरण कराने से [इसे] स्मृति कहते हैं।")}

{box("mem", "योग के **8 ऐश्वर्य** (शा. १/१४०): आवेश, चेतसो ज्ञान, अर्थों की छन्दतः क्रिया, दृष्टि, श्रोत्र, स्मृति, कान्ति, इष्टतः अदर्शन. स्मृति के **8 कारण**: निमित्त, रूप, सादृश्य, विपर्यय, सत्त्वानुबन्ध, अभ्यास, ज्ञानयोग, पुनःश्रुत.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> **पुरुष** → १ धातु (चेतना) · ६ धातु (ख-वायु-अग्नि-जल-पृथ्वी + चेतना) · २४ तत्त्व
> २४ = **८ प्रकृति** (अव्यक्त, बुद्धि, अहङ्कार, ५ सूक्ष्म भूत) + **१६ विकार** (५ ज्ञानेन्द्रिय, ५ कर्मेन्द्रिय, मन, ५ अर्थ)
> **दुःख हेतु** → प्रज्ञापराध (धी · धृति · स्मृति विभ्रंश) | कालकर्म सम्प्राप्ति | असात्म्येन्द्रियार्थ संयोग (अति · अयोग · मिथ्या)
> **अन्त** → योग (वेदना शान्त) → मोक्ष (वेदना निःशेष) = नैष्ठिकी चिकित्सा""",
    clinical="""
**प्रज्ञापराध** maps onto what modern medicine calls behavioural and lifestyle risk — knowingly smoking, over-eating, skipping prescribed medicines, ignoring warning symptoms. Most non-communicable disease prevention (WHO "best buys") targets exactly this.
**असात्म्येन्द्रियार्थ संयोग**: noise-induced hearing loss from loud sound (अतियोग of शब्द), digital eye strain and retinal damage from staring at bright light (अतियोग of रूप), sensory deprivation (अयोग).
**मन's** two गुण (अणुत्व, एकत्व) resemble the cognitive-psychology idea of selective attention: one object is processed at a time.
These are teaching parallels; the classical categories are wider than any single modern term.""",
    exam=dict(
        weight="Sharirasthana 1 is the most asked chapter of the Sharira section: पुरुष भेद / चतुर्विंशति तत्त्व is a regular 10-mark question; प्रज्ञापराध, मन लक्षण and स्मृति हेतु are 5-mark short notes.",
        long=["Describe the concept of पुरुष as per कतिधापुरुषीय अध्याय — एकधातु, षड्धातु and चतुर्विंशति तत्त्व पुरुष.", "Define प्रज्ञापराध. Explain the three causes of दुःख and their role in disease."],
        short=["मन — लक्षण, गुण, विषय, कर्म", "अष्ट प्रकृति और षोडश विकार", "वेदनाधिष्ठान", "स्मृति के आठ कारण", "नैष्ठिकी चिकित्सा"],
        viva=["How many questions does अग्निवेश ask in this chapter? (23)", "Name the two गुण of मन.", "Which parts of the body are not seats of वेदना?", "What is ऐन्द्रियक व्याधि?"],
    ),
    mistakes=[
        "Writing मन's गुण as 'सूक्ष्म and चञ्चल'. चरक names exactly two: **अणुत्व** and **एकत्व** (शा. १/१९).",
        "Counting the 24 तत्त्व as 25. Classical साङ्ख्य adds पुरुष as the 25th; चरक's राशिपुरुष is 24 because अव्यक्त stands for both प्रकृति and आत्मा.",
        "Calling प्रज्ञापराध only 'mistake of intellect'. It is the **action** (कर्म) done by one whose धी, धृति and स्मृति are disturbed — it covers body, speech and mind.",
    ],
    q=[
        ("चरक के अनुसार मन के गुण", ["अणुत्व और एकत्व", "सूक्ष्मत्व और चञ्चलत्व", "लघुत्व और रूक्षत्व", "महत्त्व और नित्यत्व"], 0, "अणुत्वमथ चैकत्वं द्वौ गुणौ मनसः स्मृतौ — च. शा. १/१९"),
        ("चतुर्विंशति तत्त्व पुरुष में प्रकृति की संख्या", ["८", "५", "१६", "२४"], 0, "प्रकृतिश्चाष्टधातुकी — च. शा. १/१७"),
        ("'सर्वदोषप्रकोपण' किसे कहा गया है?", ["प्रज्ञापराध", "परिणाम", "असात्म्येन्द्रियार्थ संयोग", "मिथ्याहार"], 0, "प्रज्ञापराधं तं विद्यात् सर्वदोषप्रकोपणम् — च. शा. १/१०२"),
        ("वेदना का अधिष्ठान नहीं है", ["नखाग्र", "मन", "त्वक्", "इन्द्रिय"], 0, "केशलोमनखाग्रान्नमलद्रवगुणैर्विना — च. शा. १/१३६"),
    ],
))

# ------------------------------------------------------------ शारीर २ अतुल्यगोत्रीय
NOTES.append(dict(
    book="sha", n=2, slug="atulyagotriya-shukra-garbha-vikriti",
    title="अतुल्यगोत्रीय शारीर (शुक्र, गर्भ-सम्भव, लिङ्ग-निर्णय, यमल, अष्ट विकृति, अरोग लक्षण)",
    unit="Cha.Sha.02 — Atulyagothreeyam Adhyaya (y2-sa2-36) · Paper I · term 2",
    glance="""
The chapter is named after its first words — the union of a man of a different गोत्र (अतुल्यगोत्र, non-kin lineage) after the end of menstruation.
अग्निवेश asks 36 questions in verse; आत्रेय answers on शुक्र (semen) and its origin, the conditions for a full-term healthy birth and the causes of delayed conception.
It explains sex of the child by the predominance of शुक्र or आर्तव, twins and multiple births, and eight sexual विकृति (द्विरेता to वातिकषण्ड).
It gives the signs of fresh conception, the four-fold भूत of the embryo and why children are born deformed, then the subtle body that carries the self from one body to the next.
It ends with the three causes of disease, दैव and पौरुष, seasonal purification and the qualities of a person whom disease does not touch.""",
    objectives=[
        "Explain the origin of शुक्र and the six requisites (शुक्र, असृक्, आत्मा, आशय, काल, उपचार) for a healthy full-term birth.",
        "Describe how sex, twins and multiple births are decided, as per चरक.",
        "List the eight sexual विकृति and their causes.",
        "Give the सद्योगृहीत गर्भ लक्षण and the causes of congenital विकृति.",
        "Explain the three causes of disease, दैव-पौरुष and the अरोग पुरुष लक्षण.",
    ],
    terms=[
        ("अतुल्यगोत्र", "of a different lineage (non-consanguineous)", "च. शा. २/३"),
        ("शुक्र", "semen; male reproductive element", "च. शा. २/४"),
        ("आर्तव / असृक्", "female reproductive element (blood)", "च. शा. २/६, १२"),
        ("बीज", "seed — शुक्र and आर्तव together", "च. शा. २/१२"),
        ("यमल", "twins", "च. शा. २/१३"),
        ("द्विरेता", "intersex person", "च. शा. २/१८"),
        ("सद्योगृहीत गर्भ", "freshly conceived embryo", "च. शा. २/२३"),
        ("आतिवाहिक शरीर", "subtle body that travels between births (टीका term)", "च. शा. २/३१"),
        ("दैव / पौरुष", "deeds of past life / deeds of this life", "च. शा. २/४४"),
    ],
    core=f"""
### 4.1 शुक्र — what it is and where it comes from

{shloka("sha2", "४", ["शुक्रं तदस्य प्रवदन्ति धीरा यद्धीयते गर्भसमुद्भवाय।", "वाय्वग्निभूम्यब्गुणपादवत्तत् षड्भ्यो रसेभ्यः प्रभवश्च तस्य॥"], "धीर [विद्वान्] उसे शुक्र कहते हैं जो गर्भ की उत्पत्ति के लिए [गर्भाशय में] स्थापित होता है। वह वायु, अग्नि, पृथ्वी और जल — इन चार के गुण-पादों वाला है और छह रसों से उसकी उत्पत्ति होती है।")}

### 4.2 Requisites for a full, healthy birth — and causes of delay

{shloka("sha2", "६", ["शुक्रासृगात्माशयकालसम्पद् यस्योपचारश्च हितैस्तथाऽन्नैः ।", "गर्भश्च काले च सुखी सुखं च सञ्जायते सम्परिपूर्णदेहः॥"], "जिस [स्त्री] के शुक्र, असृक् [आर्तव], आत्मा, आशय [गर्भाशय] और काल की सम्पत् हो तथा हितकर अन्नों से उपचार हो, उसका गर्भ ठीक समय पर, सुखपूर्वक, पूर्ण देह वाला होकर सुखी जन्म लेता है।")}

{shloka("sha2", "७", ["योनिप्रदोषान्मनसोऽभितापाच्छुक्रासृगाहारविहारदोषात्।", "अकालयोगाद्बलसङ्क्षयाच्च गर्भं चिराद्विन्दति सप्रजाऽपि॥"], "योनि के दोष, मन के सन्ताप, शुक्र-असृक्-आहार-विहार के दोष, अकाल [ऋतुकाल के बाहर] संयोग और बल के क्षय से सन्तान-योग्य स्त्री भी देर से गर्भ धारण करती है।")}

{box("mem", "Six for a good birth: **शुक्र · असृक् · आत्मा · आशय · काल · उपचार**. Compare सुश्रुत's four: ऋतु, क्षेत्र, अम्बु, बीज (सु. शा. २).")}

### 4.3 Sex of the child, twins, multiple births

{shloka("sha2", "१२", ["रक्तेन कन्यामधिकेन पुत्रं शुक्रेण तेन द्विविधीकृतेन।", "बीजेन कन्यां च सुतं च सूते यथास्वबीजान्यतराधिकेन॥"], "रक्त [आर्तव] अधिक होने से कन्या, शुक्र अधिक होने से पुत्र; और जब वह [बीज] दो भागों में बँट जाता है तो, अपने-अपने बीज में जो अधिक हो उसके अनुसार, [स्त्री] कन्या और पुत्र [दोनों] जनती है।")}

{shloka("sha2", "१३", ["शुक्राधिकं द्वैधमुपैति बीजं यस्याः सुतौ सा सहितौ प्रसूते।", "रक्ताधिकं वा यदि भेदमेति द्विधा सुते सा सहिते प्रसूते॥"], "जिसका शुक्र-अधिक बीज दो भागों में बँटता है, वह दो पुत्र एक साथ जनती है; और यदि रक्त-अधिक [बीज] बँटता है तो दो कन्याएँ एक साथ जनती है।")}

When वायु splits the शुक्र-आर्तव into many parts, as many children are born (शा. २/१४); a गर्भ that gets no nourishment dries up and may stay for years before delivery (उपविष्टक, शा. २/१५).

### 4.4 The eight विकृति (sexual anomalies) — शा. २/१७–२१

| विकृति | चरक's cause (summary) |
|---|---|
| द्विरेता (intersex) | equal बीज of both, or damaged बीज |
| पवनेन्द्रिय | वायु destroys the fetal शुक्राशय |
| संस्कारवाही | वायु obstructs the शुक्राशय-द्वार |
| नरषण्ड / नारीषण्ड | weak, scanty बीज with low हर्ष of father / mother |
| वक्री | mother's resistance during coitus, father's weak बीज |
| ईर्ष्याभिरति | aroused only by jealousy (low हर्ष of both) |
| वातिकषण्डक | वात-अग्नि दोष destroys the वृषण |

### 4.5 Signs of fresh conception; the भूत of the embryo

{shloka("sha2", "२३", ["निष्ठीविका गौरवमङ्गसादस्तन्द्राप्रहर्षौ हृदये व्यथा च।", "तृप्तिश्च बीजग्रहणं च योन्यां गर्भस्य सद्योऽनुगतस्य लिङ्गम्॥"], "थूकना [बार-बार लार आना], भारीपन, अंगों की शिथिलता, तन्द्रा, अप्रहर्ष [उत्साह का अभाव], हृदय में व्यथा, तृप्ति और योनि में बीज का ग्रहण [रुक जाना] — ये सद्यः ग्रहण किए गर्भ के लक्षण हैं।")}

{shloka("sha2", "२६", ["गर्भस्य चत्वारि चतुर्विधानि भूतानि मातापितृसम्भवानि।", "आहारजान्यात्मकृतानि चैव सर्वस्य सर्वाणि भवन्ति देहे॥"], "गर्भ के [वायु आदि] चार भूत चार प्रकार के होते हैं — माता से, पिता से, आहार से और आत्मा के कर्म से उत्पन्न; ये सब सबके देह में होते हैं।")}

{shloka("sha2", "२९", ["बीजात्मकर्माशयकालदोषैर्मातुस्तथाऽऽहारविहारदोषैः।", "कुर्वन्ति दोषा विविधानि दुष्टाः संस्थानवर्णेन्द्रियवैकृतानि॥"], "बीज, आत्मा के कर्म, आशय और काल के दोषों से तथा माता के आहार-विहार के दोषों से दुष्ट दोष [गर्भ में] आकृति, वर्ण और इन्द्रियों की अनेक विकृतियाँ करते हैं।")}

{shloka("sha2", "३१", ["भूतैश्चतुर्भिः सहितः सुसूक्ष्मैर्मनोजवो देहमुपैति देहात्।", "कर्मात्मकत्वान्न तु तस्य दृश्यं दिव्यं विना दर्शनमस्ति रूपम्॥"], "अत्यन्त सूक्ष्म चार भूतों के साथ, मन के वेग से [आत्मा] एक देह से दूसरे देह में जाता है; कर्म से बँधा होने के कारण उसका रूप दिव्य दृष्टि के बिना दिखाई नहीं देता।")}

### 4.6 Causes of disease, दैव and पौरुष, the अरोग पुरुष

{shloka("sha2", "४०", ["प्रज्ञापराधो विषमास्तथाऽर्था हेतुस्तृतीयः परिणामकालः।", "सर्वामयानां त्रिविधा च शान्तिर्ज्ञानार्थकालाः समयोगयुक्ताः॥"], "प्रज्ञापराध, विषम अर्थ [इन्द्रियार्थों का असम्यक् योग] और तीसरा कारण परिणाम-काल — [ये सब रोगों के हेतु हैं]; और सब रोगों की शान्ति भी तीन प्रकार की है — ज्ञान, अर्थ और काल का सम्यक् योग।")}

{shloka("sha2", "४४", ["दैवं पुरा यत् कृतमुच्यते तत् तत् पौरुषं यत्त्विह कर्म दृष्टम्।", "प्रवृत्तिहेतुर्विषमः स दृष्टो निवृत्तिहेतुर्हि समः स एव॥"], "पूर्व [जन्म] में जो किया गया, वह दैव कहलाता है; और यहाँ [इस जन्म में] जो कर्म दिखाई देता है, वह पौरुष है। वही [कर्म] विषम होने पर [रोग की] प्रवृत्ति का कारण और सम होने पर निवृत्ति का कारण देखा गया है।")}

{shloka("sha2", "४६–४७", ["नरो हिताहारविहारसेवी समीक्ष्यकारी विषयेष्वसक्तः।", "दाता समः सत्यपरः क्षमावानाप्तोपसेवी च भवत्यरोगः॥", "मतिर्वचः कर्म सुखानुबन्धं सत्त्वं विधेयं विशदा च बुद्धिः।", "ज्ञानं तपस्तत्परता च योगे यस्यास्ति तं नानुपतन्ति रोगाः॥"], "हितकर आहार-विहार का सेवन करने वाला, सोच-समझकर काम करने वाला, विषयों में अनासक्त, दानी, समदर्शी, सत्यपरायण, क्षमाशील और आप्त जनों की सेवा करने वाला मनुष्य निरोग रहता है। जिसकी बुद्धि, वाणी और कर्म सुख देने वाले हों, मन वश में हो, बुद्धि निर्मल हो, और जिसमें ज्ञान, तप तथा योग में तत्परता हो, उस पर रोग आक्रमण नहीं करते।")}

{box("key", "Seasonal शोधन (शा. २/४५): हेमन्त's चय is removed in वसन्त (कफ), ग्रीष्म's in वर्षा (वात), वर्षा's in शरद् (पित्त) — the person who does this 'never gets ऋतुज रोग'.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> शुक्र (वायु-अग्नि-भूमि-जल गुणपाद; ६ रस से) + आर्तव → **बीज**
> आर्तव अधिक → कन्या · शुक्र अधिक → पुत्र · बीज द्विधा → यमल · वायु बहुधा भेद → बहु-अपत्य
> गर्भ के भूत = मातृज · पितृज · आहारज · आत्मकृत (४ × ४)
> रोग हेतु = प्रज्ञापराध · विषम अर्थ · परिणाम-काल → शान्ति = ज्ञान · अर्थ · काल का समयोग""",
    clinical="""
**अतुल्यगोत्र**: consanguineous marriage raises the risk of autosomal recessive disorders (thalassaemia, metabolic diseases); genetic counselling today gives the same advice.
**सद्योगृहीत गर्भ लक्षण** — ptyalism, heaviness, fatigue, drowsiness and nausea are the presumptive signs of early pregnancy; confirmation is by urine/serum hCG and ultrasound.
**Twins**: modern embryology separates monozygotic (one zygote splits) from dizygotic (two ova); चरक's "बीज splits in two" is closest to monozygotic twinning. Sex is decided by the sperm's X/Y chromosome, not by the relative amount of शुक्र and आर्तव — learn the classical view as text, not as physiology.
**द्विरेता / षण्ड** correspond broadly to disorders of sex development and hypogonadism; the mapping is approximate.""",
    exam=dict(
        weight="Sharira 2 gives 5-mark short notes: शुक्र लक्षण, यमल उत्पत्ति, अष्ट विकृति, सद्योगृहीत गर्भ लक्षण, अरोग पुरुष लक्षण.",
        long=["Describe the factors responsible for a healthy progeny and the causes of congenital anomalies as per अतुल्यगोत्रीय अध्याय."],
        short=["सद्योगृहीत गर्भ लक्षण", "Eight sexual विकृति (द्विरेता आदि)", "यमल गर्भ — चरक", "दैव और पौरुष", "रोगों के तीन हेतु और तीन शान्ति"],
        viva=["Why is the chapter called अतुल्यगोत्रीय?", "From how many रस is शुक्र formed?", "Which विकृति results when वायु destroys the fetal शुक्राशय?", "Name the four kinds of भूत of the embryo."],
    ),
    mistakes=[
        "Writing that शुक्र has all five भूत गुण. चरक names four — **वायु, अग्नि, भूमि, जल** (आकाश is not listed in शा. २/४).",
        "Listing सुश्रुत's ऋतु-क्षेत्र-अम्बु-बीज as चरक's answer. चरक's list here has six: शुक्र, असृक्, आत्मा, आशय, काल, उपचार.",
    ],
    q=[
        ("चरक के अनुसार शुक्र किसके गुण-पादों वाला है?", ["वायु, अग्नि, भूमि, जल", "पाँचों महाभूत", "केवल जल और पृथ्वी", "त्रिदोष"], 0, "वाय्वग्निभूम्यब्गुणपादवत्तत् — च. शा. २/४"),
        ("शुक्राधिक बीज के दो भाग होने पर", ["दो पुत्र", "दो कन्याएँ", "एक पुत्र एक कन्या", "द्विरेता"], 0, "शुक्राधिकं द्वैधमुपैति बीजं यस्याः सुतौ सा सहितौ प्रसूते — च. शा. २/१३"),
        ("'निष्ठीविका, गौरव, अङ्गसाद' किसके लक्षण हैं?", ["सद्योगृहीत गर्भ", "रक्तगुल्म", "आसन्न प्रसव", "गर्भ-स्राव"], 0, "च. शा. २/२३"),
        ("रोगों के तीन हेतुओं में नहीं है", ["दैवव्यपाश्रय", "प्रज्ञापराध", "विषम अर्थ", "परिणाम काल"], 0, "प्रज्ञापराधो विषमास्तथाऽर्था हेतुस्तृतीयः परिणामकालः — च. शा. २/४०"),
    ],
))

# ------------------------------------------------------------ शारीर ३ खुड्डीकागर्भावक्रान्ति
NOTES.append(dict(
    book="sha", n=3, slug="khuddika-garbhavakranti-shad-garbhakara-bhava",
    title="खुड्डीकागर्भावक्रान्ति शारीर (षड् गर्भकर भाव — मातृज, पितृज, आत्मज, सात्म्यज, रसज, सत्त्वज)",
    unit="Cha.Sha.03 — Khuddika garbhavakranti Adhyaya (y2-sa2-37) · Paper I · term 2",
    glance="""
खुड्डीका means "the smaller" — this is the short chapter on गर्भावक्रान्ति (descent of the self into the embryo); chapter 4 is the "great" one.
आत्रेय first states the conditions of conception and says the embryo arises from the union of six factors (षड् गर्भकर भाव).
भरद्वाज objects point by point — the embryo is not from mother, father, self, सात्म्य or रस, and there is no औपपादुक सत्त्व (mind that comes from outside).
आत्रेय refutes him and lists exactly which body parts and qualities come from each of the six — the classic मातृज-पितृज-आत्मज-सात्म्यज-रसज-सत्त्वज lists.
It ends by establishing that the आत्मा is the knower and the cause, even when the senses are absent (as in sleep).""",
    objectives=[
        "State the conditions of conception and the role of जीव in गर्भावक्रान्ति.",
        "Summarise भरद्वाज's objections and आत्रेय's reply (समुदाय).",
        "List the मातृज, पितृज, आत्मज, सात्म्यज, रसज and सत्त्वज भाव.",
        "Explain औपपादुक सत्त्व and its three kinds.",
    ],
    terms=[
        ("गर्भावक्रान्ति", "descent of the self into the embryo; conception", "च. शा. ३/१"),
        ("खुड्डीका", "small, short (chapter)", "च. शा. ३/१"),
        ("ऋतुकाल", "fertile period after menstruation", "च. शा. ३/३"),
        ("औपपादुक सत्त्व", "mind that joins the embryo from outside", "च. शा. ३/३, १३"),
        ("समुदाय", "coming together of all factors", "च. शा. ३/५"),
        ("मातृज / पितृज", "derived from mother / father", "च. शा. ३/६–७"),
        ("सात्म्य", "what is wholesome by habit", "च. शा. ३/११"),
        ("सत्त्व", "mind", "च. शा. ३/१३"),
    ],
    core=f"""
### 4.1 Conception — आत्रेय's statement

{shloka("sha3", "३", ["पुरुषस्यानुपहतरेतसः स्त्रियाश्चाप्रदुष्टयोनिशोणितगर्भाशयाया यदा भवति संसर्गः ऋतुकाले, यदा चानयोस्तथायुक्ते संसर्गे शुक्रशोणितसंसर्गमन्तर्गर्भाशयगतं जीवोऽवक्रामति सत्त्वसम्प्रयोगात्तदा गर्भोऽभिनिर्वतेते,"], "जब अदूषित शुक्र वाले पुरुष और अदूषित योनि, शोणित तथा गर्भाशय वाली स्त्री का ऋतुकाल में संसर्ग होता है, और उस संसर्ग में गर्भाशय के भीतर पहुँचे शुक्र-शोणित के मेल में सत्त्व [मन] के संयोग से जीव अवतरित होता है, तब गर्भ बनता है।", part=True)}

{box("key", "Three must meet: **शुक्र + शोणित + जीव (with सत्त्व)** inside the गर्भाशय during ऋतुकाल. After this the गर्भ grows by सात्म्य and रस and proper care, and is born 'with all senses, full body, strength, colour, mind and compactness'.")}

### 4.2 The debate and the verdict

भरद्वाज argues (शा. ३/४): if parents made the child, those who long for sons would never be childless; the self cannot create itself (born or unborn); if the child came from सात्म्य or रस, all who take wholesome food would have children; and a mind coming from another world would remember it. So, he says, the गर्भ is अमातृज, अपितृज, अनात्मज, असात्म्यज, अरसज.

{shloka("sha3", "५", ["नेति भगवानात्रेयः, सर्वेभ्य एभ्यो भावेभ्यः समुदितेभ्यो गर्भोऽभिनिर्वर्तते॥"], "भगवान् आत्रेय ने कहा — नहीं; इन सब भावों के एक साथ मिलने [समुदाय] से ही गर्भ बनता है।")}

### 4.3 The six गर्भकर भाव and what each gives

{shloka("sha3", "६", ["यानि खल्वस्य गर्भस्य मातृजानि, यानि चास्य मातृतः सम्भवतः सम्भवन्ति, तान्यनुव्याख्यास्यामः; तद्यथा- त्वक्च लोहितं च मांसं च मेदश्च नाभिश्च हृदयं च क्लोम च यकृच्च प्लीहा च वृक्कौ च बस्तिश्च पुरीषाधानं चामाशयश्च पक्वाशयश्चोत्तरगुदं चाधरगुदं च क्षुद्रान्त्रं च स्थूलान्त्रं च वापा च वपावहनं चेति"], "इस गर्भ के जो मातृज भाव हैं, जो माता से उत्पन्न होते हैं, उन्हें कहेंगे — त्वचा, रक्त, मांस, मेद, नाभि, हृदय, क्लोम, यकृत्, प्लीहा, वृक्क, बस्ति, पुरीषाधान, आमाशय, पक्वाशय, उत्तरगुद, अधरगुद, क्षुद्रान्त्र, स्थूलान्त्र, वपा और वपावहन।")}

{shloka("sha3", "७", ["यानि खल्वस्य गर्भस्य पितृजानि, यानि चास्य पितृतः सम्भवतः सम्भवन्ति, तान्यनुव्याख्यास्यामः; तद्यथा- केशश्मश्रुनखलोमदन्तास्थिसिरास्नायुधमन्यः शुक्रं चेति"], "इस गर्भ के जो पितृज भाव हैं, उन्हें कहेंगे — केश, श्मश्रु, नख, लोम, दाँत, अस्थि, सिरा, स्नायु, धमनी और शुक्र।")}

{shloka("sha3", "१०", ["तद्यथा- तासु तासु योनिषूत्पत्तिरायुरात्मज्ञानं मन इन्द्रियाणि प्राणापानौ प्रेरणं धारणमाकृतिस्वरवर्णविशेषाः सुखदुःखे इच्छाद्वेषौ चेतना धृतिर्बुद्धिः स्मृतिरहङ्कारः प्रयत्नश्चेति"], "[आत्मज भाव] जैसे — उन-उन योनियों में उत्पत्ति, आयु, आत्मज्ञान, मन, इन्द्रियाँ, प्राण-अपान, प्रेरणा, धारण, आकृति-स्वर-वर्ण की विशेषताएँ, सुख-दुःख, इच्छा-द्वेष, चेतना, धृति, बुद्धि, स्मृति, अहङ्कार और प्रयत्न।", part=True)}

{shloka("sha3", "११", ["तद्यथा- आरोग्यमनालस्यमलोलुपत्वमिन्द्रियप्रसादः स्वरवर्णबीजसम्पत् प्रहर्षभूयस्त्वं चेति"], "[सात्म्यज भाव] जैसे — आरोग्य, आलस्य का अभाव, अलोलुपता, इन्द्रियों की प्रसन्नता, स्वर-वर्ण-बीज की सम्पत् और अधिक प्रहर्ष।", part=True)}

{shloka("sha3", "१२", ["तद्यथा- शरीरस्याभिनिर्वृत्तिरभिवृद्धिः प्राणानुबन्धस्तृप्तिः पुष्टिरुत्साहश्चेति"], "[रसज भाव] जैसे — शरीर का बनना, बढ़ना, प्राणों का बने रहना, तृप्ति, पुष्टि और उत्साह।", part=True)}

{shloka("sha3", "१३", ["तद्यथा- भक्तिः शीलं शौचं द्वेषः स्मृतिर्मोहस्त्यागो मात्सर्यं शौर्यं भयं क्रोधस्तन्द्रोत्साहस्तैक्ष्ण्यं मार्दवं गाम्भीर्यमनवस्थितत्वमित्येवमादयश्चान्ये,"], "[सत्त्वज भाव] जैसे — भक्ति [रुचि], शील, शौच, द्वेष, स्मृति, मोह, त्याग, मात्सर्य, शौर्य, भय, क्रोध, तन्द्रा, उत्साह, तीक्ष्णता, मृदुता, गम्भीरता, अस्थिरता और ऐसे ही अन्य।", part=True)}

{box("mem", "**Soft & hollow from mother, hard & fixed from father**: मातृज = soft tissues and hollow viscera (त्वक्, रक्त, मांस, मेद, हृदय, यकृत्, प्लीहा, आन्त्र…); पितृज = hard, fixed parts (केश, नख, दन्त, अस्थि, सिरा, स्नायु, धमनी, शुक्र).")}

### 4.4 औपपादुक सत्त्व

सत्त्व joins जीव to the body; when it is about to leave, शील changes, भक्ति turns, senses suffer, strength falls, diseases grow — and without it प्राण departs. It is of three kinds: शुद्ध, राजस, तामस (शा. ३/१३, detailed in शा. ४/३६–४०). The chapter closes: न ह्येको वर्तते भावो वर्तते नाप्यहेतुकः — nothing acts alone or without cause (शा. ३/२४).
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> | भाव | gives |
> |---|---|
> | मातृज | त्वक्, रक्त, मांस, मेद, नाभि, हृदय, क्लोम, यकृत्, प्लीहा, वृक्क, बस्ति, आशय, गुद, आन्त्र, वपा |
> | पितृज | केश, श्मश्रु, नख, लोम, दन्त, अस्थि, सिरा, स्नायु, धमनी, शुक्र |
> | आत्मज | योनि-उत्पत्ति, आयु, मन, इन्द्रिय, प्राणापान, आकृति-स्वर-वर्ण, सुख-दुःख, इच्छा-द्वेष, बुद्धि, स्मृति… |
> | सात्म्यज | आरोग्य, अनालस्य, अलोलुपता, इन्द्रिय-प्रसाद, स्वर-वर्ण-बीज सम्पत् |
> | रसज | शरीर-निर्वृत्ति, वृद्धि, प्राणानुबन्ध, तृप्ति, पुष्टि, उत्साह |
> | सत्त्वज | भक्ति, शील, शौच, स्मृति, शौर्य, भय, क्रोध… |""",
    clinical="""
The मातृज/पितृज split is a classical teaching device, not genetics: every tissue carries both parents' chromosomes. But the idea that a healthy child needs healthy gametes (अनुपहत रेतस्, अप्रदुष्ट योनि-शोणित-गर्भाशय), good maternal nutrition (रसज) and habits (सात्म्यज) matches modern preconception care — folic acid, control of anaemia and diabetes, avoiding alcohol and tobacco.
"Development of Origins of Health and Disease" (DOHaD) research shows maternal nutrition shapes the child's later health — a modern echo of the रसज भाव.""",
    exam=dict(
        weight="षड् गर्भकर भाव (मातृज आदि) is among the most frequent 10-mark questions of Sharira; any one list is a 5-mark short note.",
        long=["Describe the षड् गर्भकर भाव with the मातृज, पितृज, आत्मज, सात्म्यज, रसज and सत्त्वज lists, as per खुड्डीकागर्भावक्रान्ति."],
        short=["मातृज भाव", "पितृज भाव", "औपपादुक सत्त्व", "भरद्वाज का पूर्वपक्ष"],
        viva=["What does खुड्डीका mean?", "Who raises objections in this chapter?", "Is हृदय मातृज or पितृज?", "Name two रसज भाव."],
    ),
    mistakes=[
        "Putting हृदय or मांस among पितृज. हृदय, मांस, रक्त are **मातृज**; अस्थि, केश, दन्त, सिरा are **पितृज**.",
        "Calling इन्द्रिय and मन सत्त्वज. In this chapter मन and इन्द्रिय are listed as **आत्मज**; सत्त्वज are mental traits (भक्ति, शील, शौर्य…).",
    ],
    q=[
        ("चरक के अनुसार पितृज भाव", ["अस्थि", "हृदय", "मांस", "यकृत्"], 0, "केशश्मश्रुनखलोमदन्तास्थिसिरास्नायुधमन्यः शुक्रं चेति — च. शा. ३/७"),
        ("'अनालस्य, अलोलुपत्व' किस भाव से हैं?", ["सात्म्यज", "रसज", "आत्मज", "मातृज"], 0, "च. शा. ३/११"),
        ("खुड्डीकागर्भावक्रान्ति में पूर्वपक्ष रखने वाले", ["भरद्वाज", "काङ्कायन", "भद्रकाप्य", "मारीचि कश्यप"], 0, "च. शा. ३/४"),
        ("शरीर की अभिनिर्वृत्ति और पुष्टि किस भाव से?", ["रसज", "सत्त्वज", "पितृज", "सात्म्यज"], 0, "च. शा. ३/१२"),
    ],
))

# ------------------------------------------------------------ शारीर ४ महतीगर्भावक्रान्ति
NOTES.append(dict(
    book="sha", n=4, slug="mahati-garbhavakranti-masanumasika-vriddhi-sattva",
    title="महतीगर्भावक्रान्ति शारीर (गर्भ परिभाषा, मासानुमासिक वृद्धि, दौहृद, गर्भ विकृति, सत्त्व भेद)",
    unit="Cha.Sha.04 — Mahatee garbhavakranti Adhyaya (y2-sa2-38) · Paper I · term 2",
    glance="""
The "great" गर्भावक्रान्ति answers eight questions: where the embryo comes from, when it is called गर्भ, what it is made of, how it grows month by month, what makes it grow, and why it is not born, dies in the womb or is deformed.
गर्भ = शुक्र + शोणित + जीव in the कुक्षि; it is a समुदाय of the five महाभूत and the seat of चेतना.
It gives the मासानुमासिक गर्भ वृद्धि (month-wise growth) from खेटभूत (month 1) to delivery (month 9–10), with द्वैहृदय्य (दौहृद) in month 4 and the अगण्य (unreliable) 8th month.
It explains बीज-बीजभाग-बीजभागावयव दुष्टि (वन्ध्या, पूतिप्रजा, वार्ता) and the दोष of शरीर (वात-पित्त-कफ) and सत्त्व (रजस्-तमस्).
It ends with the 16 सत्त्व types — 7 शुद्ध, 6 राजस, 3 तामस.""",
    objectives=[
        "Define गर्भ and its पाञ्चभौतिक composition.",
        "Describe मासानुमासिक गर्भ वृद्धि and the mother's corresponding signs.",
        "Explain द्वैहृदय्य / दौहृद and how it is managed.",
        "Explain बीज, बीजभाग, बीजभागावयव दुष्टि and their results.",
        "List the 16 सत्त्व भेद (शुद्ध ७, राजस ६, तामस ३).",
    ],
    terms=[
        ("गर्भ", "embryo/fetus — शुक्र-शोणित-जीव in the womb", "च. शा. ४/५"),
        ("खेटभूत", "mucoid, phlegm-like mass (month 1)", "च. शा. ४/९"),
        ("घन / पेशी / अर्बुद", "compact / elongated / round mass (month 2)", "च. शा. ४/१०"),
        ("द्वैहृदय्य (दौहृद)", "the two-hearted state; pregnancy cravings", "च. शा. ४/१५"),
        ("अगण्य", "not to be counted on (8th month)", "च. शा. ४/२४"),
        ("बीजभाग", "the part of the seed that forms an organ", "च. शा. ४/३०"),
        ("वार्ता", "intersex female-like offspring", "च. शा. ४/३०"),
        ("सत्त्व", "mind — शुद्ध, राजस, तामस", "च. शा. ४/३६"),
    ],
    core=f"""
### 4.1 The eight questions and the definition of गर्भ

{shloka("sha4", "३", ["यतश्च गर्भः सम्भवति, यस्मिंश्च गर्भसञ्ज्ञा, यद्विकारश्च गर्भः, यया चानुपूर्व्याऽभिनिर्वर्तते कुक्षौ, यश्चास्य वृद्धिहेतुः, यतश्चास्याजन्म भवति, यतश्च जायमानः कुक्षौ विनाशं प्राप्नोति, यतश्च कार्त्स्न्येनाविनश्यन् विकृतिमापद्यते, तदनुव्याख्यास्यामः॥"], "गर्भ जिससे उत्पन्न होता है, किस अवस्था में उसे 'गर्भ' कहते हैं, गर्भ किसका विकार है, किस क्रम से कुक्षि में बनता है, उसकी वृद्धि का कारण क्या है, किससे उसका जन्म नहीं होता, किससे जन्म लेते समय कुक्षि में नष्ट होता है, और किससे पूरी तरह नष्ट हुए बिना विकृत हो जाता है — यह सब हम कहेंगे।")}

{shloka("sha4", "५", ["शुक्रशोणितजीवसंयोगे तु खलु कुक्षिगते गर्भसञ्ज्ञा भवति॥"], "शुक्र, शोणित और जीव का संयोग जब कुक्षि में होता है, तब उसकी 'गर्भ' संज्ञा होती है।")}

{shloka("sha4", "६", ["गर्भस्तु खल्वन्तरिक्षवाय्वग्नितोयभूमिविकारश्चेतनाधिष्ठानभूतः।"], "गर्भ आकाश, वायु, अग्नि, जल और भूमि का विकार है और चेतना का अधिष्ठान है।", part=True)}

### 4.2 मासानुमासिक गर्भ वृद्धि

{shloka("sha4", "९", ["स सर्वगुणवान् गर्भत्वमापन्नः प्रथमे मासि सम्मूर्च्छितः सर्वधातुकलुषीकृतः खेटभूतो भवत्यव्यक्तविग्रहः सदसद्भूताङ्गावयवः॥"], "सब गुणों से युक्त होकर गर्भ बना वह पहले मास में सब धातुओं से मिश्रित, गाढ़ा होकर खेट [कफ-जैसे पिण्ड] के समान होता है; उसका आकार अव्यक्त होता है और अंग-अवयव [सूक्ष्म रूप से] होते हुए भी नहीं-से [अप्रकट] होते हैं।")}

{shloka("sha4", "१०", ["द्वितीये मासि घनः सम्पद्यते पिण्डः पेश्यर्बुदं वा।", "तत्र घनः पुरुषः, पेशी स्त्री, अर्बुदं नपुंसकम्॥"], "दूसरे मास में वह घन [ठोस] होकर पिण्ड, पेशी या अर्बुद बनता है। उनमें घन [पिण्ड] से पुरुष, पेशी से स्त्री और अर्बुद से नपुंसक होता है।")}

{shloka("sha4", "११", ["तृतीये मासि सर्वेन्द्रियाणि सर्वाङ्गावयवाश्च यौगपद्येनाभिनिर्वर्तन्ते॥"], "तीसरे मास में सब इन्द्रियाँ और सब अंग-अवयव एक साथ प्रकट होते हैं।")}

| मास | गर्भ (शा. ४/९–२५) | गर्भिणी |
|---|---|---|
| १ | खेटभूत, अव्यक्त विग्रह | — |
| २ | घन — पिण्ड (♂), पेशी (♀), अर्बुद (नपुंसक) | — |
| ३ | सब इन्द्रिय, अङ्ग-अवयव युगपत्; चेतना में वेदना → **द्वैहृदय्य** | दौहृद |
| ४ | स्थिरत्व | गुरुगात्रता |
| ५ | मांस-शोणित उपचय सबसे अधिक | कार्श्य |
| ६ | बल-वर्ण उपचय | बल-वर्ण हानि |
| ७ | सब भावों से आप्यायन | सर्वाकार क्लान्ति |
| ८ | ओज का माता-गर्भ में बार-बार आदान-प्रदान | मुहुर्मुहुः मुदा / म्लान — **अगण्य** मास |
| ९–१० | प्रसव काल (नवम मास के पहले दिन से दशम तक) | — |

{shloka("sha4", "२४", ["अष्टमे मासि गर्भश्च मातृतो गर्भतश्च माता रसहारिणीभिः संवाहिनीभिर्मुहुर्मुहुरोजः परस्परत आददाते गर्भस्यासम्पूर्णत्वात् ।", "तं चैवार्थमभिसमीक्ष्याष्टमं मासमगण्यमित्याचक्षते कुशलाः॥"], "आठवें मास में गर्भ माता से और माता गर्भ से, रस ले जाने वाली संवाहिनी [नाड़ियों] द्वारा, बार-बार परस्पर ओज ग्रहण करते हैं, क्योंकि गर्भ अभी अपूर्ण होता है। इसी बात को देखकर कुशल [वैद्य] आठवें मास को 'अगण्य' [जिस पर भरोसा न किया जाए] कहते हैं।")}

{shloka("sha4", "२५", ["तस्मिन्नेकदिवसातिक्रान्तेऽपि नवमं मासमुपादाय प्रसवकालमित्याहुरादशमान्मासात्।"], "उस [आठवें मास] के एक दिन भी बीत जाने पर, नवें मास से लेकर दसवें मास तक प्रसव-काल कहा जाता है।", part=True)}

### 4.3 द्वैहृदय्य (दौहृद)

{shloka("sha4", "१५", ["मातृजं चास्य हृदयं मातृहृदयेनाभिसम्बद्धं भवति रसवाहिनीभिः संवाहिनीभिः; तस्मात्तयोस्ताभिर्भक्तिः संस्पन्दते ।", "तच्चैव कारणमवेक्षमाणा न द्वैहृदय्यस्य विमानितं गर्भमिच्छन्ति कर्तुम्।"], "इस [गर्भ] का मातृज हृदय रस ले जाने वाली संवाहिनी नाड़ियों से माता के हृदय से जुड़ा रहता है; इसलिए उनके द्वारा दोनों की इच्छा [भक्ति] एक साथ स्पन्दित होती है। इसी कारण को देखते हुए [विद्वान्] द्वैहृदय्य [दो हृदय वाली स्त्री की इच्छा] का अनादर करना नहीं चाहते।", part=True)}

{box("key", "दौहृद rule (शा. ४/१७–१९): give her whatever she desires except what harms the गर्भ; if the craving is intense, give even the unwholesome thing **mixed with something wholesome**. Suppressing it provokes वायु, which can kill or deform the गर्भ.")}

### 4.4 Defects of बीज — why a child is not born or is deformed

{shloka("sha4", "३०", ["यदा ह्यस्याः शोणिते गर्भाशयबीजभागः प्रदोषमापद्यते, तदा वन्ध्यां जनयति; यदा पुनरस्याः शोणिते गर्भाशयबीजभागावयवः प्रदोषमापद्यते, तदा पूतिप्रजां जनयति;"], "जब उस [माता] के शोणित में गर्भाशय बनाने वाला बीजभाग दूषित होता है, तब वह वन्ध्या [कन्या] को जन्म देती है; जब गर्भाशय-बीजभाग का अवयव दूषित होता है, तब पूतिप्रजा [जिसकी सन्तान मर जाती है ऐसी कन्या] को जन्म देती है।", part=True)}

The same verse goes on: if, in addition, part of the बीजभाग that makes female features is spoiled, the child is वार्ता (female-looking but not a woman); पिता's बीज defects give वन्ध्य, पूतिप्रज and तृणपुत्रिक sons (शा. ४/३१).

### 4.5 दोष of शरीर and सत्त्व; the sixteen सत्त्व types

{shloka("sha4", "३४", ["तत्र त्रयः शरीरदोषा वातपित्तश्लेष्माणः, ते शरीरं दूषयन्ति; द्वौ पुनः सत्त्वदोषौ रजस्तमश्च, तौ सत्त्वं दूषयतः।"], "शरीर के तीन दोष हैं — वात, पित्त और श्लेष्मा; वे शरीर को दूषित करते हैं। सत्त्व [मन] के दो दोष हैं — रजस् और तमस्; वे सत्त्व को दूषित करते हैं।", part=True)}

{shloka("sha4", "३६", ["त्रिविधं खलु सत्त्वं- शुद्धं, राजसं, तामसमिति।", "तत्र शुद्धमदोषमाख्यातं कल्याणांशत्वात्, राजसं सदोषमाख्यातं रोषांशत्वात्, तामसमपि सदोषमाख्यातं मोहांशत्वात्।"], "सत्त्व तीन प्रकार का है — शुद्ध, राजस और तामस। उनमें शुद्ध को कल्याणकारी अंश वाला होने से निर्दोष कहा गया है; राजस को रोष-अंश वाला होने से सदोष, और तामस को भी मोह-अंश वाला होने से सदोष कहा गया है।", part=True)}

| शुद्ध (७) | राजस (६) | तामस (३) |
|---|---|---|
| ब्राह्म, आर्ष, ऐन्द्र, याम्य, वारुण, कौबेर, गान्धर्व | आसुर, राक्षस, पैशाच, सार्प, प्रैत, शाकुन | पाशव, मात्स्य, वानस्पत्य |

{box("mem", "**7-6-3 = 16** सत्त्व. शुद्ध = देवता/ऋषि नाम; राजस = demons & creatures of greed; तामस = animal, fish, plant.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> शुक्र + शोणित + जीव (कुक्षि में) = **गर्भ** (पञ्चमहाभूत विकार, चेतनाधिष्ठान)
> मास १ खेट → २ घन/पेशी/अर्बुद → ३ इन्द्रिय-अङ्ग (दौहृद) → ४ स्थिर → ५ मांस-रक्त → ६ बल-वर्ण → ७ सर्व भाव → ८ ओज अस्थिर (अगण्य) → ९–१० प्रसव
> बीज → बीजभाग → बीजभागावयव दुष्टि → वन्ध्या · पूतिप्रजा · वार्ता""",
    clinical="""
**Month-wise development** — month 1: blastocyst/embryonic disc (no recognisable form, like खेट); month 2: organogenesis begins; month 3: all organ systems laid down and fetal movements begin to be perceptible on ultrasound; months 4–6: growth, quickening around 18–20 weeks; month 7 onward: fat deposition and maturation.
**अगण्य अष्टम मास** — modern obstetrics treats 32–36 weeks as preterm; survival is good with neonatal care, but the classical warning that an 8th-month birth is risky reflects pre-NICU reality.
**दौहृद** — pregnancy cravings and pica are common; the instruction to satisfy them safely matches counselling against restricting diet, while screening for pica of non-food items (iron deficiency).
**बीजभाग दुष्टि** is the closest classical idea to a genetic or chromosomal defect in a germ cell — a useful teaching bridge.""",
    exam=dict(
        weight="मासानुमासिक गर्भ वृद्धि (10 marks) and दौहृद, सत्त्व भेद, गर्भ परिभाषा (5 marks each) are among the commonest Sharira questions.",
        long=["Describe the month-wise development of गर्भ as per महतीगर्भावक्रान्ति and compare it with modern embryology.", "Describe the 16 types of सत्त्व with their features."],
        short=["दौहृद / द्वैहृदय्य", "अगण्य अष्टम मास", "बीज-बीजभाग-बीजभागावयव दुष्टि", "गर्भ की परिभाषा"],
        viva=["What is the गर्भ like in the first month?", "In which month does the mother become कृश?", "What does पेशी in the second month indicate?", "How many शुद्ध सत्त्व are there?"],
    ),
    mistakes=[
        "Saying limbs form one after another. चरक: in the third month all इन्द्रिय and अङ्ग appear **यौगपद्येन** (together).",
        "Mixing the 5th and 6th months: 5th = मांस-शोणित उपचय (mother becomes कृश); 6th = बल-वर्ण उपचय (mother loses बल-वर्ण).",
        "Counting the सत्त्व types as 3 only. The three kinds have 7 + 6 + 3 = **16** examples.",
    ],
    q=[
        ("दूसरे मास में 'पेशी' आकार किसका सूचक?", ["स्त्री", "पुरुष", "नपुंसक", "यमल"], 0, "घनः पुरुषः, पेशी स्त्री, अर्बुदं नपुंसकम् — च. शा. ४/१०"),
        ("अगण्य मास", ["अष्टम", "सप्तम", "नवम", "षष्ठ"], 0, "अष्टमं मासमगण्यमित्याचक्षते कुशलाः — च. शा. ४/२४"),
        ("राजस सत्त्व के भेद", ["६", "७", "३", "१६"], 0, "च. शा. ४/३८"),
        ("पञ्चम मास में गर्भिणी में विशेष", ["कार्श्य", "गुरुगात्रता", "बल-वर्ण हानि", "क्लान्ति"], 0, "तस्मात्तदा गर्भिणी कार्श्यमापद्यते विशेषेण — च. शा. ४/२१"),
    ],
))

# ------------------------------------------------------------ शारीर ५ पुरुषविचय
NOTES.append(dict(
    book="sha", n=5, slug="purushavichaya-loka-purusha-samya-moksha",
    title="पुरुषविचय शारीर (लोक-पुरुष साम्य, प्रवृत्ति-निवृत्ति, सत्यबुद्धि, मोक्ष)",
    unit="Cha.Sha.05 — Purushavichaya Shareera Adhyaya (y2-sa2-39) · Paper I · term 2",
    glance="""
पुरुषविचय means "examination of the person". Its central statement: पुरुषोऽयं लोकसम्मितः — the person is a replica of the universe.
Both are made of six धातु (पृथ्वी, जल, तेज, वायु, आकाश and ब्रह्म/अव्यक्त); each element of the cosmos has its counterpart in the body.
Seeing the whole world in oneself and oneself in the world gives सत्यबुद्धि (true knowledge) — this is the purpose of the comparison.
प्रवृत्ति (worldly involvement) is rooted in मोह, इच्छा, द्वेष and कर्म and is दुःख; निवृत्ति is अपवर्ग / मोक्ष.
The chapter lists the steps for the seeker (मुमुक्षु) and the qualities of the purified सत्त्व that leads to ब्रह्म.""",
    objectives=[
        "Explain the लोक-पुरुष साम्य सिद्धान्त and its six धातु.",
        "Give the bodily counterparts of the cosmic elements.",
        "Explain the purpose of the सामान्य उपदेश — सत्यबुद्धि.",
        "Describe the roots of प्रवृत्ति and the nature of निवृत्ति / मोक्ष.",
        "Relate सत्त्व शुद्धि to मोक्ष with the mirror and sun similes.",
    ],
    terms=[
        ("लोकसम्मित", "equal to / a model of the universe", "च. शा. ५/३"),
        ("षड्धातु", "six elements — पञ्चमहाभूत + ब्रह्म/अव्यक्त", "च. शा. ५/४"),
        ("अन्तरात्मा", "inner self — counterpart of ब्रह्म", "च. शा. ५/५"),
        ("प्रवृत्ति", "engagement in worldly action; bondage", "च. शा. ५/८, १०"),
        ("निवृत्ति / अपवर्ग", "withdrawal; final release", "च. शा. ५/८, ११"),
        ("सत्यबुद्धि", "true knowledge — prवृत्ति is दुःख, निवृत्ति सुख", "च. शा. ५/८"),
        ("मुमुक्षु", "seeker of liberation", "च. शा. ५/१२"),
    ],
    core=f"""
### 4.1 पुरुष is लोकसम्मित

{shloka("sha5", "३", ["‘पुरुषोऽयं लोकसम्मितः’ इत्युवाच भगवान् पुनर्वसुरात्रेयः।"], "भगवान् पुनर्वसु आत्रेय ने कहा — 'यह पुरुष लोक के समान है'।", part=True)}

{shloka("sha5", "४", ["षड्धातवः समुदिताः ‘पुरुष’ इति शब्दं लभन्ते; तद्यथा- पृथिव्यापस्तेजो वायुराकाशं ब्रह्म चाव्यक्तमिति, एत एव च षड्धातवः समुदिताः ‘पुरुष’ इति शब्दं लभन्ते॥"], "छह धातु मिलकर 'पुरुष' शब्द प्राप्त करते हैं — पृथ्वी, जल, तेज, वायु, आकाश और अव्यक्त ब्रह्म; यही छह धातु मिलकर 'पुरुष' कहलाते हैं।")}

{shloka("sha5", "५", ["तस्य पुरुषस्य पृथिवी मूर्तिः, आपः क्लेदः, तेजोऽभिसन्तापः, वायुः प्राणः, वियत् सुषिराणि, ब्रह्म अन्तरात्मा।"], "उस पुरुष में पृथ्वी मूर्ति [ठोस आकार] है, जल क्लेद [गीलापन] है, तेज अभिसन्ताप [ताप] है, वायु प्राण है, आकाश सुषिर [छिद्र] है और ब्रह्म अन्तरात्मा है।", part=True)}

| लोक (cosmos) | पुरुष (person) |
|---|---|
| पृथ्वी | मूर्ति (solid form) |
| आप् | क्लेद (moisture) |
| तेज | अभिसन्ताप (heat) |
| वायु | प्राण |
| आकाश | सुषिर (hollow spaces) |
| ब्रह्म | अन्तरात्मा |
| प्रजापति, इन्द्र, आदित्य, रुद्र, सोम… | सत्त्व (मन), अहङ्कार, आदान, रोष, प्रसाद… (शा. ५/५) |

### 4.2 Why the comparison? — सत्यबुद्धि

{shloka("sha5", "८", ["प्रवृत्तिर्दुःखं, निवृत्तिः सुखमिति यज्ज्ञानमुत्पद्यते तत् सत्यम्।"], "'प्रवृत्ति दुःख है, निवृत्ति सुख है' — यह जो ज्ञान उत्पन्न होता है, वही सत्य [बुद्धि] है।", part=True)}

{box("key", "Purpose (शा. ५/७–८): one who sees the whole world in himself and himself in the whole world understands that he alone is the doer of his सुख-दुःख. This knowledge — सर्वलोकसामान्यज्ञान — produces सत्यबुद्धि, which leads to शान्ति.")}

### 4.3 Roots of प्रवृत्ति; निवृत्ति = मोक्ष

{shloka("sha5", "१०", ["भगवानुवाच- मोहेच्छाद्वेषकर्ममूला प्रवृत्तिः।"], "भगवान् ने कहा — प्रवृत्ति का मूल मोह, इच्छा, द्वेष और कर्म है।", part=True)}

{shloka("sha5", "११", ["निवृत्तिरपवर्गः; तत् परं प्रशान्तं तत्तदक्षरं तद्ब्रह्म स मोक्षः॥"], "निवृत्ति अपवर्ग है; वही परम शान्त है, वही अक्षर है, वही ब्रह्म है, वही मोक्ष है।", part=True)}

From प्रवृत्ति arise अहङ्कार, सङ्ग, संशय, अभिसम्प्लव, अभ्यवपात, विप्रत्यय, अविशेष and अनुपाय (शा. ५/१०) — eight faults that bind the person.

### 4.4 Purification of सत्त्व

{shloka("sha5", "१३–१४", ["एतैरविमलं सत्त्वं शुद्ध्युपायैर्विशुध्यति।", "मृज्यमान इवादर्शस्तैलचेलकचादिभिः॥", "ग्रहाम्बुदरजोधूमनीहारैरसमावृतम्।", "यथाऽर्कमण्डलं भाति भाति सत्त्वं तथाऽमलम्॥"], "इन शुद्धि के उपायों से मलिन सत्त्व वैसे ही शुद्ध होता है, जैसे तैल, वस्त्र, केश आदि से रगड़ा जाता दर्पण। जैसे ग्रह [राहु], बादल, धूल, धुएँ और कुहरे से न ढका हुआ सूर्य-मण्डल चमकता है, वैसे ही निर्मल सत्त्व चमकता है।")}

{shloka("sha5", "१६", ["शुद्धसत्त्वस्य या शुद्धा सत्या बुद्धिः प्रवर्तते।", "यया भिनत्त्यतिबलं महामोहमयं तमः॥"], "शुद्ध सत्त्व वाले की जो शुद्ध सत्य बुद्धि प्रवृत्त होती है, उससे वह अत्यन्त बलवान् महामोह-रूपी अन्धकार को भेद देता है।")}

{shloka("sha5", "२३", ["विपापं विरजः शान्तं परमक्षरमव्ययम्।", "अमृतं ब्रह्म निर्वाणं पर्यायैः शान्तिरुच्यते॥"], "विपाप, विरज, शान्त, परम, अक्षर, अव्यय, अमृत, ब्रह्म, निर्वाण — इन पर्यायों से शान्ति [मोक्ष] कही जाती है।")}

{box("mem", "Steps of the मुमुक्षु (शा. ५/१२, outline): approach a teacher → follow his teaching → अग्नि-सेवा, धर्मशास्त्र → सत्सङ्ग, दुर्जन त्याग → सत्य, अहिंसा, ब्रह्मचर्य → इन्द्रिय-निग्रह, ध्यान → स्मृति of the true nature of things.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> लोक ⇄ पुरुष (षड्धातु: पृथ्वी-मूर्ति · जल-क्लेद · तेज-सन्ताप · वायु-प्राण · आकाश-सुषिर · ब्रह्म-अन्तरात्मा)
> सामान्य ज्ञान → **सत्यबुद्धि** → प्रवृत्ति (मोह-इच्छा-द्वेष-कर्म = दुःख) ✗ → निवृत्ति (अपवर्ग = मोक्ष) ✓
> सत्त्व शुद्धि = दर्पण का मार्जन · बादल रहित सूर्य""",
    clinical="""
The लोक-पुरुष साम्य is the theoretical basis for treating the body with substances from nature (सामान्य-विशेष सिद्धान्त) and for seasonal regimens — the body's heat, moisture and movement change with the sun, rain and wind outside.
Modern parallels: chronobiology (circadian and seasonal rhythms of hormones, blood pressure, mood), the "exposome" (sum of environmental exposures shaping health), and planetary-health thinking. These are parallels, not equivalents.""",
    exam=dict(
        weight="लोक-पुरुष साम्य सिद्धान्त is a frequent 10-mark question; प्रवृत्ति-निवृत्ति and मोक्ष are 5-mark short notes.",
        long=["Explain the लोक-पुरुष साम्य सिद्धान्त as per पुरुषविचय शारीर and its significance in Ayurveda."],
        short=["षड्धातुज पुरुष", "प्रवृत्ति के मूल", "सत्यबुद्धि", "मोक्ष के पर्याय"],
        viva=["What is the bodily counterpart of वायु?", "What are the roots of प्रवृत्ति?", "What is निवृत्ति called?", "Which simile is used for सत्त्व शुद्धि?"],
    ),
    mistakes=[
        "Listing the six धातु as पञ्चमहाभूत + मन. The sixth is **ब्रह्म / अव्यक्त** (counterpart: अन्तरात्मा).",
        "Calling प्रवृत्ति 'activity' in a good sense. Here प्रवृत्ति means worldly bondage and is **दुःख**.",
    ],
    q=[
        ("पुरुष में आकाश का प्रतिरूप", ["सुषिर", "प्राण", "क्लेद", "मूर्ति"], 0, "वियत् सुषिराणि — च. शा. ५/५"),
        ("प्रवृत्ति का मूल नहीं है", ["ज्ञान", "मोह", "इच्छा", "द्वेष"], 0, "मोहेच्छाद्वेषकर्ममूला प्रवृत्तिः — च. शा. ५/१०"),
        ("'निवृत्तिरपवर्गः' — अपवर्ग का अर्थ", ["मोक्ष", "रोग", "आहार", "स्वप्न"], 0, "च. शा. ५/११"),
        ("सत्त्व शुद्धि के लिए उपमा", ["दर्पण का मार्जन", "अग्नि में स्वर्ण", "जल में कमल", "वृक्ष का बीज"], 0, "मृज्यमान इवादर्शः — च. शा. ५/१३"),
    ],
))

# ------------------------------------------------------------ शारीर ६ शरीरविचय
NOTES.append(dict(
    book="sha", n=6, slug="shariravichaya-sharira-dhatu-samya-garbha-poshana",
    title="शरीरविचय शारीर (शरीर परिभाषा, धातु साम्य, वृद्धिकर भाव, आहार परिणामकर भाव, गर्भ पोषण, काल-अकाल मृत्यु)",
    unit="Cha.Sha.06 — Sareeravichaya Adhyaya (y2-sa2-40) · Paper I · term 2",
    glance="""
शरीरविचय (examination of the body) is studied because knowing the body tells the physician what helps it.
It defines शरीर as चेतनाधिष्ठानभूत, पञ्चमहाभूतविकारसमुदायात्मक and समयोगवाहि; disease is धातु वैषम्य and treatment aims at धातु साम्य.
It gives the rule of सामान्य (similar increases) and विशेष (opposite decreases), the factors of शरीर वृद्धि, बल वृद्धि and आहार परिणाम.
It answers which organ forms first in the fetus (each ऋषि's view; धन्वन्तरि: all together), how the fetus lies and is nourished through नाभि नाडी and अपरा.
It closes with काल and अकाल मृत्यु and the span of life — 100 years in this age.""",
    objectives=[
        "Define शरीर and explain धातु वैषम्य and धातु साम्य.",
        "Apply the सामान्य-विशेष rule to धातु वृद्धि-ह्रास.",
        "List the शरीर वृद्धिकर, बल वृद्धिकर and आहार परिणामकर भाव with their actions.",
        "Describe the views on the first-formed organ, fetal position and fetal nutrition.",
        "Explain काल and अकाल मृत्यु.",
    ],
    terms=[
        ("शरीर", "body — seat of consciousness, made of five भूत", "च. शा. ६/४"),
        ("समयोगवाहि", "that which holds its parts in balance", "च. शा. ६/४"),
        ("धातु वैषम्य / साम्य", "imbalance / balance of धातु", "च. शा. ६/४–५"),
        ("सामान्य / विशेष", "similarity increases, dissimilarity decreases", "च. शा. ६/१०"),
        ("आहार परिणामकर भाव", "factors that transform food", "च. शा. ६/१४–१५"),
        ("अपरा", "placenta", "च. शा. ६/२३"),
        ("अकाल मृत्यु", "untimely death", "च. शा. ६/२८"),
    ],
    core=f"""
### 4.1 शरीर — definition; वैषम्य and साम्य

{shloka("sha6", "४", ["तत्र शरीरं नाम चेतनाधिष्ठानभूतं पञ्चमहाभूतविकारसमुदायात्मकं समयोगवाहि ।", "यदा ह्यस्मिञ् शरीरे धातवो वैषम्यमापद्यन्ते तदा क्लेशं विनाशं वा प्राप्नोति।", "वैषम्यगमनं हि पुनर्धातूनां वृद्धिह्रासगमनमकार्त्स्न्येन प्रकृत्या च॥"], "शरीर वह है जो चेतना का अधिष्ठान है, पाँच महाभूतों के विकारों का समुदाय है और [अपने धातुओं को] सम योग में रखता है। जब इस शरीर में धातु विषमता को प्राप्त होते हैं, तब वह क्लेश या विनाश को पाता है। धातुओं का वैषम्य में जाना उनका [प्राकृत मान से] पूर्ण या अंशतः बढ़ना-घटना है।", part=True)}

{box("key", "Treatment's single goal (शा. ६/५–७): **धातुसाम्य**. Healthy people also keep it by using रस-गुण and food opposite to देश, काल and आत्मगुण.")}

### 4.2 सामान्य-विशेष applied to धातु

{shloka("sha6", "१०", ["एवमेव सर्वधातुगुणानां सामान्ययोगाद्वृद्धिः, विपर्ययाद्ध्रासः।"], "इसी प्रकार सब धातुओं के गुणों की वृद्धि सामान्य [समान गुण] के योग से और ह्रास विपर्यय [विपरीत गुण] से होती है।", part=True)}

So मांस increases most by मांस, रक्त by रक्त, मेद by मेद, अस्थि by तरुणास्थि, मज्जा by मज्जा, शुक्र by शुक्र, गर्भ by आम गर्भ (शा. ६/१०); where the similar substance is not at hand, use what has most similar गुण; even कर्म (activity) can increase a धातु.

### 4.3 वृद्धिकर, बलवृद्धिकर, आहार परिणामकर भाव

{shloka("sha6", "१२", ["कार्त्स्न्येन शरीरवृद्धिकरास्त्विमे भावा भवन्ति; तद्यथा- कालयोगः, स्वभावसंसिद्धिः, आहारसौष्ठवम्, अविघातश्चेति॥"], "सम्पूर्ण शरीर की वृद्धि करने वाले ये भाव हैं — काल-योग [उचित आयु], स्वभाव-संसिद्धि, आहार-सौष्ठव और अविघात [बाधा का अभाव]।")}

{shloka("sha6", "१४–१५", ["तद्यथा- ऊष्मा, वायुः, क्लेदः, स्नेहः, कालः, समयोगश्चेति ॥", "तद्यथा- ऊष्मा पचति, वायुरपकर्षति, क्लेदः शैथिल्यमापादयति, स्नेहो मार्दवं जनयति, कालः पर्याप्तिमभिनिर्वर्तयति, समयोगस्त्वेषां परिणामधातुसाम्यकरः सम्पद्यते॥"], "[आहार परिणामकर भाव] — ऊष्मा, वायु, क्लेद, स्नेह, काल और समयोग। ऊष्मा पचाती है, वायु [आहार को] पास लाता है, क्लेद शिथिलता [ढीलापन] लाता है, स्नेह मृदुता उत्पन्न करता है, काल पूर्णता देता है, और इनका समयोग परिणाम और धातु-साम्य करता है।", part=True)}

{box("mem", "बलवृद्धिकर भाव (शा. ६/१३) — 12: बलवान् देश/काल में जन्म, सुख कालयोग, बीज-क्षेत्र गुण, आहार, शरीर, सात्म्य, सत्त्व सम्पत्, स्वभावसंसिद्धि, यौवन, कर्म, संहर्ष. आहार परिणामकर — **ऊ-वा-क्ले-स्ने-का-स** (6).")}

### 4.4 The fetus — first organ, position, nutrition

{shloka("sha6", "२१", ["शिरः पूर्वमभिनिर्वर्तते कुक्षाविति कुमारशिरा भरद्वाजः पश्यति, सर्वेन्द्रियाणां तदधिष्ठानमिति कृत्वा;", "सर्वाङ्गाभिनिर्वृत्तिर्युगपदिति धन्वन्तरिः; तदुपपन्नं, सर्वाङ्गानां तुल्यकालाभिनिर्वृत्तत्वाद्धृदयप्रभृतीनाम्।"], "कुमारशिरा भरद्वाज मानते हैं कि कुक्षि में पहले सिर बनता है, क्योंकि वह सब इन्द्रियों का अधिष्ठान है; … धन्वन्तरि के मत में सब अंग एक साथ बनते हैं — और यही उचित है, क्योंकि हृदय आदि सब अंग एक ही काल में बनते हैं।", part=True)}

| आचार्य | first organ | reason |
|---|---|---|
| कुमारशिरा भरद्वाज | शिर | seat of all इन्द्रिय |
| काङ्कायन (बाह्लीक) | हृदय | seat of चेतना |
| भद्रकाप्य | नाभि | path of आहार |
| भद्रशौनक | पक्वाशय-गुद | seat of मारुत |
| बडिश | हस्त-पाद | instruments of action |
| जनक वैदेह | इन्द्रिय | seats of बुद्धि |
| मारीचि कश्यप | cannot be known | परोक्ष |
| धन्वन्तरि ✓ | all together | accepted by आत्रेय |

{shloka("sha6", "२२", ["गर्भस्तु खलु मातुः पृष्ठाभिमुख ऊर्ध्वशिराः सङ्कुच्याङ्गान्यास्तेऽन्तःकुक्षौ ॥"], "गर्भ माता की पीठ की ओर मुख किए, सिर ऊपर रखकर, अंगों को सिकोड़कर कुक्षि के भीतर रहता है।")}

{shloka("sha6", "२३", ["नाभ्यां ह्यस्य नाडी प्रसक्ता, नाड्यां चापरा, अपरा चास्य मातुः प्रसक्ता हृदये,", "स्त्रिया ह्यापन्नगर्भायास्त्रिधा रसः प्रतिपद्यते- स्वशरीरपुष्टये, स्तन्याय, गर्भवृद्धये च।"], "इसकी नाभि में नाड़ी जुड़ी है, नाड़ी में अपरा, और अपरा माता के हृदय से जुड़ी है; … गर्भवती स्त्री का रस तीन भागों में जाता है — अपने शरीर की पुष्टि, स्तन्य और गर्भ की वृद्धि के लिए।", part=True)}

### 4.5 काल and अकाल मृत्यु; आयु

{shloka("sha6", "२८–२९", ["तस्मादुभयमस्ति- काले मृत्युरकाले च; नैकान्तिकमत्र।", "वर्षशतं खल्वायुषः प्रमाणमस्मिन् काले॥"], "इसलिए दोनों हैं — काल में मृत्यु और अकाल में मृत्यु; इसमें एकान्त [एक ही नियम] नहीं है। इस युग में आयु का प्रमाण सौ वर्ष है।", part=True)}

{box("key", "If there were no अकाल मृत्यु, all आयु would be fixed, and then मन्त्र, औषध, रसायन and avoiding danger would be useless (शा. ६/२८). Full आयु depends on प्रकृति-गुण-आत्म सम्पत् and सात्म्य सेवन (६/३०).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> शरीर = चेतनाधिष्ठान + पञ्चभूत समुदाय + समयोगवाहि → धातु वैषम्य = रोग · धातु साम्य = आरोग्य (चिकित्सा का लक्ष्य)
> सामान्य → वृद्धि · विशेष → ह्रास
> आहार परिणाम: ऊष्मा पचति · वायु अपकर्षति · क्लेद शैथिल्य · स्नेह मार्दव · काल पर्याप्ति · समयोग साम्य
> गर्भ पोषण: माता का हृदय → अपरा → नाडी → नाभि; रस त्रिधा (स्वपुष्टि · स्तन्य · गर्भ)""",
    clinical="""
**Homeostasis** is the modern counterpart of धातु साम्य — disease as departure from the balanced internal state.
**सामान्य-विशेष** — "like increases like" underlies dietary therapy: protein-rich food for muscle wasting, iron-rich liver/meat for anaemia.
**Digestion**: ऊष्मा ≈ enzymatic/thermal breakdown, वायु ≈ peristalsis, क्लेद ≈ secretions that soften, स्नेह ≈ lubrication, काल ≈ transit time.
**Fetal nutrition** through placenta (अपरा) and umbilical cord (नाडी) is exactly as described; fetal position in the third trimester is mostly cephalic, i.e. head down — चरक's ऊर्ध्वशिराः describes the earlier months, and the fetus turns (परिवृत्य अवाक्शिरा) at birth (शा. ६/२४).
**अकाल मृत्यु** = preventable/premature mortality — the basis of public-health action.""",
    exam=dict(
        weight="शरीर परिभाषा, आहार परिणामकर भाव, गर्भ पोषण and काल-अकाल मृत्यु are regular 5-mark questions; the first-organ debate is a favourite viva and MCQ.",
        long=["Define शरीर. Describe धातु साम्य and the factors responsible for शरीर वृद्धि, बल वृद्धि and आहार परिणाम as per शरीरविचय."],
        short=["आहार परिणामकर भाव", "Different views on the first-formed organ of the fetus", "गर्भ पोषण", "काल-अकाल मृत्यु"],
        viva=["Which आचार्य holds that शिर forms first?", "Whose view does आत्रेय accept?", "What does वायु do in आहार परिणाम?", "Into how many parts does the pregnant woman's रस divide?"],
    ),
    mistakes=[
        "Answering 'हृदय' as चरक's first organ. That is काङ्कायन's view; आत्रेय accepts **धन्वन्तरि** — all organs form together.",
        "Confusing शरीर वृद्धिकर (4 भाव) with बल वृद्धिकर (12 भाव) lists.",
    ],
    q=[
        ("आहार परिणाम में 'अपकर्षति' कौन?", ["वायु", "ऊष्मा", "क्लेद", "स्नेह"], 0, "वायुरपकर्षति — च. शा. ६/१५"),
        ("गर्भ में सब अंग एक साथ बनते हैं — किसका मत?", ["धन्वन्तरि", "कुमारशिरा भरद्वाज", "काङ्कायन", "भद्रकाप्य"], 0, "च. शा. ६/२१"),
        ("'नाभि पहले बनती है' — किसका मत?", ["भद्रकाप्य", "बडिश", "जनक वैदेह", "मारीचि कश्यप"], 0, "नाभिरिति भद्रकाप्यः, आहारागम इति कृत्वा — च. शा. ६/२१"),
        ("चरक के अनुसार इस काल में आयु प्रमाण", ["१०० वर्ष", "१२० वर्ष", "८० वर्ष", "१००० वर्ष"], 0, "वर्षशतं खल्वायुषः प्रमाणमस्मिन् काले — च. शा. ६/२९"),
    ],
))

# ------------------------------------------------------------ शारीर ७ शरीरसङ्ख्या
NOTES.append(dict(
    book="sha", n=7, slug="sharirasankhya-tvak-asthi-pranayatana-anjali-pramana",
    title="शरीरसङ्ख्या शारीर (षट् त्वचा, ३६० अस्थि, प्राणायतन, कोष्ठाङ्ग, प्रत्यङ्ग, अञ्जलि प्रमाण)",
    unit="Cha.Sha.07 — Sareerasankhya sareera Adhyaya (y2-sa2-41) · Paper I · term 2",
    glance="""
This is चरक's counting chapter: the whole body divided into its parts with their numbers.
Six layers of skin (षट् त्वचा), six अङ्ग, 360 bones (including teeth, sockets and nails), five इन्द्रियाधिष्ठान, 10 इन्द्रिय, one हृदय as the seat of चेतना.
Ten प्राणायतन (seats of life), fifteen कोष्ठाङ्ग (organs of the trunk), 56 प्रत्यङ्ग, nine महाछिद्र.
Then the 'inferable' counts — स्नायु 900, सिरा 700, धमनी 200, पेशी 400, मर्म 107, सन्धि 200 — and the अञ्जलि प्रमाण of the body fluids, from 10 अञ्जलि of उदक to ½ अञ्जलि of ओज.
Knowing the body part by part frees the physician from confusion (मोह).""",
    objectives=[
        "List चरक's six layers of skin and the disease seated in each.",
        "Recall the 360 अस्थि count and its basis (दन्त, उलूखल, नख included).",
        "List the 10 प्राणायतन and 15 कोष्ठाङ्ग.",
        "Recall the अञ्जलि प्रमाण of body fluids.",
        "Compare चरक's counts with सुश्रुत's.",
    ],
    terms=[
        ("त्वचा", "skin layer", "च. शा. ७/४"),
        ("षडङ्ग", "six parts — 2 बाहु, 2 सक्थि, शिरोग्रीव, अन्तराधि", "च. शा. ७/५"),
        ("प्राणायतन", "seats of प्राण / life", "च. शा. ७/९"),
        ("कोष्ठाङ्ग", "organs within the trunk", "च. शा. ७/१०"),
        ("प्रत्यङ्ग", "sub-parts", "च. शा. ७/११"),
        ("अञ्जलि", "the measure of the person's own two cupped hands", "च. शा. ७/१५"),
        ("दृश्य / तर्क्य", "countable by sight / to be inferred", "च. शा. ७/१४"),
    ],
    core=f"""
### 4.1 Six layers of skin

{shloka("sha7", "४", ["शरीरे षट् त्वचः; तद्यथा- उदकधरा त्वग्बाह्या, द्वितीया त्वसृग्धरा, तृतीया सिध्मकिलाससम्भवाधिष्ठाना, चतुर्थी दद्रूकुष्ठसम्भवाधिष्ठाना, पञ्चमी त्वलजीविद्रधिसम्भवाधिष्ठाना, षष्ठी तु यस्यां छिन्नायां ताम्यत्यन्ध इव च तमः प्रविशति यां चाप्यधिष्ठायारूंषि जायन्ते पर्वसु कृष्णरक्तानि स्थूलमूलानि दुश्चिकित्स्यतमानि च; इति षट् त्वचः।"], "शरीर में छह त्वचाएँ हैं — बाहरी उदकधरा; दूसरी असृग्धरा; तीसरी सिध्म और किलास की उत्पत्ति का स्थान; चौथी दद्रु और कुष्ठ की; पाँचवीं अलजी और विद्रधि की; और छठी वह जिसके कटने पर [रोगी] मूर्छित होता है, अन्धे की तरह अन्धकार में प्रवेश करता है, और जिसमें पर्वों [जोड़ों] पर काले-लाल, गहरी जड़ वाले, अत्यन्त दुश्चिकित्स्य अरुंषि [व्रण] होते हैं। ये छह त्वचाएँ हैं।", part=True)}

| त्वचा | name / disease seated |
|---|---|
| १ | उदकधरा (outermost) |
| २ | असृग्धरा |
| ३ | सिध्म, किलास |
| ४ | दद्रु, कुष्ठ |
| ५ | अलजी, विद्रधि |
| ६ | cut → तमः प्रवेश; अरुंषि at पर्व |

### 4.2 अस्थि — 360

{shloka("sha7", "६", ["त्रीणि सषष्टीनि शतान्यस्थ्नां सह दन्तोलूखलनखेन ।"], "दाँत, दन्त-उलूखल [दाँतों के गड्ढे] और नखों सहित अस्थियाँ तीन सौ साठ हैं।", part=True)}

{box("key", "360 = 32 दन्त + 32 दन्तोलूखल + 20 नख + 276 others (शा. ७/६). सुश्रुत: 300 (शल्यतन्त्र), noting that वेदवादी count 360 (सु. शा. ५) — चक्रपाणि says the difference comes from each tantra's purpose.")}

### 4.3 इन्द्रियाधिष्ठान, हृदय, प्राणायतन

{shloka("sha7", "८", ["हृदयं चेतनाधिष्ठानमेकम्॥"], "हृदय चेतना का एक [मात्र] अधिष्ठान है।")}

{shloka("sha7", "९", ["दश प्राणायतनानि; तद्यथा- मूर्धा, कण्ठः, हृदयं, नाभिः, गुदं, बस्तिः, ओजः, शुक्रं, शोणितं, मांसमिति।", "तेषु षट् पूर्वाणि मर्मसङ्ख्यातानि॥"], "दस प्राणायतन हैं — मूर्धा, कण्ठ, हृदय, नाभि, गुद, बस्ति, ओज, शुक्र, शोणित और मांस। इनमें पहले छह मर्मों में गिने जाते हैं।")}

{box("mem", "Two lists of 10 प्राणायतन: **शारीर ७** — मूर्धा, कण्ठ, हृदय, नाभि, गुद, बस्ति, ओज, शुक्र, शोणित, मांस. **सूत्र २९** — शङ्ख (2), मर्मत्रय (हृदय, बस्ति, शिर), कण्ठ, रक्त, शुक्र, ओज, गुद. शारीर ७ drops शङ्ख, adds नाभि and मांस.")}

### 4.4 कोष्ठाङ्ग, प्रत्यङ्ग, छिद्र

{shloka("sha7", "१०", ["पञ्चदश कोष्ठाङ्गानि; तद्यथा- नाभिश्च, हृदयं च, क्लोम च, यकृच्च, प्लीहा च, वृक्कौ च, बस्तिश्च, पुरीषाधारश्च, आमाशयश्च, पक्वाशयश्च, उत्तरगुदं च, अधरगुदं च, क्षुद्रान्त्रं च, स्थूलान्त्रं च, वपावहनं चेति॥"], "पन्द्रह कोष्ठाङ्ग हैं — नाभि, हृदय, क्लोम, यकृत्, प्लीहा, वृक्क, बस्ति, पुरीषाधार, आमाशय, पक्वाशय, उत्तरगुद, अधरगुद, क्षुद्रान्त्र, स्थूलान्त्र और वपावहन।")}

{shloka("sha7", "१२", ["नव महन्ति छिद्राणि- सप्त शिरसि, द्वे चाधः॥"], "नौ बड़े छिद्र हैं — सात सिर में और दो नीचे।")}

56 प्रत्यङ्ग are named in शा. ७/११ (जङ्घापिण्डिका, ऊरुपिण्डिका, स्फिच्, वृषण, शेफ, उखा, वङ्क्षण, कुकुन्दर … अक्षिवर्त्म, भ्रू, अवटु, पाणिपादहृदय).

### 4.5 तर्क्य counts and अञ्जलि प्रमाण

{shloka("sha7", "१४", ["तद्यथा- नव स्नायुशतानि, सप्त सिराशतानि, द्वे धमनीशते, चत्वारि पेशीशतानि, सप्तोत्तरं मर्मशतं, द्वे सन्धिशते,"], "जैसे — नौ सौ स्नायु, सात सौ सिरा, दो सौ धमनी, चार सौ पेशी, एक सौ सात मर्म, दो सौ सन्धि।", part=True)}

{shloka("sha7", "१५", ["यत्त्वञ्जलिसङ्ख्येयं तदुपदेक्ष्यामः; तत् परं प्रमाणमभिज्ञेयं, तच्च वृद्धिह्रासयोगि, तर्क्यमेव।"], "जो अञ्जलि से गिना जाता है, उसे कहेंगे; उसे परम [अधिकतम] प्रमाण समझना चाहिए; वह घटता-बढ़ता है, इसलिए अनुमान से ही जाना जाता है।", part=True)}

| द्रव्य | अञ्जलि (शा. ७/१५) |
|---|---|
| उदक | १० |
| रस (आहार परिणाम धातु) | ९ |
| शोणित | ८ |
| पुरीष | ७ |
| श्लेष्मा | ६ |
| पित्त | ५ |
| मूत्र | ४ |
| वसा | ३ |
| मेद | २ |
| मज्जा | १ |
| मस्तिष्क · शुक्र · श्लैष्मिक ओज | ½ each |

{box("mem", "From उदक to मज्जा the count falls **10 → 1** in order (उदक, रस, रक्त, पुरीष, श्लेष्मा, पित्त, मूत्र, वसा, मेद, मज्जा); then three halves — मस्तिष्क, शुक्र, ओज.")}

{shloka("sha7", "१९", ["शरीरसङ्ख्यां यो वेद सर्वावयवशो भिषक्।", "तदज्ञाननिमित्तेन स मोहेन न युज्यते॥"], "जो वैद्य शरीर की सङ्ख्या सब अवयवों के अनुसार जानता है, वह उसके अज्ञान से उत्पन्न मोह से युक्त नहीं होता।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> त्वचा ६ · अङ्ग ६ · अस्थि ३६० · इन्द्रियाधिष्ठान ५ · इन्द्रिय १० · हृदय १ · प्राणायतन १० · कोष्ठाङ्ग १५ · प्रत्यङ्ग ५६ · महाछिद्र ९
> तर्क्य: स्नायु ९०० · सिरा ७०० · धमनी २०० · पेशी ४०० · मर्म १०७ · सन्धि २००
> अञ्जलि: उदक १० → रस ९ → रक्त ८ → पुरीष ७ → कफ ६ → पित्त ५ → मूत्र ४ → वसा ३ → मेद २ → मज्जा १ → मस्तिष्क-शुक्र-ओज ½""",
    clinical="""
**Skin**: modern histology gives epidermis (with 5 strata) and dermis, then hypodermis; the six त्वचा are better read as depths at which different skin diseases sit (superficial pigmentary lesions → deep, scarring lesions) than as histological layers.
**Bones**: the adult skeleton has 206 bones; the higher classical counts include teeth, sockets, nails, cartilages and unfused ossification centres.
**Body water**: total body water is about 60% of body weight (≈42 L in a 70 kg adult); the अञ्जलि scale is a relative, person-specific measure ("स्वेनाञ्जलिप्रमाणेन"), useful for teaching proportion rather than litres.
**कोष्ठाङ्ग** map well onto thoracic and abdominal viscera; क्लोम is variously identified (pancreas, gall bladder, trachea, right lung) — note the debate.""",
    exam=dict(
        weight="षट् त्वचा and अञ्जलि प्रमाण are frequent 5-mark short notes; प्राणायतन and कोष्ठाङ्ग lists and the 360 अस्थि count are classic MCQs and viva questions.",
        long=["Describe the शरीर सङ्ख्या as per चरक — त्वचा, अस्थि, प्राणायतन, कोष्ठाङ्ग, प्रत्यङ्ग and अञ्जलि प्रमाण."],
        short=["षट् त्वचा (चरक)", "दश प्राणायतन (शारीर ७ vs सूत्र २९)", "अञ्जलि प्रमाण", "पञ्चदश कोष्ठाङ्ग"],
        viva=["How many bones does चरक count?", "Which skin layer is the seat of दद्रु and कुष्ठ?", "How many अञ्जलि of रस?", "Name the six प्राणायतन that are also मर्म."],
    ),
    mistakes=[
        "Writing सुश्रुत's 7 त्वचा and 300 अस्थि for चरक. चरक: **6 त्वचा, 360 अस्थि**.",
        "Giving ओज as 1 अञ्जलि. मज्जा is 1; मस्तिष्क, शुक्र and श्लैष्मिक ओज are **½ अञ्जलि** each.",
    ],
    q=[
        ("चरक के अनुसार अस्थि सङ्ख्या", ["३६०", "३००", "२०६", "१०७"], 0, "त्रीणि सषष्टीनि शतान्यस्थ्नां सह दन्तोलूखलनखेन — च. शा. ७/६"),
        ("चौथी त्वचा किसका अधिष्ठान?", ["दद्रु, कुष्ठ", "सिध्म, किलास", "अलजी, विद्रधि", "अरुंषि"], 0, "च. शा. ७/४"),
        ("शारीर ७ के प्राणायतनों में नहीं है", ["शङ्ख", "नाभि", "मांस", "ओज"], 0, "च. शा. ७/९"),
        ("रस का अञ्जलि प्रमाण", ["९", "१०", "८", "६"], 0, "नवाञ्जलयः पूर्वस्याहारपरिणामधातोः — च. शा. ७/१५"),
    ],
))

# ------------------------------------------------------------ शारीर ८ जातिसूत्रीय
NOTES.append(dict(
    book="sha", n=8, slug="jatisutriya-garbhadhana-garbhini-paricharya-jatakarma",
    title="जातिसूत्रीय शारीर (गर्भाधान, पुंसवन, गर्भोपघातकर भाव, मासानुमासिक गर्भिणी परिचर्या, सूतिकागार, जातकर्म, धात्री)",
    unit="Cha.Sha.08 — Jathisutreeya Adhyaya (y2-sa2-42) · Paper I · term 2",
    glance="""
जातिसूत्रीय is चरक's practical obstetrics and child-care chapter — "the thread of birth" from preparation of the couple to the growing child.
It covers शोधन of the couple, rules for गर्भाधान (who should not conceive, ऋतुकाल conduct), पुंसवन and गर्भस्थापन, गर्भोपघातकर भाव (things that harm the fetus).
It gives गर्भिणी परिचर्या month by month (milk-based diet, बस्ति in month 8–9), management of गर्भस्राव and other complications.
It describes सूतिकागार (labour room) built before the ninth month, conduct of labour, अपरा पातन, नाल छेदन, जातकर्म, सूतिका परिचर्या.
It ends with नामकरण, दीर्घायु लक्षण of the child, धात्री परीक्षा, स्तन्य सम्पत् and दुष्टि, and कुमारागार.""",
    objectives=[
        "Describe preparation of the couple and conditions unfit for conception.",
        "Explain पुंसवन and list गर्भोपघातकर भाव.",
        "Describe मासानुमासिक गर्भिणी परिचर्या.",
        "Describe सूतिकागार, नाल छेदन and जातकर्म.",
        "Give धात्री परीक्षा and स्तन्य सम्पत्.",
    ],
    terms=[
        ("जातिसूत्र", "the thread (rules) of birth", "च. शा. ८/१"),
        ("पुंसवन", "rite/medication for a male child", "च. शा. ८/१९"),
        ("गर्भोपघातकर भाव", "factors harmful to the fetus", "च. शा. ८/२१"),
        ("अन्तर्वत्नी", "pregnant woman", "च. शा. ८/२२"),
        ("सूतिकागार", "labour room", "च. शा. ८/३३"),
        ("अपरा", "placenta", "च. शा. ८/४१"),
        ("जातकर्म", "rites for the newborn", "च. शा. ८/४६"),
        ("धात्री", "wet-nurse", "च. शा. ८/५२"),
        ("स्तन्य", "breast milk", "च. शा. ८/५४"),
    ],
    core=f"""
### 4.1 Purpose and preparation

{shloka("sha8", "३", ["स्त्रीपुंसयोरव्यापन्नशुक्रशोणितगर्भाशययोः श्रेयसीं प्रजामिच्छतोस्तदर्थाभिनिर्वृत्तिकरं कर्मोपदेक्ष्यामः॥"], "जिन स्त्री-पुरुष के शुक्र, शोणित और गर्भाशय दूषित नहीं हैं और जो श्रेष्ठ सन्तान चाहते हैं, उनके लिए उस उद्देश्य को पूरा करने वाला कर्म बताएँगे।")}

The couple is prepared with स्नेह, स्वेद, वमन, विरेचन, आस्थापन and अनुवासन; the man is given घृत-क्षीर with मधुर औषध, the woman तैल and माष (शा. ८/४–५).

{shloka("sha8", "६", ["तत्रात्यशिता क्षुधिता पिपासिता भीता विमनाः शोकार्ता क्रुद्धाऽन्यं च पुमांसमिच्छन्ती मैथुने चातिकामा वा न गर्भं धत्ते, विगुणां वा प्रजां जनयति।"], "उसमें, जो स्त्री अधिक खाए हुए, भूखी, प्यासी, डरी हुई, उदास, शोक से पीड़ित, क्रुद्ध, किसी अन्य पुरुष को चाहने वाली या मैथुन में अति-कामा हो, वह गर्भ धारण नहीं करती या गुणहीन सन्तान को जन्म देती है।", part=True)}

### 4.2 पुंसवन and गर्भस्थापन

{shloka("sha8", "१९", ["तस्मादापन्नगर्भां स्त्रियमभिसमीक्ष्य प्राग्व्यक्तीभावाद्गर्भस्य पुंसवनमस्यै दद्यात्।"], "इसलिए गर्भवती स्त्री को देखकर, गर्भ के व्यक्त [लिङ्ग प्रकट] होने से पहले उसे पुंसवन देना चाहिए।", part=True)}

Examples (शा. ८/१९): two fresh buds (शुङ्ग) of a न्यग्रोध grown in a cow-pen with two grains of माष or गौर सर्षप in curd, taken under पुष्य नक्षत्र; जीवक, ऋषभक, अपामार्ग, सहचर in milk. गर्भस्थापन — ऐन्द्री, शतवीर्या, सहस्रवीर्या, अमोघा, अव्यथा, अरिष्टा and similar drugs, and regular use of the जीवनीय drugs (शा. ८/२०; names as glossed by चक्रपाणि).

### 4.3 गर्भोपघातकर भाव

{shloka("sha8", "२१", ["गर्भोपघातकरास्त्विमे भावा भवन्ति; तद्यथा- उत्कटविषमकठिनासनसेविन्या वातमूत्रपुरीषवेगानुपरुन्धत्या दारुणानुचितव्यायामसेविन्यास्तीक्ष्णोष्णातिमात्रसेविन्याः प्रमिताशनसेविन्या गर्भो म्रियतेऽन्तः कुक्षेः, अकाले वा स्रंसते, शोषी वा भवति;"], "गर्भ को हानि पहुँचाने वाले ये भाव हैं — उकड़ूँ, विषम या कठोर आसन पर बैठने वाली, वात-मूत्र-पुरीष के वेगों को रोकने वाली, कठोर और अनभ्यस्त व्यायाम करने वाली, तीक्ष्ण-उष्ण और अधिक मात्रा का सेवन करने वाली, अल्प भोजन करने वाली स्त्री का गर्भ कुक्षि के भीतर मर जाता है, या असमय गिर जाता है, या सूख जाता है।", part=True)}

{shloka("sha8", "२२", ["पूर्णमिव तैलपात्रमसङ्क्षोभयताऽन्तर्वत्नी भवत्युपचर्या॥"], "गर्भवती की परिचर्या तेल से भरे पात्र की तरह, उसे बिना हिलाए-डुलाए [अत्यन्त सावधानी से] करनी चाहिए।", part=True)}

Further harms listed: falls, pressure, looking into pits and wells, jolting rides, unpleasant loud sounds; always sleeping supine (cord winds round the neck), मद्य (thirsty, forgetful, unsteady child), constant मधुर (प्रमेह, obesity, muteness), गोधा मांस (शर्करा, अश्मरी); the mother's emotions and habits shape the child's temperament, and whatever is the निदान of a disease, taken by her, gives a child prone to it (शा. ८/२१).

### 4.4 मासानुमासिक गर्भिणी परिचर्या

{shloka("sha8", "३२", ["प्रथमे मासे शङ्किता चेद्गर्भमापन्ना क्षीरमनुपस्कृतं मात्रावच्छीतं काले काले पिबेत्, सात्म्यमेव च भोजनं सायं प्रातश्च भुञ्जीत; द्वितीये मासे क्षीरमेव च मधुरौषधसिद्धं; तृतीये मासे क्षीरं मधुसर्पिर्भ्यामुपसंसृज्य; चतुर्थे मासे क्षीरनवनीतमक्षमात्रमश्नीयात्; पञ्चमे मासे क्षीरसर्पिः; षष्ठे मासे क्षीरसर्पिर्मधुरौषधसिद्धं; तदेव सप्तमे मासे।"], "पहले मास में गर्भ की शङ्का होते ही [स्त्री] बिना कुछ मिलाया हुआ ठण्डा दूध उचित मात्रा में समय-समय पर पिए और सुबह-शाम सात्म्य भोजन करे; दूसरे मास में मधुर औषधों से सिद्ध दूध; तीसरे मास में मधु और घी मिलाया दूध; चौथे मास में दूध से निकाला नवनीत अक्ष [लगभग १२ ग्राम] मात्रा में; पाँचवें मास में दूध से बना घी; छठे मास में मधुर औषधों से सिद्ध क्षीर-घृत; वही सातवें मास में।", part=True)}

{shloka("sha8", "३२", ["नवमे तु खल्वेनां मासे मधुरौषधसिद्धेन तैलेनानुवासयेत्।"], "नवें मास में उसे मधुर औषधों से सिद्ध तेल से अनुवासन [बस्ति] देनी चाहिए।", part=True)}

| मास | आहार / उपचार (च. शा. ८/३२) |
|---|---|
| १ | अनुपस्कृत शीत क्षीर; सात्म्य भोजन |
| २ | मधुर औषध सिद्ध क्षीर |
| ३ | क्षीर + मधु + सर्पि |
| ४ | क्षीर नवनीत (अक्ष मात्रा) |
| ५ | क्षीर सर्पि |
| ६–७ | मधुर औषध सिद्ध क्षीर सर्पि |
| ८ | क्षीर यवागू + सर्पि (भद्रकाप्य objects — पैङ्गल्य; आत्रेय: still give) |
| ९ | मधुर औषध सिद्ध तैल से अनुवासन; तैल पिचु योनि में |

### 4.5 सूतिकागार, labour, नाल छेदन, जातकर्म

{shloka("sha8", "३३", ["प्राक् चैवास्या नवमान्मासात् सूतिकागारं कारयेदपहृतास्थिशर्कराकपाले देशे प्रशस्तरूपरसगन्धायां भूमौ प्राग्द्वारमुदग्द्वारं वा"], "नवें मास से पहले ही उसके लिए सूतिकागार बनवाना चाहिए — ऐसी भूमि पर जहाँ से हड्डियाँ, कंकड़ और ठीकरे हटा दिए गए हों, जिसकी भूमि का रूप-रस-गन्ध प्रशस्त हो, और जिसका द्वार पूर्व या उत्तर की ओर हो।", part=True)}

{shloka("sha8", "४४", ["नाभिबन्धनात् प्रभृत्यष्टाङ्गुलमभिज्ञानं कृत्वा छेदनावकाशस्य द्वयोरन्तरयोः शनैर्गृहीत्वा तीक्ष्णेन रौक्मराजतायसानां छेदनानामन्यतमेनार्धधारेण छेदयेत्।"], "नाभि-बन्धन से आठ अङ्गुल पर चिह्न करके, काटने के स्थान के दोनों ओर धीरे से पकड़कर, सोने, चाँदी या लोहे के तीक्ष्ण, अर्धधार [एक ओर धार वाले] शस्त्र से [नाल] काटना चाहिए।", part=True)}

{shloka("sha8", "४६", ["अतोऽनन्तरं जातकर्म कुमारस्य कार्यम्।", "तद्यथा- मधुसर्पिषी मन्त्रोपमन्त्रिते यथाम्नायं प्रथमं प्राशितुं दद्यात्।"], "इसके बाद कुमार का जातकर्म करना चाहिए — जैसे मन्त्र से अभिमन्त्रित मधु और घी शास्त्र-विधि से पहले चटाने को देना।", part=True)}

### 4.6 धात्री and स्तन्य

{shloka("sha8", "५४", ["स्तन्यसम्पत्तु प्रकृतिवर्णगन्धरसस्पर्शम्, उदपात्रे च दुह्यमानमुदकं व्येति प्रकृतिभूतत्वात्; तत् पुष्टिकरमारोग्यकरं चेति"], "स्तन्य की सम्पत् [शुद्धता] यह है — प्राकृत वर्ण, गन्ध, रस और स्पर्श; और जल के पात्र में दुहने पर वह जल में घुल जाता है, क्योंकि वह प्राकृत है; ऐसा दूध पुष्टि और आरोग्य देने वाला है।", part=True)}

{box("mem", "धात्री (शा. ८/५२): समान वर्ण, युवा, विनम्र, निरोग, अव्यङ्ग, जीवित वत्सा और पुत्रवत्सा, दूध-सम्पन्न, सावधान, शुचि. स्तन्य दुष्टि is grouped under the three दोष and treated with वमन, विरेचन, आस्थापन, अनुवासन, a diet of यव, गोधूम, शालि, मुद्ग, कुलत्थ etc., क्षीरविशोधन and क्षीरजनन द्रव्य (शा. ८/५५–५७).")}

{shloka("sha8", "६९", ["शरीरं चिन्त्यते सर्वं दैवमानुषसम्पदा।", "सर्वभावैर्यतस्तस्माच्छारीरं स्थानमुच्यते॥"], "क्योंकि [इसमें] शरीर का सब प्रकार से — दैव और मानुष सम्पत् तथा सब भावों के साथ — चिन्तन किया जाता है, इसलिए इसे शारीर स्थान कहते हैं।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> दम्पती शोधन → गर्भाधान (ऋतुकाल, मनःप्रसाद) → पुंसवन (व्यक्ति से पहले) → गर्भस्थापन
> मास १–७: क्षीर क्रम (शीत क्षीर → मधुर सिद्ध → मधु-सर्पि → नवनीत → सर्पि → सिद्ध सर्पि)
> मास ८: क्षीर यवागू + सर्पि · मास ९: तैल अनुवासन + पिचु
> सूतिकागार (९वें मास से पहले) → प्रसव → अपरा पातन → नाल छेदन (८ अङ्गुल) → जातकर्म (मधु-सर्पि) → नामकरण (१०वें दिन) → धात्री / स्तन्य""",
    clinical="""
**Preconception care** (शोधन, healthy state of both partners) and avoiding conception under stress, hunger or illness match modern advice to optimise health before pregnancy.
**गर्भोपघातकर भाव** read like a modern list of risk factors: heavy unaccustomed exertion, trauma, excess heat, under-nutrition, alcohol (fetal alcohol spectrum disorder), prolonged supine position in late pregnancy (aorto-caval compression), stress.
**Milk-based diet** supplies protein and calcium; today it is combined with iron-folic acid and calcium supplements under the national programme (PMSMA / ANC guidelines).
**Cord cutting** with a clean sharp instrument at a measured distance and keeping the stump clean prevents neonatal tetanus and omphalitis — the core of WHO's "clean birth" practices. Delayed cord clamping is now recommended.
**Breast milk**: colostrum and exclusive breastfeeding for 6 months are standard; the classical water test of milk has no modern laboratory equivalent.""",
    exam=dict(
        weight="मासानुमासिक गर्भिणी परिचर्या (10 marks), गर्भोपघातकर भाव, सूतिकागार, धात्री परीक्षा, स्तन्य सम्पत्-दुष्टि (5 marks each) are among the most asked topics of the whole Sharira section.",
        long=["Describe मासानुमासिक गर्भिणी परिचर्या as per जातिसूत्रीय and its modern relevance.", "Describe सूतिकागार, प्रसव परिचर्या and जातकर्म as per चरक."],
        short=["गर्भोपघातकर भाव", "पुंसवन कर्म", "धात्री परीक्षा", "स्तन्य सम्पत्", "नाल छेदन विधि"],
        viva=["At what distance from the navel is the cord cut?", "Which drug is given in the 4th month?", "Who objects to क्षीर यवागू in the 8th month and why?", "When is the सूतिकागार built?"],
    ),
    mistakes=[
        "Saying अनुवासन बस्ति is given in the 8th month. चरक: क्षीर यवागू in the 8th, **तैल अनुवासन in the 9th** (with पिचु).",
        "Writing 'four अङ्गुल' for नाल छेदन. चरक marks **eight अङ्गुल** from the नाभि-बन्धन.",
        "Saying पुंसवन is given after the sex is known. It is given **प्राग्व्यक्तीभावात्** — before the गर्भ becomes manifest.",
    ],
    q=[
        ("चौथे मास में गर्भिणी को", ["क्षीर नवनीत (अक्ष मात्रा)", "क्षीर यवागू", "तैल अनुवासन", "अनुपस्कृत शीत क्षीर"], 0, "चतुर्थे मासे क्षीरनवनीतमक्षमात्रमश्नीयात् — च. शा. ८/३२"),
        ("नाल छेदन के लिए नाभि-बन्धन से दूरी", ["८ अङ्गुल", "४ अङ्गुल", "२ अङ्गुल", "१२ अङ्गुल"], 0, "अष्टाङ्गुलमभिज्ञानं कृत्वा — च. शा. ८/४४"),
        ("'पूर्णमिव तैलपात्रम्' किसके उपचार के लिए?", ["अन्तर्वत्नी", "सूतिका", "धात्री", "कुमार"], 0, "च. शा. ८/२२"),
        ("जातकर्म में पहले चटाया जाता है", ["मधु और सर्पि", "स्तन्य", "क्षीर", "सैन्धव"], 0, "मधुसर्पिषी … प्रथमं प्राशितुं दद्यात् — च. शा. ८/४६"),
    ],
))

INTRO_IN = "इन्द्रियस्थान (12 chapters) teaches अरिष्ट — fixed signs that death is near — so that the physician knows the remaining span of life (आयुषः प्रमाणावशेष) and does not start treatment where it cannot succeed."

# ------------------------------------------------------------ इन्द्रिय १ वर्णस्वरीय
NOTES.append(dict(
    book="in", n=1, slug="varnasvariya-prakriti-vikriti-varna-svara",
    title="वर्णस्वरीय इन्द्रिय (परीक्ष्य भाव, प्रकृति-विकृति, वर्ण और स्वर अरिष्ट)",
    unit="Cha.In.1 — Varnasvariyam Indriya Adhyaya (y2-sa2-43) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 1 lists the things to be examined for prognosis (वर्ण, स्वर, गन्ध, रस, स्पर्श, इन्द्रिय, सत्त्व, भक्ति… छाया, स्वप्न, दूत, औत्पातिक…) by प्रत्यक्ष, अनुमान and उपदेश.
प्रकृति (normal) is set by जाति, कुल, देश, काल, वय and the individual; विकृति (abnormal) is of three kinds — लक्षणनिमित्ता, लक्ष्यनिमित्ता and निमित्तानुरूपा (the true अरिष्ट).
It names four प्राकृत वर्ण and five वैकारिक वर्ण, normal and abnormal स्वर, and the prognostic signs when they change suddenly without cause.""",
    objectives=[
        "List the परीक्ष्य भाव of इन्द्रियस्थान and the three प्रमाण used.",
        "Explain प्रकृति (6 kinds) and the three kinds of विकृति.",
        "Name the प्राकृत and वैकारिक वर्ण and स्वर.",
        "Recognise the वर्ण and स्वर अरिष्ट.",
    ],
    terms=[
        ("अरिष्ट", "fatal prognostic sign", "च. इ. १/७"),
        ("प्रकृति", "normal state", "च. इ. १/५"),
        ("विकृति", "abnormal change", "च. इ. १/६"),
        ("निमित्तानुरूपा", "change that copies a cause but has none — the अरिष्ट", "च. इ. १/७"),
        ("वैकारिक वर्ण", "abnormal complexion", "च. इ. १/८"),
        ("मुमूर्षु", "one about to die", "च. इ. १/१६"),
    ],
    core=f"""
### 4.1 प्रकृति and विकृति

{shloka("in1", "५", ["तत्र प्रकृतिर्जातिप्रसक्ता च कुलप्रसक्ता च देशानुपातिनी च कालानुपातिनी च वयोऽनुपातिनी च प्रत्यात्मनियता चेति"], "उनमें प्रकृति [सामान्य अवस्था] जाति से, कुल से, देश के अनुसार, काल के अनुसार, वय के अनुसार और प्रत्येक व्यक्ति में नियत [स्वभाव से] होती है।", part=True)}

{shloka("in1", "६", ["विकृतिः पुनर्लक्षणनिमित्ता च लक्ष्यनिमित्ता च निमित्तानुरूपा च"], "विकृति फिर तीन प्रकार की है — लक्षणनिमित्ता [शरीर के जन्मजात लक्षणों से], लक्ष्यनिमित्ता [निदान में कहे प्रत्यक्ष कारण से] और निमित्तानुरूपा [कारण के अनुरूप दिखने वाली, पर बिना कारण के]।")}

{box("key", "Only **निमित्तानुरूपा विकृति** is अरिष्ट: a change that looks like the effect of a cause, appears without that cause, and points to the end of आयु. A change with a visible cause (लक्ष्यनिमित्ता) is not अरिष्ट.")}

### 4.2 वर्ण

{shloka("in1", "८", ["कृष्णः श्यामः श्यामावदातः अवदातश्चेति प्रकृतिवर्णाः शरीरस्य भवन्ति", "नीलश्यावताम्रहरितशुक्लाश्च वर्णाः शरीरस्य वैकारिका भवन्ति"], "कृष्ण, श्याम, श्यामावदात [साँवला-गोरा] और अवदात [गोरा] — ये शरीर के प्राकृत वर्ण हैं; नील, श्याव, ताम्र, हरित और शुक्ल — ये शरीर के वैकारिक वर्ण हैं।", part=True)}

{shloka("in1", "१७–१८", ["यस्य वैकारिको वर्णः शरीर उपपद्यते", "अर्धे वा यदि वा कृत्स्ने निमित्तं न च नास्ति सः", "नीलं वा यदि वा श्यावं ताम्रं वा यदि वाऽरुणम्", "मुखार्धमन्यथा वर्णो मुखार्धेऽरिष्टमुच्यते"], "जिसके आधे या पूरे शरीर में बिना कारण वैकारिक वर्ण उत्पन्न हो, वह नहीं रहता [जीवित नहीं रहता]। आधा मुख नीला, श्याव, ताम्र या अरुण हो और आधे मुख का वर्ण दूसरा हो — यह अरिष्ट कहा गया है।")}

{shloka("in1", "२३", ["यस्य नीलावुभावोष्ठो पक्वजाम्बवसन्निभौ", "मुमूर्षुरिति तं विद्यान्नरो धीरो गतायुषम्"], "जिसके दोनों ओठ पके जामुन के समान नीले हों, धीर मनुष्य उसे मुमूर्षु, गतायु जाने।")}

### 4.3 स्वर

{shloka("in1", "१४", ["हंसक्रौञ्चनेमिदुन्दुभिकलविङ्ककाककपोतजर्जरानुकाराः प्रकृतिस्वरा भवन्ति", "एडककलग्रस्ताव्यक्तगद्गदक्षामदीनानुकीर्णास्त्वातुराणां स्वरा वैकारिका"], "हंस, क्रौञ्च, रथ-चक्र, दुन्दुभि, कलविङ्क [गौरैया], काक, कपोत और जर्जर [फटे बर्तन] के समान — ये प्राकृत स्वर हैं; भेड़ जैसा, कल [अस्पष्ट], ग्रस्त [दबा], अव्यक्त, गद्गद, क्षाम [क्षीण], दीन और अनुकीर्ण [बिखरा] — ये रोगियों के वैकारिक स्वर हैं।", part=True)}

{shloka("in1", "२४", ["एको वा यदि वाऽनेको यस्य वैकारिकः स्वरः", "सहसोत्पद्यते जन्तोर्हीयमानस्य नास्ति सः"], "क्षीण होते जा रहे जिस प्राणी में एक या अनेक वैकारिक स्वर अचानक उत्पन्न हो, वह नहीं रहता।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> विकृति: लक्षणनिमित्ता (दैव-लक्षण) · लक्ष्यनिमित्ता (दृष्ट निदान) · **निमित्तानुरूपा = अरिष्ट**
> प्राकृत वर्ण ४: कृष्ण · श्याम · श्यामावदात · अवदात | वैकारिक ५: नील · श्याव · ताम्र · हरित · शुक्ल
> अरिष्ट: अर्ध-शरीर/अर्ध-मुख वर्णभेद · नील ओष्ठ (पक्व जम्बू) · सहसा वैकारिक स्वर""",
    clinical="""
Sudden cyanosis of lips (नील ओष्ठ like a ripe jamun), new pallor or jaundice and a sharp demarcation of colour between two halves of the body (e.g. limb ischaemia, mottling in shock) are recognised signs of serious illness. A sudden weak, hoarse or wet "gurgling" voice in a wasting patient suggests bulbar weakness or terminal secretions. Modern early-warning scores (NEWS2) formalise the same idea — sudden, unexplained deterioration predicts death.""",
    exam=dict(
        weight="Indriya questions are usually 5-mark short notes or MCQs; अरिष्ट definition and the three विकृति are favourites.",
        long=["Define अरिष्ट. Describe the परीक्ष्य भाव and वर्ण-स्वर अरिष्ट as per वर्णस्वरीय इन्द्रिय."],
        short=["Three kinds of विकृति", "प्राकृत and वैकारिक वर्ण", "प्राकृत and वैकारिक स्वर"],
        viva=["Which विकृति is अरिष्ट?", "Name the four प्राकृत वर्ण.", "Name any three प्राकृत स्वर."],
    ),
    mistakes=["Taking every वैकारिक वर्ण as अरिष्ट. It is अरिष्ट only when it appears **without a cause** (अनिमित्त) in a declining patient."],
    q=[
        ("अरिष्ट रूप विकृति", ["निमित्तानुरूपा", "लक्ष्यनिमित्ता", "लक्षणनिमित्ता", "प्रकृतिस्था"], 0, "च. इ. १/६–७"),
        ("वैकारिक वर्ण नहीं है", ["अवदात", "नील", "श्याव", "हरित"], 0, "च. इ. १/८"),
        ("पक्व जाम्बव जैसे नीले ओष्ठ", ["मुमूर्षु लक्षण", "पित्त प्रकृति", "कामला", "रक्तपित्त"], 0, "च. इ. १/२३"),
        ("प्राकृत स्वर का उदाहरण", ["हंस", "एडक", "गद्गद", "क्षाम"], 0, "च. इ. १/१४"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय २ पुष्पितक
NOTES.append(dict(
    book="in", n=2, slug="pushpitaka-arishta-gandha-rasa",
    title="पुष्पितक इन्द्रिय (अरिष्ट की पुष्प-फल उपमा, गन्ध और रस अरिष्ट)",
    unit="Cha.In.2 — Pushpitakam Indriya Adhyaya (y2-sa2-44) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 2 opens with the classic simile: as a flower (पुष्प) precedes fruit, so अरिष्ट precedes death; once an अरिष्ट appears, death follows, and no death comes without one.
A person who gives off many flower-like smells day and night is called पुष्पित — he dies within a year.
Unexplained, unnatural body odours (pleasant or foul) and change of the body's रस (too bitter or too sweet — known from flies and lice leaving or swarming) are अरिष्ट.""",
    objectives=["Explain the पुष्प-फल simile and the rules of अरिष्ट.", "Define पुष्पित पुरुष.", "List the गन्ध and रस अरिष्ट."],
    terms=[("पुष्पित", "person 'in bloom' with death-signs", "च. इ. २/९"), ("गन्ध", "smell", "च. इ. २/८"), ("रस", "taste of the body", "च. इ. २/१८"), ("प्रज्ञापराध", "error of intellect in reading अरिष्ट", "च. इ. २/६")],
    core=f"""
### 4.1 The flower and the fruit

{shloka("in2", "३", ["पुष्पं यथा पूर्वरूपं फलस्येह भविष्यतः", "तथा लिङ्गमरिष्टाख्यं पूर्वरूपं मरिष्यतः"], "जैसे इस लोक में होने वाले फल का पूर्वरूप पुष्प है, वैसे ही मरने वाले का पूर्वरूप 'अरिष्ट' नामक लक्षण है।")}

{shloka("in2", "५", ["न त्वरिष्टस्य जातस्य नाशोऽस्ति मरणादृते", "मरणं चापि तन्नास्ति यन्नारिष्टपुरःसरम्"], "उत्पन्न हुए अरिष्ट का नाश मृत्यु के बिना नहीं होता; और ऐसी कोई मृत्यु भी नहीं जिसके पहले अरिष्ट न आया हो।")}

{shloka("in2", "६", ["मिथ्यादृष्टमरिष्टाभमनरिष्टमजानता", "अरिष्टं वाऽप्यसंबुद्धमेतत् प्रज्ञापराधजम्"], "न जानने वाले के द्वारा अरिष्ट-जैसे दिखने वाले अनरिष्ट को अरिष्ट मान लेना, या वास्तविक अरिष्ट को न पहचानना — यह प्रज्ञापराध से होता है।")}

{box("key", "Rules: (1) a true अरिष्ट always ends in death; (2) every death is preceded by an अरिष्ट; (3) a flower may fall without fruit — so a sign that 'looks like' अरिष्ट but resolves was never one (इ. २/४); (4) misreading is the physician's प्रज्ञापराध.")}

### 4.2 गन्ध अरिष्ट

{shloka("in2", "८–९", ["नानापुष्पोपमो गन्धो यस्य भाति दिवानिशम्", "पुष्पितस्य वनस्येव नानाद्रुमलतावतः", "तमाहुः पुष्पितं धीरा नरं मरणलक्षणैः", "स ना संवत्सराद्देहं जहातीति विनिश्चयः"], "जिसके [शरीर] से दिन-रात अनेक फूलों जैसी गन्ध आती है, मानो अनेक वृक्ष-लताओं वाला वन फूला हो, धीर [वैद्य] मरण-लक्षणों से युक्त उस मनुष्य को 'पुष्पित' कहते हैं; वह एक वर्ष के भीतर देह छोड़ देता है — यह निश्चय है।")}

{shloka("in2", "१६", ["वियोनिर्विदुरो गन्धो यस्य गात्रेषु जायते", "इष्टो वा यदि वाऽनिष्टो न स जीवति तां समाम्"], "जिसके शरीर में बिना कारण, असामान्य, तीव्र गन्ध — प्रिय हो या अप्रिय — उत्पन्न हो, वह उस वर्ष जीवित नहीं रहता।")}

### 4.3 रस अरिष्ट

{shloka("in2", "२१–२२", ["मक्षिकाश्चैव यूकाश्च दंशाश्च मशकैः सह", "विरसादपसर्पन्ति जन्तोः कायान्मुमूर्षतः", "अत्यर्थरसिकं कायं कालपक्वस्य मक्षिकाः", "अपि स्नातानुलिप्तस्य भृशमायान्ति सर्वशः"], "मरणासन्न प्राणी के विरस [बेस्वाद] हुए शरीर से मक्खियाँ, जूँ, डाँस और मच्छर दूर हट जाते हैं; और काल से पके [मरणासन्न] व्यक्ति के अत्यधिक रस वाले शरीर पर, स्नान और लेप किए होने पर भी, मक्खियाँ चारों ओर से अधिक आती हैं।")}

{box("mem", "रस विकृति is **two-way** (इ. २/१८–१९): extreme वैरस्य (flies leave) or extreme स्वादुत्व (flies swarm). One human cannot taste another — so it is inferred from insects (अनुमान).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> पुष्प → फल :: अरिष्ट → मरण
> गन्ध: नाना-पुष्प गन्ध (दिन-रात) = पुष्पित → १ वर्ष · वियोनि गन्ध → उसी वर्ष
> रस: विरस → कीट दूर · अति-रसिक → मक्षिका आकर्षित""",
    clinical="""
Unusual body odours do mark serious metabolic states: fruity (ketoacidosis), musty "fetor hepaticus" (liver failure), urine-like (uraemia), putrid (anaerobic infection or gangrene). Flies drawn to a patient's body and sweet urine attracting ants were the old clue to diabetes (मधुमेह). Insects leaving a body are not a validated sign — keep the classical text separate from clinical claims.""",
    exam=dict(weight="पुष्प-फल simile and पुष्पित पुरुष are common short notes/MCQs.", long=["Explain the concept of अरिष्ट with the पुष्प-फल simile. Describe गन्ध and रस अरिष्ट."], short=["पुष्पित पुरुष", "रस अरिष्ट"], viva=["Within how long does a पुष्पित person die?", "How is the body's रस known?"]),
    mistakes=["Writing that अरिष्ट can sometimes reverse. चरक: न त्वरिष्टस्य जातस्य नाशोऽस्ति मरणादृते — what reverses was अरिष्टाभ, not अरिष्ट."],
    q=[
        ("पुष्पित पुरुष की आयु", ["एक वर्ष", "एक मास", "सात दिन", "छह मास"], 0, "स ना संवत्सराद्देहं जहातीति विनिश्चयः — च. इ. २/९"),
        ("अरिष्ट को न पहचानना किससे?", ["प्रज्ञापराध", "काल", "परिणाम", "दैव"], 0, "एतत् प्रज्ञापराधजम् — च. इ. २/६"),
        ("अरिष्ट की उपमा", ["फल का पुष्प", "वृक्ष का मूल", "दीप की शिखा", "जल का बुलबुला"], 0, "च. इ. २/३"),
        ("विरस शरीर से दूर हटते हैं", ["मक्षिका, यूका, मशक", "गृध्र, काक", "श्वान", "मूषक"], 0, "च. इ. २/२१"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ३ परिमर्शनीय
NOTES.append(dict(
    book="in", n=3, slug="parimarshaniya-sparsha-arishta",
    title="परिमर्शनीय इन्द्रिय (स्पर्श द्वारा अरिष्ट परीक्षा)",
    unit="Cha.In.3 — Parimarshaneeyam Indriyam Adhyaya (y2-sa2-45) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 3 covers अरिष्ट found by touch (परिमर्शन, palpation) — with the physician's own healthy hand or another's.
Signs: absence of pulsation where it is always present, coldness where warmth is constant, hardness of soft parts, roughness of smooth parts, displaced joints, wasting of flesh and blood, persistent sweat or stiffness.
It then goes part by part — limbs cold, sweaty and stiff; joints and organs displaced; breathing too long or short; मन्या not pulsating; teeth with deposits; eyelashes matted; abnormal eyes; hair that pulls out painlessly; visible abdominal veins; nails like ripe jamun; fingers that do not crack.""",
    objectives=["Describe the method of स्पर्श परीक्षा for prognosis.", "List the general स्पर्श अरिष्ट.", "List the regional स्पर्श अरिष्ट."],
    terms=[("परिमर्शन", "palpation / touching to examine", "च. इ. ३/४"), ("परासु", "one whose life is departing", "च. इ. ३/५"), ("मन्या", "the neck vessels (carotids)", "च. इ. ३/६"), ("स्पन्दन", "pulsation", "च. इ. ३/४")],
    core=f"""
### 4.1 Method and general signs

{shloka("in3", "४", ["स्पर्शप्राधान्येनैवातुरस्यायुषः प्रमाणावशेषं जिज्ञासुः प्रकृतिस्थेन पाणिना शरीरमस्य केवलं स्पृशेत् परिमर्शयेद्वाऽन्येन"], "स्पर्श की प्रधानता से रोगी की बची हुई आयु जानना चाहने वाला [वैद्य] अपने प्राकृत [स्वस्थ] हाथ से उसके पूरे शरीर को छुए, या दूसरे से छुआए।", part=True)}

{shloka("in3", "४", ["सततं स्पन्दमानानां शरीरदेशानामस्पन्दनं नित्योष्मणां शीतीभावः मृदूनां दारुणत्वं श्लक्ष्णानां खरत्वं सतामसद्भावः सन्धीनां स्रंसभ्रंशच्यवनानि"], "सदा स्पन्दन करने वाले शरीर-भागों में स्पन्दन न होना, सदा उष्ण रहने वालों का शीत होना, मृदु भागों का कठोर होना, चिकने भागों का खुरदरा होना, जो होना चाहिए उसका न होना, और सन्धियों का ढीला होना, खिसकना या उतर जाना।", part=True)}

### 4.2 Regional signs

{shloka("in3", "६", ["तस्य चेदुच्छ्वासोऽतिदीर्घोऽतिह्रस्वो वा स्यात् परासुरिति विद्यात् तस्य चेन्मन्ये परिभृश्यमाने न स्पन्देयातां परासुरिति विद्यात्"], "यदि उसका उच्छ्वास अति दीर्घ या अति ह्रस्व हो तो उसे परासु जाने; यदि टटोलने पर उसकी मन्या [गर्दन की नाड़ियाँ] स्पन्दन न करें तो उसे परासु जाने।", part=True)}

{shloka("in3", "६", ["अथास्य केशलोमान्यायच्छेत् तस्य चेत् केशलोमान्यायम्यमानानि प्रलुच्येरन् न चेद्वेदयेयुस्तं परासुरिति विद्यात्"], "फिर उसके केश-लोम खींचे; यदि खींचने पर वे उखड़ जाएँ और [रोगी को] पीड़ा का अनुभव न हो तो उसे परासु जाने।", part=True)}

{shloka("in3", "६", ["तस्य चेन्नखा वीतमांसशोणिताः पक्वजाम्बववर्णाः स्युः परासुरिति विद्यात्"], "यदि उसके नख मांस-शोणित से रहित [पीले-रक्तहीन] और पके जामुन के रंग के हों तो उसे परासु जाने।", part=True)}

{shloka("in3", "७", ["एतान् स्पृश्यान् बहून् भावान् यः स्पृशन्नवबुध्यते", "आतुरे न स संमोहमायुर्ज्ञानस्य गच्छति"], "जो रोगी में स्पर्श से जानने योग्य इन अनेक भावों को छूकर समझ लेता है, वह आयु-ज्ञान में मोह को प्राप्त नहीं होता।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> सदा-स्पन्दन → अस्पन्दन · सदा-उष्ण → शीत · मृदु → दारुण · श्लक्ष्ण → खर · सन्धि → स्रंस/भ्रंश/च्यवन
> उच्छ्वास अति-दीर्घ/ह्रस्व · मन्या अस्पन्द · केश बिना पीड़ा उखड़ें · नख पक्व-जम्बू वर्ण · अङ्गुली न चटकें""",
    clinical="""
Absent carotid pulse, cold clammy extremities, agonal or Cheyne–Stokes breathing, cyanosed nail beds and loss of pain response are the bedside signs of circulatory failure and approaching death used in emergency and palliative care. Painless hair pluck is a sign of severe protein-energy malnutrition. The classical list is a systematic palpation-based prognosis — the forerunner of a structured physical examination.""",
    exam=dict(weight="Usually an MCQ or part of a short note on अरिष्ट परीक्षा.", long=["Describe स्पर्श परीक्षा for अरिष्ट as per परिमर्शनीय इन्द्रिय."], short=["स्पर्शज अरिष्ट"], viva=["What happens to मन्या in a परासु?", "How are hair tested?"]),
    mistakes=["Calling this chapter 'स्पर्शनेन्द्रिय अरिष्ट'. It is about what the **physician** feels on the patient, not the patient's loss of touch (that is in इ. ४)."],
    q=[
        ("परासु में मन्या", ["स्पन्दन नहीं करती", "तीव्र स्पन्दन", "शोथ", "उष्ण"], 0, "च. इ. ३/६"),
        ("स्पर्श परीक्षा किस हाथ से?", ["प्रकृतिस्थ पाणि", "उष्ण पाणि", "स्निग्ध पाणि", "शीत पाणि"], 0, "प्रकृतिस्थेन पाणिना — च. इ. ३/४"),
        ("परासु के नख", ["पक्व जाम्बव वर्ण", "रक्त", "श्वेत-स्निग्ध", "हरित"], 0, "च. इ. ३/६"),
        ("नित्योष्म देश में अरिष्ट", ["शीतीभाव", "उष्णता", "स्वेद", "कण्डू"], 0, "च. इ. ३/४"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ४ इन्द्रियानीक
NOTES.append(dict(
    book="in", n=4, slug="indriyanika-indriya-arishta",
    title="इन्द्रियानीक इन्द्रिय (ज्ञानेन्द्रियों की विकृति से अरिष्ट)",
    unit="Cha.In.4 — Indriyaneekam Indriya Adhyaya (y2-sa2-46) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 4 reads अरिष्ट in the patient's own senses — sight, hearing, smell, taste, touch — which are अतीन्द्रिय and so examined by अनुमान.
Seeing the sky as solid and the earth as sky, seeing wind, not seeing a blazing fire, seeing ghosts while awake, the sun at night or the moon by day, eclipses on wrong days, objects distorted in shape, colour or number — each predicts death.
Not hearing the 'flame sound' with fingers in the ears, reversed sense of smell, loss of taste without मुखपाक, and touch felt as its opposite are the other अरिष्ट.""",
    objectives=["Explain why इन्द्रिय are examined by अनुमान.", "List चक्षु, श्रोत्र, घ्राण, रसना and स्पर्शन अरिष्ट.", "State the exception for तप and योग."],
    terms=[("इन्द्रियानीक", "the array of senses", "च. इ. ४/१"), ("अतीन्द्रिय", "beyond perception", "च. इ. ४/४"), ("ज्वालाशब्द", "the 'flame' hum heard with ears closed", "च. इ. ४/२०"), ("अपर्व", "a day that is not a पर्व (no eclipse due)", "च. इ. ४/१४")],
    core=f"""
### 4.1 The principle

{shloka("in4", "४–५", ["अनुमानात परीक्षेत दर्शनादीनि तत्त्वतः", "अद्धा हि विदितं ज्ञानमिन्द्रियाणामतीन्द्रियम्", "स्वस्थेभ्यो विकृतं यस्य ज्ञानमिन्द्रियसंश्रयम्", "आलक्ष्येतानिमित्तेन लक्षणं मरणस्य तत्"], "दर्शन आदि को अनुमान से ठीक-ठीक परखे, क्योंकि इन्द्रियों का ज्ञान निश्चय ही अतीन्द्रिय [प्रत्यक्ष से परे] है। जिसका इन्द्रिय-आश्रित ज्ञान स्वस्थ लोगों से भिन्न [विकृत], बिना कारण दिखाई दे, वह मृत्यु का लक्षण है।")}

### 4.2 चक्षु

{shloka("in4", "७", ["घनीभूतमिवाकाशमाकाशमिव मेदिनीम्", "विगीतमुभयं ह्येतत् पश्यन् मरणमृच्छति"], "जो आकाश को ठोस जैसा और पृथ्वी को आकाश जैसा देखता है — इस प्रकार दोनों को विपरीत देखने वाला मृत्यु को प्राप्त होता है।")}

{shloka("in4", "१४", ["अपर्वणि यदा पश्येत् सूर्याचन्द्रमसोर्ग्रहम्", "अव्याधितो व्याधितो वा तदन्तं तस्य जीवितम्"], "जब कोई बिना पर्व के सूर्य या चन्द्रमा का ग्रहण देखे, वह रोगी हो या निरोगी, उसका जीवन वहीं समाप्त समझना चाहिए।")}

### 4.3 श्रोत्र, घ्राण, रसना, स्पर्शन

{shloka("in4", "२०", ["संवृत्याङ्गुलिभिः कर्णौ ज्वालाशब्दं य आतुरः", "न शृणोति गतासुं तं बुद्धिमान् परिवर्जयेत्"], "अँगुलियों से कान बन्द करने पर जो रोगी ज्वाला-शब्द [भीतर की गूँज] नहीं सुनता, बुद्धिमान् [वैद्य] उस गतायु को त्याग दे।")}

{shloka("in4", "२२", ["यो रसान्न विजानाति न वा जानाति तत्त्वतः", "मुखपाकादृते पक्वं तमाहुः कुशला नरम्"], "जो मुखपाक के बिना रसों को नहीं जानता या ठीक से नहीं जानता, कुशल [वैद्य] उस मनुष्य को 'पक्व' [मृत्यु के लिए पका हुआ] कहते हैं।")}

{shloka("in4", "२४", ["अन्तरेण तपस्तीव्रं योगं वा विधिपूर्वकम्", "इन्द्रियैरधिकं पश्यन् पञ्चत्वमधिगच्छति"], "तीव्र तप या विधिपूर्वक योग के बिना जो इन्द्रियों से अधिक [अतिमानवीय] देखता है, वह पञ्चत्व [मृत्यु] को प्राप्त होता है।")}

{box("key", "The **exception clause** (इ. ४/२४): super-normal perception is अरिष्ट only when it is not the fruit of तप or योग. Throughout इन्द्रियस्थान a sign counts only when it is अनिमित्त.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> चक्षु: आकाश घन / पृथ्वी आकाश · वायु दिखे · अग्नि न दिखे · अपर्व ग्रहण · रात में सूर्य · दिन में चन्द्र
> श्रोत्र: कान बन्द कर ज्वालाशब्द न सुने · अशब्द सुने
> घ्राण: गन्ध विपर्यय · रसना: मुखपाक बिना रस-अज्ञान · स्पर्श: उष्ण-शीत आदि विपरीत""",
    clinical="""
Terminal delirium commonly brings visual hallucinations (seeing dead relatives, "people in the room"), illusions and misperception of light and space; loss of taste and smell, and failure to hear one's own internal sounds, accompany severe systemic illness. In palliative care, new hallucinations with a falling level of consciousness are recognised as signs of the last days of life. Diagnose and treat reversible causes (hypoxia, drugs, infection, electrolytes) before calling them terminal — modern practice keeps the 'अनिमित्त' rule.""",
    exam=dict(weight="MCQs on ज्वालाशब्द and अपर्व ग्रहण; short note on इन्द्रिय अरिष्ट.", long=["Describe इन्द्रिय अरिष्ट as per इन्द्रियानीक अध्याय."], short=["ज्वालाशब्द परीक्षा", "चक्षुरिन्द्रिय अरिष्ट"], viva=["Why are senses examined by अनुमान?", "What is the exception in इ. ४/२४?"]),
    mistakes=["Treating अतिमानवीय perception in a योगी as अरिष्ट. चरक excludes तप and योग explicitly."],
    q=[
        ("कान बन्द कर क्या न सुनना अरिष्ट है?", ["ज्वालाशब्द", "दुन्दुभि", "मेघ गर्जन", "हंस स्वर"], 0, "च. इ. ४/२०"),
        ("मुखपाक बिना रस न जानने वाला", ["पक्व", "पुष्पित", "परासु", "स्वस्थ"], 0, "च. इ. ४/२२"),
        ("इन्द्रियों का ज्ञान किस प्रमाण से परखा जाए?", ["अनुमान", "प्रत्यक्ष", "उपमान", "युक्ति"], 0, "अनुमानात परीक्षेत दर्शनादीनि — च. इ. ४/४"),
        ("अधिक इन्द्रिय-ज्ञान अरिष्ट नहीं जब", ["तप या योग से हो", "रात्रि में हो", "ज्वर में हो", "बाल्य में हो"], 0, "च. इ. ४/२४"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ५ पूर्वरूपीय
NOTES.append(dict(
    book="in", n=5, slug="purvarupiya-asadhya-purvarupa-svapna",
    title="पूर्वरूपीय इन्द्रिय (असाध्य रोगों के पूर्वरूप, दारुण स्वप्न, स्वप्न भेद)",
    unit="Cha.In.5 — Purvarupeeyam Indriyam Adhyaya (y2-sa2-47) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 5 gives पूर्वरूप (prodromes) that announce a fatal disease: all ज्वर prodromes in excess, falling strength with growing प्रतिश्याय (शोष), dreams of riding dogs or camels southward (यक्ष्मा), red sky (रक्तपित्त), thorny creeper growing in the chest (गुल्म), lotus on the chest (कुष्ठ), oil-drinking with चण्डाल (प्रमेह), dancing with राक्षस and sinking in water (उन्माद), carried off by a प्रेत (अपस्मार).
It then lists dreadful dreams (दारुण स्वप्न) that bring death to the sick and danger to the healthy.
It ends with the seven kinds of स्वप्न — दृष्ट, श्रुत, अनुभूत, प्रार्थित, कल्पित, भाविक, दोषज — and which of them bear fruit.""",
    objectives=["List the fatal पूर्वरूप of major diseases.", "Describe the दारुण स्वप्न.", "Classify स्वप्न (7) and say which are फलवान्."],
    terms=[("पूर्वरूप", "prodrome", "च. इ. ५/३"), ("स्वप्न", "dream", "च. इ. ५/८"), ("मनोवह स्रोतस्", "channels of the mind", "च. इ. ५/४१"), ("भाविक", "prophetic (dream)", "च. इ. ५/४३"), ("दोषज", "dream caused by दोष", "च. इ. ५/४३")],
    core=f"""
### 4.1 Fatal prodromes

{shloka("in5", "४", ["पूर्वरूपाणि सर्वाणि ज्वरोक्तान्यतिमात्रया", "यं विशन्ति विशत्येनं मृत्युर्ज्वरपुरःसरः"], "ज्वर में कहे सब पूर्वरूप जिसमें अत्यधिक मात्रा में प्रवेश करते हैं, उसमें ज्वर को आगे करके मृत्यु प्रवेश करती है।")}

{shloka("in5", "७", ["बलं च हीयते यस्य प्रतिश्यायश्च वर्धते", "तस्य नागीप्रसक्तस्य शोषोऽन्तायोपजायते"], "जिसका बल घटता जाए और प्रतिश्याय बढ़ता जाए, स्त्री-प्रसङ्ग में आसक्त ऐसे व्यक्ति को अन्त करने वाला शोष होता है।")}

{shloka("in5", "८", ["श्वभिरुष्ट्रैः खरैर्वाऽपि याति यो दक्षिणां दिशम्", "स्वप्ने यक्ष्माणमासाद्य जीवितं स विमुञ्चति"], "जो स्वप्न में कुत्तों, ऊँटों या गधों पर [सवार होकर] दक्षिण दिशा को जाता है, वह यक्ष्मा पाकर जीवन छोड़ देता है।")}

{shloka("in5", "१४", ["कायेऽल्पमपि संस्पृष्टं सुभृशं यस्य दीर्यते", "क्षतानि च न रोहन्ति कुष्ठैर्मृत्युर्हिनस्ति तम्"], "जिसका शरीर थोड़ा छूने पर भी बहुत फट जाए और घाव न भरें, उसे कुष्ठ के रूप में मृत्यु मारती है।")}

{shloka("in5", "१६", ["स्नातानुलिप्तगात्रेऽपि यस्मिन् गृध्नन्ति मक्षिकाः", "स प्रमेहेण संस्पर्शं प्राप्य तेनैव हन्यते"], "स्नान और लेप किए शरीर पर भी जिस पर मक्खियाँ लोभ से टूटती हैं, वह प्रमेह के सम्पर्क में आकर उसी से मारा जाता है।")}

### 4.2 Types of स्वप्न

{shloka("in5", "४३–४४", ["दृष्टं श्रुतानुभूतं च प्रार्थितं कल्पितं तथा", "भाविकं दोषजं चैव स्वप्नं सप्तविधं विदुः", "तत्र पञ्चविधं पूर्वमफलं भिषगादिशेत्", "दिवास्वप्नमतिह्रस्वमतिदीर्घं च बुद्धिमान्"], "दृष्ट, श्रुत, अनुभूत, प्रार्थित, कल्पित, भाविक और दोषज — स्वप्न सात प्रकार का जाना गया है। इनमें पहले पाँच प्रकार के [स्वप्न] को वैद्य निष्फल बताए; दिन के स्वप्न, अति ह्रस्व और अति दीर्घ स्वप्न को भी बुद्धिमान् [निष्फल माने]।")}

{shloka("in5", "४५", ["दृष्टः प्रथमरात्रे यः स्वप्नः सोऽल्पफलो भवेत्", "स स्वपेद्यं पुनर्दृष्ट्वा स सद्यः स्यान्महाफलः"], "रात्रि के पहले भाग में देखा स्वप्न अल्प फल वाला होता है; [भोर में] जिस स्वप्न को देखकर व्यक्ति फिर न सोए, वह शीघ्र और महान् फल वाला होता है।")}

{box("mem", "स्वप्न ७ = **दृ-श्रु-अनु-प्रा-क-भा-दो**. First five → अफल; भाविक and दोषज → फलवान्. Dreams of day, very short or very long → अफल. A bad dream followed by a good one → good result (इ. ५/४६).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> ज्वर-पूर्वरूप अति → मृत्यु · बल↓ + प्रतिश्याय↑ → शोष · श्व/उष्ट्र/खर पर दक्षिण → यक्ष्मा · लाक्षारक्त आकाश → रक्तपित्त · हृदय में कण्टकी लता → गुल्म · उरस् पर पद्म → कुष्ठ · मक्षिका-गृध्नन → प्रमेह · राक्षसों संग नृत्य → उन्माद · प्रेत हरण → अपस्मार
> स्वप्न ७: दृष्ट · श्रुत · अनुभूत · प्रार्थित · कल्पित (अफल) | भाविक · दोषज (सफल)""",
    clinical="""
Prodromes that keep rising instead of settling (e.g. persistent weight loss with chronic cough suggesting tuberculosis, non-healing ulcers in leprosy or diabetes, glycosuria attracting insects) are genuine red flags. Dream content in modern sleep science reflects memory, emotion and wishes — close to the five अफल types; vivid nightmares can precede or accompany illness (fever, delirium, neurodegenerative disease with REM sleep behaviour disorder). Prophetic dreams have no scientific support.""",
    exam=dict(weight="स्वप्न भेद (7) is a frequent short note and MCQ; disease-wise fatal पूर्वरूप appear as MCQs.", long=["Describe the पूर्वरूप of असाध्य रोग and the classification of स्वप्न as per पूर्वरूपीय इन्द्रिय."], short=["सप्तविध स्वप्न", "दारुण स्वप्न"], viva=["Which dreams are फलवान्?", "Which dream predicts यक्ष्मा?", "Which disease is announced by flies on a bathed body?"]),
    mistakes=["Calling all seven types of स्वप्न meaningful. Only **भाविक** and **दोषज** bear fruit; the first five are अफल."],
    q=[
        ("स्वप्न के भेद", ["७", "५", "३", "९"], 0, "स्वप्नं सप्तविधं विदुः — च. इ. ५/४३"),
        ("स्नात-अनुलिप्त शरीर पर मक्षिका — किसका पूर्वरूप?", ["प्रमेह", "कुष्ठ", "गुल्म", "उन्माद"], 0, "च. इ. ५/१६"),
        ("श्व-उष्ट्र-खर पर दक्षिण दिशा का स्वप्न", ["यक्ष्मा", "रक्तपित्त", "अपस्मार", "ज्वर"], 0, "च. इ. ५/८"),
        ("निष्फल स्वप्न", ["दिवास्वप्न", "भाविक", "दोषज", "भोर का स्वप्न"], 0, "च. इ. ५/४४"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ६ कतमानिशरीरीय
NOTES.append(dict(
    book="in", n=6, slug="katamanishaririya-asadhya-rogi-lakshana",
    title="कतमानिशरीरीय इन्द्रिय (वर्ज्य रोगी — रोग-आधारित अरिष्ट)",
    unit="Cha.In.6 — Katamanisharireeyam Indriyam Adhyaya (y2-sa2-48) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 6 answers अग्निवेश's question: which diseased bodies should the physician avoid because treatment will not succeed?
The answers are combinations of disease and collapse: pain in the chest on speaking with vomiting of food and rapid loss of strength; deep हिक्का with bloody diarrhoea; आनाह with अतिसार or extreme thirst in a weak patient; morning fever with dry cough in one without flesh and strength; swelling spreading from abdomen to limbs; all three दोष provoked in a lean, weak person.
It ends with the general rule: when बल, विज्ञान, आरोग्य, ग्रहणी, मांस and शोणित all decline, death comes quickly.""",
    objectives=["List the disease-based signs of an incurable patient.", "Explain the role of बल, मांस and अग्नि in prognosis."],
    terms=[("व्याधिमत् शरीर", "diseased body", "च. इ. ६/३"), ("परिवर्जन", "avoiding / declining treatment", "च. इ. ६/६"), ("ग्रहणी", "seat of digestive fire", "च. इ. ६/२३"), ("प्रत्याख्येय", "to be declined", "च. इ. ६/१९")],
    core=f"""
{shloka("in6", "३", ["कतमानि शरीराणि व्याधिमन्ति महामुने", "यानि वैद्यः परिहरेद्येषु कर्म न सिध्यति"], "हे महामुने! कौन-से रोगी शरीर हैं जिन्हें वैद्य छोड़ दे, जिनमें [चिकित्सा] कर्म सफल नहीं होता?")}

{shloka("in6", "७", ["हिक्का गम्भीरजा यस्य शोणितं चातिसार्यते", "न तस्मै भेषजं दद्यात् स्मरन्नात्रेयशासनम्"], "जिसे गम्भीरा हिक्का हो और रक्त का अतिसार हो, आत्रेय के उपदेश को याद रखते हुए उसे औषध न दे।")}

{shloka("in6", "१०", ["ज्वरः पौर्वाह्णिको यस्य शुष्ककासश्च दारुणः", "बलमांसविहीनस्य यथा प्रेतस्तथैव सः"], "बल और मांस से हीन जिस व्यक्ति को पूर्वाह्ण में ज्वर और दारुण शुष्क कास हो, वह प्रेत के समान है।")}

{shloka("in6", "१४", ["शूनहस्तं शूनपादं शूनगुह्योदरं नरम्", "हीनवर्णबलाहारमौषधैर्नोपपादयेत्"], "जिसके हाथ, पैर, गुह्य और उदर सूजे हों, और जो वर्ण, बल और आहार से हीन हो, उस मनुष्य को औषध न दे।")}

{shloka("in6", "१७", ["त्रयः प्रकुपिता यस्य दोषाः कष्टाभिलक्षिताः", "कृशस्य बलहीनस्य नास्ति तस्य चिकित्सितम्"], "जिस कृश और बलहीन व्यक्ति के तीनों दोष कष्टदायक लक्षणों के साथ कुपित हों, उसकी चिकित्सा नहीं है।")}

{shloka("in6", "२३", ["बलं विज्ञानमारोग्यं ग्रहणी मांसशोणितम्", "एतानि यस्य क्षीयन्ते क्षिप्रं क्षिप्रं स हन्यते"], "बल, विज्ञान [बुद्धि], आरोग्य, ग्रहणी [अग्नि], मांस और शोणित — ये जिसके क्षीण होते जाते हैं, वह शीघ्र-शीघ्र मारा जाता है।")}

{box("key", "The common thread: a serious disease **plus** loss of बल, मांस and अग्नि. चरक judges prognosis by the patient's reserve, not by the disease name alone.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> गम्भीर हिक्का + रक्तातिसार · आनाह + अतिसार/तृष्णा (दुर्बल) · पूर्वाह्ण ज्वर + शुष्क कास (बल-मांस हीन) · कुक्षि से हाथ-पैर तक शोथ · सर्वाङ्ग शोथ + हीन वर्ण-बल-आहार · त्रिदोष कोप (कृश)
> सूत्र: बल · विज्ञान · आरोग्य · ग्रहणी · मांस · शोणित ↓ = शीघ्र मृत्यु""",
    clinical="""
These combinations match recognised poor-prognosis states: intractable hiccups with GI bleeding, cachexia with persistent fever and dry cough (advanced TB or malignancy), anasarca (generalised oedema from cardiac, renal or hepatic failure) in a wasted patient, and multi-organ failure. Modern prognostic tools (e.g. performance status, serum albumin, sarcopenia) also centre on strength, muscle mass and nutrition — चरक's बल-मांस-ग्रहणी.""",
    exam=dict(weight="Mostly MCQs and viva on specific combinations.", long=["Describe the features of असाध्य रोगी as per कतमानिशरीरीय इन्द्रिय."], short=["Signs to decline treatment (प्रत्याख्येय रोगी)"], viva=["Which six things, when declining, bring quick death?", "What fever pattern with dry cough is fatal in a wasted patient?"]),
    mistakes=["Reading these as 'incurable diseases'. They are **patients** whose disease is joined by collapse of strength and flesh."],
    q=[
        ("गम्भीर हिक्का के साथ अरिष्ट", ["रक्तातिसार", "शिरःशूल", "कास", "कण्डू"], 0, "च. इ. ६/७"),
        ("बल-मांस हीन में पौर्वाह्णिक ज्वर के साथ", ["दारुण शुष्क कास", "छर्दि", "अतिसार", "शोथ"], 0, "च. इ. ६/१०"),
        ("'क्षिप्रं क्षिप्रं स हन्यते' — क्षीण होते हैं", ["बल, विज्ञान, आरोग्य, ग्रहणी, मांस, शोणित", "वात, पित्त, कफ", "रस, रक्त, शुक्र", "केश, नख, दन्त"], 0, "च. इ. ६/२३"),
        ("कृश, बलहीन में त्रिदोष कोप", ["अचिकित्स्य", "सुखसाध्य", "याप्य", "कृच्छ्रसाध्य"], 0, "नास्ति तस्य चिकित्सितम् — च. इ. ६/१७"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ७ पन्नरूपीय
NOTES.append(dict(
    book="in", n=7, slug="pannarupiya-chaya-prabha-arishta",
    title="पन्नरूपीय इन्द्रिय (प्रतिच्छाया, छाया, प्रभा और अन्य अरिष्ट)",
    unit="Cha.In.7 — Pannarupiyam Indriyam Adhyaya (y2-sa2-49) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 7 is about the 'fallen form' (पन्नरूप): the little reflected figure (कुमारिका) in the pupil disappears or is distorted.
It distinguishes प्रतिच्छाया (reflection in water, mirror, sunlight — matching shape and size) from छाया (the complexion-lustre that covers वर्ण) and प्रभा (the radiance that reveals it).
Five छाया follow the five महाभूत — नाभसी, वायवी, आग्नेयी, आम्भसी, पार्थिवी; only वायवी is inauspicious. प्रभा is तैजस and of seven colours.
It then adds bedside अरिष्ट: fainting when lifted, mixed प्रतिलोम-अनुलोम diseases with failed ग्रहणी, much stool in one who eats little, breathing changes, swollen face with dreadful fever and cough, a thorny tongue.""",
    objectives=["Distinguish प्रतिच्छाया, छाया and प्रभा.", "List the पाञ्चभौतिक छाया and their prognosis.", "List the other अरिष्ट of this chapter."],
    terms=[("पन्नरूप", "fallen/lost form (of the pupil image)", "च. इ. ७/३"), ("प्रतिच्छाया", "reflection", "च. इ. ७/९"), ("छाया", "lustre that overlays complexion", "च. इ. ७/१६"), ("प्रभा", "radiance that reveals complexion", "च. इ. ७/१४–१६"), ("वायवी छाया", "air-type lustre — inauspicious", "च. इ. ७/११, १३")],
    core=f"""
{shloka("in7", "३", ["दृष्ट्यां यस्य विजानीयात् पन्नरूपां कुमारिकाम्", "प्रतिच्छायामयीमक्ष्णोर्नैनमिच्छेच्चिकित्सितुम्"], "जिसकी आँखों की दृष्टि [पुतली] में प्रतिबिम्ब रूप कुमारिका [छोटी आकृति] को पन्नरूप [नष्ट/विकृत रूप वाली] जाने, उसकी चिकित्सा करने की इच्छा न करे।")}

{shloka("in7", "९", ["प्रतिप्रमाणसंस्थाना जलादर्शातपादिषु", "छाया या सा प्रतिच्छाया च्छाया वर्णप्रभाश्रया"], "जल, दर्पण, धूप आदि में [शरीर के] समान प्रमाण और आकार वाली जो छाया है, वह प्रतिच्छाया है; और जो वर्ण और प्रभा पर आश्रित है, वह छाया है।")}

{shloka("in7", "११", ["रूक्षा श्यावारुणा या तु वायवी सा हतप्रभा", "विशुद्धरक्ता त्वाग्नेयी दीप्ताभा दर्शनप्रिया"], "जो रूक्ष, श्याव-अरुण और प्रभाहीन है, वह वायवी [छाया] है; विशुद्ध लाल, दीप्त आभा वाली और देखने में प्रिय छाया आग्नेयी है।")}

{shloka("in7", "१३", ["वायवी गर्हिता त्वासां चतस्रः स्युः सुखोदयाः", "वायवी तु विनाशाय क्लेशाय महतेऽपि वा"], "इनमें वायवी निन्दित है और [शेष] चार सुख देने वाली हैं; वायवी तो विनाश या महान् क्लेश के लिए होती है।")}

{shloka("in7", "१६", ["वर्णमाक्रामति च्छाया भास्तु वर्णप्रकाशिनी", "आसन्ना लक्ष्यते च्छाया भाः प्रकृष्टा प्रकाशते"], "छाया वर्ण को ढक लेती है और प्रभा वर्ण को प्रकाशित करती है; छाया पास से दिखती है और प्रभा दूर से चमकती है।")}

{shloka("in7", "१९", ["उत्थाप्यमानः शयनात् प्रमोहं याति यो नरः", "मुहुर्मुहुर्न सप्ताहं स जीवति विकत्थनः"], "जो मनुष्य शय्या से उठाए जाने पर बार-बार मूर्छित हो जाता है, वह [भले ही] डींग मारे, सात दिन नहीं जीता।")}

{box("mem", "छाया ५ (भूत-wise): नाभसी (निर्मल नील) · वायवी (रूक्ष श्यावारुण — ✗) · आग्नेयी (रक्त दीप्त) · आम्भसी (वैदूर्य-विमल स्निग्ध) · पार्थिवी (स्थिर स्निग्ध घन). प्रभा ७ colours: रक्ता, पीता, सिता, श्यावा, हरिता, पाण्डुरा, असिता — विकासिनी/स्निग्ध/विपुल = शुभ.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> प्रतिच्छाया = बाह्य प्रतिबिम्ब (जल · दर्पण · आतप) | छाया = वर्ण को ढकने वाली, पास से | प्रभा = वर्ण को प्रकाशित करने वाली, दूर से (तैजस, ७ वर्ण)
> ५ छाया → ४ शुभ, **वायवी अशुभ**
> पुतली की कुमारिका पन्नरूप → अचिकित्स्य""",
    clinical="""
Loss of the corneal light reflex and a dull, lustreless cornea are recognised signs of severe dehydration, coma and approaching death; orthostatic syncope on being raised from bed signals circulatory collapse. "छाया/प्रभा" describe what clinicians call general appearance or "looks ill" — a powerful, though subjective, predictor in triage.""",
    exam=dict(weight="छाया-प्रभा difference and पाञ्चभौतिक छाया are favourite short notes/MCQs.", long=["Describe छाया, प्रतिच्छाया and प्रभा with their prognostic value."], short=["पाञ्चभौतिक छाया", "छाया और प्रभा में भेद"], viva=["Which छाया is inauspicious?", "How many colours of प्रभा?"]),
    mistakes=["Confusing छाया with प्रतिच्छाया. प्रतिच्छाया is the outside reflection; छाया is the lustre on the body itself."],
    q=[
        ("अशुभ छाया", ["वायवी", "नाभसी", "आम्भसी", "पार्थिवी"], 0, "च. इ. ७/१३"),
        ("वर्ण को प्रकाशित करने वाली", ["प्रभा", "छाया", "प्रतिच्छाया", "कुमारिका"], 0, "भास्तु वर्णप्रकाशिनी — च. इ. ७/१६"),
        ("जल-दर्पण में समान आकार की छाया", ["प्रतिच्छाया", "छाया", "प्रभा", "आभा"], 0, "च. इ. ७/९"),
        ("शय्या से उठाने पर बार-बार मूर्छा — आयु", ["सात दिन से कम", "एक वर्ष", "छह मास", "एक मास"], 0, "न सप्ताहं स जीवति — च. इ. ७/१९"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ८ अवाक्शिरसीय
NOTES.append(dict(
    book="in", n=8, slug="avakshirasiya-pratichhaya-mukha-chesta-arishta",
    title="अवाक्शिरसीय इन्द्रिय (उल्टी प्रतिच्छाया, मुख-नेत्र-केश अरिष्ट, चेष्टा अरिष्ट)",
    unit="Cha.In.8 — Avakshiraseeyam Indriyam Adhyaya (y2-sa2-50) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 8 opens with a reflection seen upside-down, crooked or headless — the chapter's name (अवाक्शिरस्, head-down).
It lists अरिष्ट of the face and head: matted eyelashes, swollen lids that do not close, new whorls on the brows or crown (3 days for the sick, 6 for the healthy), hair pulled out without feeling, a nose that flattens or widens, lips and teeth discoloured, a stiff, thorny, swollen tongue.
It ends with bizarre movements of the dying — knocking knees, cutting nails with teeth, scratching the ground, grinding teeth, laughing and kicking the bed — and inability to hold up the head.""",
    objectives=["List the प्रतिच्छाया, नेत्र, केश, नासा, जिह्वा अरिष्ट.", "Describe the behavioural (चेष्टा) अरिष्ट of the dying."],
    terms=[("अवाक्शिरा", "head-down (reflection)", "च. इ. ८/३"), ("सीमन्त / आवर्त", "parting lines / hair whorls", "च. इ. ८/६"), ("प्रेतजिह्वा", "tongue of the dying", "च. इ. ८/१४"), ("गोसर्ग", "early morning (cattle let out)", "च. इ. ८/२४")],
    core=f"""
{shloka("in8", "३", ["अवाक्शिरा वा जिह्मा वा यस्य वा विशिरा भवेत्", "जन्तो रूपप्रतिच्छाया नैनमिच्छेच्चिकित्सितुम्"], "जिस प्राणी के रूप की प्रतिच्छाया उल्टे सिर वाली, टेढ़ी या सिर-रहित हो, उसकी चिकित्सा करने की इच्छा न करे।")}

{shloka("in8", "६–७", ["भ्रुवोर्वा यदि वा मूर्ध्नि सीमन्तावर्तकान् बहून्", "अपूर्वानकृतान् व्यक्तान् दृष्ट्वा मरणमादिशेत्", "त्र्यहमेतेन जीवन्ति लक्षणेनातुरा नराः", "अरोगाणां पुनस्त्वेतत् षड्रात्रं परमुच्यते"], "भौंहों पर या मूर्धा पर बहुत-से नए, बिना बनाए, स्पष्ट सीमन्त-आवर्त देखकर मृत्यु बताए। इस लक्षण के साथ रोगी तीन दिन जीते हैं; और निरोगी के लिए यह अधिकतम छह रात्रि कहा गया है।")}

{shloka("in8", "८", ["आयम्योत्पाटितान् केशान् यो नरो नावबुध्यते", "अनातुरो वा रोगी वा षड्रात्रं नातिवर्तते"], "जो मनुष्य खींचकर उखाड़े गए केशों को अनुभव नहीं करता, वह रोगी हो या निरोगी, छह रात्रि पार नहीं करता।")}

{shloka("in8", "१४", ["स्तब्धा निश्चेतना गुर्वी कण्टकोपचिता भृशम्", "श्यावा शुष्काऽथवा शूना प्रेतजिह्वा विसर्पिणी"], "जो जीभ स्तब्ध, संवेदनाहीन, भारी, काँटों से भरी, श्याव, सूखी या सूजी हुई और बाहर निकलती हो, वह प्रेत की जिह्वा है।")}

{shloka("in8", "१८", ["दन्तैश्छिन्दन्नखाग्राणि नखैच्छिन्दञ्छिरोरुहान्", "काष्ठेन भूमिं विलिखन्न रोगात् परिमुच्यते"], "जो दाँतों से नखों के अग्र भाग काटता है, नखों से केश तोड़ता है और लकड़ी से भूमि पर रेखाएँ खींचता है, वह रोग से मुक्त नहीं होता।")}

{shloka("in8", "२२", ["न बिभर्ति शिरो ग्रीवा न पृष्ठं भारमात्मनः", "न हनू पिण्डमास्यस्थमातुरस्य मुमूर्षतः"], "मुमूर्षु रोगी की ग्रीवा सिर को नहीं सँभालती, पीठ अपने [शरीर के] भार को नहीं सँभालती, और हनु मुख में रखे ग्रास को नहीं सँभालती।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> प्रतिच्छाया: अवाक्शिरा · जिह्मा · विशिरा
> नेत्र: जटी पक्ष्म · वर्त्म न मिलें · केश: नए आवर्त (रोगी ३ दिन, स्वस्थ ६ रात्रि) · उखड़ने पर अज्ञान (६ रात्रि)
> नासा चपटी/फैली · ओष्ठ-दन्त विवर्ण · प्रेतजिह्वा · चेष्टा: दन्त से नख, नख से केश, भूमि-लेखन · शिर-पृष्ठ-हनु भार न सँभाले""",
    clinical="""
Inability to hold up the head, jaw dropping, swallowing failure and a dry, coated, fissured tongue are classic signs of the last days of life used by palliative teams. Picking at sheets, purposeless repetitive movements (carphology, floccillation) and laughing or crying without cause are features of terminal delirium. Painless hair pluck and nasal pinching ("facies Hippocratica") were described by Hippocrates too.""",
    exam=dict(weight="MCQs on time-limits (3 days / 6 nights) and on चेष्टा अरिष्ट.", long=["Describe the अरिष्ट of face and behaviour as per अवाक्शिरसीय इन्द्रिय."], short=["प्रेतजिह्वा", "चेष्टा अरिष्ट"], viva=["What is the time-limit with new hair whorls in a sick person?", "What cannot the dying person's neck hold?"]),
    mistakes=["Swapping the limits: new सीमन्त-आवर्त — रोगी **3 days**, स्वस्थ **6 nights** (इ. ८/७)."],
    q=[
        ("नए सीमन्त-आवर्त — रोगी की आयु", ["तीन दिन", "छह रात्रि", "एक मास", "एक वर्ष"], 0, "त्र्यहमेतेन जीवन्ति लक्षणेनातुरा नराः — च. इ. ८/७"),
        ("केश उखाड़ने पर अनुभव न करना — आयु", ["छह रात्रि", "तीन दिन", "सात दिन", "एक पक्ष"], 0, "षड्रात्रं नातिवर्तते — च. इ. ८/८"),
        ("प्रतिच्छाया का अरिष्ट रूप", ["अवाक्शिरा", "स्पष्ट", "प्रमाणयुक्त", "सप्रभ"], 0, "च. इ. ८/३"),
        ("मुमूर्षु की हनु नहीं सँभालती", ["मुख का ग्रास", "सिर", "पीठ", "दाँत"], 0, "न हनू पिण्डमास्यस्थम् — च. इ. ८/२२"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ९ यस्यश्यावनिमित्तीय
NOTES.append(dict(
    book="in", n=9, slug="yasyashyavanimittiya-roga-arishta",
    title="यस्यश्यावनिमित्तीय इन्द्रिय (नेत्र वर्ण, रोग-विशेष अरिष्ट, शङ्खक)",
    unit="Cha.In.9 — Yasya shyavanimittiya Indriya Adhyaya (y2-sa2-51) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 9 starts with eyes turned श्याव, dull or green; green veins with closed hair-pores and craving for sour (death by पित्त); shining body-ends with wasting (राजयक्ष्मा).
It lists eight diseases — वातव्याधि, अपस्मार, कुष्ठ, शोफ, उदर, गुल्म, मधुमेह, राजयक्ष्मा — that become incurable once बल and मांस are lost.
Other signs: distension returning after purgation, inability to swallow liquids, sputum, stool and semen that sink in water, the fatal शङ्खक (kills in three days).
Advice: when a weak patient is suddenly 'freed' of disease, life is doubtful; if relatives plead, give मांसरस, not शोधन.""",
    objectives=["List the eight diseases made incurable by बल-मांस क्षय.", "Describe the water-sinking test and शङ्खक.", "Explain the advice for doubtful cases."],
    terms=[("श्याव", "dusky, bluish-brown", "च. इ. ९/३"), ("शङ्खक", "fatal temporal disease of पित्त", "च. इ. ९/२०"), ("निष्ठ्यूत", "sputum", "च. इ. ९/१८"), ("विशोधन", "purificatory therapy", "च. इ. ९/१६")],
    core=f"""
{shloka("in9", "३", ["यस्य श्यावे परिध्वस्ते हरिते चापि दर्शने", "आपन्नो व्याधिरन्ताय ज्ञेयस्तस्य विजानता"], "जिसकी दृष्टि [नेत्र] श्याव, ध्वस्त [निस्तेज] या हरी हो जाए, जानने वाले को उसका रोग अन्त के लिए आया जानना चाहिए।")}

{shloka("in9", "८–९", ["वातव्याधिरपस्मारी कुष्ठी शोफी तथोदरी", "गुल्मी च मधुमेही च राजयक्ष्मी च यो नरः", "अचिकित्स्या भवन्त्येते बलमांसक्षये सति"], "वातव्याधि, अपस्मार, कुष्ठ, शोफ, उदर, गुल्म, मधुमेह और राजयक्ष्मा से पीड़ित — ये बल और मांस का क्षय होने पर अचिकित्स्य हो जाते हैं।", part=True)}

{shloka("in9", "१५–१६", ["यं नरं सहसा रोगो दुर्बलं परिमुञ्चति", "संशयप्राप्तमात्रेयो जीवितं तस्य मन्यते", "अथ चेज्ज्ञातयस्तस्य याचेरन् प्रणिपाततः", "रसेनाद्यादिति ब्रूयान्नास्मै दद्याद्विशोधनम्"], "जिस दुर्बल मनुष्य को रोग अचानक छोड़ दे, आत्रेय उसके जीवन को संशय में मानते हैं। यदि उसके सम्बन्धी प्रणाम करके [चिकित्सा की] याचना करें, तो कहे कि 'मांसरस से भोजन करे'; उसे विशोधन न दे।")}

{shloka("in9", "१८", ["निष्ठ्यूतं च पुरीषं च रेतश्चाम्भसि मज्जति", "यस्य तस्यायुषः प्राप्तमन्तमाहुर्मनीषिणः"], "जिसका थूक, पुरीष और वीर्य जल में डूब जाए, मनीषी कहते हैं कि उसकी आयु का अन्त आ पहुँचा है।")}

{shloka("in9", "२०", ["पित्तमूष्मानुगं यस्य शङ्खौ प्राप्य विमूर्च्छति", "स रोगः शङ्खको नाम्ना त्रिरात्राद्धन्ति जीवितम्"], "जिसका ऊष्मा के साथ चलता पित्त दोनों शङ्ख [कनपटी] में पहुँचकर फैल जाता है, वह 'शङ्खक' नामक रोग तीन रात्रि में जीवन हर लेता है।")}

{shloka("in9", "२४", ["तानि सर्वाणि लक्ष्यन्ते न तु सर्वाणि मानवम्", "विशन्ति विनशिष्यन्तं तस्माद्बोध्यानि सर्वतः"], "ये सब [लक्षण] देखे जाते हैं, पर मरने वाले मनुष्य में सब [एक साथ] प्रवेश नहीं करते; इसलिए सब ओर से इन्हें जानना चाहिए।")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> अष्ट महारोग + बल-मांस क्षय = अचिकित्स्य: वातव्याधि · अपस्मार · कुष्ठ · शोफ · उदर · गुल्म · मधुमेह · राजयक्ष्मा
> निष्ठ्यूत-पुरीष-रेतस् जल में डूबें → आयु का अन्त · शङ्खक → ३ रात्रि
> संशय में: मांसरस हाँ, विशोधन नहीं""",
    clinical="""
The eight diseases echo the "महागद" lists: each has a wasting end-stage (neurological disease, epilepsy with status, leprosy with deformity, anasarca, ascites, abdominal masses, uncontrolled diabetes, tuberculosis) where cachexia marks poor prognosis. Avoiding aggressive purification in a frail patient and giving nourishing meat soup is the classical form of modern advice: no harsh interventions in the frail; prioritise nutrition and comfort. शङ्खक may correspond to fulminant temporal infection/cellulitis or temporal arteritis — identity uncertain.""",
    exam=dict(weight="The eight diseases and the water test are common MCQs.", long=["Describe रोग-विशेष अरिष्ट as per यस्यश्यावनिमित्तीय इन्द्रिय."], short=["शङ्खक", "बल-मांस क्षय में अचिकित्स्य रोग"], viva=["In how many nights does शङ्खक kill?", "What should be given when relatives plead for a doubtful case?"]),
    mistakes=["Saying these eight diseases are always incurable. They become अचिकित्स्य only **बलमांसक्षये सति**."],
    q=[
        ("शङ्खक रोग से मृत्यु", ["तीन रात्रि में", "सात दिन में", "एक मास में", "एक वर्ष में"], 0, "त्रिरात्राद्धन्ति जीवितम् — च. इ. ९/२०"),
        ("संशयग्रस्त दुर्बल रोगी को", ["मांसरस", "विरेचन", "वमन", "निरूह"], 0, "रसेनाद्यादिति ब्रूयान्नास्मै दद्याद्विशोधनम् — च. इ. ९/१६"),
        ("बल-मांस क्षय में अचिकित्स्य — सूची में नहीं", ["अर्श", "गुल्म", "मधुमेह", "उदर"], 0, "च. इ. ९/८"),
        ("जल में डूबने वाला अरिष्ट", ["निष्ठ्यूत, पुरीष, रेतस्", "मूत्र, स्वेद", "रक्त", "पित्त"], 0, "च. इ. ९/१८"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय १० सद्योमरणीय
NOTES.append(dict(
    book="in", n=10, slug="sadyomaraniya-sadyo-marana-lakshana",
    title="सद्योमरणीय इन्द्रिय (तत्काल मृत्यु के लक्षण)",
    unit="Cha.In.10 — Sadyomaraneeyam Indriya Adhyaya (y2-sa2-52) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 10 gives signs of सद्यो मरण — death that is imminent, not months away.
Almost all are वात crises: a hard वाताष्ठीला in the chest with thirst, वायु loosening the calves and twisting the nose, वायु gripping heart and anus, groin and anus, pulling the rib-ends, cutting pain at navel and bladder.
परिकर्तिका (cutting pain) from आमाशय or पक्वाशय with loose stools and thirst; a death-rattle (घुर्घुरक) in the throat; teeth looking smeared with mud and face like chalk.
The refrain of every verse: सद्यो मुष्णाति जीवितम् — it steals life at once.""",
    objectives=["List the सद्यो मरण लक्षण.", "Explain the role of वात in sudden death."],
    terms=[("सद्यो मरण", "imminent death", "च. इ. १०/३"), ("वाताष्ठीला", "hard stone-like वात mass", "च. इ. १०/४"), ("परिकर्तिका", "cutting pain", "च. इ. १०/१६"), ("घुर्घुरक", "rattling sound in the throat", "च. इ. १०/१८")],
    core=f"""
{shloka("in10", "३", ["सद्यस्तितिक्षतः प्राणाँल्लक्षणानि पृथक् पृथक्", "अग्निवेश प्रवक्ष्यामि संस्पृष्टो यैर्न जीवति"], "हे अग्निवेश! जिनसे छुआ हुआ व्यक्ति जीवित नहीं रहता — प्राणों को तत्काल छोड़ने वाले के उन लक्षणों को अलग-अलग कहूँगा।")}

{shloka("in10", "४", ["वाताष्ठीला सुसंवृद्धा तिष्ठन्ती दारुणा हृदि", "तृष्णयाऽभिपरीतस्य सद्यो मुष्णाति जीवितम्"], "हृदय में स्थित, खूब बढ़ी हुई, कठोर वाताष्ठीला तृष्णा से घिरे व्यक्ति का जीवन तत्काल हर लेती है।")}

{shloka("in10", "५", ["पिण्डिके शिथिलीकृत्य जिह्मीकृत्य च नासिकाम्", "वायुः शरीरे विचरन् सद्यो मुष्णाति जीवितम्"], "पिण्डलियों को शिथिल और नासिका को टेढ़ी करता हुआ, शरीर में घूमता वायु तत्काल जीवन हर लेता है।")}

{shloka("in10", "१०", ["हृदयं च गुदं चोभे गृहीत्वा मारुतो बली", "दुर्बलस्य विशेषेण सद्यो मुष्णाति जीवितम्"], "हृदय और गुद दोनों को पकड़कर बलवान् वायु, विशेषकर दुर्बल का, जीवन तत्काल हर लेता है।")}

{shloka("in10", "१८", ["पक्वाशयमधिष्ठाय हत्वा संज्ञां च मारुतः", "कण्ठे घुर्घुरकं कृत्वा सद्यो हरति जीवितम्"], "पक्वाशय में स्थित होकर, संज्ञा को नष्ट कर और कण्ठ में घुर्घुर शब्द करके वायु तत्काल जीवन हर लेता है।")}

{shloka("in10", "१९", ["दन्ताः कर्दमदिग्धाभा मुखं चूर्णकसन्निभम्", "सिप्रायन्ते च गात्राणि लिङ्गं सद्यो मरिष्यतः"], "दाँत कीचड़ से लिपे-से दिखें, मुख चूर्ण [चूने] जैसा हो और अंग पसीने से भीगें — यह तत्काल मरने वाले का लक्षण है।")}

{box("key", "Every verse except the last few blames **वात** — and the seats it seizes are the प्राणायतन (हृदय, गुद, बस्ति, नाभि, कण्ठ). Compare शा. ७/९.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> वात गृहीत: हृदय (वाताष्ठीला + तृष्णा) · पिण्डिका-नासा · मन्या · गुद-नाभि-वङ्क्षण · पर्शुका-उरस् · हृदय-गुद · नाभि-मूत्र-बस्तिशीर्ष-पुरीष
> परिकर्तिका (आमाशय/पक्वाशय) + भिन्न पुरीष + तृष्णा · कण्ठ घुर्घुरक · कर्दमदिग्ध दन्त, चूर्णक मुख, स्विन्न गात्र → सद्यो मरण""",
    clinical="""
Several match emergencies: crushing chest pain with thirst and sweating (myocardial infarction, aortic dissection), severe abdominal pain with collapse (perforation, mesenteric ischaemia, cholera-like dehydration with rice-water stools), pinched nose and cold sweaty limbs (shock), death rattle (terminal respiratory secretions). Each needs emergency care — the classical text describes prognosis, not a reason to withhold resuscitation today.""",
    exam=dict(weight="Usually MCQs on वाताष्ठीला and घुर्घुरक.", long=["Describe the सद्यो मरण लक्षण as per सद्योमरणीय इन्द्रिय."], short=["सद्यो मरण लक्षण"], viva=["Which दोष causes most सद्यो मरण signs?", "What is घुर्घुरक?"]),
    mistakes=["Writing पित्त as the main दोष of this chapter. Nearly every sign is a **वात** crisis."],
    q=[
        ("हृदय में वाताष्ठीला के साथ", ["तृष्णा", "शीत", "कण्डू", "निद्रा"], 0, "च. इ. १०/४"),
        ("कण्ठ में घुर्घुरक — वायु कहाँ स्थित?", ["पक्वाशय", "आमाशय", "शिर", "हृदय"], 0, "च. इ. १०/१८"),
        ("सद्यो मरण में मुख", ["चूर्णक सदृश", "रक्त", "स्निग्ध", "नील"], 0, "मुखं चूर्णकसन्निभम् — च. इ. १०/१९"),
        ("पिण्डिका शिथिल और नासा जिह्म करता है", ["वायु", "पित्त", "कफ", "रक्त"], 0, "च. इ. १०/५"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय ११ अणुज्योतीय
NOTES.append(dict(
    book="in", n=11, slug="anujyotiya-kala-maryada-arishta-paribhasha",
    title="अणुज्योतीय इन्द्रिय (समय-सीमा वाले अरिष्ट, अरिष्ट की परिभाषा)",
    unit="Cha.In.11 — Anujyotiyam Indriya Adhyaya (y2-sa2-53) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 11 groups अरिष्ट by the time left: one year (dim inner fire — अणुज्योति, crows refuse his बलि, cannot see अरुन्धती near the सप्तर्षि), six months (भक्ति, शील, स्मृति, त्याग, बुद्धि, बल change without cause; a net of veins on the forehead; crescent lines), one month (drunk-like tremor and gait; excreta sink; hands, feet and face dry or swell).
It adds signs of the very end — delirium, plucking hair, searching for the unreal, licking the lips, not recognising relatives.
It defines अरिष्ट: दोष that have passed beyond the reach of treatment and pervade the whole body leave signs — that is अरिष्ट.""",
    objectives=["Group अरिष्ट by time-limit (year, six months, month).", "State the definition of अरिष्ट.", "Explain why treatment fails in the गतायु."],
    terms=[("अणुज्योति", "one whose inner fire/lustre is dim", "च. इ. ११/३"), ("अरुन्धती", "the faint star beside वसिष्ठ in सप्तर्षि", "च. इ. ११/५"), ("गतायु", "whose life-span is over", "च. इ. ११/२७"), ("क्रियापथ", "range of treatment", "च. इ. ११/२९")],
    core=f"""
{shloka("in11", "३", ["अणुज्योतिरनेकाग्रो दुश्छायो दुर्मनाः सदा", "रतिं न लभते याति परलोकं समान्तरम्"], "जिसकी ज्योति [अग्नि/तेज] अणु [मन्द] हो, जो अनेकाग्र [अस्थिर-चित्त], दुश्छाय [बुरी छाया वाला] और सदा दुर्मना हो, जिसे कहीं रति न मिले, वह एक वर्ष के भीतर परलोक चला जाता है।")}

{shloka("in11", "५", ["सप्तर्षीणां समीपस्थां यो न पश्यत्यरुन्धतीम्", "सं वत्सरान्ते जन्तुः स संपश्यति महत्तमः"], "जो सप्तर्षियों के पास स्थित अरुन्धती को नहीं देखता, वह प्राणी वर्ष के अन्त में महान् अन्धकार [मृत्यु] को देखता है।")}

{shloka("in11", "७", ["भक्तिः शीलं स्मृतिस्त्यागो बुद्धिर्बलमहेतुकम्", "षडेतानि निवर्तन्ते षड्भिर्मासैर्मरिष्यतः"], "भक्ति [रुचि], शील, स्मृति, त्याग, बुद्धि और बल — ये छह बिना कारण उस व्यक्ति से हट जाते हैं जो छह मास में मरने वाला है।")}

{shloka("in11", "१०", ["शरीरकम्पः संमोहो गतिर्वचनमेव च", "मत्तस्येवोपलभ्यन्ते यस्य मासं न जीवति"], "जिसमें शरीर का काँपना, मोह, चाल और वाणी मतवाले की तरह दिखें, वह एक मास नहीं जीता।")}

{shloka("in11", "२७", ["पादाः समेताश्चत्वारः संपन्नाः साधकैर्गुणैः", "व्यर्था गतायुषो द्रव्यं विना नास्ति गुणोदयः"], "सफलता देने वाले गुणों से सम्पन्न [चिकित्सा के] चारों पाद मिलकर भी गतायु के लिए व्यर्थ हैं; [जैसे] द्रव्य के बिना गुण का उदय नहीं होता।")}

{shloka("in11", "२९", ["क्रियापथमतिक्रान्ताः केवलं देहमाप्लुताः", "चिह्नं कुर्वन्ति यद्दोषास्तदरिष्टं निरुच्यते"], "चिकित्सा के मार्ग को पार कर चुके और सम्पूर्ण देह में व्याप्त दोष जो चिह्न उत्पन्न करते हैं, वह अरिष्ट कहलाता है।")}

{box("key", "**अरिष्ट definition** (इ. ११/२९) — two conditions: दोष are (1) क्रियापथमतिक्रान्त, beyond treatment, and (2) केवलं देहमाप्लुत, spread through the whole body. The sign they produce is अरिष्ट.")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> १ वर्ष: अणुज्योति · बलि न खाए कौए · अरुन्धती अदृश्य
> ६ मास: भक्ति · शील · स्मृति · त्याग · बुद्धि · बल का अहेतुक निवर्तन · ललाट पर धमनी-जाल · चन्द्रवक्र रेखाएँ
> १ मास: मत्त-सदृश कम्प-गति-वचन · मल-मूत्र-रेतस् जल में डूबें · हस्त-पाद-मुख शुष्क/शून
> अरिष्ट = क्रियापथ-अतिक्रान्त + देह-व्याप्त दोष का चिह्न""",
    clinical="""
Personality change, loss of interest, memory decline and weakness without a cause may herald serious organic disease (brain tumour, dementia, cancer) — modern medicine investigates such 'unexplained' change. Failing visual acuity (not seeing a faint star like Alcor/अरुन्धती) is still a folk eye-test. The idea that treatment cannot help once disease has spread through the whole body parallels the concept of end-stage, multi-organ disease where care shifts to palliation.""",
    exam=dict(weight="अरिष्ट definition (इ. ११/२९) is a high-yield 2–5 mark question; time-limit MCQs are common.", long=["Define अरिष्ट. Classify अरिष्ट by time-limit as per अणुज्योतीय इन्द्रिय."], short=["अरिष्ट की परिभाषा", "षण्मासिक अरिष्ट"], viva=["Which star is used as a test?", "Which six things leave a man who will die in six months?"]),
    mistakes=["Defining अरिष्ट as 'any bad sign'. चरक's definition needs दोष **beyond treatment** and **pervading the whole body**."],
    q=[
        ("अरुन्धती न दिखना — आयु", ["एक वर्ष", "छह मास", "एक मास", "सात दिन"], 0, "च. इ. ११/५"),
        ("छह मास में मरने वाले से हटते हैं", ["भक्ति, शील, स्मृति, त्याग, बुद्धि, बल", "वात, पित्त, कफ", "केश, नख", "निद्रा, क्षुधा"], 0, "च. इ. ११/७"),
        ("'क्रियापथमतिक्रान्ताः' — किसकी परिभाषा?", ["अरिष्ट", "पूर्वरूप", "उपद्रव", "सम्प्राप्ति"], 0, "च. इ. ११/२९"),
        ("मत्त जैसे कम्प, गति, वचन — आयु", ["एक मास", "एक वर्ष", "छह मास", "तीन दिन"], 0, "च. इ. ११/१०"),
    ],
))

# ------------------------------------------------------------ इन्द्रिय १२ गोमयचूर्णीय
NOTES.append(dict(
    book="in", n=12, slug="gomayachurniya-duta-shakuna-arogya-lakshana",
    title="गोमयचूर्णीय इन्द्रिय (दूत, औत्पातिक, आतुरगृह अरिष्ट; अरिष्ट-सार; आरोग्य लक्षण; वैद्य का आचरण)",
    unit="Cha.In.12 — Gomayachurniyam Indriya Adhyaya (y2-sa2-54) · Paper I · term 3",
    glance=INTRO_IN + """
Chapter 12, the last, opens with cow-dung-like powder appearing on the scalp (death within a month) and medicines that fail despite correct use.
It describes ominous messengers (दूत), omens on the way (औत्पातिक) and signs in the patient's house; then sums up all twelve chapters in a list of the changes of the dying.
It gives the physician's ethic: not to announce impending death unasked, nor even when asked if it would harm the patient or another.
It closes with auspicious messengers, omens and dreams — the लक्षण of recovery (आरोग्य).""",
    objectives=["Describe दूत परीक्षा and औत्पातिक अरिष्ट.", "Summarise the general features of the dying (इ. १२/४६–६०).", "State the physician's conduct regarding prognosis.", "List the आरोग्य लक्षण."],
    terms=[("गोमयचूर्ण", "powder like dried cow-dung", "च. इ. १२/३"), ("दूत", "messenger who comes to call the physician", "च. इ. १२/९"), ("औत्पातिक", "ominous portent", "च. इ. १२/२५"), ("शकुन", "omen", "च. इ. १२/२६–३०"), ("आरोग्य लक्षण", "signs of recovery", "च. इ. १२/८७")],
    core=f"""
{shloka("in12", "३", ["यस्य गोमयचूर्णाभं चूर्णं मूर्धनि जायते", "सस्नेहं भ्रश्यते चैव मासान्तं तस्य जीवितम्"], "जिसके सिर पर गोबर के चूर्ण जैसा चूर्ण उत्पन्न हो और स्नेह-युक्त होकर गिरे, उसका जीवन मास के अन्त तक है।")}

{shloka("in12", "७", ["विज्ञातं बहुशः सिद्धं विधिवच्चावचारितम्", "न सिध्यत्योषधं यस्य नास्ति तस्य चिकित्सितम्"], "भली-भाँति जाना हुआ, अनेक बार सफल और विधिपूर्वक प्रयुक्त औषध भी जिस पर सिद्ध न हो, उसकी चिकित्सा नहीं है।")}

{shloka("in12", "१०", ["मुक्तकेशेऽथवा नग्ने रुदत्यप्रयतेऽथवा", "भिषगभ्यागतम् दृष्ट्वा दूतं मरणमादिशेत्"], "जब वैद्य खुले केश, नग्न, रोते हुए या अशुद्ध हो, उस समय आए दूत को देखकर [रोगी की] मृत्यु बताए।")}

{shloka("in12", "४६–४७", ["प्राणाः समुपतप्यन्ते विज्ञानमुपरुध्यते", "वमन्ति बलमङ्गानि चेष्टा व्युपरमन्ति च", "इन्द्रियाणि विनश्यन्ति खिलीभवति चेतना", "औत्सुक्यं भजते सत्त्वं चेतो भीराविशत्यपि"], "प्राण सन्तप्त होते हैं, विज्ञान रुक जाता है, अंग बल को त्याग देते हैं और चेष्टाएँ बन्द हो जाती हैं; इन्द्रियाँ नष्ट होती हैं, चेतना क्षीण हो जाती है, मन व्याकुल होता है और चित्त में भय प्रवेश करता है।")}

{shloka("in12", "६२–६३", ["मरणायेह रूपाणि पश्यताऽपि भिषग्विदा", "अपृष्टेन न वक्तव्यं मरणं प्रत्युपस्थितम्", "पृष्टेनापि न वक्तव्यं तत्र यत्रोपघातकम्", "आतुरस्य भवेद्दुःखमथवाऽन्यस्य कस्यचित्"], "मृत्यु के लक्षण देखते हुए भी, बिना पूछे वैद्य को निकट आई मृत्यु नहीं बतानी चाहिए; और पूछे जाने पर भी वहाँ नहीं बतानी चाहिए जहाँ उससे आघात पहुँचे — रोगी को या किसी अन्य को दुःख हो।")}

{shloka("in12", "८७", ["सत्त्वलक्षणसंयोगो भक्तिर्वैद्यद्विजातिषु", "साध्यत्वं न च निर्वेदस्तदारोग्यस्य लक्षणम्"], "सत्त्व [मनोबल] के लक्षणों का होना, वैद्य और द्विजों में श्रद्धा, रोग का साध्य होना और निर्वेद [निराशा] का न होना — ये आरोग्य के लक्षण हैं।")}

{box("key", "**Ethic of prognosis** (इ. १२/६२–६४): do not volunteer a death prognosis; do not tell it even when asked if it will hurt; but silently decline treatment where अरिष्ट is clear. Where the signs are the opposite, confidently foretell recovery (इ. १२/६५).")}
""",
    infographic="""
> 🔑 **KEY** — text infographic (drawn version pending)
>
> अरिष्ट स्रोत: शरीर (गोमयचूर्ण, औषध-असिद्धि) · दूत (वेश, वाहन, समय, वचन) · पथ औत्पातिक · आतुर-गृह
> अरिष्ट-सार (१२/४६–६०): प्राण-ताप · विज्ञान-रोध · इन्द्रिय-नाश · स्मृति-मेधा-ह्री-श्री का जाना · ओज-तेज नाश · छाया विकृति · शुक्र च्युति …
> आरोग्य लक्षण: शुभ दूत · शुभ शकुन · शुभ स्वप्न · सत्त्व · श्रद्धा · साध्यता · अनिर्वेद""",
    clinical="""
**Breaking bad news**: modern palliative care (e.g. the SPIKES protocol) also asks what the patient wants to know and avoids harm in disclosure — close to चरक's rule. Today, however, patient autonomy and informed consent mean prognosis is shared honestly when the patient wishes, rather than withheld.
**Treatment failure despite correct, proven therapy** is a recognised poor-prognosis marker (refractory disease).
दूत and शकुन belong to the culture of the time; modern medicine does not use them, and students should learn them as text.""",
    exam=dict(weight="दूत परीक्षा and the prognosis-disclosure ethic are frequent short notes; आरोग्य लक्षण is a common viva.", long=["Describe दूत, शकुन and आतुरगृह अरिष्ट and the आरोग्य लक्षण as per गोमयचूर्णीय इन्द्रिय."], short=["दूत परीक्षा", "मृत्यु की सूचना देने में वैद्य का आचरण", "आरोग्य लक्षण"], viva=["What appears on the scalp in this chapter's first sign?", "Should a physician announce death when not asked?"]),
    mistakes=["Writing that the physician must always disclose death. चरक forbids it unasked, and even when asked if it harms anyone."],
    q=[
        ("सिर पर गोमय जैसा चूर्ण — आयु", ["एक मास", "एक वर्ष", "छह मास", "सात दिन"], 0, "मासान्तं तस्य जीवितम् — च. इ. १२/३"),
        ("बिना पूछे मृत्यु की सूचना", ["नहीं देनी चाहिए", "अवश्य देनी चाहिए", "केवल राजा को", "केवल दूत को"], 0, "अपृष्टेन न वक्तव्यं — च. इ. १२/६२"),
        ("आरोग्य लक्षण में है", ["निर्वेद का अभाव", "दूत का रोना", "औषध असिद्धि", "गोमयचूर्ण"], 0, "च. इ. १२/८७"),
        ("विधिवत् प्रयुक्त सिद्ध औषध भी असफल", ["अचिकित्स्य", "सुखसाध्य", "याप्य", "स्वस्थ"], 0, "नास्ति तस्य चिकित्सितम् — च. इ. १२/७"),
    ],
))


# ---------------------------------------------------------------- MCQ sets
def balanced(qs, cid):
    rnd = random.Random(cid)
    targets = []
    while len(targets) < len(qs):
        b = [0, 1, 2, 3]
        rnd.shuffle(b)
        targets += b
    out = []
    for i, ((q, correct, wrongs, why, ref), t) in enumerate(zip(qs, targets), 1):
        opts = list(wrongs)
        opts.insert(t, correct)
        out.append({
            "question_id": f"{cid}.q{i:02d}",
            "prompt_hi": q,
            "options": [{"option_id": f"o{j+1}", "text_hi": o} for j, o in enumerate(opts)],
            "correct_option_ids": [f"o{t+1}"],
            "explanation_hi": why,
            "refs": [ref],
            "points": 1,
        })
    return out


S = {s["n"]: note(s)[0] for s in NOTES if s["book"] == "sha"}
I = {s["n"]: note(s)[0] for s in NOTES if s["book"] == "in"}
SET_SHA = [
    ("चरक के अनुसार चतुर्विंशति तत्त्व पुरुष में विकारों की संख्या", "१६", ["८", "२४", "५"], "विकाराश्चैव षोडश — च. शा. १/६३।", S[1]),
    ("धी, धृति, स्मृति से भ्रष्ट होकर किया अशुभ कर्म", "प्रज्ञापराध", ["असात्म्येन्द्रियार्थ संयोग", "परिणाम", "दैव"], "च. शा. १/१०२।", S[1]),
    ("रक्ताधिक बीज के दो भाग होने पर", "दो कन्याएँ", ["दो पुत्र", "एक पुत्र-एक कन्या", "नपुंसक"], "रक्ताधिकं वा यदि भेदमेति द्विधा सुते सा सहिते प्रसूते — च. शा. २/१३।", S[2]),
    ("चरक के अनुसार मातृज भाव", "हृदय", ["अस्थि", "केश", "शुक्र"], "च. शा. ३/६।", S[3]),
    ("तीसरे मास में गर्भ", "सब इन्द्रियाँ और अंग एक साथ बनते हैं", ["खेटभूत होता है", "स्थिर होता है", "ओज अस्थिर होता है"], "च. शा. ४/११।", S[4]),
    ("तामस सत्त्व के भेद", "पाशव, मात्स्य, वानस्पत्य", ["ब्राह्म, आर्ष, ऐन्द्र", "आसुर, राक्षस, पैशाच", "सार्प, प्रैत, शाकुन"], "च. शा. ४/३९।", S[4]),
    ("पुरुष में वायु का प्रतिरूप (लोक-पुरुष साम्य)", "प्राण", ["मूर्ति", "क्लेद", "अन्तरात्मा"], "वायुः प्राणः — च. शा. ५/५।", S[5]),
    ("आहार परिणामकर भाव में 'मार्दव' उत्पन्न करता है", "स्नेह", ["ऊष्मा", "वायु", "काल"], "स्नेहो मार्दवं जनयति — च. शा. ६/१५।", S[6]),
    ("चरक के अनुसार शोणित का अञ्जलि प्रमाण", "८", ["९", "१०", "७"], "अष्टौ शोणितस्य — च. शा. ७/१५।", S[7]),
    ("नवें मास में गर्भिणी को", "मधुर औषध सिद्ध तैल से अनुवासन", ["क्षीर नवनीत", "अनुपस्कृत शीत क्षीर", "क्षीर यवागू"], "च. शा. ८/३२।", S[8]),
]
SET_IN = [
    ("अरिष्ट रूप विकृति का प्रकार", "निमित्तानुरूपा", ["लक्ष्यनिमित्ता", "लक्षणनिमित्ता", "प्रकृतिजा"], "च. इ. १/६–७।", I[1]),
    ("'पुष्पं यथा पूर्वरूपं फलस्य' — पुष्प किसकी उपमा?", "अरिष्ट", ["निदान", "सम्प्राप्ति", "उपशय"], "च. इ. २/३।", I[2]),
    ("स्पर्श परीक्षा में परासु की मन्या", "स्पन्दन नहीं करती", ["अति स्पन्दन", "उष्ण", "शूनता"], "च. इ. ३/६।", I[3]),
    ("कान बन्द करके जो नहीं सुना जाता", "ज्वालाशब्द", ["मेघशब्द", "शङ्खशब्द", "हंसस्वर"], "च. इ. ४/२०।", I[4]),
    ("फलवान् स्वप्न", "भाविक और दोषज", ["दृष्ट और श्रुत", "प्रार्थित और कल्पित", "दिवास्वप्न"], "च. इ. ५/४३–४४।", I[5]),
    ("विनाश के लिए छाया", "वायवी", ["आग्नेयी", "आम्भसी", "पार्थिवी"], "च. इ. ७/१३।", I[7]),
    ("नए सीमन्त-आवर्त — स्वस्थ व्यक्ति की आयु", "छह रात्रि", ["तीन दिन", "एक वर्ष", "एक मास"], "अरोगाणां पुनस्त्वेतत् षड्रात्रं परमुच्यते — च. इ. ८/७।", I[8]),
    ("शङ्खक रोग कितने समय में मारता है?", "तीन रात्रि", ["सात दिन", "एक पक्ष", "एक मास"], "च. इ. ९/२०।", I[9]),
    ("सद्योमरणीय अध्याय में प्रधान दोष", "वात", ["पित्त", "कफ", "रक्त"], "च. इ. १०/४–१८।", I[10]),
    ("'क्रियापथमतिक्रान्ताः केवलं देहमाप्लुताः' — किसकी परिभाषा?", "अरिष्ट", ["पूर्वरूप", "उपद्रव", "व्याधि"], "च. इ. ११/२९।", I[11]),
]
SETS = [
    ("sa2.sharirasthana.set-1", "संहिता अध्ययन-२ — चरक शारीरस्थान अभ्यास सेट: पुरुष, गर्भ, सत्त्व, शरीर सङ्ख्या, गर्भिणी परिचर्या (AaptaKosha editorial)", SET_SHA),
    ("sa2.indriyasthana.set-1", "संहिता अध्ययन-२ — चरक इन्द्रियस्थान अभ्यास सेट: अरिष्ट लक्षण (AaptaKosha editorial)", SET_IN),
]

LINKS = {f"y2-sa2-{34 + n}": [cid] for n, cid in S.items()}
LINKS.update({f"y2-sa2-{42 + n}": [cid] for n, cid in I.items()})
LINKS["y2-sa2-35"].append(SETS[0][0])
LINKS["y2-sa2-43"].append(SETS[1][0])


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        set_id = SETS[0][0] if spec["book"] == "sha" else SETS[1][0]
        book = "Sharirasthana" if spec["book"] == "sha" else "Indriyasthana"
        title = f"Samhita Adhyayan-2 — Charaka {book} {spec['n']}: {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-SA2",
               "title": title, "body_md": md, "related": {"assessment": set_id}}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-SA2"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-SA2", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-SA2"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-SA2"], "question_count": len(qs), "order": order}
            entries.append(e)
            by_id[cid] = e

    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y2.json")
    cur = json.load(open(cur_p, encoding="utf8"))
    seen = set()

    def walk(nodes):
        for nd in nodes:
            if nd.get("node_id") in LINKS:
                ids = nd.get("content_ids", [])
                nd["content_ids"] = ids + [x for x in LINKS[nd["node_id"]] if x not in ids]
                seen.add(nd["node_id"])
            walk(nd.get("children", []))

    for s in cur["subjects"]:
        if s["subject_id"] == "AyUG-SA2":
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


main()
