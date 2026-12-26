"use client";
/**
 * Appearance switch for the whole site. With no choice saved, the site follows the device
 * (`color-scheme: light dark` on :root, and every colour token is a light-dark() pair). Pressing the
 * button cycles follow-device → light → dark; the pick is remembered on this device and applied to
 * <html data-theme> before the first paint by THEME_BOOT in app/layout.tsx.
 */
import { useEffect, useState } from "react";
import { Icon, type IconName } from "./icons";
import { useLocale } from "./providers";

export const THEME_KEY = "aaptakosha:theme";
export type ThemeChoice = "system" | "light" | "dark";
const CYCLE: ThemeChoice[] = ["system", "light", "dark"];
const ICON: Record<ThemeChoice, IconName> = { system: "contrast", light: "sun", dark: "moon" };

function readStored(): ThemeChoice {
  try {
    const v = localStorage.getItem(THEME_KEY);
    return v === "light" || v === "dark" ? v : "system";
  } catch {
    return "system";
  }
}

export function ThemeToggle() {
  const { locale } = useLocale();
  const hi = locale === "hi";
  const [choice, setChoice] = useState<ThemeChoice>("system");

  useEffect(() => setChoice(readStored()), []);
  useEffect(() => {
    if (choice === "system") delete document.documentElement.dataset.theme;
    else document.documentElement.dataset.theme = choice;
    try {
      localStorage.setItem(THEME_KEY, choice);
    } catch {
      /* private mode: the choice lasts for this visit */
    }
  }, [choice]);

  const next = CYCLE[(CYCLE.indexOf(choice) + 1) % CYCLE.length]!;
  const name = (c: ThemeChoice) => (c === "system" ? (hi ? "यन्त्र अनुसार" : "Device") : c === "light" ? (hi ? "उजला" : "Light") : hi ? "गहरा" : "Dark");
  const label = hi
    ? `रंग: ${name(choice)}। ${name(next)} पर ले जाएँ`
    : `Appearance: ${name(choice)}. Switch to ${name(next).toLowerCase()}`;

  return (
    <button type="button" className="chip theme-chip" onClick={() => setChoice(next)} aria-label={label} title={label} data-choice={choice}>
      <Icon name={ICON[choice]} size={18} />
    </button>
  );
}
