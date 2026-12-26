/**
 * The week just gone, in the Me tab: one quiet line and the detail under it.
 * Same core computation as the website (core weekly.ts); reads the local
 * records the dashboard already reads.
 */
import { useMemo, useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { computeWeeklySummary, fill, subjectName, weeklyLine, weeklyRange, MIN_SUBJECT_QUESTIONS, type WeeklySubject } from "@aaptakosha/core";
import { useApp } from "../providers";
import { Card, P, ProgressBar } from "./ui";
import { themed, useColors } from "../theme";

export function WeeklySummaryCard({ chapterIds }: { chapterIds: readonly string[] }) {
  const st = useSt();
  const { t, locale, data } = useApp();
  const [open, setOpen] = useState(false);
  const week = useMemo(() => computeWeeklySummary(data, new Date(), { chapterIds: new Set(chapterIds) }), [data, chapterIds]);
  const line = weeklyLine(locale, week);
  return (
    <Card>
      <View style={st.head}>
        <Text style={st.title}>{t("weekly_title")}</Text>
        <P small muted>{weeklyRange(locale, week)}</P>
      </View>
      {line === null ? (
        <P muted>{t("weekly_nothing")}</P>
      ) : (
        <>
          <Text style={st.line}>{line}</Text>
          <Pressable accessibilityRole="button" accessibilityState={{ expanded: open }} onPress={() => setOpen((v) => !v)} style={st.toggle}>
            <Text style={st.toggleText}>{t("weekly_see")}</Text>
            <Text style={[st.chevron, open && { transform: [{ rotate: "180deg" }] }]}>⌄</Text>
          </Pressable>
          {open ? (
            <View style={{ gap: 12 }}>
              <View style={st.figures}>
                <Figure
                  value={String(week.chapters.read)}
                  label={t("weekly_chapters")}
                  sub={fill(t("weekly_chapters_split"), { finished: week.chapters.finished, progress: week.chapters.in_progress })}
                />
                <Figure
                  value={String(week.questions.answered)}
                  label={t("weekly_questions")}
                  sub={`${week.questions.accuracy}% ${t("weekly_accuracy").toLowerCase()} · ${
                    week.previous.accuracy === undefined ? t("weekly_accuracy_first") : fill(t("weekly_accuracy_last"), { accuracy: week.previous.accuracy })
                  }`}
                />
                <Figure value={String(week.days_studied)} label={t("weekly_days")} />
                {week.minutes > 0 ? <Figure value={String(week.minutes)} label={t("weekly_minutes")} /> : null}
              </View>
              {week.subjects.length > 0 ? (
                <View style={{ gap: 8 }}>
                  <Text style={st.h3}>{t("weekly_by_subject")}</Text>
                  {week.subjects.map((s) => <SubjectRow key={s.subject_id} subject={s} />)}
                  <P small muted>{fill(t("weekly_by_subject_note"), { min: MIN_SUBJECT_QUESTIONS })}</P>
                </View>
              ) : (
                <P small muted>{t("weekly_no_subject_note")}</P>
              )}
            </View>
          ) : null}
        </>
      )}
    </Card>
  );
}

function Figure({ value, label, sub }: { value: string; label: string; sub?: string }) {
  const st = useSt();
  return (
    <View style={st.figure}>
      <Text style={st.figureValue}>{value}</Text>
      <P small>{label}</P>
      {sub ? <P small muted>{sub}</P> : null}
    </View>
  );
}

function SubjectRow({ subject }: { subject: WeeklySubject }) {
  const colors = useColors();
  const st = useSt();
  const { t, locale } = useApp();
  const moved = subject.change !== undefined && subject.change !== 0;
  const up = (subject.change ?? 0) > 0;
  return (
    <View
      style={st.subject}
      accessibilityLabel={`${subjectName(subject.subject_id, locale)}, ${subject.questions}, ${subject.accuracy}%${
        moved ? `, ${fill(t(up ? "weekly_change_up" : "weekly_change_down"), { points: Math.abs(subject.change ?? 0) })}` : ""
      }`}
    >
      <View style={st.subjectTop}>
        <Text style={st.subjectName} numberOfLines={1}>{subjectName(subject.subject_id, locale)}</Text>
        <Text style={st.subjectFigures}>{subject.questions} · {subject.accuracy}%</Text>
        {moved ? <Text style={[st.change, { color: up ? colors.ok : colors.bad }]}>{up ? "↑" : "↓"} {Math.abs(subject.change ?? 0)}</Text> : null}
      </View>
      <ProgressBar percent={subject.accuracy} />
    </View>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  head: { flexDirection: "row", justifyContent: "space-between", alignItems: "baseline", gap: 10, flexWrap: "wrap" },
  title: { fontSize: 16, fontWeight: "700", color: colors.forest },
  line: { fontSize: 17, lineHeight: 26, color: colors.ink },
  toggle: { flexDirection: "row", alignItems: "center", gap: 6, alignSelf: "flex-start", paddingVertical: 6, minHeight: 40 },
  toggleText: { color: colors.forest, fontWeight: "700", fontSize: 15, textDecorationLine: "underline" },
  chevron: { color: colors.forest, fontSize: 16, fontWeight: "700" },
  figures: { flexDirection: "row", flexWrap: "wrap", gap: 10 },
  figure: { width: "47%", flexGrow: 1, gap: 2, borderWidth: 1, borderColor: colors.line, borderRadius: 12, padding: 10, backgroundColor: colors.paper },
  figureValue: { fontSize: 22, fontWeight: "700", color: colors.forest },
  h3: { fontSize: 14, fontWeight: "700", color: colors.forest },
  subject: { gap: 4 },
  subjectTop: { flexDirection: "row", alignItems: "center", gap: 8 },
  subjectName: { flex: 1, fontSize: 14, color: colors.ink },
  subjectFigures: { fontSize: 13, color: colors.muted, fontVariant: ["tabular-nums"] },
  change: { fontSize: 13, fontWeight: "700", fontVariant: ["tabular-nums"] },
}));
