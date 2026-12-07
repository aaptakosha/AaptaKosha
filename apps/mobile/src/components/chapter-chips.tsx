import { router } from "expo-router";
import { View } from "react-native";
import { CHIP_LABELS, CHIP_ORDER, type ChapterResources, type ChipKind } from "@aaptakosha/core";
import { hrefForId } from "../links";
import { useApp } from "../providers";
import { colors } from "../theme";
import { Chip } from "./ui";

const TONE: Record<ChipKind, { color: string; soft: string }> = {
  notes: { color: colors.forest, soft: colors.forestSoft },
  quiz: { color: colors.nila, soft: colors.nilaSoft },
  saq_laq: { color: colors.sindoor, soft: colors.sindoorSoft },
  video: { color: colors.plum, soft: colors.plumSoft },
};

/**
 * Notes / Quiz / SAQ-LAQ / Video chips for one syllabus chapter. A chip with exactly one target opens it,
 * a chip with several opens the chapter screen, and a chip with nothing behind it opens "Coming soon".
 */
export function ChapterChips({ res, openChapter }: { res: ChapterResources; openChapter: () => void }) {
  const { t, locale } = useApp();
  const targets: Record<ChipKind, string[]> = {
    notes: [...res.notes, ...res.samhita],
    quiz: res.quizzes,
    saq_laq: [],
    video: [],
  };
  return (
    <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 6 }}>
      {CHIP_ORDER.map((k) => {
        const list = targets[k];
        const label = CHIP_LABELS[k][locale];
        const on = res.chips[k];
        return (
          <Chip
            key={k}
            label={on ? (list.length > 1 ? `${label} · ${list.length}` : label) : `${label} · ${t("coming_soon").toLowerCase()}`}
            active={on}
            {...TONE[k]}
            onPress={() => {
              if (!on) return router.push({ pathname: "/coming-soon", params: { title: label } });
              const only = list.length === 1 ? hrefForId(list[0]!) : undefined;
              if (only) router.push(only);
              else openChapter();
            }}
          />
        );
      })}
    </View>
  );
}
