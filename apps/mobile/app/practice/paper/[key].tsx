/**
 * Full previous-year paper in exam conditions (same as the website's /practice/paper/<key>):
 * every question in the paper's own order, one timer for the whole paper, free navigation,
 * exam marking (+4 / −1), answers and explanations shown only at the end.
 */
import { Link, Stack, useLocalSearchParams, type Href } from "expo-router";
import { useEffect, useMemo, useState } from "react";
import { Alert, Image, Pressable, StyleSheet, Text, View } from "react-native";
import { answerStatus, assemblePapers, formatClock, isPyqEntry, optionLetter, remainingSeconds, scorePaper, type PaperScore, type PoolQuestion } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, Eyebrow, Loading, Notice, P, Screen } from "../../../src/components/ui";
import { hrefFor, titleOf } from "../../../src/links";
import { useApp } from "../../../src/providers";
import { SITE_URL } from "../../../src/site";
import { useColors, themed } from "../../../src/theme";
import { useAsync } from "../../../src/use-content";

type RefLink = { href: Href; label: string };

/** Links for every ref the questions cite (whole content ids, or verse ids inside a chapter). Loaded only for the review. */
async function refLinksFor(questions: PoolQuestion[]): Promise<Record<string, RefLink>> {
  const out: Record<string, RefLink> = {};
  const byChapter = new Map<string, Set<string>>();
  for (const ref of new Set(questions.flatMap((q) => q.refs ?? []))) {
    const e = content.entry(ref);
    if (e) {
      const href = hrefFor(e);
      if (href) out[ref] = { href, label: titleOf(e) };
      continue;
    }
    const chapterId = ref.slice(0, ref.lastIndexOf("."));
    if (content.entry(chapterId)?.kind !== "samhita_chapter") continue;
    byChapter.set(chapterId, (byChapter.get(chapterId) ?? new Set()).add(ref));
  }
  for (const [chapterId, want] of byChapter) {
    const ch = await content.get(chapterId, "samhita_chapter");
    for (const v of ch.verses)
      for (const key of [v.verse_id, v.legacy_id])
        if (key && want.has(key)) out[key] = { href: { pathname: "/samhita/[id]", params: { id: chapterId, verse: v.verse_id } }, label: `${ch.text_title_hi} ${ch.chapter_no}.${v.label} · ${ch.title_hi}` };
  }
  return out;
}

export default function PaperScreen() {
  const { key } = useLocalSearchParams<{ key: string }>();
  const { t, locale } = useApp();
  const hi = locale === "hi";
  const p = useAsync(async () => assemblePapers(await content.getMany("assessment", isPyqEntry)).find((x) => x.key === key), [key]);
  if (p === null) return <Loading />;
  if (!p) return <Screen><P>Not found</P></Screen>;
  const title = `${p.paper.exam} ${p.paper.year} ${p.paper.stream}`;
  return (
    <Screen>
      <Stack.Screen options={{ title }} />
      <Notice>
        {`${p.paper.attribution}. ${hi ? "परीक्षा तिथि" : "Exam date"}: ${p.paper.exam_date}. ${p.paper.total_questions} ${hi ? "प्रश्न" : "questions"}, ${p.paper.duration_minutes} ${hi ? "मिनट" : "minutes"}, +${p.paper.marks_correct} / ${p.paper.marks_wrong}. ${hi ? `${p.questions.length} प्रश्न शामिल (अंग्रेज़ी संस्करण)।` : `${p.questions.length} of ${p.paper.total_questions} questions included (English version).`}`}
      </Notice>
      <FullPaper
        questions={p.questions}
        durationMinutes={p.paper.duration_minutes}
        totalInPaper={p.paper.total_questions}
        marking={{ correct: p.paper.marks_correct, wrong: p.paper.marks_wrong }}
        legend={t("pyq_numbers_legend")}
      />
    </Screen>
  );
}

function FullPaper({ questions, durationMinutes, marking, totalInPaper, legend }: { questions: PoolQuestion[]; durationMinutes: number; marking: { correct: number; wrong: number }; totalInPaper: number; legend: string }) {  const colors = useColors();
  const st = useSt();

  const { locale } = useApp();
  const hi = locale === "hi";
  const [started, setStarted] = useState(false);
  const [startedAt, setStartedAt] = useState(0);
  const [now, setNow] = useState(0);
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, string | null>>({});
  const [result, setResult] = useState<PaperScore | null>(null);
  // the official time scaled to the questions that are actually here
  const seconds = Math.round((durationMinutes * 60 * questions.length) / Math.max(1, totalInPaper));
  const left = started ? remainingSeconds(startedAt, seconds, now) : seconds;
  const refLinks = useAsync(async () => (result ? refLinksFor(questions) : {}), [result, questions]);

  useEffect(() => {
    if (!started || result) return;
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(id);
  }, [started, result]);
  const finish = () => setResult(scorePaper(questions, answers, marking));
  useEffect(() => {
    if (started && !result && left === 0) setResult(scorePaper(questions, answers, marking));
  }, [left, started, result, questions, answers, marking]);

  const answered = useMemo(() => Object.values(answers).filter((v) => v != null).length, [answers]);

  if (!started)
    return (
      <Card style={{ alignItems: "center" }}>
        <Text style={st.lead}>{`${questions.length} ${hi ? "प्रश्न" : "questions"} · ${formatClock(seconds)} · +${marking.correct} / ${marking.wrong}`}</Text>
        {questions.length < totalInPaper ? (
          <P small muted style={{ textAlign: "center" }}>
            {hi ? `मूल प्रश्नपत्र में ${totalInPaper} प्रश्न हैं; समय शामिल प्रश्नों के अनुपात में घटाया गया है।` : `The original paper has ${totalInPaper} questions; the time is scaled to the questions included here.`}
          </P>
        ) : null}
        <Button title={hi ? "पेपर शुरू करें" : "Start paper"} onPress={() => { const n = Date.now(); setStartedAt(n); setNow(n); setStarted(true); }} />
      </Card>
    );

  if (result)
    return (
      <View style={{ gap: 12 }}>
        <Card style={{ alignItems: "center" }}>
          <Eyebrow>{hi ? "आपका स्कोर" : "Your score"}</Eyebrow>
          <Text style={st.score}>{result.score} / {result.max_score}</Text>
          <P muted small style={{ textAlign: "center" }}>
            {`${hi ? "सही" : "Correct"}: ${result.correct} · ${hi ? "गलत" : "Wrong"}: ${result.incorrect} · ${hi ? "छोड़े" : "Skipped"}: ${result.unanswered}`}
            {result.dropped > 0 ? ` · ${hi ? "ड्रॉप (पूरे अंक)" : "Dropped (full marks)"}: ${result.dropped}` : ""}
            {result.unkeyed > 0 ? ` · ${hi ? "उत्तर अप्रकाशित (अंक नहीं)" : "No official answer (not scored)"}: ${result.unkeyed}` : ""}
          </P>
          <Button title={hi ? "फिर से करें" : "Try again"} onPress={() => { setAnswers({}); setResult(null); setIndex(0); setStarted(false); }} />
        </Card>
        <Text style={st.h2} accessibilityRole="header">{hi ? "उत्तरों की समीक्षा" : "Review answers"}</Text>
        {questions.map((q) => <PaperQuestion key={q.question_id} q={q} selected={answers[q.question_id] ?? null} review refLinks={refLinks ?? {}} />)}
      </View>
    );

  const q = questions[index];
  if (!q) return null;
  return (
    <View style={{ gap: 12 }}>
      <View style={st.bar}>
        <Text style={st.barText}>{`Q${q.source_number ?? index + 1} · ${index + 1} / ${questions.length} · ${hi ? "उत्तर दिए" : "answered"} ${answered}`}</Text>
        <Text style={[st.timer, left < 300 && { color: colors.bad }]} accessibilityLiveRegion="polite">{formatClock(left)}</Text>
      </View>
      <PaperQuestion q={q} selected={answers[q.question_id] ?? null} onSelect={(o) => setAnswers((a) => ({ ...a, [q.question_id]: a[q.question_id] === o ? null : o }))} />
      <View style={st.nav}>
        <Button small variant="ghost" title={hi ? "पिछला" : "Previous"} disabled={index === 0} onPress={() => setIndex((i) => i - 1)} />
        {index < questions.length - 1 ? <Button small title={hi ? "अगला" : "Next"} onPress={() => setIndex((i) => i + 1)} /> : null}
        <Button
          small
          variant="ghost"
          title={hi ? "जमा करें" : "Submit"}
          onPress={() =>
            Alert.alert(hi ? "पेपर जमा करें?" : "Submit the paper?", hi ? `${questions.length} में से ${answered} उत्तर दिए।` : `${answered} of ${questions.length} answered.`, [
              { text: hi ? "रद्द करें" : "Cancel", style: "cancel" },
              { text: hi ? "जमा करें" : "Submit", onPress: finish },
            ])
          }
        />
      </View>
      <View style={st.grid} accessibilityLabel="Questions">
        {questions.map((x, i) => (
          <Pressable
            key={x.question_id}
            onPress={() => setIndex(i)}
            accessibilityRole="button"
            accessibilityState={{ selected: i === index }}
            accessibilityLabel={`${hi ? "प्रश्न" : "Question"} ${x.source_number ?? i + 1}${answers[x.question_id] ? (hi ? ", उत्तर दिया" : ", answered") : ""}`}
            style={[st.cell, answers[x.question_id] ? st.cellDone : null, i === index && st.cellCurrent]}
          >
            <Text style={[st.cellText, answers[x.question_id] ? { color: colors.onForest } : null]}>{x.source_number ?? i + 1}</Text>
          </Pressable>
        ))}
      </View>
      {questions.length < totalInPaper ? <P small muted>{legend}</P> : null}
    </View>
  );
}

function PaperQuestion({ q, selected, onSelect, review, refLinks = {} }: { q: PoolQuestion; selected: string | null; onSelect?: (id: string) => void; review?: boolean; refLinks?: Record<string, RefLink> }) {  const colors = useColors();
  const st = useSt();

  const { t, locale } = useApp();
  const hi = locale === "hi";
  const status = answerStatus(q);
  const links = (q.refs ?? []).flatMap((r) => (refLinks[r] ? [{ r, l: refLinks[r]! }] : []));
  return (
    <Card>
      <Text style={st.prompt}><Text style={{ fontWeight: "700" }}>{q.source_number}. </Text>{q.prompt_hi}</Text>
      {q.figure ? <Image source={{ uri: q.figure.src.startsWith("/") ? `${SITE_URL}${q.figure.src}` : q.figure.src }} accessibilityLabel={q.figure.alt} style={st.figure} resizeMode="contain" /> : null}
      <View style={{ gap: 8 }} accessibilityRole="radiogroup">
        {q.options.map((o, i) => {
          const correct = q.correct_option_ids.includes(o.option_id);
          const chosen = selected === o.option_id;
          const wrong = review && status === "official" && chosen && !correct;
          const marks = review && status !== "not_published" ? [chosen ? t("pyq_your_answer") : null, correct ? t("pyq_correct_answer") : null].filter(Boolean).join(", ") : "";
          return (
            <Pressable
              key={o.option_id}
              disabled={!onSelect}
              onPress={() => onSelect?.(o.option_id)}
              accessibilityRole="radio"
              accessibilityState={{ checked: chosen, disabled: !onSelect }}
              accessibilityLabel={`${optionLetter(i)}. ${o.text_hi}${marks ? `, ${marks}` : ""}`}
              style={[st.option, chosen && st.optSel, review && correct && st.optOk, wrong && st.optBad]}
            >
              <Text style={st.optKey}>{optionLetter(i)}</Text>
              <Text style={st.optText}>{o.text_hi}</Text>
              {review && status !== "not_published" && (correct || chosen) ? <Text style={[st.mark, { color: correct ? colors.ok : colors.bad }]}>{correct ? "✓" : "✗"}</Text> : null}
            </Pressable>
          );
        })}
      </View>
      {review ? (
        <P small muted>
          {status === "dropped" ? (hi ? "NTA ने यह प्रश्न ड्रॉप किया — सभी को पूरे अंक" : "Dropped by NTA — full marks to every candidate") : ""}
          {status === "not_published" ? (hi ? "उत्तर आधिकारिक रूप से प्रकाशित नहीं" : "Answer not officially published") : ""}
          {status === "official" ? (selected == null ? (hi ? "छोड़ा" : "Skipped") : q.correct_option_ids.includes(selected) ? (hi ? "✓ सही" : "✓ Correct") : hi ? "✗ गलत" : "✗ Wrong") : ""}
          {q.correct_option_ids.length > 1 ? ` · ${hi ? "NTA ने एक से अधिक विकल्प सही माने" : "NTA accepted more than one option"}` : ""}
        </P>
      ) : null}
      {review && q.explanation_hi ? <P small><Text style={{ fontWeight: "700" }}>{t("pyq_explanation")}: </Text>{q.explanation_hi}</P> : null}
      {review && links.length ? (
        <View style={{ gap: 4 }}>
          <P small><Text style={{ fontWeight: "700" }}>{t("pyq_source")}:</Text></P>
          {links.map(({ r, l }) => (
            <Link key={r} href={l.href} asChild>
              <Pressable accessibilityRole="link"><Text style={st.ref}>{l.label} →</Text></Pressable>
            </Link>
          ))}
        </View>
      ) : null}
    </Card>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  lead: { fontSize: 17, fontWeight: "700", color: colors.ink, textAlign: "center" },
  score: { fontSize: 34, fontWeight: "700", color: colors.forest },
  h2: { fontSize: 18, fontWeight: "700", color: colors.forest },
  bar: { flexDirection: "row", justifyContent: "space-between", alignItems: "center", gap: 8 },
  barText: { color: colors.muted, fontSize: 13, flex: 1 },
  timer: { fontSize: 18, fontWeight: "700", color: colors.forest, fontVariant: ["tabular-nums"] },
  nav: { flexDirection: "row", gap: 10, flexWrap: "wrap" },
  grid: { flexDirection: "row", flexWrap: "wrap", gap: 6 },
  cell: { width: 40, height: 36, borderRadius: 8, borderWidth: 1, borderColor: colors.line, alignItems: "center", justifyContent: "center", backgroundColor: colors.fieldBg },
  cellDone: { backgroundColor: colors.forest, borderColor: colors.forest },
  cellCurrent: { borderColor: colors.turmeric, borderWidth: 2 },
  cellText: { fontSize: 13, color: colors.ink, fontVariant: ["tabular-nums"] },
  prompt: { fontSize: 16, lineHeight: 25, color: colors.ink },
  figure: { width: "100%", height: 200 },
  option: { flexDirection: "row", gap: 10, alignItems: "flex-start", borderWidth: 1, borderColor: colors.line, borderRadius: 12, padding: 12, backgroundColor: colors.fieldBg },
  optSel: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  optOk: { borderColor: colors.ok, backgroundColor: colors.okSoft },
  optBad: { borderColor: colors.bad, backgroundColor: colors.badSoft },
  optKey: { fontWeight: "700", color: colors.forest, width: 18 },
  optText: { flex: 1, fontSize: 15, lineHeight: 22, color: colors.ink },
  mark: { fontWeight: "700", fontSize: 16 },
  ref: { color: colors.forest, textDecorationLine: "underline", fontSize: 14 },
}));
