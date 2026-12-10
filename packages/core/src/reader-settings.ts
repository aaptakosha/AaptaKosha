/**
 * Reading settings for the samhita reader, shared by the website (localStorage + CSS variables)
 * and the Android app (AsyncStorage + styles): layer depth, shloka / Hindi text size, line spacing
 * and paper tint. One parser so both clients clamp and default the same way.
 */
export const READER_KEY = "aaptakosha:reader";
/** Layer depth, in the fixed study order: श्लोक → + हिन्दी अनुवाद → + व्याख्या → + टीका. */
export const LAYERS = ["shloka", "anuvad", "vyakhya", "tika"] as const;
export type Layer = (typeof LAYERS)[number];
export const TINTS = ["patra", "neem", "night"] as const;
export type Tint = (typeof TINTS)[number];
export type ReaderSettings = { layer: Layer; shloka: number; hindi: number; lh: number; tint: Tint };
export const READER_DEFAULTS: ReaderSettings = { layer: "vyakhya", shloka: 22, hindi: 18, lh: 1.9, tint: "patra" };
/** Slider ranges (px for sizes, a multiplier for line spacing). */
export const READER_RANGES = { shloka: [16, 30, 1], hindi: [15, 24, 1], lh: [1.5, 2.4, 0.1] } as const;

const clamp = (n: unknown, lo: number, hi: number, d: number) => (typeof n === "number" && Number.isFinite(n) ? Math.min(hi, Math.max(lo, n)) : d);

/** Parse saved settings (JSON string or object); anything missing or out of range falls back to the default. */
export function parseReaderSettings(raw: unknown): ReaderSettings {
  let parsed: unknown;
  try {
    parsed = typeof raw === "string" ? JSON.parse(raw) : raw;
  } catch {
    parsed = undefined;
  }
  const s = (parsed && typeof parsed === "object" ? parsed : {}) as Partial<ReaderSettings>;
  const r = READER_RANGES;
  return {
    layer: LAYERS.includes(s.layer as Layer) ? (s.layer as Layer) : READER_DEFAULTS.layer,
    shloka: clamp(s.shloka, r.shloka[0], r.shloka[1], READER_DEFAULTS.shloka),
    hindi: clamp(s.hindi, r.hindi[0], r.hindi[1], READER_DEFAULTS.hindi),
    lh: clamp(s.lh, r.lh[0], r.lh[1], READER_DEFAULTS.lh),
    tint: TINTS.includes(s.tint as Tint) ? (s.tint as Tint) : READER_DEFAULTS.tint,
  };
}

/** The deepest layer actually shown: a saved depth may not exist in this chapter (e.g. no व्याख्या). */
export function effectiveLayer(chosen: Layer, available: Record<Layer, boolean>): Layer {
  const max = LAYERS.indexOf(chosen);
  return LAYERS.reduce<Layer>((acc, l, i) => (i <= max && available[l] ? l : acc), "shloka");
}

/** Whether a layer is visible at the chosen depth (श्लोक always is). */
export function showsLayer(chosen: Layer, layer: Layer): boolean {
  return LAYERS.indexOf(layer) <= LAYERS.indexOf(chosen);
}

/** Which layers a chapter has at all (for disabling layer buttons). */
export function availableLayers(ch: { verses: readonly { anuvad_hi?: string; bhavartha_hi?: string; vyakhya_hi?: string; vyakhya_en?: string; tika?: readonly unknown[] }[]; tika_blocks?: readonly unknown[] }): Record<Layer, boolean> {
  return {
    shloka: true,
    anuvad: ch.verses.some((v) => v.anuvad_hi),
    vyakhya: ch.verses.some((v) => v.vyakhya_hi || v.vyakhya_en),
    tika: ch.verses.some((v) => v.tika?.length) || Boolean(ch.tika_blocks?.length),
  };
}
