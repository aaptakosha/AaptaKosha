/**
 * Group membership for the Samhita library. One place, in display order: a text's group and its
 * position inside that group come from here, never from a special case in the screen.
 *
 * The groups are the app's own reading order, not a claim about the texts: Bhavaprakasha stays in the
 * Laghu Trayi, and Ashtanga Sangraha sits under Other texts because its own introduction says it is
 * not usually counted in the Brihat Trayi. A text the library gains later and that is not listed
 * here still appears, at the end of Other texts.
 */
export type LibraryGroupId = "brihat" | "laghu" | "nighantu" | "rasa" | "darshana" | "other";

export type LibraryGroup = { id: LibraryGroupId; label: { en: string; hi: string }; texts: readonly string[] };

export const LIBRARY_GROUPS: readonly LibraryGroup[] = [
  { id: "brihat", label: { en: "Brihat Trayi", hi: "बृहत्त्रयी" }, texts: ["charaka", "sushruta", "ashtanga-hridaya"] },
  { id: "laghu", label: { en: "Laghu Trayi", hi: "लघुत्रयी" }, texts: ["madhava-nidana", "sarangadhara", "bhavaprakasha"] },
  // No nighantu is in the library yet. The group is here so one lands in its own section when it does.
  { id: "nighantu", label: { en: "Nighantu", hi: "निघण्टु" }, texts: [] },
  {
    id: "rasa",
    label: { en: "Rasa", hi: "रस" },
    texts: ["rasaratna-samucchaya", "rasamrita", "rasatarangini", "rasendrasarasangraha", "siddhayogasangraha"],
  },
  { id: "darshana", label: { en: "Darshana", hi: "दर्शन" }, texts: ["tarka-sangraha"] },
  {
    id: "other",
    label: { en: "Other texts", hi: "अन्य ग्रन्थ" },
    texts: [
      "ashtanga-sangraha",
      "bhela",
      "kashyapa",
      "vangasena",
      "gadanigraha",
      "chakradatta",
      "yogaratnakara",
      "bhaishajyaratnavali",
      "sahasrayoga",
      "ayurvedaprakasha",
      "ayurvedasarasangraha",
      "basavarajeeyam",
      "bhojanakutuhalam",
      "kshemakutuhalam",
      "ayurvedicformularyofindia",
      "ayurvedicpharmacopoeiaofindia",
    ],
  },
];

const GROUP_OF = new Map<string, LibraryGroupId>();
const RANK_OF = new Map<string, number>();
for (const g of LIBRARY_GROUPS) g.texts.forEach((t, i) => {
  GROUP_OF.set(t, g.id);
  RANK_OF.set(t, i);
});

/** The group a text is shown under. Unlisted texts fall to Other texts rather than disappearing. */
export function libraryGroupOf(textId: string): LibraryGroupId {
  return GROUP_OF.get(textId) ?? "other";
}

/** Position inside its group; unlisted texts sort after the listed ones. */
export function libraryRankOf(textId: string): number {
  return RANK_OF.get(textId) ?? Number.MAX_SAFE_INTEGER;
}
