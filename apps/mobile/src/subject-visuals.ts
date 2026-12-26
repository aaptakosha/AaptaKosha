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
 * Four values per colour, all measured:
 *   tile          white monogram on it is 5.0:1 or better
 *   ink           the title on the light card, 6.5:1
 *   inkDark       the title on the dark card, 6.5:1
 *   inkDarkSoon   the title of a subject with nothing written yet: 4.6:1, so it reads quieter than a
 *                 live subject instead of louder
 */
export type SubjectColour = { name: string; tile: string; ink: string; inkDark: string; inkDarkSoon: string };

export const SUBJECT_COLOURS: Record<string, SubjectColour> = {
  "AyUG-SN-AI": { name: "teal", tile: "#0f7c75", ink: "#0c645f", inkDark: "#16b6ab", inkDarkSoon: "#438b86" },
  "AyUG-PV": { name: "azure", tile: "#1b74b4", ink: "#165d91", inkDark: "#51a8e5", inkDarkSoon: "#5484a7" },
  "AyUG-SA1": { name: "indigo", tile: "#6063d1", ink: "#4449c9", inkDark: "#989be1", inkDarkSoon: "#7a7bae" },
  "AyUG-RS": { name: "violet", tile: "#8858bf", ink: "#7140aa", inkDark: "#b393d6", inkDarkSoon: "#8c76a4" },
  "AyUG-KS": { name: "orchid", tile: "#b23cb2", ink: "#903090", inkDark: "#d683d5", inkDarkSoon: "#a26da2" },
  "AyUG-DG": { name: "rose", tile: "#c73672", ink: "#a02c5d", inkDark: "#de85aa", inkDarkSoon: "#a96e86" },
  "AyUG-RB": { name: "olive", tile: "#717422", ink: "#5b5d1b", inkDark: "#a3a630", inkDarkSoon: "#81824f" },
  "AyUG-RN": { name: "moss", tile: "#4f7b2f", ink: "#3f6325", inkDark: "#71b143", inkDarkSoon: "#6c875a" },
  "AyUG-AT": { name: "crimson", tile: "#c73c53", ink: "#a22f42", inkDark: "#dd8897", inkDarkSoon: "#a97079" },
  // cycling: Samhita Adhyayan-2 back to teal
  "AyUG-SA2": { name: "teal", tile: "#0f7c75", ink: "#0c645f", inkDark: "#16b6ab", inkDarkSoon: "#438b86" },
  "AyUG-SW": { name: "azure", tile: "#1b74b4", ink: "#165d91", inkDark: "#51a8e5", inkDarkSoon: "#5484a7" },
  "AyUG-KC": { name: "indigo", tile: "#6063d1", ink: "#4449c9", inkDark: "#989be1", inkDarkSoon: "#7a7bae" },
  "AyUG-PK": { name: "violet", tile: "#8858bf", ink: "#7140aa", inkDark: "#b393d6", inkDarkSoon: "#8c76a4" },
  "AyUG-ST": { name: "orchid", tile: "#b23cb2", ink: "#903090", inkDark: "#d683d5", inkDarkSoon: "#a26da2" },
  "AyUG-SL": { name: "rose", tile: "#c73672", ink: "#a02c5d", inkDark: "#de85aa", inkDarkSoon: "#a96e86" },
  "AyUG-PS": { name: "olive", tile: "#717422", ink: "#5b5d1b", inkDark: "#a3a630", inkDarkSoon: "#81824f" },
  "AyUG-KB": { name: "moss", tile: "#4f7b2f", ink: "#3f6325", inkDark: "#71b143", inkDarkSoon: "#6c875a" },
  "AyUG-SA3": { name: "crimson", tile: "#c73c53", ink: "#a22f42", inkDark: "#dd8897", inkDarkSoon: "#a97079" },
  "AyUG-EM": { name: "teal", tile: "#0f7c75", ink: "#0c645f", inkDark: "#16b6ab", inkDarkSoon: "#438b86" },
  "AyUG-RM": { name: "azure", tile: "#1b74b4", ink: "#165d91", inkDark: "#51a8e5", inkDarkSoon: "#5484a7" },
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

const FALLBACK: SubjectColour = { name: "crimson", tile: "#c73c53", ink: "#a22f42", inkDark: "#dd8897", inkDarkSoon: "#a97079" };

/**
 * Tile colour and the title colour that goes with it, for the current theme. A subject with nothing
 * written yet passes `soon`, which takes the quieter dark tint: an empty subject should read quieter
 * than one with content, not louder.
 */
export function subjectColour(subjectId: string | undefined, mode: "light" | "dark", soon = false) {
  const c = (subjectId && SUBJECT_COLOURS[subjectId]) || FALLBACK;
  return { tile: c.tile, ink: mode === "dark" ? (soon ? c.inkDarkSoon : c.inkDark) : c.ink };
}

export function subjectMonogram(subjectId: string | undefined, locale: "en" | "hi") {
  const m = (subjectId && SUBJECT_MONO[subjectId]) || undefined;
  if (m) return m[locale];
  // Unmapped subject: derive two letters from the id so a new subject still renders.
  const tail = (subjectId ?? "").replace(/^AyUG-/, "").replace(/-/g, "");
  return tail.slice(0, 2) || "·";
}
