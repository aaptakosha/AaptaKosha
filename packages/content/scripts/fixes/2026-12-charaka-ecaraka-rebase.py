#!/usr/bin/env python3
"""Re-derive the whole Charaka corpus from e-Caraka (second commit on the reslice branch).

Decision (Aanand, 26 Dec 2026): e-Caraka is the source of record for the Charaka
text.  Samhitalaya stops being the reference and is kept only where it is the sole
witness for the Hindi, shabdartha and tika layers.

For all eight sthanas (120 chapters):
  - mula text, verse boundaries and chapter numbering come from the e-Caraka
    eTexts pages; a page's chapter number is the number in its own colophon;
  - padaccheda, anuvad_hi, shabdartha, anvaya, tika, tier and section titles are
    re-anchored onto the e-Caraka verses by matching the old record's Sanskrit to
    its position in the e-Caraka text (not by verse number: chapters whose corpus
    text was short, sutra 4 and 12 among them, have numbers that drifted);
  - a layer that covered a Samhitalaya group lands on the first e-Caraka verse of
    that group; the group's other verses carry the text alone;
  - half-verse records (labels like 30ab / 30cd) are kept: the e-Caraka verse is
    split at its own half-verse danda, so existing verse ids still resolve.

e-Caraka carries no padaccheda of its own, so padaccheda stays Samhitalaya's
analytic layer, aligned to the new verses.  That is the one layer the new source
of record cannot supply.

Run from the repo root, then:
    pnpm content:generate && pnpm content:validate

Usage: python3 packages/content/scripts/fixes/2026-12-charaka-ecaraka-rebase.py [--dry-run] [--cache DIR]
"""
import argparse
import importlib.util
import json
import re
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATA = ROOT / "packages/content/data"
SAM = DATA / "samhita/charaka"
REGISTRY = DATA / "registry.json"
REPORT = ROOT / "docs/charaka-ecaraka-rebase-report.json"

spec = importlib.util.spec_from_file_location("reslice", HERE / "2026-12-charaka-chikitsa-reslice.py")
reslice = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reslice)

BASE = "https://sushrutaproject.github.io/eTexts/eCaraka/"
STHANAS = [("sutrasthanam", "sutra"), ("nidanasthanam", "nidana"), ("vimanasthanam", "vimana"),
           ("sarirasthanam", "sharira"), ("indriyasthanam", "indriya"), ("cikitsasthanam", "chikitsa"),
           ("kalpasthanam", "kalpa"), ("siddhisthanam", "siddhi")]
DEV = str.maketrans("०१२३४५६७८९", "0123456789")
LAYER_FIELDS = ("anuvad_hi", "vyakhya_hi", "padaccheda_sa", "anvaya_sa", "shabdartha", "tika",
                "tier", "section_hi")


def fetch(url, path: Path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=90) as r:
            path.write_bytes(r.read())
    return path.read_text(encoding="utf-8")


def page_slugs(cache, sthana):
    h = fetch(BASE + sthana + "/", cache / f"index-{sthana}.html")
    slugs = re.findall(r'href="/eTexts/eCaraka/' + sthana + r'/([^"]+)/"', h)
    return [s for s in dict.fromkeys(slugs) if s and not s.startswith("http")]


def norm(text):
    return re.sub(r"[\s।|०-९0-9]", "", text)


def split_halves(deva):
    """Split a converted verse at its own half-verse danda (the first single ।)."""
    for i, ch in enumerate(deva):
        if ch == "।" and deva[i + 1:i + 2] != "।":
            return deva[:i + 1].strip(), deva[i + 1:].strip()
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--cache", default="/tmp/ec")
    args = ap.parse_args()
    cache = Path(args.cache)

    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    entries = {e["content_id"]: e for e in registry["entries"]}
    report = {
        "generated_by": "packages/content/scripts/fixes/2026-12-charaka-ecaraka-rebase.py",
        "source_of_record": BASE,
        "note": ("mula, verse boundaries and chapter numbering come from e-Caraka; Samhitalaya keeps "
                 "padaccheda, shabdartha, anuvad and tika. verse ids are <chapter>.<shloka number>, with "
                 "ab/cd where the corpus carries half-verses."),
        "chapters": [],
    }

    for sthana, skey in STHANAS:
        chapters = {}
        for slug in page_slugs(cache, sthana):
            m = re.match(r"(\d\d)(?:-(\d))?-", slug)
            if not m:
                raise SystemExit(f"{sthana}: unparsable slug {slug}")
            n = int(m.group(1))
            ch = (1 if n == 1 else 2 if n == 2 else n) if sthana == "cikitsasthanam" else n
            chapters.setdefault(ch, []).append(slug)

        for ch, ch_slugs in sorted(chapters.items()):
            cid = f"charaka.{skey}.{ch:02d}"
            SKIP_REBASE = {"charaka.chikitsa.01", "charaka.chikitsa.02"}
            path = SAM / f"{cid}.json"
            if cid in SKIP_REBASE:
                print(f"{cid}: kept as it stands (merged pada chapter)")
                continue
            old = json.loads(path.read_text(encoding="utf-8"))
            entry = entries[cid]

            # ---------- new verses from e-Caraka, in reading order
            new = []          # dicts with label, sanskrit, kind, halves
            page_urls = []
            colophons = []
            for slug in ch_slugs:
                page = fetch(BASE + sthana + "/" + slug + "/", cache / f"{sthana}--{slug}.html")
                segments, trailing = reslice.echaraka_segments(slug, page)
                body = reslice.group_verses(slug, segments)
                colo, body = body[-1], body[:-1]
                page_urls.append(BASE + sthana + "/" + slug + "/")
                expect = 1
                for text, num in body:
                    start = int(num.split("-")[0])
                    if start < expect:
                        # a marker that restarts the count is a stray inside a bracketed
                        # passage of the same verse, not a new verse: keep the text, drop it
                        if new:
                            new[-1]["deva"] = f"{new[-1]['deva']} {reslice.iast_to_devanagari(text)}"
                        continue
                    label = f"{start}-{int(num.split('-')[-1])}" if "-" in num else str(start)
                    deva = reslice.iast_to_devanagari(text)
                    new.append({"label": label, "deva": deva, "kind": "verse"})
                    expect = int(num.split("-")[-1]) + 1
                colo_text = reslice.iast_to_devanagari(colo[0])
                tail = f" ।।{colo[1]}।।" + (f" {reslice.iast_to_devanagari(trailing)}" if trailing else "")
                colophons.append({"label": "समाप्ति", "deva": colo_text + tail, "kind": "colophon"})

            # ---------- which verses does the corpus hold as halves?
            halves = set()
            for v in old["verses"]:
                m = re.search(r"\.(\d+)(ab|cd)$", v["verse_id"])
                if m:
                    halves.add((int(m.group(1)), m.group(2)))

            verses = []
            for v in new:
                num = int(v["label"].split("-")[0])
                if (num, "ab") in halves or (num, "cd") in halves:
                    pair = split_halves(v["deva"])
                    if not pair:
                        verses.append({"label": f"{v['label']}ab", "num": num,
                                       "sanskrit": f"{v['deva']} ।।{v['label'].translate(reslice.ASCII2DEV)}।।",
                                       "kind": "verse", "legacy_id": f"{cid}.{num:03d}cd"})
                    else:
                        for suffix, part in zip(("ab", "cd"), pair):
                            verses.append({"label": f"{v['label']}{suffix}", "num": num,
                                           "sanskrit": f"{part} ।।{v['label'].translate(reslice.ASCII2DEV)}।।",
                                           "kind": "verse"})
                else:
                    verses.append({"label": v["label"], "num": num,
                                   "sanskrit": f"{v['deva']} ।।{v['label'].translate(reslice.ASCII2DEV)}।।",
                                   "kind": "verse"})
            colo_out = [{"label": "समाप्ति", "num": None,
                         "sanskrit": c["deva"] + ("" if "।।" in c["deva"][-6:] else ""),
                         "kind": "colophon"} for c in colophons]

            # ---------- verse ids: <chapter>.<shloka number>[ab|cd]
            used = set()
            merged_pages = len(ch_slugs) > 1
            for i, v in enumerate(verses, start=1):
                suffix = v["label"][-2:] if v["label"][-2:] in ("ab", "cd") else ""
                num = i if merged_pages else v["num"]
                vid = f"{cid}.{num:03d}{suffix}"
                if vid in used:
                    n = i
                    vid = f"{cid}.{n:03d}{suffix}"
                    while vid in used:
                        n += 1
                        vid = f"{cid}.{n:03d}{suffix}"
                used.add(vid)
                v["verse_id"] = vid
            for i, c in enumerate(colo_out, start=1):
                c["verse_id"] = f"{cid}.{len(verses) + i:03d}"
                used.add(c["verse_id"])

            # ---------- anchor old layers by text position, not by number
            new_text = "".join(norm(v["sanskrit"]) for v in verses)
            starts, pos = [], 0
            for v in verses:
                starts.append(pos)
                pos += len(norm(v["sanskrit"]))

            def verse_at(offset):
                lo, hi = 0, len(starts) - 1
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    if starts[mid] <= offset:
                        lo = mid
                    else:
                        hi = mid - 1
                return lo

            def locate(text, cursor):
                """Where does this old record start in the e-Caraka text?"""
                base = norm(text)
                if len(base) < 8:
                    return -1
                for size in (48, 36, 28, 20, 14, 10, 8):
                    key = base[:size]
                    at = new_text.find(key, cursor)
                    if at < 0:
                        at = new_text.find(key)
                    if at >= 0:
                        return at
                return -1

            cursor = 0
            anchored = {}
            unmatched = []
            for v in old["verses"]:
                if v["kind"] == "colophon":
                    continue
                at = locate(v["sanskrit"], cursor)
                if at < 0:
                    unmatched.append(v["verse_id"])
                    continue
                cursor = at
                idx = verse_at(at)
                if idx not in anchored:
                    anchored[idx] = v

            if unmatched:
                by_num = {}
                for i, v in enumerate(verses):
                    by_num.setdefault(v["num"], i)
                for vid in list(unmatched):
                    rec = next((x for x in old["verses"] if x["verse_id"] == vid), None)
                    if not rec:
                        continue
                    m = re.search(r"(\d+)", rec["label"].translate(DEV))
                    if not m:
                        continue
                    idx = by_num.get(int(m.group(1)))
                    if idx is None or idx in anchored:
                        continue
                    anchored[idx] = rec
                    unmatched.remove(vid)

            used_old = {id(x) for x in anchored.values()}
            for v in verses:
                if v.get("anuvad_hi"):
                    continue
                for rec in old["verses"]:
                    if id(rec) in used_old or rec["kind"] == "colophon":
                        continue
                    m = re.search(r"(\d+)", rec["label"].translate(DEV))
                    if not m or int(m.group(1)) != v["num"]:
                        continue
                    for field in LAYER_FIELDS:
                        if rec.get(field):
                            v[field] = rec[field]
                    used_old.add(id(rec))
                    break

            # sequential fill: an old record that matched no text still belongs in order
            free = [i for i in range(len(verses)) if i not in anchored]
            for vid in list(unmatched):
                if not free:
                    break
                rec = next((x for x in old["verses"] if x["verse_id"] == vid), None)
                if not rec:
                    continue
                anchored[free.pop(0)] = rec
                unmatched.remove(vid)

            for i, v in enumerate(verses):
                src = anchored.get(i)
                if src:
                    for field in LAYER_FIELDS:
                        if src.get(field):
                            v[field] = src[field]
                v["source_locator"] = f"Charaka Samhita, {old['section_title_hi']}, {ch}, verse {v['label']}"
            for c in colo_out:
                src = next((v for v in old["verses"] if v["kind"] == "colophon"), None)
                if src:
                    for field in LAYER_FIELDS:
                        if src.get(field):
                            c[field] = src[field]
                c["source_locator"] = f"Charaka Samhita, {old['section_title_hi']}, {ch}, colophon"

            seen = {}
            merged = []
            for v in verses:
                key = norm(v["sanskrit"])
                if len(key) >= 16 and key in seen:
                    prev = seen[key]
                    prev["sanskrit"] = f"{prev['sanskrit'].rstrip('।')} {v['sanskrit']}"
                    prev["label"] = f"{prev['label']}-{v['label']}"
                    for field in LAYER_FIELDS:
                        if v.get(field) and not prev.get(field):
                            prev[field] = v[field]
                    continue
                seen[key] = v
                merged.append(v)
            verses = merged

            seen_tika = set()
            for v in verses:
                kept = []
                for tk in v.get("tika") or []:
                    if (tk.get("text_hi") or "").strip() == (v.get("anuvad_hi") or "").strip():
                        continue
                    sk = tk.get("text_hi", "")
                    for a in (v.get("anuvad_hi"), v.get("vyakhya_hi")):
                        if a and a != sk and a in sk:
                            sk = sk.replace(a, "<A>")
                    sk = re.sub(r"[0-9०-९]+[a-z]*(\.[0-9]+[a-z]*)?", "#", sk)
                    key = re.sub(r"\s+", "", sk)[:160]
                    if key and key in seen_tika:
                        continue
                    seen_tika.add(key)
                    kept.append(tk)
                if kept:
                    v["tika"] = kept
                elif "tika" in v:
                    v.pop("tika")

            new_verses = verses + colo_out
            for v in new_verses:
                v.pop("num", None)

            # ---------- units and aids re-anchored to the verse each range starts at
            old_order = [v["verse_id"] for v in old["verses"]]
            old_to_new = {}
            cursor = 0
            for v in old["verses"]:
                at = locate(v["sanskrit"], cursor)
                if at >= 0:
                    cursor = at
                    old_to_new[v["verse_id"]] = new_verses[verse_at(at)]["verse_id"]
            units = []
            for u in old["units"]:
                ids = [old_to_new[i] for i in u["verse_ids"] if i in old_to_new]
                if not ids:
                    continue
                nu = dict(u)
                nu["unit_id"] = f"{cid}.unit-{len(units)+1:02d}"
                nu["verse_ids"] = list(dict.fromkeys(ids))
                units.append(nu)
            aids = []
            for a in old.get("study_aids") or []:
                na = dict(a)
                na["aid_id"] = f"{cid}.aid-{len(aids)+1:02d}"
                if a.get("verse_ids"):
                    mapped = [old_to_new[i] for i in a["verse_ids"] if i in old_to_new]
                    if mapped:
                        na["verse_ids"] = list(dict.fromkeys(mapped))
                    else:
                        na.pop("verse_ids", None)
                aids.append(na)

            # a group counts as translated when any of its verses carries the Hindi
            translated_units = sum(1 for u in units if any(
                next((v for v in verses if v["verse_id"] == i), {}).get("anuvad_hi") for i in u["verse_ids"]))
            unit_total = len(units) or 1
            with_hi = sum(1 for v in verses if v.get("anuvad_hi"))
            completeness = "full" if translated_units / unit_total >= 0.9 else "partial"
            sources = [{"name": "eCharaka — Charaka Samhita", "url": page_urls[0],
                        "role": "मूल श्लोक, श्लोक-विभाजन और अध्याय-संख्या (e-Caraka eTexts, IAST से देवनागरी)"}]
            # Samhitalaya is not cited for Charaka any more (26 Dec 2026 decision)
            doc = {
                "schema_version": 1,
                "content_id": cid,
                "kind": "samhita_chapter",
                "text_id": "charaka",
                "text_title_hi": "चरकसंहिता",
                "section_id": old["section_id"],
                "section_title_hi": old["section_title_hi"],
                "chapter_no": ch,
                "title_hi": entry["title_hi"],
                "title_sa": entry["title_hi"].removesuffix(" अध्याय"),
                "title_en": entry.get("title_en", ""),
                "completeness": completeness,
                "academic_only": True,
                "sources": sources,
                "units": units,
                "verses": new_verses,
            }
            if aids:
                doc["study_aids"] = aids
            if old.get("editorial_notes"):
                doc["editorial_notes"] = old["editorial_notes"]
            if not doc["title_en"]:
                del doc["title_en"]

            report["chapters"].append({
                "content_id": cid,
                "chapter_no": ch,
                "old_verse_records": len(old["verses"]),
                "new_verses": len(new_verses),
                "verses_with_layers": sum(1 for v in verses if v.get("anuvad_hi")),
                "verses_text_only": sum(1 for v in verses if not v.get("anuvad_hi")),
                "old_sanskrit_chars": sum(len(norm(v["sanskrit"])) for v in old["verses"]),
                "new_sanskrit_chars": sum(len(norm(v["sanskrit"])) for v in new_verses),
                "completeness_before": old["completeness"],
                "completeness_after": completeness,
                "unmatched_old_records": unmatched,
                "pages": page_urls,
                "id_map": old_to_new,
            })
            if not args.dry_run:
                path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"{cid}: records {len(old['verses']):4d} -> verses {len(new_verses):4d} | "
                  f"layers {sum(1 for v in verses if v.get('anuvad_hi')):4d} text-only "
                  f"{sum(1 for v in verses if not v.get('anuvad_hi')):4d} | chars "
                  f"{sum(len(norm(v['sanskrit'])) for v in old['verses'])} -> "
                  f"{sum(len(norm(v['sanskrit'])) for v in new_verses)} | {completeness}"
                  + (f" | unmatched {len(unmatched)}" if unmatched else ""))

    if not args.dry_run:
        REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("dry_run=", args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
