/** Server-side helpers for the Dravya pages: compact card summaries for the grid and compare views. */
import "server-only";
import { cardChips, compareRows, dravyaFacets, searchText, type Dravya, type DravyaFacet, type DravyaSet } from "@aaptakosha/core";
import { content } from "./content";

export type DravyaSummary = {
  id: string;
  /** bookmark / anchor id: `${set}.${dravya}` */
  anchor: string;
  sa: string;
  hi: string;
  en: string;
  /** IAST transliteration of the Sanskrit name (the English-mode title) */
  iast?: string;
  latin: string;
  thumb?: string;
  order?: number;
  supplementary: boolean;
  /** chips with a "soon" flag; the client renders the localized "Coming soon" label */
  chips: { label: string; soon?: boolean }[];
  facets: Record<DravyaFacet, string[]>;
  search: string;
};

export async function dravyaSets(): Promise<DravyaSet[]> {
  return content.getMany("dravya_set");
}

export function summarize(set: DravyaSet, d: Dravya): DravyaSummary {
  return {
    id: d.dravya_id,
    anchor: `${set.content_id}.${d.dravya_id}`,
    sa: d.name_sa,
    hi: d.name_hi,
    en: d.name_en,
    iast: d.name_iast,
    latin: d.botanical_name,
    thumb: d.images?.[0]?.thumb,
    order: d.ncism_order,
    supplementary: d.syllabus === "supplementary",
    chips: cardChips(d, ""),
    facets: dravyaFacets(d),
    search: searchText(d),
  };
}

export type CompareItem = { id: string; sa: string; en: string; iast?: string; thumb?: string; rows: Record<string, string | undefined> };

/** Comparison data for every dravya (rows keyed by i18n key); the compare page picks 2–3 client-side. */
export function compareData(sets: readonly DravyaSet[]): CompareItem[] {
  return sets.flatMap((s) =>
    s.items.map((d) => ({
      id: d.dravya_id,
      sa: d.name_sa,
      en: d.name_en,
      iast: d.name_iast,
      thumb: d.images?.[0]?.thumb,
      rows: Object.fromEntries(compareRows([d]).map((r) => [r.key, r.values[0]])),
    })),
  );
}
