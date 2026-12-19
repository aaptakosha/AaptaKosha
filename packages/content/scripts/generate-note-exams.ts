/**
 * Writes src/generated/note-exams.json: for every study note with exam material in its markdown
 * (SAQ / LAQ / Viva / MCQ headings), how many written blocks, parsed MCQs and MCQ blocks it has.
 * The chapter chips read it synchronously. Run via `pnpm content:generate`.
 */
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { noteExamSource, noteExamSummary, type NoteExamSummary } from "@aaptakosha/core";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");

export function buildNoteExams(): Record<string, NoteExamSummary> {
  const reg = JSON.parse(readFileSync(join(root, "data/registry.json"), "utf8")) as { entries: { content_id: string; kind: string; path: string }[] };
  const out: Record<string, NoteExamSummary> = {};
  for (const e of reg.entries) {
    if (e.kind !== "study_note") continue;
    const doc = JSON.parse(readFileSync(join(root, "data", e.path), "utf8")) as { body_md?: string; exam_md?: string; related?: { assessment?: string } };
    const source = noteExamSource(doc);
    if (!source) continue;
    const s = noteExamSummary(e.content_id, source);
    if (doc.exam_md && doc.related?.assessment) {
      const entry = reg.entries.find((x) => x.content_id === doc.related?.assessment);
      if (entry) {
        const a = JSON.parse(readFileSync(join(root, "data", entry.path), "utf8")) as { questions?: unknown[] };
        s.mcq = a.questions?.length ?? 0;
        s.mcqBlocks = 0;
      }
    }
    if (s.written || s.mcq || s.mcqBlocks) out[e.content_id] = s;
  }
  return out;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const data = buildNoteExams();
  writeFileSync(join(root, "src/generated/note-exams.json"), JSON.stringify(data, null, 0) + "\n");
  const v = Object.values(data);
  console.log(`note-exams: ${v.length} notes, ${v.filter((x) => x.written).length} with SAQ/LAQ/viva, ${v.reduce((a, x) => a + x.mcq, 0)} MCQs parsed`);
}
