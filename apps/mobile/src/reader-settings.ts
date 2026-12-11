/** Reader settings on the device (AsyncStorage), same shape and limits as the website (@aaptakosha/core). */
import AsyncStorage from "@react-native-async-storage/async-storage";
import { useCallback, useEffect, useRef, useState } from "react";
import { parseReaderSettings, READER_DEFAULTS, READER_KEY, setPref, type ReaderSettings, type Tint } from "@aaptakosha/core";
import { useApp } from "./providers";
import { colors } from "./theme";

/** A change is also saved as the account's "reader" preference, so it follows the learner to the website (and back). */
export function useReaderSettings() {
  const { data, update: updateData } = useApp();
  const synced = data.prefs?.reader;
  const [settings, setSettings] = useState<ReaderSettings>(READER_DEFAULTS);
  const [loaded, setLoaded] = useState(false);
  const settingsRef = useRef(settings);
  useEffect(() => {
    settingsRef.current = settings;
  }, [settings]);
  useEffect(() => {
    let alive = true;
    AsyncStorage.getItem(READER_KEY)
      .then((raw) => alive && setSettings(parseReaderSettings(raw)))
      .catch(() => undefined)
      .finally(() => alive && setLoaded(true));
    return () => {
      alive = false;
    };
  }, []);
  // Settings chosen on another device arrive through sync.
  useEffect(() => {
    if (!synced) return;
    const next = parseReaderSettings(synced.value);
    setSettings((cur) => (JSON.stringify(cur) === JSON.stringify(next) ? cur : next));
  }, [synced]);
  const update = useCallback(
    (patch: Partial<ReaderSettings>) => {
      const next = parseReaderSettings({ ...settingsRef.current, ...patch });
      settingsRef.current = next;
      setSettings(next);
      void AsyncStorage.setItem(READER_KEY, JSON.stringify(next)).catch(() => undefined);
      updateData((d) => setPref(d, "reader", next));
    },
    [updateData],
  );
  return { settings, update, loaded };
}

/** Paper tint colours (mirrors the website reader's tints). */
export type TintColors = { bg: string; ink: string; sanskrit: string; label: string; muted: string; card: string; line: string; soft: string; link: string };
export const TINT_COLORS: Record<Tint, TintColors> = {
  patra: { bg: colors.paper, ink: colors.ink, sanskrit: colors.sanskrit, label: colors.forest, muted: colors.muted, card: colors.card, line: colors.line, soft: colors.forestSoft, link: colors.forest },
  neem: { bg: "#edf4ef", ink: colors.ink, sanskrit: colors.sanskrit, label: colors.forest, muted: colors.muted, card: "#f7fbf8", line: "#cfe0d5", soft: "#dcebe1", link: colors.forest },
  night: { bg: "#15130f", ink: "#ece3cf", sanskrit: "#f3d9a4", label: "#d8b46a", muted: "#bfb59f", card: "#1d1a15", line: "#2d281e", soft: "#24201a", link: "#9fc7b3" },
};
