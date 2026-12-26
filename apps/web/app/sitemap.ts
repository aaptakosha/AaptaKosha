import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";
import { content } from "@/lib/content";
import { extraPartParams } from "@/lib/chapter-pages";
import { divisionParams, hubParams, structures } from "@/lib/structure";
import { aiapgetYears, assemblePapers, isPyqEntry } from "@aaptakosha/core";
import { curriculumYears } from "@/lib/curriculum";
import { notesBySubject } from "@/lib/notes";
import { samhitaPractice } from "@/lib/practice";

export const dynamic = "force-static";

const STUDY_KINDS = new Set(["study_note", "study_module", "curriculum_chapter"]);

/** Public, indexable pages only. Signed-in pages (bookmarks, progress), auth and /admin are left out. */
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  /**
   * No lastModified on purpose. Every entry used to carry the build clock, which is not when the page
   * changed: a single uniform value shared by every URL is one Google discounts, and a date that only
   * says "we deployed" is worse than no date. There is no per-page date in the content to emit - the
   * registry carries no date field - so the field is left out rather than faked.
   */
  const url = (path: string, priority = 0.6): MetadataRoute.Sitemap[number] => ({
    url: `${SITE_URL}${path}`,
    priority,
  });

  const staticPaths = ["/", "/samhita", "/curriculum", "/practice", "/flashcards", "/dravya", "/mock", "/about", "/roadmap", "/privacy", "/terms"];
  const years = await curriculumYears();
  const dravya = await content.getMany("dravya_set");
  /** Classics with no chapters in the library yet: /samhita/<text> serves their introduction note. */
  const introTexts = content.introNotesWithoutChapters().flatMap((e) => (e.text_id ? [e.text_id] : []));
  /** Official AIAPGET papers, served as timed tests at /practice/paper/<key>. */
  const papers = assemblePapers(await content.getMany("assessment", isPyqEntry));

  const all = [
    ...staticPaths.map((p) => url(p, p === "/" ? 1 : 0.8)),
    ...structures.map((t) => url(`/samhita/${t.text_id}`, 0.8)),
    ...introTexts.map((id) => url(`/samhita/${id}`, 0.6)),
    ...divisionParams().map((p) => url(`/samhita/${p.id}/${p.page}`, 0.7)),
    ...hubParams().map((p) => url(`/samhita/${p.id}/${p.page}/${p.chapter}`, 0.6)),
    ...content.list("samhita_chapter").map((e) => url(`/samhita/${e.content_id}`)),
    ...(await extraPartParams()).map((p) => url(`/samhita/${p.id}/${p.page}`, 0.5)),
    ...years.filter((y) => y.curriculum).map((y) => url(`/curriculum/${y.year}`, 0.7)),
    ...years.flatMap((y) => y.subjects.filter((s) => s.live).map((s) => url(`/curriculum/${y.year}/${s.subject.subject_id}`))),
    ...years.flatMap((y) => y.subjects.flatMap((s) => s.papers.flatMap((p) => p.units.filter((u) => u.live).map((u) => url(`/curriculum/${y.year}/${s.subject.subject_id}/${u.node.node_id}`, 0.5))))),
    ...["/practice/subjects", "/practice/samhita", "/practice/aiapget", "/notes"].map((p) => url(p, 0.7)),
    ...samhitaPractice().filter((t) => t.chapters).map((t) => url(`/practice/samhita/${t.text.text_id}`, 0.5)),
    ...aiapgetYears(content.list("assessment")).map((y) => url(`/practice/aiapget/${y.year}`, 0.5)),
    ...(await notesBySubject()).map((g) => url(`/notes/${g.subject}`, 0.5)),
    ...content.list("assessment").map((e) => url(`/practice/${e.content_id}`, 0.5)),
    ...content.practiceSubjects().map((s) => url(`/practice/subject/${s}`, 0.5)),
    ...content.registry.entries.filter((e) => STUDY_KINDS.has(e.kind)).map((e) => url(`/study/${e.content_id}`)),
    ...dravya.flatMap((s) => s.items.map((d) => url(`/dravya/${d.dravya_id}`, 0.5))),
    ...papers.map((p) => url(`/practice/paper/${p.key}`, 0.4)),
  ];

  /** One entry per URL, first wins: a path reachable by two rules is declared once. */
  return [...new Map(all.map((u) => [u.url, u])).values()];
}
