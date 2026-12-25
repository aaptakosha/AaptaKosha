/**
 * Static site-search index, built at build time from the content package and
 * served as small JSON files (/search-index/<part>) that only the /search page
 * loads. Titles are kept whole; shloka text and Hindi anuvad are truncated
 * snippets. Shlokas are split per Samhita so each file stays small.
 */
import "server-only";
import { searchSnippet, type CurriculumNode, type SearchItemType, type SiteSearchIndex, type SiteSearchItem, type VerseSearchIndex } from "@aaptakosha/core";
import { content, hrefFor, titleOf } from "./content";

export type SearchType = SearchItemType;
/** [type, title, subtitle, href] */
export type SiteItem = SiteSearchItem;
export type SiteIndex = SiteSearchIndex;
export type VerseIndex = VerseSearchIndex;

const SANSKRIT_SNIPPET = 90;
const ANUVAD_SNIPPET = 110;
const NOTE_KINDS = new Set(["study_note", "study_module", "curriculum_chapter"]);

export const snippet = searchSnippet;

/** Index parts: "site" plus one "verses-<text_id>" per Samhita. */
export function searchParts(): string[] {
  return ["site", ...content.samhitaLibrary().map((g) => `verses-${g.text_id}`)];
}

export async function buildSiteIndex(): Promise<SiteIndex> {
  const items: SiteItem[] = [];
  for (const g of content.samhitaLibrary()) {
    for (const e of g.chapters) {
      items.push(["chapter", e.title_hi ?? titleOf(e), [g.title.hi, e.chapter_no, e.title_en].filter(Boolean).join(" · "), `/samhita/${e.content_id}`]);
    }
  }
  const curricula = await content.getMany("curriculum");
  for (const c of curricula) {
    for (const s of c.subjects) {
      const href = `/curriculum/${c.year}/${s.subject_id}`;
      const name = s.name_hi ?? s.name_en;
      items.push(["subject", name, `${s.name_en} · ${s.subject_id} · Year ${c.year}`, href]);
      const walk = (nodes: CurriculumNode[]) => {
        for (const n of nodes) {
          if (n.name) items.push(["topic", n.name, [n.code, name].filter(Boolean).join(" · "), href]);
          if (n.children?.length) walk(n.children);
        }
      };
      walk(s.nodes);
    }
  }
  for (const set of await content.getMany("dravya_set")) {
    for (const d of set.items) {
      items.push(["dravya", d.name_sa, `${d.name_hi} · ${d.name_en} · ${d.botanical_name}${d.name_iast ? ` · ${d.name_iast}` : ""}`, `/dravya/${d.dravya_id}`]);
    }
  }
  for (const e of content.registry.entries) {
    if (!NOTE_KINDS.has(e.kind)) continue;
    const href = hrefFor(e);
    if (!href) continue;
    const title = titleOf(e);
    const alt = [e.title_en, e.title].filter((x) => x && x !== title);
    items.push(["note", title, alt.join(" · "), href]);
  }
  // Practice sets were not in the index at all: a student who read /practice/<id> in the address bar,
  // or remembers the paper and year, found nothing. Their slug comes in through the href.
  for (const e of content.registry.entries) {
    if (e.kind !== "assessment") continue;
    const title = titleOf(e);
    const alt = [e.title_en, ...(e.subject_ids ?? [])].filter((x): x is string => Boolean(x) && x !== title);
    items.push(["assessment", title, alt.join(" · "), `/practice/${e.content_id}`]);
  }
  return { items };
}

export async function buildVerseIndex(textId: string): Promise<VerseIndex | undefined> {
  const group = content.samhitaLibrary().find((g) => g.text_id === textId);
  if (!group) return undefined;
  const out: VerseIndex = { chapters: [], verses: [] };
  for (const e of group.chapters) {
    const ch = await content.get(e.content_id, "samhita_chapter");
    const ci = out.chapters.push([ch.content_id, `${group.title.hi} · ${ch.title_hi}`]) - 1;
    for (const v of ch.verses) {
      if (!v.sanskrit && !v.anuvad_hi) continue;
      out.verses.push([ci, v.verse_id, v.label ?? "", snippet(v.sanskrit, SANSKRIT_SNIPPET), snippet(v.anuvad_hi, ANUVAD_SNIPPET)]);
    }
  }
  return out;
}
