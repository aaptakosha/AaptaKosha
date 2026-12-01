"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import type { MessageKey } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

const LINKS: { href: string; key: MessageKey }[] = [
  { href: "/", key: "nav_home" },
  { href: "/samhita", key: "nav_samhita" },
  { href: "/curriculum", key: "nav_curriculum" },
  { href: "/practice", key: "nav_practice" },
  { href: "/flashcards", key: "nav_flashcards" },
  { href: "/dravya", key: "nav_dravya" },
  { href: "/progress", key: "nav_progress" },
];

export function Nav() {
  const { t, locale, setLocale } = useLocale();
  const { session } = useUserData();
  const path = usePathname();
  const active = (href: string) => (href === "/" ? path === "/" : path.startsWith(href));
  return (
    <header className="topbar">
      <div className="topbar-inner">
        <Link href="/" className="brand" aria-label={t("app_name")}>
          <span className="brand-mark" aria-hidden>
            ❦
          </span>
          <span>{t("app_name")}</span>
        </Link>
        <nav className="nav" aria-label="Main">
          {LINKS.map((l) => (
            <Link key={l.href} href={l.href} className={active(l.href) ? "nav-link active" : "nav-link"}>
              {t(l.key)}
            </Link>
          ))}
        </nav>
        <div className="topbar-actions">
          <button
            type="button"
            className="chip"
            onClick={() => setLocale(locale === "hi" ? "en" : "hi")}
            aria-label={t("language")}
          >
            {locale === "hi" ? "English" : "हिन्दी"}
          </button>
          <Link href={session ? "/progress" : "/sign-in"} className="chip chip-solid">
            {session ? t("nav_me") : t("sign_in")}
          </Link>
        </div>
      </div>
    </header>
  );
}
