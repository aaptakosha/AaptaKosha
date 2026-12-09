import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";
import { content } from "@/lib/content";
import { extraPartParams } from "@/lib/chapter-pages";
import { divisionParams, hubParams, structures } from "@/lib/structure";

export const dynamic = "force-static";

const STUDY_KINDS = new Set(["study_note", "study_module", "curriculum_chapter"]);

/** Public, indexable pages only. Signed-in pages (bookmarks, notes, progress), auth and /admin are left out. */
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const now = new Date();
  const url = (path: string, priority = 0.6): MetadataRoute.Sitemap[number] => ({
    url: `${SITE_URL}${path}`,
    lastModified: now,
    priority,
  });

  const staticPaths = ["/", "/samhita", "/curriculum", "/practice", "/flashcards", "/dravya", "/mock", "/search", "/roadmap", "/privacy", "/account/delete"];
  const curricula = await content.getMany("curriculum");
  const dravya = await content.getMany("dravya_set");

  return [
    ...staticPaths.map((p) => url(p, p === "/" ? 1 : 0.8)),
    ...structures.map((t) => url(`/samhita/${t.text_id}`, 0.8)),
    ...divisionParams().map((p) => url(`/samhita/${p.id}/${p.page}`, 0.7)),
    ...hubParams().map((p) => url(`/samhita/${p.id}/${p.page}/${p.chapter}`, 0.6)),
    ...content.list("samhita_chapter").map((e) => url(`/samhita/${e.content_id}`)),
    ...(await extraPartParams()).map((p) => url(`/samhita/${p.id}/${p.page}`, 0.5)),
    ...curricula.flatMap((c) => c.subjects.map((s) => url(`/curriculum/${c.year}/${s.subject_id}`))),
    ...content.list("assessment").map((e) => url(`/practice/${e.content_id}`, 0.5)),
    ...content.practiceSubjects().map((s) => url(`/practice/subject/${s}`, 0.5)),
    ...content.registry.entries.filter((e) => STUDY_KINDS.has(e.kind)).map((e) => url(`/study/${e.content_id}`)),
    ...dravya.flatMap((s) => s.items.map((d) => url(`/dravya/${d.dravya_id}`, 0.5))),
  ];
}
