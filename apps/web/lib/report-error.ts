"use client";
/**
 * Self-hosted crash reporting: errors go to the Supabase table public.app_errors
 * (admins read them in /admin). No third-party service, no personal data beyond
 * the signed-in user id. Repeated identical errors are sent once per page load.
 */
import { stripQueryStrings } from "@aaptakosha/core";
import { getSupabase } from "@/lib/supabase";

const sent = new Set<string>();
const MAX_PER_LOAD = 10;

export function reportError(error: unknown, opts: { fatal?: boolean } = {}): void {
  try {
    const supabase = getSupabase();
    if (!supabase || typeof window === "undefined") return;
    const err = error instanceof Error ? error : new Error(typeof error === "string" ? error : JSON.stringify(error));
    const message = stripQueryStrings(`${err.name}: ${err.message}`).slice(0, 1000) || "Unknown error";
    const key = message + (err.stack?.slice(0, 200) ?? "");
    if (sent.has(key) || sent.size >= MAX_PER_LOAD) return;
    sent.add(key);
    void supabase.auth.getSession().then(({ data }) =>
      supabase.from("app_errors").insert({
        user_id: data.session?.user.id ?? null,
        platform: "web",
        app_version: process.env.NEXT_PUBLIC_VERCEL_GIT_COMMIT_SHA?.slice(0, 7) ?? null,
        message,
        stack: err.stack ? stripQueryStrings(err.stack).slice(0, 4000) : null,
        // Path only: query strings can carry search terms or one-time codes (audit, Dec 2026).
        page: window.location.pathname.slice(0, 500),
        fatal: opts.fatal ?? false,
      }),
    );
  } catch {
    // Reporting must never throw.
  }
}
