#!/usr/bin/env python3
"""
Merge the author's earlier Dravyaguna project ("Dravyaguna 97", Aanand Kumar,
https://github.com/aanandkumar799/Dravyaguna-97, https://aanandkumar799.github.io/Dravyaguna-97/)
into packages/content/data/dravya/dravya.starter.json.

The author confirmed (Dec 2026) the project is their own work and free to reuse here.

Rules
- Existing AaptaKosha cards (API Part I / Bhavaprakasha compilation, Devanagari values) win on every
  field they already carry (lists are not merged: the two spell the same names differently); the
  earlier project only fills empty fields and adds the dravyas the set lacked.
  Existing dravya_id values are kept so flashcard progress (card ids) survives.
- Rasa / guna / virya / vipaka / useful part are mapped from romanised terms to Devanagari with a
  closed vocabulary; anything outside it is kept as written. Karma terms from the earlier project stay
  romanised (no machine transliteration of an open vocabulary).
- Dosha effect is kept only where the earlier record states it plainly (pacified / aggravated);
  hedged phrases ("may increase when excessive") are dropped rather than guessed.
- Clinical sections of the earlier project (doctor quick reference, precautions, contraindications,
  modern drug interactions) are NOT imported: AaptaKosha is for classical study, not self-treatment.
- Photos: only records the earlier project marked verified-local, with an explicit licence version
  (or CC0 / public domain) and a named author, are copied; each keeps source URL, author and licence.
  Resized to WebP under apps/web/public/img/dravya/<id>/.
- Every touched card gets provenance "author_dravyaguna97" and stays review_status needs_expert_review.
- Disagreements between the two sources on rasa / virya / vipaka are written to
  review/dravya-dg97-conflicts.md for the faculty review list (existing value kept).

Usage: python3 scripts/fixes/2026-12-dravya-dg97-merge.py /path/to/Dravyaguna-97 [--no-images]
(run from packages/content) on the pre-merge set (git show db6cbdf:packages/content/data/dravya/dravya.starter.json).
Image conversion skips files that already exist.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]  # packages/content
REPO = HERE.parents[1]
DATA = HERE / "data" / "dravya" / "dravya.starter.json"
IMG_OUT = REPO / "apps" / "web" / "public" / "img" / "dravya"
CONFLICTS = HERE / "review" / "dravya-dg97-conflicts.md"
DG97_URL = "https://github.com/aanandkumar799/Dravyaguna-97"
PROV_NOTE = "From the author's earlier Dravyaguna project (Dravyaguna 97)"

RASA = {"madhura": "मधुर", "amla": "अम्ल", "lavana": "लवण", "katu": "कटु", "tikta": "तिक्त", "kashaya": "कषाय"}
GUNA = {
    "laghu": "लघु", "guru": "गुरु", "snigdha": "स्निग्ध", "ruksha": "रूक्ष", "tikshna": "तीक्ष्ण",
    "picchila": "पिच्छिल", "sara": "सर", "vikasi": "विकासी", "vikashi": "विकासी", "vyavayi": "व्यवायी",
    "sukshma": "सूक्ष्म", "mridu": "मृदु", "vishada": "विशद", "sita": "शीत", "sheeta": "शीत",
}
VIRYA = {"ushna": "उष्ण", "sheeta": "शीत", "anushnasheeta": "अनुष्णशीत"}
VIPAKA = {"katu": "कटु", "madhura": "मधुर", "amla": "अम्ल"}
# Ordered: the first keyword found in a (lower-cased) part phrase decides it.
PARTS = [
    (("root bark", "mula twak", "moola twak"), "मूलत्वक्"),
    (("heartwood",), "सारकाष्ठ"),
    (("whole plant", "panchanga", "pañcāṅga"), "पञ्चाङ्ग"),
    (("fruit pulp", "phala majja"), "फलमज्जा"),
    (("fruit rind", "pericarp"), "फलत्वक्"),
    (("seed kernel",), "बीजमज्जा"),
    (("seed oil", "oil", "taila"), "तैल"),
    (("stem bark", "bark", "twak"), "त्वक्"),
    (("rhizome", "kanda", "bulb", "tuber"), "कन्द"),
    (("root", "mula", "moola"), "मूल"),
    (("fruit", "phala"), "फल"),
    (("seed", "bija"), "बीज"),
    (("leaf", "leaves", "patra"), "पत्र"),
    (("flower", "pushpa"), "पुष्प"),
    (("latex", "ksheera"), "क्षीर"),
    (("resin", "niryasa", "gum"), "निर्यास"),
    (("gall", "keeta kosha"), "कीटकोश"),
    (("stem",), "काण्ड"),
]
DOSHA_SA = {"vata": "वात", "pitta": "पित्त", "kapha": "कफ"}
OK_LICENCES = {
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "Public domain": "https://creativecommons.org/publicdomain/mark/1.0/",
}
for v in ("1.0", "2.0", "2.5", "3.0", "4.0"):
    OK_LICENCES[f"CC BY {v}"] = f"https://creativecommons.org/licenses/by/{v}/"
    OK_LICENCES[f"CC BY-SA {v}"] = f"https://creativecommons.org/licenses/by-sa/{v}/"
OK_LICENCES["CC BY 3.0 US"] = "https://creativecommons.org/licenses/by/3.0/us/"
PART_ORDER = ["whole_plant", "habit", "flower", "leaf", "fruit", "seed", "root", "bark", "stem"]
PART_LABEL = {"whole_plant": "Whole plant", "habit": "Habit", "root": "Root", "stem": "Stem", "leaf": "Leaf",
              "flower": "Flower", "fruit": "Fruit", "seed": "Seed", "bark": "Bark"}
MAX_IMAGES = 3

# Existing card id → earlier-project id, where spellings differ (or the botanical name was revised).
ALIASES = {
    "bibhitaki": "vibhitaki", "manjishtha": "manjishta", "brihati": "bruhati", "trivrit": "trivrut",
    "ushira": "usheera", "aragvadha": "aragwadha", "kapikacchu": "kapikachhu", "agnimantha": "agnimanth",
    "bhringaraja": "bhrungaraja",
}


def clean(s) -> str:
    return re.sub(r"\s+", " ", str(s or "")).strip()


def as_list(v) -> list[str]:
    if isinstance(v, str):
        v = [x for x in re.split(r"[;,]", v)]
    return [clean(x) for x in (v or []) if clean(x)]


def dedupe(xs):
    seen, out = set(), []
    for x in xs:
        k = re.sub(r"[^a-z\u0900-\u097f]", "", x.lower())
        if k and k not in seen:
            seen.add(k)
            out.append(x)
    return out


def map_terms(xs, table):
    return dedupe([table.get(x.lower().strip(), x.strip()) for x in xs if x.strip()])


def map_parts(xs):
    out = []
    for raw in xs:
        for piece in re.split(r"[,/](?![^()]*\))| and ", raw):
            p = piece.strip().lower()
            if not p:
                continue
            hit = next((sa for keys, sa in PARTS if any(k in p for k in keys)), None)
            out.append(hit or piece.strip())
    return dedupe(out)


def dosha_state(s: str):
    s = clean(s).lower()
    if not s:
        return None
    if re.match(r"^(generally )?(pacif|shamaka|reduc)", s) or s.startswith("generally reduces"):
        return "shamaka"
    if s.startswith("aggravat"):
        return "vardhaka"
    return None  # hedged / contextual wording: leave unknown


def dosha_from_text(dk: str):
    """Parse an existing Devanagari दोषकर्म ("कफवातशामक, पित्तवर्धक") into the structured form."""
    out = {}
    for part in re.split(r"[,،]", dk):
        part = re.sub(r"\(.*?\)", "", part).strip()
        state = "shamaka" if "शामक" in part else "vardhaka" if "वर्धक" in part else None
        if not state:
            continue
        if "त्रिदोष" in part:
            for k in DOSHA_SA:
                out[k] = state
        for k, sa in DOSHA_SA.items():
            if sa in part:
                out[k] = state
    return out or None


def dosha_text(d: dict) -> str | None:
    sh = [DOSHA_SA[k] for k in ("vata", "pitta", "kapha") if d.get(k) == "shamaka"]
    vr = [DOSHA_SA[k] for k in ("vata", "pitta", "kapha") if d.get(k) == "vardhaka"]
    parts = []
    if len(sh) == 3:
        parts.append("त्रिदोषशामक")
    elif sh:
        parts.append("".join(sh) + "शामक")
    if vr:
        parts.append("".join(vr) + "वर्धक")
    return ", ".join(parts) or None


def source_titles(rec) -> list[str]:
    out = []
    for s in rec.get("sources") or []:
        if s.get("type") == "image":
            continue
        t = clean(s.get("title"))
        if s.get("license"):
            t += f" ({s['license']})"
        if t:
            out.append(t)
    return dedupe(out)


def shlokas(rec):
    cr = rec.get("classical_reference") or {}
    texts = [clean(x) if "\n" not in x else x.strip() for x in cr.get("shlokas") or [] if str(x).strip()]
    # Only Devanagari verse text; romanised or OCR fragments are skipped.
    texts = [t for t in texts if len(re.findall(r"[\u0900-\u097f]", t)) > 0.6 * len(re.sub(r"\s", "", t))]
    if not texts:
        return None
    refs = [clean(x) for x in (cr.get("nighantu_references") or []) + (cr.get("samhita_references") or []) if clean(x)]
    return [{"text_sa": t, "ref": "; ".join(refs) or "Reference not recorded", "status": "needs_text_verification"} for t in texts]


def pick_images(pid, manifest, images_on: bool, dg_root: Path):
    recs = [r for r in manifest if r["plant_id"] == pid and r.get("verification_status") == "verified-local"]
    recs.sort(key=lambda r: PART_ORDER.index(r["part"]) if r["part"] in PART_ORDER else 99)
    out = []
    for r in recs:
        lic = clean(r.get("license"))
        lic_norm = "CC BY 3.0 US" if lic.lower() == "cc by 3.0 us" else lic
        if lic_norm not in OK_LICENCES:
            continue  # unversioned "CC BY" / "CC BY-SA": licence unclear → skipped
        author = clean(r.get("author"))
        if not author and lic_norm not in ("CC0", "Public domain"):
            continue
        src = dg_root / r["image_path"]
        if not src.exists():
            continue
        rel = f"/img/dravya/{pid}/{r['part']}"
        cover = not out  # the first (best) photo is the card cover and also gets a small thumbnail
        if images_on:
            write_webp(src, IMG_OUT / pid, r["part"], thumb=cover)
        out.append({
            "src": f"{rel}.webp",
            **({"thumb": f"{rel}-sm.webp"} if cover else {}),
            "part": PART_LABEL.get(r["part"], r["part"]),
            "author": author or "Unknown (public domain)",
            "licence": lic_norm,
            "licence_url": OK_LICENCES[lic_norm],
            "source_url": r["source_url"],
            "source_name": clean(r.get("source_name")) or "Wikimedia Commons",
        })
        if len(out) >= MAX_IMAGES:
            break
    return out or None


def write_webp(src: Path, outdir: Path, part: str, thumb: bool):
    from PIL import Image, ImageOps

    outdir.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        for suffix, width, q in (("", 640, 60), ("-sm", 360, 58))[: 2 if thumb else 1]:
            dst = outdir / f"{part}{suffix}.webp"
            if dst.exists():
                continue
            c = im.copy()
            c.thumbnail((width, width * 1.4))
            c.save(dst, "WEBP", quality=q, method=6)


def from_dg(rec):
    """The earlier project's record in this set's field shapes (no ids, no review fields)."""
    idt, dg, th = rec["identity"], rec["dravya_guna"], rec["therapeutics"]
    out = {
        "name_sa": clean(idt.get("sanskrit_name")),
        "name_hi": clean(idt.get("hindi_name")),
        "name_en": clean(idt.get("english_name")) or clean(idt.get("name")),
        "name_iast": clean(idt.get("transliteration")) or None,
        "botanical_name": clean(idt.get("botanical_name")),
        "family": clean(idt.get("family")) or None,
        "rasa": map_terms(as_list(dg.get("rasa")), RASA) or None,
        "guna": map_terms(as_list(dg.get("guna")), GUNA) or None,
        "virya": VIRYA.get(clean(dg.get("virya")).lower(), clean(dg.get("virya"))) or None,
        "vipaka": VIPAKA.get(clean(dg.get("vipaka")).lower(), clean(dg.get("vipaka"))) or None,
        "prabhava": [p[:1].upper() + p[1:] for p in dedupe(as_list(dg.get("prabhava")))] or None,
        "karma": [k[:1].upper() + k[1:] for k in dedupe(as_list(dg.get("karma")))] or None,
        "useful_part": map_parts(as_list(th.get("useful_part"))) or None,
        "paryaya": dedupe(as_list(idt.get("synonyms"))) or None,
        "amayika_prayoga": dedupe(as_list(th.get("indications"))) or None,
        "matra": [clean(th["dose"])] if clean(th.get("dose")) else None,
        "kalpa": dedupe([clean(f.get("name")) for f in rec.get("formulations") or [] if clean(f.get("name"))]) or None,
    }
    dosha = {k: s for k in DOSHA_SA if (s := dosha_state((rec.get("dosha") or {}).get(k, "")))}
    out["dosha"] = dosha or None
    out["dosha_karma"] = dosha_text(dosha) if dosha else None
    ident = rec.get("identification") or {}
    points = dedupe(as_list(ident.get("identification_points"))) or dedupe(as_list((rec.get("student") or {}).get("identification_points")))
    desc = clean(ident.get("description"))
    if desc or points:
        out["identification"] = {k: v for k, v in (("description_en", desc), ("points_en", points)) if v}
    st = rec.get("student") or {}
    out["exam_points_en"] = dedupe(as_list(st.get("exam_points"))) or None
    out["viva_en"] = [clean(q) for q in st.get("viva_questions") or [] if clean(q)] or None
    out["constituents_en"] = dedupe(as_list((rec.get("phytochemistry") or {}).get("major_constituents"))) or None
    out["shlokas"] = shlokas(rec)
    cc = rec.get("classical_classification") or []
    gana = {}
    for c in cc:
        a = clean(c.get("authority")).lower()
        if a in ("charaka", "sushruta") and c.get("gana"):
            gana[a] = [clean(g) for g in c["gana"] if clean(g)]
    out["gana"] = gana or None
    return out


FIELD_ORDER = [
    "dravya_id", "ncism_order", "syllabus", "name_sa", "name_hi", "name_en", "name_iast", "botanical_name", "family",
    "paryaya", "rasa", "guna", "virya", "vipaka", "prabhava", "karma", "dosha_karma", "dosha", "useful_part", "gana",
    "amayika_prayoga", "matra", "kalpa", "identification", "exam_points_en", "viva_en", "constituents_en", "shlokas",
    "images", "source", "provenance", "review_status", "reviewed_by",
]


def ordered(d):
    return {k: d[k] for k in FIELD_ORDER if d.get(k) not in (None, [], {}, "")}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dg_root = Path(sys.argv[1]).resolve()
    images_on = "--no-images" not in sys.argv
    doc = json.loads(DATA.read_text())
    if any("provenance" in i for i in doc["items"]):
        sys.exit("dravya.starter.json is already merged. Restore the pre-merge file first:\n"
                 "  git show db6cbdf:packages/content/data/dravya/dravya.starter.json > data/dravya/dravya.starter.json")
    manifest = json.loads((dg_root / "data" / "curated-image-manifest.json").read_text())["records"]
    dg = {}
    for f in sorted((dg_root / "data" / "plants").glob("*.json")):
        r = json.loads(f.read_text())
        dg[r["id"]] = r

    before = len(doc["items"])
    used, conflicts, merged = set(), [], []
    for item in doc["items"]:
        item["dosha"] = dosha_from_text(item.get("dosha_karma", ""))
        item["provenance"] = ["aaptakosha_compilation"]
        did = ALIASES.get(item["dravya_id"], item["dravya_id"])
        rec = dg.get(did)
        if not rec:
            merged.append(ordered(item))
            continue
        used.add(did)
        new = from_dg(rec)
        for f in ("rasa", "virya", "vipaka"):
            a, b = item.get(f), new.get(f)
            norm = lambda v: {re.sub(r"\s*\(.*?\)", "", x).strip() for x in (v if isinstance(v, list) else [v])}
            if a and b and "·" not in str(a) and norm(a) != norm(b):
                conflicts.append((item["dravya_id"], f, a, b))
        for k, v in new.items():
            if v in (None, [], {}):
                continue
            # Lists the card already has (paryaya, kalpa, ...) are kept as they are: the two sources spell
            # the same names differently (वाजिगन्धा / वाजीगन्धा, Asvagandhadyarista / Ashwagandharishta).
            if k == "dosha":
                item[k] = item.get(k) or v
            elif not item.get(k):
                item[k] = v
        item["ncism_order"] = rec.get("order") if rec.get("category") == "NCISM-97" else None
        item["syllabus"] = "ncism_97" if rec.get("category") == "NCISM-97" else "supplementary"
        item["images"] = pick_images(did, manifest, images_on, dg_root)
        item["provenance"] = ["aaptakosha_compilation", "author_dravyaguna97"]
        merged.append(ordered(item))

    added = 0
    for did, rec in sorted(dg.items(), key=lambda kv: (kv[1].get("order") or 999, kv[0])):
        if did in used:
            continue
        new = from_dg(rec)
        titles = source_titles(rec)
        item = {
            "dravya_id": did,
            **new,
            "ncism_order": rec.get("order") if rec.get("category") == "NCISM-97" else None,
            "syllabus": "ncism_97" if rec.get("category") == "NCISM-97" else "supplementary",
            "images": pick_images(did, manifest, images_on, dg_root),
            "source": f"{PROV_NOTE} ({DG97_URL}, data/plants/{did}.json)"
            + (f", compiled there from: {'; '.join(titles)}" if titles else ""),
            "provenance": ["author_dravyaguna97"],
            "review_status": "needs_expert_review",
        }
        merged.append(ordered(item))
        added += 1

    # Syllabus order first (NCISM 1–97), then supplementary, then anything without an order.
    def key(d):
        return (0 if d.get("syllabus") == "ncism_97" else 1 if d.get("syllabus") == "supplementary" else 2,
                d.get("ncism_order") or 999, d["name_en"].lower())

    merged.sort(key=key)
    doc["items"] = merged
    doc["title_en"] = "Dravya cards — NCISM Dravyaguna set"
    doc["disclaimer_en"] = (
        "AaptaKosha editorial compilation from the Ayurvedic Pharmacopoeia of India (API, Part I, Govt of India) and "
        "Bhavaprakasha Nighantu, extended with the author's earlier Dravyaguna project (Dravyaguna 97); the source is "
        "named on each card. NOT yet reviewed by a Dravyaguna faculty member — verify every property against your "
        "prescribed textbook before relying on it. Where sources differ, the API value is kept and the difference is "
        "listed for review. Doses are classical/API adult doses for study only. Photos are credited to their "
        "photographers under the licence shown. For academic study only — not a guide to self-treatment."
    )
    doc["disclaimer_hi"] = (
        "यह संग्रह आयुर्वेदिक फार्माकोपिया ऑफ इण्डिया (API, भाग I, भारत सरकार) और भावप्रकाश निघण्टु से AaptaKosha द्वारा "
        "संकलित है, और लेखक के पूर्व द्रव्यगुण प्रोजेक्ट (Dravyaguna 97) से विस्तारित है; हर कार्ड पर स्रोत दिया है। अभी "
        "द्रव्यगुण विशेषज्ञ द्वारा सत्यापित नहीं है — प्रत्येक गुणधर्म अपनी निर्धारित पाठ्यपुस्तक से मिलाएँ। मात्रा केवल अध्ययन "
        "हेतु है। चित्र अपने छायाकारों के नाम और लाइसेंस सहित दिए गए हैं। केवल शैक्षणिक अध्ययन हेतु — स्व-चिकित्सा हेतु नहीं।"
    )
    DATA.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")

    lines = [
        "# Dravya: Dravyaguna 97 vs existing cards — differences for faculty review",
        "",
        f"Generated by `scripts/fixes/2026-12-dravya-dg97-merge.py` from {DG97_URL}. The existing (API / Bhavaprakasha) "
        "value is kept on the card; the earlier project's value is listed here. Some are recension or ordering differences "
        "(e.g. rasa listed in a different set), some may be errors on either side.",
        "",
        "| dravya | field | card (kept) | Dravyaguna 97 |",
        "| --- | --- | --- | --- |",
    ]
    for did, f, a, b in conflicts:
        fa = ", ".join(a) if isinstance(a, list) else a
        fb = ", ".join(b) if isinstance(b, list) else b
        lines.append(f"| {did} | {f} | {fa} | {fb} |")
    CONFLICTS.write_text("\n".join(lines) + "\n")
    print(f"dravya before {before}, matched {len(used)}, added {added}, after {len(merged)}, conflicts {len(conflicts)}")


if __name__ == "__main__":
    main()
