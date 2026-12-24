/** Samhita text structures (every Sthana/Khanda and chapter, written or not) and per-chapter study links. */
import type { ChapterLinksMap, SamhitaStructure } from "@aaptakosha/core";
import charaka from "../structure/charaka.json";
import sushruta from "../structure/sushruta.json";
import ashtangaHridaya from "../structure/ashtanga-hridaya.json";
import madhavaNidana from "../structure/madhava-nidana.json";
import sarangadhara from "../structure/sarangadhara.json";
import bhavaprakasha from "../structure/bhavaprakasha.json";
import tarkaSangraha from "../structure/tarka-sangraha.json";
import links from "./generated/chapter-links.json";

/** In display order (Brihattrayi, then Laghutrayi, then Bhavaprakasha, then the darshana primer). */
export const samhitaStructures = ([charaka, sushruta, ashtangaHridaya, madhavaNidana, sarangadhara, bhavaprakasha, tarkaSangraha] as unknown as SamhitaStructure[])
  .slice()
  .sort((a, b) => a.order - b.order);

export const chapterLinks = links as ChapterLinksMap;
