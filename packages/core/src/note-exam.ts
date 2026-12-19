/**
 * Exam practice that lives inside a study note's markdown (the "Exam section", SAQ / LAQ / Viva
 * headings, MCQ blocks). The chapter chips use it so SAQ/LAQ and Quiz open this material instead
 * of "Coming soon", and the MCQs written as
 *   **1.** Prompt: A. x · B. y · C. z · D. w — **Answer: C. z.**
 * become a playable quiz. Nothing here changes the note text. Newer notes store this material
 * in a separate `exam_md` field and pass that string here instead of `body_md`; their MCQs
 * then come from the linked assessment set, not this parser.
 */
import type { Question } from "./schema";

const EXAM_HEADING = /\bexams?\b|examination (points|questions)|\bsaq\b|\blaq\b|viva|mcq|short answer|long answer|model answer|one[- ]mark|परीक्षा ?प्रश्न|लघु ?उत्तरीय|दीर्घ ?उत्तरीय|मौखिक/i;
const MCQ_HEADING = /mcq|one[- ]mark|बहुविकल्प/i;

type Heading = { line: number; level: number; text: string };

export type NoteExamBlock = { heading: string; md: string };
export type NoteExam = {
  /** SAQ, LAQ, viva, "how it is asked", model answers — as markdown blocks with their heading */
  written: NoteExamBlock[];
  /** MCQ blocks as markdown (always shown, even when they could not be parsed into a quiz) */
  mcqBlocks: NoteExamBlock[];
};

function headings(lines: string[]): Heading[] {
  const out: Heading[] = [];
  let fence = false;
  lines.forEach((l, i) => {
    if (/^\s*```/.test(l)) fence = !fence;
    if (fence) return;
    const m = /^(#{2,4})\s+(.+?)\s*$/.exec(l);
    if (m) out.push({ line: i, level: m[1]!.length, text: m[2]! });
  });
  return out;
}

const clean = (h: string) => h.replace(/\s*·\s*(must|good to|nice to) know\s*$/i, "").trim();

/** Exam material in a note, split into written practice and MCQ blocks. Empty when the note has none. */
export function noteExam(body_md: string): NoteExam {
  const lines = body_md.split("\n");
  const hs = headings(lines);
  const written: NoteExamBlock[] = [];
  const mcqBlocks: NoteExamBlock[] = [];
  const endOf = (i: number) => {
    const h = hs[i]!;
    const next = hs.slice(i + 1).find((x) => x.level <= h.level);
    return next ? next.line : lines.length;
  };
  let coveredUntil = -1;
  hs.forEach((h, i) => {
    if (h.line < coveredUntil || !EXAM_HEADING.test(h.text)) return;
    const end = endOf(i);
    coveredUntil = end;
    // split the block at its direct child headings so MCQs and written parts separate
    const kids = hs.filter((x, j) => j > i && x.line < end && x.level === h.level + 1);
    const cuts = [h.line, ...kids.map((k) => k.line), end];
    for (let c = 0; c < cuts.length - 1; c++) {
      const head = c === 0 ? h.text : kids[c - 1]!.text;
      const md = lines.slice(cuts[c]! + 1, cuts[c + 1]!).join("\n").replace(/^\s*---\s*$/gm, "").trim();
      if (!md) continue;
      (MCQ_HEADING.test(head) && !/\bsaq\b|\blaq\b/i.test(head) ? mcqBlocks : written).push({ heading: clean(head), md });
    }
  });
  return { written, mcqBlocks };
}

const MCQ_LINE =
  /\*\*(\d+)\.\*\*\s*(.+?)\s+A[.)]\s*(.+?)\s*·\s*B[.)]\s*(.+?)\s*·\s*C[.)]\s*(.+?)\s*·\s*D[.)]\s*(.+?)\s*[—–-]+\s*\*\*Answer:\s*([A-D])\b[^*]*\*\*\.?\s*(.*)$/;

const strip = (s: string) => s.replace(/\*\*|==/g, "").replace(/\s+/g, " ").trim();

/** MCQs written in the note's one-line format, as quiz questions. Lines in any other shape are skipped. */
export function noteExamMcqs(contentId: string, exam: NoteExam): Question[] {
  const out: Question[] = [];
  for (const b of exam.mcqBlocks) {
    for (const raw of b.md.split("\n")) {
      const m = MCQ_LINE.exec(raw.replace(/^>\s?/, ""));
      if (!m) continue;
      const [, n, prompt, a, bb, c, d, ans, tail] = m;
      const opts = [a, bb, c, d].map((t, k) => ({ option_id: "abcd"[k]!, text_hi: strip(t!) }));
      const q: Question = {
        question_id: `${contentId}.mcq${out.length + 1}`,
        prompt_hi: strip(prompt!.replace(/:\s*$/, "")) || `Q${n}`,
        options: opts,
        correct_option_ids: [ans!.toLowerCase()],
        points: 1,
      };
      const why = strip(tail ?? "");
      if (why) q.explanation_hi = why;
      out.push(q);
    }
  }
  return out;
}

/** The markdown exam material is read from: a note's separate exam_md when present, else its body_md (legacy notes). */
export function noteExamSource(doc: { body_md?: string; exam_md?: string }): string {
  return doc.exam_md ?? doc.body_md ?? "";
}

export type NoteExamSummary = { written: number; mcq: number; mcqBlocks: number };

export function noteExamSummary(contentId: string, body_md: string): NoteExamSummary {
  const ex = noteExam(body_md);
  return { written: ex.written.length, mcq: noteExamMcqs(contentId, ex).length, mcqBlocks: ex.mcqBlocks.length };
}
