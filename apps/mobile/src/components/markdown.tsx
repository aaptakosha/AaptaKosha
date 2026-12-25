import { Fragment, useMemo, useState } from "react";
import { Image, Pressable, ScrollView, StyleSheet, Text, View } from "react-native";
import { groupSections, isShlokaGlossLine, parseMarkdown, pngTwin, type Block, type CalloutKind, type SectionLabel, type Span, type TableBlock } from "@aaptakosha/core";
import { SITE_URL } from "../site";
import { colors } from "../theme";

/** Callout palette (matches apps/web/app/globals.css .callout-*). */
const CALLOUT: Record<CalloutKind, { icon: string; label: string; c: string; soft: string; text: string }> = {
  shloka: { icon: "ॐ", label: "श्लोक", c: colors.turmeric, soft: colors.turmericSoft, text: colors.turmericText },
  key: { icon: "★", label: "KEY POINT", c: colors.ok, soft: colors.okSoft, text: "#1f5a37" },
  memory: { icon: "◆", label: "MEMORY AID", c: colors.plum, soft: colors.plumSoft, text: colors.plum },
  mistake: { icon: "⚠", label: "COMMON MISTAKE", c: colors.sindoor, soft: colors.sindoorSoft, text: "#8e3423" },
  exam: { icon: "✎", label: "EXAM", c: colors.nila, soft: colors.nilaSoft, text: colors.nila },
  clinical: { icon: "✚", label: "CLINICAL", c: "#1f8a86", soft: "#e2f4f3", text: "#146663" },
};

function Spans({ spans }: { spans: Span[] }) {
  return (
    <>
      {spans.map((sp, i) => (
        <Text key={i} style={[sp.bold && st.bold, sp.italic && { fontStyle: "italic" }, sp.code && st.code, sp.highlight && st.mark]}>
          {sp.text}
        </Text>
      ))}
    </>
  );
}

/**
 * Note infographic. React Native has no built-in SVG renderer, so the app loads the
 * PNG twin (rendered at 2x) of each SVG from the web app's public/notes/img/.
 */
function NoteImage({ src, alt }: { src: string; alt: string }) {
  const [ratio, setRatio] = useState(4 / 3);
  const [failed, setFailed] = useState(false);
  // Natural pixel width and the width this figure is given. Until both are known the image keeps the
  // plain width:100% + aspectRatio rendering, so a slow, cached or failed load can never collapse the
  // figure to zero width. Only a plate wider than the column is given its own width, and then it pans.
  const [natural, setNatural] = useState<number | null>(null);
  const [box, setBox] = useState(0);
  const wide = natural !== null && box > 0 && natural > box + 1;
  return (
    <View style={st.figure} onLayout={(e) => setBox(e.nativeEvent.layout.width)}>
      {failed ? (
        <Text style={st.caption}>[{alt || "image"}]</Text>
      ) : (
        <ScrollView horizontal showsHorizontalScrollIndicator={wide} scrollEnabled={wide}>
          <Image
            source={{ uri: `${SITE_URL}${pngTwin(src)}` }}
            accessibilityLabel={alt}
            resizeMode="contain"
            style={wide && natural !== null ? { width: natural, height: natural / ratio } : { width: "100%", aspectRatio: ratio }}
            onLoad={(e) => {
              const { width, height } = e.nativeEvent.source;
              if (width && height) {
                setRatio(width / height);
                setNatural(width);
              }
            }}
            onError={() => setFailed(true)}
          />
        </ScrollView>
      )}
      {alt && !failed ? <Text style={st.caption}>{alt}</Text> : null}
    </View>
  );
}

const LABEL: Record<SectionLabel, { text: string; bg: string; fg: string }> = {
  must: { text: "MUST KNOW", bg: colors.sindoorSoft, fg: "#8e3423" },
  good: { text: "GOOD TO KNOW", bg: colors.forestSoft, fg: colors.forest },
};

function Label({ label }: { label?: SectionLabel }) {
  if (!label) return null;
  const l = LABEL[label];
  return <Text style={[st.label, { backgroundColor: l.bg, color: l.fg }]}>{l.text}</Text>;
}

const headingSize = (level: number) => (level <= 1 ? 24 : level === 2 ? 20 : 17);

/**
 * Same parser as the web app (packages/core/src/markdown.ts), rendered with native Text.
 * Notes with 3+ `## ` sections show each section collapsed behind a tappable header (first / "In one look"
 * open) with an "Expand all" toggle, matching the web <details>; shorter notes render flat as before.
 */
export function Markdown({ source }: { source: string }) {
  const layout = useMemo(() => groupSections(parseMarkdown(source)), [source]);
  const [open, setOpen] = useState<boolean[]>(() => layout.sections.map((s) => s.open));
  if (!layout.collapsible) return <BlockList blocks={layout.head} />;
  const allOpen = open.length > 0 && open.every(Boolean);
  return (
    <View style={{ gap: 10 }}>
      <BlockList blocks={layout.head} />
      <Pressable
        onPress={() => setOpen(layout.sections.map(() => !allOpen))}
        accessibilityRole="button"
        style={st.expandAll}
      >
        <Text style={st.expandAllText}>{allOpen ? "Collapse all sections" : "Expand all sections"}</Text>
      </Pressable>
      {layout.sections.map((s, i) => {
        const isOpen = open[i] ?? s.open;
        return (
          <View key={i} style={st.section}>
            <Pressable
              onPress={() => setOpen((o) => layout.sections.map((x, j) => (j === i ? !isOpen : (o[j] ?? x.open))))}
              accessibilityRole="button"
              accessibilityState={{ expanded: isOpen }}
              style={st.sectionHead}
            >
              <Text style={st.chevron}>{isOpen ? "▾" : "▸"}</Text>
              <Text style={[st.h, { fontSize: headingSize(s.heading.level), marginTop: 0, flex: 1 }]}><Spans spans={s.heading.spans} /></Text>
              <Label label={s.heading.label} />
            </Pressable>
            {isOpen ? <BlockList blocks={s.blocks} /> : null}
          </View>
        );
      })}
    </View>
  );
}

function Table({ b }: { b: TableBlock }) {
  return (
    <View style={st.table}>
      {[b.header, ...b.rows].map((row, r) => (
        <View key={r} style={[st.tr, r === 0 && { backgroundColor: colors.forestSoft }]}>
          {row.map((cell, c) => (
            <Text key={c} style={[st.td, r === 0 && { fontWeight: "700" }]}><Spans spans={cell} /></Text>
          ))}
        </View>
      ))}
    </View>
  );
}

function BlockList({ blocks }: { blocks: Block[] }) {
  return (
    <View style={{ gap: 10 }}>
      {blocks.map((b, i) => {
        switch (b.type) {
          case "heading":
            return (
              <View key={i} style={st.headRow}>
                <Text style={[st.h, { fontSize: headingSize(b.level), flexShrink: 1 }]}><Spans spans={b.spans} /></Text>
                <Label label={b.label} />
              </View>
            );
          case "paragraph":
            return <Text key={i} style={st.p} selectable><Spans spans={b.spans} /></Text>;
          case "list":
            return (
              <View key={i} style={{ gap: 4 }}>
                {b.items.map((it, j) => (
                  <View key={j} style={{ flexDirection: "row", gap: 8 }}>
                    <Text style={st.p}>{b.ordered ? `${j + 1}.` : "•"}</Text>
                    <Text style={[st.p, { flex: 1 }]} selectable><Spans spans={it} /></Text>
                  </View>
                ))}
              </View>
            );
          case "quote":
            return (
              <View key={i} style={st.quote}>
                {b.body
                  ? b.body.map((x, j) => (x.type === "table" ? <Table key={j} b={x} /> : <Text key={j} style={[st.p, { color: colors.sanskrit }]} selectable><Spans spans={x.spans} /></Text>))
                  : b.lines.map((l, j) => <Text key={j} style={[st.p, { color: colors.sanskrit }]} selectable><Spans spans={l} /></Text>)}
              </View>
            );
          case "callout": {
            const k = CALLOUT[b.kind];
            const shloka = b.kind === "shloka";
            return (
              <View key={i} style={[st.callout, { borderLeftColor: k.c, backgroundColor: k.soft }]} accessibilityRole="summary">
                <Text style={[st.calloutHead, { color: k.text }]}>
                  {k.icon} <Text style={st.calloutLabel}>{k.label}</Text>
                  {b.title ? <Text style={{ fontWeight: "600" }}>{"  "}<Spans spans={b.title} /></Text> : null}
                </Text>
                {(b.body ?? b.lines.map((spans) => ({ type: "paragraph" as const, spans }))).map((x, j) =>
                  x.type === "table" ? (
                    <Table key={j} b={x} />
                  ) : (
                    <Text key={j} style={shloka && !isShlokaGlossLine(x.spans) ? st.verse : st.p} selectable><Spans spans={x.spans} /></Text>
                  ),
                )}
              </View>
            );
          }
          case "table":
            return <Table key={i} b={b} />;
          case "code":
            return <Text key={i} style={st.code}>{b.text}</Text>;
          case "image":
            return <NoteImage key={i} src={b.src} alt={b.alt} />;
          case "hr":
            return <View key={i} style={{ height: 1, backgroundColor: colors.line }} />;
          default:
            return <Fragment key={i} />;
        }
      })}
    </View>
  );
}

const st = StyleSheet.create({
  h: { fontWeight: "700", color: colors.forest, marginTop: 8 },
  p: { fontSize: 16, lineHeight: 26, color: colors.ink },
  quote: { borderLeftWidth: 4, borderLeftColor: colors.turmeric, backgroundColor: colors.turmericSoft, padding: 10, borderRadius: 6 },
  table: { borderWidth: 1, borderColor: colors.line, borderRadius: 8, overflow: "hidden" },
  tr: { flexDirection: "row", borderBottomWidth: 1, borderBottomColor: colors.line },
  td: { flex: 1, padding: 6, fontSize: 14, color: colors.ink },
  code: { fontFamily: "monospace", backgroundColor: colors.forestSoft, padding: 4 },
  bold: { fontWeight: "700" },
  mark: { backgroundColor: "#fdeeb0" },
  callout: { borderLeftWidth: 4, padding: 10, borderRadius: 8, gap: 4 },
  calloutHead: { fontSize: 14, fontWeight: "700" },
  calloutLabel: { fontSize: 12, letterSpacing: 0.5 },
  figure: { backgroundColor: colors.card, borderRadius: 10, overflow: "hidden", gap: 4 },
  caption: { fontSize: 13, color: colors.muted, textAlign: "center", paddingHorizontal: 6, paddingBottom: 4 },
  verse: { fontSize: 18, lineHeight: 30, color: colors.sanskrit, fontWeight: "500" },
  headRow: { flexDirection: "row", alignItems: "center", flexWrap: "wrap", gap: 8 },
  label: { fontSize: 11, fontWeight: "700", letterSpacing: 0.5, paddingHorizontal: 8, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
  expandAll: { alignSelf: "flex-end", borderWidth: 1, borderColor: colors.line, borderRadius: 8, paddingHorizontal: 10, paddingVertical: 6 },
  expandAllText: { fontSize: 13, color: colors.forest, fontWeight: "600" },
  section: { borderTopWidth: 1, borderTopColor: colors.line, paddingTop: 6, gap: 10 },
  sectionHead: { flexDirection: "row", alignItems: "center", gap: 8, paddingVertical: 4 },
  chevron: { fontSize: 16, color: colors.forest, width: 14 },
});
