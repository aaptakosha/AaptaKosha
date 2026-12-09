import { readerLayerPayload } from "@aaptakosha/core";
import { content } from "@/lib/content";

/**
 * On-demand reader layers for one samhita chapter (पदच्छेद · अन्वय · शब्दार्थ and every टीका), prebuilt
 * as static JSON at build time. The chapter page ships only the default layers and fetches this when
 * the reader opens a study panel or turns the टीका layer on (components/layer-loader.tsx).
 */
export const dynamic = "force-static";
export const dynamicParams = false;

export function generateStaticParams() {
  return content.list("samhita_chapter").map((e) => ({ id: e.content_id }));
}

export async function GET(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  if (!content.has(id)) return new Response("Not found", { status: 404 });
  const ch = await content.get(id, "samhita_chapter");
  return Response.json(readerLayerPayload(ch), { headers: { "Cache-Control": "public, max-age=3600, stale-while-revalidate=86400" } });
}
