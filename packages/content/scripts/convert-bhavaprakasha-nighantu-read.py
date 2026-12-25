#!/usr/bin/env python3
"""Convert fresh Bhavaprakasha Nighantu study markdown (24 vargas, delivered
24 Dec 2026) into clean SamhitaChapter Read JSON. Precedent: convert-charaka-read.py.
Sources (only): local study markdown in ../bp_nighantu_src (CCRAS/NIIMH
e-Nighantu). Raw markdown is NOT pushed; only JSON is.
Mapping: Mishravarga -> bhavaprakasha.purva.06; 23 Nighantu vargas ->
bhavaprakasha.nighantu.01-23 (titles/numbers from structure/bhavaprakasha.json).
Markdown source-preamble and pushpika Hindi-bhav paragraphs are process
material, excluded from live JSON; a concise source ref + editorial note is
kept per chapter. No provenance files. Adhikara headings -> units; short
verse titles -> section_hi; sanskrit lines -> sanskrit; shabdarath bullets ->
shabdartha pairs; Hindi anuvad blocks -> anuvad_hi; talika tables ->
study_aids comparison_table; pushpika sanskrit -> colophon field (existing
bhavaprakasha.nighantu.01-03 precedent). No star/padaccheda layer exists, so
every verse is tier unimportant. Verse labels are sequential reading
positions; printed labels stay in source_locator (covers Haritakyadi
duplicate 7, Mamsavarga leading |1|, Anekarthavarga per-adhikara restarts).
Registry: nighantu.01-03 keep orders 78-80, completeness full; new chapters
appended after current max order. library_sources left unchanged.
Usage: python3 convert-bhavaprakasha-nighantu-read.py [SRC_DIR]
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve()
REPO = HERE.parents[3]
SRC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO.parent / "bp_nighantu_src"
OUT = REPO / "packages/content/data/samhita/bhavaprakasha"
STRUCTURE = REPO / "packages/content/structure/bhavaprakasha.json"
REGISTRY = REPO / "packages/content/data/registry.json"

SERIES = [
    ("bhavaprakasha.purva.06", "मिश्रवर्ग"),
    ("bhavaprakasha.nighantu.01", "हरीतक्यादिवर्ग"),
    ("bhavaprakasha.nighantu.02", "कर्पूरादिवर्ग"),
    ("bhavaprakasha.nighantu.03", "गुडूच्यादिवर्ग"),
    ("bhavaprakasha.nighantu.04", "पुष्पवर्ग"),
    ("bhavaprakasha.nighantu.05", "वटादिवर्ग"),
    ("bhavaprakasha.nighantu.06", "आम्रादिफलवर्ग"),
    ("bhavaprakasha.nighantu.07", "धात्वादिवर्ग"),
    ("bhavaprakasha.nighantu.08", "धान्यवर्ग"),
    ("bhavaprakasha.nighantu.09", "शाकवर्ग"),
    ("bhavaprakasha.nighantu.10", "मांसवर्ग"),
    ("bhavaprakasha.nighantu.11", "कृतान्नवर्ग"),
    ("bhavaprakasha.nighantu.12", "वारिवर्ग"),
    ("bhavaprakasha.nighantu.13", "दुग्धवर्ग"),
    ("bhavaprakasha.nighantu.14", "दधिवर्ग"),
    ("bhavaprakasha.nighantu.15", "तक्रवर्ग"),
    ("bhavaprakasha.nighantu.16", "नवनीतवर्ग"),
    ("bhavaprakasha.nighantu.17", "घृतवर्ग"),
    ("bhavaprakasha.nighantu.18", "मूत्रवर्ग"),
    ("bhavaprakasha.nighantu.19", "तैलवर्ग"),
    ("bhavaprakasha.nighantu.20", "सन्धानवर्ग"),
    ("bhavaprakasha.nighantu.21", "मधुवर्ग"),
    ("bhavaprakasha.nighantu.22", "इक्षुवर्ग"),
    ("bhavaprakasha.nighantu.23", "अनेकार्थवर्ग"),
]
PIPE_HOLD = "\u0001"

# Source-markdown encoding artefacts, repaired to the verse's own Sanskrit reading:
# nighantu.07 v87 source pada has Latin "o" (षण्डo) for source reading षण्ढो.
ARTEFACT_REPAIRS = [
    ("षण्डo", "षण्ढो"),
    ("भुजगेन षण्डो भवेत्", "भुजगेन षण्ढो भवेत्"),
]


def apply_repairs(text):
    for bad, good in ARTEFACT_REPAIRS:
        text = text.replace(bad, good)
    return text

def split_pipe(line):
    raw = line.strip().replace("\\|", PIPE_HOLD)
    if raw.startswith("|"):
        raw = raw[1:]
    if raw.endswith("|"):
        raw = raw[:-1]
    return [c.replace(PIPE_HOLD, "|").strip() for c in raw.split("|")]


def clean_study_text(text, is_note=False):
    # Exclude e-Nighantu selector process labels (e.g. "चयन-मूल्य ५ रिक्त") from live Read content.
    text = apply_repairs(text)
    text = re.sub(r"\s*\(चयन-मूल्य[^)]*\)", "", text)
    text = text.replace("चयनकर्ता-शीर्षक अनुसार", "शीर्षक अनुसार")
    text = text.replace("(अनुपलब्ध — चयनकर्ता में अधिकार नहीं है)", "(अनुपलब्ध)")
    if is_note and "चयन-मूल्य" in text:
        kept_lines = []
        for line in text.split("\n"):
            kept_sentences = []
            for sentence in line.split("।"):
                clauses = [c.strip() for c in sentence.split(";") if c.strip() and "चयन-मूल्य" not in c]
                if clauses:
                    kept_sentences.append("; ".join(clauses))
            if kept_sentences:
                kept_lines.append("।".join(kept_sentences) + ("।" if line.rstrip().endswith("।") else ""))
        text = "\n".join(kept_lines).strip()
    return text


def parse_table(heading, table_lines, note_lines):
    rows = [split_pipe(l) for l in table_lines if l.strip()]
    if len(rows) < 2:
        return None
    header = rows[0]
    data = []
    for r in rows[1:]:
        if r and all(re.fullmatch(r":?-{2,}:?", c or "-") for c in r):
            continue
        if len(r) > len(header):
            r = r[: len(header) - 1] + [" | ".join(r[len(header) - 1 :])]
        elif len(r) < len(header):
            r = r + [""] * (len(header) - len(r))
        data.append(r)
    title = re.sub(r"^तालिका\s*[०-९0-9]+\s*[—–-]\s*", "", heading).strip()
    title = clean_study_text(title)
    header = [clean_study_text(c) for c in header]
    data = [[clean_study_text(c) for c in r] for r in data]
    aid = {"title_hi": title, "columns": header, "rows": data}
    note = "\n".join(n.strip() for n in note_lines if n.strip()).strip()
    note = clean_study_text(note, is_note=True)
    if note:
        aid["note_hi"] = note
    return aid


def parse_md(path, fallback_unit_title):
    lines = path.read_text(encoding="utf-8").splitlines()
    raw_verses = []
    units = []
    tables = []
    push_parts = []
    mode = "skip"
    cur_table = None
    cur_verse = None
    verse_state = None
    cur_unit_idx = None
    push_lines = None
    push_skip = False
    stats = {"continuation": 0, "shab_unparsed": 0}

    def flush_table():
        nonlocal cur_table
        if cur_table is not None:
            aid = parse_table(cur_table["heading"], cur_table["lines"], cur_table["notes"])
            if aid:
                tables.append(aid)
            cur_table = None

    def flush_verse():
        nonlocal cur_verse
        if cur_verse is not None:
            raw_verses.append(cur_verse)
            cur_verse = None

    for line in lines:
        stripped = line.strip()
        if line.startswith("## "):
            flush_table()
            flush_verse()
            verse_state = None
            heading = line[3:].strip()
            if heading.startswith("तालिका"):
                mode = "table"
                cur_table = {"heading": heading, "lines": [], "notes": []}
            elif heading.startswith("अधिकार"):
                mode = "verses"
                title = re.sub(r"^अधिकार\s*[०-९0-9]+\s*[—–-]\s*", "", heading).strip()
                units.append({"title_hi": title, "verse_ids": []})
                cur_unit_idx = len(units) - 1
            elif heading.startswith("पुष्पिका"):
                mode = "push"
                push_lines = []
                push_parts.append((None, push_lines))
                push_skip = False
            else:
                mode = "skip"
            continue
        if mode == "push":
            if line.startswith("### "):
                push_lines = []
                push_parts.append((line[4:].strip(), push_lines))
                push_skip = False
                continue
            if stripped.startswith("हिंदी भाव"):
                push_skip = True
                continue
            if not push_skip and stripped and push_lines is not None:
                push_lines.append(stripped)
            continue
        if line.startswith("### "):
            flush_table()
            flush_verse()
            if cur_unit_idx is None:
                units.append({"title_hi": fallback_unit_title, "verse_ids": []})
                cur_unit_idx = len(units) - 1
            cur_verse = {
                "heading": line[4:].strip(),
                "unit_idx": cur_unit_idx,
                "sanskrit_lines": [],
                "shabdartha": [],
                "anuvad_lines": [],
            }
            verse_state = "sanskrit"
            mode = "verses"
            continue
        if mode == "table" and cur_table is not None:
            if line.startswith("|"):
                cur_table["lines"].append(line)
            elif stripped:
                cur_table["notes"].append(stripped)
            continue
        if mode != "verses" or cur_verse is None:
            continue
        if stripped == "शब्दार्थ:":
            verse_state = "shab"
            continue
        if stripped.startswith("हिंदी अनुवाद"):
            verse_state = "anuvad"
            continue
        if not stripped:
            continue
        if verse_state == "sanskrit":
            cur_verse["sanskrit_lines"].append(stripped)
        elif verse_state == "shab":
            if line.startswith("- "):
                body = line[2:].strip()
                if " — " in body:
                    pada, artha = body.split(" — ", 1)
                    cur_verse["shabdartha"].append(
                        {"pada": apply_repairs(pada.strip()), "artha_hi": artha.strip()}
                    )
                else:
                    stats["shab_unparsed"] += 1
                    cur_verse["shabdartha"].append({"pada": body, "artha_hi": body})
            elif cur_verse["shabdartha"]:
                stats["continuation"] += 1
                last = cur_verse["shabdartha"][-1]
                last["artha_hi"] = (last["artha_hi"] + " " + stripped).strip()
        elif verse_state == "anuvad":
            cur_verse["anuvad_lines"].append(stripped)
    flush_table()
    flush_verse()
    return raw_verses, units, tables, push_parts, stats


def chapter_titles(cid, struct_ch):
    sa = struct_ch["sa"]
    iast = struct_ch["iast"]
    if cid.endswith("purva.06"):
        return "मिश्रप्रकरण (मिश्रवर्ग)", "मिश्रप्रकरणम् (मिश्रवर्गः)", iast
    title_hi = sa[: -len("वर्ग")] + " वर्ग" if sa.endswith("वर्ग") else sa
    title_sa = sa + "ः" if sa.endswith("वर्ग") else sa
    title_en = iast[: -len("varga")] + " Varga" if iast.endswith("varga") else iast
    return title_hi, title_sa, title_en


def build_chapter(cid, path):
    struct = json.loads(STRUCTURE.read_text(encoding="utf-8"))
    struct_ch = None
    for div in struct["divisions"]:
        for c in div["chapters"]:
            if c["id"] == cid:
                struct_ch = c
    assert struct_ch is not None, f"no structure chapter for {cid}"
    title_hi, title_sa, title_en = chapter_titles(cid, struct_ch)
    is_purva06 = cid.endswith("purva.06")
    raw_verses, units_raw, table_aids, push_parts, stats = parse_md(path, title_hi)
    if is_purva06:
        locator_prefix = "भावप्रकाश, पूर्वखण्ड, मिश्रप्रकरण (मिश्रवर्ग)"
        section_id = "purva"
        section_title_hi = "भावप्रकाश (पूर्वखण्ड)"
    else:
        locator_prefix = f"भावप्रकाश निघण्टु, {title_hi}"
        section_id = "nighantu"
        section_title_hi = "भावप्रकाश निघण्टु (पूर्वखण्ड)"
    verses = []
    positions = {}
    failures = []
    for i, rv in enumerate(raw_verses, start=1):
        vid = f"{cid}.{i:03d}"
        positions[vid] = i
        heading = rv["heading"]
        if " — " in heading:
            labelpart, section = heading.split(" — ", 1)
        else:
            labelpart, section = heading, ""
        section = re.sub(r"\s*\(स्रोत-चिह्न[^)]*\)\s*$", "", section).strip()
        sanskrit = "\n".join(rv["sanskrit_lines"]).strip()
        anuvad = "\n".join(rv["anuvad_lines"]).strip()
        if not sanskrit:
            failures.append(f"{vid}: empty sanskrit ({heading[:60]})")
        if not anuvad:
            failures.append(f"{vid}: empty anuvad ({heading[:60]})")
        if not rv["shabdartha"]:
            failures.append(f"{vid}: empty shabdartha ({heading[:60]})")
        verse = {
            "verse_id": vid,
            "label": str(i),
            "kind": "verse",
            "section_hi": section,
            "sanskrit": sanskrit,
            "anuvad_hi": anuvad,
            "shabdartha": rv["shabdartha"],
            "source_locator": f"{locator_prefix}, {labelpart.strip()}",
            "verification_status": "sanskrit_source_verified_enighantu_ccras_niimh; anuvad_ai_drafted_2026_12",
            "tier": "unimportant",
        }
        if not section:
            verse.pop("section_hi")
        verses.append(verse)
        units_raw[rv["unit_idx"]]["verse_ids"].append(vid)
    units = []
    dropped_empty_units = 0
    for ui, u in enumerate(units_raw, start=1):
        if not u["verse_ids"]:
            dropped_empty_units += 1
            continue
        first = positions[u["verse_ids"][0]]
        last = positions[u["verse_ids"][-1]]
        rng = f"{first}-{last}" if last > first else str(first)
        n = len(units) + 1
        units.append(
            {
                "unit_id": f"{cid}.unit-{n:02d}",
                "title_hi": u["title_hi"],
                "range": rng,
                "verse_ids": u["verse_ids"],
            }
        )
    study_aids = []
    for ai, aid in enumerate(table_aids, start=1):
        entry = {"aid_id": f"{cid}.aid-{ai:02d}", "type": "comparison_table"}
        entry["title_hi"] = aid["title_hi"]
        entry["columns"] = aid["columns"]
        entry["rows"] = aid["rows"]
        if "note_hi" in aid:
            entry["note_hi"] = aid["note_hi"]
        study_aids.append(entry)
    col_parts = []
    for head, plines in push_parts:
        if not plines:
            continue
        text = "\n".join(plines).strip()
        col_parts.append(f"{head}\n{text}" if head else text)
    chapter = {
        "schema_version": 1,
        "content_id": cid,
        "kind": "samhita_chapter",
        "text_id": "bhavaprakasha",
        "text_title_hi": "भावप्रकाश",
        "section_id": section_id,
        "section_title_hi": section_title_hi,
        "chapter_no": struct_ch["no"],
        "title_hi": title_hi,
        "title_sa": title_sa,
        "title_en": title_en,
        "completeness": "full",
        "academic_only": True,
        "curriculum_refs": ["AyUG-DG"],
        "sources": [
            {
                "name": "CCRAS/NIIMH e-Nighantu (niimh.res.in) — भावप्रकाशनिघण्टुः",
                "role": "Sanskrit text (primary witness)",
            }
        ],
        "editorial_notes": [
            "मूल पाठ CCRAS/NIIMH e-Nighantu से लिया गया है; पंक्ति-विभाजन और स्रोत-संयुक्त पद ज्यों-के-त्यों रखे गये हैं।",
            "Hindi अनुवाद मूल पर आधारित AaptaKosha संपादकीय अनुवाद है, टीका-अनुवाद नहीं है (e-Nighantu में टीका/हिंदी स्तर उपलब्ध नहीं है); विशेषज्ञ समीक्षा लंबित।",
        ],
        "units": units,
        "verses": verses,
    }
    if study_aids:
        chapter["study_aids"] = study_aids
    if col_parts:
        chapter["colophon"] = "\n\n".join(col_parts)
    info = {
        "verses": len(verses),
        "units": len(units),
        "dropped_empty_units": dropped_empty_units,
        "tables": len(study_aids),
        "shabdartha_total": sum(len(v["shabdartha"]) for v in verses),
        "failures": failures,
        "continuation": stats["continuation"],
        "shab_unparsed": stats["shab_unparsed"],
    }
    return chapter, title_hi, title_en, info


def find_source(key):
    hits = sorted(p for p in SRC.glob("*.md") if key in p.name)
    assert len(hits) == 1, f"source key {key!r}: {len(hits)} hits {[h.name for h in hits]}"
    return hits[0]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    by_id = {e["content_id"]: e for e in registry["entries"]}
    next_order = max(e["order"] for e in registry["entries"]) + 1
    all_failures = []
    for cid, key in SERIES:
        path = find_source(key)
        chapter, title_hi, title_en, info = build_chapter(cid, path)
        if info["failures"]:
            all_failures.extend(info["failures"])
        out_path = OUT / f"{cid}.json"
        out_path.write_text(
            json.dumps(chapter, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(
            f"{cid} -> {out_path.name} verses={info['verses']} units={info['units']} "
            f"empty_units_dropped={info['dropped_empty_units']} tables={info['tables']} "
            f"shabdartha={info['shabdartha_total']} cont={info['continuation']} "
            f"unparsed={info['shab_unparsed']} fails={len(info['failures'])}"
        )
        if cid in by_id:
            by_id[cid]["completeness"] = "full"
        else:
            entry = {
                "content_id": cid,
                "kind": "samhita_chapter",
                "path": f"samhita/bhavaprakasha/{cid}.json",
                "title_hi": title_hi,
                "title_en": title_en,
                "text_id": "bhavaprakasha",
                "section_id": chapter["section_id"],
                "chapter_no": chapter["chapter_no"],
                "completeness": "full",
                "subject_ids": ["AyUG-DG"],
                "order": next_order,
            }
            next_order += 1
            registry["entries"].append(entry)
            by_id[cid] = entry
    if all_failures:
        print("\nFAILURES:")
        for f in all_failures[:50]:
            print(" ", f)
        print(f"total failures: {len(all_failures)} (registry NOT updated)")
        sys.exit(1)
    REGISTRY.write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"registry updated: {len(registry['entries'])} entries")


if __name__ == "__main__":
    main()
