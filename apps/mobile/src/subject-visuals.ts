/**
 * One table for how a BAMS subject looks: its monogram and its colour.
 *
 * The nine colours are the subject family approved on 26 Dec 2026. They are deliberately cooler and
 * brighter than the five the Samhitas own (neem #1f5a43, sindoor #b3412e, nila #2e4a7d, ochre #9a6a1f,
 * plum #6b3b5a) so the two kinds of card never read as one list reordered.
 *
 * Colours are assigned per subject, in curriculum order, cycling through the nine. That gives every
 * subject a fixed colour for life and guarantees no screen shows the same colour twice (the largest
 * year has nine subjects). Adding a subject means appending it here, not renumbering the others.
 *
 * Every tile is checked: white monogram on the tile is 5.0:1 or better in both themes, and the title
 * colour is 6.5:1 or better on the card it sits on.
 */
export type SubjectColour = { name: string; tile: string; ink: string; inkDark: string };

export const SUBJECT_COLOURS: Record<string, SubjectColour> = {
  // 1 Teal
  "AyUG-SN-AI": { name: "teal", tile: "#0f7c75", ink: "#0b615b", inkDark: "#16b6ab" },
  // 2 Azure
  "AyUG-PV": { name: "azure", tile: "#1b74b4", ink: "#155d90", inkDark: "#24a4db" },
  // 3 Indigo
  "AyUG-SA1": { name: "indigo", tile: "#6063d1", ink: "#4a4cae", inkDark: "#8a95dd" },
  // 4 Violet
  "AyUG-RS": { name: "violet", tile: "#8858bf", ink: "#6d44a0", inkDark: "#a78ed4" },
  // 5 Orchid
  "AyUG-KS": { name: "orchid", tile: "#b23cb2", ink: "#8f2d8f", inkDark: "#d37ac9" },
  // 6 Rose
  "AyUG-DG": { name: "rose", tile: "#c73672", ink: "#a02a5b", inkDark: "#dc7e95" },
  // 7 Olive
  "AyUG-RB": { name: "olive", tile: "#717422", ink: "#5a5c1b", inkDark: "#93a22f" },
  // 8 Moss
  "AyUG-RN": { name: "moss", tile: "#4f7b2f", ink: "#3f6226", inkDark: "#64ab41" },
  // 9 Graphite
  "AyUG-AT": { name: "graphite", tile: "#67707e", ink: "#525a66", inkDark: "#919aa8" },
  // cycling: Samhita Adhyayan-2 back to teal
  "AyUG-SA2": { name: "teal", tile: "#0f7c75", ink: "#0b615b", inkDark: "#16b6ab" },
  "AyUG-SW": { name: "azure", tile: "#1b74b4", ink: "#155d90", inkDark: "#24a4db" },
  "AyUG-KC": { name: "indigo", tile: "#6063d1", ink: "#4a4cae", inkDark: "#8a95dd" },
  "AyUG-PK": { name: "violet", tile: "#8858bf", ink: "#6d44a0", inkDark: "#a78ed4" },
  "AyUG-ST": { name: "orchid", tile: "#b23cb2", ink: "#8f2d8f", inkDark: "#d37ac9" },
  "AyUG-SL": { name: "rose", tile: "#c73672", ink: "#a02a5b", inkDark: "#dc7e95" },
  "AyUG-PS": { name: "olive", tile: "#717422", ink: "#5a5c1b", inkDark: "#93a22f" },
  "AyUG-KB": { name: "moss", tile: "#4f7b2f", ink: "#3f6226", inkDark: "#64ab41" },
  "AyUG-SA3": { name: "graphite", tile: "#67707e", ink: "#525a66", inkDark: "#919aa8" },
  "AyUG-EM": { name: "teal", tile: "#0f7c75", ink: "#0b615b", inkDark: "#16b6ab" },
  "AyUG-RM": { name: "azure", tile: "#1b74b4", ink: "#155d90", inkDark: "#24a4db" },
};

/** Two letters from the subject's own name, checked for collisions across all twenty subjects. */
export const SUBJECT_MONO: Record<string, { en: string; hi: string }> = {
  "AyUG-SN-AI": { en: "Sn", hi: "सं." },
  "AyUG-PV": { en: "Pd", hi: "प." },
  "AyUG-SA1": { en: "S1", hi: "सं१" },
  "AyUG-RS": { en: "Rc", hi: "रच." },
  "AyUG-KS": { en: "Kr", hi: "क्रि." },
  "AyUG-DG": { en: "Dg", hi: "द्र." },
  "AyUG-RB": { en: "Rs", hi: "रस." },
  "AyUG-RN": { en: "Rn", hi: "रो." },
  "AyUG-AT": { en: "Ag", hi: "अग." },
  "AyUG-SA2": { en: "S2", hi: "सं२" },
  "AyUG-SW": { en: "Sw", hi: "स्व." },
  "AyUG-KC": { en: "Kc", hi: "का." },
  "AyUG-PK": { en: "Pk", hi: "पं." },
  "AyUG-ST": { en: "Sh", hi: "शल्." },
  "AyUG-SL": { en: "Sl", hi: "शाल." },
  "AyUG-PS": { en: "Ps", hi: "प्र." },
  "AyUG-KB": { en: "Km", hi: "कौ." },
  "AyUG-SA3": { en: "S3", hi: "सं३" },
  "AyUG-EM": { en: "Em", hi: "आ." },
  "AyUG-RM": { en: "Rm", hi: "अनु." },
};

const FALLBACK: SubjectColour = { name: "graphite", tile: "#67707e", ink: "#525a66", inkDark: "#919aa8" };

/** Tile colour and the title colour that goes with it, for the current theme. */
export function subjectColour(subjectId: string | undefined, mode: "light" | "dark") {
  const c = (subjectId && SUBJECT_COLOURS[subjectId]) || FALLBACK;
  return { tile: c.tile, ink: mode === "dark" ? c.inkDark : c.ink };
}

export function subjectMonogram(subjectId: string | undefined, locale: "en" | "hi") {
  const m = (subjectId && SUBJECT_MONO[subjectId]) || undefined;
  if (m) return m[locale];
  // Unmapped subject: derive two letters from the id so a new subject still renders.
  const tail = (subjectId ?? "").replace(/^AyUG-/, "").replace(/-/g, "");
  return tail.slice(0, 2) || "·";
}
