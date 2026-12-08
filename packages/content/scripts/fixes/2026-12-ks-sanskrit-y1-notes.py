#!/usr/bin/env python3
"""Year 1 study notes: Kriya Sharir (AyUG-KS) units 2, 9, 11, 13–16 and Sanskrit evam Ayurved Itihas
(AyUG-SN-AI) Paper I unit 11 (विशेषण-विशेष्यम्) and Paper II Part B (Ayurved Itihas), plus one MCQ set
of 10 for the Kriya Sharir notes.

Follows docs/CONTENT_RULES.md (English explanations, Devanagari terms with bracketed meaning, Hindi
अनुवाद for every shloka, 🩺 modern-correlation box kept separate). Every quoted Sanskrit line is
asserted against a saved witness in ks_sn_notes_lib.py before anything is written.
AaptaKosha editorial, AI-drafted (Dec 2026), expert review pending.

Idempotent: re-running rewrites the notes/set and re-adds registry entries and curriculum links
without duplicating them (safe to re-run after a rebase conflict on shared files).

Usage: python3 packages/content/scripts/fixes/2026-12-ks-sanskrit-y1-notes.py
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from ks_sn_notes_lib import DATA, render, balanced  # noqa: E402
from ks_notes_data import KS  # noqa: E402
from sn_notes_data import SN  # noqa: E402

KS_HEADER = """**NCISM subject:** AyUG-KS — Kriya Sharira · First Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from saved sources (repo samhita data, carakasamhitaonline.com, Sanskrit Wikisource) with the reference given in each box; the Hindi अनुवाद and everything else is AaptaKosha's own writing. For academic study only."""

SN_HEADER = """**NCISM subject:** AyUG-SN-AI — Sanskrit evam Ayurved Itihas · First Professional BAMS
**Syllabus unit:** {unit}

> AaptaKosha editorial · AI-drafted (Dec 2026) · expert review pending. Shlokas are quoted verbatim from saved sources (repo samhita data, carakasamhitaonline.com, Sanskrit Wikisource) with the reference given in each box; the Hindi अनुवाद and everything else is AaptaKosha's own writing. Historical dates are approximate where scholars disagree. For academic study only."""

SET_ID = "ks.mool-siddhanta-indriya-manas.set-1"
SET_TITLE = "क्रिया शारीर अभ्यास सेट: मूल सिद्धान्त, आश्रय-आश्रयी, उपधातु, इन्द्रिय, मन, आत्मा, निद्रा (AaptaKosha editorial)"


def ks_id(s):
    return f"note.kriya-sharir.{s['n']}-{s['slug']}"


K = {s["n"]: ks_id(s) for s in KS}
SET_QS = [
    ("सामान्य किसका कारण है?", "वृद्धि", ["ह्रास", "पृथक्त्व", "विभाग"], "सामान्यं वृद्धिकारणम् — च. सू. १/४४।", K[10]),
    ("लोक-पुरुष साम्य में लोक की 'आपः' पुरुष में क्या है?", "क्लेद", ["मूर्ति", "अभिसन्ताप", "प्राण"], "आपः क्लेदः — च. शा. ५/५।", K[10]),
    ("आश्रय-आश्रयी भाव में कफ के आश्रय", "रस, मांस, मेद, मज्जा, शुक्र, मूत्र, पुरीष", ["अस्थि", "स्वेद और रक्त", "केवल रस"], "श्लेष्मा शेषेषु — अ. हृ. सू. ११/२६।", K[11]),
    ("चरक के अनुसार त्वक् किस धातु का उपधातु है?", "मांस", ["रस", "रक्त", "मेद"], "मांस → वसा, षट् त्वचा (च. चि. १५, textbook)।", K[12]),
    ("सुश्रुत के अनुसार सातवीं त्वचा", "मांसधरा", ["रोहिणी", "वेदिनी", "अवभासिनी"], "सु. शा. ४/४।", K[12]),
    ("घ्राणेन्द्रिय में विशेष रूप से कौन-सा महाभूत?", "पृथ्वी", ["जल", "तेज", "वायु"], "घ्राणे क्षितिः — च. सू. ८/१४।", K[13]),
    ("एक समय में सब इन्द्रियाँ प्रवृत्त नहीं होतीं, क्योंकि मन", "एक है", ["विभु है", "जड़ है", "अनेक है"], "नह्येकं ह्येककालमनेकेषु प्रवर्तते — च. सू. ८/५।", K[14]),
    ("आत्मा को ज्ञान किसके योग से होता है?", "करणों (मन, इन्द्रिय) के", ["केवल शरीर के", "दोषों के", "काल के"], "आत्मा ज्ञः करणैर्योगाज् ज्ञानं — च. शा. १/५४।", K[15]),
    ("सुश्रुत के अनुसार निद्रा का हेतु", "तम", ["सत्त्व", "रज", "वायु"], "निद्रा हेतुस्तमः सत्त्वं बोधने — सु. शा. ४/३५।", K[16]),
    ("चरक के अनुसार स्वप्न के प्रकार", "सात", ["पाँच", "तीन", "नौ"], "स्वप्नं सप्तविधं विदुः — च. इ. ५/४३।", K[16]),
]

LINKS = {s["unit"]: [ks_id(s)] for s in KS}
LINKS["y1-ks-2"].append("note.kriya-sharir.01-sharir")      # Chapter 1 covers पञ्चमहाभूत-त्रिदोष-त्रिगुण links
LINKS["y1-ks2-11"].append("note.kriya-sharir.07-dhatu")     # Chapter 7 tabulates उपधातु of each धातु
LINKS["y1-ks-2"].append(SET_ID)
LINKS.update({s["unit"]: [s["cid"]] for s in SN})


def main():
    reg_p = os.path.join(DATA, "registry.json")
    reg = json.load(open(reg_p, encoding="utf8"))
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    order = max(e.get("order", 0) for e in entries)

    def upsert(cid, kind, path, subj, **extra):
        nonlocal order
        if cid not in by_id:
            order += 1
            e = {"content_id": cid, "kind": kind, "path": path, **extra, "subject_ids": [subj], "order": order}
            entries.append(e)
            by_id[cid] = e
        else:
            by_id[cid].update(extra)

    docs = [(ks_id(s), s, "AyUG-KS", KS_HEADER) for s in KS] + [(s["cid"], s, "AyUG-SN-AI", SN_HEADER) for s in SN]
    for cid, s, subj, header in docs:
        md = render(s, header.format(unit=s["unit_label"]))
        doc = {"schema_version": 1, "content_id": cid, "kind": "study_note", "subject_id": subj, "title": s["title"], "body_md": md}
        if subj == "AyUG-KS":
            doc["related"] = {"assessment": SET_ID}
        path = f"notes/{cid}.json"
        with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        upsert(cid, "study_note", path, subj, title=s["title"])

    doc = {"schema_version": 1, "content_id": SET_ID, "kind": "assessment", "title_hi": SET_TITLE,
           "subject_id": "AyUG-KS", "mode": "chapter_revision", "status": "published",
           "curriculum_refs": ["AyUG-KS"], "questions": balanced(SET_QS, SET_ID)}
    path = f"assessments/{SET_ID}.json"
    with open(os.path.join(DATA, path), "w", encoding="utf8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")
    upsert(SET_ID, "assessment", path, "AyUG-KS", title_hi=SET_TITLE, question_count=len(SET_QS))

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
        if s["subject_id"] in ("AyUG-KS", "AyUG-SN-AI"):
            walk(s["nodes"])
    assert seen == set(LINKS), set(LINKS) - seen
    with open(cur_p, "w", encoding="utf8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(docs), "notes, 1 set,", sum(len(s["q"]) for _, s, _, _ in docs), "note MCQs; linked", sorted(LINKS))


main()
