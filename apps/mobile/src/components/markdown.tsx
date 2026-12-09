import { Fragment, useState } from "react";
import { Image, StyleSheet, Text, View } from "react-native";
import { parseMarkdown, pngTwin, type CalloutKind, type Span } from "@aaptakosha/core";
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
  return (
    <View style={st.figure}>
      {failed ? (
        <Text style={st.caption}>[{alt || "image"}]</Text>
      ) : (
        <Image
          source={{ uri: `${SITE_URL}${pngTwin(src)}` }}
          accessibilityLabel={alt}
          resizeMode="contain"
          style={{ width: "100%", aspectRatio: ratio }}
          onLoad={(e) => {
            const { width, height } = e.nativeEvent.source;
            if (width && height) setRatio(width / height);
          }}
          onError={() => setFailed(true)}
        />
      )}
      {alt && !failed ? <Text style={st.caption}>{alt}</Text> : null}
    </View>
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
          case "callout": {
            const k = CALLOUT[b.kind];
            const shloka = b.kind === "shloka";
            return (
              <View key={i} style={[st.callout, { borderLeftColor: k.c, backgroundColor: k.soft }]} accessibilityRole="summary">
                <Text style={[st.calloutHead, { color: k.text }]}>
                  {k.icon} <Text style={st.calloutLabel}>{k.label}</Text>
                  {b.title ? <Text style={{ fontWeight: "600" }}>{"  "}<Spans spans={b.title} /></Text> : null}
                </Text>
                {b.lines.map((l, j) => (
                  <Text key={j} style={shloka ? st.verse : st.p} selectable><Spans spans={l} /></Text>
                ))}
              </View>
            );
          }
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
});
