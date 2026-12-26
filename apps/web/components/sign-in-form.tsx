"use client";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { getSupabase } from "@/lib/supabase";
import { useLocale, useUserData } from "./providers";

export function SignInForm({ initialMode = "in" }: { initialMode?: "in" | "up" }) {
  const { t } = useLocale();
  const { session, configured } = useUserData();
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [mode, setMode] = useState<"in" | "up" | "reset">(initialMode);
  const [msg, setMsg] = useState<string | null>(null);
  const [info, setInfo] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const emailRef = useRef<HTMLInputElement>(null);
  const supabase = getSupabase();
  // Google provider is enabled in Supabase (Dec 2026); set NEXT_PUBLIC_GOOGLE_AUTH_DISABLED="true" to hide the button.
  const googleEnabled = process.env.NEXT_PUBLIC_GOOGLE_AUTH_DISABLED !== "true";

  useEffect(() => {
    if (session) router.replace("/progress");
  }, [session, router]);

  if (!configured || !supabase) return <p className="card">{t("not_configured")}</p>;
  if (session) return null;

  const switchMode = (m: "in" | "up" | "reset") => {
    setMode(m);
    setMsg(null);
    setInfo(null);
  };

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setMsg(null);
    setInfo(null);
    if (mode === "reset") {
      const { error } = await supabase.auth.resetPasswordForEmail(email, { redirectTo: `${location.origin}/auth/reset` });
      setBusy(false);
      if (error) setMsg(error.message);
      else setInfo(t("reset_sent"));
      return;
    }
    const res =
      mode === "in"
        ? await supabase.auth.signInWithPassword({ email, password })
        : await supabase.auth.signUp({ email, password, options: { emailRedirectTo: `${location.origin}/auth/callback` } });
    setBusy(false);
    if (res.error) setMsg(res.error.message);
    else if (mode === "up" && !res.data.session) setInfo(t("check_email"));
    else router.replace("/progress");
  };

  /** Passwordless: a one-time sign-in link, landing on /auth/callback (PKCE code exchange). */
  const magicLink = async () => {
    if (!emailRef.current?.reportValidity()) return;
    setBusy(true);
    setMsg(null);
    setInfo(null);
    const { error } = await supabase.auth.signInWithOtp({ email, options: { emailRedirectTo: `${location.origin}/auth/callback` } });
    setBusy(false);
    if (error) setMsg(error.message);
    else setInfo(t("magic_link_sent"));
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
        {mode === "reset" && <h2 className="section-title">{t("forgot_password")}</h2>}
        <label>
          {t("email")}
          <input ref={emailRef} type="email" required autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} />
        </label>
        {mode !== "reset" && (
          <label>
            {t("password")}
            <input type="password" required minLength={8} autoComplete={mode === "in" ? "current-password" : "new-password"} value={password} onChange={(e) => setPassword(e.target.value)} />
          </label>
        )}
        <button type="submit" className="btn" disabled={busy}>{mode === "in" ? t("sign_in") : mode === "up" ? t("sign_up") : t("reset_send")}</button>
      </form>
      {mode === "in" && (
        <>
          <button type="button" className="link-btn" onClick={() => switchMode("reset")}>{t("forgot_password")}</button>
          <div className="divider"><span>or</span></div>
          <button type="button" className="btn btn-ghost auth-wide" disabled={busy} onClick={() => void magicLink()}>✉ {t("magic_link")}</button>
        </>
      )}
      <p>
        {mode === "reset" ? (
          <button type="button" className="link-btn" onClick={() => switchMode("in")}>{t("back_to_sign_in")}</button>
        ) : (
          <button type="button" className="link-btn" onClick={() => switchMode(mode === "in" ? "up" : "in")}>{mode === "in" ? t("sign_up") : t("sign_in")}</button>
        )}
      </p>
      {msg && <p className="feedback bad" role="alert">{msg}</p>}
      {info && <p className="feedback ok" role="status">{info}</p>}
      <p className="muted small">{t("sync_hint")}</p>
    </div>
  );
}
