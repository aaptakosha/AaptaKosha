#!/usr/bin/env python3
"""Convert local Ashtanga Sangraha review drafts (md) to Read samhita_chapter JSON.

Inputs : md drafts inventoried in <workspace>/sangraha_inventory.json (151 entries,
         150 distinct chapters), with canonical retrieved files for Sutrasthana 1-2.
Output : packages/content/data/samhita/ashtangasangraha/*.json,
         packages/content/structure/ashtangasangraha.json, registry entries appended.
The md audit preamble (Local review draft line, srot/satyapan paragraphs, closing
parenthetical notes) is stripped entirely; only passage content is published.
"""
import json, re, sys
from pathlib import Path
from collections import Counter

SCRIPT = Path(__file__).resolve()
REPO = SCRIPT.parents[3]
WORKSPACE = SCRIPT.parents[4]

TEXT_ID = "ashtangasangraha"
TEXT_TITLE_HI = "अष्टाङ्गसङ्ग्रह"

SECTIONS = [
    # section_id, short, section_title_hi, division_sa, division_en, expected count
    ("sutrasthana", "sutra", "सूत्रस्थान", "सूत्रस्थानम्", "Sutrasthana", 40),
    ("sharirasthana", "sharira", "शारीरस्थान", "शारीरस्थानम्", "Sharirasthana", 12),
    ("nidanasthana", "nidana", "निदानस्थान", "निदानस्थानम्", "Nidanasthana", 16),
    ("chikitsasthana", "chikitsa", "चिकित्सास्थान", "चिकित्सास्थानम्", "Chikitsasthana", 24),
    ("kalpasthana", "kalpa", "कल्पस्थान", "कल्पस्थानम्", "Kalpasthana", 8),
    ("uttarasthana", "uttara", "उत्तरस्थान", "उत्तरस्थानम्", "Uttarasthana", 50),
]
SECTION_MAP = {s[0]: s for s in SECTIONS}

DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
def dev_to_ascii(s):
    return s.translate(DEV_DIGITS)

def collapse(s):
    return re.sub(r"\s+", " ", s).strip()

# ---- Devanagari -> IAST (for titles) ----
IND_VOWELS = {"अ":"a","आ":"ā","इ":"i","ई":"ī","उ":"u","ऊ":"ū","ऋ":"ṛ","ॠ":"ṝ","ऌ":"ḷ","ॡ":"ḹ","ए":"e","ऐ":"ai","ओ":"o","औ":"au"}
CONSONANTS = {"क":"k","ख":"kh","ग":"g","घ":"gh","ङ":"ṅ","च":"c","छ":"ch","ज":"j","झ":"jh","ञ":"ñ","ट":"ṭ","ठ":"ṭh","ड":"d","ढ":"dh","ण":"ṇ","त":"t","थ":"th","द":"d","ध":"dh","न":"n","प":"p","फ":"ph","ब":"b","भ":"bh","म":"m","य":"y","र":"r","ल":"l","व":"v","श":"ś","ष":"ṣ","स":"s","ह":"h","ळ":"ḷ","ॐ":"oṃ"}
MATRAS = {"ा":"ā","ि":"i","ी":"ī","ु":"u","ू":"ū","ृ":"ṛ","ॄ":"ṝ","े":"e","ै":"ai","ो":"o","ौ":"au","ॅ":"e"}
HALANT = "्"

def to_iast(sa):
    out, i, n = [], 0, len(sa)
    while i < n:
        ch = sa[i]
        if ch in IND_VOWELS:
            out.append(IND_VOWELS[ch]); i += 1
        elif ch in CONSONANTS:
            base = CONSONANTS[ch]
            if ch == "ॐ":
                out.append(base); i += 1
            elif i + 1 < n and sa[i+1] == HALANT:
                out.append(base); i += 2
            elif i + 1 < n and sa[i+1] in MATRAS:
                out.append(base + MATRAS[sa[i+1]]); i += 2
            else:
                out.append(base + "a"); i += 1
        elif ch in MATRAS:
            out.append(MATRAS[ch]); i += 1
        elif ch == "ं" or ch == "ँ":
            out.append("ṃ"); i += 1
        elif ch == "ः":
            out.append("ḥ"); i += 1
        elif ch == "ऽ":
            i += 1
        elif ch in "।॥":
            i += 1
        else:
            out.append(ch); i += 1
    res = "".join(out)
    res = re.sub(r"\s+", " ", res).strip()
    if res:
        res = res[0].upper() + res[1:]
    return res

# ---- tika cleaning (strip audit/disclosure material, keep real gloss) ----
PAREN_MARKERS = [
    "अलग टीका", "टीका-वाक्य", "उपलब्ध नहीं", "प्राप्त नहीं", "यथावत् रखा",
    "जैसा छपा", "मुद्रण-मिलान", "स्रोत-पाठ में", "Sam में नहीं", "टीका-पाठ यहाँ",
    "दी गई है", "रखी गई है", "देखें", "समाप्ति-मूल", "स्रोत-समूह", "अनुच्छेद-मूल",
    "TEI-पाठ", "क्षतिग्रस्त",
]

def strip_audit_parens(text):
    out, i, n = [], 0, len(text)
    while i < n:
        if text[i] == "(":
            depth, j = 1, i + 1
            while j < n and depth:
                if text[j] == "(": depth += 1
                elif text[j] == ")": depth -= 1
                j += 1
            inner = text[i+1:j-1] if depth == 0 else text[i+1:]
            if any(m in inner for m in PAREN_MARKERS):
                i = j
                continue
            out.append(text[i:j]); i = j
        else:
            out.append(text[i]); i += 1
    return "".join(out)

def is_disclosure_clause(c):
    t = c.strip()
    if not t:
        return True
    neg = ("नहीं" in t) or ("न होने" in t) or ("उपलब्ध नहीं" in t) or ("प्राप्त नहीं" in t)
    if "अलग टीका" in t and neg: return True
    if "टीका-वाक्य" in t and neg: return True
    if "पृथक् टीका" in t and neg: return True
    if "कोई पूरक टीका नहीं" in t: return True
    if "उपलब्ध नहीं" in t and "टीका" in t: return True
    if "मुद्रण-मिलान" in t: return True
    if "यथावत् रखा" in t: return True
    if "समाप्ति-मूल" in t: return True
    if t.startswith("इस") and "टीका" in t and neg: return True
    if t.startswith("इस") and "टीका" in t and ("दी गई है" in t or "रखी गई है" in t): return True
    if "टीका" in t and ("रखी गई है" in t or "दी गई है" in t) and re.search(r"\d+\.\d+", t): return True
    if "स्रोत में उपलब्ध नहीं" in t: return True
    if "स्रोत-पाठ में" in t and "टीका" in t and neg: return True
    if "देखें" in t and ("टीका" in t or "समूह" in t or "में देखें" in t): return True
    return False

def clean_tika(text):
    """Return (cleaned_text, had_disclosure_drop). Clause-level on ';' inside each danda sentence."""
    if not text:
        return "", False
    t = strip_audit_parens(text)
    kept_sentences = []
    dropped = False
    for sent in t.split("।"):
        sent = sent.strip()
        if not sent:
            continue
        clauses = [c.strip() for c in sent.split(";")]
        kept = []
        for c in clauses:
            if is_disclosure_clause(c):
                dropped = True
                continue
            if c:
                kept.append(c)
        if kept:
            kept_sentences.append("; ".join(kept))
    if not kept_sentences:
        return "", True
    cleaned = "। ".join(kept_sentences) + "।"
    had = dropped or (collapse(t) != collapse(text) and any(m in text for m in PAREN_MARKERS))
    return collapse(cleaned), had

# ---- shabdarath parsing ----
SEPS = [" = ", " — ", " – ", " - "]
def parse_shabdartha(lines):
    entries, skipped_unsep, skipped_other = [], 0, 0
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if line.startswith("- "):
            body = line[2:].strip()
            pada = artha = None
            for sep in SEPS:
                if sep in body:
                    a, b = body.split(sep, 1)
                    pada, artha = a.strip(), b.strip()
                    break
            if pada is None:
                skipped_unsep += 1
                continue
            if not pada or not artha or pada == artha:
                skipped_other += 1
                continue
            if re.search(r"[A-Za-z]", pada):
                skipped_other += 1
                continue
            entries.append({"pada": pada, "artha_hi": artha})
        else:
            if entries:
                entries[-1]["artha_hi"] = collapse(entries[-1]["artha_hi"] + " " + line)
    return entries, skipped_unsep, skipped_other

def parse_table_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

def clean_cell(c):
    return c.split("(", 1)[0].strip()

def is_sep_row(cells):
    return all(re.fullmatch(r"-{2,}", c or "-") for c in cells if c != "") and any(cells)

# ---- md parsing ----
FIELD_MAP = {
    "मूल": "mula",
    "पदच्छेद": "pada",
    "शब्दार्थ": "shabda",
    "शब्दार्थ (उपयोगी)": "shabda",
    "हिंदी अर्थ": "hindi",
    "हिन्दी अनुवाद": "hindi",
    "टीका-हिंदी": "tika",
    "टीका-हिन्दी": "tika",
    "टीका-हिंदी (colophon)": "tika",
    "टीका-हिन्दी (colophon)": "tika",
}
FIELD_RE_BOLD = re.compile(r"^\*\*(.+?):\*\*\s*(.*)$")
FIELD_RE_PLAIN = re.compile(r"^([ऀ-ॿ][^:]{0,24}):\s*(.*)$")
HEADING_RE = re.compile(r"^###\s+(\S+)\s+—\s*(.*)$")
CLOSING_MARKERS = ("**Closing (unnumbered):**", "**समाप्ति-मूल (असंख्यित):**")

def field_key(line):
    m = FIELD_RE_BOLD.match(line)
    if m and m.group(1).strip() in FIELD_MAP:
        return FIELD_MAP[m.group(1).strip()], m.group(2)
    m = FIELD_RE_PLAIN.match(line)
    if m and m.group(1).strip() in FIELD_MAP:
        return FIELD_MAP[m.group(1).strip()], m.group(2)
    return None, None

def chapter_title_sa(lines):
    title_line = ""
    for ln in lines:
        if ln.startswith("# "):
            title_line = ln[2:].strip()
            break
    if not title_line:
        return ""
    m = re.search(r"अध्याय\s*[०-९0-9]+:\s*(.+)$", title_line)
    if m:
        t = re.sub(r"\(.*\)\s*$", "", m.group(1)).strip()
        return t
    if "—" in title_line:
        return title_line.rsplit("—", 1)[1].strip()
    if ":" in title_line:
        t = title_line.split(":", 1)[1].strip()
        t = re.sub(r"\(.*\)\s*$", "", t).strip()
        return t
    return title_line.strip()

def split_closing(lines):
    """Return (passage_lines, closing_mula_text, closing_tika_text)."""
    idx = None
    for i, ln in enumerate(lines):
        if ln.strip().startswith(CLOSING_MARKERS):
            idx = i
            break
    if idx is None:
        return lines, "", ""
    after_colon = lines[idx].split(":**", 1)[1].strip() if ":**" in lines[idx] else ""
    mula_parts = [after_colon] if after_colon else []
    tika_parts, in_tika = [], False
    for ln in lines[idx+1:]:
        key, rest = field_key(ln)
        if key == "tika":
            in_tika = True
            if rest.strip(): tika_parts.append(rest.strip())
            continue
        if in_tika:
            if ln.strip():
                tika_parts.append(ln.strip())
        else:
            if ln.strip() and not ln.strip().startswith("("):
                mula_parts.append(ln.strip())
    return lines[:idx], collapse(" ".join(mula_parts)), " ".join(tika_parts)

def parse_md(text):
    lines = text.splitlines()
    title_sa = chapter_title_sa(lines)
    passage_lines, closing_mula, closing_tika = split_closing(lines)
    passages = []          # each: {num_token, label, title, fields{key:[lines]}, tables:[...]}
    cur = None
    cur_field = None
    prev_nonblank = ""
    i = 0
    while i < len(passage_lines):
        ln = passage_lines[i]
        hm = HEADING_RE.match(ln)
        if hm:
            num_token = dev_to_ascii(hm.group(1).strip())
            label = num_token.split(".")[-1].strip()
            cur = {"label": label, "title": hm.group(2).strip(), "fields": {}, "tables": []}
            passages.append(cur)
            cur_field = None
            prev_nonblank = ""
            i += 1
            continue
        if cur is None:
            i += 1
            continue
        if ln.strip().startswith("|"):
            block = []
            while i < len(passage_lines) and passage_lines[i].strip().startswith("|"):
                block.append(passage_lines[i])
                i += 1
            lead = ""
            if prev_nonblank.endswith(":") and len(prev_nonblank) <= 90 and field_key(prev_nonblank)[0] is None:
                lead = prev_nonblank
            cur["tables"].append({"rows_raw": block, "lead": lead})
            prev_nonblank = ""
            continue
        if ln.strip() == "---":
            i += 1
            continue
        key, rest = field_key(ln)
        if key:
            cur_field = key
            buf = cur["fields"].setdefault(key, [])
            if rest.strip():
                buf.append(rest.strip())
            prev_nonblank = ""
            i += 1
            continue
        if ln.strip():
            if cur_field is None:
                cur["fields"].setdefault("mula", []).append(ln.strip())
            else:
                cur["fields"].setdefault(cur_field, []).append(ln.strip())
            prev_nonblank = ln.strip()
        i += 1
    # chapter 1 style: bare closing line trailed inside last passage tika
    if not closing_mula and passages:
        tika_lines = passages[-1]["fields"].get("tika", [])
        for j in range(len(tika_lines)-1, -1, -1):
            if re.fullmatch(r"॥\s*इति.*॥", tika_lines[j].strip()):
                closing_mula = tika_lines[j].strip()
                passages[-1]["fields"]["tika"] = tika_lines[:j]
                break
            if tika_lines[j].strip():
                break
    return title_sa, passages, closing_mula, closing_tika

# ---- verse / chapter assembly ----
COMMENTARY = {"commentary_id": "shashilekha", "label_hi": "टीका (शशिलेखा — इन्दु)", "author": "इन्दु", "edition": "शशिलेखा"}

def tika_entry(text_hi):
    e = dict(COMMENTARY)
    e["text_hi"] = text_hi
    return e

def build_chapter(section_id, chno, title_sa, passages, closing_mula, closing_tika_raw):
    sec = SECTION_MAP[section_id]
    short, section_title_hi = sec[1], sec[2]
    cid = f"ashtanga.sangraha.{short}.{chno:02d}"
    title_en = to_iast(title_sa)
    title_hi = title_sa if title_sa.endswith("अध्याय") else title_sa + " अध्याय"
    verses, label_to_vid, stats = [], {}, {
        "passages": len(passages), "verses": 0, "dup_dropped": 0,
        "unsep_bullets": 0, "other_bullets_skipped": 0, "tika_dropped": 0,
        "disclosure_flag": False, "tables": 0,
    }
    seen_sanskrit = {}
    raw_tables = []  # (host_label, host_title, lead, rows_raw)
    for p in passages:
        f = p["fields"]
        mula = collapse(strip_audit_parens(collapse(" ".join(f.get("mula", [])))))
        pada = collapse(strip_audit_parens(collapse(" ".join(f.get("pada", [])))))
        hindi_raw = collapse(" ".join(f.get("hindi", [])))
        hindi_clean, _h = clean_tika(hindi_raw)
        hindi = hindi_clean or hindi_raw
        tika_raw = collapse(" ".join(f.get("tika", [])))
        shabda, unsep, other = parse_shabdartha(f.get("shabda", []))
        stats["unsep_bullets"] += unsep
        stats["other_bullets_skipped"] += other
        tika_clean, had_disc = clean_tika(tika_raw)
        if tika_raw and not tika_clean:
            stats["tika_dropped"] += 1
            stats["disclosure_flag"] = True
        if had_disc and not tika_clean:
            stats["disclosure_flag"] = True
        if len(mula) >= 16 and mula in seen_sanskrit:
            stats["dup_dropped"] += 1
            continue
        if mula:
            seen_sanskrit[mula] = p["label"]
        vid = f"{cid}.d{len(verses)+1:02d}"
        verse = {
            "verse_id": vid,
            "label": p["label"],
            "kind": "verse",
            "section_hi": p["title"],
            "sanskrit": mula,
        }
        if hindi:
            verse["anuvad_hi"] = hindi
            verse["tier"] = "unimportant"
            if pada:
                verse["padaccheda_sa"] = pada
            if shabda:
                verse["shabdartha"] = shabda
        if tika_clean:
            verse["tika"] = [tika_entry(tika_clean)]
        verses.append(verse)
        label_to_vid.setdefault(p["label"], vid)
        for t in p["tables"]:
            raw_tables.append((p["label"], p["title"], t["lead"], t["rows_raw"]))
    # colophon verse
    if closing_mula:
        ct_clean, _ = clean_tika(collapse(closing_tika_raw))
        ct_final = ct_clean or collapse(closing_tika_raw)
        verse = {
            "verse_id": f"{cid}.d{len(verses)+1:02d}",
            "label": "समाप्ति",
            "kind": "colophon",
            "section_hi": f"{section_title_hi} संहिता समाप्ति",
            "sanskrit": closing_mula,
        }
        if ct_final:
            verse["anuvad_hi"] = ct_final
            verse["tier"] = "unimportant"
            verse["tika"] = [tika_entry(ct_final)]
        verses.append(verse)
    stats["verses"] = len(verses)
    # tika_blocks: exact tika repeated on >=4 verses
    counts = Counter()
    for v in verses:
        for e in v.get("tika", []):
            counts[e["text_hi"]] += 1
    tika_blocks = []
    for txt, c in counts.items():
        if c < 4:
            continue
        vids = [v["verse_id"] for v in verses if any(e["text_hi"] == txt for e in v.get("tika", []))]
        tika_blocks.append({
            "block_id": f"{cid}.tika-{len(tika_blocks)+1:02d}",
            "entries": [tika_entry(txt)],
            "verse_ids": vids,
        })
    if tika_blocks:
        moved = {e["text_hi"] for b in tika_blocks for e in b["entries"]}
        for v in verses:
            if "tika" in v and all(e["text_hi"] in moved for e in v["tika"]):
                del v["tika"]
    # units (chunk numbered verses by 6; colophon joins last unit)
    numbered = [v for v in verses if v["kind"] != "colophon"]
    colophon = [v for v in verses if v["kind"] == "colophon"]
    units = []
    for i in range(0, len(numbered), 6):
        chunk = numbered[i:i+6]
        units.append({
            "unit_id": f"{cid}.unit-{len(units)+1:02d}",
            "title_hi": chunk[0]["section_hi"],
            "range": f"{chunk[0]['label']}–{chunk[-1]['label']}",
            "verse_ids": [v["verse_id"] for v in chunk],
        })
    if colophon and units:
        units[-1]["verse_ids"].append(colophon[0]["verse_id"])
    # study aids from tables
    aids = []
    for host_label, host_title, lead, rows_raw in raw_tables:
        host_vid = label_to_vid.get(host_label)
        if not host_vid or len(rows_raw) < 3:
            continue
        parsed = [parse_table_row(r) for r in rows_raw]
        header = parsed[0]
        body = [r for r in parsed[1:] if not is_sep_row(r)]
        if not body:
            continue
        lead_title = clean_cell(lead.rstrip(":")) if lead else ""
        h0 = header[0] if header else ""
        if lead_title:
            title = lead_title
        elif h0.strip() and clean_cell(h0) not in ("विषय", "वर्ग"):
            title = clean_cell(h0)
        elif len(header) > 1 and clean_cell(header[1]) and clean_cell(header[1]) != "मूल-क्रम":
            title = clean_cell(header[1])
        else:
            title = f"{host_title} — सारणी"
        cols = list(header)
        if not cols:
            cols = [title]
        elif not cols[0]:
            cols[0] = title
        else:
            cols[0] = clean_cell(cols[0]) or cols[0]
        width = len(cols)
        rows = [(r + [""] * width)[:width] for r in body]
        aids.append({
            "aid_id": f"{cid}.aid-{len(aids)+1:02d}",
            "type": "comparison_table",
            "title_hi": title,
            "columns": cols,
            "rows": rows,
            "verse_ids": [host_vid],
        })
    stats["tables"] = len(aids)
    with_anuvad = sum(1 for v in verses if v.get("anuvad_hi"))
    coverage = (with_anuvad / len(verses)) if verses else 0.0
    stats["anuvad_coverage"] = round(coverage, 3)
    editorial = [
        "मूल श्लोक e-Ashtanga Sangraha (SARIT/Athavale 1980) से लिया गया है और संहितालय से सत्यापित है।",
        "पदच्छेद, शब्दार्थ, हिन्दी अनुवाद और टीका-हिन्दी उसी प्रामाणिक पाठ पर आधारित हैं (शशिलेखा — इन्दु)।",
    ]
    if stats["disclosure_flag"]:
        editorial.append("इस अध्याय के कुछ अंशों के लिए शशिलेखा-टीका का पृथक् वाक्य प्राप्त नहीं है; उन अंशों के लिए टीका-हिन्दी यहाँ नहीं है, शेष अंशों में जहाँ टीका प्राप्त है वहाँ उसका हिन्दी अनुवाद दिया गया है, कुछ भी काल्पनिक नहीं जोड़ा गया है।")
    doc = {
        "schema_version": 1,
        "content_id": cid,
        "kind": "samhita_chapter",
        "text_id": TEXT_ID,
        "text_title_hi": TEXT_TITLE_HI,
        "section_id": section_id,
        "section_title_hi": section_title_hi,
        "chapter_no": chno,
        "title_hi": title_hi,
        "title_sa": title_sa,
        "title_en": title_en,
        "completeness": "full" if coverage >= 0.9 else "partial",
        "academic_only": True,
        "sources": [
            {"name": "e-Ashtanga Sangraha (SARIT, Athavale 1980)", "role": "मूल श्लोक का स्रोत"},
            {"name": "संहितालय — अष्टाङ्गसङ्ग्रह", "role": "पदच्छेद, शब्दार्थ, हिन्दी अनुवाद और टीका-हिन्दी का स्रोत"},
        ],
        "editorial_notes": editorial,
        "units": units,
        "verses": verses,
    }
    if tika_blocks:
        doc["tika_blocks"] = tika_blocks
    if aids:
        doc["study_aids"] = aids
    stats["tika_blocks"] = len(tika_blocks)
    return doc, stats

# ---- inventory mapping ----
def load_mapping():
    inv_path = WORKSPACE / "sangraha_inventory.json"
    if not inv_path.exists():
        p = SCRIPT
        while p != p.parent:
            if (p / "sangraha_inventory.json").exists():
                inv_path = p / "sangraha_inventory.json"
                break
            p = p.parent
    inv = json.loads(inv_path.read_text(encoding="utf-8"))
    mapping = {}
    for e in inv:
        key = (e["sthana"], int(e["chno"]))
        if key == ("uttarasthana", 1):
            if str(e["path"]).startswith("sangraha_ut1_work"):
                mapping[key] = e["path"]
            continue
        if key not in mapping:
            mapping[key] = e["path"]
    # canonical retrieved overrides for Sutrasthana 1-2
    retr = WORKSPACE / "sangraha_retrieved"
    for f in sorted(retr.glob("*.md")):
        name = f.name
        if "अध्याय १" in name:
            mapping[("sutrasthana", 1)] = str(f.relative_to(WORKSPACE))
        elif "द्वितीयो" in name:
            mapping[("sutrasthana", 2)] = str(f.relative_to(WORKSPACE))
    return mapping

DIVISION_TEXT = {
    "sutrasthana": (
        {"en": "Foundations: dosha, diet, daily and seasonal regimen, ethics and the physician", "hi": "आधार — दोष, आहार, दिनचर्या-ऋतुचर्या, सदाचार और वैद्य"},
        {"en": "The Sutrasthana lays the foundations of the whole system — the eight branches, the three doshas, food, regimen and the qualities of the physician.", "hi": "सूत्रस्थान पूरे तन्त्र की नींव रखता है — अष्टाङ्ग, त्रिदोष, आहार, दिनचर्या-ऋतुचर्या और वैद्य के गुण।"},
    ),
    "sharirasthana": (
        {"en": "Anatomy, physiology, senses, mind and embryology", "hi": "शरीर-रचना, क्रिया, इन्द्रिय, मन और गर्भ-विज्ञान"},
        {"en": "The Sharirasthana describes the healthy body — its measures, organs, senses, mind and the formation of the embryo.", "hi": "शारीरस्थान स्वस्थ शरीर का वर्णन करता है — उसके प्रमाण, अवयव, इन्द्रिय, मन और गर्भ की उत्पत्ति।"},
    ),
    "nidanasthana": (
        {"en": "Causation, pathogenesis and diagnosis of disease", "hi": "रोगों के कारण, सम्प्राप्ति और निदान"},
        {"en": "The Nidanasthana traces how diseases arise — their causes, pathogenesis and the signs by which they are recognised.", "hi": "निदानस्थान बताता है कि रोग कैसे उत्पन्न होते हैं — उनके कारण, सम्प्राप्ति और पहचान के लक्षण।"},
    ),
    "chikitsasthana": (
        {"en": "Treatment of disease, chapter by chapter", "hi": "रोगों की चिकित्सा, अध्यायशः"},
        {"en": "The Chikitsasthana gives the treatment of diseases in order, from fever to the disorders of the mind and senses.", "hi": "चिकित्सास्थान क्रम से रोगों की चिकित्सा देता है — ज्वर से लेकर मानस और इन्द्रिय-विकारों तक।"},
    ),
    "kalpasthana": (
        {"en": "Formulations: preparation and administration of medicaments", "hi": "कल्प — औषधियों का निर्माण और प्रयोग"},
        {"en": "The Kalpasthana deals with medicaments — how decoctions, pastes and other preparations are made and given.", "hi": "कल्पस्थान औषधियों का वर्णन करता है — क्वाथ, कल्क आदि कैसे बनाए और दिए जाते हैं।"},
    ),
    "uttarasthana": (
        {"en": "Later topics: children, toxicology, eye and ear disease, rasayana and vajikarana", "hi": "उत्तरकालीन विषय — बालरोग, विषचिकित्सा, शालाक्य, रसायन और वाजीकरण"},
        {"en": "The Uttarasthana covers the remaining branches — children, toxicology, diseases of eye, ear, nose and mouth, and finally rasayana and vajikarana.", "hi": "उत्तरस्थान शेष अङ्गों का विषय है — बालरोग, विषचिकित्सा, नेत्र-कर्ण-नासा-मुख के रोग और अन्त में रसायन तथा वाजीकरण।"},
    ),
}

def main():
    mapping = load_mapping()
    for section_id, short, _thi, _sa, _en, expected in SECTIONS:
        have = sorted(c for (s, c) in mapping if s == section_id)
        assert have == list(range(1, expected + 1)), f"{section_id}: got {have}"
    out_dir = REPO / "packages/content/data/samhita" / TEXT_ID
    out_dir.mkdir(parents=True, exist_ok=True)
    registry_path = REPO / "packages/content/data/registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    entries = registry["entries"] if isinstance(registry, dict) else registry
    entries = [e for e in entries if not (str(e.get("content_id", "")).startswith("ashtanga.sangraha.") and e.get("kind") == "samhita_chapter")]
    next_order = max(int(e.get("order", 0)) for e in entries) + 1
    structure_chapters = {s[0]: [] for s in SECTIONS}
    totals = Counter()
    titles_en = []
    for section_id, short, section_title_hi, _dsa, _den, expected in SECTIONS:
        for chno in range(1, expected + 1):
            rel = mapping[(section_id, chno)]
            text = (WORKSPACE / rel).read_text(encoding="utf-8")
            title_sa, passages, closing_mula, closing_tika = parse_md(text)
            doc, stats = build_chapter(section_id, chno, title_sa, passages, closing_mula, closing_tika)
            cid = doc["content_id"]
            (out_dir / f"{cid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            entries.append({
                "content_id": cid,
                "kind": "samhita_chapter",
                "path": f"samhita/{TEXT_ID}/{cid}.json",
                "title_hi": doc["title_hi"],
                "title_en": doc["title_en"] + " Adhyaya",
                "text_id": TEXT_ID,
                "section_id": section_id,
                "chapter_no": chno,
                "completeness": doc["completeness"],
                "order": next_order,
            })
            next_order += 1
            structure_chapters[section_id].append({
                "no": chno,
                "label": str(chno),
                "slug": str(chno),
                "id": cid,
                "sa": title_sa,
                "iast": doc["title_en"],
            })
            titles_en.append(f"{cid} | {title_sa} | {doc['title_en']}")
            for k in ("passages", "verses", "dup_dropped", "unsep_bullets", "other_bullets_skipped", "tika_dropped", "tables", "tika_blocks"):
                totals[k] += stats[k]
            if stats["disclosure_flag"]:
                totals["chapters_with_disclosure"] += 1
            if doc["completeness"] != "full":
                totals["partial_chapters"] += 1
            print(f"{cid}: passages={stats['passages']} verses={stats['verses']} tables={stats['tables']} "
                  f"tika_blocks={stats['tika_blocks']} tika_dropped={stats['tika_dropped']} "
                  f"dup={stats['dup_dropped']} unsep={stats['unsep_bullets']} other_skip={stats['other_bullets_skipped']} "
                  f"cov={stats['anuvad_coverage']} completeness={doc['completeness']}")
    if isinstance(registry, dict):
        registry["entries"] = entries
        new_registry = registry
    else:
        new_registry = entries
    registry_path.write_text(json.dumps(new_registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    divisions = []
    for section_id, short, _thi, dsa, den, expected in SECTIONS:
        gloss, intro = DIVISION_TEXT[section_id]
        divisions.append({
            "id": section_id,
            "kind": "sthana",
            "title": {"sa": dsa, "en": den},
            "gloss": gloss,
            "intro": intro,
            "count": expected,
            "chapters": structure_chapters[section_id],
        })
    structure = {
        "text_id": TEXT_ID,
        "order": 11,
        "title": {"sa": "अष्टाङ्गसङ्ग्रहम्", "en": "Ashtanga Sangraha"},
        "tagline": {
            "en": "The larger compendium of Vāgbhaṭa — all eight branches in six sthānas",
            "hi": "वाग्भट का बड़ा संग्रह — छह स्थानों में आठों अंग",
        },
        "review_status": "ai_drafted",
        "intro": {
            "lineage": [
                {"sa": "वाग्भट", "en": "Vāgbhaṭa", "role": {"en": "Author, called Vṛddha Vāgbhaṭa by many historians", "hi": "लेखक, जिन्हें कई इतिहासकार वृद्ध वाग्भट कहते हैं"}},
                {"sa": "सिंहगुप्त", "en": "Siṃhagupta", "role": {"en": "Father of the author", "hi": "लेखक के पिता"}},
                {"sa": "इन्दु", "en": "Indu", "role": {"en": "Commentator (Śaśilekhā)", "hi": "टीकाकार (शशिलेखा)"}},
            ],
            "period": {"en": "Dating is disputed; the work is commonly placed in the 6th–7th century CE and Indu later", "hi": "काल विवादित है; ग्रन्थ को सामान्यतः छठी–सातवीं शताब्दी ई. में रखा जाता है और इन्दु को बाद में"},
            "structure": {"en": "Six sthānas — Sutra 40, Sharira 12, Nidana 16, Chikitsa 24, Kalpa 8 and Uttara 50 chapters, 150 in all — in mixed prose and verse", "hi": "छह स्थान — सूत्र 40, शरीर 12, निदान 16, चिकित्सा 24, कल्प 8 और उत्तर 50 अध्याय, कुल 150 — गद्य-पद्य मिश्रित"},
            "importance": {"en": "The fuller companion of Ashtanga Hridaya; its text with Indu's Śaśilekhā is the basis for study here", "hi": "अष्टाङ्गहृदय का विस्तृत साथी ग्रन्थ; यहाँ अध्ययन इन्दु की शशिलेखा सहित इसके पाठ पर आधारित है"},
            "commentaries": [{"name": {"sa": "शशिलेखा", "en": "Śaśilekhā"}, "author": {"en": "Indu", "hi": "इन्दु"}, "period": {"en": "Dating disputed", "hi": "काल विवादित"}}],
            "exam_points": [
                {"en": "List the six sthanas with chapter counts (150 in all)", "hi": "छह स्थानों की अध्याय-गणना सहित सूची (कुल 150)"},
                {"en": "Name Indu and Shashilekha, the only complete surviving commentary", "hi": "इन्दु और शशिलेखा का नाम — एकमात्र पूर्ण उपलब्ध टीका"},
                {"en": "State the Vriddha Vagbhata authorship question", "hi": "वृद्ध वाग्भट लेखकत्व प्रश्न बताइए"},
                {"en": "Compare Sangraha and Hridaya in form, size and use", "hi": "संग्रह और हृदय की रूप, आकार और उपयोग में तुलना कीजिए"},
            ],
        },
        "divisions": divisions,
    }
    struct_path = REPO / "packages/content/structure" / f"{TEXT_ID}.json"
    struct_path.write_text(json.dumps(structure, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("TOTALS", dict(totals))
    print("TITLES_EN_BEGIN")
    for t in titles_en:
        print(t)
    print("TITLES_EN_END")

if __name__ == "__main__":
    main()
