import { Link } from "expo-router";
import { Pressable, Text } from "react-native";
import { dayKey, pickDailyShloka, TEXT_TITLES } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, Eyebrow, Loading, P, Sanskrit, Screen, useS } from "../src/components/ui";
import { VerseActions } from "../src/components/verse-actions";
import { useApp } from "../src/providers";
import { samhitaAccent, useColors } from "../src/theme";
import { useAsync } from "../src/use-content";

/** Shloka of the day: श्लोक → हिन्दी अनुवाद → व्याख्या, then a link into the chapter. */
export default function DailyShlokaScreen() {
  const colors = useColors();
  const s = useS();
  const { t } = useApp();
  const today = dayKey();
  const daily = useAsync(async () => {
    const pick = pickDailyShloka(await content.dailySet(), today);
    return content.verse(pick.chapter_id, pick.verse_id);
  }, [today]);
  if (!daily) return <Loading />;
  const { chapter, verse } = daily;
  const accent = samhitaAccent(colors, chapter.text_id);
  return (
    <Screen>
      <Card style={{ borderLeftWidth: 4, borderLeftColor: accent.strong }}>
        <Eyebrow>{t("daily_shloka")} · {today}</Eyebrow>
        <P muted small>{TEXT_TITLES[chapter.text_id]?.hi ?? chapter.text_title_hi} · {chapter.section_title_hi} · {chapter.title_hi} · {verse.label}</P>
        <Sanskrit large>{verse.sanskrit}</Sanskrit>
        {verse.anuvad_hi ? (<><Text style={s.layerLabel}>{t("anuvad")}</Text><P>{verse.anuvad_hi}</P></>) : null}
        {verse.vyakhya_hi ? (<><Text style={s.layerLabel}>{t("vyakhya")}</Text><P>{verse.vyakhya_hi}</P></>) : null}
        <VerseActions contentId={chapter.content_id} verseId={verse.verse_id} label={verse.label} />
        <Link href={{ pathname: "/samhita/[id]", params: { id: chapter.content_id, verse: verse.verse_id } }} asChild>
          <Pressable accessibilityRole="link"><Text style={{ color: accent.ink, fontWeight: "700", marginTop: 6 }}>{t("read_chapter")} →</Text></Pressable>
        </Link>
      </Card>
    </Screen>
  );
}
