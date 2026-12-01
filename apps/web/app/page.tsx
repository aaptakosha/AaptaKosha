import Link from "next/link";
import { DailyShloka, type DailyItem } from "@/components/daily-shloka";
import { HomeStatus } from "@/components/home-status";
import { T } from "@/components/providers";
import { content, registry, titleOf } from "@/lib/content";

export default async function HomePage() {
  const set = await content.dailySet();
  const items: DailyItem[] = [];
  for (const it of set.items) {
    const found = await content.verse(it.chapter_id, it.verse_id);
    if (!found) continue;
    items.push({
      chapter_id: it.chapter_id,
      verse_id: it.verse_id,
      chapter_title: `${found.chapter.text_title_hi} · ${found.chapter.title_hi}`,
      label: found.verse.label,
      sanskrit: found.verse.sanskrit,
      anuvad_hi: found.verse.anuvad_hi,
    });
  }
  const titles = Object.fromEntries(registry.entries.filter((e) => e.kind === "samhita_chapter").map((e) => [e.content_id, titleOf(e)]));
  const tiles = [
    { href: "/samhita", icon: "📜", k: "nav_samhita" as const },
    { href: "/curriculum", icon: "🎓", k: "nav_curriculum" as const },
    { href: "/practice", icon: "✅", k: "nav_practice" as const },
    { href: "/flashcards", icon: "🃏", k: "nav_flashcards" as const },
    { href: "/dravya", icon: "🌿", k: "nav_dravya" as const },
    { href: "/progress", icon: "📈", k: "nav_progress" as const },
  ];
  return (
    <div className="stack">
      <section className="hero">
        <h1><T k="app_name" /></h1>
        <p className="lead"><T k="tagline" /></p>
      </section>
      <DailyShloka items={items} />
      <HomeStatus titles={titles} />
      <section className="tile-grid">
        {tiles.map((x) => (
          <Link key={x.href} href={x.href} className="tile">
            <span className="tile-icon" aria-hidden>{x.icon}</span>
            <span><T k={x.k} /></span>
          </Link>
        ))}
      </section>
    </div>
  );
}
