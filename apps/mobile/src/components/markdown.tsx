import { Fragment, useMemo, useState } from "react";
import { Image, Modal, Pressable, ScrollView, StyleSheet, Text, useWindowDimensions, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { groupSections, isShlokaGlossLine, parseMarkdown, pngTwin, type Block, type CalloutKind, type SectionLabel, type Span, type TableBlock } from "@aaptakosha/core";
import { useApp } from "../providers";
import { SITE_URL } from "../site";
import { useColors, themed, type Colors } from "../theme";

/** Callout palette (matches apps/web/app/globals.css .callout-*), resolved for the scheme in force. */
const calloutFor = (colors: Colors): Record<CalloutKind, { icon: string; label: string; c: string; soft: string; text: string }> => ({
  shloka: { icon: "ॐ", label: "श्लोक", c: colors.turmeric, soft: colors.turmericSoft, text: colors.turmericText },
  key: { icon: "★", label: "KEY POINT", c: colors.ok, soft: colors.okSoft, text: colors.okText },
  memory: { icon: "◆", label: "MEMORY AID", c: colors.plum, soft: colors.plumSoft, text: colors.plum },
  mistake: { icon: "⚠", label: "COMMON MISTAKE", c: colors.sindoor, soft: colors.sindoorSoft, text: colors.badText },
  exam: { icon: "✎", label: "EXAM", c: colors.nila, soft: colors.nilaSoft, text: colors.nila },
  clinical: { icon: "✚", label: "CLINICAL", c: colors.teal, soft: colors.tealSoft, text: colors.tealText },
});

function Spans({ spans }: { spans: Span[] }) {  const st = useSt();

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
 *
 * A plate is always shown whole: it takes the column width and keeps its aspect ratio, so a
 * diagram wider than the phone is scaled down instead of overflowing or being cropped. A plate
 * too dense to read at that size opens full size on tap, where it pans in both directions and
 * can be zoomed further. That full-size width is a multiple of the column, not of the file's
 * pixel size: the pixel size a device reports is whatever it decoded, not the plate's canvas.
 */
const FULL_SCALE = 3; // full-size view starts at 3x the column, then zooms from there
const ZOOM_MIN = 0.5;
const ZOOM_MAX = 2;

function NoteImage({ src, alt }: { src: string; alt: string }) {  const st = useSt();

  const [ratio, setRatio] = useState(4 / 3);
  const [failed, setFailed] = useState(false);
  // True once the source has loaded. Until then the figure renders at width:100% + aspectRatio, so a
  // slow, cached or failed load can never collapse it to zero width.
  const [ready, setReady] = useState(false);
  const [box, setBox] = useState(0);
  const [open, setOpen] = useState(false);
  const [zoom, setZoom] = useState(1);
  const win = useWindowDimensions();
  const insets = useSafeAreaInsets();
  const { t } = useApp();
  const uri = `${SITE_URL}${pngTwin(src)}`;

  // Width of the full-size view: 3x the column, which is roughly the size the plate is drawn at on
  // the website, with the zoom control moving it from 1.5x to 6x the column.
  const fullW = (box > 0 ? box : Math.max(win.width - 32, 240)) * FULL_SCALE * zoom;
  const fullH = fullW / ratio;

  const openFull = () => {
    if (!ready) return;
    setZoom(1);
    setOpen(true);
  };
  const bump = (f: number) => setZoom((z) => Math.min(ZOOM_MAX, Math.max(ZOOM_MIN, z * f)));

  return (
    <View style={st.figure} onLayout={(e) => setBox(e.nativeEvent.layout.width)}>
      {failed ? (
        <Text style={st.caption}>[{alt || "image"}]</Text>
      ) : (
        <Pressable
          onPress={openFull}
          disabled={!ready}
          accessibilityRole="button"
          accessibilityLabel={`Open figure full size${alt ? `: ${alt}` : ""}`}
          accessibilityState={{ disabled: !ready }}
        >
          <Image
            source={{ uri }}
            accessibilityLabel={alt}
            resizeMode="contain"
            style={{ width: "100%", aspectRatio: ratio }}
            onLoad={(e) => {
              const { width, height } = e.nativeEvent.source;
              if (width && height) {
                setRatio(width / height);
                setReady(true);
              }
            }}
            onError={() => setFailed(true)}
          />
          {ready ? <Text style={st.zoomHint}>⤢ {t("figure_full_size")}</Text> : null}
        </Pressable>
      )}
      {alt && !failed ? <Text style={st.caption}>{alt}</Text> : null}
      {ready ? (
        <Modal visible={open} animationType="fade" onRequestClose={() => setOpen(false)} supportedOrientations={["portrait", "landscape"]}>
          <View style={[st.lightbox, { paddingTop: insets.top, paddingBottom: insets.bottom }]}>
            <View style={st.lightboxBar}>
              <Text style={st.lightboxTitle} numberOfLines={2}>{alt || "Figure"}</Text>
              <Pressable onPress={() => bump(1 / 1.25)} accessibilityRole="button" accessibilityLabel="Zoom out" hitSlop={8} style={st.lightboxBtn}>
                <Text style={st.lightboxBtnText}>−</Text>
              </Pressable>
              <Text style={st.lightboxZoom}>{Math.round(zoom * 100)}%</Text>
              <Pressable onPress={() => bump(1.25)} accessibilityRole="button" accessibilityLabel="Zoom in" hitSlop={8} style={st.lightboxBtn}>
                <Text style={st.lightboxBtnText}>+</Text>
              </Pressable>
              <Pressable onPress={() => setOpen(false)} accessibilityRole="button" accessibilityLabel="Close" hitSlop={8} style={st.lightboxClose}>
                <Text style={st.lightboxCloseText}>{t("close")}</Text>
              </Pressable>
            </View>
            <ScrollView style={st.lightboxBody} contentContainerStyle={st.lightboxBodyContent}>
              <ScrollView horizontal>
                <Image source={{ uri }} accessibilityLabel={alt} resizeMode="contain" style={{ width: fullW, height: fullH }} />
              </ScrollView>
            </ScrollView>
          </View>
        </Modal>
      ) : null}
    </View>
  );
}

const labelFor = (colors: Colors): Record<SectionLabel, { text: string; bg: string; fg: string }> => ({
  must: { text: "MUST KNOW", bg: colors.sindoorSoft, fg: colors.badText },
  good: { text: "GOOD TO KNOW", bg: colors.forestSoft, fg: colors.forest },
});

function Label({ label }: { label?: SectionLabel }) {
  const st = useSt();
  const colors = useColors();

  if (!label) return null;
  const l = labelFor(colors)[label];
  return <Text style={[st.label, { backgroundColor: l.bg, color: l.fg }]}>{l.text}</Text>;
}

const headingSize = (level: number) => (level <= 1 ? 24 : level === 2 ? 20 : 17);

/**
 * Same parser as the web app (packages/core/src/markdown.ts), rendered with native Text.
 * Notes with 3+ `## ` sections show each section collapsed behind a tappable header (first / "In one look"
 * open) with an "Expand all" toggle, matching the web <details>; shorter notes render flat as before.
 */
export function Markdown({ source }: { source: string }) {  const st = useSt();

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

function Table({ b }: { b: TableBlock }) {  const colors = useColors();
  const st = useSt();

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

function BlockList({ blocks }: { blocks: Block[] }) {  const colors = useColors();
  const st = useSt();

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
            const k = calloutFor(colors)[b.kind];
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

const useSt = themed((colors) => StyleSheet.create({
  h: { fontWeight: "700", color: colors.forest, marginTop: 8 },
  p: { fontSize: 16, lineHeight: 26, color: colors.ink },
  quote: { borderLeftWidth: 4, borderLeftColor: colors.turmeric, backgroundColor: colors.turmericSoft, padding: 10, borderRadius: 6 },
  table: { borderWidth: 1, borderColor: colors.line, borderRadius: 8, overflow: "hidden" },
  tr: { flexDirection: "row", borderBottomWidth: 1, borderBottomColor: colors.line },
  td: { flex: 1, padding: 6, fontSize: 14, color: colors.ink },
  code: { fontFamily: "monospace", backgroundColor: colors.forestSoft, padding: 4 },
  bold: { fontWeight: "700" },
  mark: { backgroundColor: colors.markBg },
  callout: { borderLeftWidth: 4, padding: 10, borderRadius: 8, gap: 4 },
  calloutHead: { fontSize: 14, fontWeight: "700" },
  calloutLabel: { fontSize: 12, letterSpacing: 0.5 },
  figure: { backgroundColor: colors.card, borderRadius: 10, overflow: "hidden", gap: 4 },
  zoomHint: { fontSize: 11, fontWeight: "700", color: colors.muted, textAlign: "right", paddingHorizontal: 8, paddingVertical: 2 },
  lightbox: { flex: 1, backgroundColor: colors.lightboxBg },
  lightboxBar: { flexDirection: "row", alignItems: "center", gap: 8, paddingHorizontal: 12, paddingVertical: 8 },
  lightboxTitle: { flex: 1, color: colors.lightboxInk, fontSize: 13, lineHeight: 18 },
  lightboxBtn: { width: 34, height: 34, borderRadius: 8, borderWidth: 1, borderColor: colors.lightboxLine, alignItems: "center", justifyContent: "center" },
  lightboxBtnText: { color: colors.lightboxInk, fontSize: 18, fontWeight: "700", lineHeight: 22 },
  lightboxZoom: { color: colors.lightboxMuted, fontSize: 12, minWidth: 38, textAlign: "center" },
  lightboxClose: { paddingHorizontal: 10, paddingVertical: 8, borderRadius: 8, backgroundColor: colors.lightboxClose },
  lightboxCloseText: { color: colors.lightboxInk, fontSize: 13, fontWeight: "700" },
  lightboxBody: { flex: 1 },
  lightboxBodyContent: { flexGrow: 1, justifyContent: "center" },
  caption: { fontSize: 13, color: colors.muted, textAlign: "center", paddingHorizontal: 6, paddingBottom: 4 },
  verse: { fontSize: 18, lineHeight: 30, color: colors.sanskrit, fontWeight: "500" },
  headRow: { flexDirection: "row", alignItems: "center", flexWrap: "wrap", gap: 8 },
  label: { fontSize: 11, fontWeight: "700", letterSpacing: 0.5, paddingHorizontal: 8, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
  expandAll: { alignSelf: "flex-end", borderWidth: 1, borderColor: colors.line, borderRadius: 8, paddingHorizontal: 10, paddingVertical: 6 },
  expandAllText: { fontSize: 13, color: colors.forest, fontWeight: "600" },
  section: { borderTopWidth: 1, borderTopColor: colors.line, paddingTop: 6, gap: 10 },
  sectionHead: { flexDirection: "row", alignItems: "center", gap: 8, paddingVertical: 4 },
  chevron: { fontSize: 16, color: colors.forest, width: 14 },
}));
