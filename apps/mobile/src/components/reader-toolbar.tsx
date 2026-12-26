/**
 * Layer switcher (Shloka | + Translation | + Explanation | + Commentary) and the "Aa" reading
 * settings sheet (shloka size, Hindi size, line spacing, paper tint), like the website reader.
 */
import { useState } from "react";
import { Modal, Pressable, StyleSheet, Text, View } from "react-native";
import { effectiveLayer, LAYERS, READER_DEFAULTS, READER_RANGES, TINTS, type Layer, type MessageKey, type ReaderSettings, type Tint } from "@aaptakosha/core";
import { useApp } from "../providers";
import { tintColors, type TintColors } from "../reader-settings";
import { useColors, themed } from "../theme";

const LAYER_KEY = { shloka: "layer_shloka", anuvad: "layer_anuvad", vyakhya: "layer_vyakhya", tika: "layer_tika" } as const satisfies Record<Layer, MessageKey>;
const TINT_LABEL: Record<Tint, { en: string; hi: string }> = { patra: { en: "Palm leaf", hi: "ताड़पत्र" }, neem: { en: "Neem", hi: "नीम" }, night: { en: "Night", hi: "रात्रि" } };

export function ReaderToolbar({ settings, update, available, tint }: { settings: ReaderSettings; update: (p: Partial<ReaderSettings>) => void; available: Record<Layer, boolean>; tint: TintColors }) {  const colors = useColors();
  const st = useSt();

  const { t, locale } = useApp();
  const hi = locale === "hi";
  const [open, setOpen] = useState(false);
  const effective = effectiveLayer(settings.layer, available);
  const tints = tintColors(colors);
  return (
    <View style={[st.bar, { backgroundColor: tint.bg, borderBottomColor: tint.line }]}>
      <View style={[st.seg, { borderColor: tint.line }]} accessibilityRole="radiogroup" accessibilityLabel={hi ? "पाठ की परतें" : "Text layers"}>
        {LAYERS.map((l) => {
          const on = effective === l;
          const off = !available[l];
          return (
            <Pressable
              key={l}
              onPress={() => update({ layer: l })}
              disabled={off}
              accessibilityRole="radio"
              accessibilityState={{ checked: on, disabled: off }}
              accessibilityHint={off ? (hi ? "इस अध्याय में उपलब्ध नहीं" : "Not available in this chapter") : undefined}
              style={[st.segBtn, on && { backgroundColor: colors.forest }]}
            >
              <Text style={[st.segText, { color: on ? colors.onAccent : off ? tint.line : tint.ink }]} numberOfLines={1} adjustsFontSizeToFit>{t(LAYER_KEY[l])}</Text>
            </Pressable>
          );
        })}
      </View>
      <Pressable onPress={() => setOpen(true)} style={[st.aa, { borderColor: tint.line }]} accessibilityRole="button" accessibilityLabel={hi ? "पठन सेटिंग" : "Reading settings"} hitSlop={6}>
        <Text style={[st.aaText, { color: tint.ink }]}>Aa</Text>
      </Pressable>
      <Modal visible={open} transparent animationType="slide" onRequestClose={() => setOpen(false)}>
        <Pressable style={st.backdrop} onPress={() => setOpen(false)} accessibilityLabel={t("close")} />
        <View style={st.sheet}>
          <Text style={st.sheetTitle} accessibilityRole="header">{hi ? "पठन सेटिंग" : "Reading settings"}</Text>
          <Stepper label={hi ? "श्लोक का आकार" : "Shloka size"} value={settings.shloka} range={READER_RANGES.shloka} format={(v) => `${v}px`} onChange={(v) => update({ shloka: v })} />
          <Stepper label={hi ? "हिन्दी पाठ का आकार" : "Hindi text size"} value={settings.hindi} range={READER_RANGES.hindi} format={(v) => `${v}px`} onChange={(v) => update({ hindi: v })} />
          <Stepper label={hi ? "पंक्ति अंतर" : "Line spacing"} value={settings.lh} range={READER_RANGES.lh} format={(v) => v.toFixed(1)} onChange={(v) => update({ lh: Math.round(v * 10) / 10 })} />
          <Text style={st.rowLabel}>{hi ? "पृष्ठ का रंग" : "Paper tint"}</Text>
          <View style={st.tints} accessibilityRole="radiogroup">
            {TINTS.map((k) => (
              <Pressable key={k} onPress={() => update({ tint: k })} accessibilityRole="radio" accessibilityState={{ checked: settings.tint === k }} style={[st.tint, { backgroundColor: tints[k].bg }, settings.tint === k && { borderColor: colors.forest, borderWidth: 2 }]}>
                <Text style={{ color: tints[k].ink, fontWeight: "600" }}>{TINT_LABEL[k][locale]}</Text>
              </Pressable>
            ))}
          </View>
          <View style={st.sheetFoot}>
            <Text style={st.link} accessibilityRole="button" onPress={() => update({ ...READER_DEFAULTS, layer: settings.layer })}>{hi ? "आकार व रंग पहले जैसा करें" : "Reset size and tint"}</Text>
            <Pressable onPress={() => setOpen(false)} style={st.done} accessibilityRole="button"><Text style={st.doneText}>{hi ? "हो गया" : "Done"}</Text></Pressable>
          </View>
        </View>
      </Modal>
    </View>
  );
}

function Stepper({ label, value, range, format, onChange }: { label: string; value: number; range: readonly [number, number, number]; format: (v: number) => string; onChange: (v: number) => void }) {  const st = useSt();

  const [lo, hi, step] = range;
  const set = (v: number) => onChange(Math.min(hi, Math.max(lo, Math.round(v / step) * step)));
  return (
    <View style={st.stepRow}>
      <Text style={st.rowLabel}>{label}</Text>
      <View style={st.stepCtl} accessibilityRole="adjustable" accessibilityLabel={label} accessibilityValue={{ text: format(value) }} accessibilityActions={[{ name: "increment" }, { name: "decrement" }]} onAccessibilityAction={(e) => set(value + (e.nativeEvent.actionName === "increment" ? step : -step))}>
        <Pressable onPress={() => set(value - step)} disabled={value <= lo} style={[st.stepBtn, value <= lo && { opacity: 0.4 }]} hitSlop={6} accessible={false}><Text style={st.stepBtnText}>−</Text></Pressable>
        <Text style={st.stepVal}>{format(value)}</Text>
        <Pressable onPress={() => set(value + step)} disabled={value >= hi} style={[st.stepBtn, value >= hi && { opacity: 0.4 }]} hitSlop={6} accessible={false}><Text style={st.stepBtnText}>+</Text></Pressable>
      </View>
    </View>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  bar: { flexDirection: "row", alignItems: "center", gap: 8, paddingVertical: 8, borderBottomWidth: 1 },
  seg: { flex: 1, flexDirection: "row", borderWidth: 1, borderRadius: 999, overflow: "hidden" },
  segBtn: { flex: 1, paddingVertical: 7, paddingHorizontal: 4, alignItems: "center", justifyContent: "center", minHeight: 36 },
  segText: { fontSize: 12.5, fontWeight: "600" },
  aa: { borderWidth: 1, borderRadius: 999, width: 40, height: 36, alignItems: "center", justifyContent: "center" },
  aaText: { fontSize: 15, fontWeight: "700" },
  backdrop: { flex: 1, backgroundColor: colors.overlay },
  sheet: { backgroundColor: colors.card, padding: 20, paddingBottom: 32, gap: 14, borderTopLeftRadius: 20, borderTopRightRadius: 20 },
  sheetTitle: { fontSize: 18, fontWeight: "700", color: colors.forest },
  rowLabel: { fontSize: 15, color: colors.ink },
  stepRow: { flexDirection: "row", alignItems: "center", justifyContent: "space-between" },
  stepCtl: { flexDirection: "row", alignItems: "center", gap: 10 },
  stepBtn: { width: 40, height: 40, borderRadius: 20, borderWidth: 1, borderColor: colors.line, alignItems: "center", justifyContent: "center", backgroundColor: colors.fieldBg },
  stepBtnText: { fontSize: 20, color: colors.forest, fontWeight: "700" },
  stepVal: { minWidth: 52, textAlign: "center", fontVariant: ["tabular-nums"], color: colors.ink, fontWeight: "600" },
  tints: { flexDirection: "row", gap: 10 },
  tint: { flex: 1, borderRadius: 12, borderWidth: 1, borderColor: colors.line, paddingVertical: 12, alignItems: "center" },
  sheetFoot: { flexDirection: "row", alignItems: "center", justifyContent: "space-between", marginTop: 4 },
  link: { color: colors.forest, textDecorationLine: "underline" },
  done: { backgroundColor: colors.forest, borderRadius: 999, paddingHorizontal: 20, paddingVertical: 9 },
  doneText: { color: colors.onForest, fontWeight: "700" },
}));
