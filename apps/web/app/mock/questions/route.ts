import { questionPool } from "@aaptakosha/core";
import { content } from "@/lib/content";
import { hintsFor } from "@/lib/quiz-data";

/**
 * The mock test's question pool and verse hints as one static JSON file (built once). The /mock page
 * used to carry the whole pool in its HTML (~1 MB); it now ships only the shell and the page fetches
 * this when it opens (components/mock-loader.tsx).
 */
export const dynamic = "force-static";

export async function GET() {
  const pool = questionPool(await content.assessments());
  return Response.json(
    { questions: pool, hints: await hintsFor(pool) },
    { headers: { "Cache-Control": "public, max-age=3600, stale-while-revalidate=86400", "X-Robots-Tag": "noindex" } },
  );
}
