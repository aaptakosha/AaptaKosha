import Ionicons from "@expo/vector-icons/Ionicons";
import { Link } from "expo-router";
import { Pressable, StyleSheet, Text, View } from "react-native";
import {
  computeStreak,
  DAILY_GOAL_ACTIVITIES,
  dayKey,
  EXPLORE_SECTIONS,
  greetingKey,
  pickDailyShloka,
  recentDays,
  TEXT_TITLES,
  todayActivities,
} from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, Eyebrow, Loading, P, PaletteBand, ProgressBar, Sanskrit, Screen, SectionTitle, Tile } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { colors, palette, samhitaAccent } from "../../src/theme";
import { useAsync } from "../../src/use-content";

/** Home: greeting, streak and goal, Daily Quiz + Practice, today's shloka, and the Explore grid. */
export default function HomeTab() {
  const { t, data, locale, setLocale } = useApp();
  const today = dayKey();
  const days = Object.keys(data.study_days);
  const streak = computeStreak(days, today);
  const done = todayActivities(data, today);
  const goalPct = Math.min(100, Math.round((done / DAILY_GOAL_ACTIVITIES) * 100));
  const daily = useAsync(async () => {
    const pick = pickDailyShloka(await content.dailySet(), today);
    return content.verse(pick.chapter_id, pick.verse_id);
  }, [today]);
  const latest = Object.values(data.progress)
    .filter((p) => p.status !== "completed" && content.entry(p.content_id)?.kind === "samhita_chapter")
    .sort((a, b) => b.updated_at.localeCompare(a.updated_at))[0];
  const due = Object.values(data.cards).filter((c) => c && Date.parse(c.due_at) <= Date.now()).length;
  const latestEntry = latest ? content.entry(latest.content_id) : undefined;
  const accent = samhitaAccent(daily?.chapter.text_id);

  return (
    <Screen>
      <View style={st.hello}>
        <View style={{ flex: 1 }}>
          <Text style={st.greet} accessibilityRole="header">{t(greetingKey(new Date().getHours()))} 🙏</Text>
          <P muted>{t("home_sub")}</P>
        </View>
        <Button small variant="ghost" title={locale === "hi" ? "EN" : "हि"} onPress={() => setLocale(locale === "hi" ? "en" : "hi")} />
      </View>
      <PaletteBand />

      <View style={st.row2}>
        <Card style={[st.stat, { backgroundColor: colors.turmericSoft, borderColor: colors.turmeric }]}>
          <Text style={st.statValue}>🔥 {streak.current}</Text>
          <P small>{t("streak_days")}</P>
          <View style={st.dots}>
            {recentDays(days, 7, today).map((d) => <View key={d.day} style={[st.dot, d.studied && { backgroundColor: colors.turmeric }]} />)}
          </View>
        </Card>
        <Card style={[st.stat, { backgroundColor: colors.forestSoft, borderColor: colors.forest }]}>
          <Text style={[st.statValue, { color: colors.forest }]}>{Math.min(done, DAILY_GOAL_ACTIVITIES)}/{DAILY_GOAL_ACTIVITIES}</Text>
          <P small>{done >= DAILY_GOAL_ACTIVITIES ? `✓ ${t("goal_done")}` : `${t("today_goal")} · ${t("goal_activities")}`}</P>
          <ProgressBar percent={goalPct} />
        </Card>
      </View>

      <SectionTitle>{t("quiz_and_practice")}</SectionTitle>
      <View style={st.row2}>
        <BigAction href="/daily-quiz" icon="flash-outline" title={t("daily_quiz")} sub={t("daily_quiz_sub")} tone={palette.nila} />
        <BigAction href="/practice" icon="create-outline" title={t("custom_practice")} sub={t("custom_practice_sub")} tone={palette.sindoor} />
      </View>

      <Link href="/flashcards" asChild>
        <Pressable accessibilityRole="link">
          <Card style={{ borderLeftWidth: 4, borderLeftColor: colors.plum, flexDirection: "row", alignItems: "center", gap: 12 }}>
            <Text style={[st.statValue, { color: colors.plum }]}>{due}</Text>
            <View style={{ flex: 1 }}>
              <Eyebrow>{locale === "hi" ? "बकाया फ़्लैशकार्ड" : "Due flashcards"}</Eyebrow>
              <P small muted>{due ? (locale === "hi" ? "अभी दोहराएँ" : "Review them now") : locale === "hi" ? "सब पूरा · नए कार्ड सीखें" : "All caught up · learn new cards"}</P>
            </View>
          </Card>
        </Pressable>
      </Link>

      {latest && latestEntry ? (
        <Link href={{ pathname: "/samhita/[id]", params: latest.last_verse_id ? { id: latest.content_id, verse: latest.last_verse_id } : { id: latest.content_id } }} asChild>
          <Pressable accessibilityRole="link">
            <Card style={{ borderLeftWidth: 4, borderLeftColor: samhitaAccent(latestEntry.text_id).strong }}>
              <Eyebrow>{t("continue_reading")}</Eyebrow>
              <P>{latestEntry.title_hi}</P>
              <ProgressBar percent={latest.percent} />
            </Card>
          </Pressable>
        </Link>
      ) : null}

      <Card style={{ borderLeftWidth: 4, borderLeftColor: accent.strong }}>
        <Eyebrow>{t("daily_shloka")}</Eyebrow>
        {daily ? (
          <>
            <Sanskrit>{daily.verse.sanskrit}</Sanskrit>
            <P muted small>
              {TEXT_TITLES[daily.chapter.text_id]?.hi ?? daily.chapter.text_title_hi} · {daily.chapter.title_hi} · {daily.verse.label}
            </P>
            <Link href="/daily-shloka" asChild>
              <Pressable accessibilityRole="link"><Text style={[st.link, { color: accent.ink }]}>{t("read_chapter")} →</Text></Pressable>
            </Link>
          </>
        ) : (
          <Loading />
        )}
      </Card>

      <SectionTitle>{t("explore")}</SectionTitle>
      <View style={st.grid}>
        {EXPLORE_SECTIONS.map((sec) => {
          const tone = palette[sec.color];
          return (
            <Tile
              key={sec.id}
              href={sec.route}
              title={sec.title[locale]}
              subtitle={sec.blurb[locale]}
              icon={sec.icon as never}
              strong={tone.strong}
              soft={tone.soft}
              ink={tone.ink}
              badge={sec.status === "soon" ? t("coming_soon") : undefined}
            />
          );
        })}
      </View>
      <P muted small>{t("offline_ready")}</P>
    </Screen>
  );
}

function BigAction({ href, icon, title, sub, tone }: { href: "/daily-quiz" | "/practice"; icon: "flash-outline" | "create-outline"; title: string; sub: string; tone: { strong: string; soft: string; ink: string } }) {
  return (
    <Link href={href} asChild>
      <Pressable accessibilityRole="link" style={({ pressed }) => [st.big, { backgroundColor: tone.strong, opacity: pressed ? 0.9 : 1 }]}>
        <Ionicons name={icon} size={26} color="#fff" />
        <Text style={st.bigTitle}>{title}</Text>
        <Text style={st.bigSub}>{sub}</Text>
      </Pressable>
    </Link>
  );
}

const st = StyleSheet.create({
  hello: { flexDirection: "row", alignItems: "center", gap: 8 },
  greet: { fontSize: 24, fontWeight: "700", color: colors.ink },
  row2: { flexDirection: "row", gap: 12 },
  stat: { flex: 1, gap: 4 },
  statValue: { fontSize: 26, fontWeight: "700", color: colors.turmericText },
  dots: { flexDirection: "row", gap: 5 },
  dot: { width: 11, height: 11, borderRadius: 6, backgroundColor: colors.paperDeep },
  big: { flex: 1, borderRadius: 16, padding: 14, gap: 4, minHeight: 120 },
  bigTitle: { color: "#fff", fontSize: 17, fontWeight: "700" },
  bigSub: { color: "#fff", fontSize: 12.5, lineHeight: 18, opacity: 0.92 },
  link: { fontWeight: "700", marginTop: 4 },
  grid: { flexDirection: "row", flexWrap: "wrap", gap: 12 },
});
