/** Per-Samhita accent colours: library spines, reader header and links. Classes are defined in globals.css. */
export const SAMHITA_ORDER = ["charaka", "sushruta", "ashtanga-hridaya", "madhava-nidana", "sarangadhara", "bhavaprakasha", "tarka-sangraha", "rasaratna-samucchaya", "ashtangasangraha"] as const;

export function accentClass(textId: string | undefined): string {
  return textId && (SAMHITA_ORDER as readonly string[]).includes(textId) ? `accent-${textId}` : "accent-charaka";
}

/** Short Hindi/English abbreviations shown on spines. */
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
};
