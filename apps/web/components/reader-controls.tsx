"use client";
import { useEffect, useState } from "react";
import { DEFAULTS, LAYERS, READER_KEY, TINTS, type Layer, type Settings, type Tint } from "@/lib/reader-settings";
import type { MessageKey } from "@aaptakosha/core";
import { useLocale } from "./providers";

/**
 * Sticky layer switcher (Shloka | + Translation | + Explanation | + Commentary, Hindi in Hindi mode) and reading settings for the whole chapter.
 * Settings live in localStorage and are applied as data attributes / CSS variables on #reader,
 * so the server-rendered chapter never re-renders.
 */
const clamp = (n: unknown, lo: number, hi: number, d: number) => (typeof n === "number" && Number.isFinite(n) ? Math.min(hi, Math.max(lo, n)) : d);

function read(): Settings {
  try {
    const s = JSON.parse(localStorage.getItem(READER_KEY) ?? "{}") as Partial<Settings>;
    return {
      layer: LAYERS.includes(s.layer as Layer) ? (s.layer as Layer) : DEFAULTS.layer,
      shloka: clamp(s.shloka, 16, 30, DEFAULTS.shloka),
      hindi: clamp(s.hindi, 15, 24, DEFAULTS.hindi),
      lh: clamp(s.lh, 1.5, 2.4, DEFAULTS.lh),
      tint: TINTS.includes(s.tint as Tint) ? (s.tint as Tint) : DEFAULTS.tint,
    };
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
  const [s, setS] = useState<Settings>(DEFAULTS);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    setS(read());
    setLoaded(true);
  }, []);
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
  const chosen = LAYERS.indexOf(s.layer);
  const effective = LAYERS.reduce<Layer>((acc, l, i) => (i <= chosen && available[l] ? l : acc), "shloka");

  const set = (patch: Partial<Settings>) => setS((p) => ({ ...p, ...patch }));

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
          <button type="button" className="link-btn" onClick={() => setS({ ...DEFAULTS, layer: s.layer })}>
            {hi ? "आकार व रंग पहले जैसा करें" : "Reset size and tint"}
          </button>
        </div>
      </details>
    </div>
  );
}
