/** Samhita text structures (every Sthana/Khanda and chapter, written or not) and per-chapter study links. */
import type { ChapterLinksMap, SamhitaStructure } from "@aaptakosha/core";
import { SAMHITA_STRUCTURES } from "./generated/structures";
import links from "./generated/chapter-links.json";

/** Every structure file in structure/, in display order. Adding a text is a JSON file, not a code change. */
export const samhitaStructures = SAMHITA_STRUCTURES as SamhitaStructure[];

export const chapterLinks = links as ChapterLinksMap;
