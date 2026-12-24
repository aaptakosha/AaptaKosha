#!/usr/bin/env python3
"""Convert local Rasaratnasamuccaya actual study markdown (chapters 1-13)
into SamhitaChapter Read JSON (Madhava/Sharangadhara precedent).
Sources: rasa/rasa_ch*_actual_samhita_study*.md (ch.8/9 use _shorttitles).
Mapping settled 24 Dec 2026: verse headings -> verses (range headings are
breaks); short title -> section_hi; mula -> sanskrit; padaccheda ->
padaccheda_sa (ch.11 Latin IAST transliterated + round-trip verified);
shabdarath parsed to pada/artha pairs, one point per word (grouped comma
lists split, prose blocks dropped+counted);
arth-bhavarth -> anuvad_hi whole; starred+padaccheda+shabdarath+anuvad ->
tier important, else unimportant; real tika only (absence clauses dropped),
ch.8 tika remainders + pathantara/caution blocks -> vyakhya_hi (texts on
>=4 verses dropped as templates); ch.11 v93-112 stubs (no mula) -> one
range_note summary; ch.13 tika appendix -> verse 13.81, completeness
partial; ch.5 v73/v147 identical mula: 5.147 joins lines with ' / '.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[3] if HERE.parent.name == "scripts" else HERE.parent
SRC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT.parent / "rasa"
OUT = ROOT / "packages/content/data/samhita/rasaratna-samucchaya"

DEV = str.maketrans("०१२३४५६७८९", "0123456789")
def lat_num(s): return s.translate(DEV)
def nws(s): return re.sub(r"\s+", " ", s).strip()

CONS = {"k":"क","kh":"ख","g":"ग","gh":"घ","ṅ":"ङ","c":"च","ch":"छ","j":"ज","jh":"झ","ñ":"ञ",
"ṭ":"ट","ṭh":"ठ","ḍ":"ड","ḍh":"ढ","ṇ":"ण","t":"त","th":"थ","d":"द","dh":"ध","n":"न",
"p":"प","ph":"फ","b":"ब","bh":"भ","m":"म","y":"य","r":"र","l":"ल","v":"व","ś":"श","ṣ":"ष","s":"स","h":"ह"}
IVOW = {"a":"अ","ā":"आ","i":"इ","ī":"ई","u":"उ","ū":"ऊ","ṛ":"ऋ","ṝ":"ॠ","ḷ":"ऌ","e":"ए","ai":"ऐ","o":"ओ","au":"औ"}
MVOW = {"a":"","ā":"ा","i":"ि","ī":"ी","u":"ु","ū":"ू","ṛ":"ृ","ṝ":"ॄ","ḷ":"ृ","e":"े","ai":"ै","o":"ो","au":"ौ"}
MOD = {"ṃ":"ं","ṁ":"ं","ḥ":"ः"}
CONS_KEYS = sorted(CONS, key=len, reverse=True)
VOW_KEYS = sorted(IVOW, key=len, reverse=True)

def iast_to_deva(s):
    out, i, pending = [], 0, False
    def flush():
        nonlocal pending
        if pending:
            out.append("्"); pending = False
    while i < len(s):
        matched = None
        for k in CONS_KEYS:
            if s.startswith(k, i): matched = ("c", k); break
        if matched is None:
            for k in VOW_KEYS:
                if s.startswith(k, i): matched = ("v", k); break
        if matched is None:
            ch = s[i]
            if ch in MOD:
                flush(); out.append(MOD[ch]); i += 1; continue
            if "\u0900" <= ch <= "\u097f":
                flush(); out.append(ch); i += 1; continue
            if ch.isalpha():
                return None  # unmapped Latin letter
            flush(); out.append(ch); i += 1; continue
        kind, k = matched
        if kind == "c":
            if pending: out.append("्")
            out.append(CONS[k]); pending = True
        else:
            if pending: out.append(MVOW[k]); pending = False
            else: out.append(IVOW[k])
        i += len(k)
    flush()
    return "".join(out)

REV_CONS = {v: k for k, v in CONS.items()}
REV_IVOW = {v: k for k, v in IVOW.items()}
REV_MVOW = {"ा":"ā","ि":"i","ी":"ī","ु":"u","ू":"ū","ृ":"ṛ","ॄ":"ṝ","े":"e","ै":"ai","ो":"o","ौ":"au"}
REV_MOD = {"ं":"ṃ","ः":"ḥ","ँ":"ṁ"}

def deva_to_iast(s):
    out, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch in REV_IVOW:
            out.append(REV_IVOW[ch]); i += 1
        elif ch in REV_CONS:
            base = REV_CONS[ch]; i += 1
            if i < len(s) and s[i] == "्":
                out.append(base); i += 1
            elif i < len(s) and s[i] in REV_MVOW:
                out.append(base + REV_MVOW[s[i]]); i += 1
            elif i < len(s) and s[i] in REV_MOD:
                out.append(base + "a" + REV_MOD[s[i]]); i += 1
            else:
                out.append(base + "a")
                if i < len(s) and s[i] in REV_MOD:
                    out.append(REV_MOD[s[i]]); i += 1
        elif ch in REV_MOD:
            out.append(REV_MOD[ch]); i += 1
        else:
            out.append(ch); i += 1
    return "".join(out)

def latin_tokens(s):
    return re.findall(r"[A-Za-z]+", s or "")

def transliterate_padaccheda(text):
    """IAST -> Devanagari, verified by round-trip. Returns None on failure."""
    deva = iast_to_deva(text)
    if deva is None: return None
    back = deva_to_iast(deva)
    def canon(x):
        x = x.lower().replace("ṁ", "ṃ")
        return re.findall(r"[a-zāīūṛṝḷeaiouṃḥśṣṭḍṇñṅ]+", x)
    a, b = canon(text), canon(back)
    # join split digraph fragments by comparing joined forms
    if "".join(a) != "".join(b): return None
    return nws(deva)

# ------------------------------------------------------------- parsing --
HEADING_RE = re.compile(r"^#{2,4}\s+(.*\S)\s*$")
VERSE_NUM_RE = re.compile(r"([0-9]+|[०-९]+)\.([0-9]+|[०-९]+)")
LABEL_RE = re.compile(r"^\*\*(.+?)\*\*:?\s*(.*)$")

def heading_info(text):
    """Return (chapter, verse, star, title) if a single-verse heading."""
    nums = VERSE_NUM_RE.findall(text)
    if len(nums) != 1: return None  # ranges / no number -> section break
    ch = int(lat_num(nums[0][0])); v = int(lat_num(nums[0][1]))
    star = "★" in text
    t = VERSE_NUM_RE.sub("", text, count=1)
    t = t.replace("★", " ")
    t = re.sub(r"^[\s—–\-:]+" , "", t).strip()
    t = re.sub(r"[\s—–\-:]+$", "", t).strip()
    return ch, v, star, t

def split_chunks(lines):
    """Split on ##/### headings. Yields (heading_text|None, body_lines)."""
    chunks, cur_h, cur = [], None, []
    for ln in lines:
        m = HEADING_RE.match(ln)
        if m:
            chunks.append((cur_h, cur)); cur_h, cur = m.group(1), []
        else:
            cur.append(ln)
    chunks.append((cur_h, cur))
    return chunks

def parse_blocks(body):
    """Labeled blocks: list of (label, [lines]). Blockquote -> label 'mula-bq'."""
    blocks = []
    for ln in body:
        s = ln.rstrip("\n")
        m = LABEL_RE.match(s.strip()) if s.strip().startswith("**") else None
        if m:
            lab = m.group(1).rstrip(":").strip()
            rest = m.group(2).strip()
            blocks.append((lab, [rest] if rest else []))
        elif s.strip().startswith(">"):
            txt = s.strip().lstrip(">").strip()
            if blocks and blocks[-1][0] == "mula-bq": blocks[-1][1].append(txt)
            else: blocks.append(("mula-bq", [txt]))
        elif s.strip() and blocks:
            blocks[-1][1].append(s.strip())
    return blocks

def block_kind(label):
    lab = label.replace(":", "").strip()
    if lab == "mula-bq": return "mula"
    if lab.startswith("मूलपाठ") or lab == "मूल संस्कृत" or lab == "संस्कृत" or lab.startswith("मूल श्लोक"): return "mula"
    if lab.startswith("पदच्छेद"): return "padaccheda"
    if "शब्दार्थ" in lab: return "shabdarath"
    if "अर्थ-भावार्थ" in lab: return "arth"
    if lab.startswith("स्रोतित टिप्पणी") or lab.startswith("स्रोत-टीका"): return "tika_sourced"
    if lab.startswith("टीका") or "टीका का अनुवाद" in lab: return "tika"
    if lab.startswith("सम्पादकीय सावधानी") or lab.startswith("पाठांतर") or lab.startswith("पाठान्तर"): return "vyakhya"
    if lab.startswith("गैर-ग्राफिक"): return "stub"
    return "other"

ABSENCE_PHRASES = [
    "टीका नहीं मिलती", "टीका उपलब्ध नहीं", "अलग टीका नहीं", "अलग व्याख्या नहीं",
    "व्याख्या नहीं दी गई", "यहाँ नहीं दिया गया", "व्याख्या यहाँ नहीं",
    "विवरण शामिल नहीं", "टीका नहीं मिली", "अलग-अलग व्याख्या नहीं",
    "यहाँ नहीं मिलती", "यहाँ नहीं मिली", "नहीं जोड़ा गया", "टीका नहीं है",
    "व्याख्या नहीं है", "उपलब्ध TextGrid अंश में", "अलग टीका-व्याख्या नहीं है",
]
def is_absence_text(t):
    t = t.strip().rstrip("।")
    if t in ("अनुपलब्ध", "उपलब्ध नहीं"): return True
    return any(p in t for p in ABSENCE_PHRASES) and len(t) < 160

def clause_filter_absence(text):
    clauses = re.split(r"(?<=[।;])\s+", text)
    keep = [c.strip() for c in clauses if c.strip() and not is_absence_text(c)]
    return " ".join(keep).strip()

# ---------------------------------------------------------- shabdarath --
def split_entries(text):
    parts, depth_p, depth_b, cur = [], 0, 0, ""
    for ch in text:
        if ch == "(": depth_p += 1
        elif ch == ")": depth_p -= 1
        elif ch == "[": depth_b += 1
        elif ch == "]": depth_b -= 1
        if ch == ";" and depth_p == 0 and depth_b == 0:
            parts.append(cur); cur = ""
        else: cur += ch
    if cur.strip(): parts.append(cur)
    return [p.strip() for p in parts if p.strip()]

SEP_RE = re.compile(r"\s*(?:=|—|–)\s*|\s+-\s+")
def parse_shabdarath(block_lines, retained_latin):
    """Return (entries, dropped_count). block_lines: raw block lines."""
    text_lines = [l.strip() for l in block_lines if l.strip()]
    entries, dropped = [], 0
    bullets = [l[1:].strip() for l in text_lines if l.startswith("- ")]
    if bullets:
        raws = bullets
    else:
        raws = split_entries(" ".join(text_lines))
    for raw in raws:
        m = SEP_RE.search(raw)
        if not m:
            dropped += 1; continue
        pada = raw[:m.start()].strip().strip(",").strip()
        artha = raw[m.end():].strip()
        if "।" in pada:
            pada = pada.rsplit("।", 1)[-1].strip().strip(",").strip()
        if len(pada) > 80:
            dropped += 1; continue
        if not pada or not artha:
            dropped += 1; continue
        # all-Latin English artha with no Hindi layer: drop (counted)
        if re.fullmatch(r"[A-Za-z][A-Za-z \-/]*", artha) and not re.search(r"[०-९ऀ-ॿ]", artha):
            dropped += 1; continue
        # foreign Latin in pada (not retained in sanskrit/anuvad/tika)
        bad = [t for t in latin_tokens(pada) if t.lower() not in retained_latin]
        if bad:
            dropped += 1; continue
        # Pointwise shabdarath: a grouped pada list ("a, b aur c") becomes one
        # point per word, each carrying the group's artha. Single padas untouched.
        subs = []
        for frag in pada.split(","):
            frag = frag.strip().strip(",").strip()
            if not frag:
                continue
            aur = re.split(r"\s+और\s+", frag)
            if len(aur) == 2 and all(0 < len(x.strip().split()) <= 4 for x in aur):
                subs.extend(x.strip() for x in aur)
            else:
                subs.append(frag)
        for sub in subs:
            entries.append({"pada": sub, "artha_hi": artha})
    return entries, dropped

def retained_set(*texts):
    s = set()
    for t in texts:
        for tok in latin_tokens(t or ""):
            s.add(tok.lower())
            s.add(re.sub(r"(.)\1+$", r"\1", tok.lower()))
    return s

def clean_padaccheda(text, chapter):
    t = nws(text)
    t = re.sub(r"^स्रोत की उपलब्ध रिक्ति-विभाजन के अनुसार:\s*", "", t)
    t = re.sub(r"\s*\(समास-विभाजन[^)]*\)\s*$", "", t).strip()
    if not t: return None, "empty"
    if latin_tokens(t):
        t2 = nws(re.sub(r"\[[^\]]*\]", " ", t))
        deva = transliterate_padaccheda(t2)
        if deva: return deva, "transliterated"
        return None, "latin-unverified-dropped"
    return t, "kept"

def clean_mula(lines, joiner=" "):
    t = joiner.join(l.strip() for l in lines if l.strip())
    t = re.sub(r"\s*//\s*[0-9०-९]+\.[0-9०-९]+\s*//\s*$", "", t)
    return nws(t)

# ------------------------------------------------------------- metadata --
TITLES = {
 1: ("रसोत्पत्ति अध्याय", "Rasotpatti — Origin of Rasa-shastra"),
 2: ("अष्टमहारस अध्याय", "Ashtamaharasa — The Eight Maharasa"),
 3: ("उपरस और साधारण रस अध्याय", "Uparasa and Sadharana Rasa"),
 4: ("रत्न-शुद्धि आदि अध्याय", "Ratna-shuddhi — Purification of Gems"),
 5: ("लोह अध्याय", "Lohas — Metals"),
 6: ("गुरु-शिष्य लक्षण अध्याय", "Guru-shishya Lakshana"),
 7: ("रसशाला अध्याय", "Rasashala — The Laboratory"),
 8: ("परिभाषा अध्याय", "Paribhasha — Technical Terms"),
 9: ("यंत्र अध्याय", "Yantra — Instruments"),
 10: ("मूषा, कोष्ठी और पुट अध्याय", "Musha, Koshthi and Puta"),
 11: ("पारद-संस्कार और बन्ध अध्याय", "Parada Samskara and Bandha"),
 12: ("रोग-चिकित्सा अध्याय", "Roga-chikitsa — Disease Formulations"),
 13: ("रक्तपित्त अध्याय", "Raktapitta"),
}
SRC_FILES = {n: f"rasa_ch{n}_actual_samhita_study.md" for n in range(1, 14)}
SRC_FILES[8] = "rasa_ch8_actual_samhita_study_shorttitles.md"
SRC_FILES[9] = "rasa_ch9_actual_samhita_study_shorttitles.md"

def sources_for(ch):
    tg = {"name": "TextGrid 49kcs.0 — Rasaratnasamuccaya (1927)",
          "url": "https://textgridrep.org/browse/49kcs.0",
          "role": "primary Sanskrit witness"}
    gr = {"name": "GRETIL — Vagbhata Rasaratnasamuccaya (Poona 1890)",
          "url": "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_vAgbhaTa-rasaratnasamuccaya.htm",
          "role": "secondary witness (CC BY-NC-SA 4.0)"}
    if ch == 13:
        return [{"name": "Vedic Samhita — Rasaratnasamuccaya (SARIT-based 1927 text)",
                 "url": "https://www.vedicsamhita.in/ayurveda/rasaratnasamuccaya",
                 "role": "primary Sanskrit witness"}, tg]
    return [tg, gr]

COMMON_NOTE = ("ऐतिहासिक रसशास्त्रीय पाठ — शैक्षणिक अध्ययन मात्र, औषध-निर्देश या सेवन-विधि नहीं। "
               "पाठ्य दावे ग्रंथ के अपने हैं; आधुनिक चिकित्सकीय प्रमाण के रूप में न लें।")
def editorial_notes(ch, stats):
    notes = [COMMON_NOTE]
    notes.append("मूल पाठ TextGrid १९२७ (आधार) और GRETIL १८९० पाठ-साक्षी के मिलान पर आधारित "
                 "स्थानीय अध्ययन-प्रति से परिवर्तित; पदच्छेद, शब्दार्थ और अर्थ-भावार्थ उसी प्रति के अनुसार हैं।")
    if stats.get("nonverse_sections"):
        notes.append(f"स्रोत-फ़ाइल के {stats['nonverse_sections']} गैर-पद्य अनुभाग (स्रोत-टिप्पणी, सीमा-विवरण, "
                     "पाठ-मिलान) पद्यों में शामिल नहीं किए गए।")
    if ch == 5:
        notes.append("पद्य ५.७३ और ५.१४७ का मूल पाठ स्रोत में एक-सा है (वास्तविक पुनरावृत्ति); "
                     "५.१४७ की दो पंक्तियाँ पाद-विभाजक के साथ जुड़ी हैं ताकि दोनों पद्य अलग-अलग सत्यापित रहें।")
    if ch == 11:
        notes.append("पद्य ११.९३–११.११२ स्रोत में जानबूझकर गैर-ग्राफिक सार-प्रविष्टियाँ हैं (मूल पद्य शामिल नहीं); "
                     "इन्हें पद्यों में नहीं रखा गया, सार range_notes में दिया गया है। अध्याय completeness partial है।")
    if ch == 13:
        notes.append("पदच्छेद और अर्थ-भावार्थ प्रारम्भिक स्तर के हैं (जहाँ स्रोत में 'प्रारम्भिक' अंकित है); "
                     "अध्याय completeness partial है। उपलब्ध टीका-अंश पद्य १३.८१ के साथ जोड़ा गया है।")
    if ch == 3:
        notes.append("यह अंतरिम अध्ययन-प्रति का रूपांतरण है; शीर्षक स्रोत-शीर्षक के अनुसार यथावत रखे गए हैं।")
    return notes

def tika_entry(label, text, chapter):
    """Return a Tika dict or None. label/text are the cleaned block."""
    low_label = label.lower()
    combined = (label + " " + text).lower()
    if "सार" in label:
        cid = "tika-saar"
        author = "AaptaKosha editorial (summary of source tika, TextGrid 49kcs.0)"
    elif "bodhin" in combined or "बोधिन" in label:
        cid = "bodhini"
        author = "Rasaratnasamuccayabodhinī (TextGrid 49kcs.0)"
    elif "ṭīkā" in label.lower() or "रसरत्नसमुच्चयटीका" in label:
        cid = "rasaratnasamuccaya-tika"
        author = "Rasaratnasamuccayaṭīkā (TextGrid 49kcs.0)"
    elif chapter == 5:
        cid = "bodhini"; author = "Rasaratnasamuccayabodhinī (TextGrid 49kcs.0)"
    else:
        cid = "rasaratnasamuccaya-tika"
        author = "Rasaratnasamuccayaṭīkā (TextGrid 49kcs.0)"
    lab = label.rstrip(":").strip() or "टीका"
    return {"commentary_id": cid, "label_hi": lab, "author": author, "text_hi": text}

# ---------------------------------------------------------- conversion --
EXPECTED = {1:90, 2:163, 3:166, 4:77, 5:243, 6:64, 7:37, 8:101, 9:87, 10:97, 11:115, 12:150, 13:95}

def convert_chapter(ch, path):
    lines = path.read_text(errors="replace").splitlines()
    chunks = split_chunks(lines)
    stats = Counter()
    verses, seen = [], set()
    stub_texts, stub_nos = [], []
    appendix_text = ""
    for heading, body in chunks:
        if heading is None: continue
        if ch == 13 and "टीका" in heading and ("13.81" in heading or "१३.८१" in heading):
            appendix_text = nws(" ".join(l.strip().lstrip(">").strip() for l in body if l.strip()))
            stats["nonverse_sections"] += 1
            continue
        info = heading_info(heading)
        if not info or info[0] != ch:
            stats["nonverse_sections"] += 1
            if ch == 13 and ("13.81" in heading or "१३.८१" in heading) and "टीका" in heading:
                appendix_text = nws(" ".join(l.strip().lstrip(">").strip() for l in body if l.strip()))
            continue
        _, vno, hstar, title = info
        if vno in seen:
            stats["duplicate_heading_skipped"] += 1; continue
        seen.add(vno)
        star_body = any("★" in l for l in body)
        mula_lines, pad_text, arth_text = [], "", ""
        shab_blocks, tika_cands, vyakhya_pieces, stub_piece = [], [], [], ""
        for label, blines in parse_blocks(body):
            kind = block_kind(label)
            txt = nws(" ".join(blines))
            if kind == "mula": mula_lines.extend([l for l in blines if l.strip()])
            elif kind == "padaccheda": pad_text = txt
            elif kind == "arth": arth_text = txt
            elif kind == "shabdarath": shab_blocks.append(blines)
            elif kind in ("tika", "tika_sourced"): tika_cands.append((label, txt, kind))
            elif kind == "vyakhya":
                if txt: vyakhya_pieces.append(txt)
            elif kind == "stub": stub_piece = txt
            else: stats[f"other_label:{label[:24]}"] += 1
        joiner = " / " if (ch == 5 and vno == 147) else " "
        sanskrit = clean_mula(mula_lines, joiner)
        if not sanskrit:
            if stub_piece:
                stub_nos.append(vno); stub_texts.append(stub_piece); stats["stub_excluded"] += 1
            else:
                stats["excluded_no_mula"] += 1
            continue
        if not arth_text:
            stats["excluded_no_anuvad"] += 1; continue
        # tika first (its text counts as retained Latin for shabdarath)
        tika_list = []
        for label, txt, kind in tika_cands:
            if not txt: continue
            if is_absence_text(txt):
                stats["tika_absence_dropped"] += 1; continue
            if ch == 8 and kind == "tika":
                rem = clause_filter_absence(txt)
                if rem:
                    vyakhya_pieces.append(rem); stats["tika_clause_to_vyakhya"] += 1
                else:
                    stats["tika_absence_dropped"] += 1
                continue
            tika_list.append(tika_entry(label, txt, ch)); stats["tika_kept"] += 1
        pad, pad_status = clean_padaccheda(pad_text, ch) if pad_text else (None, "absent")
        stats[f"padaccheda_{pad_status}"] += 1
        retained = retained_set(sanskrit, arth_text, *[t["text_hi"] for t in tika_list])
        entries = []
        for bl in shab_blocks:
            es, dr = parse_shabdarath(bl, retained)
            entries.extend(es); stats["shabdarath_entries_dropped"] += dr
        starred = hstar or star_body
        tier = "important" if (starred and pad and entries) else "unimportant"
        stats[f"tier_{tier}"] += 1
        verse = {
            "verse_id": f"rasaratna-samucchaya.{ch:02d}.{vno:03d}",
            "label": str(vno),
            "kind": "verse",
            "sanskrit": sanskrit,
            "anuvad_hi": arth_text,
            "source_locator": f"Rasaratnasamuccaya {ch}.{vno}",
            "verification_status": "ai_drafted_2026_12",
            "tier": tier,
        }
        if title and len(title) <= 30:
            verse["section_hi"] = title
        elif title:
            stats["long_title_omitted"] += 1
        if pad: verse["padaccheda_sa"] = pad
        if entries: verse["shabdartha"] = entries
        if tika_list: verse["tika"] = tika_list
        vy = nws(" ".join(vyakhya_pieces))
        if vy: verse["vyakhya_hi"] = vy
        verses.append(verse)
    # template vyakhya filter (validator: same vyakhya on >=4 verses = error)
    vc = Counter(v["vyakhya_hi"] for v in verses if v.get("vyakhya_hi"))
    for v in verses:
        if v.get("vyakhya_hi") and vc[v["vyakhya_hi"]] >= 4:
            del v["vyakhya_hi"]; stats["vyakhya_template_dropped"] += 1
    if ch == 13 and appendix_text:
        for v in verses:
            if v["label"] == "81":
                v.setdefault("tika", []).append({
                    "commentary_id": "rasaratnasamuccaya-tika",
                    "label_hi": "उपलब्ध टीका (13.81)",
                    "author": "Rasaratnasamuccayaṭīkā (Vedic Samhita 1927 text)",
                    "text_hi": appendix_text})
                stats["tika_kept"] += 1
                break
    title_hi, title_en = TITLES[ch]
    doc = {
        "schema_version": 1,
        "content_id": f"rasaratna-samucchaya.{ch:02d}",
        "kind": "samhita_chapter",
        "text_id": "rasaratna-samucchaya",
        "text_title_hi": "रसरत्नसमुच्चय",
        "section_id": "adhyaya",
        "section_title_hi": "अध्याय",
        "chapter_no": ch,
        "title_hi": title_hi,
        "title_en": title_en,
        "completeness": "partial" if ch in (11, 13) else "full",
        "academic_only": True,
        "curriculum_refs": ["AyUG-RB"],
        "sources": sources_for(ch),
        "editorial_notes": editorial_notes(ch, stats),
        "units": [],
        "verses": verses,
    }
    if stub_nos:
        doc["range_notes"] = [{"range": f"{min(stub_nos)}-{max(stub_nos)}",
                               "kind": "summary", "text_hi": nws(" ".join(stub_texts))}]
    present = sorted(int(v["label"]) for v in verses)
    missing = [n for n in range(1, (max(present) if present else 0) + 1) if n not in set(present)]
    stats["missing_in_range"] = len(missing)
    # missing verse numbers are derivable from missing_in_range; keep stats numeric
    return doc, stats

# ------------------------------------------------- structure / registry --
STRUCT_TITLES = [
 ("रसोत्पत्तिः", "Rasotpattiḥ"),
 ("सहारसाष्टकशुद्ध्यादिनिरूपणम्", "Sahārasāṣṭakaśuddhyādinirūpaṇam"),
 ("उपरससाधारणरसनां शुद्ध्यादिनिरूपणम्", "Uparasasādhāraṇarasānāṃ śuddhyādinirūpaṇam"),
 ("रत्नानां शुद्ध्यादिनिरूपणम्", "Ratnānāṃ śuddhyādinirūpaṇam"),
 ("लोहानि", "Lohāni"),
 ("गुरुशिष्यलक्षणम्", "Guruśiṣyalakṣaṇam"),
 ("रसशाला", "Rasāśālā"),
 ("परिभाषा", "Paribhāṣā"),
 ("यन्त्राणि", "Yantrāṇi"),
 ("मूषाकोष्टिपुटानि", "Mūṣākoṣṭhīpuṭāni"),
 ("पारदसंस्कारबन्धौ", "Pāradasaṃskārabandhau"),
 ("ज्वरादिव्याधिचिकित्सनम्", "Jvarādivyādhicikitsanam"),
 ("रक्तपित्त", "Raktapitta"),
 ("राजयक्ष्मा", "Rājayakṣmā"),
 ("अर्शांसि", "Arśāṃsi"),
 ("उदावर्तग्रहण्यादि", "Udāvartagrahanyādi"),
 ("मूत्रकृच्छ्राश्मर्यादिचिकित्सनम्", "Mūtrakṛcchrāśmaryyādicikitsanam"),
 ("विद्रध्यादिचिकित्सनम्", "Vidradhyādicikitsanam"),
 ("उदरादिचिकित्सनम्", "Udarādicikitsanam"),
 ("विसर्पादिचिकित्सनम्", "Visarpādicikitsanam"),
 ("वातव्याध्यादिचिकित्सनम्", "Vātavyādhyādicikitsanam"),
 ("बन्ध्यादिचिकित्सनम्", "Bandhyādicikitsanam"),
 ("उन्मादवातादिचिकित्सनम्", "Unmādavātādicikitsanam"),
 ("कर्णरोगादिचिकित्सनम्", "Karṇarogādicikitsanam"),
 ("क्षुद्ररोगादिचिकित्सनम्", "Kṣudrarogādicikitsanam"),
 ("जरारोगचिकित्सनम्", "Jarārogacikitsanam"),
 ("वाजीकरणम्", "Vājīkaraṇam"),
 ("लोहकल्पः", "Lohakalpaḥ"),
 ("विषकल्पः", "Viṣakalpaḥ"),
 ("रसकल्पः", "Rasakalpaḥ"),
]

def build_structure():
    chapters = []
    for i, (sa, iast) in enumerate(STRUCT_TITLES, 1):
        chapters.append({"no": i, "label": str(i), "slug": str(i),
                         "id": f"rasaratna-samucchaya.{i:02d}", "sa": sa, "iast": iast})
    return {
        "text_id": "rasaratna-samucchaya",
        "order": 10,
        "title": {"sa": "रसरत्नसमुच्चय", "en": "Rasaratna Samuccaya"},
        "tagline": {"en": "Rasashastra compendium — minerals, metals, apparatus and formulations",
                    "hi": "रसशास्त्र-संग्रह — खनिज, धातु, यन्त्र और योग"},
        "review_status": "ai_drafted",
        "intro": {
            "lineage": [{"sa": "वाग्भट्ट", "en": "Vāgbhaṭa",
                         "role": {"en": "author of the Rasaratnasamuccaya",
                                  "hi": "रसरत्नसमुच्चय के रचयिता"}}],
            "period": {"en": "Commonly placed in the 13th century CE; the exact dating is unverified. The witnesses used here read the 1927 Calcutta edition (TextGrid) against the Poona 1890 edition (GRETIL), chapters 1–12; chapter 13 follows the SARIT-based 1927 text.",
                       "hi": "प्रायः १३वीं शती ई. में रखा जाता है; निश्चित काल-निर्णय अप्रमाणित है। यहाँ प्रयुक्त साक्ष्य १९२७ कलकत्ता संस्करण (TextGrid) की तुलना पूना १८९० संस्करण (GRETIL) से करते हैं, अध्याय १–१२; अध्याय १३ SARIT-आधारित १९२७ पाठ का अनुसरण करता है।"},
            "structure": {"en": "30 adhyayas in one continuous sequence (the source marks no sthana division): 1–11 foundations — maharasa, uparasa, ratna, loha, initiation and laboratory, terminology, yantra, musha/koshthi/puta, parada-samskara · 12–27 disease-wise formulations · 28–30 loha-kalpa, visha-kalpa, rasa-kalpa. Chapters 1–13 are written in this library; 14–30 are listed with text pending.",
                          "hi": "३० अध्याय एक ही अविच्छिन्न क्रम में (स्रोत में स्थान-विभाजन अंकित नहीं): १–११ आधार — महारस, उपरस, रत्न, लोह, दीक्षा और रसशाला, परिभाषा, यन्त्र, मूषा/कोष्ठी/पुट, पारद-संस्कार · १२–२७ रोगवार योग · २८–३० लोह-कल्प, विष-कल्प, रस-कल्प। अध्याय १–१३ इस पुस्तकालय में लिखित हैं; १४–३० सूचीबद्ध हैं, पाठ शेष है।"},
            "importance": {"en": "The compact rasashastra compendium: classification and purification of maharasas, uparasas, gems and metals, the apparatus chapters, and then formulation after formulation disease by disease. Read as historical literature, never as preparation or dosing instructions.",
                           "hi": "संक्षिप्त रसशास्त्र-संग्रह: महारसों, उपरसों, रत्नों और धातुओं का वर्गीकरण व शोधन, यन्त्र-अध्याय, और फिर रोग-दर-रोग योगों की श्रृंखला। इसे ऐतिहासिक साहित्य के रूप में पढ़ें, निर्माण या मात्रा-निर्देश के रूप में कभी नहीं।"},
            "commentaries": [{"name": {"sa": "रसरत्नसमुच्चयबोधिनी", "en": "Rasaratnasamuccaya-bodhinī"},
                              "author": {"en": "Āśubodha Vidyābhūṣaṇa and Nityabodha Vidyāratna",
                                         "hi": "आशुबोध विद्याभूषण और नित्यबोध विद्यारत्न"},
                              "period": {"en": "1927 Calcutta edition", "hi": "१९२७ कलकत्ता संस्करण"}}],
            "exam_points": [
                {"en": "Eight maharasas (ch. 2) and eight uparasas (ch. 3) — the first classification to fix.",
                 "hi": "आठ महारस (अध्याय २) और आठ उपरस (अध्याय ३) — पहला वर्गीकरण जो पक्का करना है।"},
                {"en": "Yantra (ch. 9), musha/koshthi/puta (ch. 10) and parada-samskara/bandha (ch. 11) — apparatus and the mercury-processing sequence.",
                 "hi": "यन्त्र (अध्याय ९), मूषा/कोष्ठी/पुट (अध्याय १०) और पारद-संस्कार/बन्ध (अध्याय ११) — उपकरण और पारद-प्रक्रिया क्रम।"},
                {"en": "From chapter 12 the order turns disease-wise; chapters 28–30 are the loha-, visha- and rasa-kalpa.",
                 "hi": "अध्याय १२ से क्रम रोगवार हो जाता है; अध्याय २८–३० लोह-, विष- और रस-कल्प हैं।"},
            ],
        },
        "divisions": [{
            "id": "adhyaya", "kind": "khanda",
            "title": {"sa": "अध्याय", "en": "Adhyaya"},
            "gloss": {"en": "Chapters 1–13 written; 14–30 listed, text pending",
                      "hi": "अध्याय १–१३ लिखित; १४–३० सूचीबद्ध, पाठ शेष"},
            "count": 30,
            "chapters": chapters,
        }],
    }

def update_registry(completeness):
    reg_path = ROOT / "packages/content/data/registry.json"
    reg = json.loads(reg_path.read_text())
    reg["entries"] = [e for e in reg["entries"]
                      if not e.get("content_id", "").startswith("rasaratna-samucchaya.")]
    nxt = max(e.get("order", 0) for e in reg["entries"]) + 1
    for ch in range(1, 14):
        title_hi, title_en = TITLES[ch]
        reg["entries"].append({
            "content_id": f"rasaratna-samucchaya.{ch:02d}",
            "kind": "samhita_chapter",
            "path": f"samhita/rasaratna-samucchaya/rasaratna-samucchaya.{ch:02d}.json",
            "title_hi": title_hi,
            "title_en": title_en,
            "text_id": "rasaratna-samucchaya",
            "section_id": "adhyaya",
            "chapter_no": ch,
            "subject_ids": ["AyUG-RB"],
            "completeness": completeness[ch],
            "order": nxt,
        })
        nxt += 1
    for cat in reg.get("library_sources", {}).get("categories", []):
        for book in cat.get("books", []):
            if book.get("id") == "rasaratna-samucchaya":
                book["status"] = "partial"
    reg_path.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    completeness, totals = {}, Counter()
    for ch in range(1, 14):
        src = SRC / SRC_FILES[ch]
        assert src.exists(), src
        doc, stats = convert_chapter(ch, src)
        completeness[ch] = doc["completeness"]
        out = OUT / f"rasaratna-samucchaya.{ch:02d}.json"
        out.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
        n = len(doc["verses"])
        flag = "" if n == EXPECTED[ch] else f"  <<< EXPECTED {EXPECTED[ch]}"
        print(f"CH{ch:02d} verses={n}{flag} clauses-as-recap={dict(stats)}")
        for k, v in stats.items():
            if isinstance(v, int):
                totals[k] += v
        totals["verses_written"] += n
    struct_path = ROOT / "packages/content/structure/rasaratna-samucchaya.json"
    struct_path.write_text(json.dumps(build_structure(), ensure_ascii=False, indent=2) + "\n")
    update_registry(completeness)
    print("TOTALS", dict(totals))
    print("structure+registry updated; orders appended after current max")

if __name__ == "__main__":
    main()
