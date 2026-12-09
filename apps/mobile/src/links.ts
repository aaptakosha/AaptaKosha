/** Route + title helpers for registry entries (mirrors apps/web/lib/content.ts for the app's routes). */
import type { Href } from "expo-router";
import type { RegistryEntry } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { SITE_URL } from "./site";

export function titleOf(e: RegistryEntry | undefined): string {
  if (!e) return "";
  return e.title_hi ?? e.title ?? e.title_en ?? e.content_id;
}

/** Screen for a content entry (optionally scrolled to a verse), or undefined if it has none. */
export function hrefFor(e: RegistryEntry | undefined, verseId?: string): Href | undefined {
  if (!e) return undefined;
  switch (e.kind) {
    case "samhita_chapter":
      return { pathname: "/samhita/[id]", params: verseId ? { id: e.content_id, verse: verseId } : { id: e.content_id } };
    case "curriculum_chapter":
    case "study_note":
    case "study_module":
      return { pathname: "/study/[id]", params: { id: e.content_id } };
    case "assessment":
      return { pathname: "/practice/[id]", params: { id: e.content_id } };
    case "dravya_set":
      // A saved dravya ("<set>.<dravya>") opens its dossier.
      return verseId?.startsWith(`${e.content_id}.`) ? { pathname: "/dravya/[id]", params: { id: verseId.slice(e.content_id.length + 1) } } : "/dravya";
    case "flashcard_deck":
      return { pathname: "/flashcards", params: { deck: e.content_id } };
    default:
      return undefined;
  }
}

export function hrefForId(contentId: string, verseId?: string): Href | undefined {
  return hrefFor(content.entry(contentId), verseId);
}

/** The public website (privacy policy etc.). */
export const WEB_URL = SITE_URL;
