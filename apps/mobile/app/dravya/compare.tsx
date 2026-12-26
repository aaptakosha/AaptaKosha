import { router, useLocalSearchParams } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { COMPARE_MAX, compareRows, parseDravyaIds, type DravyaSet, type MessageKey } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, Loading, P, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { useColors, themed } from "../../src/theme";
import { useAsync } from "../../src/use-content";

/** Side-by-side comparison of 2–3 dravya: one card per property, one line per dravya. */
export default function DravyaCompare() {  const colors = useColors();
  const st = useSt();

  const { ids } = useLocalSearchParams<{ ids?: string }>();
  const { t, locale } = useApp();
  const sets = useAsync<DravyaSet[]>(() => content.getMany("dravya_set"), []);
  if (!sets) return <Loading />;
  const set = sets[0];
  if (!set) return <Screen><P>—</P></Screen>;
  const byId = new Map(set.items.map((d) => [d.dravya_id, d]));
  const chosen = parseDravyaIds(ids, new Set(byId.keys()), COMPARE_MAX).flatMap((id) => byId.get(id) ?? []);
  if (chosen.length < 2) return <Screen><P muted>{t("dravya_compare_hint")}</P></Screen>;
  return (
    <Screen>
      <Text style={st.title}>{chosen.map((d) => (locale === "hi" ? d.name_sa : d.name_iast ?? d.name_en)).join("  ·  ")}</Text>
      {compareRows(chosen).map((r) => {
        const differs = new Set(r.values.map((v) => v ?? "")).size > 1;
        return (
          <Card key={r.key} style={differs ? { borderColor: colors.turmeric } : undefined}>
            <Text style={st.k}>{t(r.key as MessageKey)}</Text>
            {r.values.map((v, i) => (
              <View key={i} style={st.row}>
                <Text style={st.name}>{locale === "hi" ? chosen[i]?.name_sa : chosen[i]?.name_iast ?? chosen[i]?.name_en}</Text>
                {v ? <Text style={st.v} selectable>{v}</Text> : <Text style={st.soon}>{t("coming_soon")}</Text>}
              </View>
            ))}
          </Card>
        );
      })}
      <Button title={`🃏 ${t("dravya_revise")}`} onPress={() => router.push({ pathname: "/flashcards", params: { deck: `deck.${set.content_id}`, dravya: chosen.map((d) => d.dravya_id).join(",") } })} />
      <P muted small>{t("dravya_study_only")}</P>
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  title: { fontSize: 22, fontWeight: "700", color: colors.forest },
  k: { fontWeight: "700", color: colors.turmericText, marginBottom: 4 },
  row: { flexDirection: "row", gap: 8, paddingVertical: 4, borderTopWidth: 1, borderTopColor: colors.line },
  name: { width: 96, fontWeight: "700", color: colors.forest },
  v: { flex: 1, color: colors.ink },
  soon: { alignSelf: "flex-start", fontSize: 12, color: colors.muted, backgroundColor: colors.paperDeep, paddingHorizontal: 9, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
}));
