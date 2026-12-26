import Ionicons from "@expo/vector-icons/Ionicons";
import Constants from "expo-constants";
import { Link, router, type Href } from "expo-router";
import * as WebBrowser from "expo-web-browser";
import type { ComponentProps } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { BAMS_YEARS, computeDashboard, deckCards, dravyaCards, TEXT_TITLES, type Locale } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, H2, LinkPress, LinkRow, Notice, P, ProgressBar, Screen } from "../../src/components/ui";
import { SocialLinks } from "../../src/components/social-links";
import { WeeklySummaryCard } from "../../src/components/weekly-summary";
import { titleOf, WEB_URL } from "../../src/links";
import { SITE_HOST } from "../../src/site";
import { useApp } from "../../src/providers";
import { useYear } from "../../src/year";
import { YearChips } from "../../src/components/year-choices";
import { useColors, useTheme, themed } from "../../src/theme";
import { useAsync } from "../../src/use-content";

const chapters = content.list("samhita_chapter");
const CHAPTER_IDS = chapters.map((c) => c.content_id);

/** The three appearance states, the same as the website's switch. */
const THEME_CHOICES = ["system", "light", "dark"] as const;
const themeLabel = (c: (typeof THEME_CHOICES)[number], locale: Locale) =>
  c === "system" ? (locale === "hi" ? "यन्त्र अनुसार" : "Device") : c === "light" ? (locale === "hi" ? "उजला" : "Light") : locale === "hi" ? "गहरा" : "Dark";

/** Profile tab: account and sync, language, progress and streaks, bookmarks/notes, feedback. */
export default function ProfileTab() {  const colors = useColors();
  const st = useSt();

  const { t, locale, setLocale, data, session, configured, sync, syncNow, signOut } = useApp();
  const { year, choose: chooseYear } = useYear();
  const { choice, setChoice } = useTheme();
  const cardIds = useAsync(async () => {
    const decks = await content.decks();
    const dravya = await content.getMany("dravya_set");
    return [...decks.flatMap(deckCards), ...dravya.flatMap(dravyaCards)].map((c) => c.card_id);
  }, []);
  const d = computeDashboard(data, chapters, cardIds ?? []);
  const cont = d.continue_reading ? content.entry(d.continue_reading.content_id) : undefined;

  return (
    <Screen>
      <Card>
        {session ? (
          <>
            <P>{t("signed_in_as")} <Text style={{ fontWeight: "700" }}>{session.user.email}</Text></P>
            <P muted small>{sync === "syncing" ? t("syncing") : sync === "synced" ? t("synced") : sync === "error" ? t("error_generic") : ""}</P>
            <View style={st.row}>
              <Button small title={`⟳ ${t("sync_now")}`} onPress={() => void syncNow()} />
              <Button small variant="ghost" title={t("sign_out")} onPress={() => void signOut()} />
            </View>
          </>
        ) : (
          <>
            <P>{configured ? t("sync_hint") : t("not_configured")}</P>
            {configured ? <Button title={t("sign_in")} onPress={() => router.push("/sign-in")} /> : null}
          </>
        )}
      </Card>

      <Card>
        <H2>{t("language")}</H2>
        <View style={st.row} accessibilityRole="radiogroup">
          {(["en", "hi"] as Locale[]).map((l) => (
            <Pressable key={l} accessibilityRole="radio" accessibilityState={{ checked: locale === l }} onPress={() => setLocale(l)} style={[st.chip, locale === l && st.chipOn]}>
              <Text style={[st.chipText, locale === l && { color: colors.forest, fontWeight: "700" }]}>{l === "hi" ? "हिन्दी" : "English"}</Text>
            </Pressable>
          ))}
        </View>
      </Card>

      <Card>
        <H2>{t("year_your")}</H2>
        <P muted small>{t("year_change_note")}</P>
        <YearChips year={year} locale={locale} onChoose={chooseYear} noneLabel={t("year_your")} />
        <P muted small>{year ? (BAMS_YEARS.find((y) => y.year === year)?.title[locale] ?? "") : t("year_not_set")}</P>
        <H2>{locale === "hi" ? "रंग" : "Appearance"}</H2>
        <P small muted>{locale === "hi" ? "यन्त्र अनुसार अपने आप, या उजला/गहरा तय करें। यह चुनाव इस फ़ोन पर याद रहता है।" : "Follow the device, or pin light or dark. The choice is remembered on this phone."}</P>
        <View style={st.row} accessibilityRole="radiogroup">
          {THEME_CHOICES.map((c) => (
            <Pressable key={c} accessibilityRole="radio" accessibilityState={{ checked: choice === c }} onPress={() => setChoice(c)} style={[st.chip, choice === c && st.chipOn]}>
              <Text style={[st.chipText, choice === c && { color: colors.forest, fontWeight: "700" }]}>{themeLabel(c, locale)}</Text>
            </Pressable>
          ))}
        </View>
      </Card>
      <WeeklySummaryCard chapterIds={CHAPTER_IDS} />

      <H2>{t("study_dashboard")}</H2>
      <View style={st.grid}>
        <Stat value={`🔥 ${d.streak.current}`} label={t("streak_days")} sub={`${t("longest_streak")}: ${d.streak.longest}`} />
        <Stat value={`${d.chapters.completed}/${d.chapters.total}`} label={t("chapters_completed")} />
        <Stat value={d.quizzes.attempts ? `${d.quizzes.average_percent}%` : "—"} label={t("quiz_average")} sub={d.quizzes.attempts ? `${d.quizzes.attempts} × · ${t("quiz_best")} ${d.quizzes.best_percent}%` : t("no_attempts")} />
        <Stat value={`${d.cards.mature}`} label={t("cards_learned")} sub={`${d.cards.due_now} ${t("due_today")}`} />
        <Stat value={`${d.minutes_this_week}`} label={t("minutes_week")} />
        <Stat value={`${d.bookmarks} · ${d.notes}`} label={`${t("nav_bookmarks")} · ${t("nav_notes")}`} />
      </View>
      <Card>
        <View style={st.heat} accessibilityLabel="Last 14 days">
          {d.last14.map((x) => <View key={x.day} style={[st.cell, x.studied && { backgroundColor: colors.turmeric }]} />)}
        </View>
      </Card>
      <Card>
        <H2>{t("samhita_library")}</H2>
        {d.byText.map((row) => (
          <View key={row.text_id} style={{ gap: 4 }}>
            <View style={st.between}>
              <P small>{TEXT_TITLES[row.text_id]?.[locale] ?? row.text_id}</P>
              <P small muted>{row.completed}/{row.total}</P>
            </View>
            <ProgressBar percent={row.total ? (row.completed / row.total) * 100 : 0} />
          </View>
        ))}
        {d.continue_reading && cont ? (
          <Link href={{ pathname: "/samhita/[id]", params: { id: cont.content_id } }} asChild>
            <Pressable accessibilityRole="link"><Text style={st.link}>{t("continue_reading")}: {titleOf(cont)} ({d.continue_reading.percent}%) →</Text></Pressable>
          </Link>
        ) : null}
      </Card>

      <View style={st.grid}>
        <MeTile href="/bookmarks" icon="star-outline" title={t("nav_bookmarks")} count={d.bookmarks} tone={colors.turmericText} />
        <MeTile href="/notes" icon="create-outline" title={t("nav_notes")} count={d.notes} tone={colors.plum} />
        <MeTile href="/search" icon="search-outline" title={t("search")} tone={colors.nila} />
        <MeTile href="/exam-countdown" icon="calendar-outline" title={t("exam_title")} tone={colors.sindoor} />
        <MeTile href="/notifications" icon="notifications-outline" title={t("notifications_title")} tone={colors.forest} />
        <MeTile href="/roadmap" icon="compass-outline" title={locale === "hi" ? "आगामी सुविधाएँ" : "Roadmap"} tone={colors.ochreText} />
        <MeTile href="/feedback" icon="chatbubble-ellipses-outline" title={t("feedback")} tone={colors.sindoor} />
      </View>

      {session ? (
        <Card style={{ paddingVertical: 4 }}>
          <LinkRow href="/delete-account" title={t("delete_account")} />
        </Card>
      ) : null}

      <Notice>{t("academic_disclaimer")}</Notice>
      <View style={st.footer}>
        <Pressable accessibilityRole="link" style={st.footLink} onPress={() => void WebBrowser.openBrowserAsync(`${WEB_URL}/privacy`)}>
          <Ionicons name="shield-checkmark-outline" size={16} color={colors.forest} />
          <Text style={st.footText}>{t("privacy_policy")}</Text>
        </Pressable>
        <Pressable accessibilityRole="link" style={st.footLink} onPress={() => void WebBrowser.openBrowserAsync(`${WEB_URL}/terms`)}>
          <Ionicons name="document-text-outline" size={16} color={colors.forest} />
          <Text style={st.footText}>{t("terms_of_use")}</Text>
        </Pressable>
        <Pressable accessibilityRole="link" style={st.footLink} onPress={() => void WebBrowser.openBrowserAsync(WEB_URL)}>
          <Ionicons name="globe-outline" size={16} color={colors.forest} />
          <Text style={st.footText}>{SITE_HOST}</Text>
        </Pressable>
      </View>
      <SocialLinks />
      <P muted small>{t("app_version")} {Constants.expoConfig?.version ?? ""} · {t("offline_ready")}</P>
    </Screen>
  );
}

/** One Me shortcut as a card in a 2-column grid: icon, title and (where relevant) a count. */
function MeTile({ href, icon, title, count, tone }: { href: Href; icon: ComponentProps<typeof Ionicons>["name"]; title: string; count?: number; tone: string }) {  const colors = useColors();
  const st = useSt();

  return (
    <LinkPress href={href} style={st.tile} accessibilityLabel={count === undefined ? title : `${title}, ${count}`}>
      <View style={st.tileTop}>
        <View style={[st.tileIcon, { backgroundColor: tone }]}><Ionicons name={icon} size={20} color={colors.onAccent} /></View>
        {count !== undefined ? <Text style={[st.tileCount, { color: tone }]}>{count}</Text> : <Ionicons name="chevron-forward" size={18} color={colors.muted} />}
      </View>
      <Text style={st.tileTitle} numberOfLines={2}>{title}</Text>
    </LinkPress>
  );
}

function Stat({ value, label, sub }: { value: string; label: string; sub?: string }) {  const st = useSt();

  return (
    <Card style={st.stat}>
      <Text style={st.statValue}>{value}</Text>
      <P small>{label}</P>
      {sub ? <P small muted>{sub}</P> : null}
    </Card>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  row: { flexDirection: "row", gap: 10, flexWrap: "wrap", alignItems: "center" },
  between: { flexDirection: "row", justifyContent: "space-between" },
  chip: { borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 16, paddingVertical: 8, backgroundColor: colors.fieldBg },
  chipOn: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  chipText: { color: colors.muted, fontSize: 15 },
  grid: { flexDirection: "row", flexWrap: "wrap", gap: 10 },
  stat: { width: "47%", flexGrow: 1, gap: 2 },
  statValue: { fontSize: 24, fontWeight: "700", color: colors.forest },
  heat: { flexDirection: "row", gap: 4, flexWrap: "wrap" },
  cell: { width: 18, height: 18, borderRadius: 4, backgroundColor: colors.line },
  link: { color: colors.forest, fontWeight: "700", textDecorationLine: "underline" },
  tile: { width: "47%", flexGrow: 1, minHeight: 96, backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, padding: 12, gap: 10, justifyContent: "space-between", elevation: 1, shadowColor: colors.shadow, shadowOpacity: 0.06, shadowRadius: 4, shadowOffset: { width: 0, height: 1 } },
  tileTop: { flexDirection: "row", alignItems: "center", justifyContent: "space-between" },
  tileIcon: { width: 36, height: 36, borderRadius: 11, alignItems: "center", justifyContent: "center" },
  tileCount: { fontSize: 20, fontWeight: "700" },
  tileTitle: { fontSize: 15, lineHeight: 21, fontWeight: "700", color: colors.ink },
  footer: { flexDirection: "row", flexWrap: "wrap", gap: 10 },
  footLink: { flexDirection: "row", alignItems: "center", gap: 6, borderWidth: 1, borderColor: colors.line, backgroundColor: colors.card, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 8 },
  footText: { color: colors.forest, fontWeight: "600", fontSize: 14 },
}));
