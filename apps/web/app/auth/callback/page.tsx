"use client";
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
    const { data } = supabase.auth.onAuthStateChange((_e, session) => {
      if (session) router.replace("/progress");
    });
    supabase.auth.getSession().then(({ data: s }) => {
      if (s.session) router.replace("/progress");
    });
    return () => data.subscription.unsubscribe();
  }, [router]);
  return <div className="card center">{error ? <p className="feedback bad">{error}</p> : <p>…</p>}</div>;
}
