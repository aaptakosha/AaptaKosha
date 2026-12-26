/**
 * App organisation shared by the mobile app (and available to web): the Explore sections,
 * the BAMS year → subject → paper → chapter tree, and the Sthana structure of each Samhita.
 *
 * Only STRUCTURE lives here (names of sections, years, Sthanas). Academic content always comes
 * from @aaptakosha/content; a section or item with nothing behind it is reported as "soon" so the
 * app can show a clean "Coming soon" state instead of inventing anything.
 */
import type { Curriculum, CurriculumNode, RegistryEntry } from "./schema";
import { dayKey } from "./dates";
import { hashString, seededRandom, shuffle } from "./random";
import type { UserData } from "./userdata";

export type Bi = { en: string; hi: string };
export type SectionStatus = "live" | "soon";

/** Palette keys shared with the web design tokens (apps/web/app/globals.css). */
export type PaletteKey = "neem" | "haridra" | "sindoor" | "nila" | "ochre" | "plum" | "sona" | "masi";

export type ExploreSection = {
  id: string;
  /** app route the tile opens */
  route: string;
  title: Bi;
  blurb: Bi;
  /** Ionicons glyph name (mobile); purely decorative */
  icon: string;
  color: PaletteKey;
  status: SectionStatus;
};

/** The Explore grid on Home, in display order. */
export const EXPLORE_SECTIONS: readonly ExploreSection[] = [
  { id: "samhita", route: "/samhita", title: { en: "Samhitas", hi: "संहिता" }, blurb: { en: "Read the classics, Sthana by Sthana", hi: "स्थान-क्रम से मूल ग्रन्थ" }, icon: "library-outline", color: "neem", status: "live" },
  { id: "bams", route: "/bams", title: { en: "BAMS Course", hi: "बी.ए.एम.एस. पाठ्यक्रम" }, blurb: { en: "Year-wise subjects and chapters", hi: "वर्षवार विषय और अध्याय" }, icon: "school-outline", color: "nila", status: "live" },
  { id: "exams", route: "/exams", title: { en: "Exams", hi: "परीक्षा" }, blurb: { en: "PYQ, mock tests, P-NET (AIAPGET)", hi: "पिछले प्रश्न, मॉक टेस्ट, P-NET (AIAPGET)" }, icon: "document-text-outline", color: "sindoor", status: "live" },
  { id: "daily-shloka", route: "/daily-shloka", title: { en: "Daily Shloka", hi: "आज का श्लोक" }, blurb: { en: "One verse a day", hi: "प्रतिदिन एक श्लोक" }, icon: "sunny-outline", color: "haridra", status: "live" },
  { id: "revise", route: "/flashcards", title: { en: "Flashcards", hi: "फ़्लैशकार्ड" }, blurb: { en: "Revise with spaced repetition", hi: "अन्तराल-पुनरावृत्ति से दोहराएँ" }, icon: "albums-outline", color: "plum", status: "live" },
  { id: "dravya", route: "/dravya", title: { en: "Dravya cards", hi: "द्रव्य कार्ड" }, blurb: { en: "Rasa, guna, virya, vipaka", hi: "रस, गुण, वीर्य, विपाक" }, icon: "leaf-outline", color: "neem", status: "live" },
  { id: "tools", route: "/tools", title: { en: "Tools", hi: "उपकरण" }, blurb: { en: "Study and clinical tools", hi: "अध्ययन व चिकित्सा उपकरण" }, icon: "construct-outline", color: "ochre", status: "soon" },
  { id: "saved", route: "/saved", title: { en: "Bookmarks & Notes", hi: "बुकमार्क व नोट्स" }, blurb: { en: "Everything you saved", hi: "आपका सहेजा हुआ" }, icon: "bookmark-outline", color: "sona", status: "live" },
  { id: "community", route: "/community", title: { en: "Community", hi: "समुदाय" }, blurb: { en: "Discuss with fellow students", hi: "साथी विद्यार्थियों से चर्चा" }, icon: "people-outline", color: "nila", status: "soon" },
  { id: "news", route: "/news", title: { en: "News", hi: "समाचार" }, blurb: { en: "NCISM and AYUSH updates", hi: "NCISM व आयुष समाचार" }, icon: "newspaper-outline", color: "masi", status: "soon" },
];

export function exploreSection(id: string): ExploreSection | undefined {
  return EXPLORE_SECTIONS.find((s) => s.id === id);
}

// ------------------------------------------------------------------ BAMS

export type BamsYear = { year: 1 | 2 | 3; slug: string; title: Bi; short: Bi };

/**
 * NCISM professional years. Under the NCISM BAMS curriculum there is no separate Final Professional:
 * the Third Professional is the final year (followed by internship).
 */
export const BAMS_YEARS: readonly BamsYear[] = [
  { year: 1, slug: "first", title: { en: "First Professional BAMS", hi: "प्रथम व्यावसायिक बी.ए.एम.एस." }, short: { en: "1st Year", hi: "प्रथम वर्ष" } },
  { year: 2, slug: "second", title: { en: "Second Professional BAMS", hi: "द्वितीय व्यावसायिक बी.ए.एम.एस." }, short: { en: "2nd Year", hi: "द्वितीय वर्ष" } },
  { year: 3, slug: "third", title: { en: "Third (Final) Professional BAMS", hi: "तृतीय (अन्तिम) व्यावसायिक बी.ए.एम.एस." }, short: { en: "3rd Year", hi: "तृतीय वर्ष" } },
];

export type Paper = { node: CurriculumNode; index: number; label: Bi; chapters: CurriculumNode[] };

const ROMAN = ["I", "II", "III", "IV", "V"];
const HI_ORD = ["प्रथम", "द्वितीय", "तृतीय", "चतुर्थ", "पञ्चम"];

/** Papers of a subject (top-level "paper" nodes). A subject with no paper level is one implicit paper. */
export function subjectPapers(subject: Curriculum["subjects"][number]): Paper[] {
  const papers = subject.nodes.filter((n) => n.node_type === "paper");
  if (!papers.length)
    return [{ node: { node_id: `${subject.subject_id}-p1`, node_type: "paper", code: "I", name: "Paper I", status: "implicit", children: subject.nodes }, index: 0, label: { en: "Paper 1", hi: "प्रथम प्रश्नपत्र" }, chapters: subject.nodes }];
  return papers.map((node, i) => ({
    node,
    index: i,
    label: { en: `Paper ${i + 1}`, hi: `${HI_ORD[i] ?? i + 1} प्रश्नपत्र` },
    chapters: node.children ?? [],
  }));
}

export function paperCode(i: number): string {
  return ROMAN[i] ?? String(i + 1);
}

export type ChipKind = "notes" | "quiz" | "saq_laq" | "dravya" | "video";
export const CHIP_ORDER: readonly ChipKind[] = ["notes", "quiz", "saq_laq", "dravya", "video"];
export const CHIP_LABELS: Record<ChipKind, Bi> = {
  notes: { en: "Notes", hi: "नोट्स" },
  quiz: { en: "Quiz", hi: "क्विज़" },
  saq_laq: { en: "SAQ/LAQ", hi: "लघु/दीर्घ प्रश्न" },
  dravya: { en: "Dravya", hi: "द्रव्य" },
  video: { en: "Video", hi: "वीडियो" },
};

export type ChapterResources = {
  /** primary study notes, modules and NCISM chapter guides (legacy content_ids count as primary) */
  notes: string[];
  /** study notes explicitly linked as supporting/related reading for this node (content_refs role "supporting") */
  supportingNotes: string[];
  /** Samhita chapters (readable in the reader) */
  samhita: string[];
  /** chapter tests */
  quizzes: string[];
  /** dravya sets (the NCISM single-drug list and similar) */
  dravya: string[];
  /** notes whose markdown holds SAQ/LAQ/viva practice (exam section) */
  written: string[];
  /** notes whose markdown holds MCQs (playable when parsed, else shown as text) */
  noteMcqs: string[];
  /** availability of each chip; video has no content source yet */
  chips: Record<ChipKind, boolean>;
};

/** Per-note exam material counts (packages/content src/generated/note-exams.json). */
export type NoteExamIndex = Record<string, { written: number; mcq: number; mcqBlocks: number }>;

/** Content linked from a syllabus node and all of its children, grouped by what the chip opens. */
export function chapterResources(node: CurriculumNode, entry: (id: string) => RegistryEntry | undefined, exams: NoteExamIndex = {}): ChapterResources {
  const seenPrimary = new Set<string>();
  const seenSupporting = new Set<string>();
  const notes: string[] = [];
  const supportingNotes: string[] = [];
  const samhita: string[] = [];
  const quizzes: string[] = [];
  const dravya: string[] = [];
  const add = (id: string, role: "primary" | "supporting") => {
    const e = entry(id);
    if (!e) return;
    const noteLike = e.kind === "study_note" || e.kind === "study_module" || e.kind === "curriculum_chapter";
    if (noteLike && role === "supporting") {
      if (seenPrimary.has(id) || seenSupporting.has(id)) return;
      seenSupporting.add(id);
      supportingNotes.push(id);
      return;
    }
    if (seenPrimary.has(id)) return;
    // A primary link wins over an earlier supporting link to the same note.
    if (seenSupporting.delete(id)) {
      const i = supportingNotes.indexOf(id);
      if (i >= 0) supportingNotes.splice(i, 1);
    }
    seenPrimary.add(id);
    if (noteLike) notes.push(id);
    else if (e.kind === "samhita_chapter") samhita.push(id);
    else if (e.kind === "assessment") quizzes.push(id);
    else if (e.kind === "dravya_set") dravya.push(id);
  };
  const walk = (n: CurriculumNode) => {
    // content_refs is authoritative when present; legacy content_ids are primary links.
    const refs = n.content_refs ?? (n.content_ids ?? []).map((id) => ({ id, role: "primary" as const }));
    for (const r of refs) add(r.id, r.role);
    for (const c of n.children ?? []) walk(c);
  };
  walk(node);
  const written = notes.filter((id) => (exams[id]?.written ?? 0) > 0);
  const noteMcqs = notes.filter((id) => (exams[id]?.mcq ?? 0) + (exams[id]?.mcqBlocks ?? 0) > 0);
  return {
    notes,
    supportingNotes,
    samhita,
    quizzes,
    dravya,
    written,
    noteMcqs,
    chips: { notes: notes.length + supportingNotes.length + samhita.length > 0, quiz: quizzes.length + noteMcqs.length > 0, saq_laq: written.length > 0, dravya: dravya.length > 0, video: false },
  };
}


// ---------------------------------------------------------- Unit overview

/** A condensed unit overview extracted from a study note's own text (Read tab). */
export type UnitOverview = {
  /** "At a glance" / "In one look" lines, condensed. */
  summary: string[];
  /** Learning objectives, when the note lists them. */
  objectives: string[];
  /** Key Sanskrit terms with their gloss, when the note lists them. */
  terms: string[];
};

const cleanOverviewLine = (line: string): string =>
  line
    .replace(/!\[[^\]]*\]\([^)]*\)/g, "") // images
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1") // links keep their text
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/==(.+?)==/g, "$1")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/^\s*(?:[-*+]|\d+[.)])\s+/, "")
    .replace(/\s+/g, " ")
    .trim();

type OverviewSection = { heading: string; lines: string[] };

function overviewSections(bodyMd: string): OverviewSection[] {
  const sections: OverviewSection[] = [{ heading: "", lines: [] }];
  for (const line of bodyMd.split("\n")) {
    // Level-2 heading by line scan (not a regex): starts with "## " or "##\t".
    // A plain prefix check cannot backtrack on runs of spaces after "##".
    const isH2 = line.startsWith("## ") || line.startsWith("##\t");
    if (isH2) sections.push({ heading: line.slice(3).trim(), lines: [] });
    else (sections[sections.length - 1] as OverviewSection).lines.push(line.endsWith("\r") ? line.slice(0, -1) : line);
  }
  return sections;
}

/** Lines of a [!KEY] box (or 🔑 KEY emoji box) inside a section, cleaned. */
function keyBoxLines(lines: string[]): string[] {
  const out: string[] = [];
  let inKey = false;
  for (const line of lines) {
    if (/^>\s*\[!KEY\](\s|$)/i.test(line) || /^>\s*🔑\s*\*\*KEY\*\*/.test(line)) { inKey = true; continue; }
    if (inKey) {
      if (!line.startsWith(">")) break;
      const text = cleanOverviewLine(line.replace(/^>\s?/, ""));
      if (text) out.push(text);
      if (out.length >= 6) break;
    }
  }
  return out;
}

/** Plain prose paragraphs of a section (quote/callout/table/image lines excluded). */
function proseLines(lines: string[], max: number, maxChars: number): string[] {
  const out: string[] = [];
  let chars = 0;
  for (const raw of lines) {
    const line = raw.trim();
    if (!line || line.startsWith(">") || line.startsWith("#") || line.startsWith("|") || line.startsWith("!") || line.startsWith("```") || line === "---") continue;
    if (/^\*\*(NCISM subject|Professional year|Paper|NCISM topic|Syllabus unit|Teaching allocation|Term|PYQ|Exam pattern)\b/.test(line)) continue;
    const text = cleanOverviewLine(line);
    if (!text) continue;
    out.push(text);
    chars += text.length;
    if (out.length >= max || chars >= maxChars) break;
  }
  return out;
}

function bulletLines(lines: string[], max: number): string[] {
  const out: string[] = [];
  for (const raw of lines) {
    if (!/^\s*(?:[-*+]|\d+[.)])\s+/.test(raw)) continue;
    const text = cleanOverviewLine(raw);
    if (text) out.push(text);
    if (out.length >= max) break;
  }
  return out;
}

function termLines(lines: string[], max: number): string[] {
  const out: string[] = [];
  for (const raw of lines) {
    const line = raw.trim();
    if (!line.startsWith("|")) continue;
    const cells = line.split("|").slice(1, -1).map((c) => cleanOverviewLine(c));
    if (cells.length < 2 || cells.every((c) => !c || /^-+$/.test(c))) continue;
    const head = cells[0] ?? "";
    if (/^term$/i.test(head) || /^sanskrit/i.test(head)) continue; // table header row
    const rest = cells.slice(1).filter(Boolean).join(" — ");
    out.push(rest ? `${head} — ${rest}` : head);
    if (out.length >= max) break;
  }
  return out.length ? out : bulletLines(lines, max);
}

/**
 * Condense a study note into a unit overview for the chapter Read tab: the note's own
 * "At a glance"/KEY lines, its learning objectives and its key terms, each capped.
 * Derived only from the note text — nothing is invented; a note without those sections
 * yields whatever prose it does have, and a note with none yields undefined.
 */
export function unitOverview(bodyMd: string | undefined): UnitOverview | undefined {
  if (!bodyMd) return undefined;
  const sections = overviewSections(bodyMd);
  const find = (re: RegExp) => sections.find((s) => re.test(s.heading));

  const glance = find(/at a glance|in one look/i);
  let summary = glance ? keyBoxLines(glance.lines) : [];
  if (!summary.length && glance) summary = proseLines(glance.lines, 6, 900);
  if (!summary.length) {
    // No glance section: fall back to the note's opening prose (before its first heading).
    summary = proseLines(sections[0]?.lines ?? [], 4, 700);
  }
  if (!summary.length) {
    const first = sections.find((s) => s.heading && !/learning objectives/i.test(s.heading));
    if (first) summary = proseLines(first.lines, 4, 700);
  }

  const objSection = find(/learning objectives/i);
  const objectives = objSection ? bulletLines(objSection.lines, 8) : [];
  if (!objectives.length && objSection) objectives.push(...proseLines(objSection.lines, 3, 400));

  const termSection = find(/key sanskrit terms|sanskrit terms/i);
  const terms = termSection ? termLines(termSection.lines, 10) : [];

  if (!summary.length && !objectives.length && !terms.length) return undefined;
  return { summary, objectives, terms };
}

/** Find a node anywhere in a subject by id. */
export function findNode(nodes: readonly CurriculumNode[], nodeId: string): CurriculumNode | undefined {
  for (const n of nodes) {
    if (n.node_id === nodeId) return n;
    const hit = findNode(n.children ?? [], nodeId);
    if (hit) return hit;
  }
  return undefined;
}

// --------------------------------------------------------------- Samhitas

export type SthanaDef = { section_id: string; title: Bi };

/**
 * Classical divisions (Sthana / Khanda) of each Samhita, in canonical order. Names only: the chapters
 * come from the content registry, and a division with no chapters yet is shown as "Coming soon".
 */
export const SAMHITA_STHANAS: Record<string, readonly SthanaDef[]> = {
  charaka: [
    { section_id: "sutrasthana", title: { en: "Sutrasthana", hi: "सूत्रस्थान" } },
    { section_id: "nidanasthana", title: { en: "Nidanasthana", hi: "निदानस्थान" } },
    { section_id: "vimanasthana", title: { en: "Vimanasthana", hi: "विमानस्थान" } },
    { section_id: "sharirasthana", title: { en: "Sharirasthana", hi: "शारीरस्थान" } },
    { section_id: "indriyasthana", title: { en: "Indriyasthana", hi: "इन्द्रियस्थान" } },
    { section_id: "chikitsasthana", title: { en: "Chikitsasthana", hi: "चिकित्सास्थान" } },
    { section_id: "kalpasthana", title: { en: "Kalpasthana", hi: "कल्पस्थान" } },
    { section_id: "siddhisthana", title: { en: "Siddhisthana", hi: "सिद्धिस्थान" } },
  ],
  sushruta: [
    { section_id: "sutrasthana", title: { en: "Sutrasthana", hi: "सूत्रस्थान" } },
    { section_id: "nidanasthana", title: { en: "Nidanasthana", hi: "निदानस्थान" } },
    { section_id: "sharirasthana", title: { en: "Sharirasthana", hi: "शारीरस्थान" } },
    { section_id: "chikitsasthana", title: { en: "Chikitsasthana", hi: "चिकित्सास्थान" } },
    { section_id: "kalpasthana", title: { en: "Kalpasthana", hi: "कल्पस्थान" } },
    { section_id: "uttaratantra", title: { en: "Uttaratantra", hi: "उत्तरतन्त्र" } },
  ],
  "ashtanga-hridaya": [
    { section_id: "sutrasthana", title: { en: "Sutrasthana", hi: "सूत्रस्थान" } },
    { section_id: "sharirasthana", title: { en: "Sharirasthana", hi: "शारीरस्थान" } },
    { section_id: "nidanasthana", title: { en: "Nidanasthana", hi: "निदानस्थान" } },
    { section_id: "chikitsasthana", title: { en: "Chikitsasthana", hi: "चिकित्सास्थान" } },
    { section_id: "kalpasiddhisthana", title: { en: "Kalpa-Siddhisthana", hi: "कल्पसिद्धिस्थान" } },
    { section_id: "uttarasthana", title: { en: "Uttarasthana", hi: "उत्तरस्थान" } },
  ],
  "madhava-nidana": [{ section_id: "nidanasthana", title: { en: "Nidana", hi: "निदान" } }],
  sarangadhara: [
    { section_id: "purva", title: { en: "Purva Khanda", hi: "पूर्वखण्ड" } },
    { section_id: "madhyama", title: { en: "Madhyama Khanda", hi: "मध्यखण्ड" } },
    { section_id: "uttara", title: { en: "Uttara Khanda", hi: "उत्तरखण्ड" } },
  ],
  bhavaprakasha: [{ section_id: "nighantu", title: { en: "Bhavaprakasha Nighantu", hi: "भावप्रकाश निघण्टु" } }],
};

export type Sthana = { section_id: string; title: Bi; chapters: RegistryEntry[]; status: SectionStatus };

/** Sthanas of one Samhita: canonical divisions first, then any extra section the content has. */
export function samhitaSthanas(textId: string, chapters: readonly RegistryEntry[]): Sthana[] {
  const own = chapters
    .filter((c) => c.kind === "samhita_chapter" && c.text_id === textId)
    .sort((a, b) => (a.chapter_no ?? 0) - (b.chapter_no ?? 0) || a.order - b.order);
  const defs = SAMHITA_STHANAS[textId] ?? [];
  const out: Sthana[] = defs.map((d) => {
    const list = own.filter((c) => c.section_id === d.section_id);
    return { section_id: d.section_id, title: d.title, chapters: list, status: list.length ? "live" : "soon" };
  });
  const known = new Set(defs.map((d) => d.section_id));
  for (const c of own) {
    const sid = c.section_id ?? "other";
    if (known.has(sid)) continue;
    known.add(sid);
    const list = own.filter((x) => (x.section_id ?? "other") === sid);
    out.push({ section_id: sid, title: { en: sid, hi: sid }, chapters: list, status: "live" });
  }
  return out;
}

/**
 * Previous / next chapter within the same text, in reading order: Sthanas in canonical order,
 * chapters by number inside each (so Sharangadhara Purva 7 → Madhyama 1).
 */
export function adjacentChapters(chapterId: string, chapters: readonly RegistryEntry[]): { prev?: RegistryEntry; next?: RegistryEntry } {
  const me = chapters.find((c) => c.content_id === chapterId);
  if (!me?.text_id) return {};
  const list = samhitaSthanas(me.text_id, chapters).flatMap((s) => s.chapters);
  const i = list.findIndex((c) => c.content_id === chapterId);
  if (i < 0) return {};
  return { prev: i > 0 ? list[i - 1] : undefined, next: i < list.length - 1 ? list[i + 1] : undefined };
}

/** Sthana title for a chapter's section, from the canonical list (falls back to undefined). */
export function sthanaTitle(textId: string | undefined, sectionId: string | undefined): Bi | undefined {
  if (!textId || !sectionId) return undefined;
  return SAMHITA_STHANAS[textId]?.find((d) => d.section_id === sectionId)?.title;
}

/** Previous / next chapter within the same Sthana (for reader navigation). */
export function siblingChapters(chapterId: string, chapters: readonly RegistryEntry[]): { prev?: RegistryEntry; next?: RegistryEntry } {
  const me = chapters.find((c) => c.content_id === chapterId);
  if (!me) return {};
  const list = chapters
    .filter((c) => c.kind === "samhita_chapter" && c.text_id === me.text_id && c.section_id === me.section_id)
    .sort((a, b) => (a.chapter_no ?? 0) - (b.chapter_no ?? 0));
  const i = list.findIndex((c) => c.content_id === chapterId);
  return { prev: i > 0 ? list[i - 1] : undefined, next: i >= 0 && i < list.length - 1 ? list[i + 1] : undefined };
}

// ------------------------------------------------------------ Home helpers

/** Study activities (a chapter read, a quiz finished, cards reviewed) that make up a day's goal. */
export const DAILY_GOAL_ACTIVITIES = 3;

export function todayActivities(data: UserData, day: string = dayKey()): number {
  return data.study_days[day]?.activities ?? 0;
}

export type GreetingKey = "greeting_morning" | "greeting_afternoon" | "greeting_evening";
export function greetingKey(hour: number): GreetingKey {
  if (hour < 12) return "greeting_morning";
  if (hour < 17) return "greeting_afternoon";
  return "greeting_evening";
}

/** The same set of questions for everyone on a given day, in a stable order. */
export function pickDailyQuestions<Q>(pool: readonly Q[], day: string = dayKey(), count = 10): Q[] {
  if (pool.length <= count) return shuffle(pool, seededRandom(`daily-quiz:${day}`));
  return shuffle(pool, seededRandom(hashString(`daily-quiz:${day}`))).slice(0, count);
}
