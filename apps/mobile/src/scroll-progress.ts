import { useCallback, useEffect, useRef } from "react";
import type { LayoutChangeEvent, NativeScrollEvent, NativeSyntheticEvent } from "react-native";
import { recordProgress } from "@aaptakosha/core";
import { useApp } from "./providers";

/**
 * Reading progress for scrolling pages without per-verse tracking (study notes,
 * modules, curriculum chapters): furthest scroll position, saved after a pause.
 * Pages too short to scroll count as read once opened.
 */
export function useScrollProgress(contentId: string | undefined, ready: boolean) {
  const { update } = useApp();
  const furthest = useRef(0);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);

  const save = useCallback(
    (pct: number) => {
      if (!contentId) return;
      if (timer.current) clearTimeout(timer.current);
      timer.current = setTimeout(() => update((d) => recordProgress(d, contentId, pct)), 1500);
    },
    [contentId, update],
  );

  useEffect(() => () => {
    if (timer.current) clearTimeout(timer.current);
  }, []);

  const onScroll = useCallback(
    (e: NativeSyntheticEvent<NativeScrollEvent>) => {
      const { contentOffset, layoutMeasurement, contentSize } = e.nativeEvent;
      if (!ready || contentSize.height <= 0) return;
      const pct = Math.min(100, Math.round(((contentOffset.y + layoutMeasurement.height) / contentSize.height) * 100));
      const value = pct >= 97 ? 100 : pct;
      if (value > furthest.current) {
        furthest.current = value;
        save(value);
      }
    },
    [ready, save],
  );

  const viewport = useRef(0);
  const contentH = useRef(0);
  const checkShort = useCallback(() => {
    if (ready && viewport.current > 0 && contentH.current > 0 && contentH.current <= viewport.current + 4 && furthest.current < 100) {
      furthest.current = 100;
      save(100);
    }
  }, [ready, save]);
  const onLayout = useCallback(
    (e: LayoutChangeEvent) => {
      viewport.current = e.nativeEvent.layout.height;
      checkShort();
    },
    [checkShort],
  );
  const onContentSizeChange = useCallback(
    (_w: number, h: number) => {
      contentH.current = h;
      checkShort();
    },
    [checkShort],
  );

  return { onScroll, onLayout, onContentSizeChange, scrollEventThrottle: 250 };
}
