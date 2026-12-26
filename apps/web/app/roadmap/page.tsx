import type { Metadata } from "next";
import Link from "next/link";
import { Bi } from "@/components/bi";
import { RoadmapCards } from "@/components/roadmap-cards";
import { ROADMAP, STATUS_LABEL, type RoadmapStatus } from "@/lib/roadmap";

export const metadata: Metadata = {
  title: "Roadmap",
  description: "What's coming to AaptaKosha: verse-linked MCQs, smart revision, the Android app, offline downloads, audio recitation and more.",
  alternates: { canonical: "/roadmap" },
};

const ORDER: RoadmapStatus[] = ["in_progress", "next", "planned", "shipped"];

export default function RoadmapPage() {
  return (
    <div className="stack roadmap-page">
      <header className="page-head">
        <p className="eyebrow"><Bi hi="रोडमैप" en="Roadmap" /></p>
        <h1><Bi hi="आगामी सुविधाएँ" en="What's coming" /></h1>
        <p className="lead muted">
          <Bi
            hi="हम आप्तकोश को आगे क्या-क्या दे रहे हैं, और क्या पहले ही दे चुके हैं। कोई सुझाव हो तो नीचे ‘प्रतिक्रिया’ से बताएँ।"
            en="What we're building next, and what we have already shipped. Have an idea? Tell us through Feedback in the footer."
          />
        </p>
      </header>
      {ORDER.map((s) => {
        const items = ROADMAP.filter((r) => r.status === s);
        if (!items.length) return null;
        return (
          <section key={s} className="band" aria-labelledby={`rm-${s}`}>
            <h2 id={`rm-${s}`} className={`band-title rm-group rm-group-${s}`}><Bi hi={STATUS_LABEL[s].hi} en={STATUS_LABEL[s].en} /></h2>
            <RoadmapCards items={items} />
          </section>
        );
      })}
      <p className="muted small">
        <Bi hi="केवल Android की तिथियाँ तय हैं; बाकी क्रम बदल सकता है।" en="Only the Android dates are fixed; the rest of the order may change." />{" "}
        <Link href="/samhita"><Bi hi="तब तक, पढ़ना शुरू करें →" en="Meanwhile, start reading →" /></Link>
      </p>
    </div>
  );
}
