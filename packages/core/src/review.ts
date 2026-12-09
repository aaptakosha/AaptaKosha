/**
 * Review badges: one calm label per study note and per verse saying how far the text has been checked.
 * Notes carry `review_status`; verses derive theirs from `verification_status` and `quality_flags`.
 */
import type { MessageKey } from "./i18n";
import type { NoteReviewStatus, StudyNote, Verse } from "./schema";

export type ReviewTone = "ok" | "pending" | "warn";

export type ReviewBadge = {
  /** stable id, also the CSS modifier */
  status: string;
  tone: ReviewTone;
  label: MessageKey;
  hint: MessageKey;
};

const NOTE_BADGES: Record<NoteReviewStatus, ReviewBadge> = {
  ai_drafted: { status: "ai_drafted", tone: "pending", label: "review_note_ai_drafted", hint: "review_note_ai_drafted_hint" },
  source_checked: { status: "source_checked", tone: "ok", label: "review_note_source_checked", hint: "review_note_source_checked_hint" },
  expert_reviewed: { status: "expert_reviewed", tone: "ok", label: "review_note_expert_reviewed", hint: "review_note_expert_reviewed_hint" },
};

/** A note's review status; files written before the field existed count as AI-drafted. */
export function noteReviewStatus(note: Pick<StudyNote, "review_status"> | { review_status?: string }): NoteReviewStatus {
  const s = note.review_status;
  return s === "source_checked" || s === "expert_reviewed" ? s : "ai_drafted";
}

export function noteReviewBadge(note: Pick<StudyNote, "review_status"> | { review_status?: string }): ReviewBadge {
  return NOTE_BADGES[noteReviewStatus(note)];
}

export type VerseReview = "doubtful" | "source_checked" | "needs_collation" | "ai_drafted";

const VERSE_BADGES: Record<VerseReview, ReviewBadge> = {
  doubtful: { status: "doubtful", tone: "warn", label: "review_verse_doubtful", hint: "review_verse_doubtful_hint" },
  source_checked: { status: "source_checked", tone: "ok", label: "review_verse_source_checked", hint: "review_verse_source_checked_hint" },
  needs_collation: { status: "needs_collation", tone: "pending", label: "review_verse_needs_collation", hint: "review_verse_needs_collation_hint" },
  ai_drafted: { status: "ai_drafted", tone: "pending", label: "review_verse_ai_drafted", hint: "review_verse_ai_drafted_hint" },
};

/**
 * Review state of one verse, or undefined when the data says nothing about it.
 * A doubtful reading wins over everything else; then a source match; then print collation; then AI-drafted.
 */
export function verseReview(v: Pick<Verse, "verification_status" | "quality_flags">): VerseReview | undefined {
  if (v.quality_flags?.some((f) => f.startsWith("reading_doubtful"))) return "doubtful";
  const s = v.verification_status ?? "";
  if (/^(source_matched|sanskrit_source_verified|sanskrit_corrected_against)/.test(s)) return "source_checked";
  if (s.startsWith("needs_print_collation")) return "needs_collation";
  if (s.startsWith("ai_drafted")) return "ai_drafted";
  return undefined;
}

export function verseReviewBadge(v: Pick<Verse, "verification_status" | "quality_flags">): ReviewBadge | undefined {
  const r = verseReview(v);
  return r ? VERSE_BADGES[r] : undefined;
}

export function verseReviewBadgeFor(r: VerseReview): ReviewBadge {
  return VERSE_BADGES[r];
}

/** Count of verses per review state in a chapter, in display order (empty states left out). */
export function chapterReviewSummary(verses: readonly Pick<Verse, "verification_status" | "quality_flags">[]): { review: VerseReview; count: number }[] {
  const n = new Map<VerseReview, number>();
  for (const v of verses) {
    const r = verseReview(v);
    if (r) n.set(r, (n.get(r) ?? 0) + 1);
  }
  return (["source_checked", "needs_collation", "ai_drafted", "doubtful"] as const).filter((r) => n.has(r)).map((r) => ({ review: r, count: n.get(r)! }));
}

/**
 * Whether a verse shows its own badge in the reader. The chapter head already shows the per-state counts,
 * so a verse repeats only what differs from the chapter's most common state; a doubtful reading always shows.
 */
export function showVerseBadge(review: VerseReview | undefined, summary: { review: VerseReview; count: number }[]): boolean {
  if (!review) return false;
  if (review === "doubtful") return true;
  const top = summary.reduce<{ review: VerseReview; count: number } | undefined>((a, b) => (!a || b.count > a.count ? b : a), undefined);
  return top?.review !== review;
}
