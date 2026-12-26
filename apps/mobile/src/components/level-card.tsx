import type { Href } from "expo-router";
import type { ReactNode } from "react";
import { StyleSheet, Text, View } from "react-native";
import { useColors, themed } from "../theme";
import { useLibraryStyles as useLs } from "./library-styles";
import { LinkPress, SoonBadge } from "./ui";

/**
 * Card for a level's children (same pattern as the Samhita screens): number, main title big (`sa`),
 * the other-language line small (`en`), up to three chips and an optional score line. Without href it is greyed "Coming soon".
 */
export function LevelCard({ href, number, sa, en, chips = [], extra, accent, soonLabel }: { href?: Href; number?: string; sa: string; en?: string; chips?: string[]; extra?: ReactNode; accent?: string; soonLabel: string }) {  const colors = useColors();
  const ls = useLs();
  const st = useSt();
  const tone = accent ?? colors.forestFill;

  const body = (
    <View style={[ls.card, !href && ls.cardSoon]}>
      {number ? (
        <View style={[ls.num, { backgroundColor: href ? tone : colors.paperDeep }]}>
          <Text style={[ls.numText, !href && { color: colors.muted }]} numberOfLines={1}>{number}</Text>
        </View>
      ) : null}
      <View style={{ flex: 1, gap: 2 }}>
        <Text style={[ls.title, !href && { color: colors.muted }]}>{sa}</Text>
        {en ? <Text style={ls.sub}>{en}</Text> : null}
        {href ? (
          <>
            {chips.length ? (
              <View style={st.chips}>
                {chips.slice(0, 3).map((c) => <Text key={c} style={st.chip}>{c}</Text>)}
              </View>
            ) : null}
            {extra ? <Text style={st.extra}>{extra}</Text> : null}
          </>
        ) : (
          <SoonBadge label={soonLabel} />
        )}
      </View>
      {href ? <Text style={ls.chev}>›</Text> : null}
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
  const colors = useColors();
  const st = useSt();
  const ls = useLs();

  return (
    <View style={[ls.cover, { borderLeftColor: accent ?? colors.forest }]}>
      {eyebrow ? <Text style={[ls.label, { marginTop: 0 }]}>{eyebrow}</Text> : null}
      <Text style={ls.coverSa}>{sa}</Text>
      {en ? <Text style={ls.sub}>{en}</Text> : null}
      {chips.length ? <View style={[st.chips, { marginTop: 6 }]}>{chips.slice(0, 3).map((c) => <Text key={c} style={st.chip}>{c}</Text>)}</View> : null}
      {children}
    </View>
  );
}

export function GroupTitle({ children }: { children: ReactNode }) {
  const ls = useLs();
  return <Text style={[ls.label, { fontSize: 13 }]}>{children}</Text>;
}

const useSt = themed((colors) => StyleSheet.create({
  chips: { flexDirection: "row", flexWrap: "wrap", gap: 6, marginTop: 4 },
  chip: { fontSize: 12, color: colors.ink, backgroundColor: colors.paper, borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 8, paddingVertical: 2, overflow: "hidden" },
  extra: { fontSize: 12, fontWeight: "700", color: colors.forest, marginTop: 4 },
}));
