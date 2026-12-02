#!/usr/bin/env python3
"""One-off migration from the legacy AaptaKosha repo's content/ folder into the
normalized v1 schema used by packages/content.

Usage:
    python3 packages/content/scripts/migrate_legacy.py /path/to/old-repo [--db /tmp/old.db]

It is kept in the repository for auditability: every normalized file can be
regenerated from the legacy sources. Nothing here edits Sanskrit or Hindi
wording. The only textual repair is turning a literal two-character "\\n"
escape (found in some legacy Ashtanga Hridaya passages) into a real newline.

Legacy fields that have no place in the reader schema (quality gates, source
reconciliation notes, alternate transcriptions, ...) are copied verbatim into
data/provenance/<content_id>.json so nothing is lost.

At the end, a preservation check confirms that every Devanagari string in the
legacy content appears verbatim somewhere in the new data.
"""
from __future__ import annotations

import glob
import json
import os
import re
import sqlite3
import sys
from typing import Any

SCHEMA_VERSION = 1
HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.path.join(PKG, "data")

DEVANAGARI = re.compile(r"[\u0900-\u097F]")

registry: list[dict[str, Any]] = []
written_strings: list[str] = []
warnings: list[str] = []


def fix_escapes(s: str) -> str:
    return s.replace("\\n", "\n")


def clean(s: Any) -> str | None:
    if s is None:
        return None
    if not isinstance(s, str):
        s = str(s)
    s = fix_escapes(s)
    return s if s.strip() else None


def write(rel: str, obj: dict[str, Any]) -> None:
    path = os.path.join(DATA, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")
    written_strings.append(json.dumps(obj, ensure_ascii=False))


def provenance(content_id: str, legacy_path: str, extra: dict[str, Any]) -> str | None:
    if not extra:
        return None
    rel = f"provenance/{content_id}.json"
    write(rel, {"content_id": content_id, "legacy_path": legacy_path, "legacy_fields": extra})
    return rel


def register(entry: dict[str, Any]) -> None:
    registry.append({k: v for k, v in entry.items() if v is not None})


# ---------------------------------------------------------------- helpers

def parse_range(r: Any) -> tuple[float, float] | None:
    if r is None:
        return None
    if isinstance(r, (int, float)):
        return (float(r), float(r))
    m = re.match(r"^\s*(\d+)(?:\s*[-–]\s*(\d+))?", str(r))
    if not m:
        return None
    a = float(m.group(1))
    b = float(m.group(2)) if m.group(2) else a
    return (a, b)


def num_of(label: Any) -> float | None:
    m = re.match(r"^\s*(?:\d+\.)?(\d+)", str(label))
    if not m:
        return None
    return float(m.group(1))


def verses_in_range(verses: list[dict[str, Any]], r: Any) -> list[str]:
    pr = parse_range(r)
    if not pr:
        return []
    out = []
    for v in verses:
        n = v.get("_num")
        if n is not None and pr[0] <= n <= pr[1]:
            out.append(v["verse_id"])
    return out


TIKA_FIELDS = [
    ("tika_hi", "tika", "टीका"),
    ("tika_sarvangasundari_hi", "sarvangasundari", "सर्वाङ्गसुन्दरी"),
    ("tika_sarvangasundara_hi", "sarvangasundari", "सर्वाङ्गसुन्दरी"),
    ("tika_ayurvedarasayana_hi", "ayurvedarasayana", "आयुर्वेदरसायन"),
    ("madhukosha_tika_hi", "madhukosha", "मधुकोश"),
    ("atankadarpana_tika_hi", "atankadarpana", "आतङ्कदर्पण"),
]


def tika_entries(p: dict[str, Any]) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    for field, cid, label in TIKA_FIELDS:
        t = clean(p.get(field))
        if not t:
            continue
        if any(e["text_hi"] == t for e in out):
            continue
        if cid in seen_ids:
            # Legacy data sometimes carries two different Sarvangasundari layers
            # (a short summary and a fuller rendering). Keep both, labelled.
            cid, label = cid + "-summary", label + " (सार)"
        seen_ids.add(cid)
        out.append({"commentary_id": cid, "label_hi": label, "text_hi": t})
    return out


VERSE_KIND = {
    "verse": "verse",
    "verse_half": "half_verse",
    "prose": "prose",
    "gadyasutra": "prose",
    "colophon": "colophon",
}

CONSUMED_PASSAGE_KEYS = {
    "verse_id", "passage_id", "id", "verse_no", "passage_no", "type", "section",
    "sanskrit_original", "translation_hi", "hindi_translation", "explanation_hi",
    "hindi_explanation", "recitation_status", "source_locator", "note_hi",
    "commentary_group_ids", "tika_sarvangasundara_block_id",
    "tika_ayurvedarasayana_block_id", "verification_status", "after_verse",
} | {f for f, _, _ in TIKA_FIELDS}


def norm_passage(content_id: str, p: dict[str, Any], kind_hint: str | None = None) -> dict[str, Any]:
    legacy_id = p.get("verse_id") or p.get("passage_id") or p.get("id")
    label_raw = p.get("verse_no", p.get("passage_no"))
    label = str(label_raw) if label_raw is not None else None
    if legacy_id and str(legacy_id).startswith(content_id + "."):
        verse_id = str(legacy_id)
    else:
        suffix = label or (str(legacy_id) if legacy_id else "x")
        verse_id = f"{content_id}.{re.sub(r'[^a-z0-9-]+', '-', suffix.lower()).strip('-')}"
    v: dict[str, Any] = {
        "verse_id": verse_id,
        "legacy_id": str(legacy_id) if legacy_id and str(legacy_id) != verse_id else None,
        "label": label or (str(legacy_id).split("-")[-1] if legacy_id else ""),
        "kind": kind_hint or VERSE_KIND.get(p.get("type") or "verse", "verse"),
        "section_hi": clean(p.get("section")),
        "sanskrit": clean(p.get("sanskrit_original")),
        "anuvad_hi": clean(p.get("translation_hi") or p.get("hindi_translation")),
        "vyakhya_hi": clean(p.get("explanation_hi") or p.get("hindi_explanation") or p.get("note_hi")),
        "tika": tika_entries(p) or None,
        "tika_block_ids": sorted({b for b in [p.get("tika_sarvangasundara_block_id"), p.get("tika_ayurvedarasayana_block_id")] if b}) or None,
        "recitation": "ncism_explicit" if p.get("recitation_status") == "ncism_explicit" else None,
        "source_locator": clean(p.get("source_locator")),
        "_num": num_of(label) if label is not None else None,
    }
    if p.get("verification_status"):
        v["verification_status"] = p["verification_status"]
    extra = {k: val for k, val in p.items() if k not in CONSUMED_PASSAGE_KEYS}
    if extra:
        v["_extra"] = extra
    return v


def finalize_verses(verses: list[dict[str, Any]], prov_extra: dict[str, Any]) -> list[dict[str, Any]]:
    ids: set[str] = set()
    out = []
    per_verse_extra = {}
    for v in verses:
        base = v["verse_id"]
        i = 2
        while v["verse_id"] in ids:
            v["verse_id"] = f"{base}-{i}"
            i += 1
        ids.add(v["verse_id"])
        if v.get("sanskrit") and re.search(r"TransLiteral|Search|Dictionary", v["sanskrit"]):
            v.setdefault("quality_flags", []).append("scrape_artifact_suspected")
            warnings.append(f"{v['verse_id']}: Sanskrit field contains suspected web-scrape text (kept as-is, flagged)")
        if "_extra" in v:
            per_verse_extra[v["verse_id"]] = v.pop("_extra")
        out.append({k: val for k, val in v.items() if val is not None})
    if per_verse_extra:
        prov_extra["per_verse_fields"] = per_verse_extra
    return out


def strip_num(verses: list[dict[str, Any]]) -> None:
    for v in verses:
        v.pop("_num", None)


def norm_sources(d: dict[str, Any]) -> list[dict[str, str]]:
    out = []
    for key in ("source_metadata", "sources", "source_basis"):
        val = d.get(key)
        if isinstance(val, dict):
            val = [val]
        if not isinstance(val, list):
            continue
        for s in val:
            if not isinstance(s, dict):
                continue
            name = s.get("name") or s.get("source") or s.get("authority")
            url = s.get("url") or s.get("locator") or s.get("source_url")
            if url and not str(url).startswith("http"):
                url = None
            if not name:
                continue
            out.append({k: v for k, v in {"name": name, "url": url, "role": s.get("role")}.items() if v})
    return out


TEXTS = {
    "charaka": ("charaka", "चरकसंहिता", "Charaka Samhita"),
    "sushruta": ("sushruta", "सुश्रुतसंहिता", "Sushruta Samhita"),
    "ashtanga_hridaya": ("ashtanga-hridaya", "अष्टाङ्गहृदय", "Ashtanga Hridaya"),
    "madhava-nidana": ("madhava-nidana", "माधवनिदान", "Madhava Nidana"),
    "sarangadhara": ("sarangadhara", "शार्ङ्गधरसंहिता", "Sharangadhara Samhita"),
}
SECTIONS = {
    "sutrasthana": ("sutrasthana", "सूत्रस्थान"),
    "nidana-sthana": ("nidanasthana", "निदानस्थान"),
    "purva": ("purva", "पूर्वखण्ड"),
    "madhyama": ("madhyama", "मध्यखण्ड"),
    "uttara": ("uttara", "उत्तरखण्ड"),
}


# ------------------------------------------------------ samhita (Brihat Trayi etc.)

CH_CONSUMED = {
    "chapter_id", "content_id", "title", "title_hi", "title_en", "sanskrit_title", "sthana",
    "section", "adhyaya_no", "chapter_no", "chapter_number", "verses", "passages",
    "prose_passages", "editorial_passages", "learning_units", "source_metadata", "sources",
    "curriculum_refs", "editorial_note", "sequence_note", "tika_blocks", "tika", "study_aids",
    "recitation_verses", "notes",
}


def migrate_classic(old: str, path: str, order: int) -> None:
    d = json.load(open(path, encoding="utf-8"))
    rel = os.path.relpath(path, old)
    parts = rel.split(os.sep)  # content/samhita/<text>/<section>/adhyaya-NN.json
    text_key, section_key = parts[2], parts[3]
    text_id, text_hi, text_en = TEXTS[text_key]
    section_id, section_hi = SECTIONS[section_key]
    chapter_no = int(d.get("adhyaya_no") or d.get("chapter_no") or d.get("chapter_number") or re.search(r"(\d+)", parts[-1]).group(1))
    content_id = d.get("content_id") or d.get("chapter_id")
    if text_key == "ashtanga_hridaya":
        content_id = f"ashtanga.hridaya.sutra.{chapter_no:02d}"
    prov: dict[str, Any] = {k: v for k, v in d.items() if k not in CH_CONSUMED}

    verses: list[dict[str, Any]] = []
    if isinstance(d.get("verses"), list):
        verses = [norm_passage(content_id, p) for p in d["verses"]]
        recit = set(d.get("recitation_verses") or [])
        for v in verses:
            if v.get("_num") in recit:
                v["recitation"] = "ncism_explicit"
    if isinstance(d.get("passages"), list):
        verses += [norm_passage(content_id, p) for p in d["passages"]]
    if isinstance(d.get("prose_passages"), list):
        prose = [norm_passage(content_id, p, "prose") for p in d["prose_passages"]]
        verses = sorted(prose + verses, key=lambda v: (v["_num"] if v["_num"] is not None else -1))
    if isinstance(d.get("editorial_passages"), list):
        for p in d["editorial_passages"]:
            ev = norm_passage(content_id, {**p, "passage_no": p["passage_id"].split(".", 3)[-1]}, "editorial")
            ev["label"] = f"{p.get('after_verse')}+ (संपादकीय)"
            idx = max((i for i, v in enumerate(verses) if v.get("_num") == p.get("after_verse")), default=len(verses) - 1)
            verses.insert(idx + 1, ev)
            ev["_num"] = None

    # Sushruta: commentary status notes per passage
    if isinstance(d.get("tika"), list):
        prov["tika_status"] = d["tika"]

    # tika blocks
    blocks = []
    for b in d.get("tika_blocks") or []:
        entries = tika_entries(b)
        if clean(b.get("translation_hi")):
            entries.insert(0, {"commentary_id": "tika-saar", "label_hi": "टीका-सार", "text_hi": clean(b["translation_hi"])})
        rng = b.get("range") or b.get("verse_range")
        refs = [v["verse_id"] for v in verses if b["id"] in (v.get("tika_block_ids") or [])]
        blocks.append({k: v for k, v in {
            "block_id": b["id"], "range": rng, "title_hi": clean(b.get("title_hi")),
            "entries": entries, "verse_ids": refs or verses_in_range(verses, rng),
            "source_locator": clean(b.get("source_locator") or b.get("source_url")),
        }.items() if v is not None})
        bextra = {k: v for k, v in b.items() if k not in {"id", "range", "verse_range", "title_hi", "translation_hi", "source_locator", "source_url"} | {f for f, _, _ in TIKA_FIELDS}}
        if bextra:
            prov.setdefault("tika_block_fields", {})[b["id"]] = bextra

    # learning units
    units = []
    for i, u in enumerate(d.get("learning_units") or [], start=1):
        ids: list[str] = []
        if u.get("passage_refs"):
            want = set(u["passage_refs"])
            ids = [v["verse_id"] for v in verses if v["verse_id"] in want or v.get("legacy_id") in want]
        elif u.get("passages"):
            want = {str(x) for x in u["passages"]}
            ids = [v["verse_id"] for v in verses if v.get("label") in want]
        elif u.get("start_passage"):
            idx = [v["verse_id"] for v in verses]
            try:
                ids = idx[idx.index(u["start_passage"]): idx.index(u["end_passage"]) + 1]
            except ValueError:
                warnings.append(f"{content_id}: unit {i} passage range unresolved")
        elif u.get("start_verse") is not None:
            ids = verses_in_range(verses, f"{u['start_verse']}-{u['end_verse']}")
        elif u.get("verse_range"):
            ids = verses_in_range(verses, u["verse_range"])
        rng = u.get("verse_range") or (f"{u['start_verse']}-{u['end_verse']}" if u.get("start_verse") is not None else None)
        units.append({k: v for k, v in {
            "unit_id": f"{content_id}.unit-{i:02d}",
            "legacy_id": u.get("unit_id") or u.get("id"),
            "title_hi": clean(u.get("title_hi") or u.get("title")) or f"इकाई {i}",
            "summary_hi": clean(u.get("explanation_hi")),
            "range": rng,
            "verse_ids": ids,
        }.items() if v is not None})
        if u.get("recitation_verses"):
            prov.setdefault("unit_recitation_verses", {})[f"unit-{i:02d}"] = u["recitation_verses"]

    notes = [n for n in [clean(d.get("editorial_note")), clean(d.get("sequence_note"))] if n]
    if isinstance(d.get("notes"), list):
        notes += [clean(n) if isinstance(n, str) else json.dumps(n, ensure_ascii=False) for n in d["notes"]]
    elif isinstance(d.get("notes"), str):
        notes.append(clean(d["notes"]))

    aids = []
    for a in d.get("study_aids") or []:
        aid = {"aid_id": a.get("aid_id") or a.get("id") or f"aid-{len(aids)+1}", "type": a.get("type") or "note",
               "title_hi": clean(a.get("title_hi") or a.get("title")) or "अध्ययन-सहायक"}
        for k in ("columns", "rows", "steps", "note_hi", "items"):
            if k in a:
                aid[k] = a[k]
        if a.get("source_passages"):
            want = set(a["source_passages"])
            aid["verse_ids"] = [v["verse_id"] for v in verses if v["verse_id"] in want or v.get("legacy_id") in want]
        rest = {k: v for k, v in a.items() if k not in aid and k not in {"aid_id", "id", "title", "source_passages"}}
        if rest:
            aid["extra"] = rest
        aids.append(aid)

    verses = finalize_verses(verses, prov)
    strip_num(verses)
    title_hi = clean(d.get("title_hi")) or clean(d.get("sanskrit_title"))
    title_en = d.get("title_en") or (d.get("title") if isinstance(d.get("title"), str) and not DEVANAGARI.search(d["title"]) else None)
    if isinstance(d.get("title"), str) and DEVANAGARI.search(d["title"]) and d["title"] != title_hi:
        prov["title"] = d["title"]
    chapter = {
        "schema_version": SCHEMA_VERSION,
        "content_id": content_id,
        "kind": "samhita_chapter",
        "text_id": text_id,
        "text_title_hi": text_hi,
        "section_id": section_id,
        "section_title_hi": section_hi,
        "chapter_no": chapter_no,
        "title_hi": title_hi,
        "title_sa": clean(d.get("sanskrit_title")),
        "title_en": title_en,
        "completeness": completeness(verses),
        "academic_only": text_id == "sarangadhara" or None,
        "curriculum_refs": d.get("curriculum_refs") or None,
        "sources": norm_sources(d),
        "editorial_notes": notes or None,
        "units": units,
        "verses": verses,
        "tika_blocks": blocks or None,
        "study_aids": aids or None,
    }
    finish_chapter(chapter, rel, prov, order)


def completeness(verses: list[dict[str, Any]]) -> str:
    if not verses:
        return "outline"
    with_anuvad = sum(1 for v in verses if v.get("anuvad_hi"))
    if with_anuvad >= 0.9 * len(verses):
        return "full"
    return "partial"


def finish_chapter(chapter: dict[str, Any], rel: str, prov: dict[str, Any], order: int) -> None:
    chapter = {k: v for k, v in chapter.items() if v is not None}
    cid = chapter["content_id"]
    out_rel = f"samhita/{chapter['text_id']}/{cid}.json"
    prov_rel = provenance(cid, rel, prov)
    write(out_rel, chapter)
    register({
        "content_id": cid, "kind": "samhita_chapter", "path": out_rel,
        "title_hi": chapter.get("title_hi") or chapter.get("title_sa"),
        "title_en": chapter.get("title_en"),
        "text_id": chapter["text_id"], "section_id": chapter["section_id"],
        "chapter_no": chapter["chapter_no"], "subject_ids": ["AyUG-SA1"] if chapter["text_id"] in ("charaka", "ashtanga-hridaya") else None,
        "completeness": chapter["completeness"], "provenance_path": prov_rel, "order": order,
    })


# ------------------------------------------------------------- Sarangadhara

def pairs(lst: Any) -> list[tuple[Any, Any]]:
    """Accept list of dicts {range/verse, text/summary} or list of [range, text]."""
    out = []
    if isinstance(lst, dict):
        lst = list(lst.values())
    for x in lst or []:
        if isinstance(x, list) and len(x) >= 2:
            out.append((x[0], x[-1]))
        elif isinstance(x, dict):
            key = x.get("range") or x.get("verse") or x.get("printed_range") or x.get("verse_number")
            val = x.get("text") or x.get("summary") or x.get("coverage") or x.get("topic")
            out.append((key, val))
    return out


def sanskrit_records(d: dict[str, Any]) -> tuple[list[tuple[str, str]], str]:
    """Return [(label, text)] from whichever Sanskrit layer the file provides."""
    def from_list(lst: Any) -> list[tuple[str, str]]:
        res = []
        items = lst.values() if isinstance(lst, dict) else lst
        for x in items:
            if isinstance(x, list):  # ["0", {...}] or ["1", "text"]
                x = x[1] if isinstance(x[1], dict) else {"verse": x[0], "text": x[1]}
            n = x.get("verse", x.get("verse_number", x.get("n")))
            t = x.get("text") or x.get("sanskrit")
            res.append((str(n), t))
        return res
    for key in ("canonical_sanskrit", "verses", "canonical_sanskrit_transcription"):
        if d.get(key):
            return from_list(d[key]), key
    if isinstance(d.get("sanskrit_text"), str):
        # split after each "॥ <num> ॥" marker without altering the text itself
        segs = []
        for block in re.split(r"\n\s*\n", d["sanskrit_text"]):
            pos = 0
            for m in re.finditer(r"॥\s*[०-९\d]+\s*॥", block):
                segs.append(block[pos:m.end()])
                pos = m.end()
            segs.append(block[pos:])
        recs = []
        for s in segs:
            s = s.strip()
            if not s:
                continue
            m = re.search(r"॥\s*([०-९\d]+)\s*॥\s*$", s)
            label = m.group(1) if m else ""
            label = label.translate(str.maketrans("०१२३४५६७८९", "0123456789"))
            recs.append((label, s))
        return recs, "sanskrit_text"
    if d.get("verified_text_samples"):
        return from_list(d["verified_text_samples"]), "verified_text_samples"
    return [], ""


SAR_CONSUMED = {
    "chapter_id", "chapter_number", "title_sanskrit", "title_roman", "colophon", "chapter_colophon",
    "sources", "source_basis", "learning_units", "assessments", "assessment", "hindi_translation",
    "tika_summary", "hindi_learning_summary", "khand_id", "text_id", "schema_version",
}


def migrate_sarangadhara(old: str, path: str, order: int, decks: dict[str, list]) -> None:
    d = json.load(open(path, encoding="utf-8"))
    rel = os.path.relpath(path, old)
    khand = d["khand_id"]
    no = int(d["chapter_number"])
    cid = f"sarangadhara.{khand}.{no:02d}"
    prov: dict[str, Any] = {k: v for k, v in d.items() if k not in SAR_CONSUMED}
    recs, used = sanskrit_records(d)
    if used:
        if used != "sanskrit_text":
            prov.pop(used, None)
        prov["sanskrit_layer_used"] = used
    legacy_q = d.get("assessments") or d.get("assessment")
    if legacy_q:
        prov["legacy_assessments"] = legacy_q
    hindi_by_verse: dict[str, str] = {}
    range_notes = []
    for k, t in pairs(d.get("hindi_translation")):
        if parse_range(k) and "-" not in str(k) and "–" not in str(k):
            hindi_by_verse[str(k)] = t
        else:
            range_notes.append({"range": str(k), "kind": "anuvad", "text_hi": clean(t)})
    tika_by_verse = {str(k): t for k, t in pairs(d.get("tika_summary"))}
    for k, t in pairs(d.get("hindi_learning_summary")):
        range_notes.append({"range": str(k), "kind": "summary", "text_hi": clean(t)})
    sample_meaning = {}
    for key in ("verified_text_samples", "verified_opening_and_closing"):
        for x in d.get(key) or []:
            if isinstance(x, dict) and x.get("verse") is not None:
                sample_meaning[str(x["verse"])] = x.get("meaning") or x.get("point")
    verses = []
    for i, (label, text) in enumerate(recs, start=1):
        unlabeled = label in ("", "None")
        lab = "" if unlabeled else label
        v = {
            "verse_id": f"{cid}.h{i}" if unlabeled else f"{cid}.{re.sub(r'[^a-z0-9-]+', '-', lab.lower()).strip('-') or i}",
            "label": lab,
            "kind": "prose" if unlabeled else "verse",
            "sanskrit": clean(text),
            "anuvad_hi": clean(hindi_by_verse.get(lab)),
            "vyakhya_hi": clean(sample_meaning.get(lab)),
            "tika": [{"commentary_id": "dipika-saar", "label_hi": "दीपिका-आधारित टीका-सार", "text_hi": clean(tika_by_verse[lab])}] if clean(tika_by_verse.get(lab)) else None,
            "_num": num_of(lab),
        }
        verses.append(v)
    units = []
    for i, u in enumerate(d.get("learning_units") or [], start=1):
        if isinstance(u, list):
            u = {"id": u[0], "range": u[1], "title": u[2]}
        rng = u.get("range") or u.get("verses")
        units.append({k: v for k, v in {
            "unit_id": f"{cid}.unit-{i:02d}", "legacy_id": u.get("id"),
            "title_hi": clean(u.get("title")) or f"इकाई {i}", "range": str(rng) if rng else None,
            "verse_ids": verses_in_range(verses, rng),
        }.items() if v is not None})
    # Q/A study prompts become flashcards (they are short-answer, not MCQ);
    # questions without an answer are kept on the chapter as study prompts.
    prompts = []
    for j, q in enumerate(d.get("assessments") or d.get("assessment") or [], start=1):
        if isinstance(q, list):
            # Legacy shapes: [type, question, answer], [type, question] (unanswered prompt),
            # or [question, answer]. A 2-item list whose first item is a type label
            # (short_answer, source_criticism, ...) has no answer: keep it as a study prompt.
            if len(q) >= 3:
                q = {"type": q[0], "question": q[1], "answer": q[2]}
            elif len(q) == 2 and re.fullmatch(r"[a-z_]+", str(q[0])):
                q = {"type": q[0], "question": q[1]}
            elif len(q) == 2:
                q = {"question": q[0], "answer": q[1]}
            else:
                q = {}
        if q.get("question") and q.get("answer"):
            decks.setdefault(khand, []).append({
                "card_id": f"deck.sarangadhara.{khand}.{no:02d}-{j:02d}",
                "front": q["question"], "back": q["answer"], "source_ref": cid,
            })
        elif q.get("question"):
            prompts.append({k: v for k, v in {"type": q.get("type"), "topic": q.get("topic"), "prompt_hi": q["question"]}.items() if v})
    verses = finalize_verses(verses, prov)
    strip_num(verses)
    sec_id, sec_hi = SECTIONS[khand]
    chapter = {
        "schema_version": SCHEMA_VERSION, "content_id": cid, "kind": "samhita_chapter",
        "text_id": "sarangadhara", "text_title_hi": "शार्ङ्गधरसंहिता",
        "section_id": sec_id, "section_title_hi": sec_hi, "chapter_no": no,
        "title_hi": clean(d.get("title_sanskrit")), "title_sa": clean(d.get("title_sanskrit")),
        "title_en": d.get("title_roman"), "completeness": completeness(verses), "academic_only": True,
        "sources": norm_sources(d), "units": units, "verses": verses,
        "range_notes": [r for r in range_notes if r["text_hi"]] or None,
        "colophon": clean(d.get("colophon") or d.get("chapter_colophon")),
        "study_prompts": prompts or None,
    }
    finish_chapter(chapter, rel, prov, order)


# ------------------------------------------------------------- assessments

def migrate_assessment(old: str, path: str, order: int) -> None:
    d = json.load(open(path, encoding="utf-8"))
    rel = os.path.relpath(path, old)
    base = os.path.basename(path)[:-5]
    m = re.match(r"(charaka|ashtanga-hridaya)-sutra-(\d+)", base)
    chapter_ref = ("charaka.sutra." if m.group(1) == "charaka" else "ashtanga.hridaya.sutra.") + m.group(2)
    cid = d.get("assessment_id") or f"{chapter_ref}.revision"
    questions = []
    for i, q in enumerate(d["questions"], start=1):
        opts, correct = [], []
        for k, o in enumerate(q["options"], start=1):
            oid = str(o.get("option_id") or o.get("id") or chr(96 + k))
            oid = oid.split(".")[-1]
            opts.append({"option_id": oid, "text_hi": o.get("text_hi") or o.get("label_hi") or o.get("text")})
            if o.get("is_correct"):
                correct.append(oid)
        qid = q["question_id"] if q["question_id"].startswith(chapter_ref) else f"{cid}.{q['question_id']}"
        refs = [r for r in q.get("content_refs") or []]
        questions.append({k: v for k, v in {
            "question_id": qid,
            "legacy_id": q["question_id"] if qid != q["question_id"] else None,
            "prompt_hi": q.get("prompt_hi") or q.get("prompt"),
            "options": opts, "correct_option_ids": correct,
            "explanation_hi": clean(q.get("rationale_hi") or q.get("explanation_hi")),
            "refs": refs or None, "points": q.get("points", 1),
        }.items() if v is not None})
    out = {
        "schema_version": SCHEMA_VERSION, "content_id": cid, "kind": "assessment",
        "title_hi": d.get("title_hi"), "subject_id": "AyUG-SA1", "chapter_ref": chapter_ref,
        "mode": d.get("mode") or "chapter_revision", "status": d.get("status") or "published",
        "curriculum_refs": d.get("curriculum_refs") or None, "questions": questions,
    }
    out = {k: v for k, v in out.items() if v is not None}
    prov = {k: v for k, v in d.items() if k in ("scoring", "provenance", "question_count", "content_ref")}
    out_rel = f"assessments/{cid}.json"
    write(out_rel, out)
    register({"content_id": cid, "kind": "assessment", "path": out_rel, "title_hi": out["title_hi"],
              "subject_ids": ["AyUG-SA1"], "chapter_ref": chapter_ref, "question_count": len(questions),
              "provenance_path": provenance(cid, rel, prov), "order": order})


# ------------------------------------------------------------- notes (markdown)

NOTE_SUBJECT = {
    "padartha-vijnanam": "AyUG-PV",
    "sanskrit": "AyUG-SN-AI",
    "kriya-sharir": "AyUG-KS",
    "ncism": "AyUG-SN-AI",
}


def note_id_for(rel: str) -> str:
    p = rel[len("content/"):-3]
    if p.startswith("ncism/bams/first-professional/sanskrit/"):
        return "note.ncism.sanskrit." + p.rsplit("/", 1)[-1]
    if p == "ncism/bams/README":
        return "note.ncism.bams.roadmap"
    p = p.replace("/README", "/index").replace("README", "index")
    return "note." + p.replace("/", ".").lower()


def migrate_note(old: str, path: str, order: int) -> str:
    rel = os.path.relpath(path, old)
    body = open(path, encoding="utf-8").read()
    cid = note_id_for(rel)
    m = re.search(r"^#\s+(.+)$", body, re.M)
    title = m.group(1).strip() if m else os.path.basename(path)[:-3]
    top = rel.split("/")[1]
    out = {"schema_version": SCHEMA_VERSION, "content_id": cid, "kind": "study_note",
           "subject_id": NOTE_SUBJECT.get(top), "title": title, "body_md": body, "legacy_path": rel}
    out_rel = f"notes/{cid}.json"
    write(out_rel, out)
    register({"content_id": cid, "kind": "study_note", "path": out_rel, "title": title,
              "subject_ids": [NOTE_SUBJECT[top]] if top in NOTE_SUBJECT else None, "order": order})
    return cid


# ------------------------------------------------------------- kriya-sharir module

def migrate_kriya(old: str, path: str, order: int) -> None:
    d = json.load(open(path, encoding="utf-8"))
    rel = os.path.relpath(path, old)
    cid = "module.kriya-sharir.01"
    deck_id, quiz_id = "deck.kriya-sharir.01", "assessment.kriya-sharir.01"
    module = {
        "schema_version": SCHEMA_VERSION, "content_id": cid, "kind": "study_module", "subject_id": "AyUG-KS",
        "title_hi": d["chapter_title"], "subtitle_hi": d.get("chapter_subtitle"),
        "terminology_note_hi": d.get("terminology_note"),
        "quick_revision": [{"term": a, "meaning": b} for a, b in d.get("quick_revision", [])],
        "tables": [{"title": t["title"], "headers": t["headers"], "rows": t["rows"]} for t in d.get("tables", [])],
        "concept_map": d.get("conceptMap"), "mind_map": d.get("mindMap"), "diagram": d.get("diagram"),
        "exam_zone": d.get("exam_zone"), "active_recall": d.get("active_recall"),
        "related": {"deck": deck_id, "assessment": quiz_id, "note": "note.kriya-sharir.01-sharir"},
    }
    write(f"modules/{cid}.json", module)
    register({"content_id": cid, "kind": "study_module", "path": f"modules/{cid}.json", "title_hi": module["title_hi"],
              "subject_ids": ["AyUG-KS"], "provenance_path": provenance(cid, rel, {"visual_rules": d.get("visual_rules")}), "order": order})
    cards = [{"card_id": f"{deck_id}.{i:02d}", "front": c["q"], "back": c["a"], "source_ref": cid}
             for i, c in enumerate(d.get("flashcards", []), start=1)]
    cards += [{"card_id": f"{deck_id}.qr-{i:02d}", "front": a, "back": b, "source_ref": cid}
              for i, (a, b) in enumerate(d.get("quick_revision", []), start=1)]
    write_deck(deck_id, "क्रियाशरीर — शरीर (अध्याय १)", "AyUG-KS", cards, order + 1)
    qs = []
    for i, q in enumerate(d.get("mcqs", []), start=1):
        opts = [{"option_id": chr(97 + k), "text_hi": o} for k, o in enumerate(q["options"])]
        qs.append({"question_id": f"{quiz_id}.q{i:02d}", "prompt_hi": q["q"], "options": opts,
                   "correct_option_ids": [chr(97 + q["answer"])], "explanation_hi": q.get("explanation"),
                   "refs": [cid], "points": 1})
    a = {"schema_version": SCHEMA_VERSION, "content_id": quiz_id, "kind": "assessment",
         "title_hi": "क्रियाशरीर — शरीर: अभ्यास प्रश्न", "subject_id": "AyUG-KS", "chapter_ref": cid,
         "mode": "chapter_revision", "status": "published", "questions": qs}
    write(f"assessments/{quiz_id}.json", a)
    register({"content_id": quiz_id, "kind": "assessment", "path": f"assessments/{quiz_id}.json",
              "title_hi": a["title_hi"], "subject_ids": ["AyUG-KS"], "chapter_ref": cid,
              "question_count": len(qs), "order": order + 2})


def write_deck(deck_id: str, title: str, subject: str | None, cards: list, order: int) -> None:
    deck = {"schema_version": SCHEMA_VERSION, "content_id": deck_id, "kind": "flashcard_deck",
            "title_hi": title, "subject_id": subject, "cards": cards}
    deck = {k: v for k, v in deck.items() if v is not None}
    write(f"flashcards/{deck_id}.json", deck)
    register({"content_id": deck_id, "kind": "flashcard_deck", "path": f"flashcards/{deck_id}.json",
              "title_hi": title, "subject_ids": [subject] if subject else None, "card_count": len(cards), "order": order})


# ------------------------------------------------------------- curriculum chapters (AyUG-SA1 AH)

def migrate_curr_chapter(old: str, path: str, order: int) -> str:
    d = json.load(open(path, encoding="utf-8"))
    rel = os.path.relpath(path, old)
    cid = d["content_id"]
    def vlabel(v: dict) -> str:
        return str(v.get("number", v.get("verse_number")))
    verses = [{"verse_id": f"{cid}.v{re.sub(r'[^a-z0-9-]+', '-', vlabel(v).lower()).strip('-')}", "label": vlabel(v),
               "sanskrit": v["sanskrit"], "meaning_en": v.get("student_meaning")} for v in d["verses"]]
    supp = []
    for s in d.get("supplementary_verses") or []:
        supp.append({"verse_id": f"{cid}.s{re.sub(r'[^a-z0-9-]+', '-', s['marker'].lower()).strip('-')}", "label": s["marker"],
                     "after_label": str(s.get("after_verse")), "sanskrit": s["sanskrit"], "note": s.get("note")})
    if d.get("supplementary_half_verse"):
        s = d["supplementary_half_verse"]
        supp.append({"verse_id": f"{cid}.s{re.sub(r'[^a-z0-9-]+', '-', str(s['verse_number']).lower()).strip('-')}",
                     "label": str(s["verse_number"]), "sanskrit": s["sanskrit"], "meaning_en": s.get("student_meaning")})
    sections = []
    for i, s in enumerate(d.get("sections") or [], start=1):
        content = s.get("content")
        sections.append({k: v for k, v in {
            "section_id": s.get("id") or f"s{i:02d}", "title": s["title"], "verse_range": s.get("verse_range"),
            "paragraphs": content if isinstance(content, list) else ([content] if content else None),
            "focus": s.get("focus"),
        }.items() if v is not None})
    no = int(re.search(r"(\d+)$", d["chapter_code"]).group(1))
    samhita_ref = f"ashtanga.hridaya.sutra.{no:02d}"
    out = {k: v for k, v in {
        "schema_version": SCHEMA_VERSION, "content_id": cid, "kind": "curriculum_chapter",
        "curriculum_id": d["curriculum_id"], "subject_id": d["subject_id"], "paper": d.get("paper"),
        "chapter_code": d["chapter_code"], "chapter_no": no, "title_en": d["chapter_title"], "text": d.get("text"),
        "status": d.get("status"), "scope_note": d.get("scope_note"), "source_basis": d.get("source_basis"),
        "learning_outcomes": d.get("learning_outcomes"), "key_terms": d.get("key_terms"), "exam_focus": d.get("exam_focus"),
        "sections": sections, "verses": verses, "supplementary_verses": supp or None,
        "student_support": d.get("student_support"), "samhita_ref": samhita_ref,
    }.items() if v is not None}
    prov = {k: d[k] for k in ("content_quality", "source_text", "verse_count", "verse_count_notes", "curriculum_version") if k in d}
    out_rel = f"curriculum/chapters/{cid}.json"
    write(out_rel, out)
    register({"content_id": cid, "kind": "curriculum_chapter", "path": out_rel, "title_en": d["chapter_title"],
              "subject_ids": [d["subject_id"]], "chapter_code": d["chapter_code"],
              "provenance_path": provenance(cid, rel, prov), "order": order})
    return cid


# ------------------------------------------------------------- curriculum tree from legacy SQL

SUBJECT_HI = {
    "AyUG-SN-AI": "संस्कृत एवं आयुर्वेद इतिहास", "AyUG-PV": "पदार्थ विज्ञानम्", "AyUG-SA1": "संहिता अध्ययन-१",
    "AyUG-RS": "रचना शारीर", "AyUG-KS": "क्रिया शारीर", "AyUG-RB": "रसशास्त्र एवं भैषज्यकल्पना",
    "AyUG-AT": "अगद तन्त्र एवं विधि वैद्यक", "AyUG-SA2": "संहिता अध्ययन-२", "AyUG-DG": "द्रव्यगुण विज्ञान",
    "AyUG-RN": "रोग निदान एवं विकृति विज्ञान", "AyUG-SW": "स्वस्थवृत्त एवं योग", "AyUG-KC": "कायचिकित्सा",
    "AyUG-PK": "पञ्चकर्म एवं उपकर्म", "AyUG-ST": "शल्य तन्त्र", "AyUG-SL": "शालाक्य तन्त्र",
    "AyUG-PS": "प्रसूति तन्त्र एवं स्त्री रोग", "AyUG-KB": "कौमारभृत्य", "AyUG-SA3": "संहिता अध्ययन-३",
    "AyUG-EM": "आत्ययिक चिकित्सा", "AyUG-RM": "अनुसन्धान पद्धति एवं चिकित्सा सांख्यिकी",
}
YEAR_HI = {1: "प्रथम व्यावसायिक", 2: "द्वितीय व्यावसायिक", 3: "तृतीय व्यावसायिक"}
YEAR_EN = {1: "First Professional", 2: "Second Professional", 3: "Third Professional"}


def build_db(old: str, db_path: str) -> sqlite3.Connection:
    if os.path.exists(db_path):
        os.remove(db_path)
    db = sqlite3.connect(db_path)
    for f in sorted(glob.glob(os.path.join(old, "migrations", "0*.sql"))):
        db.executescript(open(f, encoding="utf-8").read())
    return db


def node_links(subject: str, node: dict, note_ids: set[str], ids: set[str]) -> list[str]:
    links = []
    code, nid, loc = node["code"] or "", node["node_id"], node["source_locator"] or ""
    if subject == "AyUG-SA1" and code.startswith("AH.Su."):
        n = int(code.split(".")[-1])
        links += [f"ncism.y1.ayug-sa1.ah-su-{n}", f"ashtanga.hridaya.sutra.{n:02d}"]
    elif subject == "AyUG-SA1" and code.startswith("Ch.Su."):
        n = int(code.split(".")[-1])
        links += [f"charaka.sutra.{n:02d}", f"charaka.sutra.{n:02d}.revision", f"charaka.sutra.{n:02d}.ncism-revision"]
    elif subject == "AyUG-PV" and node["node_type"] == "unit":
        paper2 = nid.startswith("y1-pv2-")
        n = int(code) + (9 if paper2 else 0)
        links += [i for i in note_ids if i.startswith(f"note.padartha-vijnanam.{n:02d}-")]
    elif subject == "AyUG-SN-AI" and loc.startswith("content/") and loc.endswith(".md"):
        links.append(note_id_for(loc))
    elif subject == "AyUG-KS" and nid == "y1-ks-1":
        links += ["module.kriya-sharir.01", "note.kriya-sharir.01-sharir"]
    return [l for l in links if l in ids]


def migrate_curriculum(old: str, db_path: str, order: int) -> None:
    db = build_db(old, db_path)
    db.row_factory = sqlite3.Row
    ids = {e["content_id"] for e in registry}
    note_ids = {i for i in ids if i.startswith("note.")}
    for cur in db.execute("select * from curricula order by professional_year").fetchall():
        cur_id, ver, year = cur["curriculum_id"], cur["version"], cur["professional_year"]
        subjects = []
        for s in db.execute("select * from subjects where curriculum_id=? order by rowid", (cur_id,)).fetchall():
            rows = [dict(r) for r in db.execute(
                "select * from curriculum_nodes where curriculum_id=? and subject_id=? order by sort_order, node_id",
                (cur_id, s["subject_id"])).fetchall()]
            by_parent: dict[Any, list] = {}
            for r in rows:
                by_parent.setdefault(r["parent_node_id"], []).append(r)
            def build(r: dict) -> dict:
                n = {k: v for k, v in {
                    "node_id": r["node_id"], "node_type": r["node_type"], "code": r["code"], "name": r["name"],
                    "term": r["term"], "marks": r["marks"], "lecture_hours": r["lecture_hours"],
                    "non_lecture_hours": r["non_lecture_hours"], "status": r["status"],
                    "source_locator": r["source_locator"],
                    "content_ids": node_links(s["subject_id"], r, note_ids, ids) or None,
                }.items() if v not in (None, "")}
                kids = by_parent.get(r["node_id"], [])
                if kids:
                    n["children"] = [build(k) for k in kids]
                return n
            top = by_parent.get(None, [])
            subjects.append({"subject_id": s["subject_id"], "name_en": s["name"],
                             "name_hi": SUBJECT_HI.get(s["subject_id"]), "nodes": [build(t) for t in top]})
        cid = f"curriculum.ncism.bams.y{year}"
        out = {"schema_version": SCHEMA_VERSION, "content_id": cid, "kind": "curriculum", "curriculum_id": cur_id,
               "version": ver, "year": year, "title_hi": YEAR_HI[year] + " बी.ए.एम.एस.", "title_en": YEAR_EN[year] + " BAMS",
               "source": {"name": "NCISM BAMS curriculum (structure as recorded in the legacy AaptaKosha migrations)",
                          "url": "https://ncismindia.org/"},
               "subjects": subjects}
        write(f"curriculum/{cid}.json", out)
        register({"content_id": cid, "kind": "curriculum", "path": f"curriculum/{cid}.json", "title_en": out["title_en"],
                  "title_hi": out["title_hi"], "year": year, "order": order + year})


# ------------------------------------------------------------- daily shloka

def build_daily(order: int) -> None:
    items = []
    for e in registry:
        if e["kind"] != "samhita_chapter" or e["text_id"] not in ("charaka", "ashtanga-hridaya"):
            continue
        ch = json.load(open(os.path.join(DATA, e["path"]), encoding="utf-8"))
        for v in ch["verses"]:
            if v.get("kind") in ("verse", "half_verse") and v.get("sanskrit") and v.get("anuvad_hi") \
                    and len(v["sanskrit"]) <= 160 and (v.get("recitation") or v.get("label", "").isdigit()):
                items.append({"chapter_id": e["content_id"], "verse_id": v["verse_id"], "recitation": bool(v.get("recitation"))})
    # prefer NCISM recitation verses, then every 3rd short verse, capped for a ~quarter-year rotation
    rec = [i for i in items if i["recitation"]]
    rest = [i for i in items if not i["recitation"]][::3]
    chosen = (rec + rest)[:120]
    out = {"schema_version": SCHEMA_VERSION, "content_id": "daily-shloka.set", "kind": "daily_shloka_set",
           "selection_note": "Auto-selected at migration time: NCISM recitation verses first, then short Charaka/Ashtanga Hridaya verses that have a Hindi anuvad. Reviewers may edit this list freely.",
           "items": [{"chapter_id": i["chapter_id"], "verse_id": i["verse_id"]} for i in chosen]}
    write("daily/daily-shloka.set.json", out)
    register({"content_id": "daily-shloka.set", "kind": "daily_shloka_set", "path": "daily/daily-shloka.set.json",
              "title_en": "Daily shloka rotation", "order": order})


# ------------------------------------------------------------- preservation check

def legacy_devanagari_strings(old: str) -> list[tuple[str, str]]:
    out = []
    def walk(o: Any, f: str) -> None:
        if isinstance(o, dict):
            for v in o.values():
                walk(v, f)
        elif isinstance(o, list):
            for v in o:
                walk(v, f)
        elif isinstance(o, str) and DEVANAGARI.search(o):
            out.append((f, o))
    for f in glob.glob(os.path.join(old, "content", "**", "*.json"), recursive=True):
        if "/.automation/" in f or f.endswith("samhita-registry.json") or f.endswith("sarangadhara/registry.json"):
            continue
        walk(json.load(open(f, encoding="utf-8")), os.path.relpath(f, old))
    return out


def main() -> None:
    old = os.path.abspath(sys.argv[1])
    db_path = sys.argv[sys.argv.index("--db") + 1] if "--db" in sys.argv else "/tmp/aaptakosha-legacy.db"
    import shutil
    if os.path.isdir(DATA):
        for sub in os.listdir(DATA):
            if sub not in ("dravya",):  # dravya starter data is authored in this repo, not migrated
                p = os.path.join(DATA, sub)
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    order = 0
    for f in sorted(glob.glob(os.path.join(old, "content/samhita/*/*/adhyaya-*.json"))):
        order += 1
        migrate_classic(old, f, order)
    decks: dict[str, list] = {}
    for khand in ("purva", "madhyama", "uttara"):
        for f in sorted(glob.glob(os.path.join(old, f"content/samhita/sarangadhara/{khand}/*/chapter.json"))):
            order += 1
            migrate_sarangadhara(old, f, order, decks)
    # Sarangadhara Purva 1 research notes are provenance for that chapter.
    rp = os.path.join(old, "content/samhita/sarangadhara/purva/chapter-01-paribhasha/research.json")
    if os.path.exists(rp):
        write("provenance/sarangadhara.purva.01.research.json", {"content_id": "sarangadhara.purva.01", "legacy_path": os.path.relpath(rp, old), "legacy_fields": json.load(open(rp, encoding="utf-8"))})
    sreg = os.path.join(old, "content/samhita/sarangadhara/registry.json")
    write("provenance/sarangadhara.text-registry.json", {"content_id": "sarangadhara", "legacy_path": os.path.relpath(sreg, old), "legacy_fields": json.load(open(sreg, encoding="utf-8"))})
    for f in sorted(glob.glob(os.path.join(old, "content/assessments/*.json"))):
        order += 1
        migrate_assessment(old, f, order)
    for f in sorted(glob.glob(os.path.join(old, "content/curriculum/**/*.json"), recursive=True)):
        order += 1
        migrate_curr_chapter(old, f, order)
    for f in sorted(glob.glob(os.path.join(old, "content/**/*.md"), recursive=True)):
        order += 1
        migrate_note(old, f, order)
    order += 1
    migrate_kriya(old, os.path.join(old, "content/kriya-sharir/01-sharir.json"), order)
    order += 3
    titles = {"purva": "शार्ङ्गधर पूर्वखण्ड — प्रश्नोत्तर", "madhyama": "शार्ङ्गधर मध्यखण्ड — प्रश्नोत्तर", "uttara": "शार्ङ्गधर उत्तरखण्ड — प्रश्नोत्तर"}
    for khand, cards in decks.items():
        order += 1
        write_deck(f"deck.sarangadhara.{khand}", titles[khand], None, cards, order)
    order += 1
    migrate_curriculum(old, db_path, order)
    order += 5
    build_daily(order)
    lib = json.load(open(os.path.join(old, "content/samhita-registry.json"), encoding="utf-8")).get("library_sources")
    # Dravya starter set is authored in-repo; register it if present.
    dpath = os.path.join(DATA, "dravya", "dravya.starter.json")
    if os.path.exists(dpath):
        dv = json.load(open(dpath, encoding="utf-8"))
        register({"content_id": dv["content_id"], "kind": "dravya_set", "path": "dravya/dravya.starter.json",
                  "title_en": dv.get("title_en"), "subject_ids": ["AyUG-DG"], "review_status": dv.get("review_status"), "order": order + 1})
    registry.sort(key=lambda e: e["order"])
    for i, e in enumerate(registry, start=1):
        e["order"] = i
    reg = {"schema_version": SCHEMA_VERSION, "library_sources": lib, "entries": registry}
    with open(os.path.join(DATA, "registry.json"), "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # preservation check
    blob = "\n".join(written_strings)
    missing = []
    for f, s in legacy_devanagari_strings(old):
        enc = json.dumps(fix_escapes(s), ensure_ascii=False)[1:-1]
        if enc not in blob:
            missing.append((f, s[:80]))
    print(f"entries: {len(registry)}")
    print(f"warnings: {len(warnings)}")
    for w in warnings[:50]:
        print("  WARN", w)
    print(f"devanagari strings missing from new data: {len(missing)}")
    for m in missing[:30]:
        print("  MISSING", m)
    if missing:
        sys.exit(1)


if __name__ == "__main__":
    main()
