/** Loading the NCISM curriculum for the BAMS screens. */
import type { Curriculum } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { useAsync } from "./use-content";

export function useCurricula(): Curriculum[] | null {
  return useAsync<Curriculum[]>(() => content.getMany("curriculum"), []);
}

export function findSubjectIn(curricula: readonly Curriculum[], year: string | undefined, subjectId: string | undefined) {
  const c = curricula.find((x) => String(x.year) === year);
  const s = c?.subjects.find((x) => x.subject_id === subjectId);
  return c && s ? { curriculum: c, subject: s } : undefined;
}
