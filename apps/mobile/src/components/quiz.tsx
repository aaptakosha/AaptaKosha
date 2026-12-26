import { useEffect, useMemo, useRef, useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import {
  buildMockTest,
  chapterIdOfVerse,
  countLabel,
  formatClock,
  newId,
  optionLetter,
  recordAttempt,
  remainingSeconds,
  scoreQuiz,
  withShuffledOptions,
  type PoolQuestion,
  type QuizScore,
  type Verse,
} from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { useApp } from "../providers";
import { useColors, themed } from "../theme";
import { Button, Card, Eyebrow, P, ProgressBar, Sanskrit } from "./ui";

type Props = {
  questions: PoolQuestion[];
  mode: "practice" | "mock";
  assessmentId?: string;
  subjectIds: string[];
  mock?: { count: number; secondsPerQuestion: number };
};

const chapterIds = content.list("samhita_chapter").map((e) => e.content_id);

function useSourceVerse(q: PoolQuestion | undefined, show: boolean): Verse | undefined {
  const [verse, setVerse] = useState<Verse>();
  useEffect(() => {
    setVerse(undefined);
    if (!q || !show) return;
    const ref = (q.refs ?? []).find((r) => chapterIdOfVerse(r, chapterIds));
    const chapterId = ref ? chapterIdOfVerse(ref, chapterIds) : undefined;
    if (!ref || !chapterId) return;
    let alive = true;
    content.verse(chapterId, ref).then((r) => alive && setVerse(r?.verse));
    return () => {
      alive = false;
    };
  }, [q, show]);
  return verse;
}

export function Quiz({ questions: all, mode, assessmentId, subjectIds, mock }: Props) {  const colors = useColors();
  const st = useSt();

  const { t, update, locale } = useApp();
  // One seed per attempt: options are shuffled once and stay stable for that attempt.
  const [seed, setSeed] = useState<string>(() => newId());
  const [started, setStarted] = useState(mode === "practice");
  const [startedAt, setStartedAt] = useState(() => Date.now());
  const [now, setNow] = useState(() => Date.now());
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, string | null>>({});
  const [revealed, setRevealed] = useState<Record<string, boolean>>({});
  const [result, setResult] = useState<QuizScore | null>(null);
  const saved = useRef(false);

  const test = useMemo(
    () => (mode === "mock" && mock && started ? buildMockTest(all, { count: mock.count, secondsPerQuestion: mock.secondsPerQuestion, seed }) : null),
    [mode, mock, all, seed, started],
  );
  const practice = useMemo(() => (mode === "practice" ? withShuffledOptions(all, seed) : null), [mode, all, seed]);
  const questions = test ? test.questions : (practice ?? []);
  const q = questions[index];
  const left = test ? remainingSeconds(startedAt, test.duration_seconds, now) : 0;
  const isRevealed = mode === "practice" && !!q && !!revealed[q.question_id];

  useEffect(() => {
    if (!test || result) return;
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(id);
  }, [test, result]);

  const finish = () => {
    const score = scoreQuiz(questions, answers);
    setResult(score);
    if (saved.current) return;
    saved.current = true;
    const completed = new Date();
    update((d) =>
      recordAttempt(d, {
        id: newId(),
        mode,
        assessment_id: assessmentId,
        subject_ids: subjectIds,
        total: score.total,
        correct: score.correct,
        score: score.score,
        max_score: score.max_score,
        duration_seconds: Math.round((completed.getTime() - startedAt) / 1000),
        answers,
        started_at: new Date(startedAt).toISOString(),
        completed_at: completed.toISOString(),
      }),
    );
  };

  useEffect(() => {
    if (test && started && !result && left === 0) finish();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [left, test, started, result]);

  const restart = () => {
    saved.current = false;
    setAnswers({});
    setRevealed({});
    setResult(null);
    setIndex(0);
    setStartedAt(Date.now());
    setNow(Date.now());
    setSeed(newId());
  };

  if (mode === "mock" && !started) {
    const n = Math.min(mock?.count ?? 0, all.length);
    return (
      <Card style={{ alignItems: "center" }}>
        <P>{countLabel(locale, n, "questions")} · {formatClock(n * (mock?.secondsPerQuestion ?? 60))}</P>
        <Button title={t("start")} onPress={() => { setSeed(newId()); setStarted(true); setStartedAt(Date.now()); setNow(Date.now()); }} />
      </Card>
    );
  }

  if (result) {
    return (
      <View style={{ gap: 12 }}>
        <Card style={{ alignItems: "center" }}>
          <Eyebrow>{t("your_score")}</Eyebrow>
          <Text style={st.score}>{result.correct} / {result.total}</Text>
          <P muted>{result.percent}% · {t("unanswered")}: {result.unanswered}</P>
          <Button title={t("try_again")} onPress={restart} />
        </Card>
        {questions.map((qq, i) => (
          <QuestionCard key={qq.question_id} q={qq} n={i + 1} selected={answers[qq.question_id] ?? null} revealed />
        ))}
      </View>
    );
  }

  if (!q) return null;
  const selected = answers[q.question_id] ?? null;
  return (
    <View style={{ gap: 12 }}>
      <View style={st.bar}>
        <Text style={st.barText}>{index + 1} / {questions.length}</Text>
        {test && <Text style={[st.barText, left < 60 && { color: colors.bad }]}>{t("time_left")}: {formatClock(left)}</Text>}
      </View>
      <ProgressBar percent={((index + 1) / questions.length) * 100} />
      <QuestionCard q={q} n={index + 1} selected={selected} revealed={isRevealed} onSelect={(o) => !isRevealed && setAnswers((a) => ({ ...a, [q.question_id]: o }))} />
      <View style={st.nav}>
        <Button variant="ghost" title={t("previous")} disabled={index === 0} onPress={() => setIndex((i) => i - 1)} />
        {mode === "practice" && !isRevealed ? (
          <Button title={t("check_answer")} disabled={!selected} onPress={() => setRevealed((r) => ({ ...r, [q.question_id]: true }))} />
        ) : index < questions.length - 1 ? (
          <Button title={t("next")} onPress={() => setIndex((i) => i + 1)} />
        ) : (
          <Button title={t("submit")} variant="accent" onPress={finish} />
        )}
      </View>
    </View>
  );
}

function QuestionCard({ q, n, selected, revealed, onSelect }: { q: PoolQuestion; n: number; selected: string | null; revealed: boolean; onSelect?: (id: string) => void }) {  const colors = useColors();
  const st = useSt();

  const { t } = useApp();
  const source = useSourceVerse(q, revealed);
  const ok = selected != null && q.correct_option_ids.includes(selected);
  return (
    <Card>
      <Text style={st.prompt}><Text style={{ color: colors.turmeric }}>{n}. </Text>{q.prompt_hi}</Text>
      {q.tags?.length ? <Text style={{ color: colors.muted, fontSize: 12 }}>{q.tags.join(" · ")}</Text> : null}
      <View style={{ gap: 8 }} accessibilityRole="radiogroup">
        {q.options.map((o, i) => {
          const correct = q.correct_option_ids.includes(o.option_id);
          const isSel = selected === o.option_id;
          return (
            <Pressable
              key={o.option_id}
              accessibilityRole="radio"
              accessibilityState={{ checked: isSel }}
              disabled={!onSelect}
              onPress={() => onSelect?.(o.option_id)}
              style={[st.option, isSel && st.optSel, revealed && correct && st.optOk, revealed && isSel && !correct && st.optBad]}
            >
              <Text style={st.optKey}>{optionLetter(i)}</Text>
              <Text style={st.optText}>{o.text_hi}</Text>
              {revealed && (correct || isSel) ? (
                <Text
                  style={[st.optMark, { color: correct ? colors.ok : colors.bad }]}
                  accessibilityLabel={[isSel ? t("pyq_your_answer") : null, correct ? t("pyq_correct_answer") : null].filter(Boolean).join(", ")}
                >
                  {correct ? "✓" : "✗"}
                </Text>
              ) : null}
            </Pressable>
          );
        })}
      </View>
      {revealed && (
        <View style={[st.feedback, { backgroundColor: ok ? colors.okSoft : colors.badSoft }]}>
          <Text style={{ fontWeight: "700" }}>{selected == null ? t("unanswered") : ok ? `✓ ${t("correct")}` : `✗ ${t("incorrect")}`}</Text>
          {q.explanation_hi ? <P><Text style={{ fontWeight: "700" }}>{t("explanation")}: </Text>{q.explanation_hi}</P> : null}
          {source ? (
            <View style={{ gap: 4, marginTop: 6 }}>
              <Eyebrow>{t("source_verse")} {source.label}</Eyebrow>
              <Sanskrit>{source.sanskrit}</Sanskrit>
              {source.anuvad_hi ? <P>{source.anuvad_hi}</P> : null}
            </View>
          ) : null}
        </View>
      )}
    </Card>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  bar: { flexDirection: "row", justifyContent: "space-between" },
  barText: { fontWeight: "700", color: colors.forest },
  optMark: { fontWeight: "700", fontSize: 16, marginLeft: "auto", paddingLeft: 8 },
  prompt: { fontSize: 17, fontWeight: "600", color: colors.ink, lineHeight: 26 },
  option: { flexDirection: "row", gap: 10, borderWidth: 1, borderColor: colors.line, borderRadius: 12, padding: 12, backgroundColor: colors.fieldBg },
  optSel: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  optOk: { borderColor: colors.ok, backgroundColor: colors.okSoft },
  optBad: { borderColor: colors.bad, backgroundColor: colors.badSoft },
  optKey: { fontWeight: "700", color: colors.muted },
  optText: { flex: 1, fontSize: 15, lineHeight: 23, color: colors.ink },
  feedback: { borderRadius: 10, padding: 12, gap: 4 },
  nav: { flexDirection: "row", justifyContent: "space-between", gap: 8 },
  score: { fontSize: 40, fontWeight: "700", color: colors.forest },
}));
