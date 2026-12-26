import { router, type Href } from "expo-router";
import { View } from "react-native";
import { CHIP_LABELS, CHIP_ORDER, type ChapterResources, type ChipKind } from "@aaptakosha/core";
import { hrefForId } from "../links";
import { useApp } from "../providers";
import { useColors } from "../theme";
import { Chip } from "./ui";

/**
 * Notes / Quiz / SAQ-LAQ / Video chips for one syllabus chapter. A chip with exactly one target opens it,
 * a chip with several opens the chapter screen, and a chip with nothing behind it opens "Coming soon".
 */
export function ChapterChips({ res, openChapter }: { res: ChapterResources; openChapter: () => void }) {
  const { t, locale } = useApp();
  const colors = useColors();
  const TONE: Record<ChipKind, { color: string; soft: string }> = {
    notes: { color: colors.forest, soft: colors.forestSoft },
    quiz: { color: colors.nila, soft: colors.nilaSoft },
    saq_laq: { color: colors.sindoor, soft: colors.sindoorSoft },
    dravya: { color: colors.turmericText, soft: colors.turmericSoft },
    video: { color: colors.plum, soft: colors.plumSoft },
  };
  const ids = (l: string[]) => l.join(",");
  const exam = (l: string[], part: "written" | "mcq"): Href[] => (l.length ? [{ pathname: "/note-exam", params: { ids: ids(l), part } }] : []);
  const hrefs = (l: string[]) => l.map((id) => hrefForId(id)).filter((h): h is Href => !!h);
  // Quiz: one chapter test opens it; otherwise MCQs from the notes' exam sections open as a quiz.
  const quizTargets: Href[] = res.quizzes.length === 1 && !res.noteMcqs.length ? hrefs(res.quizzes) : res.noteMcqs.length ? exam(res.noteMcqs, "mcq") : hrefs(res.quizzes);
  const targets: Record<ChipKind, Href[]> = {
    notes: hrefs([...res.notes, ...(res.supportingNotes ?? []), ...res.samhita]),
    quiz: quizTargets,
    saq_laq: exam(res.written, "written"),
    dravya: hrefs(res.dravya),
    video: [],
  };
  const counts: Record<ChipKind, number> = { notes: res.notes.length + res.samhita.length, quiz: res.quizzes.length + res.noteMcqs.length, saq_laq: res.written.length, dravya: res.dravya.length, video: 0 };
  return (
    <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 6 }}>
      {CHIP_ORDER.map((k) => {
        const list = targets[k];
        const n = counts[k];
        const label = CHIP_LABELS[k][locale];
        const on = res.chips[k];
        return (
          <Chip
            key={k}
            label={on ? (n > 1 ? `${label} · ${n}` : label) : `${label} · ${t("coming_soon").toLowerCase()}`}
            active={on}
            {...TONE[k]}
            onPress={() => {
              if (!on) return router.push({ pathname: "/coming-soon", params: { title: label } });
              const only = list.length === 1 ? list[0] : undefined;
              if (only) router.push(only);
              else openChapter();
            }}
          />
        );
      })}
    </View>
  );
}
