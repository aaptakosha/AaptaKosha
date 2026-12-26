#!/usr/bin/env python3
"""Re-slice the Charaka Chikitsasthana corpus onto the canonical 30 chapters.

Why
---
The corpus was converted positionally from the Samhitalaya listing, where the
eight rasayana / vajikarana pada pages occupy chapter slots 1-8.  Everything
after them therefore landed six chapter numbers late:

    file 01-04  ->  Rasayana padas 1-4        (canonical chapter 1, one chapter)
    file 05-08  ->  Vajikarana padas 1-4      (canonical chapter 2, one chapter)
    file 09-30  ->  canonical chapters 3-24   (their titles were already right)

and canonical chapters 25-30 (dvivraniya, trimarmiya, urustambha, vatavyadhi,
vatashonita, yonivyapad) had no text at all: the Samhitalaya witness stops at
madatyaya (its chapter 30).  They are taken from the other witness the corpus
already uses for mula - the e-Caraka eTexts edition of the Sushruta Project,
which is in IAST.

What it does
------------
  1. reads the thirty chapter files and checks every one against its own
     colophon before moving it (the colophon, not the filename, decides);
  2. rebuilds chapters 1-24 from the files that hold their text, re-keying
     verse / unit / aid ids to the canonical chapter id and merging the pada
     files of chapters 1 and 2 into one chapter each;
  3. builds chapters 25-30 from the e-Caraka pages (mula only: the Samhitalaya
     witness has no text for them, so no padaccheda / shabdartha / anuvad / tika);
  4. rewrites the registry entries and the provenance files, and writes the
     old-to-new id map to docs/charaka-chikitsa-reslice-map.json.

Then run:
    pnpm content:generate && pnpm content:validate

Usage:
    python3 packages/content/scripts/fixes/2026-12-charaka-chikitsa-reslice.py [--dry-run] [--cache DIR]
"""
import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "packages/content/data"
SAM = DATA / "samhita/charaka"
REGISTRY = DATA / "registry.json"
PROV = DATA / "provenance"
MAP_DOC = ROOT / "docs/charaka-chikitsa-reslice-map.json"

ECHARAKA = "https://sushrutaproject.github.io/eTexts/eCaraka/cikitsasthanam/"
ECHARAKA_NEW = {
    25: "25-dvivraniyacikitsitam",
    26: "26-trimarmiyacikitsitam",
    27: "27-urustambhacikitsitam",
    28: "28-vatavyadhicikitsitam",
    29: "29-vatasonitacikitsitam",
    30: "30-yonivyapaccikitsitam",
}

DEV = str.maketrans("०१२३४५६७८९", "0123456789")
ASCII2DEV = str.maketrans("0123456789", "०१२३४५६७८९")


def devnum(s):
    m = re.findall(r"\d+", s.translate(DEV))
    return int(m[-1]) if m else None


# ------------------------------------------------------------------ IAST -> Devanagari
VOWELS = {"a": "अ", "ā": "आ", "i": "इ", "ī": "ई", "u": "उ", "ū": "ऊ", "ṛ": "ऋ", "ṝ": "ॠ",
          "ḷ": "ऌ", "ḹ": "ॡ", "e": "ए", "ai": "ऐ", "o": "ओ", "au": "औ"}
MATRAS = {"a": "", "ā": "ा", "i": "ि", "ī": "ी", "u": "ु", "ū": "ू", "ṛ": "ृ", "ṝ": "ॄ",
          "ḷ": "ॢ", "ḹ": "ॣ", "e": "े", "ai": "ै", "o": "ो", "au": "ौ"}
CONS = {"k": "क", "kh": "ख", "g": "ग", "gh": "घ", "ṅ": "ङ", "c": "च", "ch": "छ", "j": "ज",
        "jh": "झ", "ñ": "ञ", "ṭ": "ट", "ṭh": "ठ", "ḍ": "ड", "ḍh": "ढ", "ṇ": "ण", "t": "त",
        "th": "थ", "d": "द", "dh": "ध", "n": "न", "p": "प", "ph": "फ", "b": "ब", "bh": "भ",
        "m": "म", "y": "य", "r": "र", "l": "ल", "v": "व", "ś": "श", "ṣ": "ष", "s": "स", "h": "ह"}
SPECIAL = {"ṃ": "ं", "ṁ": "ं", "ḥ": "ः", "~": "ँ", "'": "ऽ", "\u0310": "ँ"}
PUNCT = {"|": "।", ".": ".", ",": ",", ";": ";", "!": "!", "?": "?", "-": "-", "(": "(",
         ")": ")", "/": "/", ":": ":", '"': '"'}
VIRAMA = "्"


def tokenize(s):
    out, i, n = [], 0, len(s)
    while i < n:
        ch = s[i]
        if ch in " \t\n":
            out.append(("space", " " if ch != "\n" else "\n"))
            i += 1
            continue
        two = s[i:i + 2]
        if two in CONS:
            out.append(("cons", CONS[two]))
            i += 2
            continue
        if two in VOWELS:
            out.append(("vowel", VOWELS[two]))
            i += 2
            continue
        if ch in CONS:
            out.append(("cons", CONS[ch]))
            i += 1
            continue
        if ch in VOWELS:
            out.append(("vowel", VOWELS[ch]))
            i += 1
            continue
        if ch in SPECIAL:
            out.append(("special", SPECIAL[ch]))
            i += 1
            continue
        if ch == "|":
            j = i
            while j < n and s[j] == "|":
                j += 1
            out.append(("punct", "।" * (j - i)))
            i = j
            continue
        if ch in PUNCT:
            out.append(("punct", PUNCT[ch]))
            i += 1
            continue
        if ch.isdigit():
            out.append(("punct", ch.translate(ASCII2DEV)))
            i += 1
            continue
        out.append(("other", ch))
        i += 1
    return out


def vowel_key(deva):
    for k, v in VOWELS.items():
        if v == deva:
            return k
    return "a"


def iast_to_devanagari(s):
    toks = tokenize(s)
    out, i, n = [], 0, len(toks)
    while i < n:
        kind, val = toks[i]
        if kind == "cons":
            nxt = toks[i + 1] if i + 1 < n else None
            if nxt and nxt[0] == "vowel":
                k = vowel_key(nxt[1])
                out.append(val if k == "a" else val + MATRAS[k])
                i += 2
                continue
            out.append(val + VIRAMA)
            i += 1
            continue
        out.append(val)
        i += 1
    return "".join(out)


# ------------------------------------------------------------------ e-Caraka pages
SUP = re.compile(r'<sup class="noteref".*?</sup>', re.S)
MARK = re.compile(r'<span class="verse-marker">(\|\|?)([^<|]+)\1</span>')
TAG = re.compile(r"<[^>]+>")
SEP = "\x00"


def echaraka_page(chapter, cache: Path):
    path = cache / f"{chapter}.html"
    if not path.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(ECHARAKA + ECHARAKA_NEW[chapter] + "/", timeout=60) as r:
            path.write_bytes(r.read())
    return path.read_text(encoding="utf-8")


def echaraka_segments(chapter, page):
    """Return (segments, trailing) for the mula of one e-Caraka chapter page.

    Only the double-pipe marker closes a verse: the text before ||N|| is verse N.
    Single-pipe markers (|N|) are the edition's display marks - they open a verse
    whose ||N|| follows, or are stray references - so they carry no text boundary
    of their own and are dropped, keeping the text in place.  Text left at the end
    of a paragraph is the start of the next verse and is carried over.
    """
    blocks = re.findall(r'<div class="mula">(.*?)</div>', page, re.S)
    segments = []
    carry = ""
    for b in blocks:
        b = SUP.sub("", b)
        b = MARK.sub(lambda m: SEP + m.group(2) + SEP if len(m.group(1)) == 2 else "", b)
        b = html.unescape(TAG.sub("", b))
        parts = b.split(SEP)
        if carry:
            parts[0] = carry + " " + parts[0]
        carry = ""
        for i in range(0, len(parts) - 1, 2):
            segments.append((" ".join(parts[i].split()), parts[i + 1].strip()))
        if len(parts) % 2 == 1:
            carry = " ".join(parts[-1].split())
    if not segments:
        raise SystemExit(f"chapter {chapter}: no mula verses found")
    return segments, carry


def group_verses(chapter, segments):
    """Join text that the witness splits over two paragraphs under one number."""
    verses = []
    for text, num in segments:
        if verses and verses[-1][1] == num:
            verses[-1][0].append(text)
        else:
            verses.append([[text], num])
    return [(" ".join(t for t in texts if t), num) for texts, num in verses]


def build_echaraka_chapter(chapter, canon, cache):
    page = echaraka_page(chapter, cache)
    segments, trailing = echaraka_segments(chapter, page)
    body = group_verses(chapter, segments)
    cid = f"charaka.chikitsa.{chapter:02d}"
    colophon = body[-1]
    body = body[:-1]
    nums = []
    for _text, n in body:
        if "-" in n:
            a, b = n.split("-")
            nums.append(f"{int(a)}-{int(b)}")
        else:
            nums.append(str(int(n)))
    expect = 1
    for n in nums:
        lo, hi = int(n.split("-")[0]), int(n.split("-")[-1])
        if lo != expect:
            raise SystemExit(f"chapter {chapter}: verse marker {n} where {expect} was expected")
        expect = hi + 1
    if int(colophon[1]) != chapter:
        raise SystemExit(f"chapter {chapter}: closing marker {colophon[1]} is not the chapter number")
    verses = []
    for i, (label, (text, _)) in enumerate(zip(nums, body), start=1):
        verses.append({
            "verse_id": f"{cid}.{i:03d}",
            "label": label,
            "kind": "verse",
            "sanskrit": f"{iast_to_devanagari(text)} ।।{label.translate(ASCII2DEV)}।।",
            "source_locator": f"Charaka Samhita, चिकित्सास्थान, {chapter}, verse {label}",
        })
    colo_text = iast_to_devanagari(colophon[0])
    if "ध्याय" not in colo_text:
        raise SystemExit(f"chapter {chapter}: last verse is not a colophon: {colo_text[:80]}")
    if trailing:
        colo_text = f"{colo_text} ।।{str(chapter).translate(ASCII2DEV)}।। {iast_to_devanagari(trailing)}"
    else:
        colo_text = f"{colo_text} ।।{str(chapter).translate(ASCII2DEV)}।।"
    verses.append({
        "verse_id": f"{cid}.{len(verses)+1:03d}",
        "label": "समाप्ति",
        "kind": "colophon",
        "sanskrit": colo_text,
        "source_locator": f"Charaka Samhita, चिकित्सास्थान, {chapter}, colophon",
    })
    ECHARAKA_STATS[chapter] = {
        "verses": len(verses),
        "sthana_colophon_appended": bool(trailing),
    }
    return {
        "schema_version": 1,
        "content_id": cid,
        "kind": "samhita_chapter",
        "text_id": "charaka",
        "text_title_hi": "चरकसंहिता",
        "section_id": "chikitsasthana",
        "section_title_hi": "चिकित्सास्थान",
        "chapter_no": chapter,
        "title_hi": canon["title_hi"],
        "title_sa": canon["title_sa"],
        "title_en": canon["title_en"],
        "completeness": "partial",
        "academic_only": True,
        "sources": [{
            "name": "eCharaka — Charaka Samhita",
            "url": ECHARAKA + ECHARAKA_NEW[chapter] + "/",
            "role": "मूल श्लोक (e-Caraka eTexts, IAST से देवनागरी)",
        }],
        "editorial_notes": [
            "इस अध्याय का पाठ Samhitalaya corpus में उपलब्ध नहीं था; मूल श्लोक e-Caraka "
            "(Suśruta Project eTexts) से लिए गए हैं। पदच्छेद, शब्दार्थ, हिन्दी अनुवाद और "
            "टीका अभी उपलब्ध नहीं हैं।",
        ],
        "units": [],
        "verses": verses,
    }


ECHARAKA_STATS = {}


# ------------------------------------------------------------------ old chapters -> canonical
def old_to_new_plan():
    """old file number -> canonical chapter (pada files keep their order)."""
    plan = {}
    for n in range(1, 9):
        plan[n] = 1 if n <= 4 else 2
    for n in range(9, 31):
        plan[n] = n - 6
    return plan


def check_old_colophons(docs):
    """Refuse to move anything the file's own colophon does not confirm."""
    problems = []
    for n, doc in sorted(docs.items()):
        sa = doc["verses"][-1].get("sanskrit", "")
        name = re.search(r"स्थाने\s*(.+?)\s*नाम", sa)
        name = name.group(1) if name else ""
        if n >= 9:
            if devnum(sa) != n - 6:
                problems.append(f"file {n:02d}: colophon says chapter {devnum(sa)}, expected {n - 6}")
            url = doc["sources"][1]["url"] if len(doc["sources"]) > 1 else ""
            if f"/{n - 6:02d}-" not in url:
                problems.append(f"file {n:02d}: e-Caraka url {url} is not chapter {n - 6}")
        else:
            pada = "रसायन" if n <= 4 else "वाजीकरण"
            if pada not in name:
                problems.append(f"file {n:02d}: colophon {name!r} is not a {pada} pada")
    if problems:
        raise SystemExit("colophon check failed:\n  " + "\n  ".join(problems))


def rebuild_from_old(new_no, old_docs, canon):
    cid = f"charaka.chikitsa.{new_no:02d}"
    verses, units, aids = [], [], []
    verse_map = {}
    for old_no, doc in old_docs:
        idmap = {}
        for v in doc["verses"]:
            new_id = f"{cid}.{len(verses)+1:03d}"
            idmap[v["verse_id"]] = new_id
            verse_map[v["verse_id"]] = new_id
            nv = dict(v)
            nv["verse_id"] = new_id
            nv["source_locator"] = f"Charaka Samhita, चिकित्सास्थान, {new_no}, verse {v['label']}"
            verses.append(nv)
        for u in doc["units"]:
            nu = dict(u)
            nu["unit_id"] = f"{cid}.unit-{len(units)+1:02d}"
            nu["verse_ids"] = [idmap[x] for x in u["verse_ids"]]
            units.append(nu)
        for a in doc.get("study_aids") or []:
            na = dict(a)
            na["aid_id"] = f"{cid}.aid-{len(aids)+1:02d}"
            if a.get("verse_ids"):
                na["verse_ids"] = [idmap[x] for x in a["verse_ids"]]
            aids.append(na)
    first = old_docs[0][1]
    sources = first["sources"]
    if len(old_docs) > 1:
        lo, hi = old_docs[0][0], old_docs[-1][0]
        sources = [
            {"name": sources[0]["name"], "url": sources[0]["url"],
             "role": f"पदच्छेद, शब्दार्थ, हिन्दी अनुवाद और टीका हिन्दी — चारों पाद (Samhitalaya CS/6/{lo} … CS/6/{hi})"},
            {"name": sources[1]["name"], "url": sources[1]["url"],
             "role": "मूल श्लोक — चारों पाद (e-Caraka eTexts)"},
        ]
    doc = {
        "schema_version": 1,
        "content_id": cid,
        "kind": "samhita_chapter",
        "text_id": "charaka",
        "text_title_hi": "चरकसंहिता",
        "section_id": "chikitsasthana",
        "section_title_hi": "चिकित्सास्थान",
        "chapter_no": new_no,
        "title_hi": canon["title_hi"],
        "title_sa": canon["title_sa"],
        "title_en": canon["title_en"],
        "completeness": first["completeness"],
        "academic_only": True,
        "sources": sources,
        "units": units,
        "verses": verses,
    }
    if aids:
        doc["study_aids"] = aids
    return doc, verse_map


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--cache", default="/tmp/echaraka-cache")
    args = ap.parse_args()
    cache = Path(args.cache)

    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    entries = {e["content_id"]: e for e in registry["entries"]}
    canon = {}
    for n in range(1, 31):
        e = entries[f"charaka.chikitsa.{n:02d}"]
        canon[n] = {
            "title_hi": e["title_hi"],
            "title_en": e.get("title_en", ""),
            "title_sa": e["title_hi"].removesuffix(" अध्याय"),
        }

    docs = {n: json.loads((SAM / f"charaka.chikitsa.{n:02d}.json").read_text(encoding="utf-8"))
            for n in range(1, 31)}
    check_old_colophons(docs)

    plan = old_to_new_plan()
    by_new = {}
    for old_no, new_no in plan.items():
        by_new.setdefault(new_no, []).append(old_no)
    for new_no in by_new:
        by_new[new_no].sort()

    old_md = {}
    for n in range(1, 31):
        p = PROV / f"charaka.chikitsa.{n:02d}.json"
        if p.exists():
            old_md[n] = json.loads(p.read_text(encoding="utf-8")).get("legacy_path")

    new_docs, verse_maps = {}, {}
    for new_no in range(1, 25):
        olds = by_new[new_no]
        doc, vmap = rebuild_from_old(new_no, [(n, docs[n]) for n in olds], canon[new_no])
        new_docs[new_no] = doc
        verse_maps[new_no] = vmap
    for new_no in range(25, 31):
        new_docs[new_no] = build_echaraka_chapter(new_no, canon[new_no], cache)
        verse_maps[new_no] = {}

    for n in range(1, 31):
        if not args.dry_run:
            (SAM / f"charaka.chikitsa.{n:02d}.json").write_text(
                json.dumps(new_docs[n], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for n in range(1, 31):
        e = entries[f"charaka.chikitsa.{n:02d}"]
        e["title_hi"] = canon[n]["title_hi"]
        e["chapter_no"] = n
        e["completeness"] = new_docs[n]["completeness"]
        e["provenance_path"] = f"provenance/charaka.chikitsa.{n:02d}.json"
    if not args.dry_run:
        REGISTRY.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for n in range(1, 31):
        cid = f"charaka.chikitsa.{n:02d}"
        prov = {
            "content_id": cid,
            "resliced_from": [f"charaka.chikitsa.{o:02d}" for o in by_new.get(n, [])],
            "legacy_fields": {"verse_count": len(new_docs[n]["verses"])},
        }
        if n <= 24:
            prov["legacy_path"] = [old_md[o] for o in by_new[n] if old_md.get(o)]
            prov["legacy_fields"]["language_policy"] = (
                "Hindi-only explanatory layer; Sanskrit original retained separately")
            prov["legacy_fields"]["recitation_policy"] = (
                "NCISM-starred groups marked important; anvaya only on starred groups")
        else:
            prov["legacy_path"] = None
            prov["sourced_from"] = {
                "witness": "e-Caraka eTexts (Suśruta Project), cikitsasthanam chapter page, IAST",
                "url": ECHARAKA + ECHARAKA_NEW[n] + "/",
                "conversion": "IAST -> Devanagari, script-generated",
                "missing_layers": ["padaccheda", "anvaya", "shabdartha", "anuvad_hi", "tika"],
                "reason": "Samhitalaya, the corpus's Hindi witness, carries no text for this chapter",
                "source_notes": ECHARAKA_STATS.get(n, {}),
            }
        if not args.dry_run:
            (PROV / f"{cid}.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    out = {
        "generated_by": "packages/content/scripts/fixes/2026-12-charaka-chikitsa-reslice.py",
        "text": "charaka",
        "section": "chikitsasthana",
        "note": ("Chapter files were re-sliced by colophon. Verse ids follow the canonical chapter id, "
                 "so every id whose chapter moved is different; this file is the old-to-new record."),
        "chapters": [],
    }
    for n in range(1, 31):
        row = {
            "chapter_no": n,
            "content_id": f"charaka.chikitsa.{n:02d}",
            "title_hi": canon[n]["title_hi"],
            "verse_records": len(new_docs[n]["verses"]),
            "resliced_from": [f"charaka.chikitsa.{o:02d}" for o in by_new.get(n, [])],
            "verse_id_map": verse_maps[n],
        }
        if n >= 25:
            row["sourced_from"] = ECHARAKA + ECHARAKA_NEW[n] + "/"
        out["chapters"].append(row)
    if not args.dry_run:
        MAP_DOC.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"{'chapter':>7}  {'old files':<22} {'verses':>6}  title")
    for n in range(1, 31):
        olds = ", ".join(f"{o:02d}" for o in by_new.get(n, [])) or "eCharaka"
        print(f"{n:>7}  {olds:<22} {len(new_docs[n]['verses']):>6}  {canon[n]['title_hi']}")
    print("e-Caraka source notes:", json.dumps(ECHARAKA_STATS, ensure_ascii=False))
    print("dry_run=", args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
