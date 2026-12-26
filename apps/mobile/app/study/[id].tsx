import { router, Stack, useLocalSearchParams } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { curriculumVersesInOrder, noteReviewBadge, type CurriculumChapter, type StudyModule, type StudyNote } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Markdown } from "../../src/components/markdown";
import { Button, Card, Eyebrow, H1, H2, Loading, P, Sanskrit, Screen, useS } from "../../src/components/ui";
import { ReviewBadge } from "../../src/components/review-badge";
import { VerseActions } from "../../src/components/verse-actions";
import { titleOf } from "../../src/links";
import { useApp } from "../../src/providers";
import { useScrollProgress } from "../../src/scroll-progress";
import { useColors, themed } from "../../src/theme";
import { useContent } from "../../src/use-content";

const KINDS = new Set(["study_note", "study_module", "curriculum_chapter"]);

/** Study notes, study modules and NCISM curriculum chapters (bundled, offline). */
export default function StudyScreen() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const entry = id ? content.entry(id) : undefined;
  const ok = !!entry && KINDS.has(entry.kind);
  const { doc, error } = useContent(ok ? id : undefined);
  const progress = useScrollProgress(ok ? id : undefined, !!doc);

  if (!ok) return <Screen><P>Not found: {id}</P></Screen>;
  if (error) return <Screen><P>{error}</P></Screen>;
  if (!doc) return <Loading />;

  return (
    <Screen scrollProps={progress}>
      <Stack.Screen options={{ title: titleOf(entry) }} />
      {doc.kind === "study_note" ? <Note doc={doc} /> : doc.kind === "study_module" ? <Module doc={doc} /> : doc.kind === "curriculum_chapter" ? <Chapter doc={doc} /> : null}
    </Screen>
  );
}

function Note({ doc }: { doc: StudyNote }) {
  return (
    <>
      <ReviewBadge badge={noteReviewBadge(doc)} />
      <VerseActions contentId={doc.content_id} label={doc.title} />
      <Markdown source={doc.body_md} />
      {doc.related?.samhita ? <Button small title={doc.related.samhita.startsWith("sarangadhara") ? "📜 शार्ङ्गधर संहिता →" : "📜 संहिता अध्याय →"} onPress={() => router.push({ pathname: "/samhita/[id]", params: { id: doc.related!.samhita! } })} /> : null}
      {doc.related?.assessment ? <Button small title="✅ Practice" onPress={() => router.push({ pathname: "/practice/[id]", params: { id: doc.related!.assessment! } })} /> : null}
      {doc.related?.dravya ? <Button small title="🌿 द्रव्य कार्ड →" onPress={() => router.push("/dravya")} /> : null}
    </>
  );
}

function Table({ headers, rows }: { headers: string[]; rows: string[][] }) {  const colors = useColors();
  const s = useS();
  const st = useSt();

  return (
    <View style={st.table}>
      {[headers, ...rows].map((r, i) => (
        <View key={i} style={[st.tr, i === 0 && { backgroundColor: colors.forestSoft }]}>
          {r.map((c, j) => <Text key={j} style={[st.td, i === 0 && { fontWeight: "700" }]}>{c}</Text>)}
        </View>
      ))}
    </View>
  );
}

function Module({ doc }: { doc: StudyModule }) {
  const s = useS();  const st = useSt();

  const { t } = useApp();
  const rel = doc.related ?? {};
  return (
    <>
      {doc.subtitle_hi ? <Eyebrow>{doc.subtitle_hi}</Eyebrow> : null}
      <H1>{doc.title_hi}</H1>
      {doc.terminology_note_hi ? <P muted>{doc.terminology_note_hi}</P> : null}
      <VerseActions contentId={doc.content_id} label={doc.title_hi} />
      <Card>
        <H2>{t("quick_revision")}</H2>
        {doc.quick_revision.map((q) => (
          <P key={q.term}><Text style={{ fontWeight: "700" }}>{q.term}: </Text>{q.meaning}</P>
        ))}
      </Card>
      {doc.tables.map((tb) => (
        <Card key={tb.title}>
          <H2>{tb.title}</H2>
          <Table headers={tb.headers} rows={tb.rows} />
        </Card>
      ))}
      {doc.exam_zone ? (
        <Card>
          <H2>{t("exam_focus")}</H2>
          {Object.entries(doc.exam_zone).map(([k, qs]) => (
            <View key={k} style={{ gap: 2 }}>
              <Text style={s.layerLabel}>{k.toUpperCase()}</Text>
              {qs.map((q, i) => <P key={q}>{i + 1}. {q}</P>)}
            </View>
          ))}
        </Card>
      ) : null}
      {doc.active_recall?.length ? (
        <Card>
          <H2>{t("active_recall")}</H2>
          {doc.active_recall.map((q) => <P key={q}>• {q}</P>)}
        </Card>
      ) : null}
      <View style={st.actions}>
        {rel.deck ? <Button small title={`🃏 ${t("nav_flashcards")}`} onPress={() => router.push({ pathname: "/flashcards", params: { deck: rel.deck } })} /> : null}
        {rel.assessment ? <Button small title={`✅ ${t("nav_practice")}`} onPress={() => router.push({ pathname: "/practice/[id]", params: { id: rel.assessment } })} /> : null}
        {rel.note ? <Button small variant="ghost" title={`📖 ${t("study_notes")}`} onPress={() => router.push({ pathname: "/study/[id]", params: { id: rel.note } })} /> : null}
      </View>
    </>
  );
}

function Chapter({ doc }: { doc: CurriculumChapter }) {
  const s = useS();  const st = useSt();

  const { t } = useApp();
  const verses = curriculumVersesInOrder(doc);
  const samhita = doc.samhita_ref && content.has(doc.samhita_ref) ? doc.samhita_ref : undefined;
  return (
    <>
      <Eyebrow>{doc.subject_id}{doc.text ? ` · ${doc.text}` : ""} · {doc.chapter_code}</Eyebrow>
      <H1>{doc.title_en}</H1>
      {doc.scope_note ? <P muted>{doc.scope_note}</P> : null}
      {samhita ? <Button small title="📜 हिन्दी अनुवाद · व्याख्या · टीका →" onPress={() => router.push({ pathname: "/samhita/[id]", params: { id: samhita } })} /> : null}
      <VerseActions contentId={doc.content_id} label={doc.title_en} />
      <Card>
        <H2>{t("learning_outcomes")}</H2>
        {doc.learning_outcomes.map((x) => <P key={x}>• {x}</P>)}
      </Card>
      {doc.sections.map((sec) => (
        <Card key={sec.section_id}>
          <H2>{sec.title}{sec.verse_range ? ` (${sec.verse_range})` : ""}</H2>
          {sec.paragraphs?.map((p, i) => <P key={i}>{p}</P>)}
          {sec.focus ? <P muted>{sec.focus}</P> : null}
        </Card>
      ))}
      {verses.map((v) => (
        <Card key={v.verse_id}>
          <Text style={st.label}>{v.label}</Text>
          <Sanskrit>{v.sanskrit}</Sanskrit>
          {v.meaning_en ? (<><Text style={s.layerLabel}>{t("meaning")}</Text><P>{v.meaning_en}</P></>) : null}
          {v.note ? <P muted small>{v.note}</P> : null}
          <VerseActions contentId={doc.content_id} verseId={v.verse_id} label={v.label} />
        </Card>
      ))}
      <Card>
        <H2>{t("key_terms")}</H2>
        <P>{doc.key_terms.join(" · ")}</P>
      </Card>
      <Card>
        <H2>{t("exam_focus")}</H2>
        {doc.exam_focus.map((x) => <P key={x}>• {x}</P>)}
      </Card>
    </>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  table: { borderWidth: 1, borderColor: colors.line, borderRadius: 8, overflow: "hidden" },
  tr: { flexDirection: "row", borderBottomWidth: 1, borderBottomColor: colors.line },
  td: { flex: 1, padding: 6, fontSize: 14, color: colors.ink },
  actions: { flexDirection: "row", gap: 8, flexWrap: "wrap" },
  label: { fontWeight: "700", color: colors.turmeric },
}));
