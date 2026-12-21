#!/usr/bin/env python3
"""Convert the merged Sharangadhara purna-note markdown on main into the live
SamhitaChapter JSON files under packages/content/data/samhita/sarangadhara/.

Format conversion only: shloka text, descriptive heading titles, star tiers,
running-line padaccheda, selective shabdarath, combined Hindi arth-bhavartha,
sourced Adhamalla tika, Units and Section summaries are preserved from
docs/sharangadhara-purna-notes/. Flagged numbering regions and edition-check
readings (e.g. the retained "cukra" form) are carried over unchanged.
The 230 sections whose md tika layer is the explicit
"उपलब्ध पाठ में इस खंड की टीका नहीं मिलती।" notice get no tika entry, because
the live schema represents a missing layer by its absence (repeating the
identical line would also trip the validator's template check).

Run from the repo root:  python3 packages/content/scripts/convert-sharangadhara-live.py
"""
import json
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parents[3]
MD_ROOT = REPO / "docs" / "sharangadhara-purna-notes"
JSON_ROOT = REPO / "packages" / "content" / "data" / "samhita" / "sarangadhara"

MISSING_TIKA = "उपलब्ध पाठ में इस खंड की टीका नहीं मिलती।"
# Legacy chapter footer denied that the notes were a classical Adhamalla
# tika. The converted tika layer IS Adhamalla (Hindi translation), so that
# one sentence is corrected; the rest of each editorial note is unchanged.
EDITORIAL_NOTE_OLD = "यह कोई शास्त्रीय टीका (आढमल्ल, काशीराम आदि) नहीं है।"
EDITORIAL_NOTE_NEW = "जहाँ टीका-स्तर दिया है, वहाँ वह स्रोत-टीकाकार (आढमल्ल) की मूल टीका का हिन्दी अनुवाद है।"
LABEL_ORDER = ["pada", "shabda", "hindi", "tika"]
LABEL_RE = {
    "pada": re.compile(r"^पदच्छेद:"),
    "shabda": re.compile(r"^शब्दार्थ:"),
    "hindi": re.compile(r"^हिंदी अर्थ-भावार्थ:|^हिन्दी अर्थ-भावार्थ:"),
    "tika": re.compile(r"^मूल टीका"),
}
# Script normalisation only: an IAST headword whose verse word is Devanagari.
PADA_SCRIPT_FIX = {"kaluṣanīra": "कलुषनीर"}

stats = {"chapters": 0, "verses": 0, "important": 0, "tika": 0, "tika_missing": 0,
         "tika_none": 0, "tika_blocks": 0, "tables": 0, "aids": 0, "shab_frag_appended": 0}
warnings = []


def segment_lines(body_lines, key):
    start = None
    for i, line in enumerate(body_lines):
        if LABEL_RE[key].match(line):
            start = i
            break
    if start is None:
        return None
    end = len(body_lines)
    for j in range(start + 1, len(body_lines)):
        if any(LABEL_RE[k].match(body_lines[j]) for k in LABEL_ORDER[LABEL_ORDER.index(key) + 1:]):
            end = j
            break
    out = list(body_lines[start:end])
    first = out[0]
    out[0] = first.split(":", 1)[1] if ":" in first else ""
    return out


def tables_in(lines):
    tables, kept, i = [], [], 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            block = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = []
            for r in block:
                cells = [c.strip() for c in r.strip("|").split("|")]
                rows.append(cells)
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
            tables.append((header, norm))
        else:
            kept.append(lines[i])
            i += 1
    return tables, kept


def _has_sep(frag):
    return re.search(r"\s—\s|\s=\s", frag) is not None


def parse_shabdartha(seg):
    items, bullet_mode = [], False
    for line in seg:
        s = line.strip()
        if not s:
            continue
        if s.startswith("- "):
            bullet_mode = True
            items.append(s[2:].strip())
        elif bullet_mode and items:
            items[-1] += " " + s
        elif items:
            items[-1] += " " + s
        else:
            items.append(s)
    entries = []
    for item in items:
        if bullet_mode:
            # One md bullet is one shabdarath entry. Packed bullets keep any
            # later "pada — gloss" text inside this entry's gloss verbatim;
            # splitting on ";" would invent fake padas where the ";" sits
            # inside a parenthetical gloss (e.g. Madhyama 8.32, Madhyama 9).
            frags = [item]
        else:
            # Inline dialect: one ";"-joined line of entries, but a ";" inside
            # parentheses belongs to the gloss, not to the next entry.
            frags, depth, cur = [], 0, ""
            for ch in item:
                if ch == "(":
                    depth += 1
                elif ch == ")":
                    depth = max(0, depth - 1)
                if ch == ";" and depth == 0:
                    frags.append(cur.strip()); cur = ""
                else:
                    cur += ch
            frags.append(cur.strip())
            frags = [f for f in frags if f] or [item]
        for frag in frags:
            m = re.split(r"\s—\s|\s=\s", frag, maxsplit=1)
            if len(m) == 2:
                pada, artha = m[0].strip(), m[1].strip()
            elif entries:
                entries[-1]["artha_hi"] += "; " + frag
                stats["shab_frag_appended"] += 1
                continue
            else:
                bits = frag.split(None, 1)
                pada, artha = bits[0], (bits[1] if len(bits) > 1 else "")
            pada = PADA_SCRIPT_FIX.get(pada, pada)
            m2 = re.match(r"^(.*\S)\s*\(([^)]*verse[^)]*)\)$", pada)
            if m2:
                pada = m2.group(1).strip()
                artha = f"({m2.group(2).strip()}) — {artha}"
            entries.append({"pada": pada, "artha_hi": artha})
    return entries


def join_hindi(seg):
    out = []
    for line in seg:
        s = line.strip()
        if not s:
            continue
        if s.startswith("- "):
            out.append(s[2:].strip())
        elif out:
            out[-1] += " " + s
        else:
            out.append(s)
    return "\n".join(out)


def join_paragraphs(seg):
    paras, cur = [], []
    for line in seg:
        s = line.strip()
        if s.startswith("- "):  # md bullet marker in tika-only dialects, not text
            s = s[2:].strip()
        if s:
            cur.append(s)
        elif cur:
            paras.append(" ".join(cur))
            cur = []
    if cur:
        paras.append(" ".join(cur))
    return "\n\n".join(paras)


def _nums_from_specs(text):
    nums = []
    for m in re.finditer(r"(\d+)\s*(?:[–-]\s*/?\s*(\d+))?", text):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        nums.extend(range(a, b + 1))
    return nums


def _range_str(nums):
    nums = sorted(set(nums))
    if not nums:
        return ""
    runs, start, prev = [], nums[0], nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
        else:
            runs.append((start, prev))
            start = prev = n
    runs.append((start, prev))
    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in runs)


def split_unit_bullet(u):
    """Return (title_hi, spec_numbers) for one Units bullet in any md dialect."""
    spec_nums = []
    # Leading range: "1–4 स्नेह के प्रकार…" / "5 सात्म्य होने की अवधि…"
    m = re.match(r"^(\d+(?:\s*[–-]\s*\d+)?(?:\s*,\s*\d+(?:\s*[–-]\s*\d+)?)*)\s+(.*)$", u)
    if m and (m.group(1)[0].isdigit()):
        spec_nums = _nums_from_specs(m.group(1))
        return m.group(2).strip(), spec_nums
    # Trailing parenthetical range, optionally with a textual note.
    m = re.match(r"^(.*\S)\s*\(([^()]*)\)\s*$", u)
    if m and re.search(r"\d", m.group(2)):
        spec_nums = _nums_from_specs(m.group(2))
        note = re.sub(r"[\d\s,–\-/]+", " ", m.group(2)).strip(" ,")
        title = m.group(1).strip()
        if note:
            title += f" ({note})"
        return title, spec_nums
    # Trailing bare range: "… और मात्रा 1-5"
    m = re.match(r"^(.*\S)\s+(\d+\s*[–-]\s*\d+)\s*$", u)
    if m:
        return m.group(1).strip(), _nums_from_specs(m.group(2))
    return u.strip(), spec_nums


def parse_preamble(text):
    def block(name):
        m = re.search(rf"<details><summary>▶ {name}.*?</summary>(.*?)</details>", text, re.S)
        return m.group(1) if m else ""
    ub = [x.strip()[2:].strip() for x in block("Units").splitlines() if x.strip().startswith("- ")]
    sb = [x.strip()[2:].strip() for x in block("Section summaries").splitlines() if x.strip().startswith("- ")]
    if len(ub) != len(sb):
        warnings.append(f"units/summaries count mismatch: {len(ub)} vs {len(sb)}")
    units = []
    for u, s in zip(ub, sb):
        if s.startswith(u):
            summ = s[len(u):].strip()
            if summ.startswith("—"):
                summ = summ[1:].strip()
        else:
            summ = s.split(" — ", 1)[1].strip() if " — " in s else s
        title, spec_nums = split_unit_bullet(u)
        summ_nums = []
        for m in re.finditer(r"श्लोक\s+(\d+)(?:\s*[–-]\s*(\d+))?", summ):
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            summ_nums.extend(range(a, b + 1))
        nums = sorted(set(spec_nums) | set(summ_nums))
        units.append({"title_hi": title, "range": _range_str(nums), "nums": nums, "summary": summ})
    return units


def heading_range_nums(heading):
    m = re.search(r"श्लोक\s+(\d+)(?:\s*[–-]\s*(\d+))?", heading)
    if not m:
        return []
    a = int(m.group(1))
    b = int(m.group(2)) if m.group(2) else a
    return list(range(a, b + 1))


def convert_chapter(md_path, kanda, num):
    cid = f"sarangadhara.{kanda}.{num:02d}"
    old_path = JSON_ROOT / f"{cid}.json"
    old = json.loads(old_path.read_text())
    assert old["chapter_no"] == num and old["section_id"] == kanda, cid
    text = md_path.read_text()
    parts = re.split(r"(?m)^(##\s+.*)$", text)
    units_meta = parse_preamble(parts[0])
    old_by_id = {v["verse_id"]: v for v in old.get("verses", [])}

    verses, aids = [], []
    numbered = []  # (num, verse_id) in file order, specials included with num=None

    def add_aid(aid):
        aids.append(aid)

    for i in range(1, len(parts), 2):
        heading = parts[i][2:].strip()
        body = parts[i + 1] if i + 1 < len(parts) else ""
        body_lines = body.splitlines()
        tables, body_lines = tables_in(body_lines)

        m = re.match(r"श्लोक\s+(\d+)(\s*★)?\s*(?:—\s*(.*))?$", heading)
        is_sar = (not m) and ("सार" in heading) and ("श्लोक" in heading)
        if is_sar:
            vids = [f"{cid}.{n}" for n in heading_range_nums(heading)]
            if tables:
                cols, rows = tables[0]
                add_aid({"aid_id": f"{cid}.aid-{len(aids)+1:02d}", "type": "comparison_table",
                         "title_hi": heading, "columns": cols, "rows": rows, "verse_ids": vids})
                stats["tables"] += 1
            else:
                code = []
                in_code = False
                for line in body_lines:
                    if line.strip().startswith("```"):
                        in_code = not in_code
                        continue
                    if in_code and line.strip():
                        code.append(line.strip())
                if code:
                    add_aid({"aid_id": f"{cid}.aid-{len(aids)+1:02d}", "type": "steps",
                             "title_hi": heading, "steps": code, "verse_ids": vids})
                else:
                    note = join_paragraphs(body_lines)
                    add_aid({"aid_id": f"{cid}.aid-{len(aids)+1:02d}", "type": "summary",
                             "title_hi": heading, "note_hi": note, "verse_ids": vids})
            stats["aids"] += 1
            continue

        # Sanskrit = lines before the padaccheda label.
        pada_at = next((j for j, l in enumerate(body_lines) if LABEL_RE["pada"].match(l)), None)
        assert pada_at is not None, f"{cid}: no padaccheda in section {heading!r}"
        sans_lines = [l.strip() for l in body_lines[:pada_at] if l.strip()]
        if sans_lines and sans_lines[0] in ("श्लोक:", "श्लोक"):
            sans_lines = sans_lines[1:]
        sanskrit = "\n".join(sans_lines)
        pada_seg = segment_lines(body_lines, "pada") or []
        shab_seg = segment_lines(body_lines, "shabda") or []
        hindi_seg = segment_lines(body_lines, "hindi") or []
        tika_seg = segment_lines(body_lines, "tika")
        padaccheda = re.sub(r"\s+", " ", " ".join(x.strip() for x in pada_seg if x.strip())).strip()
        entries = parse_shabdartha(shab_seg)
        hindi = join_hindi(hindi_seg)
        tika_text = join_paragraphs(tika_seg) if tika_seg is not None else ""
        adhyay_sar = None
        if "**अध्याय-सार:**" in tika_text:
            tika_text, adhyay_sar = tika_text.split("**अध्याय-सार:**", 1)
            tika_text, adhyay_sar = tika_text.strip(), adhyay_sar.strip()

        if m:
            vnum = int(m.group(1))
            star = bool(m.group(2))
            title = (m.group(3) or "").strip()
            vid = f"{cid}.{vnum}"
            label, kind = str(vnum), "verse"
            tier = "important" if star else "unimportant"
            section_hi = title or None
            hint = title or f"श्लोक {vnum}"
        elif "टीका-उद्धृत" in heading:
            vnum, vid, label, kind, tier = None, f"{cid}.s1", "", "supplementary", "unimportant"
            section_hi = heading
            hint = heading
        elif "कला-लक्षणम्" in heading:
            vnum, vid, label, kind, tier = None, f"{cid}.kala-lakshanam", "", "supplementary", "unimportant"
            section_hi = heading
            hint = heading
        elif "ग्रहणी-लक्षणम्" in heading:
            vnum, vid, label, kind, tier = None, f"{cid}.grahani-lakshanam", "", "supplementary", "unimportant"
            section_hi = heading
            hint = heading
        else:
            raise AssertionError(f"{cid}: unhandled heading {heading!r}")

        if tier == "important":
            stats["important"] += 1
            if not padaccheda or not entries or not hindi:
                warnings.append(f"{vid}: important but pada={bool(padaccheda)} shab={len(entries)} hindi={bool(hindi)}")
        if not hindi:
            warnings.append(f"{vid}: empty hindi segment")
        if not entries:
            warnings.append(f"{vid}: no shabdartha entries parsed")

        v = {"verse_id": vid, "label": label, "kind": kind}
        if section_hi:
            v["section_hi"] = section_hi
        v["sanskrit"] = sanskrit
        if hindi:
            v["anuvad_hi"] = hindi
        v["tier"] = tier
        if padaccheda:
            v["padaccheda_sa"] = padaccheda
        if entries:
            v["shabdartha"] = entries
        if tika_text == MISSING_TIKA:
            stats["tika_missing"] += 1
        elif tika_text:
            v["tika"] = [{"commentary_id": "adhamalla", "label_hi": "मूल टीका (आढमल्ल)", "text_hi": tika_text}]
            stats["tika"] += 1
        else:
            stats["tika_none"] += 1
        if vid == f"{cid}.s1" and vid in old_by_id:
            for k in ("source_locator", "quality_flags", "verification_status"):
                if k in old_by_id[vid]:
                    v[k] = old_by_id[vid][k]
        verses.append(v)
        numbered.append((vnum, vid))
        stats["verses"] += 1

        for cols, rows in tables:
            add_aid({"aid_id": f"{cid}.aid-{len(aids)+1:02d}", "type": "comparison_table",
                     "title_hi": f"{hint} — सारांश तालिका", "columns": cols, "rows": rows,
                     "verse_ids": [vid]})
            stats["tables"] += 1
            stats["aids"] += 1
        if adhyay_sar:
            add_aid({"aid_id": f"{cid}.aid-{len(aids)+1:02d}", "type": "chapter_summary",
                     "title_hi": "अध्याय-सार", "note_hi": adhyay_sar, "verse_ids": [vid]})
            stats["aids"] += 1

    # Units: numbered verses by unit number-set; specials by position.
    num_to_unit = {}
    for ui, um in enumerate(units_meta):
        for n in um["nums"]:
            num_to_unit.setdefault(n, ui)
    units = []
    for ui, um in enumerate(units_meta):
        units.append({"unit_id": f"{cid}.unit-{ui+1:02d}", "title_hi": um["title_hi"],
                      "range": um["range"], "verse_ids": []})
    prev_unit = None
    for idx, (vnum, vid) in enumerate(numbered):
        if vnum is not None:
            if vnum not in num_to_unit:
                warnings.append(f"{cid}: verse {vnum} not in any unit range")
                prev_unit = None
                continue
            ui = num_to_unit[vnum]
            prev_unit = ui
        elif prev_unit is not None:
            ui = prev_unit
        else:
            nxt = next((n for n, _ in numbered[idx + 1:] if n is not None), None)
            ui = num_to_unit.get(nxt, 0)
            prev_unit = ui
        units[ui]["verse_ids"].append(vid)
    for ui, u in enumerate(units):
        if not u["verse_ids"]:
            warnings.append(f"{cid}: unit {ui+1} has no verses (range {u['range']})")

    # A sourced tika paragraph repeated verbatim under a whole group of
    # verses becomes one shared tika_block (the schema's native mechanism);
    # per-verse copies would trip the validator's template-text rule.
    tika_blocks = []
    by_text = {}
    for v in verses:
        for tk in v.get("tika", []):
            by_text.setdefault(tk["text_hi"], []).append(v)
    for text_hi, group in by_text.items():
        if len(group) < 4:
            continue
        nums = [int(v["label"]) for v in group if v["label"].isdigit()]
        entry = {"commentary_id": "adhamalla", "label_hi": "मूल टीका (आढमल्ल)", "text_hi": text_hi}
        block = {"block_id": f"t{len(tika_blocks) + 1:02d}"}
        if nums:
            block["range"] = _range_str(nums)
        first_title = group[0].get("section_hi")
        if first_title:
            block["title_hi"] = first_title
        block["entries"] = [entry]
        block["verse_ids"] = [v["verse_id"] for v in group]
        tika_blocks.append(block)
        stats["tika_blocks"] += 1
        for v in group:
            v.pop("tika", None)
            stats["tika"] -= 1

    range_notes = [{"range": um["range"], "kind": "summary", "text_hi": um["summary"]}
                   for um in units_meta if um["range"]]

    order = ["schema_version", "content_id", "kind", "text_id", "text_title_hi", "section_id",
             "section_title_hi", "chapter_no", "title_hi", "title_sa", "title_en", "completeness",
             "academic_only", "curriculum_refs", "sources", "editorial_notes", "units", "verses",
             "tika_blocks", "study_aids", "range_notes", "colophon", "study_prompts"]
    doc = {}
    for k in order:
        if k == "units":
            doc[k] = units
        elif k == "verses":
            doc[k] = verses
        elif k == "tika_blocks":
            if tika_blocks:
                doc[k] = tika_blocks
            elif k in old:
                doc[k] = old[k]
        elif k == "study_aids":
            if aids:
                doc[k] = aids
        elif k == "range_notes":
            doc[k] = range_notes
        elif k == "editorial_notes" and k in old:
            doc[k] = [n.replace(EDITORIAL_NOTE_OLD, EDITORIAL_NOTE_NEW) if isinstance(n, str) else n
                      for n in old[k]]
        elif k in old:
            doc[k] = old[k]
    old_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    stats["chapters"] += 1


def main():
    for kanda in ("purva", "madhyama", "uttara"):
        files = sorted((MD_ROOT / kanda).glob("*.md"))
        for f in files:
            m = re.search(r"adhyay(\d+)", f.name)
            assert m, f
            convert_chapter(f, kanda, int(m.group(1)))
    print(json.dumps(stats, ensure_ascii=False))
    for w in warnings:
        print("WARN:", w)
    print(f"warnings: {len(warnings)}")


if __name__ == "__main__":
    main()
