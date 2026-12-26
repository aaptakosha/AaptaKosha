/**
 * One token set for both colour schemes, mirroring apps/web/app/globals.css (branch site/dark-mode-20261226).
 *
 * Every colour is defined once per scheme in LIGHT and DARK, and screens read the tokens through
 * `useColors()` / `themed(...)` — never a per-screen dark override. The palette is the same warm
 * near-black paper (rgb(23, 20, 15)), cream ink, sage green and the same accent hues as the website.
 *
 * The scheme follows the device by default; the appearance control in Me pins light or dark and the
 * choice is remembered on the device (AsyncStorage), the same three states as the website's switch.
 */
import AsyncStorage from "@react-native-async-storage/async-storage";
import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { useColorScheme } from "react-native";
import type { PaletteKey } from "@aaptakosha/core";

export type Scheme = "light" | "dark";
/** follow the device, light, dark — the same three states as the website's appearance switch. */
export type ThemeChoice = "system" | "light" | "dark";

export type Colors = {
  /** page paper */
  paper: string;
  /** leaf bands, inactive rings, placeholder blocks */
  paperDeep: string;
  /** raised surfaces: cards, sheets */
  card: string;
  /** body ink */
  ink: string;
  muted: string;
  mutedStrong: string;
  line: string;
  lineStrong: string;
  /** neem green as text and as a border */
  forest: string;
  /** neem green as a fill; carries onForest */
  forestFill: string;
  onForest: string;
  forestSoft: string;
  turmeric: string;
  turmericText: string;
  turmericSoft: string;
  turmericFill: string;
  onTurmeric: string;
  sindoor: string;
  sindoorText: string;
  sindoorSoft: string;
  sindoorFill: string;
  onSindoor: string;
  nila: string;
  nilaFill: string;
  nilaSoft: string;
  plum: string;
  plumFill: string;
  plumSoft: string;
  ochre: string;
  ochreText: string;
  ochreFill: string;
  ochreSoft: string;
  sona: string;
  sonaFill: string;
  sonaSoft: string;
  /** the rasaratna "lamp-black" accent as a fill */
  masiFill: string;
  ok: string;
  okText: string;
  okSoft: string;
  okFill: string;
  onOk: string;
  bad: string;
  badText: string;
  badSoft: string;
  badFill: string;
  onBad: string;
  teal: string;
  tealText: string;
  tealSoft: string;
  /** Devanagari body text */
  sanskrit: string;
  /** text inputs, quiz options, flashcard faces */
  fieldBg: string;
  /** study-note ==highlight== */
  markBg: string;
  disabledInk: string;
  /** text on a per-Samhita accent fill */
  onAccent: string;
  /** shadow colour; opacity stays in each style */
  shadow: string;
  /** modal / sheet backdrop */
  overlay: string;
  /** chip over a photo (dravya number) */
  chipOnPhoto: string;
  /** the note-image lightbox is a dark plate in both schemes */
  lightboxBg: string;
  lightboxInk: string;
  lightboxLine: string;
  lightboxMuted: string;
  lightboxClose: string;
  /** reader's neem paper tint: page, raised surface and rules */
  readerNeemBg: string;
  neemTintCard: string;
  neemTintLine: string;
  neemTintSoft: string;
};

/** Light: the palette the app has always painted (identical to the website's light side). */
export const LIGHT: Colors = {
  paper: "#f6efdf",
  paperDeep: "#eadfc6",
  card: "#fbf7ec",
  ink: "#1e1b16",
  muted: "#5f5a4c",
  mutedStrong: "#4f4a3d",
  line: "#e2d6bb",
  lineStrong: "#cdb98d",
  forest: "#1f5a43",
  forestFill: "#1f5a43",
  onForest: "#ffffff",
  forestSoft: "#e3eee6",
  turmeric: "#c8862a",
  turmericText: "#8a5a13",
  turmericSoft: "#f8ead0",
  turmericFill: "#8a5a13",
  onTurmeric: "#ffffff",
  sindoor: "#b3412e",
  sindoorText: "#8e3423",
  sindoorSoft: "#f8e3dc",
  sindoorFill: "#b3412e",
  onSindoor: "#ffffff",
  nila: "#2e4a7d",
  nilaFill: "#2e4a7d",
  nilaSoft: "#e2e8f3",
  plum: "#6b3b5a",
  plumFill: "#6b3b5a",
  plumSoft: "#efe2ea",
  ochre: "#9a6a1f",
  ochreText: "#7a4f10",
  ochreFill: "#9a6a1f",
  ochreSoft: "#f3e6cd",
  sona: "#b8913f",
  sonaFill: "#8f6a1c",
  sonaSoft: "#f4ecd9",
  masiFill: "#1e1b16",
  ok: "#2b7448",
  okText: "#1f5a37",
  okSoft: "#e2f1e6",
  okFill: "#35795a",
  onOk: "#ffffff",
  bad: "#b3412e",
  badText: "#8e3423",
  badSoft: "#f8e3dc",
  badFill: "#b3412e",
  onBad: "#ffffff",
  teal: "#1f8a86",
  tealText: "#146663",
  tealSoft: "#e2f4f3",
  sanskrit: "#3b2b12",
  fieldBg: "#ffffff",
  markBg: "#fdeeb0",
  disabledInk: "#8d8572",
  onAccent: "#ffffff",
  shadow: "#3c2d0f",
  overlay: "rgba(31, 42, 36, 0.45)",
  chipOnPhoto: "rgba(251, 247, 236, 0.92)",
  lightboxBg: "#0d0c0a",
  lightboxInk: "#f6efdf",
  lightboxLine: "#4a453c",
  lightboxMuted: "#cfc6b0",
  lightboxClose: "#1f5a43",
  readerNeemBg: "#edf4ef",
  neemTintCard: "#f7fbf8",
  neemTintLine: "#cfe0d5",
  neemTintSoft: "#dcebe1",
};

/** Dark: the website's dark side — warm near-black paper at rgb(23, 20, 15), cream ink, sage, same accents. */
export const DARK: Colors = {
  paper: "#17140f",
  paperDeep: "#241f18",
  card: "#201c16",
  ink: "#efe7d6",
  muted: "#b6ab96",
  mutedStrong: "#cfc5b1",
  line: "#3a332a",
  lineStrong: "#4d4436",
  forest: "#8ecfb0",
  forestFill: "#2c6f52",
  onForest: "#f7f4ea",
  forestSoft: "#1d2a23",
  turmeric: "#cf9a4e",
  turmericText: "#e2b977",
  turmericSoft: "#2e2416",
  turmericFill: "#8f5f18",
  onTurmeric: "#fdf6e8",
  sindoor: "#e08a76",
  sindoorText: "#f0a48f",
  sindoorSoft: "#36211c",
  sindoorFill: "#a4402d",
  onSindoor: "#fbeee9",
  nila: "#9db8e8",
  nilaFill: "#3a5c95",
  nilaSoft: "#1e2636",
  plum: "#c79ab5",
  plumFill: "#7b4468",
  plumSoft: "#2c2027",
  ochre: "#c08a3c",
  ochreText: "#dcae62",
  ochreFill: "#8f6520",
  ochreSoft: "#2c2315",
  sona: "#d3ae63",
  sonaFill: "#7f5f26",
  sonaSoft: "#2b2417",
  masiFill: "#6b6353",
  ok: "#7cc79a",
  okText: "#96d9ae",
  okSoft: "#17291f",
  okFill: "#2f7a5b",
  onOk: "#f7f4ea",
  bad: "#e08a76",
  badText: "#f0a48f",
  badSoft: "#36211c",
  badFill: "#a4402d",
  onBad: "#fbeee9",
  teal: "#63c2bd",
  tealText: "#8ed4d0",
  tealSoft: "#162b2a",
  sanskrit: "#f0d9a8",
  fieldBg: "#12100c",
  markBg: "#4a3d12",
  disabledInk: "#8a8171",
  onAccent: "#f7f3e7",
  shadow: "#000000",
  overlay: "rgba(0, 0, 0, 0.66)",
  chipOnPhoto: "rgba(23, 20, 15, 0.86)",
  lightboxBg: "#0d0c0a",
  lightboxInk: "#f6efdf",
  lightboxLine: "#4a453c",
  lightboxMuted: "#cfc6b0",
  lightboxClose: "#1f5a43",
  readerNeemBg: "#1b2a22",
  neemTintCard: "#213329",
  neemTintLine: "#2f463a",
  neemTintSoft: "#26382e",
};

export const PALETTE: Record<Scheme, Colors> = { light: LIGHT, dark: DARK };

/** Tile colours by palette key: strong (icon/edge fill), ink (text on the soft tint) and soft (background). */
export type Tone = { strong: string; ink: string; soft: string };

export function paletteFor(c: Colors): Record<PaletteKey, Tone> {
  return {
    neem: { strong: c.forestFill, ink: c.forest, soft: c.forestSoft },
    haridra: { strong: c.turmericFill, ink: c.turmericText, soft: c.turmericSoft },
    sindoor: { strong: c.sindoorFill, ink: c.sindoorText, soft: c.sindoorSoft },
    nila: { strong: c.nilaFill, ink: c.nila, soft: c.nilaSoft },
    ochre: { strong: c.ochreFill, ink: c.ochreText, soft: c.ochreSoft },
    plum: { strong: c.plumFill, ink: c.plum, soft: c.plumSoft },
    sona: { strong: c.sonaFill, ink: c.turmericText, soft: c.sonaSoft },
    masi: { strong: c.masiFill, ink: c.ink, soft: c.paperDeep },
  };
}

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
export function samhitaAccent(c: Colors, textId: string | undefined): Tone {
  return paletteFor(c)[(textId && SAMHITA_ACCENT[textId]) || "neem"];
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

/** Where the appearance choice lives on the device (the website keeps the same key in localStorage). */
export const THEME_KEY = "aaptakosha:theme";

type ThemeCtx = {
  /** False until the stored choice has been read, so the first frame can be a themed blank. */
  ready: boolean;
  choice: ThemeChoice;
  setChoice: (c: ThemeChoice) => void;
  /** the scheme actually in force, after the device and the saved choice are combined */
  scheme: Scheme;
  colors: Colors;
};

const ThemeContext = createContext<ThemeCtx | null>(null);

export function ThemeProvider({ children }: { children: ReactNode }) {
  const device = useColorScheme();
  const [choice, setChoiceState] = useState<ThemeChoice>("system");
  const [ready, setReady] = useState(false);

  useEffect(() => {
    let alive = true;
    AsyncStorage.getItem(THEME_KEY)
      .then((v) => {
        if (alive && (v === "light" || v === "dark" || v === "system")) setChoiceState(v);
      })
      .catch(() => undefined)
      .finally(() => {
        if (alive) setReady(true);
      });
    return () => {
      alive = false;
    };
  }, []);

  const setChoice = useCallback((c: ThemeChoice) => {
    setChoiceState(c);
    void AsyncStorage.setItem(THEME_KEY, c).catch(() => undefined);
  }, []);

  const scheme: Scheme = choice === "system" ? (device === "dark" ? "dark" : "light") : choice;
  const value = useMemo<ThemeCtx>(() => ({ ready, choice, setChoice, scheme, colors: PALETTE[scheme] }), [ready, choice, setChoice, scheme]);
  return <ThemeContext.Provider value={value}>{children}</ThemeContext.Provider>;
}

export function useTheme(): ThemeCtx {
  const ctx = useContext(ThemeContext);
  if (!ctx) throw new Error("useTheme must be used inside ThemeProvider");
  return ctx;
}

/** The tokens for the scheme in force. Call this inside a component, then read `colors.ink` etc. */
export function useColors(): Colors {
  return useTheme().colors;
}

export function useScheme(): Scheme {
  return useTheme().scheme;
}

/**
 * Turns a StyleSheet factory into a hook: `const useStyles = themed((colors) => StyleSheet.create({...}))`,
 * then `const styles = useStyles()` inside a component. One sheet per scheme, built once and reused.
 */
export function themed<T>(factory: (colors: Colors) => T) {
  const cache = new Map<Scheme, T>();
  return function useThemedStyles(): T {
    const scheme = useScheme();
    const hit = cache.get(scheme);
    if (hit !== undefined) return hit;
    const made = factory(PALETTE[scheme]);
    cache.set(scheme, made);
    return made;
  };
}
