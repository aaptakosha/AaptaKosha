"use client";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import type { Locale } from "@aaptakosha/core";
import { Icon, type IconName } from "./icons";
import { KoshaMark } from "./kosha-mark";
import { useLocale, useUserData } from "./providers";
import { ThemeToggle } from "./theme-toggle";

type Item = { href: string; hi: string; en: string };
const pick = (l: Locale, x: { hi: string; en: string }) => (l === "hi" ? x.hi : x.en);

const PRIMARY: Item[] = [
  { href: "/samhita", hi: "संहिता", en: "Samhita" },
  { href: "/curriculum", hi: "पाठ्यक्रम", en: "Curriculum" },
  { href: "/practice", hi: "अभ्यास", en: "Practice" },
  { href: "/flashcards", hi: "दोहराएँ", en: "Revise" },
  { href: "/roadmap", hi: "आगामी", en: "Roadmap" },
];

const MORE: { title: { hi: string; en: string }; items: Item[] }[] = [
  {
    title: { hi: "अध्ययन", en: "Study" },
    items: [
      { href: "/curriculum", hi: "पाठ्यक्रम", en: "Curriculum" },
      { href: "/dravya", hi: "द्रव्य कार्ड", en: "Dravya cards" },
      { href: "/mock", hi: "मॉक टेस्ट", en: "Mock test" },
      { href: "/practice/aiapget", hi: "P-NET (AIAPGET) PYQ", en: "P-NET (AIAPGET) PYQ" },
      { href: "/flashcards", hi: "फ़्लैशकार्ड", en: "Flashcards" },
      { href: "/notes", hi: "अध्ययन नोट्स", en: "Study notes" },
      { href: "/search", hi: "खोजें", en: "Search" },
    ],
  },
  {
    title: { hi: "मेरा", en: "Mine" },
    items: [
      { href: "/progress", hi: "प्रगति", en: "Progress" },
      { href: "/exam", hi: "परीक्षा उलटी गिनती", en: "Exam countdown" },
      { href: "/bookmarks", hi: "बुकमार्क", en: "Bookmarks" },
      { href: "/notes#mine", hi: "मेरे नोट्स", en: "My notes" },
    ],
  },
  {
    title: { hi: "आप्तकोश", en: "AaptaKosha" },
    items: [
      { href: "/roadmap", hi: "आगामी सुविधाएँ", en: "Roadmap" },
      { href: "/privacy", hi: "गोपनीयता", en: "Privacy" },
    ],
  },
];

const TABS: (Item & { icon: IconName })[] = [
  { href: "/", hi: "होम", en: "Home", icon: "home" },
  { href: "/samhita", hi: "संहिता", en: "Samhita", icon: "samhita" },
  { href: "/curriculum", hi: "पाठ्यक्रम", en: "Curriculum", icon: "curriculum" },
  { href: "/practice", hi: "अभ्यास", en: "Practice", icon: "practice" },
  { href: "/progress", hi: "मैं", en: "Me", icon: "me" },
];

function useActive() {
  const path = usePathname() ?? "/";
  return (href: string) => (href === "/" ? path === "/" : path === href || path.startsWith(`${href}/`));
}

export function Nav() {
  const { t, locale, setLocale } = useLocale();
  const { session } = useUserData();
  const path = usePathname();
  const router = useRouter();
  const active = useActive();
  const [q, setQ] = useState("");
  const more = useRef<HTMLDetailsElement>(null);

  // Close the "More" menu after navigating or when clicking outside it.
  useEffect(() => {
    if (more.current) more.current.open = false;
  }, [path]);
  useEffect(() => {
    const onDoc = (e: MouseEvent) => {
      if (more.current?.open && !more.current.contains(e.target as Node)) more.current.open = false;
    };
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape" && more.current?.open) {
        more.current.open = false;
        more.current.querySelector("summary")?.focus();
      }
    };
    document.addEventListener("click", onDoc);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("click", onDoc);
      document.removeEventListener("keydown", onKey);
    };
  }, []);

  const search = (e: React.FormEvent) => {
    e.preventDefault();
    const v = q.trim();
    router.push(v ? `/search?q=${encodeURIComponent(v)}` : "/search");
    setQ("");
  };

  return (
    <header className="topbar">
      <a href="#main" className="skip-link">{locale === "hi" ? "मुख्य सामग्री पर जाएँ" : "Skip to content"}</a>
      <div className="topbar-inner">
        <Link href="/" className="brand" aria-label={`${t("app_name")} — ${locale === "hi" ? "मुख्य पृष्ठ" : "home"}`}>
          <KoshaMark size={30} />
          <span className="brand-name">{t("app_name")}</span>
        </Link>
        <nav className="nav" aria-label={locale === "hi" ? "मुख्य" : "Main"}>
          {PRIMARY.map((l) => (
            <Link key={l.href} href={l.href} className={active(l.href) ? "nav-link active" : "nav-link"} aria-current={active(l.href) ? "page" : undefined}>
              {pick(locale, l)}
            </Link>
          ))}
        </nav>
        <div className="topbar-actions">
          {path !== "/search" && (
            <form role="search" action="/search" method="get" className="nav-search" onSubmit={search}>
              <Icon name="search" size={18} className="nav-search-icon" />
              <input type="search" name="q" value={q} onChange={(e) => setQ(e.target.value)} placeholder={t("search")} aria-label={t("search")} />
            </form>
          )}
          <Link href="/search" className="icon-chip search-mobile" aria-label={t("search")}>
            <Icon name="search" size={20} />
          </Link>
          <ThemeToggle />
          <button type="button" className="chip lang-chip" onClick={() => setLocale(locale === "hi" ? "en" : "hi")} aria-label={t("language")}>
            {locale === "hi" ? "EN" : "हि"}
          </button>
          <details className="more" ref={more}>
            <summary className="chip more-btn" aria-label={locale === "hi" ? "और" : "More"}>
              <Icon name="more" size={18} />
              <span className="more-label">{locale === "hi" ? "और" : "More"}</span>
            </summary>
            <div className="more-panel">
              {MORE.map((g) => (
                <div key={g.title.en} className="more-group">
                  <p className="more-title">{pick(locale, g.title)}</p>
                  <ul>
                    {g.items.map((it) => (
                      <li key={it.href}>
                        <Link href={it.href} className="more-link" aria-current={active(it.href) ? "page" : undefined}>
                          {pick(locale, it)}
                        </Link>
                      </li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </details>
          <Link href={session ? "/progress" : "/sign-in"} className="btn btn-small signin">
            {session ? t("nav_me") : t("sign_in")}
          </Link>
        </div>
      </div>
    </header>
  );
}

/** Bottom tab bar, shown only on small screens (<640px). */
export function TabBar() {
  const { locale } = useLocale();
  const active = useActive();
  return (
    <nav className="tabbar" aria-label={locale === "hi" ? "मुख्य टैब" : "Main tabs"}>
      {TABS.map((tab) => (
        <Link key={tab.href} href={tab.href} className={active(tab.href) ? "tab active" : "tab"} aria-current={active(tab.href) ? "page" : undefined}>
          <Icon name={tab.icon} size={22} />
          <span>{pick(locale, tab)}</span>
        </Link>
      ))}
    </nav>
  );
}
