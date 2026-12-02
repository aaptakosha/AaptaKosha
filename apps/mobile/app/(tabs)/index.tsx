import { Link } from "expo-router";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { computeStreak, dayKey, pickDailyShloka, recentDays, TEXT_TITLES } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, Eyebrow, H1, Loading, P, ProgressBar, Sanskrit, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { colors } from "../../src/theme";
import { useAsync } from "../../src/use-content";

export default function Home() {
  const { t, data, locale, setLocale } = useApp();
  const today = dayKey();
  const daily = useAsync(async () => {
    const pick = pickDailyShloka(await content.dailySet(), today);
    return content.verse(pick.chapter_id, pick.verse_id);
  }, [today]);
  const days = Object.keys(data.study_days);
  const streak = computeStreak(days, today);
  const latest = Object.values(data.progress)
    .filter((p) => p.status !== "completed" && content.entry(p.content_id)?.kind === "samhita_chapter")
    .sort((a, b) => b.updated_at.localeCompare(a.updated_at))[0];
  const latestEntry = latest ? content.entry(latest.content_id) : undefined;

  return (
    <Screen>
      <View style={st.header}>
        <View style={{ flex: 1 }}>
          <H1>{t("app_name")}</H1>
          <P muted>{t("tagline")}</P>
        </View>
        <Button small variant="ghost" title={locale === "hi" ? "English" : "हिन्दी"} onPress={() => setLocale(locale === "hi" ? "en" : "hi")} />
      </View>

      <Card style={{ backgroundColor: colors.turmericSoft }}>
        <Eyebrow>{t("daily_shloka")}</Eyebrow>
        {daily ? (
          <>
            <Sanskrit large>{daily.verse.sanskrit}</Sanskrit>
            {daily.verse.anuvad_hi ? <P>{daily.verse.anuvad_hi}</P> : null}
            <P muted small>
              {(TEXT_TITLES[daily.chapter.text_id]?.hi ?? daily.chapter.text_title_hi)} · {daily.chapter.title_hi} · {daily.verse.label}
            </P>
            <Link href={{ pathname: "/samhita/[id]", params: { id: daily.chapter.content_id, verse: daily.verse.verse_id } }} asChild>
              <Pressable><Text style={st.link}>{t("read_chapter")} →</Text></Pressable>
            </Link>
          </>
        ) : (
          <Loading />
        )}
      </Card>

      <View style={st.row2}>
        <Card style={{ flex: 1 }}>
          <Text style={st.streak}>🔥 {streak.current}</Text>
          <P small>{t("streak_days")}</P>
          <View style={st.dots}>
            {recentDays(days, 7, today).map((d) => <View key={d.day} style={[st.dot, d.studied && { backgroundColor: colors.turmeric }]} />)}
          </View>
        </Card>
        <Card style={{ flex: 1 }}>
          <Eyebrow>{t("continue_reading")}</Eyebrow>
          {latest && latestEntry ? (
            <Link href={{ pathname: "/samhita/[id]", params: { id: latest.content_id, verse: latest.last_verse_id ?? "" } }} asChild>
              <Pressable style={{ gap: 6 }}>
                <P small>{latestEntry.title_hi}</P>
                <ProgressBar percent={latest.percent} />
              </Pressable>
            </Link>
          ) : (
            <Link href="/samhita" asChild><Pressable><Text style={st.link}>{t("samhita_library")} →</Text></Pressable></Link>
          )}
        </Card>
      </View>

      <View style={st.tiles}>
        {([
          ["/flashcards", "🃏", t("nav_flashcards")],
          ["/dravya", "🌿", t("nav_dravya")],
          ["/mock", "⏱", t("mock_test")],
          ["/progress", "📈", t("nav_progress")],
        ] as const).map(([href, ic, label]) => (
          <Link key={href} href={href} asChild>
            <Pressable style={st.tile} accessibilityRole="link">
              <Text style={{ fontSize: 26 }}>{ic}</Text>
              <Text style={st.tileText}>{label}</Text>
            </Pressable>
          </Link>
        ))}
      </View>
      <P muted small>{t("offline_ready")}</P>
    </Screen>
  );
}

const st = StyleSheet.create({
  header: { flexDirection: "row", alignItems: "center", gap: 8 },
  link: { color: colors.forest, fontWeight: "700", marginTop: 4 },
  row2: { flexDirection: "row", gap: 12 },
  streak: { fontSize: 30, fontWeight: "700", color: colors.turmeric },
  dots: { flexDirection: "row", gap: 5 },
  dot: { width: 12, height: 12, borderRadius: 6, backgroundColor: colors.line },
  tiles: { flexDirection: "row", flexWrap: "wrap", gap: 12 },
  tile: { width: "47%", flexGrow: 1, backgroundColor: "#fff", borderRadius: 14, borderWidth: 1, borderColor: colors.line, padding: 16, alignItems: "center", gap: 6 },
  tileText: { fontWeight: "700", color: colors.ink },
});
