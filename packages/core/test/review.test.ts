import { describe, expect, it } from "vitest";
import { MESSAGES, StudyNote, chapterReviewSummary, noteReviewBadge, noteReviewStatus, showVerseBadge, verseReview, verseReviewBadge } from "../src";

const note = { schema_version: 1, content_id: "note.x.01", kind: "study_note", title: "T", body_md: "B" };

describe("study note review_status", () => {
  it("defaults to ai_drafted and accepts the three states", () => {
    expect(StudyNote.parse(note).review_status).toBe("ai_drafted");
    for (const s of ["ai_drafted", "source_checked", "expert_reviewed"]) expect(StudyNote.parse({ ...note, review_status: s }).review_status).toBe(s);
  });
  it("rejects unknown states", () => {
    expect(StudyNote.safeParse({ ...note, review_status: "reviewed" }).success).toBe(false);
  });
  it("maps a missing or unknown value to ai_drafted, never upward", () => {
    expect(noteReviewStatus({})).toBe("ai_drafted");
    expect(noteReviewStatus({ review_status: "bogus" })).toBe("ai_drafted");
    expect(noteReviewBadge({ review_status: "source_checked" })).toMatchObject({ tone: "ok", label: "review_note_source_checked" });
    expect(noteReviewBadge({}).tone).toBe("pending");
  });
});

describe("verse review badge", () => {
  it("derives the state from verification_status", () => {
    expect(verseReview({ verification_status: "source_matched" })).toBe("source_checked");
    expect(verseReview({ verification_status: "sanskrit_source_verified_sa_wikisource_rev70935_gretil_match; anuvad_ai_drafted_2026_12" })).toBe("source_checked");
    expect(verseReview({ verification_status: "sanskrit_corrected_against_sa_wikisource_rev70766_gretil_2026_12" })).toBe("source_checked");
    expect(verseReview({ verification_status: "needs_print_collation" })).toBe("needs_collation");
    expect(verseReview({ verification_status: "ai_drafted_2026_12" })).toBe("ai_drafted");
    expect(verseReview({})).toBeUndefined();
    expect(verseReview({ verification_status: "scrape_text_removed_2026_12" })).toBeUndefined();
  });
  it("a doubtful reading wins over a source match", () => {
    const v = { verification_status: "source_matched", quality_flags: ["reading_doubtful_see_review"] };
    expect(verseReview(v)).toBe("doubtful");
    expect(verseReviewBadge(v)?.tone).toBe("warn");
    expect(verseReview({ quality_flags: ["repeat_of_verse_8_in_witness"] })).toBeUndefined();
  });
  it("summarises a chapter in display order", () => {
    expect(
      chapterReviewSummary([
        { verification_status: "ai_drafted_2026_12" },
        { verification_status: "source_matched" },
        { verification_status: "source_matched", quality_flags: ["reading_doubtful_see_review"] },
        {},
      ]),
    ).toEqual([
      { review: "source_checked", count: 1 },
      { review: "ai_drafted", count: 1 },
      { review: "doubtful", count: 1 },
    ]);
  });
  it("every badge has English and Hindi text", () => {
    const keys = ["ai_drafted", "source_checked", "expert_reviewed"].flatMap((s) => {
      const b = noteReviewBadge({ review_status: s });
      return [b.label, b.hint];
    });
    for (const s of ["source_matched", "needs_print_collation", "ai_drafted_2026_12"]) {
      const b = verseReviewBadge({ verification_status: s })!;
      keys.push(b.label, b.hint);
    }
    for (const k of keys) {
      expect(MESSAGES.en[k]).toBeTruthy();
      expect(MESSAGES.hi[k]).toMatch(/[\u0900-\u097f]/);
    }
  });
});

describe("showVerseBadge", () => {
  const summary = [
    { review: "source_checked" as const, count: 40 },
    { review: "ai_drafted" as const, count: 3 },
    { review: "doubtful" as const, count: 1 },
  ];
  it("hides the chapter's majority state and shows the rest", () => {
    expect(showVerseBadge("source_checked", summary)).toBe(false);
    expect(showVerseBadge("ai_drafted", summary)).toBe(true);
    expect(showVerseBadge("doubtful", summary)).toBe(true);
    expect(showVerseBadge(undefined, summary)).toBe(false);
  });
  it("always shows a doubtful reading, even when most verses are doubtful", () => {
    expect(showVerseBadge("doubtful", [{ review: "doubtful", count: 9 }])).toBe(true);
  });
});
