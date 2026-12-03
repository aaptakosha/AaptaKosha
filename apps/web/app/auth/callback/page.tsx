"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { getSupabase } from "@/lib/supabase";

/**
 * OAuth / email-confirmation landing page. supabase-js (PKCE, detectSessionInUrl)
 * exchanges the ?code= for a session in the browser; we then go to the dashboard.
 */
export default function AuthCallback() {
  const router = useRouter();
  const [error, setError] = useState<string | null>(null);
  useEffect(() => {
    const supabase = getSupabase();
    if (!supabase) {
      router.replace("/");
      return;
    }
    const params = new URLSearchParams(window.location.search);
    const err = params.get("error_description");
    if (err) {
      setError(err);
      return;
    }
    let done = false;
    const finish = () => {
      done = true;
      router.replace("/progress");
    };
    const { data } = supabase.auth.onAuthStateChange((_e, session) => {
      if (session) finish();
    });
    supabase.auth
      .getSession()
      .then(({ data: s, error: e }) => {
        if (e) setError(e.message);
        else if (s.session) finish();
      })
      .catch((e: unknown) => setError(e instanceof Error ? e.message : "Sign-in failed."));
    // Don't spin forever if the link was already used, expired or the exchange failed.
    const timer = window.setTimeout(() => {
      if (!done) setError("Sign-in could not be completed. The link may have expired or already been used.");
    }, 10000);
    return () => {
      window.clearTimeout(timer);
      data.subscription.unsubscribe();
    };
  }, [router]);
  return (
    <div className="card center">
      {error ? (
        <>
          <p className="feedback bad" role="alert">{error}</p>
          <p><Link href="/sign-in">Back to sign in</Link></p>
        </>
      ) : (
        <p aria-live="polite">Signing you in…</p>
      )}
    </div>
  );
}
