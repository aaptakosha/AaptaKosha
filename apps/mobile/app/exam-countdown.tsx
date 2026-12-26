import { useState } from "react";
import { Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import {
  addDays,
  dayKey,
  examDayLabel,
  examPaceText,
  examPlan,
  examScopeKey,
  examScopeName,
  examScopes,
  isDayKey,
  parseExamScopeKey,
  subjectName,
  withExamDate,
  withoutExamDate,
  type ExamMeasure,
  type ExamPlan,
  type ExamScope,
  type Locale,
  type MessageKey,
} from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, Eyebrow, H2, Loading, Notice, P, ProgressBar, Screen, SectionTitle } from "../src/components/ui";
import { useApp } from "../src/providers";
import { themed, useColors } from "../src/theme";
import { useAsync } from "../src/use-content";

type T = (k: MessageKey) => string;

const MEASURE_LABEL: Record<ExamMeasure["kind"], MessageKey> = {
  chapters: "exam_measure_chapters",
  notes: "exam_measure_notes",
  questions: "exam_measure_questions",
};

/**
 * Exam countdown (Home card, and Me → Exam countdown): set a date for the year or for one subject,
 * and read the days left, today's target and one quiet line. The numbers come from
 * @aaptakosha/core — the same maths and wording as the website — and the panel under each card
 * shows where every number comes from.
 */
export default function ExamCountdownScreen() {
  const colors = useColors();
  const st = useSt();
  const { t, locale, data, ready, update } = useApp();
  const curricula = useAsync(() => content.getMany("curriculum"), []);
  const entries = content.registry.entries;
  const today = dayKey();
  const [chosen, setChosen] = useState<string | null>(null);
  const [date, setDate] = useState("");
  const [error, setError] = useState(false);

  if (!ready || !curricula) return <Screen><Loading /></Screen>;

  const saved = examScopes(data).map((scope) => examPlan(data, scope, entries, curricula, today));
  const fallback: ExamScope = saved.find((p) => p.status !== "date_passed")?.scope ?? { kind: "year", year: curricula[0]?.year ?? 1 };
  const selected = (chosen && parseExamScopeKey(chosen)) || fallback;
  const selectedKey = examScopeKey(selected);
  const selectedDate = saved.find((p) => p.scope_key === selectedKey)?.exam_date;

  const save = (value: string) => {
    if (!isDayKey(value)) {
      setError(true);
      return;
    }
    setError(false);
    update((d) => withExamDate(d, selected, value));
    setDate("");
    setChosen(selectedKey);
  };

  return (
    <Screen>
      <P muted>{t("exam_intro")}</P>

      <Card>
        <H2>{t("exam_scope_label")}</H2>
        {[...curricula]
          .sort((a, b) => a.year - b.year)
          .map((c) => (
            <View key={c.year} style={st.group}>
              <P small muted>{`${t("exam_scope_year")} ${c.year}`}</P>
              <View style={st.chips}>
                <PickChip
                  label={`${t("exam_scope_year")} ${c.year}`}
                  active={selectedKey === examScopeKey({ kind: "year", year: c.year })}
                  onPress={() => setChosen(examScopeKey({ kind: "year", year: c.year }))}
                />
                {c.subjects.map((s) => (
                  <PickChip
                    key={s.subject_id}
                    label={subjectName(s.subject_id, locale)}
                    active={selectedKey === examScopeKey({ kind: "subject", subjectId: s.subject_id })}
                    onPress={() => setChosen(examScopeKey({ kind: "subject", subjectId: s.subject_id }))}
                  />
                ))}
              </View>
            </View>
          ))}
      </Card>

      <Card>
        <H2>{t("exam_date_label")}</H2>
        <P small muted>{selectedDate ? `${examScopeName(locale, selected)} · ${examDayLabel(locale, selectedDate)}` : examScopeName(locale, selected)}</P>
        <View style={st.chips}>
          {[1, 2, 3].map((months) => {
            const d = addDays(today, months * 30);
            return <PickChip key={months} label={examDayLabel(locale, d)} active={false} onPress={() => save(d)} />;
          })}
        </View>
        <View style={st.row}>
          <TextInput
            value={date}
            onChangeText={(v) => {
              setDate(v);
              setError(false);
            }}
            placeholder="YYYY-MM-DD"
            placeholderTextColor={colors.muted}
            autoCapitalize="none"
            autoCorrect={false}
            keyboardType="numbers-and-punctuation"
            style={st.input}
            accessibilityLabel={t("exam_date_label")}
          />
          <Button title={t("save")} onPress={() => save(date)} />
        </View>
        {error ? <P small muted>YYYY-MM-DD</P> : null}
        {selectedDate ? <Button variant="ghost" small title={t("exam_remove")} onPress={() => update((d) => withoutExamDate(d, selected))} /> : null}
      </Card>

      <SectionTitle>{t("exam_next_paper")}</SectionTitle>
      {saved.length === 0 ? (
        <Notice>{t("exam_no_date")} {t("exam_no_date_hint")}</Notice>
      ) : (
        saved.map((plan) => (
          <PlanCard key={plan.scope_key} plan={plan} t={t} locale={locale} onRemove={() => update((d) => withoutExamDate(d, plan.scope))} />
        ))
      )}
    </Screen>
  );
}

function PickChip({ label, active, onPress }: { label: string; active: boolean; onPress: () => void }) {
  const colors = useColors();
  const st = useSt();
  return (
    <Pressable
      onPress={onPress}
      accessibilityRole="button"
      accessibilityState={{ selected: active }}
      style={({ pressed }) => [st.chip, active && st.chipOn, pressed && { opacity: 0.85 }]}
    >
      <Text style={[st.chipText, active && { color: colors.forest, fontWeight: "700" }]}>{label}</Text>
    </Pressable>
  );
}

/** One scope's card: days left, the quiet line, and (on request) the arithmetic behind it. */
function PlanCard({ plan, t, locale, onRemove }: { plan: ExamPlan; t: T; locale: Locale; onRemove: () => void }) {
  const st = useSt();
  const [showMath, setShowMath] = useState(false);
  const line = examPaceText(locale, plan);
  const name = examScopeName(locale, plan.scope);
  const done = plan.primary && plan.primary.total ? (plan.primary.done / plan.primary.total) * 100 : 0;
  return (
    <Card>
      <Eyebrow>{name}</Eyebrow>
      {plan.exam_date ? <P small muted>{examDayLabel(locale, plan.exam_date)}</P> : null}
      {plan.days_left !== undefined && plan.status !== "date_passed" ? (
        <View style={st.countRow}>
          <Text style={st.count}>{plan.days_left}</Text>
          <P small muted>{t(plan.days_left === 1 ? "exam_day_left" : "exam_days_left")}</P>
        </View>
      ) : null}

      {plan.status === "date_passed" ? (
        <P>{t("exam_date_passed")}</P>
      ) : plan.status === "exam_today" ? (
        <P>{t("exam_exam_today")}</P>
      ) : plan.status === "no_progress" ? (
        <>
          <P>{t("exam_no_progress")}</P>
          <P small muted>{t("exam_no_progress_hint")}</P>
        </>
      ) : plan.status === "no_content" ? (
        <P>{t("exam_no_content")}</P>
      ) : (
        <>
          {line ? <P>{line.head}</P> : null}
          {line ? <P small style={st.target}>{line.detail}</P> : null}
          <ProgressBar percent={done} />
        </>
      )}

      {plan.primary && plan.status !== "no_content" && plan.status !== "no_progress" ? (
        <>
          <Pressable onPress={() => setShowMath((v) => !v)} accessibilityRole="button" accessibilityState={{ expanded: showMath }} style={st.mathToggle}>
            <Text style={st.mathToggleText}>{t("exam_where_from")} {showMath ? "▾" : "▸"}</Text>
          </Pressable>
          {showMath ? (
            <View style={st.math}>
              {plan.measures.map((m) => (
                <View key={m.kind} style={st.mathRow}>
                  <Text style={st.mathLabel}>{t(MEASURE_LABEL[m.kind])}</Text>
                  <Text style={st.mathNum}>
                    {m.done}/{m.total} · {m.remaining} {t("exam_left")} · {m.per_day} {t("exam_per_day")} · {t("exam_line_today")} {m.expected_done}
                  </Text>
                </View>
              ))}
              <P small muted>{t("exam_units")}: {plan.content.units.with_material} / {plan.content.units.total}</P>
              <P small muted>{t("exam_set_on")} {plan.set_on ? examDayLabel(locale, plan.set_on) : ""} · {plan.span_days} {t("exam_span")}</P>
              <P small muted>{t("exam_rule")}</P>
            </View>
          ) : null}
        </>
      ) : null}

      <Button variant="ghost" small title={t("exam_remove")} onPress={onRemove} />
    </Card>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  group: { gap: 6, marginBottom: 10 },
  chips: { flexDirection: "row", flexWrap: "wrap", gap: 8, marginTop: 6 },
  chip: { borderWidth: 1, borderColor: colors.line, backgroundColor: colors.paper, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 7, minHeight: 34, justifyContent: "center" },
  chipOn: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  chipText: { fontSize: 13.5, color: colors.ink },
  row: { flexDirection: "row", gap: 10, alignItems: "center", marginTop: 10 },
  input: { flex: 1, minHeight: 46, borderWidth: 1, borderColor: colors.line, borderRadius: 10, paddingHorizontal: 12, backgroundColor: colors.card, color: colors.ink, fontSize: 16 },
  countRow: { flexDirection: "row", alignItems: "baseline", gap: 8 },
  count: { fontSize: 40, fontWeight: "700", color: colors.forest, lineHeight: 44 },
  target: { fontWeight: "700" },
  mathToggle: { paddingVertical: 8 },
  mathToggleText: { color: colors.forest, fontWeight: "700" },
  math: { gap: 6, borderTopWidth: 1, borderTopColor: colors.line, paddingTop: 8 },
  mathRow: { gap: 2 },
  mathLabel: { fontSize: 13, fontWeight: "700", color: colors.ink },
  mathNum: { fontSize: 13, color: colors.muted },
}));
