/** What's coming (same list as the website's /roadmap, from @aaptakosha/core). */
import { Stack } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { ROADMAP, ROADMAP_STATUS_LABEL, type RoadmapStatus } from "@aaptakosha/core";
import { Card, P, Screen, SectionTitle } from "../src/components/ui";
import { useApp } from "../src/providers";
import { useColors, themed } from "../src/theme";

const ORDER: RoadmapStatus[] = ["in_progress", "next", "planned", "shipped"];

export default function RoadmapScreen() {  const st = useSt();

  const { locale } = useApp();
  const colors = useColors();
  const hi = locale === "hi";
  const TONE: Record<RoadmapStatus, string> = { shipped: colors.ochre, in_progress: colors.forest, next: colors.turmeric, planned: colors.nila };
  return (
    <Screen>
      <Stack.Screen options={{ title: hi ? "आगामी सुविधाएँ" : "What's coming" }} />
      <P muted>{hi ? "हम आप्तकोश को आगे क्या-क्या दे रहे हैं — और किस क्रम में। कोई सुझाव हो तो Me → प्रतिक्रिया से बताएँ।" : "What we're building next for AaptaKosha, and in what order. Have an idea? Tell us through Me → Feedback."}</P>
      {ORDER.map((s) => {
        const items = ROADMAP.filter((r) => r.status === s);
        if (!items.length) return null;
        return (
          <View key={s} style={{ gap: 10 }}>
            <SectionTitle>{ROADMAP_STATUS_LABEL[s][locale]}</SectionTitle>
            {items.map((r) => (
              <Card key={r.id} style={{ borderLeftWidth: 4, borderLeftColor: TONE[s] }}>
                <Text style={st.title}>{r.title[locale]}</Text>
                <P small>{r.line[locale]}</P>
                {r.when ? <Text style={[st.when, { color: TONE[s] }]}>{r.when[locale]}</Text> : null}
              </Card>
            ))}
          </View>
        );
      })}
      <P small muted>{hi ? "केवल Android की तिथियाँ तय हैं; बाकी क्रम बदल सकता है।" : "Only the Android dates are fixed; the rest of the order may change."}</P>
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  title: { fontSize: 16, fontWeight: "700", color: colors.ink },
  when: { fontSize: 12.5, fontWeight: "700" },
}));
