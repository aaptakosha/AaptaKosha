"use client";
import Link from "next/link";
import { useEffect, useState, type ReactNode } from "react";
import { useLocale } from "./providers";

export type HubTab = "read" | "notes" | "practice";
const TABS: { id: HubTab; en: string; hi: string }[] = [
  { id: "read", en: "Read", hi: "पढ़ें" },
  { id: "notes", en: "Notes", hi: "नोट्स" },
  { id: "practice", en: "Practice", hi: "अभ्यास" },
];

function tabFromHash(): HubTab {
  const h = typeof location === "undefined" ? "" : location.hash.slice(1);
  return h === "notes" || h === "practice" ? h : "read";
}

/**
 * Chapter hub tabs (Read · Notes · Practice). All three panels are server-rendered; the active one is chosen by
 * the URL hash (#notes, #practice), so the tabs work as plain anchors without JavaScript (CSS :target) and links
 * from elsewhere can open a tab directly.
 */
export function ChapterHub({ read, notes, practice, counts }: { read: ReactNode; notes: ReactNode; practice: ReactNode; counts: Partial<Record<HubTab, number>> }) {
  const { locale } = useLocale();
  const [tab, setTab] = useState<HubTab | null>(null);
  useEffect(() => {
    const sync = () => setTab(tabFromHash());
    sync();
    window.addEventListener("hashchange", sync);
    return () => window.removeEventListener("hashchange", sync);
  }, []);
  const panels: Record<HubTab, ReactNode> = { read, notes, practice };
  return (
    <div className="hub" data-tab={tab ?? undefined}>
      <div className="hub-tabs" role="tablist" aria-label={locale === "hi" ? "अध्याय" : "Chapter"}>
        {TABS.map((t) => (
          <a
            key={t.id}
            href={`#${t.id}`}
            role="tab"
            id={`tab-${t.id}`}
            aria-controls={t.id}
            aria-selected={(tab ?? "read") === t.id}
            className="hub-tab"
            onClick={(e) => {
              e.preventDefault();
              history.replaceState(null, "", t.id === "read" ? location.pathname : `#${t.id}`);
              setTab(t.id);
            }}
          >
            {locale === "hi" ? t.hi : t.en}
            {counts[t.id] ? <span className="hub-count">{counts[t.id]}</span> : null}
          </a>
        ))}
      </div>
      <div className="hub-panels">
        {TABS.map((t) => (
          <section key={t.id} id={t.id} role="tabpanel" aria-labelledby={`tab-${t.id}`} className="hub-panel">
            {panels[t.id]}
          </section>
        ))}
      </div>
    </div>
  );
}

/** The same tab bar on the reader page (the Read tab's own URL): Notes and Practice link back to the hub. */
export function HubTabLinks({ hub, counts }: { hub: string; counts: Partial<Record<HubTab, number>> }) {
  const { locale } = useLocale();
  return (
    <nav className="hub-tabs hub-tabs-links" aria-label={locale === "hi" ? "अध्याय" : "Chapter"}>
      {TABS.map((t) =>
        t.id === "read" ? (
          <span key={t.id} className="hub-tab" aria-current="page">{locale === "hi" ? t.hi : t.en}</span>
        ) : (
          <Link key={t.id} href={`${hub}#${t.id}`} className="hub-tab" prefetch={false}>
            {locale === "hi" ? t.hi : t.en}
            {counts[t.id] ? <span className="hub-count">{counts[t.id]}</span> : null}
          </Link>
        ),
      )}
    </nav>
  );
}
