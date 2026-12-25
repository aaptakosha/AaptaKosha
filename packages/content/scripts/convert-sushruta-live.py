#!/usr/bin/env python3
"""Convert the 186 reviewed Sushruta Samhita draft markdown files into the
live SamhitaChapter JSON files under packages/content/data/samhita/sushruta/
(the web/app Read section), plus registry entries.

Input drafts live outside the repo in ../sushruta_samhitalaya/
(sushruta_<sthana><no>_*_samhitalaya_final.md), as reviewed by Aanand in
Dec 2026. Format conversion only: mula shloka, descriptive display titles,
star tiers (important = starred, anvaya only there), running-line
padaccheda, point-wise shabdartha, shloka Hindi anuvaad and Dalhana tika
Hindi anuvaad are preserved from the drafts. The drafts' internal audit
header, Tippani sections and per-display eSushruta cross-check notes are
NOT carried into the live JSON. Chapter tables become study_aids
(comparison_table), following convert-sharangadhara-live.py.

One draft defect is repaired: Sushruta Sutra 45 has two displays both
labelled 179 whose mula field is the same combined string containing both
half-verses (prasanna-sura and akshiki-sura), while each display's
padaccheda/anvaya/hindi/tika covers only its own half. Each display keeps
its own half of that mula string; no text is invented.

Run from the repo root:  python3 packages/content/scripts/convert-sushruta-live.py
"""
import json
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parents[3]
MD_ROOT = REPO.parent / "sushruta_samhitalaya"
JSON_ROOT = REPO / "packages" / "content" / "data" / "samhita" / "sushruta"
REGISTRY = REPO / "packages" / "content" / "data" / "registry.json"
STRUCTURE = REPO / "packages" / "content" / "structure" / "sushruta.json"

# filename prefix -> (section_id, Samhitalaya sthana digit)
PREFIX = {
    "sutra": ("sutrasthana", 1),
    "nidana": ("nidanasthana", 2),
    "sharira": ("sharirasthana", 3),
    "chikitsa": ("chikitsasthana", 4),
    "kalpa": ("kalpasthana", 5),
    "uttara": ("uttaratantra", 6),
}
DEV2AR = str.maketrans("०१२३४५६७८९", "0123456789")
FIELD_RE = re.compile(
    r"^\*\*(मूल श्लोक:|पदच्छेद:|अन्वय:|शब्दार्थ:|श्लोक हिन्दी अनुवाद:|"
    r"टीका हिन्दी अनुवाद[^*]*:|eSushruta cross-check note[^*]*:)\*\*\s?(.*)$"
)
FIELD_KEY = {
    "मूल श्लोक:": "mula",
    "पदच्छेद:": "pada",
    "अन्वय:": "anvaya",
    "शब्दार्थ:": "shabda",
    "श्लोक हिन्दी अनुवाद:": "hindi",
}
EDITORIAL_NOTES = [
    "मूल श्लोक eSushruta से लिया गया है और Samhitalaya से सत्यापित है; जहाँ दोनों पाठों में भेद है, वहाँ eSushruta का रूप रखा गया है।",
    "पदच्छेद, श्लोक-हिन्दी-अनुवाद और टीका-हिन्दी-अनुवाद Samhitalaya पर आधारित हैं; टीका-स्तर निबन्धसङ्ग्रह (डल्हण) की मूल टीका का हिन्दी अनुवाद है। महत्त्व-चिह्न (★) NCISM-विषय-आधारित सम्पादकीय चयन है।",
]

stats = {"chapters": 0, "verses": 0, "important": 0, "colophons": 0,
         "tika": 0, "tika_blocks": 0, "tables": 0, "shabdartha": 0,
         "shab_noeq_appended": 0, "shab_selfgloss": 0}
warnings = []


def collapse(lines):
    return re.sub(r"\s+", " ", " ".join(x.strip() for x in lines if x.strip())).strip()


def join_paragraphs(seg_lines):
    paras, cur = [], []
    for line in seg_lines:
        s = line.strip()
        if s.startswith("- "):
            s = s[2:].strip()
        if s:
            cur.append(s)
        elif cur:
            paras.append(" ".join(cur))
            cur = []
    if cur:
        paras.append(" ".join(cur))
    return "\n\n".join(paras)


def split_semicolons(text):
    frags, depth, cur = [], 0, ""
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch == ";" and depth == 0:
            frags.append(cur.strip())
            cur = ""
        else:
            cur += ch
    frags.append(cur.strip())
    return [f for f in frags if f] or [text]


def parse_shabdartha(seg_lines):
    items = []
    bullet_mode = any(x.strip().startswith("- ") for x in seg_lines)
    for line in seg_lines:
        s = line.strip()
        if not s:
            continue
        if bullet_mode and s.startswith("- "):
            items.append(s[2:].strip())
        elif bullet_mode and items:
            items[-1] += " " + s
        elif bullet_mode:
            items.append(s)
        else:
            items.append(s)
    frags = items if bullet_mode else split_semicolons(" ".join(items))
    entries = []
    for frag in frags:
        frag = frag.strip().strip(";").strip()
        if not frag:
            continue
        m = re.split(r"\s=\s", frag, maxsplit=1)
        if len(m) == 1:
            m = re.split(r"\s—\s", frag, maxsplit=1)
        if len(m) == 2:
            pada, artha = m[0].strip(), m[1].strip()
        elif entries:
            entries[-1]["artha_hi"] += "; " + frag
            stats["shab_noeq_appended"] += 1
            continue
        else:
            bits = frag.split(None, 1)
            pada, artha = bits[0], (bits[1] if len(bits) > 1 else bits[0])
        pada = pada.strip().rstrip(":").strip()
        artha = artha.strip()
        if not pada or not artha:
            continue
        if pada == artha:
            stats["shab_selfgloss"] += 1
        entries.append({"pada": pada, "artha_hi": artha})
    return entries


def parse_table_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def clean_table_title(raw):
    raw = raw.strip()
    raw = re.split(r"\s*\(", raw)[0].strip().rstrip("—-").strip()
    return raw


def parse_display_body(body):
    """Return (segments dict, tables list of (title, header, rows))."""
    segments = {}
    tables = []
    pending_title = None
    current = None
    lines = body.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("### "):
            pending_title = clean_table_title(s[4:])
            i += 1
            continue
        if s.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = [parse_table_row(r) for r in block]
            if len(rows) >= 2 and all(re.fullmatch(r":?-{2,}:?", c or "-") for c in rows[1]):
                header, data = rows[0], rows[2:]
            else:
                header, data = rows[0], rows[1:]
            norm = []
            for r in data:
                if len(r) < len(header):
                    r = r + [""] * (len(header) - len(r))
                elif len(r) > len(header):
                    r = r[:len(header) - 1] + [" | ".join(r[len(header) - 1:])]
                norm.append(r)
            tables.append((pending_title, header, norm))
            pending_title = None
            continue
        m = FIELD_RE.match(s)
        if m:
            label, rest = m.group(1), m.group(2)
            if label.startswith("टीका"):
                current = "tika"
            elif label.startswith("eSushruta"):
                current = "cross"
            else:
                current = FIELD_KEY[label]
            segments[current] = [rest] if rest.strip() else []
            i += 1
            continue
        if current is None:
            if s:
                warnings.append(f"stray line before fields: {s[:80]!r}")
            i += 1
            continue
        segments[current].append(line)
        i += 1
    return segments, tables


def tika_entry(text):
    return {"commentary_id": "dalhana",
            "label_hi": "टीका (निबन्धसङ्ग्रह — डल्हण)",
            "author": "डल्हण",
            "edition": "निबन्धसङ्ग्रह",
            "text_hi": text}


def split_179(cid, title, sanskrit, seen):
    """Sutra 45 displays 179a/179b share one combined mula string in the
    draft; each keeps only its own half (see module docstring)."""
    if cid != "sushruta.sutra.45":
        return sanskrit
    marker = "।।१७९।।"
    if title == "प्रसन्ना सुरा गुण" and marker in sanskrit:
        return sanskrit.split(marker)[0] + marker
    if title == "आक्षिकी सुरा गुण" and marker in sanskrit:
        return marker.join(sanskrit.split(marker)[1:]).strip()
    return sanskrit


def convert_chapter(md_path, cid, section_id, section_title_hi, chapter_no,
                    title_sa, title_en, ss_digit):
    text = md_path.read_text()
    parts = re.split(r"(?m)^(## .*)$", text)
    preamble = parts[0]
    h1 = preamble.splitlines()[0] if preamble.splitlines() else ""
    if section_title_hi not in h1:
        warnings.append(f"{cid}: H1 sthana mismatch: {h1!r}")
    url_m = re.search(r"https://sushrutaproject\.github\.io/eTexts/eSushruta/[A-Za-z0-9\-/]+", preamble)
    esushruta_url = url_m.group(0).rstrip("/.,;)।") if url_m else ""
    if not esushruta_url:
        warnings.append(f"{cid}: no eSushruta URL in preamble")
    ss_m = re.search(r"SS/(\d+)/(\d+)", preamble)
    if not ss_m or (int(ss_m.group(1)), int(ss_m.group(2))) != (ss_digit, chapter_no):
        warnings.append(f"{cid}: Samhitalaya SS ref mismatch: {ss_m.groups() if ss_m else None}")

    title_hi = title_sa if title_sa.endswith("अध्याय") else f"{title_sa} अध्याय"
    verses, aids = [], []
    seen_sanskrit = {}
    for i in range(1, len(parts), 2):
        heading = parts[i][3:].strip()
        body = parts[i + 1] if i + 1 < len(parts) else ""
        hm = re.match(r"^॥\s*(.+?)\s*॥\s*(.*)$", heading)
        if not hm:
            raise AssertionError(f"{cid}: unhandled heading {heading!r}")
        inner, titlepart = hm.group(1).strip(), hm.group(2).strip()
        star = "★" in titlepart
        title = re.sub(r"\s+", " ", titlepart.replace("★", "").strip())
        is_colo = "समाप्त" in inner
        n = len(verses) + 1
        vid = f"{cid}.d{n:02d}"
        if is_colo:
            label, kind = inner, "colophon"
            stats["colophons"] += 1
        else:
            label, kind = inner.translate(DEV2AR).replace(" ", ""), "verse"
        tier = "important" if star else "unimportant"
        if star:
            stats["important"] += 1

        segments, tables = parse_display_body(body)
        sanskrit = collapse(segments.get("mula", []))
        sanskrit = split_179(cid, title, sanskrit, seen_sanskrit)
        key = " ".join(sanskrit.split())
        if len(key) >= 16 and key in seen_sanskrit:
            warnings.append(f"{vid}: duplicate sanskrit of {seen_sanskrit[key]}")
        seen_sanskrit[key] = vid
        padaccheda = collapse(segments.get("pada", []))
        anvaya = collapse(segments.get("anvaya", []))
        entries = parse_shabdartha(segments.get("shabda", []))
        stats["shabdartha"] += len(entries)
        hindi = join_paragraphs(segments.get("hindi", []))
        tika_text = join_paragraphs(segments.get("tika", []))

        if tier == "important" and (not padaccheda or not entries or not hindi):
            warnings.append(f"{vid}: important but pada={bool(padaccheda)} shab={len(entries)} hindi={bool(hindi)}")
        if not hindi:
            warnings.append(f"{vid}: empty hindi segment")
        if star and not anvaya:
            warnings.append(f"{vid}: starred but no anvaya")
        if not star and anvaya:
            warnings.append(f"{vid}: anvaya on unstarred display")

        v = {"verse_id": vid, "label": label, "kind": kind}
        if title:
            v["section_hi"] = title
        v["sanskrit"] = sanskrit
        if hindi:
            v["anuvad_hi"] = hindi
        v["tier"] = tier
        if padaccheda:
            v["padaccheda_sa"] = padaccheda
        if anvaya:
            v["anvaya_sa"] = anvaya
        if entries:
            v["shabdartha"] = entries
        if tika_text:
            v["tika"] = [tika_entry(tika_text)]
            stats["tika"] += 1
        verses.append(v)
        stats["verses"] += 1

        for t_title, cols, rows in tables:
            aid_title = t_title or f"{title} — सारांश तालिका"
            aids.append({"aid_id": f"{cid}.aid-{len(aids)+1:02d}",
                         "type": "comparison_table", "title_hi": aid_title,
                         "columns": cols, "rows": rows, "verse_ids": [vid]})
            stats["tables"] += 1

    # Units: consecutive display groups of at most 6 (reader TOC/pagination).
    units = []
    for start in range(0, len(verses), 6):
        chunk = verses[start:start + 6]
        unit = {"unit_id": f"{cid}.unit-{len(units)+1:02d}",
                "title_hi": chunk[0].get("section_hi") or cid,
                "verse_ids": [v["verse_id"] for v in chunk]}
        nums = []
        for v in chunk:
            m = re.match(r"(\d+)", v["label"])
            if m:
                nums.append(int(m.group(1)))
        if nums:
            unit["range"] = str(nums[0]) if nums[0] == nums[-1] else f"{nums[0]}–{nums[-1]}"
            unit = {"unit_id": unit["unit_id"], "title_hi": unit["title_hi"],
                    "range": unit["range"], "verse_ids": unit["verse_ids"]}
        units.append(unit)

    # A tika text repeated verbatim on >=4 verses becomes one shared block.
    tika_blocks = []
    by_text = {}
    for v in verses:
        for tk in v.get("tika", []):
            by_text.setdefault(tk["text_hi"], []).append(v)
    for text_hi, group in by_text.items():
        if len(group) < 4:
            continue
        nums = [int(re.match(r"(\d+)", v["label"]).group(1))
                for v in group if re.match(r"(\d+)", v["label"])]
        block = {"block_id": f"t{len(tika_blocks) + 1:02d}"}
        if nums:
            block["range"] = f"{nums[0]}–{nums[-1]}" if nums[0] != nums[-1] else str(nums[0])
        if group[0].get("section_hi"):
            block["title_hi"] = group[0]["section_hi"]
        block["entries"] = [tika_entry(text_hi)]
        block["verse_ids"] = [v["verse_id"] for v in group]
        tika_blocks.append(block)
        stats["tika_blocks"] += 1
        for v in group:
            v.pop("tika", None)
            stats["tika"] -= 1

    doc = {
        "schema_version": 1,
        "content_id": cid,
        "kind": "samhita_chapter",
        "text_id": "sushruta",
        "text_title_hi": "सुश्रुतसंहिता",
        "section_id": section_id,
        "section_title_hi": section_title_hi,
        "chapter_no": chapter_no,
        "title_hi": title_hi,
        "title_sa": title_sa,
        "title_en": title_en,
        "completeness": "full",
        "academic_only": True,
        "sources": [
            {"name": "eSushruta — Sushruta Samhita (mula patha)", "url": esushruta_url,
             "role": "मूल श्लोक का स्रोत (Devanagari रूपान्तरण सहित)"},
            {"name": f"Samhitalaya — SS/{ss_digit}/{chapter_no}",
             "url": "https://samhitalay.ayupedia.org/",
             "role": "पदच्छेद, हिन्दी अनुवाद और टीका-हिन्दी का स्रोत; मूल-पाठ मिलान सहित"},
        ],
        "editorial_notes": EDITORIAL_NOTES,
        "units": units,
        "verses": verses,
    }
    if tika_blocks:
        doc["tika_blocks"] = tika_blocks
    if aids:
        doc["study_aids"] = aids
    (JSON_ROOT / f"{cid}.json").parent.mkdir(parents=True, exist_ok=True)
    (JSON_ROOT / f"{cid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    stats["chapters"] += 1
    return doc


def update_registry(docs):
    reg = json.loads(REGISTRY.read_text())
    entries = reg["entries"]
    by_id = {e["content_id"]: e for e in entries}
    next_order = max(e["order"] for e in entries) + 1
    for cid in sorted(docs, key=lambda c: (docs[c]["_global"],)):
        doc = docs[cid]
        old = by_id.get(cid)
        if old:
            order = old["order"]
        else:
            order = next_order
            next_order += 1
        new = {
            "content_id": cid,
            "kind": "samhita_chapter",
            "path": f"samhita/sushruta/{cid}.json",
            "title_hi": doc["title_hi"],
            "title_en": f"{doc['title_en']} Adhyaya",
            "text_id": "sushruta",
            "section_id": doc["section_id"],
            "chapter_no": doc["chapter_no"],
            "completeness": "full",
        }
        if old and old.get("provenance_path"):
            new["provenance_path"] = old["provenance_path"]
        new["order"] = order
        if old:
            idx = entries.index(old)
            entries[idx] = new
        else:
            entries.append(new)
        by_id[cid] = new
    REGISTRY.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")

    # Refresh the one existing provenance file (sutra.01 was partial/pending).
    prov_path = REPO / "packages/content/data/provenance/sushruta.sutra.01.json"
    if prov_path.exists():
        srcs = docs["sushruta.sutra.01"]["sources"]
        prov = {
            "content_id": "sushruta.sutra.01",
            "status": "complete",
            "sources": [{"name": s["name"], "url": s["url"]} for s in srcs],
            "note": ("Full chapter converted Dec 2026: mula shloka from eSushruta verified "
                     "against Samhitalaya (SS/1/1); padaccheda, shloka Hindi anuvaad and "
                     "Dalhana Nibandhasangraha tika Hindi anuvaad from Samhitalaya."),
        }
        prov_path.write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n")


def main():
    structure = json.loads(STRUCTURE.read_text())
    wanted = {}
    global_no = 0
    for div in structure["divisions"]:
        for ch in div["chapters"]:
            global_no += 1
            wanted[ch["id"]] = {
                "section_id": div["id"],
                "section_title_hi": div["title"]["sa"],
                "chapter_no": ch["no"],
                "title_sa": ch["sa"],
                "title_en": ch["iast"],
                "global": global_no,
            }
    files = {}
    for f in sorted(MD_ROOT.glob("*_final.md")):
        m = re.match(r"sushruta_(sutra|nidana|sharira|chikitsa|kalpa|uttara)(\d+)_.*_final\.md$", f.name)
        if not m:
            continue
        section_id, ss_digit = PREFIX[m.group(1)]
        num = int(m.group(2))
        cid = next((c for c, w in wanted.items()
                    if w["section_id"] == section_id and w["chapter_no"] == num), None)
        assert cid, f.name
        assert cid not in files, f"duplicate draft for {cid}"
        files[cid] = (f, ss_digit)
    missing = sorted(set(wanted) - set(files))
    extra = sorted(set(files) - set(wanted))
    assert not missing and not extra, f"missing={missing} extra={extra}"
    assert len(files) == 186, len(files)

    docs = {}
    for cid in sorted(files, key=lambda c: wanted[c]["global"]):
        f, ss_digit = files[cid]
        w = wanted[cid]
        doc = convert_chapter(f, cid, w["section_id"], w["section_title_hi"],
                              w["chapter_no"], w["title_sa"], w["title_en"], ss_digit)
        doc["_global"] = w["global"]
        docs[cid] = doc

    # _global is bookkeeping only; strip before registry/title reads finish.
    for doc in docs.values():
        doc.pop("_global", None)
    # update_registry sorts by _global, so re-attach in the call order instead:
    for cid, doc in docs.items():
        doc["_global"] = wanted[cid]["global"]
    update_registry(docs)
    for doc in docs.values():
        doc.pop("_global", None)

    print(json.dumps(stats, ensure_ascii=False))
    for w in warnings:
        print("WARN:", w)
    print(f"warnings: {len(warnings)}; chapters: {len(docs)}")


if __name__ == "__main__":
    main()
