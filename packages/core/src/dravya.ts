/**
 * Dravya helpers shared by web and Android: the facet values a card exposes to filters, the chips a
 * grid card shows, filtering, and the comparison rows. Pure functions over the content data.
 */
import type { Dravya, DravyaSet } from "./schema";

export const DRAVYA_FACETS = ["rasa", "guna", "virya", "vipaka", "dosha", "gana", "part", "syllabus"] as const;
export type DravyaFacet = (typeof DRAVYA_FACETS)[number];
export type DravyaFilter = Partial<Record<DravyaFacet, string>>;

const DOSHA_SA = { vata: "वात", pitta: "पित्त", kapha: "कफ" } as const;
const EFFECT_SA = { shamaka: "शामक", vardhaka: "वर्धक" } as const;

/** "अम्ल (प्रधान)" → "अम्ल"; "शीत (भावप्रकाश) · उष्ण (API)" → ["शीत", "उष्ण"]. */
export function baseTerms(value: string | readonly string[] | undefined): string[] {
  if (!value) return [];
  const list = typeof value === "string" ? value.split("·") : value.flatMap((v) => v.split("·"));
  const out = list.map((v) => v.replace(/\s*\(.*?\)\s*/g, " ").trim()).filter(Boolean);
  return [...new Set(out)];
}

/** Dosha facet values, e.g. "वातशामक", "पित्तवर्धक". */
export function doshaTerms(d: Dravya): string[] {
  if (!d.dosha) return [];
  return (Object.keys(DOSHA_SA) as (keyof typeof DOSHA_SA)[])
    .filter((k) => d.dosha?.[k])
    .map((k) => `${DOSHA_SA[k]}${EFFECT_SA[d.dosha![k]!]}`);
}

/** Gana facet values, prefixed by authority: "च · शोथहर", "सु · त्रिफला". */
export function ganaTerms(d: Dravya): string[] {
  return [...(d.gana?.charaka ?? []).map((g) => `च · ${g}`), ...(d.gana?.sushruta ?? []).map((g) => `सु · ${g}`)];
}

export function syllabusTerm(d: Dravya): string {
  return d.syllabus === "ncism_97" ? "NCISM 97" : d.syllabus === "supplementary" ? "Supplementary" : "Other";
}

/** Every facet value of one dravya. */
export function dravyaFacets(d: Dravya): Record<DravyaFacet, string[]> {
  return {
    rasa: baseTerms(d.rasa),
    guna: baseTerms(d.guna),
    virya: baseTerms(d.virya),
    vipaka: baseTerms(d.vipaka),
    dosha: doshaTerms(d),
    gana: ganaTerms(d),
    part: baseTerms(d.useful_part),
    syllabus: [syllabusTerm(d)],
  };
}

const ORDER: Partial<Record<DravyaFacet, string[]>> = {
  rasa: ["मधुर", "अम्ल", "लवण", "कटु", "तिक्त", "कषाय"],
  virya: ["उष्ण", "शीत"],
  vipaka: ["मधुर", "अम्ल", "कटु"],
  syllabus: ["NCISM 97", "Supplementary", "Other"],
};

/** Options for each filter, with counts; classical order where there is one, else by frequency. */
export function facetOptions(items: readonly Dravya[]): Record<DravyaFacet, { value: string; count: number }[]> {
  const out = {} as Record<DravyaFacet, { value: string; count: number }[]>;
  for (const f of DRAVYA_FACETS) {
    const counts = new Map<string, number>();
    for (const d of items) for (const v of dravyaFacets(d)[f]) counts.set(v, (counts.get(v) ?? 0) + 1);
    const order = ORDER[f];
    out[f] = [...counts]
      .map(([value, count]) => ({ value, count }))
      .sort((a, b) => {
        const ia = order ? order.indexOf(a.value) : -1;
        const ib = order ? order.indexOf(b.value) : -1;
        if (ia !== -1 || ib !== -1) return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib);
        return b.count - a.count || a.value.localeCompare(b.value);
      });
  }
  return out;
}

/** True when the dravya matches every chosen facet value (one value per facet). */
export function matchesFilter(facets: Record<DravyaFacet, string[]>, filter: DravyaFilter): boolean {
  for (const f of DRAVYA_FACETS) {
    const want = filter[f];
    if (want && !facets[f].includes(want)) return false;
  }
  return true;
}

/** Lower-cased text a search box matches against (names in every script, botanical name, family). */
export function searchText(d: Dravya): string {
  return [d.name_sa, d.name_hi, d.name_en, d.name_iast, d.botanical_name, d.family, d.dravya_id, ...(d.paryaya ?? [])]
    .filter(Boolean)
    .join(" ")
    .toLowerCase();
}

export type DravyaChip = { label: string; soon?: boolean };

/**
 * Up to three chips for a grid card: rasa, virya, vipaka. A missing value becomes one greyed
 * "Coming soon" chip (never a guess).
 */
export function cardChips(d: Dravya, soonLabel: string): DravyaChip[] {
  const chips: DravyaChip[] = [];
  const rasa = baseTerms(d.rasa);
  if (rasa.length) chips.push({ label: rasa.slice(0, 3).join(" · ") });
  if (d.virya) chips.push({ label: `${baseTerms(d.virya).join("/")} वीर्य` });
  if (d.vipaka) chips.push({ label: `${baseTerms(d.vipaka).join("/")} विपाक` });
  if (chips.length < 3) chips.push({ label: soonLabel, soon: true });
  return chips.slice(0, 3);
}

/** Rows for the side-by-side comparison: label key, then one value per dravya (undefined = missing). */
export type CompareRow = { key: string; values: (string | undefined)[] };

export function compareRows(items: readonly Dravya[]): CompareRow[] {
  const join = (v: readonly string[] | undefined, sep = ", ") => (v && v.length ? v.join(sep) : undefined);
  const rows: [string, (d: Dravya) => string | undefined][] = [
    ["botanical_name", (d) => d.botanical_name + (d.family ? ` · ${d.family}` : "")],
    ["rasa", (d) => join(d.rasa)],
    ["guna", (d) => join(d.guna)],
    ["virya", (d) => d.virya],
    ["vipaka", (d) => d.vipaka],
    ["prabhava", (d) => join(d.prabhava)],
    ["karma", (d) => join(d.karma)],
    ["dosha_karma", (d) => d.dosha_karma],
    ["useful_part", (d) => join(d.useful_part)],
    ["gana", (d) => join(ganaTerms(d), "; ")],
    ["paryaya", (d) => join(d.paryaya)],
    ["matra", (d) => join(d.matra, "; ")],
    ["kalpa", (d) => join(d.kalpa)],
  ];
  return rows.map(([key, get]) => ({ key, values: items.map(get) }));
}

/** Find dravya by id across sets (first match wins). */
export function findDravya(sets: readonly DravyaSet[], id: string): { set: DravyaSet; dravya: Dravya } | undefined {
  for (const set of sets) {
    const dravya = set.items.find((d) => d.dravya_id === id);
    if (dravya) return { set, dravya };
  }
  return undefined;
}

/** Parse "a,b,c" from a URL into known ids, de-duplicated, at most `max`. */
export function parseDravyaIds(raw: string | null | undefined, known: ReadonlySet<string>, max = Infinity): string[] {
  const ids = (raw ?? "").split(",").map((s) => s.trim()).filter((s) => known.has(s));
  return [...new Set(ids)].slice(0, max);
}

export const COMPARE_MAX = 3;
