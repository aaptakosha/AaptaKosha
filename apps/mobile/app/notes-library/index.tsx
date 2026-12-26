import { Stack } from "expo-router";
import { subjectName } from "@aaptakosha/core";
import { LevelCard } from "../../src/components/level-card";
import { Screen } from "../../src/components/ui";
import { notesBySubject } from "../../src/notes-data";
import { useApp } from "../../src/providers";
import { useColors } from "../../src/theme";
import { titlePair } from "../../src/title-pair";

/** Study notes grouped by subject, as cards. */
export default function NotesLibrary() {  const colors = useColors();

  const { t, locale } = useApp();
  return (
    <Screen>
      <Stack.Screen options={{ title: locale === "hi" ? "अध्ययन नोट्स" : "Study notes" }} />
      {notesBySubject.map((g) => (
        <LevelCard key={g.subject} href={{ pathname: "/notes-library/[subject]", params: { subject: g.subject } }} number={g.subject.replace(/^AyUG-/, "")} {...titlePair(locale, subjectName(g.subject, "hi"), subjectName(g.subject, "en"))} chips={[locale === "hi" ? `नोट्स ${g.items.length}` : `Notes ${g.items.length}`]} accent={colors.turmeric} soonLabel={t("coming_soon")} />
      ))}
    </Screen>
  );
}
