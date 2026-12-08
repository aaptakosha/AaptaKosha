#!/usr/bin/env python3
"""AyUG-KS (Kriya Sharir) Paper II units 17-24 — eight study notes + two MCQ sets of 10.

Units: 17 haemopoietic system, 18 immunity, 19 cardiovascular physiology, 20 muscle physiology,
21 adipose tissue, 22 male & female reproductive physiology, 23 excretion, 24 special senses,
sleep and dreams. Each note = standard modern physiology (Guyton-level values; doubtful or
edition-dependent figures marked "verify") + आयुर्वेदीय correlation (रक्त, व्याधिक्षमत्व-बल-ओज,
हृदय-रस संवहन, मांस, मेद, शुक्र-आर्तव, मूत्र-स्वेद-पुरीष, इन्द्रिय-निद्रा-स्वप्न).

Existing Kriya notes overlap only on the classical side (07 dhatu, 08 ojas, 09 mala, and the concurrent 12 upadhatu, 13 indriya, 16 nidra-swapna), so new notes
note.kriya-sharir.17…24 were written (numbered by the Paper II unit) and the overlapping old note
is linked from the unit as a second item.

Shloka sources — every quoted line is asserted to occur verbatim (spacing aside) in a saved witness
(see ks2_notes_lib.py):
  * चरक सूत्र ८, १७, २१, २४, २८, ३०; विमान ५; चिकित्सा १५ — carakasamhitaonline.com, Sanskrit lines only
  * चरक सूत्र ११ — repo samhita file
  * चरक शारीर २, ७; इन्द्रिय ५ — Sanskrit Wikisource (sources/charaka.sharira…, charaka.indriya…)
  * सुश्रुत सूत्र १४ (new), १५; निदान ३ (new); शारीर २, ३, ५, ९ (new) — Sanskrit Wikisource
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Usage: python3 packages/content/scripts/fixes/2026-12-ks-paper2-units-17-24.py
"""
import json, os, random, sys

sys.path.insert(0, os.path.dirname(__file__))
from ks2_notes_lib import DATA, note  # noqa: E402
import ks2_notes_data_1, ks2_notes_data_2, ks2_notes_data_3, ks2_notes_data_4  # noqa: E402

NOTES = ks2_notes_data_1.NOTES + ks2_notes_data_2.NOTES + ks2_notes_data_3.NOTES + ks2_notes_data_4.NOTES
N = {s["n"]: f"note.kriya-sharir.{s['n']:02d}-{s['slug']}" for s in NOTES}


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


SET1 = [
    ("सुश्रुत के अनुसार 'रञ्जितास्तेजसा त्वापः … रक्तमित्यभिधीयते' — रस किस भाव से रक्त बनता है?", "शरीरस्थ तेज से रञ्जन", ["वायु द्वारा विक्षेप", "कफ द्वारा स्नेहन", "आकाश द्वारा अवकाश"], "रञ्जितास्तेजसा त्वापः शरीरस्थेन देहिनाम् — सु. सू. १४/५।", N[17]),
    ("Erythropoietin is produced mainly by the", "Kidney", ["Liver", "Bone marrow", "Spleen"], "About 90% from renal peritubular cells; hypoxia is the stimulus.", N[17]),
    ("चरक के अनुसार रक्त का प्रमाण", "८ अञ्जलि", ["९ अञ्जलि", "१० अञ्जलि", "४ अञ्जलि"], "अष्टौ शोणितस्य — च. शा. ७/१५।", N[17]),
    ("Prothrombin time mainly tests the", "Extrinsic and common pathways", ["Intrinsic pathway only", "Platelet function", "Fibrinolysis"], "Tissue factor + VII; prolonged by warfarin and vitamin K deficiency.", N[17]),
    ("The first antibody formed in a primary immune response", "IgM", ["IgG", "IgA", "IgE"], "Pentamer; IgG dominates the secondary response.", N[18]),
    ("चरक के अनुसार ऋतु-विभाग और आयु से उत्पन्न बल", "कालज", ["सहज", "युक्तिकृत", "आहारज"], "कालकृतमृतुविभागजं वयःकृतं च — च. सू. ११/३६।", N[18]),
    ("चरक के अनुसार 'अव्याधिसह' शरीर नहीं है", "सममांसप्रमाण, समसंहनन शरीर", ["अतिस्थूल शरीर", "अतिकृश शरीर", "अल्पसत्त्व शरीर"], "अतिस्थूल, अतिकृश, अल्पसत्त्व आदि अव्याधिसह; विपरीत व्याधिसह — च. सू. २८/७।", N[18]),
    ("The first heart sound is due to closure of the", "Mitral and tricuspid valves", ["Aortic and pulmonary valves", "Foramen ovale", "Ductus arteriosus"], "S1 marks the start of ventricular systole.", N[19]),
    ("सुश्रुत के अनुसार रस हृदय से कितनी धमनियों में प्रवेश करता है?", "२४ (१० ऊर्ध्वग, १० अधोग, ४ तिर्यग्)", ["१० महामूल", "७००", "२००"], "हृदयाच्चतुर्विंशतिधमनीरनुप्रविश्य — सु. सू. १४/३।", N[19]),
    ("The A band of a sarcomere represents the length of", "Thick (myosin) filaments", ["Thin (actin) filaments only", "The Z line", "T-tubules"], "A band stays constant during contraction.", N[20]),
]
SET2 = [
    ("Leptin acts mainly on the", "Hypothalamus (arcuate nucleus)", ["Pancreatic β-cells", "Adrenal medulla", "Thyroid"], "Signals satiety; obese people usually have leptin resistance.", N[21]),
    ("चरक के अनुसार अतिस्थूल में केवल कौन-सा धातु बढ़ता है?", "मेद", ["अस्थि", "मज्जा", "शुक्र"], "मेद एवोपचीयते न तथेतरे धातवः — च. सू. २१/४।", N[21]),
    ("स्थौल्य के हेतुओं में चरक ने 'बीजस्वभाव' कहा है — इसकी आधुनिक तुलना", "Genetic predisposition", ["Hypothyroidism", "Excess exercise", "Vitamin deficiency"], "बीजस्वभावाच्चोपजायते — च. सू. २१/४।", N[21]),
    ("Leydig cells secrete testosterone under the control of", "LH", ["FSH", "Prolactin", "Inhibin"], "FSH acts on Sertoli cells.", N[22]),
    ("सुश्रुत के अनुसार आर्तव का स्वभाव", "आग्नेय", ["सौम्य", "वायव्य", "पार्थिव"], "आर्तवं शोणितं त्वाग्नेयम् — सु. सू. १४/७।", N[22]),
    ("सुश्रुत के अनुसार शुद्ध आर्तव की पहचान", "शशासृक् या लाक्षारस के समान, वस्त्र को न रंगे", ["स्फटिक के समान स्वच्छ", "पीला और दुर्गन्धयुक्त", "गाढ़ा और ग्रन्थियुक्त"], "शशासृक्प्रतिमं … यद्वासो न विरञ्जयेत् — सु. शा. २/१७।", N[22]),
    ("Most of the filtered sodium and water is reabsorbed in the", "Proximal convoluted tubule", ["Collecting duct", "Distal convoluted tubule", "Thin descending limb only"], "About 65% in the PCT.", N[23]),
    ("चरक के अनुसार मूत्रवह स्रोतस् का मूल", "बस्ति और वङ्क्षण", ["बस्ति और मेढ्र", "पक्वाशय और स्थूलगुद", "मेद और लोमकूप"], "मूत्रवहानां स्रोतसां बस्तिर्मूलं वङ्क्षणौ च — च. वि. ५/८।", N[23]),
    ("Vivid, story-like dreams occur mostly in", "REM sleep", ["N3 slow-wave sleep", "N1 sleep", "Relaxed wakefulness with alpha waves"], "REM — muscle atonia, rapid eye movements.", N[24]),
    ("चरक के अनुसार 'भूतधात्री' निद्रा", "रात्रिस्वभावप्रभवा", ["तमोभवा", "श्लेष्मसमुद्भवा", "व्याध्यनुवर्तिनी"], "रात्रिस्वभावप्रभवा मता या तां भूतधात्रीं प्रवदन्ति — च. सू. २१/५९।", N[24]),
]
SETS = [
    ("ks.kriya-sharir.p2-units-17-20", "क्रिया शारीर — अभ्यास सेट: रक्तवह तन्त्र, व्याधिक्षमत्व, हृदय-रस संवहन, मांस (Paper II इकाई 17–20; AaptaKosha editorial)", SET1),
    ("ks.kriya-sharir.p2-units-21-24", "क्रिया शारीर — अभ्यास सेट: मेद, शुक्र-आर्तव, मूत्र-स्वेद, इन्द्रिय-निद्रा-स्वप्न (Paper II इकाई 21–24; AaptaKosha editorial)", SET2),
]


def _set_for(n):
    return SETS[0][0] if n <= 20 else SETS[1][0]


# Existing classical notes that overlap a unit are linked as a second item.
OLD = {17: ["note.kriya-sharir.07-dhatu"], 18: ["note.kriya-sharir.08-ojas"], 20: ["note.kriya-sharir.07-dhatu"],
       21: ["note.kriya-sharir.07-dhatu"], 22: ["note.kriya-sharir.07-dhatu", "note.kriya-sharir.12-upadhatu-stanya-artava-tvak"],
       23: ["note.kriya-sharir.09-mala"], 24: ["note.kriya-sharir.13-indriya-vigyan", "note.kriya-sharir.16-nidra-swapna"]}
LINKS = {f"y1-ks2-{n}": [N[n], _set_for(n)] + OLD.get(n, []) for n in range(17, 25)}


def main():
    assert sorted(N) == list(range(17, 25)), sorted(N)
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        title = f"Kriya Sharir — {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": "AyUG-KS",
               "title": title, "body_md": md, "related": {"assessment": _set_for(spec["n"])}}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": ["AyUG-KS"], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        assert len(qs) == 10, cid
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": "AyUG-KS", "mode": "chapter_revision", "status": "published",
               "curriculum_refs": ["AyUG-KS"], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": ["AyUG-KS"], "question_count": len(qs), "order": order}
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
        if s["subject_id"] == "AyUG-KS":
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for cid, _, qs in SETS:
        print(cid, "answers", [q["correct_option_ids"][0] for q in balanced(qs, cid)])
    print(len(NOTES), "notes,", len(SETS), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


main()
