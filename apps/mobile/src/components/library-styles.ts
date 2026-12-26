import { StyleSheet } from "react-native";
import { themed } from "../theme";

/** Shared styles of the Samhita level screens (text → sthana → chapter hub). */
export const useLibraryStyles = themed((colors) => StyleSheet.create({
  cover: { backgroundColor: colors.card, borderRadius: 18, borderWidth: 1, borderColor: colors.line, borderLeftWidth: 6, padding: 16, gap: 3 },
  coverSa: { fontSize: 26, lineHeight: 38, fontWeight: "700", color: colors.ink },
  label: { fontSize: 11, fontWeight: "700", letterSpacing: 0.6, textTransform: "uppercase", color: colors.turmericText, marginTop: 10 },
  body: { fontSize: 14, color: colors.ink, lineHeight: 20 },
  draft: { marginTop: 10, alignSelf: "flex-start", fontSize: 12, fontWeight: "600", color: colors.turmericText, backgroundColor: colors.turmericSoft, borderRadius: 999, paddingHorizontal: 10, paddingVertical: 2 },
  card: { flexDirection: "row", alignItems: "center", gap: 12, backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, padding: 12 },
  cardSoon: { backgroundColor: colors.paper, borderStyle: "dashed" },
  num: { minWidth: 40, height: 40, paddingHorizontal: 6, borderRadius: 12, alignItems: "center", justifyContent: "center" },
  numText: { color: colors.onAccent, fontWeight: "700", fontSize: 15 },
  title: { fontSize: 18, lineHeight: 27, fontWeight: "700", color: colors.ink },
  sub: { fontSize: 14, lineHeight: 22, color: colors.muted },
  chev: { fontSize: 24, color: colors.muted },
}));
