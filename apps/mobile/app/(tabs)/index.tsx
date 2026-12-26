import Ionicons from "@expo/vector-icons/Ionicons";
import { Link } from "expo-router";
import { Pressable, StyleSheet, Text, View } from "react-native";
import {
  computeStreak,
  DAILY_GOAL_ACTIVITIES,
  dayKey,
  EXPLORE_SECTIONS,
  dailyMcqPool,
  examDayLabel,
  examPaceText,
  examPlans,
  examScopeName,
  greetingKey,
  isPyqEntry,
  pickDailyMcq,
  pickDailyShloka,
  recentDays,
  TEXT_TITLES,
  todayActivities,
  TODAY_QUICK_LINKS,
  type DailyMcq,
} from "@aaptakosha/core";
import { useState } from "react";
import { content } from "@aaptakosha/content";
import { Button, Card, Eyebrow, LinkPress, Loading, P, PaletteBand, ProgressBar, Sanskrit, Screen, SectionTitle, Tile } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { paletteFor, samhitaAccent, useColors, themed } from "../../src/theme";
import { useAsync } from "../../src/use-content";
import { useGreetingName } from "../../src/use-greeting-name";
import { appHref } from "../../src/web-routes";

/** Home (the website's Today bento, native): greeting with the learner's name, continue reading, today's shloka, streak and goal, quiz & practice, due flashcards, MCQ of the day, quick links, Explore grid. */
export default function HomeTab() {  const colors = useColors();
  const st = useSt();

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
  const mcq = useAsync(async () => pickDailyMcq(dailyMcqPool(await content.getMany("assessment", (e) => !isPyqEntry(e)))), [today]);
  const curricula = useAsync(() => content.getMany("curriculum"), []);
  const nextExam = curricula
    ? examPlans(data, content.registry.entries, curricula, today)
        .filter((p) => p.status !== "date_passed")
        .sort((a, b) => (a.exam_date ?? "").localeCompare(b.exam_date ?? ""))[0]
    : undefined;
  const examLine = nextExam ? examPaceText(locale, nextExam) : undefined;
  const studiedToday = days.includes(today);
  const accent = samhitaAccent(colors, daily?.chapter.text_id);
  const name = useGreetingName();

  return (
    <Screen>
      <View style={st.hello}>
        <View style={{ flex: 1 }}>
          <Text style={st.greet} accessibilityRole="header">{t(greetingKey(new Date().getHours()))}{name ? `, ${name}` : ""} 🙏</Text>
          <P muted>{t("home_sub")}</P>
        </View>
        <Button small variant="ghost" title={locale === "hi" ? "EN" : "हि"} onPress={() => setLocale(locale === "hi" ? "en" : "hi")} />
      </View>
      <PaletteBand />

      {latest && latestEntry ? (
        <Link href={{ pathname: "/samhita/[id]", params: latest.last_verse_id ? { id: latest.content_id, verse: latest.last_verse_id } : { id: latest.content_id } }} asChild>
          <Pressable accessibilityRole="link">
            <Card style={{ borderLeftWidth: 4, borderLeftColor: samhitaAccent(colors, latestEntry.text_id).strong }}>
              <Eyebrow>{t("continue_reading")}</Eyebrow>
              <P>{latestEntry.title_hi}</P>
              <ProgressBar percent={latest.percent} />
            </Card>
          </Pressable>
        </Link>
      ) : (
        <Link href="/samhita" asChild>
          <Pressable accessibilityRole="link">
            <Card style={{ borderLeftWidth: 4, borderLeftColor: colors.forest }}>
              <Eyebrow>{t("continue_reading")}</Eyebrow>
              <P>{locale === "hi" ? "किसी संहिता से शुरू करें →" : "Start with a Samhita →"}</P>
            </Card>
          </Pressable>
        </Link>
      )}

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

      <View style={st.row2}>
        <Card style={[st.stat, { backgroundColor: colors.turmericSoft, borderColor: colors.turmeric }]}>
          <Text style={st.statValue}>🔥 {streak.current}</Text>
          <P small>{t("streak_days")}</P>
          <View style={st.dots}>
            {recentDays(days, 7, today).map((d) => <View key={d.day} style={[st.dot, d.studied && { backgroundColor: colors.turmeric }]} />)}
          </View>
          <P small muted>{studiedToday ? (locale === "hi" ? "आज पढ़ाई हो गई" : "Studied today") : locale === "hi" ? "आज अभी पढ़ाई नहीं" : "Not studied yet today"}</P>
        </Card>
        <Card style={[st.stat, { backgroundColor: colors.forestSoft, borderColor: colors.forest }]}>
          <Text style={[st.statValue, { color: colors.forest }]}>{Math.min(done, DAILY_GOAL_ACTIVITIES)}/{DAILY_GOAL_ACTIVITIES}</Text>
          <P small>{done >= DAILY_GOAL_ACTIVITIES ? `✓ ${t("goal_done")}` : `${t("today_goal")} · ${t("goal_activities")}`}</P>
          <ProgressBar percent={goalPct} />
        </Card>
      </View>

      <LinkPress href="/exam-countdown" accessibilityLabel={t("exam_title")}>
        <Card style={{ borderLeftWidth: 4, borderLeftColor: colors.sindoor }}>
          <Eyebrow>{t("exam_title")}</Eyebrow>
          {nextExam ? (
            <>
              <View style={st.countRow}>
                <Text style={[st.statValue, { color: colors.sindoor }]}>{nextExam.days_left}</Text>
                <P small muted>
                  {t(nextExam.days_left === 1 ? "exam_day_left" : "exam_days_left")} · {examScopeName(locale, nextExam.scope)}
                  {nextExam.exam_date ? ` · ${examDayLabel(locale, nextExam.exam_date)}` : ""}
                </P>
              </View>
              <P small>{examLine ? `${examLine.head} ${examLine.detail}` : t("exam_no_progress")}</P>
            </>
          ) : (
            <P small muted>{t("exam_no_date")} {t("exam_no_date_hint")}</P>
          )}
        </Card>
      </LinkPress>

      <SectionTitle>{t("quiz_and_practice")}</SectionTitle>
      <View style={st.row2}>
        <BigAction href="/daily-quiz" icon="flash-outline" title={t("daily_quiz")} sub={t("daily_quiz_sub")} tone={paletteFor(colors).nila} />
        <BigAction href="/practice" icon="create-outline" title={t("custom_practice")} sub={t("custom_practice_sub")} tone={paletteFor(colors).sindoor} />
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


      {mcq ? <McqCard q={mcq} /> : null}

      <Card style={{ borderLeftWidth: 4, borderLeftColor: colors.plum }}>
        <Eyebrow>{locale === "hi" ? "त्वरित लिंक" : "Quick links"}</Eyebrow>
        <View style={st.quick}>
          {TODAY_QUICK_LINKS.map((q) => {
            const href = appHref(q.href);
            return href ? (
              <Link key={q.href} href={href} asChild>
                <Pressable accessibilityRole="link" style={st.quickChip}><Text style={st.quickText}>{q[locale]}</Text></Pressable>
              </Link>
            ) : null;
          })}
        </View>
      </Card>

      <SectionTitle>{t("explore")}</SectionTitle>
      <View style={st.grid}>
        {EXPLORE_SECTIONS.map((sec) => {
          const tone = paletteFor(colors)[sec.color];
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

/** Today's MCQ: one question a day for everyone; tap an option to see the answer. */
function McqCard({ q }: { q: DailyMcq }) {  const colors = useColors();
  const st = useSt();

  const { locale } = useApp();
  const hi = locale === "hi";
  const [picked, setPicked] = useState<string | null>(null);
  return (
    <Card style={{ borderLeftWidth: 4, borderLeftColor: colors.nila }}>
      <Eyebrow>{hi ? "आज का MCQ" : "Today's MCQ"}</Eyebrow>
      <P>{q.prompt}</P>
      <View style={{ gap: 8 }} accessibilityRole="radiogroup">
        {q.options.map((o) => {
          const right = picked && o.id === q.correct;
          const wrong = picked === o.id && o.id !== q.correct;
          return (
            <Pressable key={o.id} disabled={!!picked} onPress={() => setPicked(o.id)} accessibilityRole="radio" accessibilityState={{ checked: picked === o.id, disabled: !!picked }} style={[st.opt, right ? st.optOk : null, wrong ? st.optBad : null]}>
              <Text style={st.optText}>{o.text}{right ? "  ✓" : wrong ? "  ✗" : ""}</Text>
            </Pressable>
          );
        })}
      </View>
      {picked ? (
        <View style={{ gap: 4 }}>
          <P small>{picked === q.correct ? (hi ? "सही।" : "Correct.") : hi ? "सही उत्तर चिह्नित है।" : "Not quite — the right answer is marked."}</P>
          <Link href={{ pathname: "/practice/[id]", params: { id: q.set } }} asChild>
            <Pressable accessibilityRole="link"><Text style={[st.link, { color: colors.nila }]}>{hi ? "इस सेट से और →" : "More from this set →"}</Text></Pressable>
          </Link>
        </View>
      ) : null}
    </Card>
  );
}

function BigAction({ href, icon, title, sub, tone }: { href: "/daily-quiz" | "/practice"; icon: "flash-outline" | "create-outline"; title: string; sub: string; tone: { strong: string; soft: string; ink: string } }) {
  const colors = useColors();
  const st = useSt();

  return (
    <LinkPress href={href} style={[st.big, { backgroundColor: tone.strong, borderColor: tone.strong }]} accessibilityLabel={`${title}. ${sub}`}>
      <View style={st.bigIcon}><Ionicons name={icon} size={24} color={colors.onForest} /></View>
      <Text style={st.bigTitle}>{title}</Text>
      <Text style={st.bigSub}>{sub}</Text>
    </LinkPress>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  hello: { flexDirection: "row", alignItems: "center", gap: 8 },
  greet: { fontSize: 24, fontWeight: "700", color: colors.ink },
  row2: { flexDirection: "row", gap: 12 },
  countRow: { flexDirection: "row", alignItems: "baseline", gap: 8 },
  stat: { flex: 1, gap: 4 },
  statValue: { fontSize: 26, fontWeight: "700", color: colors.turmericText },
  dots: { flexDirection: "row", gap: 5 },
  dot: { width: 11, height: 11, borderRadius: 6, backgroundColor: colors.paperDeep },
  big: { flex: 1, borderRadius: 16, borderWidth: 1, padding: 14, gap: 6, minHeight: 130, elevation: 2, shadowColor: colors.shadow, shadowOpacity: 0.12, shadowRadius: 6, shadowOffset: { width: 0, height: 2 } },
  bigIcon: { width: 40, height: 40, borderRadius: 12, backgroundColor: "rgba(255,255,255,0.18)", alignItems: "center", justifyContent: "center" },
  bigTitle: { color: colors.onForest, fontSize: 17, fontWeight: "700" },
  bigSub: { color: colors.onForest, fontSize: 12.5, lineHeight: 18 },
  link: { fontWeight: "700", marginTop: 4 },
  grid: { flexDirection: "row", flexWrap: "wrap", gap: 12 },
  quick: { flexDirection: "row", flexWrap: "wrap", gap: 8 },
  quickChip: { borderWidth: 1, borderColor: colors.plum, backgroundColor: colors.plumSoft, borderRadius: 999, paddingHorizontal: 14, paddingVertical: 8 },
  quickText: { color: colors.plum, fontWeight: "600" },
  opt: { borderWidth: 1, borderColor: colors.line, borderRadius: 12, padding: 11, backgroundColor: colors.fieldBg },
  optOk: { borderColor: colors.ok, backgroundColor: colors.okSoft },
  optBad: { borderColor: colors.bad, backgroundColor: colors.badSoft },
  optText: { fontSize: 15, lineHeight: 22, color: colors.ink },
}));
