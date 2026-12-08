#!/usr/bin/env python3
"""AyUG-RS (Rachana Sharir) Paper I study notes 01-08 + 2 MCQ sets of 10.

One note per NCISM y1 Paper I unit (y1-rs-1 … y1-rs-8): शरीरोपक्रमणीय, परिभाषा, गर्भ, अस्थि, सन्धि,
स्नायु, पेशी, केश-दन्त-नख. The modern companion units of Paper I (embryology, osteology, arthrology,
myology) are covered inside the matching note's 🩺 box. Follows docs/CONTENT_RULES.md.

Shloka sources — every quoted line is asserted to occur verbatim (spacing, dandas, OCR hyphens and
footnote markers aside) in a saved witness before a note is written (see rs_notes_lib.py):
  * सुश्रुत शारीर १–१० — Sanskrit Wikisource rev 398183: sources/sushruta.sharira.sa-wikisource.json
  * चरक शारीर ३, ४, ६, ७ — Sanskrit Wikisource rev 332687: sources/charaka.sharira.sa-wikisource.json
  * चरक इन्द्रिय १, ८ — Sanskrit Wikisource: sources/charaka.indriya.sa-wikisource.json
  * चरक सूत्र १७, विमान ८ — carakasamhitaonline.com: sources/charaka.{sutra.17,vimana.08}.carakasamhitaonline.json
  * चरक सूत्र २८ — Sanskrit Wikisource: sources/charaka.sutra.28.sa-wikisource.json
  * शार्ङ्गधर पूर्व ५ — the samhita file in this repo
Modern anatomy is standard textbook material; disputed counts are marked. AaptaKosha editorial,
AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-rs-paper1-notes.py
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from rs_notes_lib import DATA, note, balanced  # noqa: E402
import rs_notes_data_1, rs_notes_data_2  # noqa: E402

NOTES = rs_notes_data_1.NOTES + rs_notes_data_2.NOTES
N = {s["n"]: f"note.rs.{s['n']:02d}-{s['slug']}" for s in NOTES}

SET1 = [
    ("चरक के अनुसार शरीर की परिभाषा में 'समयोगवाहि' का अर्थ", "धातुओं के सम-योग में [जीवन] वहन करने वाला", ["चेतना का आश्रय", "पञ्चमहाभूतों का समुदाय", "छः अङ्गों वाला"], "तत्र शरीरं नाम चेतनाधिष्ठानभूतं पञ्चमहाभूतविकारसमुदायात्मकं समयोगवाहि — च. शा. ६/४।", N[1]),
    ("सुश्रुत के शव-संशोधन में अवघर्षण (रगड़ने) के लिए प्रयुक्त", "उशीर, बाल, वेणु या बल्वज की कूँची", ["तीक्ष्ण शस्त्र", "क्षार", "अग्नि"], "सु. शा. ५/४९।", N[1]),
    ("सुश्रुत के अनुसार मणिबन्ध और गुल्फ में आश्रित संरचना", "जाल", ["रज्जु", "सेवनी", "सीमन्त"], "मांससिरास्नाय्वस्थिजालानि … मणिबन्धगुल्फसंश्रितानि — सु. शा. ५/१२।", N[2]),
    ("रज्जु की संख्या और स्थान", "४ — पृष्ठवंश के दोनों ओर", ["६ — हाथ-पैर", "७ — शिर", "१६ — ग्रीवा"], "महत्यो मांसरज्जवश्चतस्रः पृष्ठवंशमुभयतः — सु. शा. ५/१४।", N[2]),
    ("सुश्रुत के अनुसार गर्भ को 'संहन्ति' (ठोस बनाने) वाला महाभूत", "पृथ्वी", ["आकाश", "वायु", "जल"], "पृथिवी संहन्ति — सु. शा. ५/३।", N[3]),
    ("सुश्रुत के अनुसार चतुर्थ मास में चेतना-धातु के प्रकट होने का कारण", "गर्भ-हृदय का प्रकट होना", ["शिर का बनना", "नाभिनाडी का बनना", "ओज का स्थिर होना"], "गर्भहृदयप्रव्यक्तिभावाच्चेतनाधातुरभिव्यक्तो भवति — सु. शा. ३/१८।", N[3]),
    ("बीजभागावयव के दूषित होने पर उत्पन्न कन्या", "पूतिप्रजा", ["वन्ध्या", "वार्ता", "तृणपुत्रिका"], "च. शा. ४/३०।", N[3]),
    ("Fertilisation सामान्यतः कहाँ होता है?", "Ampulla of uterine tube", ["Uterine cavity", "Ovary", "Cervix"], "Standard embryology.", N[3]),
    ("सुश्रुत के अनुसार 'कपाल' अस्थि का स्थान नहीं है", "पार्श्व", ["जानु", "तालु", "शङ्ख"], "पार्श्व-पृष्ठ-उरस् में वलय अस्थि — सु. शा. ५/२०।", N[4]),
    ("चरक की ३६० अस्थियों में दन्तोलूखल की संख्या", "३२", ["२०", "२४", "६०"], "द्वात्रिंशद्दन्तोलूखलानि — च. शा. ७/६।", N[4]),
]
SET2 = [
    ("सुश्रुत के अनुसार चेष्टावन्त सन्धियाँ कहाँ हैं?", "शाखा, हनु और कटि", ["शिर और ग्रीवा", "उरस् और पृष्ठ", "केवल शाखा"], "शाखासु हन्वोः कट्यां च चेष्टावन्तस्तु सन्धयः — सु. शा. ५/२५।", N[5]),
    ("मण्डल सन्धि का स्थान नहीं है", "श्रोत्र", ["कण्ठ", "हृदय", "नेत्र"], "श्रोत्र-शृङ्गाटक में शङ्खावर्त — सु. शा. ५/२७।", N[5]),
    ("Saddle joint का उदाहरण", "First carpometacarpal joint", ["Elbow joint", "Hip joint", "Median atlanto-axial joint"], "Standard arthrology.", N[5]),
    ("प्रतानवती स्नायु कहाँ होती हैं?", "शाखाओं और सब सन्धियों में", ["आमाशय-पक्वाशय के अन्त में", "पार्श्व, उरस्, पृष्ठ में", "केवल कण्डरा में"], "प्रतानवत्यः शाखासु सर्वसन्धिषु — सु. शा. ५/३१।", N[6]),
    ("सुश्रुत के अनुसार क्षतिग्रस्त होने पर सबसे अधिक हानिकर", "स्नायु", ["अस्थि", "पेशी", "सिरा"], "यथा स्नायुः शरीरिणाम् — सु. शा. ५/३५।", N[6]),
    ("सुश्रुत के अनुसार ग्रीवा से ऊपर पेशियाँ", "३४", ["६६", "४००", "७०"], "ग्रीवां प्रत्यूर्ध्वं चतुस्त्रिंशत् — सु. शा. ५/३७।", N[7]),
    ("स्त्रियों के प्रत्येक स्तन में अतिरिक्त पेशियाँ", "५", ["१०", "२", "३"], "स्तनयोरेकैकस्मिन् पञ्च पञ्च — सु. शा. ५/३९।", N[7]),
    ("शार्ङ्गधर के अनुसार उपधातु", "दन्त और केश", ["नख और रोम", "अस्थि और मज्जा", "कण्डरा और स्नायु"], "स्वेदो दन्तास्तथा केशास्तथैवौजश्च सप्तमम् — शा. सं. पू. ५/१७।", N[8]),
    ("अस्थि-क्षय का लक्षण", "केश, नख, दाँतों का गिरना", ["स्फिक्-ग्रीवा का सूखना", "उदर की तनुता", "शुक्र-क्षय"], "केशलोमनखश्मश्रुद्विजप्रपतनं — च. सू. १७/६७।", N[8]),
    ("Deciduous teeth की संख्या", "20", ["32", "24", "28"], "i2 c1 m2 per quadrant.", N[8]),
]
SETS = [
    ("rs.rachana-sharir.set-1", "रचना शारीर — अभ्यास सेट 1: शरीरोपक्रमणीय, परिभाषा, गर्भ, अस्थि शारीर (Paper I इकाई 1–4; AaptaKosha editorial)", SET1),
    ("rs.rachana-sharir.set-2", "रचना शारीर — अभ्यास सेट 2: सन्धि, स्नायु, पेशी, केश-दन्त-नख शारीर (Paper I इकाई 5–8; AaptaKosha editorial)", SET2),
]


def _set_for(n):
    return SETS[0][0] if n <= 4 else SETS[1][0]


LINKS = {f"y1-rs-{n}": [N[n], _set_for(n)] for n in range(1, 9)}


def main():
    assert sorted(N) == list(range(1, 9)), sorted(N)
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        title = f"Rachana Sharir — {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-RS",
               "title": title, "body_md": md, "related": {"assessment": _set_for(spec["n"])}}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-RS"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        assert len(qs) == 10, cid
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-RS", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-RS"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-RS"], "question_count": len(qs), "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title_hi"] = title

    with open(reg_p, "w", encoding="utf8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    cur_p = os.path.join(DATA, "curriculum", "curriculum.ncism.bams.y1.json")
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
        if s["subject_id"] == "AyUG-RS":
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


main()
