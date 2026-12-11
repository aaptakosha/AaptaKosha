#!/usr/bin/env python3
"""MCQ length giveaway fix (audit, 11 Dec 2026): longer / fuller distractors, keys unchanged.

Maps question_id -> {option_id: new distractor text}. Never touches a correct option (asserted).
Idempotent. AaptaKosha editorial, AI-drafted; expert review pending (review/content-review.md)."""
import glob, json, os

F = {
# AH Su 1
"ashtanga.hridaya.sutra.01.q14": {"b": "रस, वीर्य, विपाक और प्रभाव का परीक्षण"},
"ashtanga.hridaya.sutra.01.q17": {"b": "दर्शन-स्पर्शन-प्रश्न-देश-काल"},
# AH Su 2
"ashtanga.hridaya.sutra.02.revision.q2": {"d": "बहुत कठोर, मोटा और लगभग चार अंगुल लम्बा"},
"ashtanga.hridaya.sutra.02.revision.q3": {"d": "केवल पूर्ण स्वस्थ युवा व्यक्ति में"},
"ashtanga.hridaya.sutra.02.revision.q4": {"a": "केवल पृष्ठ और उदर पर"},
"ashtanga.hridaya.sutra.02.revision.q6": {"c": "केवल बलवान, युवा और स्निग्ध आहार लेने वाले"},
"ashtanga.hridaya.sutra.02.revision.q10": {"c": "सभी स्वस्थ व्यक्तियों में, विशेषकर प्रातःकाल और व्यायाम के बाद"},
"ashtanga.hridaya.sutra.02.revision.q16": {"c": "हमेशा कठोर, लम्बा और बिना अवसर देखे बोलना"},
"ashtanga.hridaya.sutra.02.revision.q18": {"d": "सिर पर भारी भार रखकर तेज़ी से नदी पार करना"},
"ashtanga.hridaya.sutra.02.revision.q20": {"b": "अतिनिद्रा, अतिभोजन और इन्द्रियों का अनियन्त्रित भोग"},
# AT set 1
"at.agada-tantra.set-1.q01": {"o1": "विष्णु से उत्पन्न होना"},
"at.agada-tantra.set-1.q03": {"o4": "विकासि (फैलने वाला)"},
# AT set 2
"at.agada-tantra.set-2.q06": {"o1": "मात्रा विरोध (समान मात्रा में मिलाना)"},
"at.agada-tantra.set-2.q09": {"o2": "क्षार, लवण, मद्य और कटु द्रव्य"},
"at.agada-tantra.set-2.q05": {"o4": "अनिर्देश्यरस (अव्यक्त रस) होने से"},
# AT set 3
"at.agada-tantra.set-3.q03": {"o1": "ज्वर, हिक्का, अतिसार और वमन"},
"at.agada-tantra.set-3.q04": {"o2": "केवल लङ्घन और रक्तमोक्षण, शोधन नहीं"},
"at.agada-tantra.set-3.q05": {"o1": "चरक संहिता (सूत्रस्थान ४)"},
"at.agada-tantra.set-3.q07": {"o4": "रक्तमोक्षण से आरम्भ"},
"at.agada-tantra.set-3.q09": {"o1": "सिकुड़ी हुई (miosis, pin-point)"},
# Ch Su 2
"charaka.sutra.02.q01": {"d": "योग्य भिषक् के गुण और चिकित्सा की योग्यता"},
"charaka.sutra.02.q04": {"b": "भिषक् के गुण, अध्याय का समापन और 28 यवागू की सूची"},
"charaka.sutra.02.q05": {"b": "द्रव्य का स्वाद और रंग"},
"charaka.sutra.02.q06": {"c": "केवल श्लोकों के स्मरण और द्रव्यों के नाम-रूप की पहचान से"},
"charaka.sutra.02.q09": {"b": "अध्याय का परिचय और शिरोविरेचन द्रव्यों की प्रारम्भिक सूची"},
"charaka.sutra.02.q11": {"c": "धन, प्रसिद्धि, शारीरिक बल और प्रभावशाली वाक्पटुता से युक्त होना"},
"charaka.sutra.02.q12": {"c": "द्रव्य, दोष, धातु, मल तथा अग्नि का वर्णन"},
# Ch Su 3
"charaka.sutra.03.q01": {"a": "आन्तरिक पंचकर्म औषध और उनकी मात्रा"},
"charaka.sutra.03.q02": {"d": "छः विरेचन आश्रय और उनके आन्तरिक प्रयोग"},
"charaka.sutra.03.q05": {"c": "ऋतुचर्या और ऋतु अनुसार आहार"},
"charaka.sutra.03.q06": {"b": "शिरोरुजा और पार्श्वरुजा के बाह्य प्रदेह"},
"charaka.sutra.03.q07": {"c": "कुष्ठ, किलास और इन्द्रलुप्त के चूर्णप्रदेह"},
"charaka.sutra.03.q11": {"c": "वमन, विरेचन, बस्ति (शोधन कर्म)"},
"charaka.sutra.03.q12": {"b": "दोषों की नई परिभाषा और उनके प्रकोप के कारण विस्तार से बताना"},
}
F.update({
"ashtanga.hridaya.sutra.03.revision.q1": {"b": "केवल चन्द्रमा की कलाएँ और नक्षत्र"},
"ashtanga.hridaya.sutra.03.revision.q5": {"a": "केवल लघु, शीत और अल्प मात्रा में रूक्ष आहार, साथ में उपवास"},
"ashtanga.hridaya.sutra.03.revision.q6": {"c": "बल की अचानक वृद्धि और अग्नि का तीव्र होना"},
"ashtanga.hridaya.sutra.03.revision.q7": {"b": "दिवास्वप्न, दुग्धपान और गुरु-स्निग्ध भोजन"},
"ashtanga.hridaya.sutra.03.revision.q8": {"d": "शीतल जल, शीतल वातावरण और मधुर-स्निग्ध आहार"},
"ashtanga.hridaya.sutra.03.revision.q9": {"c": "तीव्र धूप, गर्म हवा और अग्नि के समीप वाला स्थान"},
"ashtanga.hridaya.sutra.03.revision.q11": {"a": "अत्यधिक गुरु, शीत और स्निग्ध आहार"},
"ashtanga.hridaya.sutra.03.revision.q13": {"b": "वर्षा का मटमैला जल, जिसे पीने से शरद में पित्त बढ़ता है"},
"ashtanga.hridaya.sutra.03.revision.q14": {"b": "सभी शीतल पदार्थ, चन्द्रप्रकाश, तिक्त घृत और मधुर आहार"},
"ashtanga.hridaya.sutra.03.revision.q15": {"b": "हर ऋतु में केवल उसी ऋतु का एक प्रधान रस लेना चाहिए, शेष पाँच रस वर्जित हैं"},
"ashtanga.hridaya.sutra.03.revision.q16": {"c": "ऋतु बदलते ही एक ही दिन में पुरानी चर्या छोड़कर पूरी नई चर्या अपना लेनी चाहिए"},
})
F.update({
# Ch Su 5
"charaka.sutra.05.revision.q02": {"d": "पूरा पेट भरकर, विशेषकर रात्रि में सेवन"},
"charaka.sutra.05.revision.q03": {"b": "केवल गहरी निद्रा और भूख-प्यास का अस्थायी शमन"},
"charaka.sutra.05.revision.q04": {"d": "दधि, माष, मत्स्य और शुष्क मांस आदि"},
"charaka.sutra.05.revision.q06": {"a": "क्योंकि दिन में लगाने से तीव्र प्यास लगती है और नेत्र में दाह होता है"},
"charaka.sutra.05.revision.q08": {"b": "केवल दिवा और रात्रि में लिए जाने वाले दो प्रकार"},
"charaka.sutra.05.revision.q10": {"c": "तीव्र तृष्णा, मूर्च्छा और नासा से रक्तस्राव"},
"charaka.sutra.05.revision.q12": {"a": "कोई निश्चित माप नहीं; किसी भी लम्बाई की नली चल सकती है"},
"charaka.sutra.05.revision.q16": {"c": "केवल निद्रा लाना और भोजन के बाद पाचन को तीव्र करना"},
"charaka.sutra.05.revision.q17": {"c": "अत्यन्त तीक्ष्ण और सीधा, ताकि जिह्वा का मल पूरी तरह छिल जाए"},
"charaka.sutra.05.revision.q18": {"b": "केवल दृष्टि-वृद्धि, केशों की वृद्धि और नेत्र-ज्योति से सम्बन्धित लाभ"},
# Ch Su 6
"charaka.sutra.06.revision.q01": {"c": "औषधनिर्माण और भेषज-कल्पना"},
"charaka.sutra.06.revision.q07": {"c": "स्निग्ध, उष्ण, गुरु और मधुर-अम्ल-लवण आहार"},
"charaka.sutra.06.revision.q10": {"d": "कटु, उष्ण, रूक्ष और लवण-अम्ल प्रधान"},
"charaka.sutra.06.revision.q15": {"b": "अत्यन्त उष्ण, गुरु और तीक्ष्ण"},
"charaka.sutra.06.revision.q17": {"d": "केवल ऋतु के अनुसार बदलने वाली अनुकूलता (ऋतुसात्म्य)"},
# Ch Su 7
"charaka.sutra.07.revision.q01": {"b": "सभी वेगों को बलपूर्वक रोककर संयम बढ़ाना"},
"charaka.sutra.07.revision.q02": {"a": "अतिनिद्रा और तन्द्रा"},
"charaka.sutra.07.revision.q04": {"b": "तृष्णा और मुखशोष"},
"charaka.sutra.07.revision.q05": {"d": "तन्द्रा और अतिनिद्रा"},
"charaka.sutra.07.revision.q07": {"a": "अतिनिद्रा और भूख का बढ़ना"},
"charaka.sutra.07.revision.q11": {"b": "क्षुधा-पिपासा और मूत्र-पुरीष के वेग"},
"charaka.sutra.07.revision.q19": {"c": "केवल व्यायाम और औषधि-सेवन में"},
# Ch Su 8
"charaka.sutra.08.revision.q01": {"d": "पञ्चकोश (अन्नमय आदि)"},
"charaka.sutra.08.revision.q06": {"b": "दोष, धातु, मल और अग्नि के परस्पर संयोग से"},
"charaka.sutra.08.revision.q07": {"a": "पाँच—प्रत्येक इन्द्रिय का एक विकृत रूप"},
"charaka.sutra.08.revision.q08": {"b": "शब्द और स्पर्श"},
"charaka.sutra.08.revision.q09": {"d": "इन्द्रियों का पूर्ण निरोध और विषयों से सर्वथा अलगाव"},
"charaka.sutra.08.revision.q10": {"d": "केवल शारीरिक बल और मेद की वृद्धि"},
"charaka.sutra.08.revision.q12": {"c": "केवल ऋतु और भोजन के तुरन्त बाद का समय"},
})
F.update({
"charaka.sutra.08.revision.q16": {"c": "केवल शल्यकर्म और रसायन-वाजीकरण"},
# Ch Su 9
"charaka.sutra.09.revision.q01": {"a": "निदान, चिकित्सा, पथ्य और अपथ्य सेवन"},
"charaka.sutra.09.revision.q04": {"d": "दुर्लभता, अधिक मूल्य और केवल एक ही कल्पना"},
"charaka.sutra.09.revision.q05": {"c": "भयप्रवणता और आलस्य"},
"charaka.sutra.09.revision.q06": {"a": "चिकित्सक से अपने रोग के लक्षण छिपाना"},
"charaka.sutra.09.revision.q10": {"b": "शास्त्र का अध्ययन चिकित्सा-कर्म में बाधक होता है"},
"charaka.sutra.09.revision.q11": {"d": "केवल धन, यश, पद, वाक्पटुता और राजसभा में प्रतिष्ठा"},
"charaka.sutra.09.revision.q12": {"c": "दिन, रात्रि, ऋतु, देश और रोगी की आयु"},
"charaka.sutra.09.revision.q15": {"a": "वाक्पटुता, प्रसिद्धि, धन-संपत्ति, राजाश्रय और सुन्दर वेश"},
"charaka.sutra.09.revision.q18": {"a": "अहंकार, स्पर्धा, दम्भ, ईर्ष्या और लोभ"},
# Ch Su 10
"charaka.sutra.10.revision.q01": {"a": "केवल रोगी और चिकित्सक के दो पाद"},
"charaka.sutra.10.revision.q02": {"d": "रोगी की कोई भूमिका नहीं है, केवल चिकित्सक ही परिणाम तय करता है"},
"charaka.sutra.10.revision.q03": {"a": "क्योंकि सभी रोग केवल एक ही दोष से उत्पन्न होते हैं"},
"charaka.sutra.10.revision.q04": {"c": "केवल रोगी का नाम, आयु और व्यवसाय पूछना"},
"charaka.sutra.10.revision.q05": {"c": "हर रोग में एक ही औषधि, बिना कारण का विचार किए"},
"charaka.sutra.10.revision.q06": {"b": "याप्य और अनुपक्रम (प्रत्याख्येय)"},
"charaka.sutra.10.revision.q08": {"a": "चार—वात, पित्त, कफ और सन्निपात के अनुसार"},
"charaka.sutra.10.revision.q09": {"c": "रोग सर्वमार्गानुसारी और उपद्रवयुक्त हो"},
"charaka.sutra.10.revision.q10": {"d": "रोग सर्वमार्गानुसारी हो और अनेक उपद्रव भी हों"},
"charaka.sutra.10.revision.q12": {"c": "तुरन्त पूर्णतः नष्ट होने वाला और कभी न लौटने वाला रोग"},
"charaka.sutra.10.revision.q13": {"b": "नवीन, एकपथ, एकदोषज और उपद्रवरहित रोग जो सुखसाध्य हो"},
})
F.update({
# Ch Su 11
"charaka.sutra.11.q01": {"o4": "आहार, निद्रा, ब्रह्मचर्य (तीन उपस्तम्भ)"},
"charaka.sutra.11.q04": {"o2": "प्रत्यक्ष का कोई उपयोग नहीं; केवल शास्त्र ही प्रमाण है और तर्क की कोई आवश्यकता नहीं"},
"charaka.sutra.11.q05": {"o4": "आहार, स्वप्न, ब्रह्मचर्य, शारीरिक बल और ओज"},
"charaka.sutra.11.q06": {"o2": "केवल गुरु का उपदेश और शास्त्र-वचन (आप्तोपदेश)"},
"charaka.sutra.11.q07": {"o3": "केवल वायु और आकाश के संयोग से"},
"charaka.sutra.11.q10": {"o3": "भूत, वर्तमान और भविष्य काल"},
"charaka.sutra.11.q11": {"o4": "केवल शाखा, कोष्ठ और मर्मास्थिसन्धि नामक रोगमार्गों के साथ"},
"charaka.sutra.11.q12": {"o3": "आहार, निद्रा, व्यायाम और ऋतु के अनुसार दिनचर्या का अभाव"},
"charaka.sutra.11.q14": {"o3": "प्रत्यक्ष, अनुमान, युक्ति और आप्तोपदेश"},
"charaka.sutra.11.q17": {"o2": "दैवव्यपाश्रय, युक्तिव्यपाश्रय और सत्त्वावजय चिकित्सा"},
"charaka.sutra.11.q18": {"o1": "केवल रोग पूरी तरह बढ़ जाने और जीर्ण होने पर ही उपचार आरम्भ करना"},
# Ch Su 12
"charaka.sutra.12.q02": {"o4": "धातुओं का क्षय और ह्रास"},
"charaka.sutra.12.q05": {"o2": "कटु, तिक्त, कषाय रस और लघु, रूक्ष, शीत, खर, विशद गुण"},
"charaka.sutra.12.q06": {"o2": "केवल अन्न का पाचन और रस-रक्त का रञ्जन"},
"charaka.sutra.12.q07": {"o2": "मन का ज्ञाता और भोक्ता"},
"charaka.sutra.12.q11": {"o2": "सदैव रोग उत्पन्न करते हैं, चाहे वे प्रकृतिस्थ हों या विकृत, इसलिए उनका शमन आवश्यक है"},
"charaka.sutra.12.q12": {"o3": "वे केवल बाह्य जगत (लोक) में कार्य करते हैं"},
"charaka.sutra.12.q15": {"o3": "राजा द्वारा युद्ध से लौटे विजयी सैनिकों के अभिनन्दन से"},
"charaka.sutra.12.q18": {"o1": "केवल वार्योविद और मरीचि के अलग-अलग मत"},
# DG fundamentals 3
"dg.fundamentals.set-3.q03": {"o3": "Curcumin — anti-inflammatory/antioxidant"},
"dg.fundamentals.set-3.q09": {"o2": "Biological Diversity Act, 2002"},
"dg.fundamentals.set-3.q06": {"o1": "केवल जल (क्वाथ की तरह उबालकर निकाला सत्त्व)"},
# KS p2 17-20
"ks.kriya-sharir.p2-units-17-20.q04": {"o1": "Intrinsic pathway and platelets only"},
})
F.update({
"ks.kriya-sharir.p2-units-21-24.q07": {"o4": "Thin descending limb of the loop only"},
"ks.kriya-sharir.p2-units-21-24.q01": {"o1": "Pancreatic β-cells (insulin release)"},
"ks.kriya-sharir.p2-units-21-24.q06": {"o4": "गाढ़ा, ग्रन्थियुक्त और वस्त्र पर स्थायी दाग छोड़ने वाला"},
"madhava.nidana.06-08.revision.q03": {"o2": "अधिक बल और ओज देता है"},
"madhava.nidana.11-12.revision.q03": {"o1": "जलन और रक्तस्राव होना"},
"rb.aushadhi-prayoga.set-4.q05": {"o1": "१ कर्ष प्रतिदिन"},
"rb.aushadhi-prayoga.set-4.q06": {"o3": "निम्ब पत्र क्वाथ"},
"rb.aushadhi-prayoga.set-4.q07": {"o4": "दशमूल क्वाथ"},
"rb.aushadhi-prayoga.set-4.q08": {"o3": "भृङ्गराज तैल (केश्य)"},
"rb.aushadhi-prayoga.set-4.q09": {"o3": "NIN, हैदराबाद (ICMR)"},
"roga-nidan.paper1.units-17-28.revision.q07": {"o2": "प्रकृति, विकृति और सार परीक्षा"},
"roga-nidan.paper1.units-17-28.revision.q10": {"o2": "केवल टेलीमेडिसिन परामर्श और ऑनलाइन औषधि-वितरण"},
"roga-nidan.paper1.units-17-28.revision.q08": {"o4": "अनुकूल — रोग शमन और दोष-पाक पूर्ण होने का सूचक"},
"rs.rachana-sharir.set-1.q01": {"o3": "केवल पञ्चमहाभूतों के विकारों का समुदाय होना"},
"rs.rachana-sharir.set-1.q02": {"o1": "तीक्ष्ण शस्त्र, जैसे मण्डलाग्र या वृद्धिपत्र"},
"rs.rachana-sharir.set-1.q04": {"o3": "१६ — ग्रीवा और शिर के चारों ओर"},
"rs.rachana-sharir.set-1.q06": {"o3": "नाभिनाडी का बनकर माता से जुड़ना"},
"rs.rachana-sharir.set-1.q08": {"o2": "Uterine cavity (fundus region)"},
"rs.rachana-sharir.set-2.q03": {"o3": "Interphalangeal joint of thumb"},
"rs.rachana-sharir.set-2.q01": {"o4": "केवल शाखाओं (हाथ-पैर) में"},
"rs.rachana-sharir.set-2.q09": {"o1": "स्फिक्, ग्रीवा और उदर का सूखना"},
"sa2.charaka-nidana.set-1.q10": {"o1": "आमाशय, पक्वाशय और यकृत्"},
"sa2.charaka-vimana.set-1.q02": {"o1": "द्रव्य का स्वभाव (गुरु-लघु आदि प्रकृति)"},
"sa2.indriyasthana.set-1.q03": {"o1": "अत्यधिक और तीव्र स्पन्दन"},
"sw.swasthavritta.set-1.q01": {"o2": "दोष, धातु, मल और अग्नि"},
"sw.swasthavritta.set-1.q02": {"o3": "Secondary — early diagnosis and treatment"},
"sw.swasthavritta.set-1.q08": {"o1": "एकदम और पूर्ण त्याग (एक ही दिन में)"},
"sw.swasthavritta.set-2.q01": {"o1": "स्वात्माराम की हठयोगप्रदीपिका"},
"sw.swasthavritta.set-3.q01": {"o2": "DPT booster-1 and OPV booster"},
"sw.swasthavritta.set-3.q02": {"o4": "ऊर्ध्वजत्रुगत रोगों की चिकित्सा"},
"sw.swasthavritta.set-3.q03": {"o4": "प्रति 1,00,000 महिलाएँ प्रति वर्ष"},
"sw.swasthavritta.set-3.q05": {"o4": "जिनेवा (स्विट्ज़रलैण्ड)"},
"sw.swasthavritta.set-3.q10": {"o3": "केवल रसायन और वाजीकरण द्वारा आयु और बल की वृद्धि"},
})

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..", "data", "assessments")
    n = 0
    for path in sorted(glob.glob(os.path.join(root, "*.json"))):
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        changed = False
        for q in doc["questions"]:
            for oid, text in F.get(q["question_id"], {}).items():
                assert oid not in q["correct_option_ids"], q["question_id"]
                opt = next(o for o in q["options"] if o["option_id"] == oid)
                if opt["text_hi"] != text:
                    opt["text_hi"] = text
                    changed = True
                    n += 1
        if changed:
            with open(path, "w", encoding="utf-8") as f:
                f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    print(f"{n} distractors updated ({len(F)} in the list)")
