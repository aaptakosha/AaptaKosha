#!/usr/bin/env python3
"""Convert pushed Charaka Samhitalaya markdown finals into live SamhitaChapter Read JSON.

Precedent: convert-madhava-read.py / convert-rasaratna-read.py.
Sources (only): docs/charaka-samhitalaya-notes/ (120 md finals pushed on PR #33).

Mapping settled by inspection:
- verse headings (## group) -> one verse per group for chapters without an
  existing Read JSON; short Hindi title -> section_hi; star -> tier important.
- mula -> sanskrit; padaccheda -> padaccheda_sa; anvaya (starred only in md)
  -> anvaya_sa; shabdarath "pada = artha; ..." -> shabdartha pairs;
  shloka Hindi -> anuvad_hi; tika Hindi -> tika entry
  {commentary_id: ayurveda-dipika, label_hi: मूल टीका (आयुर्वेददीपिका),
   author: चक्रपाणिदत्त}.
- सारणी tables -> study_aids comparison_table at chapter end.
- Strip (internal, never student-facing): preamble before first ##,
  eCaraka cross-check note segments, EOF "समाप्त। इस file में..." footer
  paragraphs, प्रदर्शन numbering clauses in aid titles.
- Chapters charaka.sutra.01-12 already have verse-per-verse Read JSON with
  external verse_id references. Hybrid merge: keep old verses/units/anuvad/
  vyakhya/source_locator; MD group padaccheda/shabdartha/anvaya go to the
  first covered old verse; MD group tika goes inline (single verse) or to a
  shared tika_block (multi-verse group); editorial अध्ययन-टिप्पणी tika
  entries are dropped (Madhava precedent); MD colophon group is appended as
  one kind=colophon verse. MD tables -> study_aids over covered verses.
- Tridosha reference core and existing Notes are not touched (verified by
  git diff scope). Registry entries are added only for the 108 chapters
  that had none; generated loaders are refreshed by `pnpm content:generate`.

Usage: python3 convert-charaka-read.py [--dry-run] [--repo PATH]
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
LABEL_RE = re.compile(
    r"^\*\*(मूल श्लोक|पदच्छेद|अन्वय|शब्दार्थ|श्लोक हिन्दी अनुवाद|"
    r"टीका हिन्दी अनुवाद \(आयुर्वेददीपिका — चक्रपाणि\)|"
    r"eCaraka cross-check note):\*\*\s?(.*)$"
)
SEG_KEY = {
    "मूल श्लोक": "mula",
    "पदच्छेद": "pad",
    "अन्वय": "anvaya",
    "शब्दार्थ": "shab",
    "श्लोक हिन्दी अनुवाद": "hindi",
}
TIKA_LABEL_PREFIX = "टीका हिन्दी अनुवाद"
STHANA_NO = {
    "sutra": 1, "nidana": 2, "vimana": 3, "sharira": 4,
    "indriya": 5, "chikitsa": 6, "kalpa": 7, "siddhi": 8,
}
TIKA_ACTIONS = {"commentary_id": "ayurveda-dipika", "label_hi": "मूल टीका (आयुर्वेददीपिका)", "author": "चक्रपाणिदत्त"}


def dev2ascii(s: str) -> str:
    return s.translate(DEV_DIGITS)


def split_top_level(s: str, sep: str = ";"):
    parts, depth, cur = [], 0, ""
    for ch in s:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == sep and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    return [p.strip() for p in parts if p.strip()]


def parse_shabdartha(seg: str, unparsed: list):
    items = []
    flat = " ".join(seg.split())
    for entry in split_top_level(flat, ";"):
        pada = artha = None
        for sep in (" = ", " — ", " – ", "—", "–"):
            if sep in entry:
                pada, artha = entry.split(sep, 1)
                break
        if pada is None and ": " in entry:
            pada, artha = entry.split(": ", 1)
        if pada is None:
            unparsed.append(entry)
            if "site" in entry or "देखनी चाहिए" in entry:
                continue  # editorial site note inside shabdarath segment: dropped
            if items:
                items[-1]["artha_hi"] = (items[-1]["artha_hi"] + "; " + entry.strip()).strip()
            else:
                items.append({"pada": entry.strip(), "artha_hi": ""})
        else:
            items.append({"pada": pada.strip(), "artha_hi": artha.strip()})
    return items


ANVAYA_FIXES = {"विपाke": "विपाके", "प्रविभाegen": "प्रविभागेन"}


def clean_anvaya(text: str) -> str:
    out = text
    for bad, good in ANVAYA_FIXES.items():
        out = out.replace(bad, good)
    return out

def join_segment(lines):
    paras, cur = [], []
    for ln in lines:
        if ln == "":
            if cur:
                paras.append(" ".join(cur))
                cur = []
        else:
            cur.append(ln.strip())
    if cur:
        paras.append(" ".join(cur))
    return "\n\n".join(paras)


def is_footer_line(s: str) -> bool:
    return s.startswith("समाप्त।") and (
        "इस file में" in s or "अध्याय-अन्त colophon" in s or "★ समूह" in s or "कुल" in s
    )


def clean_aid_title(caption: str, fallback: str) -> str:
    t = re.sub(r"^सारणी\s*[—\-–:]\s*", "", caption or "").strip()
    t = re.sub(r"\([^)]*प्रदर्शन[^)]*\)", "", t)
    t = re.sub(r"\s+", " ", t).strip().strip(";").strip()
    return t or fallback


def parse_heading(heading: str):
    star = "★" in heading
    h = heading.replace("★", "").strip()
    m = re.match(r"॥\s*([^॥]+?)\s*॥\s*(.*)", h)
    if m:
        range_raw = m.group(1).strip()
        title = m.group(2).strip()
    else:
        range_raw = None
        title = h
    label = None
    nums = []
    if range_raw is not None:
        ascii_range = dev2ascii(range_raw).replace("–", "-").replace("—", "-").replace(" ", "")
        label = ascii_range
        for tok in re.findall(r"\d+(?:\.\d+)?", ascii_range):
            nums.append(int(float(tok)))
    return {"star": star, "range_raw": range_raw, "title": title, "label": label, "nums": nums}


def is_colophon_group(group, is_last: bool) -> bool:
    if not is_last:
        return False
    title = group["title"]
    if group["range_raw"] is None:
        return True
    if group["range_raw"] and "समाप्ति" in group["range_raw"]:
        return True
    return (
        title.startswith("अध्याय समाप्ति")
        or title.startswith("अध्याय समाप्त")
        or title == "समाप्ति"
        or title.startswith("colophon")
        or "Adhyaya End" in title
    )


def parse_table_lines(lines):
    rows = []
    for ln in lines:
        cells = [c.strip().replace("eCaraka cross-check note", "टीका-टिप्पणी") for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    if len(rows) < 2:
        return [], []
    header = rows[0]
    data = []
    for r in rows[1:]:
        if all(re.fullmatch(r"—|-+", c) for c in r if c != ""):
            continue
        data.append(r)
    return header, data


def parse_md(path: Path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    groups = []
    cur = None
    seg_key = None
    seg_lines = {}
    caption = None
    table_lines = []
    in_table = False

    def flush_table():
        nonlocal table_lines, in_table
        if table_lines and cur is not None:
            header, data = parse_table_lines(table_lines)
            if header:
                cur["tables"].append({"caption": caption or "", "columns": header, "rows": data})
        table_lines = []
        in_table = False

    def finish_group():
        if cur is None:
            return
        segs = {}
        for k, ls in seg_lines.items():
            segs[k] = join_segment(ls)
        cur["segs"] = segs
        groups.append(cur)

    for raw in lines:
        stripped = raw.strip()
        if raw.startswith("## "):
            flush_table()
            finish_group()
            heading = raw[3:].strip()
            meta = parse_heading(heading)
            cur = {"heading": heading, "tables": [], **meta}
            seg_key = None
            seg_lines = {}
            caption = None
            in_table = False
            continue
        if cur is None:
            continue  # preamble: dropped (URLs extracted separately)
        if raw.startswith("### "):
            flush_table()
            caption = raw[4:].strip()
            seg_key = None
            continue
        if stripped.startswith("|"):
            in_table = True
            table_lines.append(raw)
            continue
        if in_table:
            flush_table()
        if stripped == "":
            if seg_key:
                seg_lines.setdefault(seg_key, []).append("")
            continue
        m = LABEL_RE.match(stripped)
        if m:
            label, rest = m.group(1), m.group(2).strip()
            if label.startswith(TIKA_LABEL_PREFIX):
                seg_key = "tika"
            elif label in SEG_KEY:
                seg_key = SEG_KEY[label]
            else:
                seg_key = "drop"  # eCaraka cross-check note
            seg_lines.setdefault(seg_key, [])
            if rest:
                seg_lines[seg_key].append(rest)
            continue
        if seg_key and seg_key != "drop":
            if is_footer_line(stripped):
                continue
            seg_lines.setdefault(seg_key, []).append(stripped)
    flush_table()
    finish_group()
    for i, g in enumerate(groups):
        g["index"] = i + 1
        g["is_colophon"] = is_colophon_group(g, i == len(groups) - 1)
    urls = {
        "samhitalaya": None,
        "echaraka": None,
    }
    mh = re.search(r"https://samhitalay\.ayupedia\.org/CS/\d+/\d+/1", text)
    if mh:
        urls["samhitalaya"] = mh.group(0)
    me = re.search(r"https://[^\s)]*eCaraka[^\s)]*", text)
    if me:
        urls["echaraka"] = me.group(0).rstrip("।")
    return {"groups": groups, "urls": urls, "text": text}


def tika_is_absence(text: str) -> bool:
    t = text.strip()
    if not t:
        return True
    if len(t) <= 140 and (
        "उपलब्ध नहीं" in t or "नहीं मिलती" in t or "अनुपलब्ध" in t or "टीका नहीं" in t
    ):
        return True
    return False


def make_tika(text: str):
    return [{**TIKA_ACTIONS, "text_hi": text.strip()}]


def completeness_for(verses):
    with_anuvad = sum(1 for v in verses if v.get("anuvad_hi"))
    if verses and with_anuvad == 0:
        return "outline"
    if verses and with_anuvad / len(verses) >= 0.9:
        return "full"
    return "partial"


def build_new_chapter(cid, dir_name, chap_no, struct_ch, division, parsed, report):
    groups = parsed["groups"]
    verses = []
    units = []
    aids = []
    for g in groups:
        i = g["index"]
        vid = f"{cid}.{i:03d}"
        segs = g["segs"]
        title = g["title"].strip() or struct_ch.get("sa", "")
        if g["is_colophon"]:
            title = re.sub(r"^Adhyaya End\s*[—\-–:]\s*(colophon\s*[—\-–:]\s*)?", "", title).strip() or "अध्याय समाप्ति"
        verse = {
            "verse_id": vid,
            "label": g["label"] if g["label"] is not None else "समाप्ति",
            "kind": "colophon" if g["is_colophon"] else "verse",
            "section_hi": title,
            "sanskrit": segs.get("mula", ""),
            "tier": "important" if g["star"] else "unimportant",
        }
        if segs.get("pad"):
            verse["padaccheda_sa"] = segs["pad"]
        if segs.get("anvaya"):
            verse["anvaya_sa"] = clean_anvaya(segs["anvaya"])
        if segs.get("shab"):
            verse["shabdartha"] = parse_shabdartha(segs["shab"], report["unparsed_shabdartha"])
        if segs.get("hindi"):
            verse["anuvad_hi"] = segs["hindi"]
        tika_text = segs.get("tika", "")
        if tika_text and not tika_is_absence(tika_text):
            verse["tika"] = make_tika(tika_text)
        elif tika_text:
            report["absence_tika"].append((cid, i, tika_text[:120]))
        sthana_no = STHANA_NO[dir_name]
        verse["source_locator"] = f"Charaka Samhita, {division['title']['sa']}, {chap_no}, verse {verse['label']}"
        verses.append(verse)
        units.append({
            "unit_id": f"{cid}.unit-{i:02d}" if i < 100 else f"{cid}.unit-{i:03d}",
            "title_hi": title,
            "range": verse["label"],
            "verse_ids": [vid],
        })
        for j, tab in enumerate(g["tables"], 1):
            aids.append({
                "aid_id": f"{cid}.aid-{len(aids)+1:02d}" if len(aids) < 99 else f"{cid}.aid-{len(aids)+1:03d}",
                "type": "comparison_table",
                "title_hi": clean_aid_title(tab["caption"], f"{title} — सारांश तालिका"),
                "columns": tab["columns"],
                "rows": tab["rows"],
                "verse_ids": [vid],
            })
    sources = []
    if parsed["urls"]["samhitalaya"]:
        sources.append({"name": "Samhitalaya — Charaka Samhita", "url": parsed["urls"]["samhitalaya"], "role": "पदच्छेद, शब्दार्थ, हिन्दी अनुवाद और टीका हिन्दी"})
    if parsed["urls"]["echaraka"]:
        sources.append({"name": "eCharaka — Charaka Samhita", "url": parsed["urls"]["echaraka"], "role": "मूल श्लोक (Samhitalaya से सत्यापित)"})
    doc = {
        "schema_version": 1,
        "content_id": cid,
        "kind": "samhita_chapter",
        "text_id": "charaka",
        "text_title_hi": "चरकसंहिता",
        "section_id": division["id"],
        "section_title_hi": division["title"]["sa"],
        "chapter_no": chap_no,
        "title_hi": f"{struct_ch['sa']} अध्याय",
        "title_sa": struct_ch["sa"],
        "title_en": struct_ch.get("iast"),
        "completeness": completeness_for(verses),
        "academic_only": True,
        "sources": sources,
        "units": units,
        "verses": verses,
    }
    if doc["title_en"] is None:
        del doc["title_en"]
    if aids:
        doc["study_aids"] = aids
    return doc


def old_base_num(label: str):
    s = re.sub(r"\s*\(संपादकीय\)\s*", "", label)
    if "." in s:
        tail = s.split(".", 1)[1]
        m = re.search(r"\d+", tail)
        return int(m.group()) if m else None
    m = re.search(r"\d+", s)
    return int(m.group()) if m else None


def is_editorial_tika_entry(t):
    return (
        t.get("commentary_id") == "aaptakosha-note"
        or "अध्ययन-टिप्पणी" in (t.get("label_hi") or "")
        or "अध्ययन टिप्पणी" in (t.get("label_hi") or "")
    )


def merge_hybrid(doc, cid, parsed, report):
    groups = parsed["groups"]
    verses = doc["verses"]
    by_id = {v["verse_id"]: v for v in verses}
    # idempotence guards for a rerun over an already-merged file
    verses[:] = [v for v in verses if not v["verse_id"].endswith(".colophon-01")]
    by_id = {v["verse_id"]: v for v in verses}
    if doc.get("tika_blocks"):
        doc["tika_blocks"] = [
            b for b in doc["tika_blocks"]
            if not any(e.get("commentary_id") == "ayurveda-dipika" for e in b.get("entries", []))
        ]
        if not doc["tika_blocks"]:
            del doc["tika_blocks"]
    dropped_editorial = 0
    for v in verses:
        if v.get("tika"):
            kept = []
            for t in v["tika"]:
                if is_editorial_tika_entry(t) or t.get("commentary_id") == "ayurveda-dipika":
                    dropped_editorial += 1
                else:
                    kept.append(t)
            if kept:
                v["tika"] = kept
            else:
                v.pop("tika", None)
    report["hybrid_editorial_tika_dropped"] = report.get("hybrid_editorial_tika_dropped", 0) + dropped_editorial

    aids = list(doc.get("study_aids", []))
    # drop aids previously generated by this converter (comparison_table with our aid prefix) on rerun
    aids = [a for a in aids if not str(a.get("aid_id", "")).startswith(cid + ".aid-")] if aids else []
    blocks = list(doc.get("tika_blocks", []))
    covered_any = set()
    last_covered_ids = []
    for g in groups:
        segs = g["segs"]
        if g["is_colophon"]:
            report["hybrid_colophon_groups"] = report.get("hybrid_colophon_groups", 0) + 1
            title = re.sub(r"^Adhyaya End\s*[—\-–:]\s*(colophon\s*[—\-–:]\s*)?", "", g["title"]).strip() or "अध्याय समाप्ति"
            verse = {
                "verse_id": f"{cid}.colophon-01",
                "label": "समाप्ति",
                "kind": "colophon",
                "section_hi": title,
                "sanskrit": segs.get("mula", ""),
                "tier": "unimportant",
            }
            if segs.get("pad"):
                verse["padaccheda_sa"] = segs["pad"]
            if segs.get("anvaya"):
                verse["anvaya_sa"] = clean_anvaya(segs["anvaya"])
            if segs.get("shab"):
                verse["shabdartha"] = parse_shabdartha(segs["shab"], report["unparsed_shabdartha"])
            if segs.get("hindi"):
                verse["anuvad_hi"] = segs["hindi"]
            tika_text = segs.get("tika", "")
            if tika_text and not tika_is_absence(tika_text):
                verse["tika"] = make_tika(tika_text)
            verses.append(verse)
            by_id[verse["verse_id"]] = verse
            covered_any.add(verse["verse_id"])
            continue
        if not g["nums"]:
            report["hybrid_uncovered"].append((cid, g["heading"][:120], "no-numeric-range"))
            continue
        lo, hi = min(g["nums"]), max(g["nums"])
        covered = [v for v in doc["verses"] if not v["verse_id"].endswith(".colophon-01") and (old_base_num(v.get("label", "")) or -1) >= lo and (old_base_num(v.get("label", "")) or -1) <= hi]
        if not covered:
            report["hybrid_uncovered"].append((cid, g["heading"][:120], f"range {lo}-{hi} no old verse"))
            continue
        covered_ids = [v["verse_id"] for v in covered]
        covered_any.update(covered_ids)
        last_covered_ids = covered_ids
        first = covered[0]
        if segs.get("pad"):
            first["padaccheda_sa"] = segs["pad"]
        if segs.get("shab"):
            first["shabdartha"] = parse_shabdartha(segs["shab"], report["unparsed_shabdartha"])
        if segs.get("anvaya"):
            first["anvaya_sa"] = clean_anvaya(segs["anvaya"])
        if "tier" not in first:
            first["tier"] = "important" if g["star"] else "unimportant"
        tika_text = segs.get("tika", "")
        if tika_text and not tika_is_absence(tika_text):
            if len(covered) == 1:
                first.setdefault("tika", []).append(make_tika(tika_text)[0])
            else:
                blocks.append({
                    "block_id": f"{cid}.tika-{len(blocks)+1:02d}" if len(blocks) < 99 else f"{cid}.tika-{len(blocks)+1:03d}",
                    "entries": make_tika(tika_text),
                    "verse_ids": covered_ids,
                })
        elif tika_text:
            report["absence_tika"].append((cid, g["index"], tika_text[:120]))
        for tab in g["tables"]:
            aids.append({
                "aid_id": f"{cid}.aid-{len(aids)+1:02d}" if len(aids) < 99 else f"{cid}.aid-{len(aids)+1:03d}",
                "type": "comparison_table",
                "title_hi": clean_aid_title(tab["caption"], f"{g['title'].strip()} — सारांश तालिका"),
                "columns": tab["columns"],
                "rows": tab["rows"],
                "verse_ids": list(covered_ids),
            })
    report["hybrid_old_verses_total"] = report.get("hybrid_old_verses_total", 0) + len(doc["verses"])
    report["hybrid_old_verses_covered"] = report.get("hybrid_old_verses_covered", 0) + len(covered_any)
    if blocks:
        doc["tika_blocks"] = blocks
    elif "tika_blocks" in doc:
        del doc["tika_blocks"]
    if aids:
        doc["study_aids"] = aids
    elif "study_aids" in doc:
        del doc["study_aids"]
    doc.pop("editorial_notes", None)
    return doc


def stem_token(tok: str) -> str:
    t = tok.lower()
    for a, b in [("ā", "a"), ("ī", "i"), ("ū", "u"), ("ṛ", "r"), ("ṝ", "r"), ("ḷ", "l"),
                 ("ṭ", "t"), ("ḍ", "d"), ("ṇ", "n"), ("ś", "s"), ("ṣ", "s"), ("ḥ", "h"), ("ṃ", "m")]:
        t = t.replace(a, b)
    if t.endswith("m"):
        t = t[:-1]
    return t


def collect_checks(doc, report):
    verses = doc.get("verses", [])
    # duplicate sanskrit (validator rule: normalized, len>=16)
    seen = {}
    for v in verses:
        if not (v.get("sanskrit") or "").strip():
            report["empty_sanskrit"].append((doc["content_id"], v["verse_id"]))
        if not (v.get("anuvad_hi") or "").strip():
            report["empty_anuvad"].append((doc["content_id"], v["verse_id"]))
        key = " ".join((v.get("sanskrit") or "").split())
        if len(key) >= 16:
            if key in seen:
                report["duplicate_sanskrit"].append((doc["content_id"], v["verse_id"], key[:80]))
            seen[key] = v["verse_id"]
    # foreign Latin in padaccheda / anvaya / shabdartha pada, validator-style exemption
    for v in verses:
        retained_src = " ".join([
            v.get("sanskrit") or "", v.get("anuvad_hi") or "", v.get("bhavartha_hi") or "",
            " ".join(t.get("text_hi", "") for t in v.get("tika", [])),
        ])
        retained = {stem_token(w) for w in re.findall(r"[A-Za-z][A-Za-z\-']*", retained_src)}
        fields = {}
        if v.get("padaccheda_sa"):
            fields["padaccheda_sa"] = v["padaccheda_sa"]
        if v.get("anvaya_sa"):
            fields["anvaya_sa"] = v["anvaya_sa"]
        for item in v.get("shabdartha", []) or []:
            fields.setdefault("shabdartha", "")
            fields["shabdartha"] += " " + (item.get("pada") or "")
        for fname, ftext in fields.items():
            for tok in re.findall(r"[A-Za-z][A-Za-z\-']*", ftext):
                if stem_token(tok) not in retained:
                    report["latin_foreign"][(doc["content_id"], v["verse_id"], fname, tok)] += 1


ORDER = ["sutra", "nidana", "vimana", "sharira", "indriya", "chikitsa", "kalpa", "siddhi"]
SA2_DIRS = {"sutra", "nidana", "vimana", "sharira", "indriya"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--repo", default=".")
    args = ap.parse_args()
    repo = Path(args.repo).resolve()
    md_root = repo / "docs/charaka-samhitalaya-notes"
    data_dir = repo / "packages/content/data"
    charaka_dir = data_dir / "samhita/charaka"
    struct = json.loads((repo / "packages/content/structure/charaka.json").read_text(encoding="utf-8"))
    divisions = {d["id"]: d for d in struct["divisions"]}
    struct_chapters = {}
    for d in struct["divisions"]:
        for ch in d["chapters"]:
            struct_chapters[ch["id"]] = (d, ch)

    report = {
        "unparsed_shabdartha": [],
        "absence_tika": [],
        "duplicate_sanskrit": [],
        "empty_sanskrit": [],
        "empty_anuvad": [],
        "latin_foreign": Counter(),
        "hybrid_uncovered": [],
        "hybrid_editorial_tika_dropped": 0,
        "hybrid_colophon_groups": 0,
        "hybrid_old_verses_total": 0,
        "hybrid_old_verses_covered": 0,
        "new_chapters": 0,
        "hybrid_chapters": 0,
        "total_verses_new": 0,
        "total_aids": 0,
        "total_blocks": 0,
    }

    files = {}
    for f in md_root.rglob("*.md"):
        m = re.match(r"charaka_([a-z]+)(\d+)_.+_samhitalaya_final\.md$", f.name)
        if m:
            files[(m.group(1), int(m.group(2)))] = f
    if len(files) != 120:
        print(f"ERROR expected 120 md files, found {len(files)}", file=sys.stderr)
        return 2

    new_docs = {}
    for dir_name in ORDER:
        for chap_no in range(1, 31):
            key = (dir_name, chap_no)
            if key not in files:
                continue
            seg = dir_name
            cid = f"charaka.{seg}.{chap_no:02d}"
            division, struct_ch = struct_chapters[cid]
            parsed = parse_md(files[key])
            existing_path = charaka_dir / f"{cid}.json"
            hybrid_ids = {f"charaka.sutra.{n:02d}" for n in range(1, 13)}
            if cid in hybrid_ids and existing_path.exists():
                doc = json.loads(existing_path.read_text(encoding="utf-8"))
                merge_hybrid(doc, cid, parsed, report)
                report["hybrid_chapters"] += 1
            else:
                doc = build_new_chapter(cid, dir_name, chap_no, struct_ch, division, parsed, report)
                new_docs[cid] = doc
                report["new_chapters"] += 1
                report["total_verses_new"] += len(doc["verses"])
            report["total_aids"] += len(doc.get("study_aids", []))
            report["total_blocks"] += len(doc.get("tika_blocks", []))
            collect_checks(doc, report)
            if not args.dry_run:
                existing_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                if cid in new_docs:
                    prov = {
                        "content_id": cid,
                        "legacy_path": f"docs/charaka-samhitalaya-notes/{dir_name}/{files[key].name}",
                        "legacy_fields": {
                            "verse_count": len(doc["verses"]),
                            "language_policy": "Hindi-only explanatory layer; Sanskrit original retained separately",
                            "recitation_policy": "NCISM-starred groups marked important; anvaya only on starred groups",
                        },
                    }
                    prov_path = data_dir / "provenance" / f"{cid}.json"
                    prov_path.write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if not args.dry_run and new_docs:
        registry_path = data_dir / "registry.json"
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
        entries = registry["entries"]
        by_id = {e["content_id"]: e for e in entries}
        next_order = max(e.get("order", 0) for e in entries) + 1
        added = 0
        for dir_name in ORDER:
            for chap_no in range(1, 31):
                cid = f"charaka.{dir_name}.{chap_no:02d}"
                if cid not in new_docs or cid in by_id:
                    continue
                doc = new_docs[cid]
                entry = {
                    "content_id": cid,
                    "kind": "samhita_chapter",
                    "path": f"samhita/charaka/{cid}.json",
                    "title_hi": doc["title_hi"],
                }
                if doc.get("title_en"):
                    entry["title_en"] = doc["title_en"]
                entry.update({
                    "text_id": "charaka",
                    "section_id": doc["section_id"],
                    "chapter_no": chap_no,
                })
                if dir_name in SA2_DIRS:
                    entry["subject_ids"] = ["AyUG-SA2"]
                entry.update({
                    "completeness": doc["completeness"],
                    "provenance_path": f"provenance/{cid}.json",
                    "order": next_order,
                })
                next_order += 1
                entries.append(entry)
                added += 1
        entries.sort(key=lambda e: (e.get("order", 0), e["content_id"]))
        registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"registry: added {added} entries, total {len(entries)}")

    print(f"dry_run={args.dry_run}")
    print(f"hybrid_chapters={report['hybrid_chapters']} new_chapters={report['new_chapters']}")
    print(f"total_verses_new={report['total_verses_new']} total_aids={report['total_aids']} total_blocks={report['total_blocks']}")
    print(f"hybrid_editorial_tika_dropped={report['hybrid_editorial_tika_dropped']} hybrid_colophon_groups={report['hybrid_colophon_groups']}")
    print(f"hybrid_old_verses_covered={report['hybrid_old_verses_covered']}/{report['hybrid_old_verses_total']}")
    print(f"unparsed_shabdartha={len(report['unparsed_shabdartha'])}")
    for u in report["unparsed_shabdartha"][:10]:
        print("  unparsed:", u[:160])
    print(f"absence_tika={len(report['absence_tika'])}")
    for a in report["absence_tika"][:10]:
        print("  absence:", a)
    print(f"empty_sanskrit={len(report['empty_sanskrit'])} empty_anuvad={len(report['empty_anuvad'])}")
    for d in report["empty_sanskrit"][:10]:
        print("  empty-sa:", d)
    for d in report["empty_anuvad"][:10]:
        print("  empty-anuvad:", d)
    print(f"duplicate_sanskrit={len(report['duplicate_sanskrit'])}")
    for d in report["duplicate_sanskrit"][:10]:
        print("  dup:", d)
    print(f"hybrid_uncovered={len(report['hybrid_uncovered'])}")
    for h in report["hybrid_uncovered"][:20]:
        print("  uncovered:", h)
    print(f"latin_foreign_tokens={len(report['latin_foreign'])}")
    for k, c in report["latin_foreign"].most_common(25):
        print("  latin:", c, k)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
