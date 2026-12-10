import "server-only";
import { BAMS_YEARS, findNode, subjectSummary, type Curriculum, type SubjectSummary } from "@aaptakosha/core";
import { content } from "./content";

const entry = (id: string) => content.entry(id);

/** The three NCISM professional years (Third = Final), with their curriculum and subject summaries. */
export async function curriculumYears() {
  const curricula = await content.getMany("curriculum");
  return BAMS_YEARS.map((y) => {
    const c = curricula.find((x) => x.year === y.year);
    const subjects = (c?.subjects ?? []).map((s) => subjectSummary(s, entry));
    return { ...y, curriculum: c, subjects, live: subjects.some((s) => s.live) };
  });
}

export type CurriculumYear = Awaited<ReturnType<typeof curriculumYears>>[number];

export async function findSubject(year: string, subjectId: string): Promise<{ y: CurriculumYear; s: SubjectSummary; c: Curriculum } | undefined> {
  const y = (await curriculumYears()).find((x) => String(x.year) === year);
  const s = y?.subjects.find((x) => x.subject.subject_id === subjectId);
  if (!y || !s || !y.curriculum) return undefined;
  return { y, s, c: y.curriculum };
}

export function findUnit(s: SubjectSummary, nodeId: string) {
  for (const p of s.papers) {
    const u = p.units.find((x) => x.node.node_id === nodeId);
    if (u) return { paper: p, unit: u };
  }
  return undefined;
}

export { findNode, entry };
