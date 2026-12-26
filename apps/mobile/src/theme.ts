/** Palette shared with the web redesign (apps/web/app/globals.css: patra, masi, neem, haridra, sindoor, nila, plum, ochre, sona). */
import type { PaletteKey } from "@aaptakosha/core";

export const colors = {
  paper: "#f6efdf", // patra: palm-leaf paper
  paperDeep: "#eadfc6",
  card: "#fbf7ec", // patra-light: raised surfaces
  ink: "#1e1b16", // masi
  muted: "#5f5a4c",
  line: "#e2d6bb",
  forest: "#1f5a43", // neem: primary
  forestSoft: "#e3eee6",
  turmeric: "#c8862a", // haridra: large text / icons only
  turmericText: "#8a5a13",
  turmericSoft: "#f8ead0",
  sindoor: "#b3412e",
  sindoorSoft: "#f8e3dc",
  nila: "#2e4a7d",
  nilaSoft: "#e2e8f3",
  plum: "#6b3b5a",
  plumSoft: "#efe2ea",
  ochre: "#9a6a1f",
  ochreText: "#7a4f10",
  ochreSoft: "#f3e6cd",
  sona: "#b8913f",
  ok: "#2f7d4f",
  okSoft: "#e2f1e6",
  bad: "#b3412e",
  badSoft: "#f8e3dc",
  sanskrit: "#3b2b12",
} as const;

/** Tile colours by palette key: strong (icon/edge), ink (text on soft) and soft (background). */
export const palette: Record<PaletteKey, { strong: string; ink: string; soft: string }> = {
  neem: { strong: colors.forest, ink: colors.forest, soft: colors.forestSoft },
  haridra: { strong: colors.turmeric, ink: colors.turmericText, soft: colors.turmericSoft },
  sindoor: { strong: colors.sindoor, ink: "#9c3524", soft: colors.sindoorSoft },
  nila: { strong: colors.nila, ink: colors.nila, soft: colors.nilaSoft },
  ochre: { strong: colors.ochre, ink: colors.ochreText, soft: colors.ochreSoft },
  plum: { strong: colors.plum, ink: colors.plum, soft: colors.plumSoft },
  sona: { strong: colors.sona, ink: colors.turmericText, soft: "#f4ecd9" },
  masi: { strong: colors.ink, ink: colors.ink, soft: colors.paperDeep },
};

/** Per-Samhita accent (library spines, reader header), same mapping as the website. */
const SAMHITA_ACCENT: Record<string, PaletteKey> = {
  charaka: "neem",
  sushruta: "sindoor",
  "ashtanga-hridaya": "nila",
  "madhava-nidana": "ochre",
  sarangadhara: "plum",
  bhavaprakasha: "haridra",
  "tarka-sangraha": "sona",
  "rasaratna-samucchaya": "masi",
  ashtangasangraha: "sona",
};
export function samhitaAccent(textId: string | undefined) {
  return palette[(textId && SAMHITA_ACCENT[textId]) || "neem"];
}

/** Short spine abbreviations, as on the website. */
export const SAMHITA_SHORT: Record<string, { hi: string; en: string }> = {
  charaka: { hi: "च.", en: "Ch." },
  sushruta: { hi: "सु.", en: "Su." },
  "ashtanga-hridaya": { hi: "अ.हृ.", en: "AH" },
  "madhava-nidana": { hi: "मा.नि.", en: "MN" },
  sarangadhara: { hi: "शा.", en: "Sha." },
  bhavaprakasha: { hi: "भा.प्र.", en: "BP" },
  "tarka-sangraha": { hi: "त.", en: "TS" },
  "rasaratna-samucchaya": { hi: "र.र.", en: "RRS" },
  ashtangasangraha: { hi: "अ.सं.", en: "AS" },
  // Classics with an introduction but no chapters yet: their one-line "coming" rows still carry a code.
  bhela: { hi: "भे.", en: "Bh." },
  kashyapa: { hi: "का.", en: "Ka." },
  yogaratnakara: { hi: "यो.र.", en: "YR" },
  bhaishajyaratnavali: { hi: "भै.र.", en: "BR" },
  chakradatta: { hi: "च.द.", en: "CD" },
  vangasena: { hi: "व.", en: "Va." },
  gadanigraha: { hi: "ग.नि.", en: "Gd." },
  sahasrayoga: { hi: "सह.", en: "Sah." },
  bhojanakutuhalam: { hi: "भो.कु.", en: "BK" },
  kshemakutuhalam: { hi: "क्षे.कु.", en: "KK" },
  basavarajeeyam: { hi: "वा.", en: "Ba." },
  rasamrita: { hi: "रा.", en: "RA" },
  rasatarangini: { hi: "र.त.", en: "RT" },
  rasendrasarasangraha: { hi: "रे.सा.सं.", en: "RSS" },
  siddhayogasangraha: { hi: "सि.यो.सं.", en: "SY" },
  ayurvedaprakasha: { hi: "आ.प्र.", en: "AP" },
  ayurvedasarasangraha: { hi: "आ.सा.सं.", en: "ASS" },
  ayurvedicformularyofindia: { hi: "ए.एफ.आई.", en: "AFI" },
  ayurvedicpharmacopoeiaofindia: { hi: "ए.पी.आई.", en: "API" },
};

export const radius = 14;
export const space = (n: number) => n * 4;
