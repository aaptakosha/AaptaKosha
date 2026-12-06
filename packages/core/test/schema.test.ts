import { describe, expect, it } from "vitest";
import { Assessment, isPyqEntry } from "../src";

const pyq = {
  schema_version: 1,
  content_id: "aiapget.2024.ayurveda.01",
  kind: "assessment",
  title_hi: "AIAPGET 2024 Ayurveda PYQ — Set 1",
  subject_id: "AIAPGET",
  mode: "pyq",
  status: "published",
  sources: [{ name: "NTA AIAPGET 2024 Ayurveda question paper", url: "https://exams.nta.ac.in/AIAPGET/" }],
  provenance_note: "NTA AIAPGET 2024 Ayurveda question paper, final answer key",
  questions: [
    {
      question_id: "aiapget.2024.ayurveda.01.q008",
      prompt_hi: "Q",
      options: [
        { option_id: "o1", text_hi: "a" },
        { option_id: "o2", text_hi: "b" },
      ],
      correct_option_ids: ["o1", "o2"],
      tags: ["Prasuti Tantra & Stri Roga", "Sushruta Samhita"],
      points: 1,
    },
  ],
};

describe("assessment schema (PYQ)", () => {
  it("accepts sources, provenance_note and question tags", () => {
    expect(Assessment.safeParse(pyq).success).toBe(true);
  });
  it("rejects an empty tag", () => {
    const bad = { ...pyq, questions: [{ ...pyq.questions[0], tags: [""] }] };
    expect(Assessment.safeParse(bad).success).toBe(false);
  });
  it("detects PYQ registry entries by subject", () => {
    expect(isPyqEntry({ subject_ids: ["AIAPGET"] })).toBe(true);
    expect(isPyqEntry({ subject_ids: ["AyUG-RN"] })).toBe(false);
    expect(isPyqEntry({})).toBe(false);
  });
});
