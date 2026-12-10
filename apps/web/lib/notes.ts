import "server-only";
import { groupBySubject } from "@aaptakosha/core";
import { content } from "./content";
import { subjectOrder } from "./subjects";

/** Study notes, modules and NCISM chapter guides grouped by subject (curriculum order). */
export async function notesBySubject() {
  const all = [...content.list("study_note"), ...content.list("study_module"), ...content.list("curriculum_chapter")];
  return groupBySubject(all, (e) => e.subject_ids?.[0], await subjectOrder()).filter((g) => g.subject !== "other");
}
