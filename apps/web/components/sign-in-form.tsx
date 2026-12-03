"use client";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { getSupabase } from "@/lib/supabase";
import { useLocale, useUserData } from "./providers";

export function SignInForm() {
  const { t } = useLocale();
  const { session, configured } = useUserData();
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [mode, setMode] = useState<"in" | "up">("in");
  const [msg, setMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const supabase = getSupabase();
  const googleEnabled = process.env.NEXT_PUBLIC_GOOGLE_AUTH_ENABLED === "true";

  useEffect(() => {
    if (session) router.replace("/progress");
  }, [session, router]);

  if (!configured || !supabase) return <p className="card">{t("not_configured")}</p>;
  if (session) return null;

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setMsg(null);
    const res =
      mode === "in"
        ? await supabase.auth.signInWithPassword({ email, password })
        : await supabase.auth.signUp({ email, password, options: { emailRedirectTo: `${location.origin}/auth/callback` } });
    setBusy(false);
    if (res.error) setMsg(res.error.message);
    else if (mode === "up" && !res.data.session) setMsg(t("check_email"));
    else router.replace("/progress");
  };

  const google = async () => {
    const { error } = await supabase.auth.signInWithOAuth({ provider: "google", options: { redirectTo: `${location.origin}/auth/callback` } });
    if (error) setMsg(error.message);
  };

  return (
    <div className="card auth-card">
      {googleEnabled && (
        <>
          <button type="button" className="btn btn-google" onClick={() => void google()}>
            <span aria-hidden>G</span> {t("continue_with_google")}
          </button>
          <div className="divider"><span>or</span></div>
        </>
      )}
      <form onSubmit={(e) => void submit(e)} className="stack">
        <label>
          {t("email")}
          <input type="email" required autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} />
        </label>
        <label>
          {t("password")}
          <input type="password" required minLength={8} autoComplete={mode === "in" ? "current-password" : "new-password"} value={password} onChange={(e) => setPassword(e.target.value)} />
        </label>
        <button type="submit" className="btn" disabled={busy}>{mode === "in" ? t("sign_in") : t("sign_up")}</button>
      </form>
      <button type="button" className="link-btn" onClick={() => setMode(mode === "in" ? "up" : "in")}>{mode === "in" ? t("sign_up") : t("sign_in")}</button>
      {msg && <p className="feedback bad" role="alert">{msg}</p>}
      <p className="muted small">{t("sync_hint")}</p>
    </div>
  );
}
