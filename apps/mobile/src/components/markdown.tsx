import { Fragment } from "react";
import { StyleSheet, Text, View } from "react-native";
import { parseMarkdown, type Span } from "@aaptakosha/core";
import { colors } from "../theme";

function Spans({ spans }: { spans: Span[] }) {
  return (
    <>
      {spans.map((sp, i) => (
        <Text key={i} style={[sp.bold && { fontWeight: "700" }, sp.italic && { fontStyle: "italic" }, sp.code && st.code]}>
          {sp.text}
        </Text>
      ))}
    </>
  );
}

/** Same parser as the web app (packages/core/src/markdown.ts), rendered with native Text. */
export function Markdown({ source }: { source: string }) {
  const blocks = parseMarkdown(source);
  return (
    <View style={{ gap: 10 }}>
      {blocks.map((b, i) => {
        switch (b.type) {
          case "heading":
            return <Text key={i} style={[st.h, { fontSize: b.level <= 1 ? 24 : b.level === 2 ? 20 : 17 }]}><Spans spans={b.spans} /></Text>;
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
                {b.lines.map((l, j) => <Text key={j} style={[st.p, { color: colors.sanskrit }]} selectable><Spans spans={l} /></Text>)}
              </View>
            );
          case "table":
            return (
              <View key={i} style={st.table}>
                {[b.header, ...b.rows].map((row, r) => (
                  <View key={r} style={[st.tr, r === 0 && { backgroundColor: colors.forestSoft }]}>
                    {row.map((cell, c) => (
                      <Text key={c} style={[st.td, r === 0 && { fontWeight: "700" }]}><Spans spans={cell} /></Text>
                    ))}
                  </View>
                ))}
              </View>
            );
          case "code":
            return <Text key={i} style={st.code}>{b.text}</Text>;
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
});
