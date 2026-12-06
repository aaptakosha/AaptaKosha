import { router, Stack, useLocalSearchParams } from "expo-router";
import { questionPool } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Quiz } from "../../src/components/quiz";
import { Button, H1, Loading, P, Screen } from "../../src/components/ui";
import { hrefForId, titleOf } from "../../src/links";
import { useContent } from "../../src/use-content";

/** One chapter test in practice mode (check each answer, see the source shloka). */
export default function AssessmentScreen() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const ok = !!id && content.entry(id)?.kind === "assessment";
  const { doc: a, error } = useContent(ok ? id : undefined, "assessment");
  if (!ok) return <Screen><P>Not found: {id}</P></Screen>;
  if (error) return <Screen><P>{error}</P></Screen>;
  if (!a) return <Loading />;
  const chapterHref = a.chapter_ref ? hrefForId(a.chapter_ref) : undefined;
  return (
    <Screen>
      <Stack.Screen options={{ title: a.title_hi }} />
      <H1>{a.title_hi}</H1>
      {chapterHref && a.chapter_ref ? <Button small variant="ghost" title={`📜 ${titleOf(content.entry(a.chapter_ref))}`} onPress={() => router.push(chapterHref)} /> : null}
      {a.provenance_note ? <P muted small>{a.provenance_note}</P> : null}
      {a.sources?.length ? <P muted small>Source: {a.sources.map((s) => s.name).join(" · ")}</P> : null}
      <Quiz questions={questionPool([a])} mode="practice" assessmentId={a.content_id} subjectIds={[a.subject_id]} />
    </Screen>
  );
}
