import { aiapgetYears, chapterState, subjectSets } from "@aaptakosha/core";
import { chapterLinks, content, samhitaStructures } from "@aaptakosha/content";

const has = (id: string) => content.has(id);
export const assessments = content.list("assessment");
export const aiapget = aiapgetYears(assessments);
export const practiceSubjects = content.practiceSubjects().filter((s) => s !== "AIAPGET").map((id) => ({ id, sets: subjectSets(assessments, id) }));

/** Samhita chapters with MCQs, per text and division. */
export const samhitaPractice = samhitaStructures.map((t) => {
  const divisions = t.divisions.map((d) => ({ division: d, chapters: d.chapters.map((c) => chapterState(c, has, chapterLinks)).filter((s) => (s.links.mcq ?? 0) > 0) }));
  const chapters = divisions.flatMap((d) => d.chapters);
  return { text: t, divisions, chapters: chapters.length, mcq: chapters.reduce((a, s) => a + (s.links.mcq ?? 0), 0) };
});
