/** Server-side content access (runs at build time for static pages). */
import "server-only";
import { content, registry } from "@aaptakosha/content";
import type { RegistryEntry } from "@aaptakosha/core";

export { content, registry };

export function titleOf(e: RegistryEntry | undefined): string {
  if (!e) return "";
  return e.title_hi ?? e.title ?? e.title_en ?? e.content_id;
}

/** Route for a content entry, or undefined if it has no page of its own. */
export function hrefFor(e: RegistryEntry): string | undefined {
  switch (e.kind) {
    case "samhita_chapter":
      return `/samhita/${e.content_id}`;
    case "curriculum_chapter":
    case "study_note":
    case "study_module":
      return `/study/${e.content_id}`;
    case "assessment":
      return `/practice/${e.content_id}`;
    case "dravya_set":
      return "/dravya";
    case "flashcard_deck":
      return `/flashcards?deck=${e.content_id}`;
    default:
      return undefined;
  }
}

/** Compact {content_id → title, href} map for client pages (bookmarks, notes, progress). */
export function contentIndex(): Record<string, { title: string; href?: string; kind: string }> {
  return Object.fromEntries(
    registry.entries.map((e) => [e.content_id, { title: titleOf(e), href: hrefFor(e), kind: e.kind }]),
  );
}
