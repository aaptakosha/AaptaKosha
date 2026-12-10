import "server-only";
import { content } from "./content";

/** Subject ids in curriculum order (1st → 3rd professional), for grouping cards by subject. */
export async function subjectOrder(): Promise<string[]> {
  const curricula = await content.getMany("curriculum");
  return [...curricula].sort((a, b) => a.year - b.year).flatMap((c) => c.subjects.map((s) => s.subject_id));
}
