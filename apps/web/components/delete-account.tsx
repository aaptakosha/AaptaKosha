"use client";
import Link from "next/link";
import { useState } from "react";
import { DELETE_CONFIRM_WORD, isDeleteConfirmed } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

/**
 * "Delete account" with a typed confirmation. Calls public.delete_my_account()
 * as the signed-in user, then signs out and clears this device's data.
 * Signed out, it shows a sign-in link instead (used on /account/delete).
 */
export function DeleteAccount({ showSignIn = false }: { showSignIn?: boolean }) {
  const { t } = useLocale();
  const { session, configured, deleteAccount } = useUserData();
  const [open, setOpen] = useState(false);
  const [typed, setTyped] = useState("");
  const [state, setState] = useState<"idle" | "deleting" | "done" | "error">("idle");

  if (state === "done") {
    return <p className="notice" role="status">{t("delete_account_done")}</p>;
  }
  if (!session) {
    if (!showSignIn || !configured) return null;
    return (
      <p>
        {t("delete_account_signin")} <Link className="btn btn-small" href="/sign-in">{t("sign_in")}</Link>
      </p>
    );
  }
  if (!open) {
    return (
      <button type="button" className="link-btn danger" onClick={() => setOpen(true)}>
        {t("delete_account")}
      </button>
    );
  }

  async function confirm() {
    if (!isDeleteConfirmed(typed)) return;
    setState("deleting");
    try {
      await deleteAccount();
      setState("done");
    } catch (e) {
      console.warn("account deletion failed", e);
      setState("error");
    }
  }

  return (
    <section className="card danger-zone stack" aria-labelledby="delete-account-title">
      <h2 id="delete-account-title" className="section-title">{t("delete_account")}</h2>
      <p>{t("delete_account_intro")}</p>
      <p className="muted small">{session.user.email}</p>
      <label>
        {t("delete_account_type")}
        <br />
        <input
          type="text"
          value={typed}
          onChange={(e) => setTyped(e.target.value)}
          placeholder={DELETE_CONFIRM_WORD}
          autoComplete="off"
          autoCapitalize="characters"
          spellCheck={false}
        />
      </label>
      {state === "error" && <p className="feedback bad" role="alert">{t("delete_account_failed")}</p>}
      <div className="verse-actions-row">
        <button type="button" className="btn btn-danger" disabled={!isDeleteConfirmed(typed) || state === "deleting"} onClick={() => void confirm()}>
          {state === "deleting" ? t("delete_account_deleting") : t("delete_account_confirm")}
        </button>
        <button type="button" className="btn btn-ghost" disabled={state === "deleting"} onClick={() => { setOpen(false); setTyped(""); setState("idle"); }}>
          {t("cancel")}
        </button>
      </div>
    </section>
  );
}
