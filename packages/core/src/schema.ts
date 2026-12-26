/**
 * Content schema v1 — the single source of truth for every JSON file in
 * packages/content/data. The validator (packages/content/scripts/validate.ts)
 * parses each file with these schemas, so the apps can rely on the types.
 */
import { z } from "zod";

export const SCHEMA_VERSION = 1 as const;

/** content_id: lowercase, dot/dash separated, e.g. "charaka.sutra.01". */
export const ContentId = z
  .string()
  .regex(/^[a-z0-9]+(?:[.-][a-z0-9]+)*$/, "content_id must be lowercase letters/digits separated by '.' or '-'");

export const ContentKind = z.enum([
  "samhita_chapter",
  "curriculum_chapter",
  "curriculum",
  "assessment",
  "flashcard_deck",
  "study_note",
  "study_module",
  "dravya_set",
  "daily_shloka_set",
]);
export type ContentKind = z.infer<typeof ContentKind>;

const Str = z.string().min(1);
const Unknown = z.record(z.string(), z.unknown());

export const SourceRef = z.strictObject({
  name: Str,
  url: z.url().optional(),
  role: Str.optional(),
});

// ------------------------------------------------------------------ samhita

export const Tika = z.strictObject({
  commentary_id: Str,
  label_hi: Str,
  /** who wrote it, e.g. "Chakrapāṇidatta" or "AaptaKosha editorial" — shown with the layer */
  author: Str.optional(),
  /** edition / source the text is taken from */
  edition: Str.optional(),
  text_hi: Str,
});

export const VerseKind = z.enum(["verse", "half_verse", "prose", "colophon", "editorial", "supplementary", "sutra"]);

/** One shloka / passage. Reading order inside a chapter is the array order. */
export const Verse = z.strictObject({
  verse_id: ContentId,
  legacy_id: Str.optional(),
  label: z.string(),
  kind: VerseKind,
  section_hi: Str.optional(),
  /** Original Sanskrit — preserved exactly from the source witness. */
  sanskrit: Str,
  /** हिन्दी अनुवाद */
  anuvad_hi: Str.optional(),
  /** व्याख्या */
  vyakhya_hi: Str.optional(),
  /** explanation written in English (shown with lang="en") */
  vyakhya_en: Str.optional(),
  /** टीका layers, in source order */
  tika: z.array(Tika).optional(),
  tika_block_ids: z.array(Str).optional(),
  recitation: z.literal("ncism_explicit").optional(),
  source_locator: Str.optional(),
  verification_status: Str.optional(),
  quality_flags: z.array(Str).optional(),
  /** Content rules section 5: important (PYQ / NCISM-weighted) or unimportant shloka. */
  tier: z.enum(["important", "unimportant"]).optional(),
  /** पदच्छेद — sandhi-split words (Devanagari only). */
  padaccheda_sa: Str.optional(),
  /** अन्वय — prose order (Devanagari only). */
  anvaya_sa: Str.optional(),
  /** शब्दार्थ — word-by-word meaning. */
  shabdartha: z.array(z.strictObject({ pada: Str, artha_hi: Str })).optional(),
  /** भावार्थ — one-line Hindi gist, shown before the full अनुवाद. */
  bhavartha_hi: Str.optional(),
});
export type Verse = z.infer<typeof Verse>;

const LATIN = /[A-Za-z]/;

/**
 * Content-rule checks for one verse (rules section 5, section 9): an important shloka needs
 * पदच्छेद, शब्दार्थ and अनुवाद or भावार्थ; an unimportant one needs अनुवाद;
 * the Sanskrit layers must not carry transliteration. अन्वय is required only
 * where the source edition of a text provides it — the Sharangadhara study
 * notes carry no anvaya by design, so it is not demanded of every text.
 * A Latin-script reading deliberately retained in the verse itself (e.g. an
 * edition-check form repeated in the Hindi layers) is not transliteration.
 */
export function verseTierIssues(v: Verse): string[] {
  const out: string[] = [];
  if (v.tier === "important") {
    if (!v.padaccheda_sa) out.push("important shloka missing padaccheda_sa");
    if (!v.shabdartha?.length) out.push("important shloka missing shabdartha");
    if (!v.anuvad_hi && !v.bhavartha_hi) out.push("important shloka missing anuvad_hi or bhavartha_hi");
  } else if (v.tier === "unimportant" && !v.anuvad_hi) out.push("unimportant shloka missing anuvad_hi");
  if (!v.tier && (v.padaccheda_sa || v.anvaya_sa || v.shabdartha || v.bhavartha_hi)) out.push("padaccheda/anvaya/shabdartha/bhavartha need a tier");
  const latinStem = (t: string) =>
    t
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/m$/, "");
  const retained = new Set(
    [v.sanskrit, v.anuvad_hi, v.bhavartha_hi, ...(v.tika ?? []).map((t) => t.text_hi)]
      .flatMap((s) => s?.match(/[A-Za-z]+/g) ?? [])
      .flatMap((t) => [t.toLowerCase(), latinStem(t)]),
  );
  const foreignLatin = (s?: string) =>
    (s?.match(/[A-Za-z]+/g) ?? []).filter((t) => !retained.has(t.toLowerCase()) && !retained.has(latinStem(t)));
  if (foreignLatin(v.padaccheda_sa).length) out.push("transliteration in padaccheda_sa");
  if (v.anvaya_sa && LATIN.test(v.anvaya_sa)) out.push("transliteration in anvaya_sa");
  for (const w of v.shabdartha ?? []) if (foreignLatin(w.pada).length) out.push(`transliteration in shabdartha pada "${w.pada}"`);
  return out;
}

export const Unit = z.strictObject({
  unit_id: ContentId,
  legacy_id: Str.optional(),
  title_hi: Str,
  summary_hi: Str.optional(),
  range: Str.optional(),
  verse_ids: z.array(ContentId),
});
export type Unit = z.infer<typeof Unit>;

export const TikaBlock = z.strictObject({
  block_id: Str,
  range: Str.optional(),
  title_hi: Str.optional(),
  entries: z.array(Tika),
  verse_ids: z.array(ContentId),
  source_locator: Str.optional(),
});
export type TikaBlock = z.infer<typeof TikaBlock>;

export const StudyAid = z.strictObject({
  aid_id: Str,
  type: Str,
  title_hi: Str,
  columns: z.array(z.string()).optional(),
  rows: z.array(z.array(z.string())).optional(),
  steps: z.array(z.unknown()).optional(),
  items: z.array(z.unknown()).optional(),
  note_hi: Str.optional(),
  verse_ids: z.array(ContentId).optional(),
  extra: Unknown.optional(),
});

export const RangeNote = z.strictObject({
  range: Str,
  kind: z.enum(["anuvad", "summary"]),
  text_hi: Str,
});

export const SamhitaChapter = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("samhita_chapter"),
  text_id: z.enum(["charaka", "sushruta", "ashtanga-hridaya", "madhava-nidana", "sarangadhara", "bhavaprakasha", "tarka-sangraha", "rasaratna-samucchaya", "ashtangasangraha"]),
  text_title_hi: Str,
  section_id: Str,
  section_title_hi: Str,
  chapter_no: z.number().int().positive(),
  title_hi: Str,
  title_sa: Str.optional(),
  title_en: Str.optional(),
  /** full = Hindi anuvad on ≥90% of verses; partial = Sanskrit with partial layers; outline = no verse text yet */
  completeness: z.enum(["full", "partial", "outline"]),
  /** Classical formulations: academic study only, never self-treatment advice. */
  academic_only: z.literal(true).optional(),
  curriculum_refs: z.array(Str).optional(),
  sources: z.array(SourceRef),
  editorial_notes: z.array(Str).optional(),
  units: z.array(Unit),
  verses: z.array(Verse),
  tika_blocks: z.array(TikaBlock).optional(),
  study_aids: z.array(StudyAid).optional(),
  range_notes: z.array(RangeNote).optional(),
  colophon: Str.optional(),
  study_prompts: z
    .array(z.strictObject({ type: Str.optional(), topic: Str.optional(), prompt_hi: Str }))
    .optional(),
});
export type SamhitaChapter = z.infer<typeof SamhitaChapter>;

// ------------------------------------------------------- curriculum chapter

export const CurriculumVerse = z.strictObject({
  verse_id: ContentId,
  label: Str,
  sanskrit: Str,
  meaning_en: Str.optional(),
  after_label: Str.optional(),
  note: Str.optional(),
});

export const CurriculumChapter = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("curriculum_chapter"),
  curriculum_id: Str,
  subject_id: Str,
  paper: Str.optional(),
  chapter_code: Str,
  chapter_no: z.number().int().positive(),
  title_en: Str,
  text: Str.optional(),
  status: Str.optional(),
  scope_note: Str.optional(),
  source_basis: Unknown.optional(),
  learning_outcomes: z.array(Str),
  key_terms: z.array(Str),
  exam_focus: z.array(Str),
  sections: z.array(
    z.strictObject({
      section_id: Str,
      title: Str,
      verse_range: Str.optional(),
      paragraphs: z.array(z.string()).optional(),
      focus: Str.optional(),
    }),
  ),
  verses: z.array(CurriculumVerse),
  supplementary_verses: z.array(CurriculumVerse).optional(),
  student_support: Unknown.optional(),
  samhita_ref: ContentId.optional(),
});
export type CurriculumChapter = z.infer<typeof CurriculumChapter>;

// ---------------------------------------------------------- curriculum tree

export type ContentRef = { id: string; role: "primary" | "supporting" };

/** Which question types the NCISM syllabus (Table 6 F) allows on this topic. Absent means not yet recorded. */
export type ExamAllowed = { mcq: boolean; saq: boolean; laq: boolean };

export type CurriculumNode = {
  node_id: string;
  node_type: string;
  code: string;
  name: string;
  term?: number;
  marks?: number;
  lecture_hours?: number;
  non_lecture_hours?: number;
  /** Question types the official blueprint (NCISM Table 6F/6G) sets for this topic. */
  question_types?: ("MCQ" | "SAQ" | "LAQ")[];

  exam_allowed?: ExamAllowed;
  status: string;
  source_locator?: string;
  content_ids?: string[];
  content_refs?: ContentRef[];
  children?: CurriculumNode[];
};

export const CurriculumNode: z.ZodType<CurriculumNode> = z.lazy(() =>
  z.strictObject({
    node_id: Str,
    node_type: Str,
    code: Str,
    name: Str,
    term: z.number().optional(),
    marks: z.number().optional(),
    lecture_hours: z.number().optional(),
    non_lecture_hours: z.number().optional(),
    question_types: z.array(z.enum(["MCQ", "SAQ", "LAQ"])).optional(),

    exam_allowed: z
      .strictObject({ mcq: z.boolean(), saq: z.boolean(), laq: z.boolean() })
      .optional(),
    status: Str,
    source_locator: Str.optional(),
    content_ids: z.array(ContentId).optional(),
    content_refs: z.array(z.strictObject({ id: ContentId, role: z.enum(["primary", "supporting"]) })).optional(),
    children: z.array(CurriculumNode).optional(),
  }),
);

export const Curriculum = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("curriculum"),
  curriculum_id: Str,
  version: Str,
  year: z.number().int().min(1).max(4),
  title_hi: Str,
  title_en: Str,
  source: SourceRef,
  subjects: z.array(
    z.strictObject({
      subject_id: Str,
      name_en: Str,
      name_hi: Str.optional(),
      /** Official teaching-hour split for the subject (NCISM User Manual II, teaching-hours table). */
      teaching_hours: z
        .strictObject({ lecture: z.number(), non_lecture: z.number(), total: z.number() })
        .optional(),
      /** Official examination heads for the subject (NCISM User Manual II, 6A marks distribution). */
      assessment: z
        .strictObject({
          theory_marks: z.number(),
          practical_marks: z.number().optional(),
          viva_marks: z.number().optional(),
          elective_marks: z.number().optional(),
          elective_set: Str.optional(),
          internal_marks: z.number().optional(),
          total_marks: z.number(),
        })
        .optional(),
      nodes: z.array(CurriculumNode),
    }),
  ),
});
export type Curriculum = z.infer<typeof Curriculum>;

// --------------------------------------------------------------- assessment

/**
 * How a question's answer is known. Absent means "official": the correct option comes from a
 * published key. Previous-year papers also carry questions whose key was never published
 * ("not_published") or that the examiner dropped ("dropped" — full marks to every candidate);
 * those may have no correct option, and the apps must never invent one.
 */
export const AnswerStatus = z.enum(["official", "dropped", "not_published"]);
export type AnswerStatus = z.infer<typeof AnswerStatus>;

export const Question = z
  .strictObject({
    question_id: ContentId,
    legacy_id: Str.optional(),
    prompt_hi: Str,
    /** English rendering of the same stem; optional, additive. */
    prompt_en: Str.optional(),
    options: z.array(z.strictObject({ option_id: Str, text_hi: Str, text_en: Str.optional() })).min(2),
    correct_option_ids: z.array(Str),
    /** default "official"; see AnswerStatus */
    answer_status: AnswerStatus.optional(),
    explanation_hi: Str.optional(),
    /** verse_ids / unit_ids / content_ids the question is based on */
    refs: z.array(Str).optional(),
    /** filter tags, e.g. subject ("Kayachikitsa") or source text ("Charaka Samhita") */
    tags: z.array(Str).optional(),
    /** curriculum subject id the question belongs to (e.g. "AyUG-KC"), editorial */
    syllabus_subject: Str.optional(),
    /** short topic label within the subject (e.g. "Jwara"), editorial */
    topic: Str.optional(),
    /** examiner's own question id (e.g. NTA Question ID), for matching against an answer key */
    source_question_id: Str.optional(),
    /** question number in the original paper */
    source_number: z.number().int().positive().optional(),
    /** image cropped from the original paper (table, figure, or text that could not be extracted cleanly) */
    figure: z.strictObject({ src: Str, alt: Str }).optional(),
    points: z.number().positive(),
  })
  .refine((q) => q.correct_option_ids.length > 0 || (q.answer_status ?? "official") !== "official", {
    message: "an official answer needs at least one correct option",
  })
  .refine((q) => (q.answer_status ?? "official") !== "not_published" || q.correct_option_ids.length === 0, {
    message: "a question without a published answer must not carry a correct option",
  })
  .refine((q) => q.correct_option_ids.every((c) => q.options.some((o) => o.option_id === c)), {
    message: "every correct_option_id must match an option",
  })
  .refine((q) => new Set(q.options.map((o) => o.option_id)).size === q.options.length, {
    message: "option ids must be unique",
  });
export type Question = z.infer<typeof Question>;

/**
 * A written question: short answer, long answer or viva, migrated out of a study note's exam
 * material. It deliberately has no `options` and no `correct_option_ids`, because there is no
 * keyed option to pick; the answer is prose. `answer_points` is the editorial key once written,
 * and `explanation_hi` carries the same justification an MCQ carries. Both are optional while
 * the migrated batch is being filled: the validator reports a missing one as a warning, not an
 * error, so a set can land before its answers are authored.
 */
export const WrittenQuestion = z.strictObject({
  question_id: ContentId,
  kind: z.enum(["saq", "laq", "viva"]),
  prompt_hi: Str,
  /** marks the source note stated for this question, where it stated any */
  marks: z.number().int().positive().optional(),
  answer_points: Str.optional(),
  explanation_hi: Str.optional(),
  /** verse_ids / unit_ids / content_ids the question is based on */
  refs: z.array(Str).optional(),
});
export type WrittenQuestion = z.infer<typeof WrittenQuestion>;

/** A run of written questions under the note heading they were migrated from. */
export const WrittenBlock = z.strictObject({
  /** e.g. "Short answer (short notes)", "Long answer — practice only", "Viva" */
  heading: Str,
  questions: z.array(WrittenQuestion).min(1),
});
export type WrittenBlock = z.infer<typeof WrittenBlock>;

export const Assessment = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("assessment"),
  title_hi: Str,
  subject_id: Str,
  chapter_ref: ContentId.optional(),
  mode: Str,
  status: Str,
  curriculum_refs: z.array(Str).optional(),
  /** where the questions come from; required for previous-year papers (mode "pyq") */
  sources: z.array(SourceRef).optional(),
  /** shown with the set, e.g. how answers were taken from an official key */
  provenance_note: Str.optional(),
  /** set when the assessment is (part of) a previous-year exam paper; parts of one paper share exam+year+stream */
  paper: z
    .strictObject({
      exam: Str,
      year: z.number().int(),
      stream: Str,
      /** ISO date of the exam */
      exam_date: z.iso.date(),
      /** questions in the whole paper and the official time allowed */
      total_questions: z.number().int().positive(),
      duration_minutes: z.number().int().positive(),
      marks_correct: z.number(),
      /** negative number, e.g. -1 */
      marks_wrong: z.number(),
      part: z.number().int().positive(),
      parts: z.number().int().positive(),
      /** shown with the paper, e.g. "Question paper published by NTA; answers from NTA final answer key" */
      attribution: Str,
      /** what the official key covers for this paper */
      answer_key: z.enum(["final", "none"]),
    })
    .optional(),
  /**
   * Multiple-choice questions. May be empty when a set is built from a note's written exam
   * material alone; a set must still carry at least one question of one kind, which the content
   * validator enforces.
   */
  questions: z.array(Question),
  /**
   * Written practice migrated from the notes (SAQ / LAQ / viva). Additive: MCQ-only sets omit it.
   */
  written: z.array(WrittenBlock).optional(),
});
export type Assessment = z.infer<typeof Assessment>;

// -------------------------------------------------------------- flashcards

export const FlashcardDeck = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("flashcard_deck"),
  title_hi: Str,
  subject_id: Str.optional(),
  cards: z
    .array(z.strictObject({ card_id: ContentId, front: Str, back: Str, source_ref: ContentId.optional() }))
    .min(1),
});
export type FlashcardDeck = z.infer<typeof FlashcardDeck>;

// ------------------------------------------------------------ notes/modules

/**
 * How far a study note has been checked (shown as a badge on the note and in note lists).
 *  - ai_drafted: AaptaKosha editorial, AI-drafted; nothing beyond the build checks — the default.
 *  - source_checked: every quoted shloka line was asserted verbatim against a saved source witness
 *    when the note was built; the prose is still AI-drafted and awaits expert review.
 *  - expert_reviewed: a named subject expert has reviewed the whole note (needs reviewed_by).
 */
export const NoteReviewStatus = z.enum(["ai_drafted", "source_checked", "expert_reviewed"]);
export type NoteReviewStatus = z.infer<typeof NoteReviewStatus>;

export const StudyNote = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("study_note"),
  subject_id: Str.optional(),
  title: Str,
  body_md: Str,
  /** Written exam practice (SAQ/LAQ/viva) stored separately from the note body. Readers fall back to body_md for unmigrated notes; MCQs live in the linked assessment set (related.assessment). */
  exam_md: Str.optional(),
  legacy_path: Str.optional(),
  /** Linked content shown as buttons under the note: samhita (chapter), assessment (practice set). */
  related: z.record(z.string(), ContentId).optional(),
  /** Review state shown as a badge; see NoteReviewStatus. */
  review_status: NoteReviewStatus.default("ai_drafted"),
  /** Who reviewed the note (required for expert_reviewed). */
  reviewed_by: Str.optional(),
});
export type StudyNote = z.infer<typeof StudyNote>;

export const StudyModule = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("study_module"),
  subject_id: Str,
  title_hi: Str,
  subtitle_hi: Str.optional(),
  terminology_note_hi: Str.optional(),
  quick_revision: z.array(z.strictObject({ term: Str, meaning: Str })),
  tables: z.array(z.strictObject({ title: Str, headers: z.array(z.string()), rows: z.array(z.array(z.string())) })),
  concept_map: z.unknown().optional(),
  mind_map: z.unknown().optional(),
  diagram: z.unknown().optional(),
  exam_zone: z.record(z.string(), z.array(z.string())).optional(),
  active_recall: z.array(Str).optional(),
  related: z.record(z.string(), ContentId).optional(),
});
export type StudyModule = z.infer<typeof StudyModule>;

// ------------------------------------------------------------------- dravya

export const ReviewStatus = z.enum(["needs_expert_review", "reviewed"]);

/** Effect on one dosha: pacifies (शामक) or aggravates (वर्धक). */
export const DoshaEffect = z.enum(["shamaka", "vardhaka"]);

/** Where a card's data came from. */
export const DravyaProvenance = z.enum([
  /** AaptaKosha editorial compilation from API Part I / Bhavaprakasha Nighantu */
  "aaptakosha_compilation",
  /** the author's earlier Dravyaguna project, "Dravyaguna 97" (github.com/aanandkumar799/Dravyaguna-97) */
  "author_dravyaguna97",
]);

/** A photo with its credit. Only openly licensed photos with a named author (or CC0 / public domain). */
export const DravyaImage = z.strictObject({
  /** site-relative path, e.g. "/img/dravya/amalaki/fruit.webp" */
  src: z.string().regex(/^\/img\/dravya\/[a-z0-9-]+\/[a-z_]+\.webp$/),
  /** small version for the card grid (cover photo only) */
  thumb: z.string().regex(/^\/img\/dravya\/[a-z0-9-]+\/[a-z_]+-sm\.webp$/).optional(),
  /** plant part shown, e.g. "Leaf" */
  part: Str,
  author: Str,
  licence: Str,
  licence_url: z.string().url(),
  source_url: z.string().url(),
  source_name: Str,
});
export type DravyaImage = z.infer<typeof DravyaImage>;

/**
 * One dravya. Name, identity, source and review fields are always present; every property may be
 * missing (the UI shows "Coming soon" rather than a guess). Lists are never empty when present.
 */
export const Dravya = z.strictObject({
  dravya_id: ContentId,
  /** position in the NCISM II BAMS Dravyaguna list of 97 drugs */
  ncism_order: z.number().int().min(1).max(97).optional(),
  /** ncism_97 = in the NCISM list; supplementary = non-syllabus reference drug */
  syllabus: z.enum(["ncism_97", "supplementary"]).optional(),
  name_sa: Str,
  name_hi: Str,
  name_en: Str,
  /** IAST transliteration, e.g. "Aśvagandhā" */
  name_iast: Str.optional(),
  botanical_name: Str,
  family: Str.optional(),
  /** पर्याय (Sanskrit synonyms) */
  paryaya: z.array(Str).min(1).optional(),
  rasa: z.array(Str).min(1).optional(),
  guna: z.array(Str).min(1).optional(),
  virya: Str.optional(),
  vipaka: Str.optional(),
  prabhava: z.array(Str).min(1).optional(),
  karma: z.array(Str).min(1).optional(),
  /** दोषकर्म, e.g. "कफपित्तशामक" */
  dosha_karma: Str.optional(),
  /** the same, structured for filters; only doshas the source states plainly */
  dosha: z.strictObject({ vata: DoshaEffect.optional(), pitta: DoshaEffect.optional(), kapha: DoshaEffect.optional() }).optional(),
  useful_part: z.array(Str).min(1).optional(),
  /** classical gana membership, e.g. Charaka mahakashaya (Ch. Su. 4) and Sushruta gana (Su. Su. 38) */
  gana: z.strictObject({ charaka: z.array(Str).min(1).optional(), sushruta: z.array(Str).min(1).optional() }).optional(),
  /** आमयिक प्रयोग (main indications, classical study) */
  amayika_prayoga: z.array(Str).min(1).optional(),
  /** मात्रा by form, e.g. "Churna: 3–6 g" (study only) */
  matra: z.array(Str).min(1).optional(),
  /** important kalpa / yoga */
  kalpa: z.array(Str).min(1).optional(),
  /** practical identification (pharmacognosy) */
  identification: z.strictObject({ description_en: Str.optional(), points_en: z.array(Str).min(1).optional() }).optional(),
  exam_points_en: z.array(Str).min(1).optional(),
  viva_en: z.array(Str).min(1).optional(),
  /** main chemical constituents */
  constituents_en: z.array(Str).min(1).optional(),
  /** nighantu verses, each with its reference and a verification flag */
  shlokas: z
    .array(z.strictObject({ text_sa: Str, ref: Str, status: z.enum(["needs_text_verification", "verified"]) }))
    .min(1)
    .optional(),
  images: z.array(DravyaImage).min(1).optional(),
  /** reference the card was compiled from, e.g. "API Part I Vol I — Guduci (stem)" */
  source: Str,
  provenance: z.array(DravyaProvenance).min(1).optional(),
  review_status: ReviewStatus,
  reviewed_by: Str.optional(),
});
export type Dravya = z.infer<typeof Dravya>;

export const DravyaSet = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("dravya_set"),
  title_en: Str,
  title_hi: Str,
  review_status: ReviewStatus,
  disclaimer_en: Str,
  disclaimer_hi: Str,
  items: z.array(Dravya).min(1),
});
export type DravyaSet = z.infer<typeof DravyaSet>;

// ------------------------------------------------------------ daily shloka

export const DailyShlokaSet = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  content_id: ContentId,
  kind: z.literal("daily_shloka_set"),
  selection_note: Str,
  items: z.array(z.strictObject({ chapter_id: ContentId, verse_id: ContentId })).min(1),
});
export type DailyShlokaSet = z.infer<typeof DailyShlokaSet>;

// ----------------------------------------------------------------- registry

export const RegistryEntry = z.strictObject({
  content_id: ContentId,
  kind: ContentKind,
  /** path relative to packages/content/data */
  path: Str,
  title: Str.optional(),
  title_hi: Str.optional(),
  title_en: Str.optional(),
  text_id: Str.optional(),
  section_id: Str.optional(),
  chapter_no: z.number().int().optional(),
  chapter_code: Str.optional(),
  chapter_ref: ContentId.optional(),
  subject_ids: z.array(Str).optional(),
  year: z.number().int().optional(),
  completeness: z.enum(["full", "partial", "outline"]).optional(),
  question_count: z.number().int().optional(),
  card_count: z.number().int().optional(),
  review_status: ReviewStatus.optional(),
  provenance_path: Str.optional(),
  order: z.number().int(),
});
export type RegistryEntry = z.infer<typeof RegistryEntry>;

export const Registry = z.strictObject({
  schema_version: z.literal(SCHEMA_VERSION),
  library_sources: z.unknown().optional(),
  entries: z.array(RegistryEntry).min(1),
});
export type Registry = z.infer<typeof Registry>;

export const SCHEMAS_BY_KIND = {
  samhita_chapter: SamhitaChapter,
  curriculum_chapter: CurriculumChapter,
  curriculum: Curriculum,
  assessment: Assessment,
  flashcard_deck: FlashcardDeck,
  study_note: StudyNote,
  study_module: StudyModule,
  dravya_set: DravyaSet,
  daily_shloka_set: DailyShlokaSet,
} as const satisfies Record<ContentKind, z.ZodType>;

export type ContentByKind = {
  samhita_chapter: SamhitaChapter;
  curriculum_chapter: CurriculumChapter;
  curriculum: Curriculum;
  assessment: Assessment;
  flashcard_deck: FlashcardDeck;
  study_note: StudyNote;
  study_module: StudyModule;
  dravya_set: DravyaSet;
  daily_shloka_set: DailyShlokaSet;
};
export type AnyContent = ContentByKind[ContentKind];
