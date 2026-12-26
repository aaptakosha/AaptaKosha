#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assembles one SA2 study note from its authored part file.

Every quoted verse is emitted from the saved samhita text by verse_id, so the श्लोक lines,
पदच्छेद and अन्वय are the app's own witness text and cannot drift from it. The authored part
file supplies only what is editorial: framing prose, tables, the Hindi अनुवाद and the English
line, the boxes, the figure and the practice pointer.

    python3 packages/content/scripts/sa2-rebuild/build.py su13
    python3 packages/content/scripts/sa2-rebuild/build.py --all
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATA = ROOT / "packages/content/data"
PARTS = HERE / "parts"
DEV = str.maketrans("0123456789", "०१२३४५६७८९")
LABELS = {"must": "Must know", "good": "Good to know"}


def dev(n):
    return str(n).translate(DEV)


def corpus_of(source):
    text = source.split(".")[0]
    return json.loads((DATA / "samhita" / text / f"{source}.json").read_text(encoding="utf-8"))


def ref_label(abbr, label):
    lab = re.sub(r"\s*[–-]\s*", "–", label.strip())
    return f"{abbr}/{''.join(dev(c) if c.isdigit() else c for c in lab)}"


def verse_lines(sa):
    """Split a stored verse into display lines: one per numbered verse, else at the central danda."""
    sa = re.sub(r"\s+", " ", sa).strip()
    marks = list(re.finditer(r"॥\s*[०-९0-9]+\s*॥|।।\s*[०-९0-9]+\s*।।", sa))
    if len(marks) >= 2:
        out, last = [], 0
        for m in marks:
            out.append(sa[last:m.end()].strip())
            last = m.end()
        if sa[last:].strip():
            out.append(sa[last:].strip())
        return out
    if len(sa) > 55:
        cuts = [m.end() for m in re.finditer(r"॥|।", sa)]
        if cuts:
            mid = len(sa) / 2
            cut = min(cuts, key=lambda c: abs(c - mid))
            if 20 < cut < len(sa) - 20:
                return [sa[:cut].strip(), sa[cut:].strip()]
    return [sa]


def render_shloka(blk, verses, abbr):
    v = verses.get(blk["v"])
    if v is None:
        raise SystemExit(f"verse not in source: {blk['v']}")
    missing = [k for k in ("padaccheda_sa", "anvaya_sa") if not v.get(k)]
    if missing and not blk.get("allow_missing"):
        raise SystemExit(f"{blk['v']} has no {missing} in the saved text; pick another verse or set allow_missing")
    tag = blk.get("tag", "Important")
    head = f"> [!SHLOKA] {ref_label(abbr, v['label'])} · {tag}" if tag else f"> [!SHLOKA] {ref_label(abbr, v['label'])}"
    out = [head]
    out += [f"> {ln}" for ln in verse_lines(v["sanskrit"])]
    if v.get("padaccheda_sa"):
        out.append(f"> **पदच्छेद:** {v['padaccheda_sa'].strip()}")
    if v.get("anvaya_sa"):
        out.append(f"> **अन्वय:** {v['anvaya_sa'].strip()}")
    if blk.get("hi"):
        out.append(f"> **हिन्दी अनुवाद** (AaptaKosha editorial): {blk['hi']}")
    if blk.get("en"):
        out.append(f"> *English:* {blk['en']}")
    return "\n".join(out)


def box(kind, title, lines):
    out = [f"> [!{kind}] {title}" if title else f"> [!{kind}]"]
    out += [f"> {ln}" if ln else ">" for ln in lines]
    return "\n".join(out)


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(["---"] * len(header)) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def render_block(b, verses, abbr):
    t = b["t"]
    if t == "p":
        return b["text"]
    if t == "sub":
        return f"### {b['text']}"
    if t == "key":
        return box("KEY", b.get("title", "Key points"), b["lines"])
    if t == "memory":
        return box("MEMORY", b.get("title", "Mnemonic"), b["lines"])
    if t == "mistake":
        return box("MISTAKE", b.get("title", "Common error"), b["lines"])
    if t == "clinical":
        return box("CLINICAL", b.get("title", "Correlation"), b["lines"])
    if t == "table":
        return table(b["header"], b["rows"])
    if t == "shloka":
        return render_shloka(b, verses, abbr)
    if t == "image":
        return f"![{b['alt']}](/notes/img/{b['name']}.svg)"
    if t in ("ol", "ul"):
        mark = (lambda i: f"{i+1}. ") if t == "ol" else (lambda i: "- ")
        return "\n".join(mark(i) + it for i, it in enumerate(b["items"]))
    raise SystemExit(f"unknown block type {t}")


def sources_bullet(corpus, abbr):
    src = "; ".join(f"{s['name']}" for s in corpus.get("sources", []))
    return (
        f"- **{abbr}** — {corpus['title_hi']} ({corpus.get('title_sa','')}), "
        f"quoted from the app's own text of the chapter ({src}). पदच्छेद and अन्वय are that text's; "
        f"the हिन्दी अनुवाद of each quoted verse and the English line are AaptaKosha editorial."
    )


def load_spec(nid):
    """A chapter is authored in pieces: parts/<nid>/00-head.json then numbered section files."""
    d = PARTS / nid
    if d.is_dir():
        head = json.loads((d / "00-head.json").read_text(encoding="utf-8"))
        sections = []
        for f in sorted((d / "note").glob("*.json")):
            chunk = json.loads(f.read_text(encoding="utf-8"))
            sections.extend(chunk)
        head["sections"] = sections
        return head
    return json.loads((PARTS / f"{nid}.json").read_text(encoding="utf-8"))


def practice_line(spec):
    """The last line names the linked set and its real counts, read from the set file."""
    if spec.get("practice"):
        return spec["practice"]
    p = DATA / "assessments" / f"{spec['set_id']}.json"
    if not p.exists():
        raise SystemExit(f"no set at {p}; build the set first or write spec['practice']")
    s = json.loads(p.read_text(encoding="utf-8"))
    n = len(s.get("questions", []))
    laq = sum(1 for b in s.get("written", []) if b["heading"].lower().startswith("long") for _ in b["questions"])
    saq = sum(1 for b in s.get("written", []) if b["heading"].lower().startswith("short") for _ in b["questions"])
    parts = [f"{n} MCQs"] + ([f"{laq} long answers"] if laq else []) + ([f"{saq} short answers"] if saq else [])
    return f"this chapter's questions live in the set *{s['title_hi']}* ({', '.join(parts)}), open from the button under this note."


def build(nid):
    spec = load_spec(nid)
    corpus = corpus_of(spec["source"])
    verses = {v["verse_id"]: v for v in corpus["verses"]}
    abbr = spec["ref_abbr"]
    lines = [f"# {spec['heading']}", "", f"> {spec['scope']}", "", f"> {spec['credit']}", ""]
    for sec in spec["sections"]:
        lines.append(f"## {sec['h']} · {LABELS[sec['label']]}")
        lines.append("")
        for b in sec["blocks"]:
            lines.append(render_block(b, verses, abbr))
            lines.append("")
    lines.append("## Sources · Good to know")
    lines.append("")
    lines.append(sources_bullet(corpus, abbr))
    for extra in spec.get("sources_extra", []):
        lines.append(extra)
    lines.append(f"- Figure: an AaptaKosha schematic drawn from this note's text; not a reproduction of any published diagram.")
    lines.append("")
    lines.append(f"> **Practice:** {practice_line(spec)}")
    body = "\n".join(lines).rstrip() + "\n"
    check(spec, body, verses)
    note = {
        "schema_version": 1,
        "content_id": spec["note_id"],
        "kind": "study_note",
        "title": spec["title_field"],
        "subject_id": "AyUG-SA2",
        "review_status": spec.get("review_status", "source_checked"),
        "related": {"assessment": spec["set_id"]},
        "body_md": body,
    }
    out = DATA / "notes" / f"{spec['note_id']}.json"
    out.write_text(json.dumps(note, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    words = len(re.sub(r"[^\w\s]", " ", body).split())
    print(f"{nid}: {spec['note_id']} {words} words, {body.count('[!SHLOKA]')} shlokas -> {out.relative_to(ROOT)}")


def check(spec, body, verses):
    errs = []
    heads = re.findall(r"^## (.+)$", body, re.M)
    for h in heads:
        if not re.search(r" · (Must know|Good to know)$", h):
            errs.append(f"heading without badge: {h}")
    for kind, least in (("KEY", 1), ("MEMORY", 1), ("MISTAKE", 1), ("CLINICAL", 1), ("SHLOKA", 6)):
        if body.count(f"[!{kind}]") < least:
            errs.append(f"needs at least {least} {kind} box(es)")
    if "[!EXAM]" in body:
        errs.append("exam box in the reading path")
    if re.search(r"\bMCQ\b", body):
        errs.append("MCQ text in the note body")
    imgs = re.findall(r"!\[[^\]]*\]\(/notes/img/([^)]+)\)", body)
    if len(imgs) != 1:
        errs.append(f"expected exactly one figure, found {len(imgs)}")
    for n in imgs:
        for ext in (".svg", ".png"):
            p = ROOT / "apps/web/public/notes/img" / (n[:-4] + ext)
            if not p.exists():
                errs.append(f"missing figure file {p.name}")
    if not body.rstrip().endswith("</END>"):
        pass
    if not body.rstrip().splitlines()[-1].startswith("> **Practice:**"):
        errs.append("last line is not the practice pointer")
    # every quoted verse line must be a substring of the saved witness
    for m in re.finditer(r"> \[!SHLOKA\] (.+?) · .*?\n((?:> .*\n)+)", body):
        ref = m.group(1)
        for ln in m.group(2).splitlines():
            txt = ln[2:].strip()
            if not txt or txt.startswith("**") or txt.startswith("*"):
                continue
            key = re.sub(r"\s+", "", txt)
            hit = [v for v in verses.values() if key and key in re.sub(r"\s+", "", v["sanskrit"])]
            if not hit:
                errs.append(f"unwitnessed verse line under {ref}: {txt[:40]}")
    if errs:
        raise SystemExit(f"{spec['nid']}: " + "; ".join(errs))


def main(argv):
    if not argv or argv[0] == "--all":
        nids = sorted([p.stem for p in PARTS.glob("*.json")] + [p.name for p in PARTS.iterdir() if p.is_dir()])
    else:
        nids = argv
    for nid in nids:
        build(nid)


if __name__ == "__main__":
    main(sys.argv[1:])
