import "server-only";
import { aiapgetYears, isPyqEntry, mockTestSize, subjectSets } from "@aaptakosha/core";
import { chapterLinks } from "@aaptakosha/content";
import { content } from "./content";
import { stateOf, structures } from "./structure";

/** Samhita chapters that have MCQs, per text and division (chapter tests and PYQs tied to the chapter). */
export function samhitaPractice() {
  return structures.map((t) => {
    const divisions = t.divisions.map((d) => ({ division: d, chapters: d.chapters.map(stateOf).filter((s) => (s.links.mcq ?? 0) > 0) }));
    const chapters = divisions.flatMap((d) => d.chapters);
    return { text: t, divisions, mcq: chapters.reduce((a, s) => a + (s.links.mcq ?? 0), 0), chapters: chapters.length };
  });
}

export async function practiceOverview() {
  const all = content.list("assessment");
  const subjects = content.practiceSubjects().map((s) => ({ id: s, sets: subjectSets(all, s) }));
  const aiapget = aiapgetYears(all);
  const sam = samhitaPractice();
  const bank = all.reduce((a, e) => a + (e.question_count ?? 0), 0);
  return {
    subjects,
    subjectMcq: all.filter((e) => !isPyqEntry(e)).reduce((a, e) => a + (e.question_count ?? 0), 0),
    samhitaMcq: Object.values(chapterLinks).reduce((a, l) => a + (l.mcq ?? 0), 0),
    samhitaChapters: sam.reduce((a, t) => a + t.chapters, 0),
    samhita: sam,
    aiapget,
    aiapgetMcq: aiapget.reduce((a, y) => a + y.questions, 0),
    mockSize: mockTestSize(bank),
  };
}
