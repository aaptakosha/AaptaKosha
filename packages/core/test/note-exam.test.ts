import { describe, expect, it } from "vitest";
import { noteExam, noteExamMcqs, noteExamSource, noteExamSummary } from "../src/note-exam";

const md = `# Title

## 3. Dashavidha pariksha (examination of the patient)

Not exam practice.

## 12. Exam section · Must know

> [!EXAM] How it is asked
> SAQ 5 marks.

### 12.1 Short answer — practice

1. Write the लट् of भू.

### 12.3 Viva

- Why अत्ति?

### 12.4 MCQs

> **1.** The लट् प्रथम पुरुष बहुवचन of भू is: A. भवति · B. भवतः · C. भवन्ति · D. भवथ — **Answer: C. भवन्ति.**
> **2.** "जायते" is: A. x · B. y · C. z · D. w — **Answer: B.**

## 13. Common mistakes

Text.
`;

describe("note exam section", () => {
  it("splits written practice and MCQs, ignoring clinical examination headings", () => {
    const ex = noteExam(md);
    expect(ex.written.map((b) => b.heading)).toEqual(["12. Exam section", "12.1 Short answer — practice", "12.3 Viva"]);
    expect(ex.mcqBlocks.map((b) => b.heading)).toEqual(["12.4 MCQs"]);
    expect(ex.written.some((b) => b.md.includes("Common mistakes"))).toBe(false);
  });
  it("parses one-line MCQs into questions", () => {
    const qs = noteExamMcqs("note.x", noteExam(md));
    expect(qs).toHaveLength(2);
    expect(qs[0]!.options.map((o) => o.text_hi)).toEqual(["भवति", "भवतः", "भवन्ति", "भवथ"]);
    expect(qs[0]!.correct_option_ids).toEqual(["c"]);
    expect(qs[1]!.correct_option_ids).toEqual(["b"]);
    expect(noteExamSummary("note.x", md)).toEqual({ written: 3, mcq: 2, mcqBlocks: 1 });
  });
  it("reads written practice from a separate exam_md source", () => {
    const examMd = "## Long answer — practice only\n\n- Define x.\n\n## Short answer (short notes)\n\n- y\n\n## Viva\n\n- z?\n";
    expect(noteExamSource({ body_md: md, exam_md: examMd })).toBe(examMd);
    expect(noteExamSource({ body_md: md })).toBe(md);
    expect(noteExam(examMd).written.map((b) => b.heading)).toEqual(["Long answer — practice only", "Short answer (short notes)", "Viva"]);
  });
});
