"use client";
import { useEffect, useState } from "react";
import { DEFAULTS, LAYERS, READER_KEY, TINTS, type Layer, type Settings } from "@/lib/reader-settings";
import { effectiveLayer, parseReaderSettings, setPref, type MessageKey } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

/**
 * Sticky layer switcher (Shloka | + Translation | + Explanation | + Commentary, Hindi in Hindi mode) and reading settings for the whole chapter.
 * Settings live in localStorage and are applied as data attributes / CSS variables on #reader,
 * so the server-rendered chapter never re-renders. A change is also saved as the account's
 * "reader" preference, so it follows the learner to the Android app (and back).
 */
function read(): Settings {
  try {
    return parseReaderSettings(localStorage.getItem(READER_KEY));
  } catch {
    return DEFAULTS;
  }
}

function apply(s: Settings) {
  const el = document.getElementById("reader");
  if (!el) return;
  el.dataset.layer = s.layer;
  el.dataset.tint = s.tint;
  el.style.setProperty("--shloka-size", `${s.shloka}px`);
  el.style.setProperty("--hindi-size", `${s.hindi}px`);
  el.style.setProperty("--reader-lh", String(s.lh));
}

const LAYER_KEY = { shloka: "layer_shloka", anuvad: "layer_anuvad", vyakhya: "layer_vyakhya", tika: "layer_tika" } as const satisfies Record<Layer, MessageKey>;

export function ReaderControls({ available }: { available: Record<Layer, boolean> }) {
  const { locale, t } = useLocale();
  const hi = locale === "hi";
  const { data, update } = useUserData();
  const [s, setS] = useState<Settings>(DEFAULTS);
  const [loaded, setLoaded] = useState(false);
  const synced = data.prefs?.reader;

  useEffect(() => {
    setS(read());
    setLoaded(true);
  }, []);
  // Settings chosen on another device arrive through sync.
  useEffect(() => {
    if (!synced) return;
    const next = parseReaderSettings(synced.value);
    setS((cur) => (JSON.stringify(cur) === JSON.stringify(next) ? cur : next));
  }, [synced]);
  useEffect(() => {
    if (!loaded) return;
    apply(s);
    try {
      localStorage.setItem(READER_KEY, JSON.stringify(s));
    } catch {
      /* storage full or blocked: settings still apply for this visit */
    }
  }, [s, loaded]);

  // A saved depth may not exist in this chapter (e.g. no व्याख्या): highlight the deepest layer actually shown.
  const effective = effectiveLayer(s.layer, available);

  const choose = (next: Settings) => {
    setS(next);
    update((d) => setPref(d, "reader", next));
  };
  const set = (patch: Partial<Settings>) => choose(parseReaderSettings({ ...s, ...patch }));

  return (
    <div className="reader-toolbar">
      <div className="seg" role="group" aria-label={hi ? "पाठ की परतें" : "Text layers"}>
        {LAYERS.map((l) => (
          <button
            key={l}
            type="button"
            lang={locale}
            className={effective === l ? "seg-btn on" : "seg-btn"}
            aria-pressed={effective === l}
            disabled={!available[l]}
            title={!available[l] ? (hi ? "इस अध्याय में उपलब्ध नहीं" : "Not available in this chapter") : undefined}
            onClick={() => set({ layer: l })}
          >
            {t(LAYER_KEY[l])}
          </button>
        ))}
      </div>
      <details className="reader-settings">
        <summary className="chip" aria-label={hi ? "पठन सेटिंग" : "Reading settings"}>
          <span aria-hidden>Aa</span>
        </summary>
        <div className="settings-panel">
          <p className="settings-title">{hi ? "पठन सेटिंग" : "Reading settings"}</p>
          <label>
            <span>{hi ? "श्लोक का आकार" : "Shloka size"} <output>{s.shloka}px</output></span>
            <input type="range" min={16} max={30} step={1} value={s.shloka} onChange={(e) => set({ shloka: Number(e.target.value) })} />
          </label>
          <label>
            <span>{hi ? "हिन्दी पाठ का आकार" : "Hindi text size"} <output>{s.hindi}px</output></span>
            <input type="range" min={15} max={24} step={1} value={s.hindi} onChange={(e) => set({ hindi: Number(e.target.value) })} />
          </label>
          <label>
            <span>{hi ? "पंक्ति अंतर" : "Line spacing"} <output>{s.lh.toFixed(1)}</output></span>
            <input type="range" min={1.5} max={2.4} step={0.1} value={s.lh} onChange={(e) => set({ lh: Number(e.target.value) })} />
          </label>
          <fieldset className="tint-row">
            <legend>{hi ? "पृष्ठ का रंग" : "Paper tint"}</legend>
            {TINTS.map((t) => (
              <label key={t} className={`tint tint-${t}`}>
                <input type="radio" name="reader-tint" value={t} checked={s.tint === t} onChange={() => set({ tint: t })} />
                <span>{t === "patra" ? (hi ? "ताड़पत्र" : "Palm leaf") : t === "neem" ? (hi ? "नीम" : "Neem") : hi ? "रात्रि" : "Night"}</span>
              </label>
            ))}
          </fieldset>
          <button type="button" className="link-btn" onClick={() => choose({ ...DEFAULTS, layer: s.layer })}>
            {hi ? "आकार व रंग पहले जैसा करें" : "Reset size and tint"}
          </button>
        </div>
      </details>
    </div>
  );
}
