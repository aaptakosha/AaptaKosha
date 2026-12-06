import { router } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import type { DravyaSet } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, Loading, Notice, P, Pill, Screen } from "../src/components/ui";
import { VerseActions } from "../src/components/verse-actions";
import { useApp } from "../src/providers";
import { colors } from "../src/theme";
import { useAsync } from "../src/use-content";

/** Dravya cards: paryaya, rasa-panchaka, dosha karma, indications, dose, kalpa (compiled from API / Bhavaprakasha; flagged until expert review). */
export default function DravyaScreen() {
  const { t } = useApp();
  const sets = useAsync<DravyaSet[]>(() => content.getMany("dravya_set"), []);
  if (!sets) return <Loading />;
  return (
    <Screen>
      <Notice>{t("academic_disclaimer")}</Notice>
      {sets.map((set) => (
        <View key={set.content_id} style={{ gap: 12 }}>
          {set.review_status === "needs_expert_review" ? (
            <Notice>
              <P><Text style={{ fontWeight: "700" }}>⚠ {t("needs_review")}</Text></P>
              <P>{set.disclaimer_hi}</P>
              <P small>{set.disclaimer_en}</P>
            </Notice>
          ) : null}
          <Button title={`🃏 ${t("nav_flashcards")}`} onPress={() => router.push({ pathname: "/flashcards", params: { deck: `deck.${set.content_id}` } })} />
          {set.items.map((d) => (
            <Card key={d.dravya_id}>
              <Text style={st.name}>{d.name_sa}</Text>
              <P muted small>{d.name_hi} · {d.name_en}</P>
              <P small><Text style={{ fontStyle: "italic" }}>{d.botanical_name}</Text>{d.family ? ` · ${d.family}` : ""}</P>
              <Prop k={t("rasa")} v={d.rasa.join(", ")} />
              <Prop k={t("guna")} v={d.guna.join(", ")} />
              <Prop k={t("virya")} v={d.virya} />
              <Prop k={t("vipaka")} v={d.vipaka} />
              <Prop k={t("karma")} v={d.karma.join(", ")} />
              <Prop k={t("dosha_karma")} v={d.dosha_karma} />
              {d.useful_part ? <Prop k={t("useful_part")} v={d.useful_part.join(", ")} /> : null}
              <Prop k={t("paryaya")} v={d.paryaya.join(", ")} />
              {d.gana ? <Prop k={t("gana")} v={[d.gana.charaka ? `Charaka: ${d.gana.charaka.join(", ")}` : "", d.gana.sushruta ? `Sushruta: ${d.gana.sushruta.join(", ")}` : ""].filter(Boolean).join("\n")} /> : null}
              <Prop k={t("amayika_prayoga")} v={d.amayika_prayoga.join(", ")} />
              <Prop k={t("matra")} v={d.matra.join("; ")} />
              <Prop k={t("kalpa")} v={d.kalpa.join(", ")} />
              <P muted small>{t("source")}: {d.source}</P>
              {d.review_status === "needs_expert_review" ? <Pill warn text={t("needs_review")} /> : null}
              <VerseActions contentId={set.content_id} verseId={`${set.content_id}.${d.dravya_id}`} label={d.name_sa} />
            </Card>
          ))}
        </View>
      ))}
    </Screen>
  );
}

function Prop({ k, v }: { k: string; v: string }) {
  return (
    <View style={st.prop}>
      <Text style={st.k}>{k}</Text>
      <Text style={st.v}>{v}</Text>
    </View>
  );
}

const st = StyleSheet.create({
  name: { fontSize: 22, fontWeight: "700", color: colors.forest },
  prop: { flexDirection: "row", gap: 8, borderBottomWidth: 1, borderBottomColor: colors.line, paddingVertical: 4 },
  k: { width: 110, fontWeight: "700", color: colors.muted },
  v: { flex: 1, color: colors.ink, fontSize: 15 },
});
