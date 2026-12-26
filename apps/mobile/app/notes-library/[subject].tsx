import { Stack, useLocalSearchParams } from "expo-router";
import { subjectName } from "@aaptakosha/core";
import { LevelCover } from "../../src/components/level-card";
import { Card, LinkRow, P, Screen } from "../../src/components/ui";
import { titleOf } from "../../src/links";
import { notesBySubject } from "../../src/notes-data";
import { useApp } from "../../src/providers";
import { useColors } from "../../src/theme";
import { titlePair } from "../../src/title-pair";

export default function SubjectNotes() {  const colors = useColors();

  const { subject } = useLocalSearchParams<{ subject: string }>();
  const { locale } = useApp();
  const g = notesBySubject.find((x) => x.subject === subject);
  if (!g) return <Screen><P>Not found</P></Screen>;
  return (
    <Screen>
      <Stack.Screen options={{ title: subjectName(g.subject, locale) }} />
      <LevelCover eyebrow={locale === "hi" ? "अध्ययन नोट्स" : "Study notes"} {...titlePair(locale, subjectName(g.subject, "hi"), subjectName(g.subject, "en"))} chips={[locale === "hi" ? `नोट्स ${g.items.length}` : `Notes ${g.items.length}`]} accent={colors.turmeric} />
      <Card style={{ paddingVertical: 4 }}>
        {g.items.map((e) => (
          <LinkRow key={e.content_id} href={{ pathname: "/study/[id]", params: { id: e.content_id } }} title={titleOf(e)} />
        ))}
      </Card>
    </Screen>
  );
}
