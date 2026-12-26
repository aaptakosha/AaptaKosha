import type { Href } from "expo-router";
import type { ReactNode } from "react";
import { StyleSheet, Text, View } from "react-native";
import { useTheme } from "../theme-mode";
import { libraryStyles as ls } from "./library-styles";
import { LinkPress, SoonBadge } from "./ui";

/**
 * Card for a level's children (a paper's units, a year's cover): number, main title big (`sa`),
 * the other-language line small (`en`), up to three chips and an optional score line. Without href it
 * is greyed "Coming soon".
 *
 * Subjects and Samhitas do not use this: they use EntityCard, which is the card the two lists share.
 * What is left here is the numbered unit and the level cover, which are a different kind of thing.
 */
export function LevelCard({ href, number, sa, en, chips = [], extra, accent, soonLabel }: { href?: Href; number?: string; sa: string; en?: string; chips?: string[]; extra?: ReactNode; accent?: string; soonLabel: string }) {
  const { colors } = useTheme();
  const tile = accent ?? colors.forest;
  const body = (
    <View style={[ls.card, { backgroundColor: href ? colors.card : colors.paper, borderColor: colors.line, borderStyle: href ? "solid" : "dashed" }]}>
      {number ? (
        <View style={[ls.num, { backgroundColor: href ? tile : colors.paperDeep }]}>
          <Text style={[ls.numText, !href && { color: colors.muted }]} numberOfLines={1}>{number}</Text>
        </View>
      ) : null}
      <View style={{ flex: 1, gap: 2 }}>
        <Text style={[ls.title, { color: href ? colors.ink : colors.muted }]}>{sa}</Text>
        {en ? <Text style={[ls.sub, { color: colors.muted }]}>{en}</Text> : null}
        {href ? (
          <>
            {chips.length ? (
              <View style={st.chips}>
                {chips.slice(0, 3).map((c) => <Text key={c} style={[st.chip, { color: colors.ink, backgroundColor: colors.paper, borderColor: colors.line }]}>{c}</Text>)}
              </View>
            ) : null}
            {extra ? <Text style={[st.extra, { color: colors.forest }]}>{extra}</Text> : null}
          </>
        ) : (
          <SoonBadge label={soonLabel} />
        )}
      </View>
      {href ? <Text style={[ls.chev, { color: colors.muted }]}>›</Text> : null}
    </View>
  );
  return href ? (
    <LinkPress href={href}>{body}</LinkPress>
  ) : (
    body
  );
}

/** A level's own cover: eyebrow, big title, subtitle and chips. */
export function LevelCover({ eyebrow, sa, en, chips = [], accent, children }: { eyebrow?: string; sa: string; en?: string; chips?: string[]; accent?: string; children?: ReactNode }) {
  const { colors } = useTheme();
  return (
    <View style={[ls.cover, { backgroundColor: colors.card, borderColor: colors.line, borderLeftColor: accent ?? colors.forest }]}>
      {eyebrow ? <Text style={[ls.label, { marginTop: 0, color: colors.turmericText }]}>{eyebrow}</Text> : null}
      <Text style={[ls.coverSa, { color: colors.ink }]}>{sa}</Text>
      {en ? <Text style={[ls.sub, { color: colors.muted }]}>{en}</Text> : null}
      {chips.length ? (
        <View style={[st.chips, { marginTop: 6 }]}>
          {chips.slice(0, 3).map((c) => <Text key={c} style={[st.chip, { color: colors.ink, backgroundColor: colors.paper, borderColor: colors.line }]}>{c}</Text>)}
        </View>
      ) : null}
      {children}
    </View>
  );
}

export function GroupTitle({ children }: { children: ReactNode }) {
  const { colors } = useTheme();
  return <Text style={[ls.label, { fontSize: 13, color: colors.turmericText }]}>{children}</Text>;
}

const st = StyleSheet.create({
  chips: { flexDirection: "row", flexWrap: "wrap", gap: 6, marginTop: 4 },
  chip: { fontSize: 12, borderWidth: 1, borderRadius: 999, paddingHorizontal: 8, paddingVertical: 2, overflow: "hidden" },
  extra: { fontSize: 12, fontWeight: "700", marginTop: 4 },
});
