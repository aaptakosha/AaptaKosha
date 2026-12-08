#!/usr/bin/env python3
"""AyUG-RS (Rachana Sharira) Paper II study notes, one per y1 unit (y1-rs2-1 … y1-rs2-9):
प्रमाण, कोष्ठ-आशय, सिरा, धमनी, स्रोतस्, कला, इन्द्रिय, त्वचा, मर्म — note.rs.10 … note.rs.18,
+ 2 MCQ sets of 10 (rs.rachana-sharir.set-3: units 1–5, set-4: units 6–9).

Follows docs/CONTENT_RULES.md (English explanations, Devanagari Sanskrit terms glossed on first
use, Hindi अनुवाद under every shloka, 🩺 modern boxes kept apart from the classical text).
Shloka witnesses and the verbatim check: see rs2_notes_lib.py. Notes data: rs2_notes_data_1.py
(units 1–5) and rs2_notes_data_2.py (units 6–9, incl. the full 107-मर्म table).
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Idempotent: re-running rewrites the notes/sets and re-adds registry entries and curriculum
links only when missing (safe to re-run after a rebase).
Usage: python3 packages/content/scripts/fixes/2026-12-rs-paper2-notes.py
"""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DATA = os.path.join(HERE, "..", "..", "data")

from rs2_notes_lib import box  # noqa: E402
from rs2_notes_data_1 import NOTES as N1  # noqa: E402
from rs2_notes_data_2 import NOTES as N2  # noqa: E402

NOTES = N1 + N2
SUBJECT = "AyUG-RS"

HEADER = """**NCISM subject:** AyUG-RS — Rachana Sharira (रचना शारीर) · First Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from the saved witnesses (सुश्रुत शारीरस्थान and सूत्रस्थान ३५ and अष्टाङ्गहृदय शारीरस्थान as printed on Sanskrit Wikisource; चरक as on Sanskrit Wikisource / carakasamhitaonline.com); verse numbers are those pages' own and may differ by a verse from your printed edition. The Hindi अनुवाद, tables and everything else are AaptaKosha's own writing; modern anatomy is standard textbook material. For academic study only."""


def mcqs(items, seed=0):
    out = []
    for i, (q, opts, ans, why) in enumerate(items, 1):
        k = (i + seed) % 4  # rotate so the answer letter varies
        opts = opts[k:] + opts[:k]
        ans = (ans - k) % 4
        out.append(f"{i}. {q}")
        out.append("   " + " · ".join(f"({c}) {o}" for c, o in zip("abcd", opts)))
        out.append(f"   **Answer:** ({'abcd'[ans]}) {opts[ans]} — {why}")
    return "\n".join(out)


def cid_of(s):
    return f"note.rs.{s['n']}-{s['slug']}"


def note(s):
    md = [f"# Rachana Sharira, Paper II Unit {s['unit_no']}: {s['title']}", "", HEADER.format(unit=s["unit"]), "",
          "## 1. At a glance", "", s["glance"].strip(), "",
          "## 2. Learning objectives (NCISM)", "", "\n".join(f"{i}. {o}" for i, o in enumerate(s["objectives"], 1)), "",
          "## 3. Sanskrit terms", "", "| Term | Meaning | Where it is used |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in s["terms"]]
    md += ["", "## 4. Core content", "", s["core"].strip(), "",
           "## 5. Infographic", "", s["infographic"].strip(), "",
           "## 6. Modern correlation", "", box("clin", s["clinical"]), "",
           "## 7. Exam section", "", box("exam", s["exam"]["weight"]), "",
           "**Long answer**", "", "\n".join(f"- {x}" for x in s["exam"]["long"]), "",
           "**Short notes**", "", "\n".join(f"- {x}" for x in s["exam"]["short"]), "",
           "**Viva**", "", "\n".join(f"- {x}" for x in s["exam"]["viva"]), "",
           "**MCQs (with answers)**", "", mcqs(s["q"], s["n"]), "",
           "## 8. Common mistakes", ""]
    md += ["\n\n".join(box("mis", m) for m in s["mistakes"]), ""]
    return cid_of(s), "\n".join(md)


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


ID = {s["unit_no"]: cid_of(s) for s in NOTES}
SET_3 = [
    ("सुश्रुत के अनुसार पुरुष की कुल लम्बाई (स्व-अङ्गुल)", "१२०", ["८४", "१०८", "९६"], "सविंशमङ्गुलशतं पुरुषायाम — सु. सू. ३५/१२।", ID[1]),
    ("चरक के अनुसार शरीर में रस धातु का अञ्जलि प्रमाण", "९ अञ्जलि", ["१० अञ्जलि", "८ अञ्जलि", "७ अञ्जलि"], "नवाञ्जलयः पूर्वस्याहारपरिणामधातोः — च. शा. ७/१५।", ID[1]),
    ("सुश्रुत के आशयों में केवल स्त्रियों में होने वाला आठवाँ आशय", "गर्भाशय", ["पक्वाशय", "मूत्राशय", "रक्ताशय"], "स्त्रीणां गर्भाशयोऽष्टम — सु. शा. ५/८।", ID[2]),
    ("चरक के पन्द्रह कोष्ठाङ्ग में 'वपावहन' का सामान्य आधुनिक सहसम्बन्ध", "Greater omentum (वसा-आधार)", ["Pancreas", "Spleen", "Gall bladder"], "च. शा. ७/१०; चक्रपाणि — वपावहनं मेदःस्थानम्।", ID[2]),
    ("सुश्रुत के अनुसार सिराओं का मूल", "नाभि", ["हृदय", "यकृत्-प्लीहा", "मस्तिष्क"], "नाभ्यां सर्वा निबद्धास्ताः — सु. शा. ७/४।", ID[3]),
    ("सुश्रुत के अनुसार अवेध्य सिराओं की कुल संख्या", "९८", ["७००", "४०", "१७५"], "१६ (शाखा) + ३२ (कोष्ठ) + ५० (ऊर्ध्वजत्रु) — सु. शा. ७/२१।", ID[3]),
    ("सुश्रुत के अनुसार नाभि से निकलने वाली धमनियों की संख्या", "२४", ["१०", "२००", "७००"], "चतुर्विंशतिर्धमन्यो नाभिप्रभवा — सु. शा. ९/३।", ID[4]),
    ("असंख्य शाखाओं में बँटकर रोमकूपों में खुलने वाली धमनियाँ", "तिर्यग्गामी", ["ऊर्ध्वगामी", "अधोगामी", "मूल धमनी"], "तासां मुखानि रोमकूपप्रतिबद्धानि — सु. शा. ९/९।", ID[4]),
    ("चरक के अनुसार मेदोवह स्रोतस् का मूल", "वृक्क और वपावहन", ["कटी और वृक्क", "मेद और जघन", "स्नायु और त्वक्"], "मेदोवहानां स्रोतसां वृक्कौ मूलं वपावहनं च — च. वि. ५/८।", ID[5]),
    ("'मूलात् खादन्तरं देहे प्रसृतं त्वभिवाहि यत्' — किसकी परिभाषा?", "स्रोतस्", ["सिरा", "धमनी", "कला"], "स्रोतस्तदिति विज्ञेयं सिराधमनिवर्जितम् — सु. शा. ९/१३।", ID[5]),
]
SET_4 = [
    ("कला को 'धात्वाशयान्तरमर्यादा' किसने कहा?", "सुश्रुत", ["चरक", "भावप्रकाश", "शार्ङ्गधर"], "कलाः खल्वपि सप्त भवन्ति धात्वाशयान्तरमर्यादाः — सु. शा. ४/५।", ID[6]),
    ("अष्टाङ्गहृदय के अनुसार ग्रहणी किस कला का नाम है?", "पित्तधरा", ["पुरीषधरा", "श्लेष्मधरा", "मेदोधरा"], "सैव धन्वन्तरि-मते कला पित्त-धराह्वया — अ. हृ. शा. ३/५०।", ID[6]),
    ("चरक के अनुसार श्रोत्रेन्द्रिय का इन्द्रियद्रव्य", "आकाश (ख)", ["वायु", "तेज", "पृथ्वी"], "खं श्रोत्रे — च. सू. ८/१४।", ID[7]),
    ("चरक के अनुसार कर्मेन्द्रियों में दो बार गिना जाने वाला अङ्ग (ज्ञान और कर्म दोनों)", "जिह्वा", ["त्वक्", "हस्त", "नासिका"], "जिह्वा रसनेन्द्रिय का अधिष्ठान भी है और पाँचवीं कर्मेन्द्रिय भी — च. शा. ७/७।", ID[7]),
    ("सुश्रुत के अनुसार त्वचा का वह स्तर जो पाँच प्रकार की छाया प्रकट करता है", "अवभासिनी", ["लोहिता", "रोहिणी", "वेदिनी"], "प्रथमाऽवभासिनी … पञ्चविधां च छायां प्रकाशयति — सु. शा. ४/४।", ID[8]),
    ("चरक के अनुसार त्वचा के स्तरों की संख्या", "६", ["७", "५", "८"], "शरीरे षट् त्वचः — च. शा. ७/४।", ID[8]),
    ("सुश्रुत के अनुसार सद्यःप्राणहर मर्मों की संख्या", "१९", ["३३", "४४", "८"], "सद्यःप्राणहराण्येकोनविंशतिः — सु. शा. ६/८।", ID[9]),
    ("विशल्यघ्न मर्म", "उत्क्षेप और स्थपनी", ["शङ्ख और अधिपति", "गुल्फ और मणिबन्ध", "कूर्च और कूर्चशिर"], "उत्क्षेपौ स्थपनी चैव विशल्यघ्नानि — सु. शा. ६/११।", ID[9]),
    ("रचना के अनुसार 'मांस मर्म' कितने हैं (सुश्रुत)?", "११", ["४१", "२७", "२०"], "तत्रैकादश मांसमर्माणि — सु. शा. ६/४।", ID[9]),
    ("अष्टाङ्गहृदय में सुश्रुत से अधिक जोड़ा गया मर्म-प्रकार", "धमनी मर्म", ["कण्डरा मर्म", "पेशी मर्म", "कला मर्म"], "मर्माणि धमनी-स्थानि … नव — अ. हृ. शा. ४/४२।", ID[9]),
]
SETS = [
    ("rs.rachana-sharir.set-3", "रचना शारीर (Paper II) अभ्यास सेट-३: प्रमाण, कोष्ठ-आशय, सिरा, धमनी, स्रोतस् (AaptaKosha editorial)", SET_3),
    ("rs.rachana-sharir.set-4", "रचना शारीर (Paper II) अभ्यास सेट-४: कला, इन्द्रिय, त्वचा, मर्म (AaptaKosha editorial)", SET_4),
]
SET_OF = {u: (SETS[0][0] if u <= 5 else SETS[1][0]) for u in ID}

LINKS = {f"y1-rs2-{u}": [cid, SET_OF[u]] for u, cid in ID.items()}


def main():
    assert sorted(ID) == list(range(1, 10)), sorted(ID)
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    for spec in NOTES:
        cid, md = note(spec)
        title = f"Rachana Sharira — Paper II Unit {spec['unit_no']}: {spec['title']}"
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": SUBJECT,
               "title": title, "body_md": md, "related": {"assessment": SET_OF[spec["unit_no"]]}}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "study_note", "path": path, "title": title,
                 "subject_ids": [SUBJECT], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid]["title"] = title

    for cid, title, qs in SETS:
        assert len(qs) == 10
        doc = {"schema_version": 1, "content_id": cid, "kind": "assessment", "title_hi": title,
               "subject_id": SUBJECT, "mode": "chapter_revision", "status": "published",
               "curriculum_refs": [SUBJECT], "questions": balanced(qs, cid)}
        path = f"assessments/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": "assessment", "path": path, "title_hi": title,
                 "subject_ids": [SUBJECT], "question_count": len(qs), "order": order}
            entries.append(e)
            by_id[cid] = e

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
        if s["subject_id"] == SUBJECT:
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(NOTES), "notes,", len(SETS), "sets,", sum(len(s["q"]) for s in NOTES), "note MCQs")


if __name__ == "__main__":
    main()
