import type { Metadata } from "next";
import { Suspense } from "react";
import { T } from "@/components/providers";
import { SiteSearch } from "@/components/site-search";
import { searchParts } from "@/lib/search-index";

export const metadata: Metadata = {
  title: "Search",
  description: "Search Samhita chapters and shlokas, NCISM curriculum subjects and topics, dravya and study notes.",
  alternates: { canonical: "/search" },
};

export default function SearchPage() {
  return (
    <div className="stack">
      <h1><T k="search_title" /></h1>
      <Suspense>
        <SiteSearch parts={searchParts()} />
      </Suspense>
    </div>
  );
}
