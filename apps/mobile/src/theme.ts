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
  /** The other-script line on a card (Devanagari under an English title, and the reverse). */
  sub: "#4a4436",
  /** Chevron on a card. */
  chev: "#c0b294",
  /** Dashed border of a "coming soon" card; a hairline at `line` disappears on the dark field. */
  soonLine: "#c9b998",
} as const;

/** The same keys as `colors`, each a plain colour string, so a second theme can supply its own. */
export type ThemeColors = { [K in keyof typeof colors]: string };

/**
 * Dark theme. Same keys as `colors`, so a screen reads tokens and never a literal. The field is a warm
 * near-black rather than grey so the paper feel survives; cards sit one step above it and the rule
 * between them stays visible. Accents are lifted versions of the light ones: a colour that works as ink
 * on cream is too dark to read on this field.
 */
export const darkColors: ThemeColors = {
  paper: "#17140f",
  paperDeep: "#2a251e",
  card: "#201c16",
  ink: "#f0e9da",
  muted: "#a9a191",
  line: "#35302a",
  forest: "#7fc9a6",
  forestSoft: "#1d2a23",
  turmeric: "#c8862a",
  turmericText: "#d8ab63",
  turmericSoft: "#2c2418",
  sindoor: "#cb4a35",
  sindoorSoft: "#2e1c17",
  nila: "#365793",
  nilaSoft: "#1b2333",
  plum: "#7f466b",
  plumSoft: "#2a1f26",
  ochre: "#9a6a1f",
  ochreText: "#d8ab63",
  ochreSoft: "#2c2418",
  sona: "#c9a75a",
  ok: "#6fbf8f",
  okSoft: "#1d2a23",
  bad: "#e08b7a",
  badSoft: "#2e1c17",
  sanskrit: "#e8dcc4",
  sub: "#c8bda6",
  chev: "#6b6255",
  soonLine: "#6b6255",
};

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

/** The same eight tiles for the dark theme: a tile light enough to sit on the card, ink light enough to read. */
export const paletteDark: Record<PaletteKey, { strong: string; ink: string; soft: string }> = {
  neem: { strong: "#277154", ink: "#3bac80", soft: "#1d2a23" },
  haridra: { strong: "#b3761f", ink: "#d8ab63", soft: "#2c2418" },
  sindoor: { strong: "#cb4a35", ink: "#db8173", soft: "#2e1c17" },
  nila: { strong: "#365793", ink: "#7d9bcf", soft: "#1b2333" },
  ochre: { strong: "#9a6a1f", ink: "#cd8d29", soft: "#2c2418" },
  plum: { strong: "#7f466b", ink: "#bf8aac", soft: "#2a1f26" },
  sona: { strong: "#a07c33", ink: "#cd8d29", soft: "#2c2418" },
  masi: { strong: "#3a352c", ink: "#d8d0bf", soft: "#2a251e" },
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
/** The palette key a text draws from, for callers that need the whole entry in the current theme. */
export function samhitaAccentKey(textId: string | undefined): PaletteKey {
  return (textId && SAMHITA_ACCENT[textId]) || "neem";
}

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
