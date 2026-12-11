"use client";
/**
 * Feedback form (a modal dialog) reachable from every page, plus a small
 * success toast. Works signed out (anon insert) and signed in (user_id kept).
 * Rows go to public.feedback; only admins can read them (see /admin).
 */
import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { filledTooFast, type MessageKey } from "@aaptakosha/core";
import { getSupabase } from "@/lib/supabase";
import { useLocale, useUserData } from "./providers";

export type FeedbackKind = "general" | "content_error" | "bug";
export type FeedbackOptions = { kind?: FeedbackKind; contentRef?: string };

const KINDS: { kind: FeedbackKind; key: MessageKey }[] = [
  { kind: "general", key: "feedback_kind_general" },
  { kind: "content_error", key: "feedback_kind_content_error" },
  { kind: "bug", key: "feedback_kind_bug" },
];
const MAX_MESSAGE = 2000;

type FeedbackCtx = { openFeedback: (opts?: FeedbackOptions) => void; toast: (text: string) => void };
const FeedbackContext = createContext<FeedbackCtx | null>(null);

export function useFeedback(): FeedbackCtx {
  const v = useContext(FeedbackContext);
  if (!v) throw new Error("useFeedback outside FeedbackProvider");
  return v;
}

export function FeedbackProvider({ children }: { children: ReactNode }) {
  const [open, setOpen] = useState<FeedbackOptions | null>(null);
  const [toastText, setToastText] = useState<string | null>(null);
  const toastTimer = useRef<ReturnType<typeof setTimeout> | null>(null);

  const toast = useCallback((text: string) => {
    setToastText(text);
    if (toastTimer.current) clearTimeout(toastTimer.current);
    toastTimer.current = setTimeout(() => setToastText(null), 4500);
  }, []);
  const openFeedback = useCallback((opts: FeedbackOptions = {}) => setOpen(opts), []);
  const value = useMemo(() => ({ openFeedback, toast }), [openFeedback, toast]);

  return (
    <FeedbackContext.Provider value={value}>
      {children}
      {open && <FeedbackDialog key={`${open.kind ?? ""}|${open.contentRef ?? ""}`} options={open} onClose={() => setOpen(null)} onSent={toast} />}
      <div className="toast-region" role="status" aria-live="polite">
        {toastText && <div className="toast">✓ {toastText}</div>}
      </div>
    </FeedbackContext.Provider>
  );
}

function FeedbackDialog({ options, onClose, onSent }: { options: FeedbackOptions; onClose: () => void; onSent: (text: string) => void }) {
  const { t } = useLocale();
  const { session, configured } = useUserData();
  const ref = useRef<HTMLDialogElement>(null);
  const [kind, setKind] = useState<FeedbackKind>(options.kind ?? "general");
  const [rating, setRating] = useState<number | null>(null);
  const [message, setMessage] = useState("");
  const [email, setEmail] = useState(session?.user.email ?? "");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  // Honeypot: hidden from people (and screen readers); bots that fill every field get a fake success.
  const [trap, setTrap] = useState("");
  // Minimum fill time: a form sent within a few seconds of opening is a bot (same fake success).
  const [openedAt] = useState(() => Date.now());

  useEffect(() => {
    const d = ref.current;
    if (d && !d.open) d.showModal();
  }, []);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    const body = message.trim();
    if (!body) return;
    if (trap || filledTooFast(openedAt)) {
      onSent(t("feedback_thanks"));
      onClose();
      return;
    }
    const supabase = getSupabase();
    if (!supabase) {
      setError(t("not_configured"));
      return;
    }
    setBusy(true);
    setError(null);
    // No .select(): senders have insert-only access, so the row is not returned.
    const { error: err } = await supabase.from("feedback").insert({
      user_id: session?.user.id ?? null,
      kind,
      rating,
      message: body.slice(0, MAX_MESSAGE),
      email: email.trim().slice(0, 254) || null,
      page: (window.location.pathname + window.location.search + window.location.hash).slice(0, 500),
      content_ref: options.contentRef?.slice(0, 200) ?? null,
    });
    setBusy(false);
    if (err) {
      console.warn("feedback failed", err);
      setError(err.message.includes("rate limit") ? t("rate_limited") : t("error_generic"));
      return;
    }
    onSent(t("feedback_thanks"));
    onClose();
  };

  return (
    <dialog ref={ref} className="modal" aria-labelledby="feedback-title" onClose={onClose} onCancel={onClose}>
      <form onSubmit={(e) => void submit(e)} className="stack auth-card">
        <div className="modal-head">
          <h2 id="feedback-title">{options.kind === "content_error" ? t("report_mistake") : t("feedback_title")}</h2>
          <button type="button" className="icon-btn" onClick={onClose} aria-label={t("close")}>✕</button>
        </div>
        <p className="muted small">{t("feedback_intro")}</p>
        {!configured && <p className="notice small">{t("not_configured")}</p>}
        {options.contentRef && (
          <p className="small">
            <b>{t("feedback_about")}:</b> <code>{options.contentRef}</code>
          </p>
        )}
        <label>
          {t("feedback_kind")}
          <select value={kind} onChange={(e) => setKind(e.target.value as FeedbackKind)}>
            {KINDS.map((k) => (
              <option key={k.kind} value={k.kind}>{t(k.key)}</option>
            ))}
          </select>
        </label>
        <fieldset className="rating">
          <legend>{t("feedback_rating")}</legend>
          {[1, 2, 3, 4, 5].map((n) => (
            <button
              key={n}
              type="button"
              className={rating !== null && n <= rating ? "star on" : "star"}
              aria-pressed={rating === n}
              aria-label={`${n} / 5`}
              onClick={() => setRating(rating === n ? null : n)}
            >
              {rating !== null && n <= rating ? "★" : "☆"}
            </button>
          ))}
        </fieldset>
        <label>
          {t("feedback_message")}
          <textarea required rows={5} maxLength={MAX_MESSAGE} value={message} onChange={(e) => setMessage(e.target.value)} />
          <span className="muted small">{message.length}/{MAX_MESSAGE}</span>
        </label>
        <label>
          {t("feedback_email_optional")}
          <input type="email" maxLength={254} autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} />
        </label>
        <input
          type="text"
          name="website"
          className="hp-field"
          tabIndex={-1}
          autoComplete="off"
          aria-hidden="true"
          value={trap}
          onChange={(e) => setTrap(e.target.value)}
        />
        {error && <p className="feedback bad" role="alert">{error}</p>}
        <div className="verse-actions-row">
          <button type="submit" className="btn" disabled={busy || !message.trim() || !configured}>
            {busy ? t("feedback_sending") : t("feedback_send")}
          </button>
          <button type="button" className="link-btn" onClick={onClose}>{t("cancel")}</button>
        </div>
      </form>
    </dialog>
  );
}

/** "Feedback" button for the footer. */
export function FeedbackButton() {
  const { t } = useLocale();
  const { openFeedback } = useFeedback();
  return (
    <button type="button" className="chip" onClick={() => openFeedback()}>
      💬 {t("feedback")}
    </button>
  );
}

/** Small "Report a mistake" link for content (shlokas, chapters, dravya). */
export function ReportMistake({ contentRef }: { contentRef: string }) {
  const { t } = useLocale();
  const { openFeedback } = useFeedback();
  return (
    <button type="button" className="link-btn small report-link" onClick={() => openFeedback({ kind: "content_error", contentRef })}>
      ⚑ {t("report_mistake")}
    </button>
  );
}
