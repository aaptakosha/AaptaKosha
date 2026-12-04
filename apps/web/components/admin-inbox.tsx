"use client";
/**
 * Feedback inbox for admins. Access is enforced by the database: RLS lets only
 * users whose email is in public.admins read or update feedback (is_admin()).
 * This page only decides whether to show the inbox or "Not available".
 */
import { useCallback, useEffect, useState } from "react";
import type { MessageKey } from "@aaptakosha/core";
import { getSupabase } from "@/lib/supabase";
import { useLocale, useUserData } from "./providers";

type Kind = "general" | "content_error" | "bug";
type Status = "new" | "seen" | "done";
type Row = {
  id: string;
  created_at: string;
  user_id: string | null;
  kind: Kind;
  rating: number | null;
  message: string;
  email: string | null;
  page: string | null;
  content_ref: string | null;
  status: Status;
};

const KIND_KEYS: Record<Kind, MessageKey> = {
  general: "feedback_kind_general",
  content_error: "feedback_kind_content_error",
  bug: "feedback_kind_bug",
};
const STATUS_KEYS: Record<Status, MessageKey> = { new: "status_new", seen: "status_seen", done: "status_done" };
const PAGE_SIZE = 200;

/** Feedback rows are user input: only link same-site paths (never javascript: or other schemes). */
function isSafePath(p: string): boolean {
  return p.startsWith("/") && !p.startsWith("//") && !p.includes("\\");
}

export function AdminInbox() {
  const { t, locale } = useLocale();
  const { session, authReady } = useUserData();
  const supabase = getSupabase();
  const [admin, setAdmin] = useState<boolean | null>(null);
  const [rows, setRows] = useState<Row[]>([]);
  const [counts, setCounts] = useState<{ total: number; fresh: number } | null>(null);
  const [kind, setKind] = useState<Kind | "all">("all");
  const [status, setStatus] = useState<Status | "all">("all");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!authReady) return;
    if (!supabase || !session) {
      setAdmin(false);
      return;
    }
    let alive = true;
    void supabase.rpc("is_admin").then(({ data, error: e }) => {
      if (alive) setAdmin(!e && data === true);
    });
    return () => {
      alive = false;
    };
  }, [authReady, supabase, session]);

  const load = useCallback(async () => {
    if (!supabase || !admin) return;
    setError(null);
    let q = supabase.from("feedback").select("*").order("created_at", { ascending: false }).limit(PAGE_SIZE);
    if (kind !== "all") q = q.eq("kind", kind);
    if (status !== "all") q = q.eq("status", status);
    const [list, total, fresh] = await Promise.all([
      q,
      supabase.from("feedback").select("id", { count: "exact", head: true }),
      supabase.from("feedback").select("id", { count: "exact", head: true }).eq("status", "new"),
    ]);
    if (list.error) {
      setError(list.error.message);
      return;
    }
    setRows((list.data ?? []) as Row[]);
    setCounts({ total: total.count ?? 0, fresh: fresh.count ?? 0 });
  }, [supabase, admin, kind, status]);

  useEffect(() => {
    void load();
  }, [load]);

  const mark = async (id: string, next: Status) => {
    if (!supabase) return;
    const { error: e } = await supabase.from("feedback").update({ status: next }).eq("id", id);
    if (e) setError(e.message);
    else void load();
  };

  if (admin === null) return <p className="muted center" aria-live="polite">…</p>;
  if (!admin) {
    return (
      <div className="card center narrow">
        <p>{t("not_available")}</p>
      </div>
    );
  }

  const fmt = new Intl.DateTimeFormat(locale === "hi" ? "hi-IN" : "en-IN", { dateStyle: "medium", timeStyle: "short" });

  return (
    <div className="stack">
      <h1>{t("admin_title")}</h1>
      <div className="stat-grid">
        <div className="card stat"><p className="stat-value">{counts?.total ?? "–"}</p><p className="muted">{t("admin_total")}</p></div>
        <div className="card stat"><p className="stat-value">{counts?.fresh ?? "–"}</p><p className="muted">{t("admin_new")}</p></div>
      </div>
      <div className="deck-picker">
        <label>
          {t("feedback_kind")}{" "}
          <select value={kind} onChange={(e) => setKind(e.target.value as Kind | "all")}>
            <option value="all">{t("admin_all")}</option>
            {(Object.keys(KIND_KEYS) as Kind[]).map((k) => <option key={k} value={k}>{t(KIND_KEYS[k])}</option>)}
          </select>
        </label>
        <label>
          {t("admin_status")}{" "}
          <select value={status} onChange={(e) => setStatus(e.target.value as Status | "all")}>
            <option value="all">{t("admin_all")}</option>
            {(Object.keys(STATUS_KEYS) as Status[]).map((s) => <option key={s} value={s}>{t(STATUS_KEYS[s])}</option>)}
          </select>
        </label>
      </div>
      {error && <p className="feedback bad" role="alert">{error}</p>}
      {rows.length === 0 && !error && <p className="muted">{t("admin_empty")}</p>}
      {rows.map((r) => (
        <article key={r.id} className="card feedback-item">
          <header className="verse-head">
            <span className={r.status === "new" ? "pill warn" : "pill"}>{t(STATUS_KEYS[r.status])}</span>
            <span className="pill">{t(KIND_KEYS[r.kind])}</span>
            {r.rating && <span className="verse-label" aria-label={`${r.rating} / 5`}>{"★".repeat(r.rating)}{"☆".repeat(5 - r.rating)}</span>}
            <span className="muted small">{fmt.format(new Date(r.created_at))}</span>
          </header>
          <p className="note-body">{r.message}</p>
          <p className="muted small">
            {r.page && <>📄 {isSafePath(r.page) ? <a href={r.page}>{r.page}</a> : r.page} </>}
            {r.content_ref && <>· <code>{r.content_ref}</code> </>}
            {r.email && <>· ✉ <a href={`mailto:${r.email}`}>{r.email}</a> </>}
            {r.user_id && <>· 👤 {r.user_id.slice(0, 8)}</>}
          </p>
          <div className="verse-actions-row">
            {r.status !== "seen" && <button type="button" className="btn btn-small btn-ghost" onClick={() => void mark(r.id, "seen")}>{t("mark_seen")}</button>}
            {r.status !== "done" && <button type="button" className="btn btn-small" onClick={() => void mark(r.id, "done")}>{t("mark_done")}</button>}
          </div>
        </article>
      ))}
    </div>
  );
}
