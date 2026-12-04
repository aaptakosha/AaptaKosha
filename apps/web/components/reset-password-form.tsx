"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { getSupabase } from "@/lib/supabase";
import { useFeedback } from "./feedback";
import { useLocale, useUserData } from "./providers";

/**
 * Landing page of the "Forgot password?" email. supabase-js (PKCE,
 * detectSessionInUrl) exchanges the ?code= for a recovery session, the same
 * way /auth/callback does; the user then picks a new password (updateUser).
 */
export function ResetPasswordForm() {
  const { t } = useLocale();
  const { session, authReady, configured } = useUserData();
  const router = useRouter();
  const { toast } = useFeedback();
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [msg, setMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [expired, setExpired] = useState(false);
  const [linkError, setLinkError] = useState<string | null>(null);

  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const hash = new URLSearchParams(window.location.hash.slice(1));
    const err = params.get("error_description") ?? hash.get("error_description");
    if (err) setLinkError(err);
  }, []);

  // Don't wait forever when the link was already used, expired or opened in another browser.
  useEffect(() => {
    if (session || !authReady) return;
    const timer = window.setTimeout(() => setExpired(true), 10000);
    return () => window.clearTimeout(timer);
  }, [session, authReady]);

  if (!configured) return <p className="card">{t("not_configured")}</p>;

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (password !== confirm) {
      setMsg(t("passwords_dont_match"));
      return;
    }
    const supabase = getSupabase();
    if (!supabase) return;
    setBusy(true);
    setMsg(null);
    const { error } = await supabase.auth.updateUser({ password });
    setBusy(false);
    if (error) {
      setMsg(error.message);
      return;
    }
    toast(t("password_updated"));
    router.replace("/progress");
  };

  if (!session) {
    return (
      <div className="card center">
        {linkError || expired ? (
          <>
            <p className="feedback bad" role="alert">{linkError ?? t("reset_link_invalid")}</p>
            <p><Link href="/sign-in">{t("back_to_sign_in")}</Link></p>
          </>
        ) : (
          <p aria-live="polite">{t("reset_checking")}</p>
        )}
      </div>
    );
  }

  return (
    <div className="card auth-card">
      <form onSubmit={(e) => void submit(e)} className="stack">
        <p className="muted small">{session.user.email}</p>
        <label>
          {t("new_password")}
          <input type="password" required minLength={8} autoComplete="new-password" value={password} onChange={(e) => setPassword(e.target.value)} />
        </label>
        <label>
          {t("confirm_password")}
          <input type="password" required minLength={8} autoComplete="new-password" value={confirm} onChange={(e) => setConfirm(e.target.value)} />
        </label>
        <button type="submit" className="btn" disabled={busy}>{t("save")}</button>
      </form>
      {msg && <p className="feedback bad" role="alert">{msg}</p>}
    </div>
  );
}
