#!/usr/bin/env python3
"""Convert merged Madhava Nidana purna-note markdown (packages/content/review/
madhava-nidana-notes/) into live SamhitaChapter Read JSON.

Follows packages/content/scripts/convert-sharangadhara-live.py precedent:
verse / padaccheda / shabdartha / Hindi (anuvad) / Madhukosha tika layers,
units from the note preamble, range_notes from section summaries, tables and
chapter summary to study_aids, shared tika_blocks for repeated/group tika.

Chapters 1-17: existing raw samhita files keep their sanskrit readings,
verse_ids, labels, vyakhya, source_locator and old tika entries; notes layers
are merged onto verses matched by fuzzy sanskrit alignment.
Chapters 18-70: built from the notes (mula as printed in the notes).
"""
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REVIEW = ROOT / "packages/content/review/madhava-nidana-notes"
DATA = ROOT / "packages/content/data/samhita/madhava-nidana"

PLACEHOLDER = None

ABSENCE_MARKERS = [
    "टीका नहीं मिलती", "टीका उपलब्ध नहीं", "अलग टीका नहीं", "अलग व्याख्या नहीं",
    "व्याख्या नहीं दी गई", "यहाँ नहीं दिया गया", "व्याख्या यहाँ नहीं",
    "पद-व्याख्या नहीं", "शब्द-व्याख्या नहीं", "पृथक् पदशः व्याख्या",
    "कुछ भी जोड़ा नहीं गया", "कुछ नहीं गढ़ा गया", "यहाँ नहीं जोड़ी गई",
    "उतना ही रखा गया है", "यह भाग आंशिक है", "केवल यही सम्बन्धित भाग है",
    "विवरण शामिल नहीं", "टीका नहीं मिली", "अलग-अलग व्याख्या नहीं",
    "नहीं जोड़ा गया", "यहाँ नहीं मिलती", "यहाँ नहीं मिली",
    "मधुकोश टीका उपलब्ध नहीं", "इस पर मधुकोश टीका उपलब्ध नहीं",
    "व्याख्या नहीं दी गई है", "अलग व्याख्या यहाँ नहीं",
    "नहीं ली गई है", "नहीं लिया गया", "यहाँ नहीं ली गई", "टीका नहीं है", "व्याख्या नहीं है",
]

SANKHYA_DROP = [
    "साइट", "यहाँ ★", "★ चिह्न", "अध्ययन हेतु प्रस्तावित", "प्रस्तावित ★",
    "इस नोट", "नीचे दिए गए", "नीचे ‘Units’", "नीचे दर्ज", "blocks", "checklist",
]

LABEL_RE = re.compile(
    r"^(पदच्छेद|शब्दार्थ|हिंदी अर्थ-भावार्थ|मूल टीका)[^:\n]*:\s?(.*)$"
)

warnings = []
report = []


def note_path(ch):
    hits = sorted(REVIEW.glob(f"*adhyay{ch}_purna_note.md"))
    assert len(hits) == 1, hits
    return hits[0]


def split_top_level(text, sep=";"):
    parts, depth_paren, depth_brack, cur = [], 0, 0, ""
    for ch in text:
        if ch == "(":
            depth_paren += 1
        elif ch == ")":
            depth_paren -= 1
        elif ch == "[":
            depth_brack += 1
        elif ch == "]":
            depth_brack -= 1
        if ch == sep and depth_paren == 0 and depth_brack == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return [p.strip() for p in parts if p.strip()]


def clause_has_absence(clause):
    if any(m in clause for m in ABSENCE_MARKERS):
        return True
    if "टीका" in clause and "नहीं मिलती" in clause:
        return True
    if ("व्याख्या" in clause or "टीका" in clause) and "नहीं" in clause and ("मिलती" in clause or "दी गई" in clause):
        return True
    if "उपलब्ध" in clause and "नहीं" in clause and ("टीका" in clause or "व्याख्या" in clause):
        return True
    if re.match(r"^\(?\s*यह टीका-भाग\b.*का भाग है\.?$", clause.strip()):
        return True
    if ("अलग व्याख्या" in clause or "अलग-अलग व्याख्या" in clause) and "नहीं" in clause:
        return True
    if "पद-व्याख्या" in clause and "नहीं दी गई" in clause:
        return True
    return False


ABS = ABSENCE_MARKERS

CUE_PATS=[r'उपलब्ध[^।;]{0,80}?(?P<neg>नहीं)', r'(?:टीका|व्याख्या|शब्द-व्याख्या|पद-व्याख्या)[^।;]{0,60}?(?P<neg>नहीं)\s*(?:मिलती|मिली|दी गई|दिया|है)', r'अलग[^।;]{0,40}?(?P<neg>नहीं)\s*(?:मिलती|मिली|दी गई|दिया|है)', r'(?P<neg>नहीं)\s+(?:मिलती|मिली|दी गई|दिया|ली गई)', r'कुछ भी जोड़ा (?P<neg>नहीं)', r'कुछ (?P<neg>नहीं) गढ़ा', r'यहाँ (?P<neg>नहीं) (?:मिलती|मिली|ली गई|दिया)']
META_TOKENS=('उपलब्ध','संयुक्त','समूह-टीका','दूसरी टीका','पहली टीका','कोष्ठक','यह टीका-भाग','ई-माधव में','केवल यही','कुछ भी जोड़ा','कुछ नहीं गढ़ा')
INTRO_PATS=('इत्यादि','कहते हैं','कहा गया है','कहे गए हैं','पर्यन्त','का मत है','व्याख्या है','व्याख्या में','आरम्भ है','लक्षण कहते','की सूची का आरम्भ','कहा है','कहे जाते हैं','कहे गए','समझना चाहिए','कहा गया','उक्त है')
DANGLE={'की','के','का','में','से','पर','और','तथा','है','हैं','वहाँ','पदों','शब्दों','पद','शब्द','अलग','भी','श्लोक'}
def _dev_len(s): return len(re.sub(r'[^ऀ-ॿ]','',s or ''))
def _clause_has_abs(c):
    if clause_has_absence(c): return True
    if any(m in c for m in ("नहीं ली गई","नहीं लिया गया","टीका नहीं है","व्याख्या नहीं है")): return True
    if ("व्याख्या" in c or "टीका" in c) and "नहीं" in c and ("मिलती" in c or "दी गई" in c): return True
    return False
def _cue_pos(c):
    cand=[]
    for m in ABS:
        i=c.find(m)
        if i!=-1:
            j=m.find('नहीं')
            cand.append(i+j if j!=-1 else i)
    for p in CUE_PATS:
        mm=re.search(p,c)
        if mm: cand.append(mm.start('neg'))
    return min(cand) if cand else -1
def _trim_dangle(prefix):
    words=prefix.split()
    while words and words[-1].strip(' ,;') in DANGLE: words.pop()
    return ' '.join(words).strip()
def _paren_abs_truncate(c):
    idx=0
    while True:
        p=c.find('(',idx)
        if p==-1: return c
        close=c.find(')',p)
        seg=c[p:close] if close!=-1 else c[p:]
        if any(x in seg for x in ('नहीं मिलती','नहीं मिली','नहीं दी गई','नहीं दिया','नहीं ली गई','नहीं लिया गया','उपलब्ध नहीं','व्याख्या नहीं','टीका नहीं','नहीं है')):
            return c[:p].strip()
        if close==-1: return c
        idx=close+1
def _absence_prefix(c):
    pos=_cue_pos(c)
    if pos<=0: return ''
    seg=c[:pos]
    cand=None
    idx=seg.rfind(', पर ')
    if idx>0:
        cand=seg[:idx]
    else:
        marks=list(re.finditer(r'॥[^॥]*॥', seg))
        if marks:
            last=marks[-1]; after=seg[last.end():]
            if any(t in after for t in ('अलग','शब्दों','पदों','उपलब्ध','शब्द-व्याख्या','पद-व्याख्या')):
                cand=seg[:last.end()]
        if cand is None:
            idx2=seg.rfind(', श्लोक')
            if idx2>0 and ('पदों' in seg[idx2:] or 'अलग' in seg[idx2:]):
                cand=seg[:idx2]
        if cand is None:
            cand=_trim_dangle(seg.strip())
    cand=cand.strip()
    if _dev_len(cand)<12: return ''
    if _clause_has_abs(cand): return ''
    if any(t in cand for t in META_TOKENS): return ''
    if not any(p in cand for p in INTRO_PATS) and not re.search(r'‘[^’]{1,80}’\s*—', cand): return ''
    return cand
PURE_META=('संयुक्त समूह-टीका','संयुक्त टीका-खंड','समूह में सम्मिलित है','कोष्ठक में छपा है','कोष्ठक में दिया गया है')
def _clean_clause(c):
    c=c.strip()
    if not c: return ''
    c=_paren_abs_truncate(c)
    if not c: return ''
    if _dev_len(re.sub('[॥।]','',c))<2: return ''
    if 'केवल यही' in c and ('परिचय' in c or 'सम्बन्धित भाग' in c): return ''
    if any(p in c for p in PURE_META) and 'इत्यादि' not in c and 'कहते हैं' not in c: return ''
    if re.search(r'यह टीका-भाग\b.*(का भाग है|उत्तरार्ध है|अन्तिम भाग है|प्रथम भाग)', c) and 'कहते हैं' not in c and 'कहा गया' not in c:
        return ''
    if _clause_has_abs(c):
        return _absence_prefix(c)
    return c
def _matching_paren(t):
    depth=0
    for i,ch in enumerate(t):
        if ch=='(': depth+=1
        elif ch==')':
            depth-=1
            if depth==0: return i
    return -1
def _strip_leading_paren(t):
    while t.startswith('('):
        end=_matching_paren(t)
        if end==-1: break
        group=t[:end+1]
        if any(x in group for x in ('संयुक्त','समूह-टीका','सम्बन्धित भाग','आंशिक','कोष्ठक','यह टीका-भाग','इस श्लोक के','इस टीका-भाग')) or _cue_pos(group)>=0:
            t=t[end+1:].strip()
        else: break
    return t
def clean_tika(raw):
    if not raw or not raw.strip(): return None
    t=raw.strip()
    while t.startswith('आंशिक — '): t=t[len('आंशिक — '):].strip()
    t=_strip_leading_paren(t)
    t=re.sub(r'comm-[12]\b','',t)
    t=re.sub(r'\s*\[[^\]]*\]\s*$','',t).strip()
    kept=[]
    for sent in t.split('।'):
        s=sent.strip()
        if not re.search(r'[ऀ-ॿA-Za-z0-9]', s): continue
        # sentence-initial parenthetical handling
        if s.startswith('('):
            close=s.find(')')
            if close!=-1:
                group=s[:close+1]; rest=s[close+1:].strip()
                if any(x in group for x in ('संयुक्त','समूह-टीका','सम्बन्धित भाग','आंशिक','कोष्ठक','यह टीका-भाग','इस श्लोक के','इस टीका-भाग')) or _cue_pos(group)>=0 or _clause_has_abs(group):
                    if not rest: continue
                    s=rest
            else:
                if any(x in s for x in ('संयुक्त','समूह-टीका','सम्बन्धित भाग','कोष्ठक','यह टीका-भाग','इस श्लोक के','इस टीका-भाग')) or _cue_pos(s)>=0:
                    continue
        if s.startswith(')'): s=s[1:].strip()
        clauses=[]
        for clause in s.split(';'):
            cc=_clean_clause(clause)
            if cc: clauses.append(cc)
        if clauses: kept.append('; '.join(clauses)+'।')
    out=' '.join(kept).strip()
    out=re.sub(r'\s+',' ',out)
    while out.count('(')>out.count(')'):
        stack=[];
        for i,ch in enumerate(out):
            if ch=='(': stack.append(i)
            elif ch==')' and stack: stack.pop()
        if not stack: break
        j=stack[0]; out=(out[:j]+out[j+1:]).strip()
    while out.count(')')>out.count('(') and out.rstrip().endswith(')'): out=out.rstrip()[:-1].strip()
    out=re.sub(r'\s+',' ',out).strip()
    while out.endswith(')।') and out.count(')')>out.count('('): out=out[:-2].rstrip()+'।'
    while out.endswith(')') and out.count(')')>out.count('('): out=out[:-1].rstrip()
    while out.endswith('।।'): out=out[:-1]
    if not re.search(r'[ऀ-ॿ]',out): return None
    if _dev_len(out)<12:
        if re.search(r'‘[^’]{1,80}’\s*—', out) and not any(t in out for t in META_TOKENS) and not _clause_has_abs(out):
            return out
        return None
    return out


def clean_light(raw):
    """Appendix group text: only comm- tokens and trailing brackets removed."""
    t = re.sub(r"comm-[12]\b[^\n]{0,24}", "", raw or "")
    t = re.sub(r"comm-[12]\b", "", t)
    paras = []
    for para in re.split(r"\n\s*\n", t):
        para = re.sub(r"\s+", " ", para).strip()
        para = re.sub(r"\s*\[[^\]]*\]\s*$", "", para).strip()
        if para:
            paras.append(para)
    return "\n\n".join(paras)


def join_lines_space(text):
    return re.sub(r"\s+", " ", text or "").strip()


def paragraphs_of(segment):
    """Split a label segment into paragraphs (blank-line separated)."""
    paras, cur = [], []
    for line in (segment or "").splitlines():
        if line.strip() == "":
            if cur:
                paras.append(cur); cur = []
        else:
            cur.append(line.strip())
    if cur:
        paras.append(cur)
    return paras


def parse_shabdartha(segment, ch, label):
    lines = [ln.rstrip() for ln in (segment or "").splitlines()]
    entries_raw, has_bullets = [], False
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if s.startswith("- "):
            has_bullets = True
            entries_raw.append(s[2:].strip())
        elif entries_raw:
            entries_raw[-1] = entries_raw[-1] + " " + s
        else:
            entries_raw.append(s)
    if not has_bullets and entries_raw:
        joined = " ".join(entries_raw)
        entries_raw = split_top_level(joined, ";")
    out = []
    for e in entries_raw:
        pada = artha = ""
        for sep in (" — ", "—", " – ", "–"):
            if sep in e:
                pada, artha = e.split(sep, 1)
                break
        if not pada and ": " in e:
            pada, artha = e.split(": ", 1)
        pada, artha = pada.strip(), artha.strip()
        if not pada:
            warnings.append(f"ch{ch} {label}: shabdartha entry unparsed: {e[:80]!r}")
            continue
        out.append({"pada": pada, "artha_hi": artha})
    return out


def parse_hindi(segment):
    paras_text = []
    for para_lines in paragraphs_of(segment):
        bullets = []
        cur = None
        for ln in para_lines:
            s = ln.strip()
            if s.startswith("- "):
                if cur is not None:
                    bullets.append(cur)
                cur = s[2:].strip()
            elif cur is None:
                cur = s
            else:
                cur = cur + " " + s
        if cur is not None:
            bullets.append(cur)
        for b in bullets:
            if "साइट" in b:
                continue
            paras_text.append(b)
    return "\n".join(paras_text).strip()


def parse_body(body, ch, label):
    """Return sanskrit, tables(list of dicts), segments dict."""
    lines = body.splitlines()
    # extract markdown tables
    tables = []
    kept = []
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip()); i += 1
            caption = ""
            # caption is last kept non-empty line if it looks like a caption
            for j in range(len(kept) - 1, -1, -1):
                if kept[j].strip():
                    cand = kept[j].strip()
                    if cand.endswith(":") and len(cand) < 90 and not LABEL_RE.match(cand):
                        caption = cand[:-1].strip()
                        del kept[j]
                    break
            rows = []
            for r in block:
                cells = [c.strip() for c in r.strip().strip("|").split("|")]
                rows.append(cells)
            if len(rows) >= 2:
                header, data = rows[0], rows[1:]
                # drop separator row if present (--- cells)
                data = [r for r in data if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in r)]
                tables.append({"caption": caption, "columns": header, "rows": data})
            continue
        kept.append(lines[i]); i += 1
    # segment by labels
    segments = {}
    order = []
    sanskrit_lines = []
    current = None
    buf = []
    def flush():
        if current is not None:
            segments.setdefault(current, []).append("\n".join(buf))
    for ln in kept:
        m = LABEL_RE.match(ln.strip()) if ln.strip() else None
        # label lines are not bulleted; tika label may be at line start only
        if m and not ln.strip().startswith("-"):
            flush()
            current = m.group(1)
            order.append(current)
            buf = [m.group(2)] if m.group(2) else []
        elif current is None:
            sanskrit_lines.append(ln)
        else:
            buf.append(ln)
    flush()
    sanskrit = "\n".join(sanskrit_lines).strip("\n").strip()
    sanskrit = re.sub(r"\n{3,}", "\n\n", sanskrit)
    return sanskrit, tables, segments, order


def clean_section_hi(raw):
    t = raw or ""
    t = re.sub(r"\([^)]*साइट[^)]*\)", " ", t)
    t = t.replace("★", " ")
    t = re.sub(r"\bप्रस्तावित\b", " ", t)
    t = re.sub(r"\s+", " ", t).strip(" —-")
    return t.strip()


def parse_heading(title):
    """Return label, section_hi, star, series, kind_hint."""
    star = "★" in title
    series = "second" if "द्वितीय क्रम" in title else "main"
    label = ""
    kind = "verse"
    m = re.search(r"श्लोक\s+पूरक\s+([०-९]+)", title)
    if m:
        label = "पूरक " + m.group(1)
    else:
        m = re.search(r"(?:पूरक\s+श्लोक|श्लोक)\s+(\d+(?:-\d+)?)", title)
        if m:
            label = m.group(1)
    if "आरम्भिक पंक्ति" in title:
        kind = "prose"
    elif title.strip() == "पुष्पिका":
        kind = "colophon"
    elif title.startswith("कोष्ठकस्थ"):
        kind = "supplementary"
        kind_section = "कोष्ठकस्थ अतिरिक्त पाठ"
        return label, kind_section, star, series, kind
    elif "कोष्ठक श्लोक" in title or "कोष्ठकस्थ" in title:
        kind = "supplementary"
    section_hi = ""
    if " — " in title:
        section_hi = clean_section_hi(title.split(" — ", 1)[1])
    elif title.strip() == "पुष्पिका":
        section_hi = "पुष्पिका"
    if series == "second" and section_hi:
        section_hi = "द्वितीय क्रम — " + section_hi
    return label, section_hi, star, series, kind



def _base_numbers(spec):
    return [int(t) for t in re.findall(r"(\d+)(?:-\d+)?", str(spec))]


def parse_unit_bullet(b):
    """Return dict title, desc, series, start, end or None."""
    b = b.strip()
    if b.startswith("- "):
        b = b[2:].strip()
    series = "main"
    start = end = None
    titlepart = b
    desc = ""
    # 1) Trailing em-dash segment containing श्लोक / क्रम: "Title — श्लोक A–B",
    #    "Title — श्लोक N", "Title — द्वितीय क्रम N"
    idx = b.rfind(" — ")
    if idx > 0:
        tail = b[idx + 3:].strip()
        m = re.fullmatch(r"(प्रथम क्रम|द्वितीय क्रम)?\s*श्लोक\s*(\d+)\s*(?:[–-]\s*(\d+))?", tail)
        if m:
            series = "second" if m.group(1) == "द्वितीय क्रम" else "main"
            start = int(m.group(2))
            end = int(m.group(3)) if m.group(3) else start
            titlepart = b[:idx].rstrip(" —-")
        else:
            m = re.fullmatch(r"(प्रथम क्रम|द्वितीय क्रम)\s*(\d+)\s*(?:[–-]\s*(\d+))?", tail)
            if m:
                series = "second" if m.group(1) == "द्वितीय क्रम" else "main"
                start = int(m.group(2))
                end = int(m.group(3)) if m.group(3) else start
                titlepart = b[:idx].rstrip(" —-")
            else:
                m = re.match(r"(प्रथम क्रम|द्वितीय क्रम)?\s*श्लोक\s*(\d+)", tail)
                if m:
                    series = "second" if m.group(1) == "द्वितीय क्रम" else "main"
                    start = end = int(m.group(2))
                    titlepart = b[:idx].rstrip(" —-")
    # 2) Details dialect: "Title (श्लोक A–B): desc" / "Title (A–B)" / "Title (N)"
    if start is None:
        m = re.search(r"\(([^()]*)\)\s*(?::\s*(.*))?$", b, re.S)
        if m and re.search(r"\d", m.group(1)) and (
            "श्लोक" in m.group(1) or re.fullmatch(r"[\d,\s\-–+/]+", m.group(1))
        ):
            bases = _base_numbers(m.group(1))
            if bases:
                start, end = min(bases), max(bases)
                titlepart = b[: m.start()].strip()
                desc = (m.group(2) or "").strip()
    # 3) Trailing "अलग मुद्रित श्लोक N"
    if start is None:
        m = re.search(r"—\s*अलग मुद्रित श्लोक\s*(\d+)\s*$", b)
        if m:
            start = end = int(m.group(1))
            titlepart = b[: m.start()].rstrip(" —-")
    # 4) Trailing bare range after em-dash, optional श्लोक word
    if start is None:
        m = re.search(r"[—-]\s*(?:श्लोक\s*)?(\d+)\s*[–-]\s*(\d+)\s*$", b)
        if m and " — " in b[: m.start() + 1]:
            start, end = int(m.group(1)), int(m.group(2))
            titlepart = b[: m.start()].rstrip(" —-")
    # 5) Trailing single number after em-dash (with optional श्लोक)
    if start is None:
        m = re.search(r" —\s*(?:श्लोक\s*)?(\d+)\s*$", b)
        if m:
            start = end = int(m.group(1))
            titlepart = b[: m.start()].rstrip(" —-")
    titlepart = re.sub(r"^Unit\s*\d+\s*[—-]\s*", "", titlepart).strip()
    if not desc and " : " in titlepart:
        title, desc = titlepart.split(" : ", 1)
        title, desc = title.strip(), desc.strip()
    else:
        title = titlepart.strip()
    title = title.rstrip(":").strip()
    if start is None:
        return None
    return {"title": title, "desc": desc, "series": series, "start": start, "end": end}


def parse_summary_bullet_details(b):
    """Details-dialect summary bullet -> (a, b, text) or None.

    Dialects seen:
    - Title (A-B) — श्लोक A-B: text (incl. single (21), (23 + 23-1), (15, 15-1, 16-17))
    - श्लोक A-B: text
    - श्लोक N: text / श्लोक N ★ — Title: text (per-verse, ch28-33)
    """
    b = b.strip()
    if b.startswith("- "):
        b = b[2:].strip()
    # leading parenthesised range, then — श्लोक ...: text
    m = re.search(r"\(([^()]*)\)\s*[—-]\s*(?:प्रथम क्रम|द्वितीय क्रम)?\s*श्लोक\b[^:：]*[:：]\s*(.*)$", b, re.S)
    if m and re.search(r"\d", m.group(1)):
        bases = _base_numbers(m.group(1))
        if bases:
            return min(bases), max(bases), m.group(2).strip()
    m = re.search(r"श्लोक\s+(\d+)\s*[–-]\s*(\d+)\s*[:：]\s*(.*)$", b, re.S)
    if m:
        return int(m.group(1)), int(m.group(2)), m.group(3).strip()
    m = re.match(r"श्लोक\s+(\d+(?:-\d+)?)\b[^:：]*[:：]\s*(.*)$", b, re.S)
    if m:
        n = int(m.group(1).split("-")[0])
        return n, n, m.group(2).strip()
    m = re.search(r"\((\d+)\s*[–-]\s*(\d+)\)\s*[—-]\s*(.*)$", b, re.S)
    if m:
        return int(m.group(1)), int(m.group(2)), m.group(3).strip()
    return None


def clean_summary_text(tx):
    """Heading-dialect summary: drop leading 'श्लोक N ★ —' / 'N ★ प्रस्तावित —' label."""
    tx = (tx or "").strip()
    tx = re.sub(r"^(?:श्लोक\s*)?\d+(?:-\d+)?\s*(?:★[^—-]*)?\s*[—-]\s*", "", tx)
    return re.sub(r"\s+", " ", tx).strip()

def parse_sankhya(text):
    lines = [ln for ln in text.splitlines() if ln.startswith(">") and "संख्या-टिप्पणी" in ln]
    if not lines:
        return ""
    joined = " ".join(re.sub(r"^>\s?", "", ln) for ln in lines)
    joined = re.sub(r"^.*?संख्या-टिप्पणी:\s*", "", joined)
    kept = []
    for sent in joined.split("।"):
        s = sent.strip()
        if not s:
            continue
        if any(mk in s for mk in SANKHYA_DROP):
            continue
        kept.append(s + "।")
    return " ".join(kept).strip()


def bullets_of(body):
    out = []
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith("- "):
            out.append(s)
    return out


def parse_note(ch):
    text = note_path(ch).read_text()
    # sections by ## / ### headings
    heads = list(re.finditer(r"(?m)^(#{2,3})\s+(.+?)\s*$", text))
    sections = []
    for idx, m in enumerate(heads):
        start = m.end()
        end = heads[idx + 1].start() if idx + 1 < len(heads) else len(text)
        sections.append({
            "level": len(m.group(1)),
            "title": m.group(2).strip(),
            "body": text[start:end],
        })
    units_raw = []
    summaries_raw = []          # explicit surviving bullet strings
    summary_dialect = None      # 'details' | 'heading'
    # details dialect in preamble
    for m in re.finditer(r"<details><summary>▶\s*Units.*?</summary>(.*?)</details>", text, re.S):
        units_raw = bullets_of(m.group(1))
        summary_dialect = "details"
    for m in re.finditer(r"<details><summary>▶\s*Section summaries.*?</summary>(.*?)</details>", text, re.S):
        summaries_raw = bullets_of(m.group(1))
    verses = []
    tika_avaran = ""
    saranii_dropped = ""
    saransh = ""
    sources_raw = ""
    appendix = []   # (title, body)
    for sec in sections:
        title, body = sec["title"], sec["body"]
        if title.startswith("Units"):
            units_raw = bullets_of(body)
            if summary_dialect is None:
                summary_dialect = "heading"
            continue
        if title.startswith("Section summaries"):
            summaries_raw = bullets_of(body)
            if summary_dialect is None:
                summary_dialect = "heading"
            continue
        if title == "पाठ":
            continue
        if "टिप्पणी — टीका-आवरण" in title:
            tika_avaran = join_lines_space(body)
            continue
        if "टिप्पणी — सारणी" in title:
            saranii_dropped = join_lines_space(body)
            continue
        if title == "सारांश":
            saransh = body
            continue
        if title == "स्रोत":
            sources_raw = bullets_of(body)
            continue
        if sec["level"] == 3 and (title.startswith("समूह") or title.startswith("स्रोत-समूह")):
            appendix.append((title, body))
            continue
        if title.startswith("मधुकोश") and "समूह" in title:
            continue  # appendix container heading; intro dropped
        if "पदच्छेद:" in body or re.search(r"(?m)^पदच्छेद:", body):
            label, section_hi, star, series, kind = parse_heading(title)
            sanskrit, tables, segments, order = parse_body(body, ch, label or title[:30])
            def seg(name):
                vals = segments.get(name) or []
                return "\n".join(vals) if vals else ""
            pada = join_lines_space(seg("पदच्छेद"))
            shabda_seg = seg("शब्दार्थ")
            hindi_seg = seg("हिंदी अर्थ-भावार्थ")
            tika_seg = seg("मूल टीका")
            verses.append({
                "heading": title, "label": label, "section_hi": section_hi,
                "star": star, "series": series, "kind_hint": kind,
                "sanskrit": sanskrit.strip(), "padaccheda": pada,
                "shabdartha_raw": shabda_seg, "hindi_raw": hindi_seg,
                "tika_raw": tika_seg, "tables": tables,
                "has_padaccheda": bool(pada),
            })
            continue
        if ch == 69 and title == "पुष्पिका":
            verses.append({
                "heading": title, "label": "", "section_hi": "पुष्पिका",
                "star": False, "series": "main", "kind_hint": "colophon",
                "sanskrit": join_lines_space(body), "padaccheda": "",
                "shabdartha_raw": "", "hindi_raw": "", "tika_raw": "",
                "tables": [], "has_padaccheda": False,
            })
            continue
        # everything else: unit separators / containers -> ignored
    units = []
    for b in units_raw:
        u = parse_unit_bullet(b)
        if u:
            units.append(u)
        else:
            warnings.append(f"ch{ch}: unit bullet unparsed: {b[:90]!r}")
    range_notes = []
    if summary_dialect == "details":
        for b in summaries_raw:
            r = parse_summary_bullet_details(b)
            if r:
                a, bb, tx = r
                range_notes.append({"range": f"{a}-{bb}", "kind": "summary", "text_hi": tx})
            else:
                warnings.append(f"ch{ch}: section summary unparsed: {b[:90]!r}")
    elif summary_dialect == "heading":
        for b in summaries_raw:
            tx = b[2:].strip() if b.startswith("- ") else b.strip()
            m = re.match(r"(?:श्लोक\s*)?(\d+)\b", tx)
            n = m.group(1) if m else "?"
            range_notes.append({"range": f"{n}-{n}", "kind": "summary", "text_hi": clean_summary_text(tx)})
    return {
        "ch": ch, "verses": verses, "units": units, "range_notes": range_notes,
        "tika_avaran": tika_avaran, "saranii_dropped": saranii_dropped,
        "saransh": saransh, "sources_raw": sources_raw,
        "appendix": appendix, "sankhya": parse_sankhya(text),
        "summary_dialect": summary_dialect,
    }


def base_number(label):
    m = re.match(r"^(\d+)", label or "")
    return int(m.group(1)) if m else None


def assign_units(units, verses_meta):
    """verses_meta: list of dicts with verse_id,label,series. Returns list of lists of verse_ids."""
    buckets = [[] for _ in units]
    prev = 0
    for vm in verses_meta:
        bn = base_number(vm.get("label"))
        found = None
        if bn is not None:
            for i, u in enumerate(units):
                if u["series"] == vm.get("series", "main") and u["start"] <= bn <= u["end"]:
                    found = i; break
        if found is None:
            found = prev
        if not units:
            continue
        buckets[found].append(vm["verse_id"])
        prev = found
    return buckets


def build_note_verse(nv, cid, pos, ch):
    vid = f"{cid}.{pos:02d}"
    v = {"verse_id": vid}
    _lab = nv["label"]
    if not _lab:
        _lab = "पुष्पिका" if nv["kind_hint"] == "colophon" else ("आरम्भिक पंक्ति" if nv["kind_hint"] == "prose" else nv["heading"].strip())
    v["label"] = _lab
    v["kind"] = nv["kind_hint"]
    if nv.get("section_hi"):
        v["section_hi"] = nv["section_hi"]
    v["sanskrit"] = nv["sanskrit"]
    hindi = parse_hindi(nv["hindi_raw"]) if nv["hindi_raw"] else ""
    is_pushpika69 = (nv["kind_hint"] == "colophon" and not nv["has_padaccheda"])
    if hindi:
        v["anuvad_hi"] = hindi
    if not is_pushpika69:
        v["tier"] = "important" if nv["star"] else "unimportant"
    if nv["padaccheda"]:
        v["padaccheda_sa"] = nv["padaccheda"]
    if nv["shabdartha_raw"]:
        sa = parse_shabdartha(nv["shabdartha_raw"], ch, nv["label"] or nv["heading"][:20])
        if sa:
            v["shabdartha"] = sa
    tika_text = clean_tika(nv["tika_raw"]) if nv["tika_raw"] else None
    if tika_text:
        v["tika"] = [{
            "commentary_id": "madhukosha",
            "label_hi": "मूल टीका (मधुकोश)",
            "text_hi": tika_text,
        }]
    meta = {"verse_id": vid, "label": nv["label"], "series": nv["series"],
            "star": nv["star"], "heading": nv["heading"]}
    return v, meta


def apply_appendix(verses, metas, appendix, ch):
    """Returns list of tika_block dicts (block_id assigned later)."""
    blocks = []
    if ch != 69 or not appendix:
        return blocks
    by_series_label = {}
    for v, meta in zip(verses, metas):
        by_series_label.setdefault((meta["series"], base_number(meta["label"])), []).append(v["verse_id"])
    pushpika_vid = None
    for v, meta in zip(verses, metas):
        if v["kind"] == "colophon":
            pushpika_vid = v["verse_id"]
    for title, body in appendix:
        text = clean_light(body)
        if not text:
            continue
        if "पुष्पिका" in title and pushpika_vid:
            for v in verses:
                if v["verse_id"] == pushpika_vid:
                    v.setdefault("tika", []).append({
                        "commentary_id": "madhukosha",
                        "label_hi": "मूल टीका (मधुकोश)",
                        "text_hi": text,
                    })
            continue
        series = "second" if "द्वितीय क्रम" in title else "main"
        m = re.search(r"श्लोक\s*(\d+)(?:\s*[–-]\s*(\d+))?", title)
        if not m:
            warnings.append(f"ch69 appendix heading unparsed: {title[:80]!r}")
            continue
        a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else a
        vids = []
        for n in range(a, b + 1):
            vids.extend(by_series_label.get((series, n), []))
        if not vids:
            warnings.append(f"ch69 appendix no verses for {title[:80]!r}")
            continue
        title_hi = re.sub(r"^स्रोत-समूह\s*\d+\s*—\s*", "", title)
        title_hi = re.sub(r"^समूह\s*\d+\s*—\s*", "", title_hi).strip()
        blk = {
            "range": f"{a}-{b}" if a != b else f"{a}",
            "title_hi": title_hi,
            "entries": [{
                "commentary_id": "madhukosha",
                "label_hi": "मूल टीका (मधुकोश)",
                "text_hi": text,
            }],
            "verse_ids": vids,
        }
        blocks.append(blk)
    return blocks


def group_identical_tika(verses):
    """Move inline madhukosha tika texts repeated >=4 times into shared blocks."""
    groups = {}
    for idx, v in enumerate(verses):
        for e in v.get("tika", []):
            if e.get("commentary_id") == "madhukosha":
                groups.setdefault(e["text_hi"], []).append(idx)
    blocks = []
    for text, idxs in groups.items():
        if len(idxs) >= 4:
            vids = [verses[i]["verse_id"] for i in idxs]
            blocks.append({
                "entries": [{
                    "commentary_id": "madhukosha",
                    "label_hi": "मूल टीका (मधुकोश)",
                    "text_hi": text,
                }],
                "verse_ids": vids,
                "_idxs": idxs,
            })
            for i in idxs:
                verses[i]["tika"] = [e for e in verses[i].get("tika", [])
                                      if not (e.get("commentary_id") == "madhukosha" and e["text_hi"] == text)]
                if not verses[i].get("tika"):
                    verses[i].pop("tika", None)
    return blocks


def finalize_tika_blocks(verses, blocks):
    """Assign block ids t01.. and tika_block_ids on verses; return clean blocks."""
    out = []
    by_vid = {v["verse_id"]: v for v in verses}
    for n, blk in enumerate(blocks, 1):
        bid = f"t{n:02d}"
        clean = {"block_id": bid}
        if blk.get("range"):
            clean["range"] = blk["range"]
        if blk.get("title_hi"):
            clean["title_hi"] = blk["title_hi"]
        clean["entries"] = blk["entries"]
        clean["verse_ids"] = blk["verse_ids"]
        out.append(clean)
        for vid in blk["verse_ids"]:
            if vid in by_vid:
                by_vid[vid].setdefault("tika_block_ids", []).append(bid)
    return out


def build_study_aids(note, verses, metas, cid, vid_by_note_idx=None):
    aids = []
    vid_by_pos = {i: metas[i]["verse_id"] for i in range(len(metas))}
    for i, nv in enumerate(note["verses"]):
        for t in nv["tables"]:
            n = len(aids) + 1
            if t["caption"]:
                title = t["caption"]
            elif nv["section_hi"]:
                title = f"{nv['section_hi']} — सारांश तालिका"
            else:
                title = f"श्लोक {nv['label']} — सारांश तालिका"
            aids.append({
                "aid_id": f"{cid}.aid-{n:02d}",
                "type": "comparison_table",
                "title_hi": title,
                "columns": t["columns"],
                "rows": t["rows"],
                "verse_ids": [(vid_by_note_idx[i] if vid_by_note_idx and i in vid_by_note_idx else vid_by_pos[i])],
            })
    if note["saransh"].strip():
        bullets = []
        for ln in note["saransh"].splitlines():
            s = ln.strip()
            if s.startswith("- "):
                bullets.append(s[2:].strip())
        if bullets:
            n = len(aids) + 1
            aids.append({
                "aid_id": f"{cid}.aid-{n:02d}",
                "type": "chapter_summary",
                "title_hi": "अध्याय-सार",
                "note_hi": "\n".join(bullets),
            })
    return aids


def sources_for_new(note, ch):
    if ch == 70:
        raw = note["sources_raw"]
        bullets = raw if isinstance(raw, list) else bullets_of(str(raw))
        out = []
        for b in bullets:
            m = re.search(r"\[([^\]]+)\]\((https?://[^)]+)\)\s*—\s*(.*)$", b)
            if m:
                role = m.group(3).replace("माधुकोश", "मधुकोश").strip()
                out.append({"name": m.group(1).strip(), "url": m.group(2), "role": role})
            else:
                warnings.append(f"ch70 source bullet unparsed: {b[:90]!r}")
        return out
    full = note_path(ch).read_text()
    out = []
    if "Vedic Samhita" in full:
        out.append({"name": "Vedic Samhita — माधवनिदानम्", "role": "मूल पाठ (1913 संस्करण)"})
    if "e-Madhava" in full:
        out.append({"name": "e-Madhava — माधवनिदानम्", "role": "मूल पाठ और मधुकोश टीका"})
    return out


STRUCTURE_PATH = ROOT / "packages/content/structure/madhava-nidana.json"
REGISTRY_PATH = ROOT / "packages/content/data/registry.json"
PROVENANCE_DIR = ROOT / "packages/content/data/provenance"
NOTES_DIR = ROOT / "packages/content/data/notes"

_STRUCT_CACHE = None

VERSE_ORDER = [
    "verse_id", "legacy_id", "label", "kind", "section_hi", "sanskrit",
    "anuvad_hi", "vyakhya_hi", "vyakhya_en", "tika", "tika_block_ids",
    "recitation", "source_locator", "verification_status", "quality_flags",
    "tier", "padaccheda_sa", "anvaya_sa", "shabdartha", "bhavartha_hi",
]

DOC_ORDER = [
    "schema_version", "content_id", "kind", "text_id", "text_title_hi",
    "section_id", "section_title_hi", "chapter_no", "title_hi", "title_sa",
    "title_en", "completeness", "academic_only", "curriculum_refs",
    "sources", "editorial_notes", "units", "verses", "tika_blocks",
    "study_aids", "range_notes", "colophon", "study_prompts",
]


def order_verse(v):
    out = {}
    for k in VERSE_ORDER:
        if k in v:
            out[k] = v[k]
    for k in v:
        if k not in out:
            out[k] = v[k]
    return out


def token_ratio(a, b):
    ta = re.findall(r"[ऀ-ॿ]+", a or "")
    tb = re.findall(r"[ऀ-ॿ]+", b or "")
    if not ta or not tb:
        return 0.0
    return difflib.SequenceMatcher(None, ta, tb).ratio()


def norm_pada(p):
    return re.sub(r"[\s\-]+", "", p or "").strip(" ,;।")


def completeness_for(verses):
    if not verses:
        return "outline"
    with_anuvad = sum(1 for v in verses if v.get("anuvad_hi"))
    return "full" if with_anuvad / len(verses) >= 0.9 else "partial"


def editorial_fix(notes_list, ch, note):
    out = []
    for n in notes_list or []:
        if not isinstance(n, str):
            out.append(n)
            continue
        t = n
        if "मधुकोश का पाठ अभी उपलब्ध नहीं" in t:
            t2 = re.sub(
                r"यह किसी शास्त्रीय टीका.*?दिया गया है।",
                "जहाँ मधुकोश टीका का पाठ उपलब्ध है, वहाँ उसका हिन्दी अनुवाद टीका-स्तर में दिया गया है; जहाँ उपलब्ध नहीं है, वहाँ कोई टीका नहीं जोड़ी गई है।",
                t,
                flags=re.S,
            )
            if "मधुकोश का पाठ अभी उपलब्ध नहीं" in t2:
                t2 = t2.replace(
                    "मधुकोश का पाठ अभी उपलब्ध नहीं है, इसलिए unimportant श्लोकों में केवल हिन्दी अनुवाद दिया गया है।",
                    "जहाँ मधुकोश टीका उपलब्ध है वहाँ उसका हिन्दी अनुवाद दिया गया है; जहाँ नहीं है वहाँ कोई टीका नहीं जोड़ी गई है।",
                )
            t = t2
        if "Commentary will be attached to verified contiguous verse ranges." in t:
            t = t.replace(
                "Commentary will be attached to verified contiguous verse ranges.",
                "Madhukosha commentary translation is included where the source text is available; where it is not available, no commentary is added.",
            )
        if "अध्ययन-टिप्पणी" in t or "अध्ययन टिप्पणी" in t:
            t = t.replace(
                'प्रति-श्लोक हिन्दी अनुवाद और चुनिन्दा श्लोकों की "अध्ययन-टिप्पणी" AaptaKosha editorial हैं (AI-सहायता से मूल संस्कृत से लिखे गए)',
                "प्रति-श्लोक हिन्दी अनुवाद AaptaKosha editorial है (AI-सहायता से मूल संस्कृत से लिखा गया)",
            )
            t = t.replace("अध्ययन-टिप्पणी और ", "")
            t = t.replace("अध्ययन टिप्पणी और ", "")
            t = t.replace(", अध्ययन-टिप्पणी", "")
            t = t.replace("अध्ययन-टिप्पणी", "")
            t = t.replace("अध्ययन टिप्पणी", "")
        out.append(t)
    if ch in (3, 4) and note.get("sankhya"):
        joined = " ".join(x for x in out if isinstance(x, str))
        if note["sankhya"] not in joined:
            out.append(note["sankhya"])
    return out


def load_old(ch):
    return json.loads((DATA / f"madhava.nidana.{ch:02d}.json").read_text())

def convert_existing(ch, note):
    old = load_old(ch)
    cid = old["content_id"]
    assert old["chapter_no"] == ch, cid
    old_verses = old.get("verses", [])
    note_verses = note["verses"]
    if len(old_verses) != len(note_verses):
        warnings.append(f"ch{ch}: old verse count {len(old_verses)} != note verse count {len(note_verses)}")
    verses = []
    metas = []
    vid_by_note_idx = {}
    # Chapter 3: the old edition splits combined verse 7 into old 7+8, so
    # note numbering lags old numbering by one from verse 8 onward (verified
    # by best-match content scan: note 8-23 = old 9-24). Old 8 stays
    # layerless (old anuvad only; note 7's layers sit on old 7); note 24,
    # which has no old counterpart, is appended after the old verses.
    def _note_idx_for_old(idx):
        if ch == 3:
            if idx < 7:
                return idx
            if idx == 7:
                return None
            return idx - 1
        return idx if idx < len(note_verses) else None
    note_idx_by_old = {i: _note_idx_for_old(i) for i in range(len(old_verses))}
    for idx, ov in enumerate(old_verses):
        ni = note_idx_by_old[idx]
        nv = note_verses[ni] if ni is not None else None
        if nv is not None:
            ratio = token_ratio(ov.get("sanskrit", ""), nv.get("sanskrit", ""))
            if not (ratio >= 0.5):
                warnings.append(f"ch{ch} pos{idx+1}: sanskrit token ratio {ratio:.2f} old={ov.get('verse_id')} note_label={nv.get('label')}")
        v = {}
        v["verse_id"] = ov["verse_id"]
        if ov.get("legacy_id"):
            v["legacy_id"] = ov["legacy_id"]
        v["label"] = ov.get("label") or (nv.get("label") if nv else "") or str(idx + 1)
        v["kind"] = ov.get("kind", "verse")
        sec = ov.get("section_hi") or (nv.get("section_hi") if nv else "") or old.get("title_hi")
        if sec:
            v["section_hi"] = sec
        v["sanskrit"] = ov["sanskrit"]
        anuvad = ov.get("anuvad_hi") or (parse_hindi(nv["hindi_raw"]) if nv and nv["hindi_raw"] else "")
        if anuvad:
            v["anuvad_hi"] = anuvad
        if ov.get("vyakhya_hi"):
            v["vyakhya_hi"] = ov["vyakhya_hi"]
        if ov.get("vyakhya_en"):
            v["vyakhya_en"] = ov["vyakhya_en"]
        tika_entries = [
            dict(e) for e in ov.get("tika", [])
            if e.get("commentary_id") != "aaptakosha-note"
            and "अध्ययन-टिप्पणी" not in (e.get("label_hi") or "")
            and "अध्ययन टिप्पणी" not in (e.get("label_hi") or "")
        ]
        mt = clean_tika(nv["tika_raw"]) if nv and nv["tika_raw"] else None
        if mt and not any(e.get("commentary_id") == "madhukosha" and e.get("text_hi") == mt for e in tika_entries):
            tika_entries.append({"commentary_id": "madhukosha", "label_hi": "मूल टीका (मधुकोश)", "text_hi": mt})
        if tika_entries:
            v["tika"] = tika_entries
        for k in ("recitation", "source_locator", "verification_status", "quality_flags"):
            if ov.get(k):
                v[k] = ov[k]
        if v["kind"] != "colophon":
            if nv:
                v["tier"] = "important" if nv["star"] else "unimportant"
            elif ov.get("tier"):
                v["tier"] = ov["tier"]
            else:
                v["tier"] = "unimportant"
        pada = (nv.get("padaccheda") if nv else "") or ov.get("padaccheda_sa")
        if pada:
            v["padaccheda_sa"] = pada
        if ov.get("anvaya_sa"):
            v["anvaya_sa"] = ov["anvaya_sa"]
        shab = []
        if nv and nv["shabdartha_raw"]:
            shab = parse_shabdartha(nv["shabdartha_raw"], ch, nv["label"] or nv["heading"][:20])
        if ov.get("shabdartha"):
            seen = {norm_pada(e.get("pada")) for e in shab}
            for e in ov["shabdartha"]:
                if norm_pada(e.get("pada")) not in seen:
                    shab.append(dict(e))
                    seen.add(norm_pada(e.get("pada")))
        if shab:
            v["shabdartha"] = shab
        bh = parse_hindi(nv["hindi_raw"]) if nv and nv["hindi_raw"] else ""
        ob = ov.get("bhavartha_hi") or ""
        if bh and ob and ob.strip() not in bh and bh.strip() not in ob:
            bh = bh.rstrip() + "\n" + ob.strip()
        elif not bh:
            bh = ob
        if bh:
            v["bhavartha_hi"] = bh
        if "anuvad_hi" not in v and bh:
            v["anuvad_hi"] = bh
        verses.append(order_verse(v))
        if nv:
            vid_by_note_idx[ni] = v["verse_id"]
        metas.append({"verse_id": v["verse_id"], "label": v["label"], "series": nv["series"] if nv else "main", "star": nv["star"] if nv else False, "heading": nv["heading"] if nv else ""})
    used_note_idx = {ni for ni in note_idx_by_old.values() if ni is not None}
    appended_vids = []
    for idx in range(len(note_verses)):
        if idx in used_note_idx:
            continue
        nv = note_verses[idx]
        bv, meta = build_note_verse(nv, cid, len(verses) + 1, ch)
        if not bv.get("section_hi"):
            bv["section_hi"] = old.get("title_hi", "")
        verses.append(order_verse(bv))
        metas.append(meta)
        vid_by_note_idx[idx] = bv["verse_id"]
        appended_vids.append(bv["verse_id"])
        warnings.append(f"ch{ch}: note verse {idx+1} appended as {bv['verse_id']}, built from note")
    blocks = group_identical_tika(verses)
    tika_blocks = finalize_tika_blocks(verses, blocks)
    verses = [order_verse(v) for v in verses]
    aids = build_study_aids(note, verses, metas, cid, vid_by_note_idx)
    units_out = old.get("units", [])
    if appended_vids and units_out:
        units_out = [dict(u) for u in units_out]
        for u in units_out:
            u["verse_ids"] = list(u.get("verse_ids", []))
        units_out[-1]["verse_ids"].extend(appended_vids)
    range_notes = old.get("range_notes") or note["range_notes"]
    ed = editorial_fix(old.get("editorial_notes"), ch, note)
    doc = {}
    for k in DOC_ORDER:
        if k == "academic_only":
            doc[k] = True
        elif k == "title_sa":
            doc[k] = old.get("title_sa") or old.get("title_hi")
        elif k == "completeness":
            doc[k] = old.get("completeness") or completeness_for(verses)
        elif k == "editorial_notes":
            if ed:
                doc[k] = ed
        elif k == "units":
            doc[k] = units_out
        elif k == "verses":
            doc[k] = verses
        elif k == "tika_blocks":
            if tika_blocks:
                doc[k] = tika_blocks
        elif k == "study_aids":
            if aids:
                doc[k] = aids
        elif k == "range_notes":
            if range_notes:
                doc[k] = range_notes
        elif k in old:
            doc[k] = old[k]
    return doc, metas

def struct_title(ch):
    global _STRUCT_CACHE
    if ch == 70:
        return {"sa": "विषयानुक्रमणिका", "iast": "Viṣayānukramaṇikā"}
    if _STRUCT_CACHE is None:
        _STRUCT_CACHE = json.loads(STRUCTURE_PATH.read_text())
    for div in _STRUCT_CACHE.get("divisions", []):
        for c in div.get("chapters", []):
            if c.get("no") == ch:
                return c
    raise AssertionError(f"structure chapter not found: {ch}")


def convert_new(ch, note):
    cid = f"madhava.nidana.{ch:02d}"
    st = struct_title(ch)
    sa = st["sa"]
    iast = st["iast"]
    if ch == 70:
        title_hi = sa
        title_sa = sa
        title_en = iast
    else:
        title_hi = sa + "म्"
        title_sa = title_hi
        title_en = iast + "m"
    verses = []
    metas = []
    for i, nv in enumerate(note["verses"]):
        v, meta = build_note_verse(nv, cid, i + 1, ch)
        if not v.get("section_hi"):
            v["section_hi"] = title_hi
        verses.append(order_verse(v))
        metas.append(meta)
    blocks = apply_appendix(verses, metas, note["appendix"], ch)
    blocks = blocks + group_identical_tika(verses)
    tika_blocks = finalize_tika_blocks(verses, blocks)
    verses = [order_verse(v) for v in verses]
    aids = build_study_aids(note, verses, metas, cid)
    if note["units"]:
        buckets = assign_units(note["units"], metas)
        units = []
        for i, u in enumerate(note["units"]):
            vids = buckets[i] if i in range(len(buckets)) else []
            if not vids:
                warnings.append(f"ch{ch}: unit {i+1} ({u['title']}) has no verses")
                continue
            rng = f"{u['start']}-{u['end']}" if u["end"] != u["start"] else str(u["start"])
            units.append({"unit_id": f"{cid}.unit-{i+1:02d}", "title_hi": u["title"], "range": rng, "verse_ids": vids})
    else:
        bases = [b for b in (base_number(m["label"]) for m in metas) if b is not None]
        unit = {"unit_id": f"{cid}.unit-01", "title_hi": title_hi}
        if bases:
            unit["range"] = f"{min(bases)}-{max(bases)}" if min(bases) != max(bases) else str(min(bases))
        unit["verse_ids"] = [v["verse_id"] for v in verses]
        units = [unit]
    ed = []
    if note.get("sankhya"):
        ed.append(note["sankhya"])
    if note.get("tika_avaran") and note["tika_avaran"] not in ed:
        ed.append(note["tika_avaran"])
    doc = {}
    doc["schema_version"] = 1
    doc["content_id"] = cid
    doc["kind"] = "samhita_chapter"
    doc["text_id"] = "madhava-nidana"
    doc["text_title_hi"] = "माधवनिदान"
    doc["section_id"] = "nidanasthana"
    doc["section_title_hi"] = "निदानस्थान"
    doc["chapter_no"] = ch
    doc["title_hi"] = title_hi
    doc["title_sa"] = title_sa
    doc["title_en"] = title_en
    doc["completeness"] = completeness_for(verses)
    doc["academic_only"] = True
    doc["sources"] = sources_for_new(note, ch)
    if ed:
        doc["editorial_notes"] = ed
    doc["units"] = units
    doc["verses"] = verses
    if tika_blocks:
        doc["tika_blocks"] = tika_blocks
    if aids:
        doc["study_aids"] = aids
    if note["range_notes"]:
        doc["range_notes"] = note["range_notes"]
    return doc, metas

def write_doc(doc):
    cid = doc["content_id"]
    (DATA / f"{cid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")


def update_structure():
    data = json.loads(STRUCTURE_PATH.read_text())
    intro = data.get("intro", {}).get("structure", {})
    if "en" in intro and "viṣayānukramaṇikā" not in intro["en"]:
        intro["en"] = intro["en"].replace(
            "69 chapters, one for each disease or group of diseases, with no sthāna division.",
            "69 disease chapters, one for each disease or group of diseases, with no sthāna division, plus chapter 70 as the closing index (viṣayānukramaṇikā).",
        )
    if "hi" in intro and "विषयानुक्रमणिका" not in intro["hi"]:
        intro["hi"] = intro["hi"].replace(
            "69 अध्याय, प्रत्येक एक रोग या रोग-समूह पर; स्थान-विभाग नहीं है।",
            "69 रोग-अध्याय, प्रत्येक एक रोग या रोग-समूह पर; स्थान-विभाग नहीं है; इसके अतिरिक्त अध्याय 70 समापन-सूची (विषयानुक्रमणिका) है।",
        )
    for div in data.get("divisions", []):
        for c in div.get("chapters", []):
            c.pop("notes", None)
        if div.get("id") == "visha":
            if not any(c.get("no") == 70 for c in div["chapters"]):
                div["chapters"].append({"no": 70, "label": "70", "slug": "70-index", "id": "madhava.nidana.70", "sa": "विषयानुक्रमणिका", "iast": "Viṣayānukramaṇikā"})
            div["count"] = len(div["chapters"])
    STRUCTURE_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


def update_registry_and_provenance(docs_by_ch):
    reg = json.loads(REGISTRY_PATH.read_text())
    entries = [e for e in reg["entries"] if not e["content_id"].startswith("note.madhava-nidana.")]
    existing = {e["content_id"] for e in entries}
    for ch in range(18, 71):
        doc = docs_by_ch[ch]
        cid = doc["content_id"]
        if cid not in existing:
            entries.append({
                "content_id": cid,
                "kind": "samhita_chapter",
                "path": f"samhita/madhava-nidana/{cid}.json",
                "title_hi": doc["title_hi"],
                "title_en": doc["title_en"],
                "text_id": "madhava-nidana",
                "section_id": "nidanasthana",
                "chapter_no": ch,
                "completeness": doc["completeness"],
                "provenance_path": f"provenance/{cid}.json",
                "order": 482 + (ch - 18),
            })
        prov = {
            "content_id": cid,
            "legacy_path": f"content/samhita/madhava-nidana/nidana-sthana/adhyaya-{ch:02d}.json",
            "legacy_fields": {
                "verse_count": len(doc["verses"]),
                "language_policy": "Hindi-only explanatory layer; Sanskrit original retained separately",
                "recitation_policy": "not separately marked until NCISM recitation list is verified for this chapter",
            },
        }
        (PROVENANCE_DIR / f"{cid}.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n")
    entries.sort(key=lambda e: e.get("order", 0))
    reg["entries"] = entries
    REGISTRY_PATH.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
    return len(entries)


def remove_note_files():
    removed = 0
    for p in sorted(NOTES_DIR.glob("note.madhava-nidana.*.json")):
        p.unlink()
        removed += 1
    return removed

def main():
    args = [a for a in sys.argv[1:] if a.isdigit()]
    only = [int(a) for a in args] or None
    chapters = only or list(range(1, 71))
    docs = {}
    total_v = 0
    total_p = 0
    for ch in chapters:
        note = parse_note(ch)
        if ch in range(1, 18):
            doc, metas = convert_existing(ch, note)
        else:
            doc, metas = convert_new(ch, note)
        write_doc(doc)
        docs[ch] = doc
        pada = sum(1 for v in doc["verses"] if v.get("padaccheda_sa"))
        note_pada = sum(1 for nv in note["verses"] if nv["has_padaccheda"])
        print(f"ch{ch:02d} verses={len(doc['verses'])} pada={pada}(note {note_pada}) units={len(doc['units'])} range_notes={len(doc.get('range_notes') or [])} aids={len(doc.get('study_aids') or [])} tika_blocks={len(doc.get('tika_blocks') or [])} sources={len(doc.get('sources') or [])}")
        total_v += len(doc["verses"])
        total_p += pada
        if not only and pada != note_pada:
            warnings.append(f"ch{ch}: converted pada {pada} != note pada {note_pada}")
    print(f"TOTAL verses={total_v} pada={total_p} chapters={len(chapters)}")
    print(f"warnings={len(warnings)}")
    for w in warnings:
        print("WARN:", w)
    if only:
        return
    if total_v != 1559 or total_p != 1557:
        print("ABORT: totals mismatch, registry/structure/notes untouched", file=sys.stderr)
        sys.exit(3)
    update_structure()
    n_entries = update_registry_and_provenance(docs)
    removed = remove_note_files()
    print(f"registry entries={n_entries} note_files_removed={removed}")


if __name__ == "__main__":
    main()
