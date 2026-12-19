import type { Curriculum, CurriculumNode } from "./schema";

export function walkNodes(nodes: readonly CurriculumNode[], fn: (n: CurriculumNode, depth: number) => void, depth = 0) {
  for (const n of nodes) {
    fn(n, depth);
    if (n.children) walkNodes(n.children, fn, depth + 1);
  }
}

export function subjectStats(curriculum: Curriculum, subjectId: string): { topics: number; linked: number } {
  const s = curriculum.subjects.find((x) => x.subject_id === subjectId);
  let topics = 0;
  let linked = 0;
  if (s)
    walkNodes(s.nodes, (n) => {
      if (n.node_type !== "paper") {
        topics++;
        if (n.content_ids?.length || n.content_refs?.length) linked++;
      }
    });
  return { topics, linked };
}

export function findSubject(curricula: readonly Curriculum[], subjectId: string) {
  for (const c of curricula) {
    const s = c.subjects.find((x) => x.subject_id === subjectId);
    if (s) return { curriculum: c, subject: s };
  }
  return undefined;
}

/** All content_ids linked anywhere in a curriculum (used by the validator). */
export function linkedContentIds(curriculum: Curriculum): string[] {
  const ids: string[] = [];
  for (const s of curriculum.subjects)
    walkNodes(s.nodes, (n) => ids.push(...(n.content_ids ?? []), ...(n.content_refs ?? []).map((r) => r.id)));
  return ids;
}
