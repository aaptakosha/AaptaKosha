import { readFileSync } from "node:fs";
import { join } from "node:path";
import type { NextConfig } from "next";

type Redirect = { source: string; destination: string; permanent: boolean };

/**
 * Dotted content ids (`ashtanga.hridaya.sutra.06`) are the canonical URLs. People type and share them
 * with hyphens (`ashtanga-hridaya-sutra-06`) or without the zero padding (`…sutra.6`), which used to 404.
 * Every samhita chapter and assessment in the registry gets permanent redirects from those forms, so the
 * rule is generic across texts and costs nothing at runtime (no middleware).
 */
function contentAliasRedirects(): Redirect[] {
  const routes: Record<string, string> = { samhita_chapter: "/samhita", assessment: "/practice" };
  let entries: { content_id: string; kind: string }[];
  try {
    entries = JSON.parse(readFileSync(join(process.cwd(), "../../packages/content/data/registry.json"), "utf8")).entries;
  } catch {
    return [];
  }
  const out = new Map<string, Redirect>();
  for (const { content_id: id, kind } of entries) {
    const base = routes[kind];
    if (!base || !id.includes(".") || !/^[a-z0-9.]+$/.test(id)) continue;
    const unpadded = id.replace(/\.0+(\d)/g, ".$1");
    for (const alias of new Set([id.replaceAll(".", "-"), unpadded, unpadded.replaceAll(".", "-")])) {
      if (alias !== id) out.set(alias, { source: `${base}/${alias}`, destination: `${base}/${id}`, permanent: true });
    }
  }
  return [...out.values()];
}

/**
 * Renamed content ids (`note.intro.ayurveda-prakasha` → `note.intro.ayurvedaprakasha`) are the other half of
 * the same job: a rename removes the old id from the registry, so no alias rule can find it and the published
 * URL would 404. `packages/content/redirects.json` records each rename once, and every route shape that
 * served the old id redirects permanently to the same page under the new id: /study/<content_id> (and its
 * /exam page) for a study note, /samhita/<text_id> for a text.
 *
 * An id can be renamed more than once (a spelling correction on top of a rename), so each old id is followed
 * to the id that is live now and one redirect is emitted straight to it: a reader never takes two hops. An id
 * whose chain leads back to itself is live again under its original name, and gets no redirect at all.
 */
const ROUTE_BY_KIND: Record<string, { base: string; shapes: string[] }> = {
  study_note: { base: "/study", shapes: ["", "/exam"] },
  samhita_text: { base: "/samhita", shapes: [""] },
};

function renamedIdRedirects(): Redirect[] {
  let renames: { kind: string; from: string; to: string }[];
  try {
    renames = JSON.parse(readFileSync(join(process.cwd(), "../../packages/content/redirects.json"), "utf8")).renamed_ids;
  } catch {
    return [];
  }
  const nextId = new Map<string, string>();
  for (const { kind, from, to } of renames) nextId.set(`${kind}/${from}`, to);
  /** The id that is live now for `from`, or undefined when that id needs no redirect (it is live itself). */
  const finalId = (kind: string, from: string): string | undefined => {
    let id = from;
    for (let hops = 0; hops <= renames.length; hops++) {
      const to = nextId.get(`${kind}/${id}`);
      if (to === undefined) return id === from ? undefined : id;
      id = to;
    }
    return undefined; // a cycle in the record: emit nothing rather than a redirect loop
  };

  const out: Redirect[] = [];
  for (const { kind, from } of renames) {
    const route = ROUTE_BY_KIND[kind];
    if (!route) continue;
    const to = finalId(kind, from);
    if (!to) continue;
    for (const shape of route.shapes) {
      out.push({ source: `${route.base}/${from}${shape}`, destination: `${route.base}/${to}${shape}`, permanent: true });
    }
  }
  return out;
}

/**
 * Content-Security-Policy. Pages are statically generated, so per-request nonces are not
 * available: inline scripts (Next's flight data, the locale/reader boot scripts, JSON-LD)
 * need 'unsafe-inline'. Everything else is pinned: our own origin, Supabase (auth + data,
 * https and realtime wss) and Vercel Analytics (served from /_vercel on our own origin).
 */
const csp = [
  "default-src 'self'",
  "script-src 'self' 'unsafe-inline' https://va.vercel-scripts.com",
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data: blob: https:",
  "font-src 'self' data:",
  "connect-src 'self' https://*.supabase.co wss://*.supabase.co https://vitals.vercel-insights.com https://va.vercel-scripts.com",
  "manifest-src 'self'",
  "worker-src 'self' blob:",
  "frame-src 'none'",
  "frame-ancestors 'none'",
  "object-src 'none'",
  "base-uri 'self'",
  "form-action 'self'",
  "upgrade-insecure-requests",
].join("; ");

const securityHeaders = [
  { key: "Content-Security-Policy", value: csp },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
];

const config: NextConfig = {
  // The shared packages ship TypeScript source; let Next compile them.
  transpilePackages: ["@aaptakosha/core", "@aaptakosha/content"],
  reactStrictMode: true,
  poweredByHeader: false,
  async redirects() {
    return [
      // One site, one address (audit 11 Dec 2026): the old Vercel hostname is a duplicate of aaptakosha.in.
      // Only this exact production host is redirected (308); preview deployments (other *.vercel.app
      // hosts) keep working. www is normally redirected by the Vercel domain setting before it reaches
      // the app; this rule makes it permanent (308) too if that setting is ever switched to "no redirect".
      ...["aaptakosha.vercel.app", "www.aaptakosha.in"].map((host) => ({
        source: "/:path*",
        has: [{ type: "host" as const, value: host }],
        destination: "https://aaptakosha.in/:path*",
        permanent: true,
      })),
      ...contentAliasRedirects(),
      ...renamedIdRedirects(),
      // Dravya "gudmar" was a duplicate of "meshshrungi" (Gymnema sylvestre), merged 11 Dec 2026.
      { source: "/dravya/gudmar", destination: "/dravya/meshshrungi", permanent: true },
      // Long samhita chapters are split into parts; part 1 is the chapter URL itself.
      { source: "/samhita/:id/1", destination: "/samhita/:id", permanent: true },
      // NCISM BAMS has three professional years; the third is the final one. Old links to a 4th / "final" year.
      { source: "/curriculum/4", destination: "/curriculum#year-3", permanent: true },
      { source: "/curriculum/final", destination: "/curriculum#year-3", permanent: true },
      // Kriya Sharir extension units II.17-II.24 were chapter-numbered duplicates; their notes now live
      // under the NCISM-aligned Paper II units (Topic 3/10/2/4/5/8, Mala, Nidra). Old deep links redirect there.
      { source: "/curriculum/1/AyUG-KS/y1-ks2-17", destination: "/curriculum/1/AyUG-KS/y1-ks2-3", permanent: true },
      { source: "/curriculum/1/AyUG-KS/y1-ks2-18", destination: "/curriculum/1/AyUG-KS/y1-ks2-10", permanent: true },
      { source: "/curriculum/1/AyUG-KS/y1-ks2-19", destination: "/curriculum/1/AyUG-KS/y1-ks2-2", permanent: true },
      { source: "/curriculum/1/AyUG-KS/y1-ks2-20", destination: "/curriculum/1/AyUG-KS/y1-ks2-4", permanent: true },
      { source: "/curriculum/1/AyUG-KS/y1-ks2-21", destination: "/curriculum/1/AyUG-KS/y1-ks2-5", permanent: true },
      { source: "/curriculum/1/AyUG-KS/y1-ks2-22", destination: "/curriculum/1/AyUG-KS/y1-ks2-8", permanent: true },
      { source: "/curriculum/1/AyUG-KS/y1-ks2-23", destination: "/curriculum/1/AyUG-KS/y1-ks2-12", permanent: true },
      { source: "/curriculum/1/AyUG-KS/y1-ks2-24", destination: "/curriculum/1/AyUG-KS/y1-ks2-16", permanent: true },
    ];
  },
  async headers() {
    return [{ source: "/:path*", headers: securityHeaders }];
  },
};

export default config;
