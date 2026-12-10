"use client";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Bi } from "@/components/bi";
import { CardGrid, CollectionCard } from "@/components/cards";
import { Flashcards, type DeckSummary } from "@/components/flashcards";
import { DeckStats } from "@/components/study-stats";

export type DeckGroup = { subject: string; label: { en: string; hi: string }; decks: { deck_id: string; sa: string; en: string }[] };

/** Deck cards grouped by subject; each opens a study session for that deck (?deck=). */
function DeckGroups({ groups, decks }: { groups: DeckGroup[]; decks: DeckSummary[] }) {
  const ids = new Map(decks.map((d) => [d.deck_id, d.cards.map((c) => c.card_id)]));
  return (
    <>
      {groups.map((g) => (
        <section key={g.subject} className="kgroup">
          <div className="kgroup-head"><h2><Bi en={g.label.en} hi={g.label.hi} /></h2></div>
          <CardGrid>
            {g.decks.map((d) => (
              <CollectionCard key={d.deck_id} href={`/flashcards?deck=${encodeURIComponent(d.deck_id)}`} sa={d.sa} en={d.en} extra={<DeckStats ids={ids.get(d.deck_id) ?? []} />} />
            ))}
          </CardGrid>
        </section>
      ))}
    </>
  );
}

export function FlashcardsWithQuery({ decks, groups }: { decks: DeckSummary[]; groups: DeckGroup[] }) {
  const params = useSearchParams();
  const deck = params.get("deck") ?? undefined;
  // ?dravya=a,b,c from "Revise these" on /dravya (ids are checked against the cards themselves).
  const dravyaIds = (params.get("dravya") ?? "").split(",").map((s) => s.trim()).filter((s) => /^[a-z0-9-]+$/.test(s));
  const session = <Flashcards key={`${deck ?? "all"}|${dravyaIds.join(",")}`} decks={decks} initialDeck={deck} dravyaIds={dravyaIds} />;
  if (deck || dravyaIds.length) {
    return (
      <>
        <p><Link href="/flashcards" prefetch={false}>← <Bi en="All decks" hi="सभी डेक" /></Link></p>
        {session}
      </>
    );
  }
  return (
    <>
      <section className="kgroup">
        <div className="kgroup-head"><h2><Bi en="Review due cards (all decks)" hi="बकाया कार्ड दोहराएँ (सभी डेक)" /></h2></div>
        {session}
      </section>
      <DeckGroups groups={groups} decks={decks} />
    </>
  );
}
