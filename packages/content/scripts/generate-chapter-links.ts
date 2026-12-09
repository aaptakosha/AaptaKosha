/**
 * Writes src/generated/chapter-links.json: for every chapter in packages/content/structure, the study material
 * tied to it — verse count and verses awaiting review (written chapters), MCQs and their sets, flashcards and
 * their decks. A question belongs to a chapter when its set's chapter_ref is the chapter (or the set id names a
 * chapter range, e.g. madhava.nidana.03-05.revision), or when one of its refs is the chapter, a verse/unit of
 * it, or a study note written for it. Run via `pnpm content:generate`; validation checks it is up to date.
 */
import { readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
type Entry = { content_id: string; kind: string; path: string; chapter_ref?: string };
type Links = { verses?: number; review_pending?: number; mcq?: number; sets?: string[]; cards?: number; decks?: string[] };

const PENDING = /^(needs_print_collation|ai_drafted)/;

export function buildChapterLinks(): Record<string, Links> {
  const read = (rel: string) => JSON.parse(readFileSync(join(root, rel), "utf8"));
  const entries = (read("data/registry.json") as { entries: Entry[] }).entries;
  const structures = readdirSync(join(root, "structure"))
    .filter((f) => f.endsWith(".json"))
    .sort()
    .map((f) => read(`structure/${f}`) as { divisions: { chapters: { id: string; notes?: string[] }[] }[] });
  const chapters = structures.flatMap((s) => s.divisions.flatMap((d) => d.chapters));
  const chapterIds = new Set(chapters.map((c) => c.id));
  const noteOwner = new Map<string, string[]>();
  for (const c of chapters) for (const n of c.notes ?? []) noteOwner.set(n, [...(noteOwner.get(n) ?? []), c.id]);
  // longest chapter id that is a prefix of a ref ("charaka.sutra.01.unit-09" → charaka.sutra.01)
  const chapterOf = (ref: string): string[] => {
    if (noteOwner.has(ref)) return noteOwner.get(ref)!;
    const base = ref.split("#")[0]!;
    const parts = base.split(".");
    for (let i = parts.length; i > 0; i--) {
      const id = parts.slice(0, i).join(".");
      if (chapterIds.has(id)) return [id];
    }
    return [];
  };
  const out: Record<string, Links> = {};
  const at = (id: string) => (out[id] ??= {});
  const add = (list: string[] | undefined, v: string) => (list?.includes(v) ? list : [...(list ?? []), v]);

  for (const e of entries) {
    if (e.kind === "samhita_chapter" && chapterIds.has(e.content_id)) {
      const ch = read(`data/${e.path}`) as { verses: { verification_status?: string; quality_flags?: string[] }[] };
      const l = at(e.content_id);
      l.verses = ch.verses.length;
      const pending = ch.verses.filter((v) => PENDING.test(v.verification_status ?? "") || v.quality_flags?.some((f) => f.startsWith("reading_doubtful"))).length;
      if (pending) l.review_pending = pending;
    }
    if (e.kind === "assessment") {
      const a = read(`data/${e.path}`) as { chapter_ref?: string; questions: { question_id: string; refs?: string[] }[] };
      const whole = new Set<string>();
      if (a.chapter_ref && chapterIds.has(a.chapter_ref)) whole.add(a.chapter_ref);
      const range = /^(.+)\.(\d{2})-(\d{2})\./.exec(e.content_id);
      if (range) for (let n = Number(range[2]); n <= Number(range[3]); n++) {
        const id = `${range[1]}.${String(n).padStart(2, "0")}`;
        if (chapterIds.has(id)) whole.add(id);
      }
      const counted = new Map<string, Set<string>>();
      for (const q of a.questions) {
        const own = new Set((q.refs ?? []).flatMap(chapterOf));
        // a range set's question with its own chapter refs counts for those chapters; otherwise for the whole set's chapters
        const targets = own.size ? own : whole;
        if (whole.size && !range) for (const w of whole) targets.add(w);
        for (const id of targets) {
          if (!counted.has(id)) counted.set(id, new Set());
          counted.get(id)!.add(q.question_id);
        }
      }
      for (const [id, qs] of counted) {
        const l = at(id);
        l.mcq = (l.mcq ?? 0) + qs.size;
        l.sets = add(l.sets, e.content_id);
      }
    }
    if (e.kind === "flashcard_deck") {
      const d = read(`data/${e.path}`) as { chapter_ref?: string; cards: { card_id: string; source_ref?: string }[] };
      const counted = new Map<string, number>();
      for (const c of d.cards) {
        const ids = new Set(c.source_ref ? chapterOf(c.source_ref) : []);
        if (d.chapter_ref && chapterIds.has(d.chapter_ref)) ids.add(d.chapter_ref);
        for (const id of ids) counted.set(id, (counted.get(id) ?? 0) + 1);
      }
      for (const [id, n] of counted) {
        const l = at(id);
        l.cards = (l.cards ?? 0) + n;
        l.decks = add(l.decks, e.content_id);
      }
    }
  }
  return Object.fromEntries(Object.keys(out).sort().map((k) => [k, out[k]!]));
}

export function renderChapterLinks(): string {
  return JSON.stringify(buildChapterLinks(), null, 1) + "\n";
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const text = renderChapterLinks();
  writeFileSync(join(root, "src/generated/chapter-links.json"), text);
  console.log(`wrote chapter links for ${Object.keys(JSON.parse(text)).length} chapters to src/generated/chapter-links.json`);
}
