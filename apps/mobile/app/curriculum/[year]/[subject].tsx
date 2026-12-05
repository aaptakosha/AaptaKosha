import { Link, Stack, useLocalSearchParams } from "expo-router";
import { useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import type { Curriculum, CurriculumNode } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, H1, H2, LinkRow, Loading, P, Pill, Screen } from "../../../src/components/ui";
import { hrefFor, titleOf } from "../../../src/links";
import { useApp } from "../../../src/providers";
import { colors } from "../../../src/theme";
import { useAsync } from "../../../src/use-content";

function Node({ n, depth }: { n: CurriculumNode; depth: number }) {
  const { t } = useApp();
  const [open, setOpen] = useState(depth < 1);
  const kids = n.children ?? [];
  const links = (n.content_ids ?? []).map((id) => content.entry(id)).filter((e) => !!e);
  return (
    <View style={{ marginLeft: depth ? 12 : 0, gap: 4 }}>
      <Pressable
        onPress={() => kids.length && setOpen((o) => !o)}
        accessibilityRole={kids.length ? "button" : undefined}
        accessibilityState={kids.length ? { expanded: open } : undefined}
        style={st.nodeRow}
      >
        <Text style={st.code}>{kids.length ? (open ? "▾ " : "▸ ") : "• "}{n.code}</Text>
        <Text style={[st.name, depth === 0 && { fontWeight: "700" }]}>{n.name}</Text>
      </Pressable>
      {n.term || n.marks ? (
        <View style={st.pills}>
          {n.term ? <Pill text={`${t("term")} ${n.term}`} /> : null}
          {n.marks ? <Pill text={`${n.marks} marks`} /> : null}
        </View>
      ) : null}
      {links.length ? (
        <View style={st.pills}>
          {links.map((e) => {
            const href = hrefFor(e);
            return href ? (
              <Link key={e.content_id} href={href} asChild>
                <Pressable accessibilityRole="link" style={st.chip}>
                  <Text style={st.chipText}>{e.kind === "assessment" ? "✅ " : "📖 "}{titleOf(e)}</Text>
                </Pressable>
              </Link>
            ) : null;
          })}
        </View>
      ) : null}
      {open ? kids.map((c) => <Node key={c.node_id} n={c} depth={depth + 1} />) : null}
    </View>
  );
}

/** One NCISM subject: its syllabus tree with links into bundled study material. */
export default function SubjectScreen() {
  const { year, subject } = useLocalSearchParams<{ year: string; subject: string }>();
  const { t } = useApp();
  const curricula = useAsync<Curriculum[]>(() => content.getMany("curriculum"), []);
  if (!curricula) return <Loading />;
  const c = curricula.find((x) => String(x.year) === year);
  const s = c?.subjects.find((x) => x.subject_id === subject);
  if (!c || !s) return <Screen><P>Not found</P></Screen>;
  const notes = content.listBySubject(s.subject_id).filter((e) => e.kind === "study_note" || e.kind === "study_module");
  return (
    <Screen>
      <Stack.Screen options={{ title: s.name_hi ?? s.name_en }} />
      <H1>{s.name_hi ?? s.name_en}</H1>
      <P muted>{s.name_en} · {s.subject_id} · {c.title_en}</P>
      <Card>
        {s.nodes.map((n) => <Node key={n.node_id} n={n} depth={0} />)}
        {s.nodes.length === 0 ? <P muted>{t("no_content_yet")}</P> : null}
      </Card>
      {notes.length ? (
        <Card>
          <H2>{t("study_notes")}</H2>
          {notes.map((e) => <LinkRow key={e.content_id} href={{ pathname: "/study/[id]", params: { id: e.content_id } }} title={titleOf(e)} />)}
        </Card>
      ) : null}
    </Screen>
  );
}

const st = StyleSheet.create({
  nodeRow: { flexDirection: "row", gap: 6, paddingVertical: 4, flexWrap: "wrap" },
  code: { color: colors.muted, fontSize: 13, fontWeight: "700" },
  name: { flex: 1, color: colors.ink, fontSize: 15 },
  pills: { flexDirection: "row", gap: 6, flexWrap: "wrap", marginLeft: 14 },
  chip: { borderWidth: 1, borderColor: colors.forest, borderRadius: 999, paddingHorizontal: 10, paddingVertical: 4, backgroundColor: colors.forestSoft },
  chipText: { color: colors.forest, fontSize: 13 },
});
