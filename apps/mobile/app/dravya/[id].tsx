import { router, Stack, useLocalSearchParams } from "expo-router";
import type { ReactNode } from "react";
import { Image, Linking, StyleSheet, Text, View } from "react-native";
import { findDravya, type DravyaSet, type MessageKey } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, H2, Loading, Notice, P, Sanskrit, Screen } from "../../src/components/ui";
import { VerseActions } from "../../src/components/verse-actions";
import { useApp } from "../../src/providers";
import { SITE_URL } from "../../src/site";
import { themed } from "../../src/theme";
import { useAsync } from "../../src/use-content";

/** One dravya: identity, rasa panchaka, karma, gana, nighantu verse, identification, photos with credits. */
export default function DravyaDossier() {  const st = useSt();

  const { id } = useLocalSearchParams<{ id: string }>();
  const { t, locale } = useApp();
  const sets = useAsync<DravyaSet[]>(() => content.getMany("dravya_set"), []);
  if (!sets) return <Loading />;
  const hit = id ? findDravya(sets, id) : undefined;
  if (!hit) return <Screen><P>Not found: {id}</P></Screen>;
  const { set, dravya: d } = hit;
  const i = set.items.indexOf(d);
  const next = set.items[i + 1];
  const list = (v?: readonly string[], sep = ", ") => (v && v.length ? v.join(sep) : undefined);
  const gana = d.gana ? [d.gana.charaka ? `Charaka: ${d.gana.charaka.join(", ")}` : "", d.gana.sushruta ? `Sushruta: ${d.gana.sushruta.join(", ")}` : ""].filter(Boolean).join("\n") : undefined;
  const cover = d.images?.[0];
  return (
    <Screen>
      <Stack.Screen options={{ title: locale === "hi" ? d.name_sa : d.name_iast ?? d.name_en }} />
      <Card style={{ padding: 0, overflow: "hidden" }}>
        {cover ? (
          <Image source={{ uri: `${SITE_URL}${cover.src}` }} style={st.cover} resizeMode="cover" accessibilityLabel={`${d.name_en} — ${cover.part}`} />
        ) : (
          <View style={[st.cover, st.center]}><Text style={st.soon}>{t("dravya_no_photo")}</Text></View>
        )}
        <View style={{ padding: 16, gap: 4 }}>
          {d.ncism_order != null ? <Text style={st.pill}>{t("dravya_ncism_no")} {d.ncism_order}</Text> : d.syllabus === "supplementary" ? <Text style={[st.pill, st.pillMuted]}>{t("dravya_supplementary")}</Text> : null}
          {locale === "hi" ? (
            <>
              <Text style={st.sa}>{d.name_sa}</Text>
              <P>{d.name_hi} · {d.name_en}{d.name_iast ? ` · ${d.name_iast}` : ""}</P>
            </>
          ) : (
            <>
              <Text style={st.sa}>{d.name_iast ?? d.name_en}</Text>
              <P>{d.name_en} · {d.name_sa}{d.name_hi && d.name_hi !== d.name_sa ? ` · ${d.name_hi}` : ""}</P>
            </>
          )}
          <P small><Text style={{ fontStyle: "italic" }}>{d.botanical_name}</Text>{d.family ? ` · ${d.family}` : ""}</P>
          <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 8, marginTop: 6 }}>
            <Button small title={`🃏 ${t("dravya_revise_one")}`} onPress={() => router.push({ pathname: "/flashcards", params: { deck: `deck.${set.content_id}`, dravya: d.dravya_id } })} />
            {next ? <Button small variant="ghost" title={t("dravya_compare")} onPress={() => router.push({ pathname: "/dravya/compare", params: { ids: `${d.dravya_id},${next.dravya_id}` } })} /> : null}
          </View>
        </View>
      </Card>
      <Section title="rasa_panchaka">
        <Prop k="rasa" v={list(d.rasa)} />
        <Prop k="guna" v={list(d.guna)} />
        <Prop k="virya" v={d.virya} />
        <Prop k="vipaka" v={d.vipaka} />
        <Prop k="prabhava" v={list(d.prabhava)} />
      </Section>
      <Section title="karma">
        <Prop k="karma" v={list(d.karma)} />
        <Prop k="dosha_karma" v={d.dosha_karma} />
        <Prop k="useful_part" v={list(d.useful_part)} />
        <Prop k="gana" v={gana || undefined} />
        <Prop k="paryaya" v={list(d.paryaya)} />
        <Prop k="amayika_prayoga" v={list(d.amayika_prayoga)} />
        <Prop k="matra" v={list(d.matra, "; ")} />
        <Prop k="kalpa" v={list(d.kalpa)} />
        <P muted small>{t("dravya_study_only")}</P>
      </Section>
      {d.shlokas ? (
        <Section title="dravya_shlokas">
          {d.shlokas.map((s, n) => (
            <View key={n} style={{ gap: 4 }}>
              <Sanskrit>{s.text_sa}</Sanskrit>
              <P muted small>{s.ref}{s.status !== "verified" ? ` — ${t("dravya_verify_verse")}` : ""}</P>
            </View>
          ))}
        </Section>
      ) : null}
      <Section title="dravya_identification">
        {d.identification?.description_en ? <P>{d.identification.description_en}</P> : null}
        {d.identification?.points_en ? d.identification.points_en.map((p, n) => <P key={n} small>• {p}</P>) : !d.identification?.description_en ? <Text style={st.soon}>{t("coming_soon")}</Text> : null}
        {d.constituents_en ? <P small><Text style={{ fontWeight: "700" }}>{t("dravya_constituents")}: </Text>{d.constituents_en.join(", ")}</P> : null}
      </Section>
      {d.images && d.images.length > 1 ? (
        <Section title="dravya_photos">
          {d.images.slice(1).map((img) => (
            <View key={img.src} style={{ gap: 4 }}>
              <Image source={{ uri: `${SITE_URL}${img.src}` }} style={st.photo} resizeMode="cover" accessibilityLabel={`${d.name_en} — ${img.part}`} />
            </View>
          ))}
        </Section>
      ) : null}
      {d.images ? (
        <Card>
          {d.images.map((img) => (
            <Text key={img.src} style={st.credit} onPress={() => void Linking.openURL(img.source_url)}>
              {img.part} — {t("dravya_photo_credit")}: {img.author} · {img.licence} · {img.source_name} ↗
            </Text>
          ))}
        </Card>
      ) : null}
      {d.exam_points_en || d.viva_en ? (
        <Section title="dravya_exam_points">
          {(d.exam_points_en ?? []).map((p, n) => <P key={n} small>• {p}</P>)}
          {d.viva_en ? <><Text style={[st.k, { marginTop: 8 }]}>{t("dravya_viva")}</Text>{d.viva_en.map((p, n) => <P key={n} small>• {p}</P>)}</> : null}
        </Section>
      ) : null}
      <Notice>
        <P small><Text style={{ fontWeight: "700" }}>{t("source")}: </Text>{d.source}</P>
        {d.provenance?.includes("author_dravyaguna97") ? <P small>🌿 {t("dravya_from_author")} (Dravyaguna 97).</P> : null}
        <P small>{t("starter_note")}</P>
      </Notice>
      <VerseActions contentId={set.content_id} verseId={`${set.content_id}.${d.dravya_id}`} label={d.name_sa} />
    </Screen>
  );
}

function Prop({ k, v }: { k: MessageKey; v?: string }) {  const st = useSt();

  const { t } = useApp();
  return (
    <View style={st.prop}>
      <Text style={st.k}>{t(k)}</Text>
      {v ? <Text style={st.v} selectable>{v}</Text> : <Text style={st.soon}>{t("coming_soon")}</Text>}
    </View>
  );
}

function Section({ title, children }: { title: MessageKey; children: ReactNode }) {
  const { t } = useApp();
  return <Card><H2>{t(title)}</H2>{children}</Card>;
}

const useSt = themed((colors) => StyleSheet.create({
  cover: { width: "100%", aspectRatio: 4 / 3, backgroundColor: colors.paperDeep },
  center: { alignItems: "center", justifyContent: "center" },
  photo: { width: "100%", aspectRatio: 4 / 3, borderRadius: 10, backgroundColor: colors.paperDeep },
  sa: { fontSize: 30, fontWeight: "700", color: colors.forest },
  pill: { alignSelf: "flex-start", fontSize: 12, fontWeight: "700", color: colors.forest, backgroundColor: colors.forestSoft, paddingHorizontal: 9, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
  pillMuted: { color: colors.muted, backgroundColor: colors.paperDeep },
  prop: { flexDirection: "row", gap: 8, borderBottomWidth: 1, borderBottomColor: colors.line, paddingVertical: 6 },
  k: { width: 110, fontWeight: "700", color: colors.turmericText },
  v: { flex: 1, color: colors.ink, fontSize: 15, lineHeight: 24 },
  soon: { alignSelf: "flex-start", fontSize: 12, color: colors.muted, backgroundColor: colors.paperDeep, paddingHorizontal: 9, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
  credit: { fontSize: 12, color: colors.muted, paddingVertical: 3 },
}));
