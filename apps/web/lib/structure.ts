/** Samhita text structure on the server: summaries for the card levels and static params for their routes. */
import "server-only";
import {
  chapterState,
  divisionSummary,
  findDivision,
  findText,
  locateChapter,
  textSummary,
  type ChapterState,
  type SamhitaStructure,
  type StructureDivision,
} from "@aaptakosha/core";
import { chapterLinks, samhitaStructures } from "@aaptakosha/content";
import { content } from "@/lib/content";

export const structures: readonly SamhitaStructure[] = samhitaStructures;
export const has = (id: string) => content.has(id);

export const getText = (textId: string) => findText(structures, textId);
export const getDivision = (textId: string, divisionId: string) => findDivision(getText(textId), divisionId);
export const locate = (contentId: string) => locateChapter(structures, contentId);
export const summaryOfText = (t: SamhitaStructure) => textSummary(t, has, chapterLinks);
export const summaryOfDivision = (d: StructureDivision) => divisionSummary(d, has, chapterLinks);
export const stateOf = (c: StructureDivision["chapters"][number]): ChapterState => chapterState(c, has, chapterLinks);

export const isTextId = (id: string) => structures.some((t) => t.text_id === id);

/** /samhita/<text>/<division> */
export function divisionParams(): { id: string; page: string }[] {
  return structures.flatMap((t) => t.divisions.map((d) => ({ id: t.text_id, page: d.id })));
}

/** Chapter hubs exist for chapters with something to open (text, notes or practice). */
export function hubParams(): { id: string; page: string; chapter: string }[] {
  return structures.flatMap((t) =>
    t.divisions.flatMap((d) => d.chapters.filter((c) => stateOf(c).live).map((c) => ({ id: t.text_id, page: d.id, chapter: c.slug }))),
  );
}
