import type { Metadata } from "next";
import Link from "next/link";
import { Suspense } from "react";
import { DravyaCompare } from "@/components/dravya-compare";
import { T } from "@/components/providers";
import { compareData, dravyaSets } from "@/lib/dravya";
import "../dravya.css";

export const metadata: Metadata = { title: "Compare dravya", description: "Compare dravya side by side: rasa, guna, virya, vipaka, karma and gana.", robots: { index: false }, alternates: { canonical: "/dravya/compare" } };

export default async function DravyaComparePage() {
  const sets = await dravyaSets();
  return (
    <div className="stack">
      <nav className="crumbs"><Link href="/dravya"><T k="dravya_back" /></Link></nav>
      <h1><T k="dravya_compare_title" /></h1>
      <Suspense>
        <DravyaCompare items={compareData(sets)} deckId={`deck.${sets[0]?.content_id ?? "dravya.starter"}`} />
      </Suspense>
      <p className="muted small"><T k="dravya_study_only" /></p>
    </div>
  );
}
