import { buildSiteIndex, buildVerseIndex, searchParts } from "@/lib/search-index";

/** Prebuilt search index files, generated at build time (see lib/search-index.ts). */
export const dynamic = "force-static";
export const dynamicParams = false;

export function generateStaticParams() {
  return searchParts().map((part) => ({ part }));
}

export async function GET(_req: Request, { params }: { params: Promise<{ part: string }> }) {
  const { part } = await params;
  const data = part === "site" ? await buildSiteIndex() : part.startsWith("verses-") ? await buildVerseIndex(part.slice("verses-".length)) : undefined;
  if (!data) return new Response("Not found", { status: 404 });
  return Response.json(data, { headers: { "Cache-Control": "public, max-age=3600, stale-while-revalidate=86400" } });
}
