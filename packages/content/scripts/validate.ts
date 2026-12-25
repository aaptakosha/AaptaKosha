/**
 * Content schema validation (run in CI):
 *  1. registry.json parses; content_ids are unique; every path exists.
 *  2. every data file (except provenance/) is listed in the registry exactly once.
 *  3. each file parses with the zod schema for its kind and its content_id/kind match the registry.
 *  4. ids are globally unique (verses, units, questions, cards, dravya).
 *  5. cross references resolve (units → verses, questions → verses/units/content,
 *     curriculum links, daily shloka set, chapter_ref, samhita_ref, provenance_path).
 *  6. src/generated/loaders.ts is up to date with the registry.
 *  7. Sanskrit/Hindi fields are non-empty; every MCQ has an explanation; scraped web text and English-in-Hindi fields are errors.
 *  9. text structures (structure/<text>.json): schema, declared chapter counts, unique slugs/ids, every registry
 *     samhita chapter listed with the same text and number, chapter notes resolve, chapter-links.json up to date.
 *  8. study-note images: every `![caption](/notes/img/name.svg)` line resolves to
 *     apps/web/public/notes/img/name.svg and its PNG twin name.png (used by the mobile app);
 *     any other line starting with `![` is an error (unsupported image syntax).
 */
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { dirname, join, relative } from "node:path";
import { fileURLToPath } from "node:url";
import {
  CALLOUT_KINDS,
  IMAGE_LINE_RE,
  noteExam,
  noteExamMcqs,
  noteExamSource,
  Registry,
  SCHEMAS_BY_KIND,
  imageSources,
  pngTwin,
  linkedContentIds,
  SamhitaStructure,
  structureIssues,
  verseTierIssues,
  type AnyContent,
  type Curriculum,
} from "@aaptakosha/core";
import { renderLoaders } from "./generate-loaders";
import { renderChapterLinks } from "./generate-chapter-links";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const dataDir = join(root, "data");
const webPublic = join(root, "../../apps/web/public");
const errors: string[] = [];
const warnings: string[] = [];
const err = (m: string) => errors.push(m);

function walk(dir: string): string[] {
  return readdirSync(dir).flatMap((f) => {
    const p = join(dir, f);
    return statSync(p).isDirectory() ? walk(p) : [p];
  });
}

const read = (rel: string) => JSON.parse(readFileSync(join(dataDir, rel), "utf8")) as unknown;

// No MCQs without explanation: a question whose explanation is missing, empty or a placeholder
// is an error, in an assessment set and in a note's own inline MCQ block alike.
const PLACEHOLDER_RE = /^(?:tbd|todo|n\/?a|none|pending|explanation (?:pending|missing)|-+|—+|\.\.\.)?$/i;
const noExplanation = (q: { explanation_hi?: string }) => {
  const t = (q.explanation_hi ?? "").trim();
  return t.length === 0 || PLACEHOLDER_RE.test(t);
};


const regParsed = Registry.safeParse(read("registry.json"));
if (!regParsed.success) {
  console.error(regParsed.error.issues.slice(0, 20));
  process.exit(1);
}
const registry = regParsed.data;

const ids = new Set<string>();
const WEB_PUBLIC = join(root, "..", "..", "apps", "web", "public");
const ncismOrders = new Map<number, string>();
for (const e of registry.entries) {
  if (ids.has(e.content_id)) err(`duplicate content_id in registry: ${e.content_id}`);
  ids.add(e.content_id);
  if (!existsSync(join(dataDir, e.path))) err(`${e.content_id}: path does not exist: ${e.path}`);
  if (e.provenance_path && !existsSync(join(dataDir, e.provenance_path))) err(`${e.content_id}: missing provenance ${e.provenance_path}`);
}

const listed = new Set(registry.entries.map((e) => e.path));
for (const f of walk(dataDir)) {
  const rel = relative(dataDir, f).split("\\").join("/");
  if (rel === "registry.json" || rel.startsWith("provenance/")) continue;
  if (!rel.endsWith(".json")) err(`unexpected non-JSON file in data/: ${rel}`);
  else if (!listed.has(rel)) err(`file not in registry: ${rel}`);
}

const globalIds = new Map<string, string>();
const claim = (id: string, owner: string) => {
  const prev = globalIds.get(id);
  if (prev && prev !== owner) err(`id ${id} used by both ${prev} and ${owner}`);
  globalIds.set(id, owner);
};

const loaded = new Map<string, AnyContent>();
const noteReviewCounts: Record<string, number> = {};
for (const e of registry.entries) {
  if (!existsSync(join(dataDir, e.path))) continue;
  const res = SCHEMAS_BY_KIND[e.kind].safeParse(read(e.path));
  if (!res.success) {
    for (const issue of res.error.issues.slice(0, 5)) err(`${e.path}: ${issue.path.join(".")}: ${issue.message}`);
    continue;
  }
  const doc = res.data as AnyContent;
  if (doc.content_id !== e.content_id) err(`${e.path}: content_id ${doc.content_id} ≠ registry ${e.content_id}`);
  if (doc.kind !== e.kind) err(`${e.path}: kind ${doc.kind} ≠ registry ${e.kind}`);
  loaded.set(e.content_id, doc);
}

// sub-ids
const verseOwner = new Map<string, string>();
const unitIds = new Set<string>();
for (const [cid, doc] of loaded) {
  if (doc.kind === "samhita_chapter") {
    for (const v of doc.verses) {
      claim(v.verse_id, cid);
      verseOwner.set(v.verse_id, cid);
      if (v.legacy_id) verseOwner.set(v.legacy_id, cid);
      if (!v.verse_id.startsWith(cid + ".")) err(`${cid}: verse_id ${v.verse_id} must start with the chapter id`);
      // Scraped web-page text must never ship to readers (flagging it is not enough).
      for (const [field, text] of Object.entries({ sanskrit: v.sanskrit, anuvad_hi: v.anuvad_hi, vyakhya_hi: v.vyakhya_hi }))
        if (text && /TransLiteral|Nonprofit Public Service|Tags :|Dictionary|Prashna Search/.test(text)) err(`${v.verse_id}: scraped web text in ${field}`);
      if (v.quality_flags?.includes("scrape_artifact_suspected")) err(`${v.verse_id}: flagged scrape_artifact_suspected — clean the text before shipping`);
      if (v.vyakhya_hi && /[A-Za-z]/.test(v.vyakhya_hi) && (v.vyakhya_hi.match(/[A-Za-z]/g)?.length ?? 0) > (v.vyakhya_hi.match(/[\u0900-\u097f]/g)?.length ?? 0))
        err(`${v.verse_id}: vyakhya_hi is mostly Latin script — use vyakhya_en`);
      for (const issue of verseTierIssues(v)) err(`${v.verse_id}: ${issue}`);
      if (v.quality_flags?.length) warnings.push(`${v.verse_id}: ${v.quality_flags.join(", ")}`);
    }
    // The same Sanskrit twice in one chapter means a mis-split (e.g. Charaka Su 1.14/1.15 before Dec 2026).
    const seenText = new Map<string, string>();
    for (const v of doc.verses) {
      const key = v.sanskrit.split(/\s+/).join(" ");
      if (key.length < 16) continue;
      const prev = seenText.get(key);
      if (prev) err(`${v.verse_id}: duplicates the Sanskrit of ${prev}`);
      else seenText.set(key, v.verse_id);
    }
    // Anuvad must track its own verse (Charaka Su 1 from v68 and AH Su 3 from v19 drifted before 8 Dec 2026).
    // Heuristic: a translation shares some word stems with its Sanskrit (names, dravya, technical terms).
    // Five or more consecutive substantial verses with almost no shared stems means the layer has slipped.
    const stems = (t: string) => new Set((t.match(/[\u0900-\u097f]+/g) ?? []).filter((w) => w.length >= 3).map((w) => w.slice(0, 3)));
    let drift: string[] = [];
    const flushDrift = () => {
      if (drift.length >= 5) err(`${cid}: anuvad_hi of ${drift[0]}…${drift[drift.length - 1]} (${drift.length} verses in a row) shares almost no words with its Sanskrit — misaligned translation?`);
      drift = [];
    };
    for (const v of doc.verses) {
      if (!v.anuvad_hi || v.sanskrit.length < 40) { flushDrift(); continue; }
      const s = stems(v.sanskrit), a = stems(v.anuvad_hi);
      let shared = 0;
      for (const x of s) if (a.has(x)) shared++;
      if (shared / Math.max(1, s.size) < 0.08) drift.push(v.label);
      else flushDrift();
    }
    flushDrift();
    // One व्याख्या pasted onto many verses is a unit summary, not a verse explanation.
    const vyakhyaCount = new Map<string, number>();
    for (const v of doc.verses) if (v.vyakhya_hi) vyakhyaCount.set(v.vyakhya_hi, (vyakhyaCount.get(v.vyakhya_hi) ?? 0) + 1);
    for (const [text, n] of vyakhyaCount) if (n >= 4) err(`${cid}: the same vyakhya_hi is on ${n} verses ("${text.slice(0, 40)}…")`);
    // Template text must not pose as translation or commentary (see scripts/fixes/2026-12-remove-template-layers.py).
    const skeleton = (text: string, v: { anuvad_hi?: string; vyakhya_hi?: string }) => {
      let x = text;
      for (const a of [v.anuvad_hi, v.vyakhya_hi]) if (a && a !== x && x.includes(a)) x = x.split(a).join("<A>");
      return x.replace(/[0-9०-९]+[a-z]*(\.[0-9]+[a-z]*)?/g, "#").trim();
    };
    const tikaSkeletons = new Map<string, number>();
    for (const v of doc.verses) for (const tk of v.tika ?? []) { const k = skeleton(tk.text_hi, v); tikaSkeletons.set(k, (tikaSkeletons.get(k) ?? 0) + 1); }
    for (const v of doc.verses) {
      if (v.anuvad_hi && /^श्लोक \S+ का हिन्दी अध्ययन-अर्थ:/.test(v.anuvad_hi)) err(`${v.verse_id}: placeholder anuvad`);
      if (v.vyakhya_hi && /^इस श्लोक को .{1,80}? के (संदर्भ|क्रम) में पढ़ें/.test(v.vyakhya_hi)) err(`${v.verse_id}: placeholder vyakhya`);
      for (const tk of v.tika ?? []) {
        const k = skeleton(tk.text_hi, v);
        if ((tikaSkeletons.get(k) ?? 0) >= 4 || k === "<A>" || k.endsWith(": <A>")) err(`${v.verse_id}: template text in ${tk.commentary_id}`);
        if (tk.commentary_id === "tika" && !tk.author) err(`${v.verse_id}: unattributed "टीका" — name the commentary/author or label it as an editorial note`);
      }
    }
    const vs = new Set(doc.verses.map((v) => v.verse_id));
    for (const u of doc.units) {
      claim(u.unit_id, cid);
      unitIds.add(u.unit_id);
      for (const id of u.verse_ids) if (!vs.has(id)) err(`${u.unit_id}: unknown verse ${id}`);
    }
    for (const b of doc.tika_blocks ?? []) for (const id of b.verse_ids) if (!vs.has(id)) err(`${cid}/${b.block_id}: unknown verse ${id}`);
    const blockIds = new Set((doc.tika_blocks ?? []).map((b) => b.block_id));
    for (const v of doc.verses) for (const b of v.tika_block_ids ?? []) if (!blockIds.has(b)) err(`${v.verse_id}: unknown tika block ${b}`);
  }
  if (doc.kind === "curriculum_chapter") {
    for (const v of [...doc.verses, ...(doc.supplementary_verses ?? [])]) claim(v.verse_id, cid);
    if (doc.samhita_ref && !ids.has(doc.samhita_ref)) {
      /* only Ashtanga Hridaya 1–4 have full Samhita layers so far; the link is optional */
    }
  }
}

for (const [cid, doc] of loaded) {
  if (doc.kind === "assessment") {
    if (doc.chapter_ref && !ids.has(doc.chapter_ref)) err(`${cid}: chapter_ref ${doc.chapter_ref} not in registry`);
    const regA = registry.entries.find((x) => x.content_id === cid);
    if (regA?.question_count != null && regA.question_count !== doc.questions.length)
      err(`${cid}: registry question_count ${regA.question_count} ≠ ${doc.questions.length} questions`);
    // Answer-key balance: the correct option must not sit in one position for most questions.
    if (doc.questions.length >= 8 && !doc.paper) {
      const pos = new Map<number, number>();
      for (const q of doc.questions)
        for (const c of q.correct_option_ids) {
          const i = q.options.findIndex((o) => o.option_id === c);
          pos.set(i, (pos.get(i) ?? 0) + 1);
        }
      const top = Math.max(...pos.values());
      if (top > 0.5 * doc.questions.length) err(`${cid}: ${top}/${doc.questions.length} answers in one option position — run scripts/rebalance_answers.py`);
    }
    // Length giveaway (audit, Dec 2026): in written sets the correct option must not be the single
    // longest option in more than 40% of questions. Official previous-year papers keep their wording.
    if (doc.mode !== "pyq" && !doc.paper && doc.questions.length >= 5) {
      const longest = doc.questions.filter((q) => {
        const lens = q.options.map((o) => [...o.text_hi].length);
        const max = Math.max(...lens);
        const top = q.options.filter((_, i) => lens[i] === max);
        return top.length === 1 && q.correct_option_ids.includes(top[0]!.option_id);
      }).length;
      if (longest > 0.4 * doc.questions.length)
        err(`${cid}: correct answer is the longest option in ${longest}/${doc.questions.length} questions (max 40%) — lengthen or rephrase distractors without changing the key`);
    }
    // Previous-year papers must say where every question and answer came from.
    if (doc.mode === "pyq") {
      if (!doc.sources?.some((s) => s.url)) err(`${cid}: pyq set needs sources with a url (paper and answer key)`);
      if (!regA?.provenance_path) err(`${cid}: pyq set needs a provenance_path in the registry`);
    }
    // Full exam papers: every question keeps its place and id in the original paper.
    if (doc.paper) {
      if (doc.mode !== "pyq") err(`${cid}: paper metadata is only for pyq sets`);
      for (const q of doc.questions) if (!q.source_number) err(`${q.question_id}: paper question needs source_number`);
      const nums = doc.questions.map((q) => q.source_number ?? 0);
      if (new Set(nums).size !== nums.length) err(`${cid}: duplicate source_number`);
      if (nums.some((n) => n > doc.paper!.total_questions)) err(`${cid}: source_number beyond total_questions`);
    }
    for (const q of doc.questions) {
      claim(q.question_id, cid);
      const status = q.answer_status ?? "official";
      if (status === "official" && !q.correct_option_ids.length) err(`${q.question_id}: no correct option`);
      if (status !== "official" && doc.mode !== "pyq") err(`${q.question_id}: answer_status ${status} is only for previous-year papers`);
      if (doc.paper?.answer_key === "none" && status !== "not_published") err(`${q.question_id}: paper has no published key, so the answer must be not_published`);
      if (q.figure && !existsSync(join(root, "../../apps/web/public", q.figure.src))) err(`${q.question_id}: figure ${q.figure.src} missing in apps/web/public`);
      for (const c of q.correct_option_ids) if (!q.options.some((o) => o.option_id === c)) err(`${q.question_id}: correct option ${c} is not an option`);
      for (const r of q.refs ?? []) if (!verseOwner.has(r) && !unitIds.has(r) && !ids.has(r)) err(`${q.question_id}: unresolved ref ${r}`);
      // Every MCQ explains its keyed answer (Dec 2026: all 709 filled; new sets must ship with explanations).
      if (noExplanation(q)) err(`${q.question_id}: no explanation — every MCQ needs explanation_hi justifying the keyed answer`);
    }
    // Written practice migrated from the notes (Dec 2026). A set may now be written-only, so the
    // rule is "at least one question of either kind", and the answer fields are warnings while the
    // migrated batch is being filled rather than errors that would block it from landing.
    const writtenBlocks = doc.written ?? [];
    const writtenQuestions = writtenBlocks.flatMap((b) => b.questions);
    if (doc.questions.length + writtenQuestions.length === 0)
      err(`${cid}: set has no questions at all — needs at least one MCQ or written question`);
    for (const b of writtenBlocks)
      if (!b.heading.trim()) err(`${cid}: written block with an empty heading`);
    for (const q of writtenQuestions) {
      claim(q.question_id, cid);
      for (const r of q.refs ?? []) if (!verseOwner.has(r) && !unitIds.has(r) && !ids.has(r)) err(`${q.question_id}: unresolved ref ${r}`);
      if (!q.prompt_hi.trim()) err(`${q.question_id}: written question with an empty prompt`);
      // A prompt that carries its own answer is a broken question, not a thin one.
      if (/\?\s*[—–-]\s*\S/.test(q.prompt_hi))
        err(`${q.question_id}: prompt carries its own answer after a dash — split it out`);
      if (!q.answer_points?.trim()) warnings.push(`${q.question_id}: written question has no answer_points yet`);
      if (!q.explanation_hi?.trim()) warnings.push(`${q.question_id}: written question has no explanation_hi yet`);
    }
  }
  if (doc.kind === "flashcard_deck") {
    const reg = registry.entries.find((x) => x.content_id === cid);
    if (reg?.card_count != null && reg.card_count !== doc.cards.length) err(`${cid}: registry card_count ${reg.card_count} ≠ ${doc.cards.length} cards`);
    for (const c of doc.cards) {
      claim(c.card_id, cid);
      // A bare snake_case label ("short_answer") on the front means a mis-migrated prompt, not a card.
      if (/^[a-z_]+$/.test(c.front.trim())) err(`${c.card_id}: front is a type label (${c.front}), not a question`);
      if (c.source_ref && !ids.has(c.source_ref)) err(`${c.card_id}: unknown source_ref ${c.source_ref}`);
    }
  }
  if (doc.kind === "dravya_set")
    for (const d of doc.items) {
      claim(`${cid}.${d.dravya_id}`, cid);
      // Every card names the reference it was compiled from; unreviewed sets must not mark cards reviewed.
      const fromDg97 = d.provenance?.includes("author_dravyaguna97") ?? false;
      if (!/API|Bhavaprakasha|Pharmacopoeia/.test(d.source) && !(fromDg97 && /Dravyaguna 97/.test(d.source)))
        err(`${cid}.${d.dravya_id}: source must cite API / Bhavaprakasha Nighantu (or the author's Dravyaguna 97 project)`);
      if (fromDg97 && !d.provenance?.length) err(`${cid}.${d.dravya_id}: missing provenance`);
      // Photos: credited, openly licensed, and the files must exist in apps/web/public.
      for (const img of d.images ?? []) {
        for (const p of [img.src, img.thumb].filter(Boolean) as string[])
          if (!existsSync(join(WEB_PUBLIC, p))) err(`${cid}.${d.dravya_id}: missing image file ${p}`);
        if (!/^(CC0|Public domain|CC BY(-SA)? \d\.\d( US)?)$/.test(img.licence)) err(`${cid}.${d.dravya_id}: unclear image licence ${img.licence}`);
      }
      if (d.images?.length && !d.images[0]?.thumb) err(`${cid}.${d.dravya_id}: cover photo needs a thumbnail`);
      // NCISM list positions are unique.
      if (d.ncism_order != null) {
        const prev = ncismOrders.get(d.ncism_order);
        if (prev) err(`${cid}.${d.dravya_id}: NCISM order ${d.ncism_order} also used by ${prev}`);
        ncismOrders.set(d.ncism_order, d.dravya_id);
      }
      if (doc.review_status === "needs_expert_review" && d.review_status === "reviewed" && !d.reviewed_by) err(`${cid}.${d.dravya_id}: reviewed without reviewed_by`);
    }
  if (doc.kind === "curriculum") for (const id of linkedContentIds(doc as Curriculum)) if (!ids.has(id)) err(`${cid}: links unknown ${id}`);
  if (doc.kind === "daily_shloka_set") {
    for (const it of doc.items) {
      const ch = loaded.get(it.chapter_id);
      if (!ch || ch.kind !== "samhita_chapter") err(`daily: unknown chapter ${it.chapter_id}`);
      else if (!ch.verses.some((v) => v.verse_id === it.verse_id && v.anuvad_hi)) err(`daily: ${it.verse_id} missing or has no anuvad`);
    }
  }
  if (doc.kind === "study_note") {
    // Review badge (audit C1): the field must be written explicitly, so a re-run note builder that drops it
    // fails here instead of silently downgrading a checked note (re-run scripts/fixes/2026-12-note-review-status.py).
    const reg = registry.entries.find((x) => x.content_id === cid);
    const raw = reg ? (read(reg.path) as { review_status?: unknown }) : {};
    if (raw.review_status === undefined) err(`${cid}: missing review_status — run scripts/fixes/2026-12-note-review-status.py`);
    noteReviewCounts[doc.review_status] = (noteReviewCounts[doc.review_status] ?? 0) + 1;
    if (doc.review_status === "expert_reviewed") {
      if (!doc.reviewed_by) err(`${cid}: expert_reviewed needs reviewed_by`);
      if (/expert review pending|review pending/i.test(doc.body_md)) err(`${cid}: expert_reviewed but the note still says "expert review pending"`);
    }
    if (doc.review_status === "source_checked" && (/No shloka is quoted/i.test(doc.body_md) || !/SHLOKA|श्लोक/.test(doc.body_md)))
      err(`${cid}: source_checked but the note quotes no shloka`);
    for (const line of doc.body_md.split("\n"))
      if (line.trim().startsWith("![") && !IMAGE_LINE_RE.test(line))
        err(`${cid}: unsupported image line "${line.trim().slice(0, 80)}" — use ![caption](/notes/img/<name>.svg) on its own line`);
    for (const src of imageSources(doc.body_md))
      for (const f of [src, pngTwin(src)]) if (!existsSync(join(webPublic, f))) err(`${cid}: image ${f} not found in apps/web/public`);
  }
  if (doc.kind === "study_module" || doc.kind === "study_note") for (const id of Object.values(doc.related ?? {})) if (!ids.has(id)) err(`${cid}: related ${id} unknown`);
}

const expectedLoaders = renderLoaders(registry.entries);
const loadersPath = join(root, "src/generated/loaders.ts");
if (!existsSync(loadersPath) || readFileSync(loadersPath, "utf8") !== expectedLoaders)
  err("src/generated/loaders.ts is out of date — run `pnpm content:generate`");

// 9. text structures
{
  const structDir = join(root, "structure");
  const placed = new Map<string, string>();
  let total = 0;
  let written = 0;
  for (const f of readdirSync(structDir).filter((x) => x.endsWith(".json")).sort()) {
    const parsed = SamhitaStructure.safeParse(JSON.parse(readFileSync(join(structDir, f), "utf8")));
    if (!parsed.success) {
      err(`structure/${f}: ${parsed.error.issues.slice(0, 5).map((i) => `${i.path.join(".")}: ${i.message}`).join("; ")}`);
      continue;
    }
    const t = parsed.data;
    if (`${t.text_id}.json` !== f) err(`structure/${f}: text_id ${t.text_id} does not match the file name`);
    for (const m of structureIssues(t)) err(`structure: ${m}`);
    for (const d of t.divisions)
      for (const c of d.chapters) {
        total++;
        placed.set(c.id, `${t.text_id}/${d.id}`);
        const reg = registry.entries.find((e) => e.content_id === c.id);
        if (reg) {
          written++;
          if (reg.kind !== "samhita_chapter") err(`structure ${c.id}: registry kind is ${reg.kind}`);
          if (reg.text_id !== t.text_id) err(`structure ${c.id}: registry text_id ${reg.text_id} ≠ ${t.text_id}`);
          if (reg.chapter_no !== c.no) err(`structure ${c.id}: registry chapter_no ${reg.chapter_no} ≠ ${c.no}`);
        }
        for (const n of c.notes ?? []) {
          const ne = registry.entries.find((e) => e.content_id === n);
          if (!ne) err(`structure ${c.id}: note ${n} not in registry`);
          else if (!["study_note", "study_module", "curriculum_chapter"].includes(ne.kind)) err(`structure ${c.id}: ${n} is a ${ne.kind}, not a note`);
        }
      }
  }
  for (const e of registry.entries)
    if (e.kind === "samhita_chapter" && !placed.has(e.content_id)) err(`${e.content_id}: samhita chapter missing from structure/${e.text_id}.json`);
  const linksPath = join(root, "src/generated/chapter-links.json");
  if (!existsSync(linksPath) || readFileSync(linksPath, "utf8") !== renderChapterLinks())
    err("src/generated/chapter-links.json is out of date — run `pnpm content:generate`");
  console.log(`text structure: ${total} chapters, ${written} written`);
}

const counts = registry.entries.reduce<Record<string, number>>((a, e) => ((a[e.kind] = (a[e.kind] ?? 0) + 1), a), {});
console.log(`registry: ${registry.entries.length} entries`, counts);
console.log(`ids checked: ${globalIds.size}`);
console.log("study notes by review_status:", noteReviewCounts);
// A marker that is not an accepted callout kind renders as literal text on the page
// ("[!DIAGRAM] …" in a cream quote block), which is a content defect, not a style choice.
const CALLOUT_SET = new Set<string>(CALLOUT_KINDS as readonly string[]);
for (const e of registry.entries) {
  if (e.kind !== "study_note" && e.kind !== "study_module") continue;
  if (!existsSync(join(dataDir, e.path))) continue;
  const doc = read(e.path) as { body_md?: string; exam_md?: string };
  const text = (doc.body_md ?? "") + "\n" + (doc.exam_md ?? "");
  for (const m of text.matchAll(/\[!([A-Za-z]+)\]/g)) {
    const kind = (m[1] ?? "").toLowerCase();
    if (!CALLOUT_SET.has(kind)) err(`${e.content_id}: [!${m[1]}] is not a callout kind (accepted: ${[...CALLOUT_SET].join(", ")})`);
  }
  for (const q of noteExamMcqs(e.content_id, noteExam(noteExamSource(doc as { body_md?: string; exam_md?: string })))) {
    if (noExplanation(q)) err(`${q.question_id}: no explanation — a note's inline MCQ needs explanation_hi justifying the keyed answer`);
  }
}

// Internal QA markers ("draft", "faculty check", TODO …) are authoring state, not content.
// A reader sees them as if they were part of the teaching, so they fail the gate like any
// other content defect instead of waiting for someone to notice on a page.
const QA_MARKER_RE = /\b(draft|faculty[- ]check|todo|fixme|tbd|placeholder|lorem ipsum|xxx)\b/i;
const scanMarkers = (where: string, text: string) => {
  for (const m of text.matchAll(new RegExp(QA_MARKER_RE.source, "gi"))) {
    err(`${where}: internal QA marker "${m[0]}" in shipped text`);
  }
};
for (const e of registry.entries) {
  if (!existsSync(join(dataDir, e.path))) continue;
  const doc = read(e.path) as { body_md?: string; exam_md?: string; explanation_hi?: string; answer_points?: string[] };
  const text = [doc.body_md ?? "", doc.exam_md ?? "", doc.explanation_hi ?? "", ...(doc.answer_points ?? [])].join("\n");
  scanMarkers(e.content_id, text);
}
// Registry titles are page titles; an authoring marker there is as visible as one in a note body.
for (const e of registry.entries) {
  const t = e as unknown as { content_id: string; title_hi?: string; title?: string; summary_hi?: string };
  scanMarkers(`${t.content_id} (title)`, [t.title_hi ?? "", t.title ?? "", t.summary_hi ?? ""].join("\n"));
}
// Scope, deliberately: this scans rendered text only — note bodies, assessment fields, registry
// titles and SVG <text> labels. A marker sitting in a <style> block, an XML comment or a <title>/
// <desc> is not rendered on the page and does not fail the build here; those were cleaned by hand
// instead. Do not read a green gate as "no marker anywhere in the SVG".
// A label cut off mid-string ("(Theories of tissue" with no closing bracket) is a truncated
// string in the SVG source, which renders as a broken label inside a perfectly good box.
const svgDir = join(webPublic, "notes", "img");
if (existsSync(svgDir)) {
  for (const f of walk(svgDir).filter((x) => x.endsWith(".svg"))) {
    const svg = readFileSync(f, "utf8");
    const rel = f.slice(f.indexOf("notes/img"));
    for (const m of svg.matchAll(/<text[^>]*>([\s\S]*?)<\/text>/g)) {
      const label = (m[1] ?? "").replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").trim();
      if (!label) continue;
      scanMarkers(`${rel}: "${label.slice(0, 40)}"`, label);
      const opens = (label.match(/\(/g) ?? []).length;
      const closes = (label.match(/\)/g) ?? []).length;
      if (opens !== closes) err(`${rel}: truncated label "${label}" — unbalanced parentheses`);
    }
  }
}

for (const w of warnings) console.warn(`warning: ${w}`);
if (errors.length) {
  for (const e of errors.slice(0, 100)) console.error(`error: ${e}`);
  console.error(`\n${errors.length} content error(s)`);
  process.exit(1);
}
console.log("content OK");
