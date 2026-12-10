import { groupBySubject } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";

const ORDER = ["AyUG-SN-AI", "AyUG-PV", "AyUG-SA1", "AyUG-RS", "AyUG-KS", "AyUG-RB", "AyUG-AT", "AyUG-SA2", "AyUG-DG", "AyUG-RN", "AyUG-SW"];

/** Study notes, modules and NCISM chapter guides grouped by subject (same grouping as the web /notes). */
export const notesBySubject = groupBySubject(
  [...content.list("study_note"), ...content.list("study_module"), ...content.list("curriculum_chapter")],
  (e) => e.subject_ids?.[0],
  ORDER,
).filter((g) => g.subject !== "other");
