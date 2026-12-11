"use client";
/**
 * Dravya grid: search + one-value-per-facet filters, photo cards linking to each dossier, and a
 * selection tray (Compare up to three, Revise these as flashcards). No per-card action row: bookmark,
 * note and report live once on the dossier page.
 */
import Link from "next/link";
import { useMemo, useState } from "react";
import { COMPARE_MAX, DRAVYA_FACETS, matchesFilter, type DravyaFacet, type DravyaFilter, type MessageKey } from "@aaptakosha/core";
import type { DravyaSummary } from "@/lib/dravya";
import { useLocale } from "./providers";

const FACET_LABEL: Record<DravyaFacet, MessageKey> = {
  rasa: "rasa",
  guna: "guna",
  virya: "virya",
  vipaka: "vipaka",
  dosha: "dravya_dosha",
  gana: "gana",
  part: "dravya_part",
  syllabus: "dravya_syllabus",
};

export function DravyaBrowser({
  items,
  options,
  deckId,
}: {
  items: DravyaSummary[];
  options: Record<DravyaFacet, { value: string; count: number }[]>;
  deckId: string;
}) {
  const { t, locale } = useLocale();
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<DravyaFilter>({});
  const [picked, setPicked] = useState<string[]>([]);

  const q = query.trim().toLowerCase();
  const shown = useMemo(
    () => items.filter((d) => matchesFilter(d.facets, filter) && (!q || d.search.includes(q))),
    [items, filter, q],
  );
  const active = Object.values(filter).filter(Boolean).length + (q ? 1 : 0);
  const toggle = (id: string) => setPicked((p) => (p.includes(id) ? p.filter((x) => x !== id) : [...p, id]));
  const byId = useMemo(() => new Map(items.map((d) => [d.id, d])), [items]);
  const canCompare = picked.length >= 2 && picked.length <= COMPARE_MAX;

  return (
    <div className="dravya-browser">
      <div className="dravya-tools card">
        <label className="dravya-search">
          <span className="sr-only">{t("dravya_search")}</span>
          <input type="search" value={query} onChange={(e) => setQuery(e.target.value)} placeholder={t("dravya_search")} />
        </label>
        <details className="dravya-filters">
          <summary>
            {t("dravya_filters")}
            {active > 0 && <span className="pill">{active}</span>}
          </summary>
          <div className="dravya-filter-row">
            {DRAVYA_FACETS.map((f) =>
              options[f].length ? (
                <label key={f} className="dravya-filter">
                  <span>{t(FACET_LABEL[f])}</span>
                  <select value={filter[f] ?? ""} onChange={(e) => setFilter((cur) => ({ ...cur, [f]: e.target.value || undefined }))}>
                    <option value="">{t("dravya_filter_any")}</option>
                    {options[f].map((o) => (
                      <option key={o.value} value={o.value}>
                        {o.value} ({o.count})
                      </option>
                    ))}
                  </select>
                </label>
              ) : null,
            )}
          </div>
          {active > 0 && (
            <button type="button" className="link-btn small" onClick={() => { setFilter({}); setQuery(""); }}>
              {t("dravya_clear")}
            </button>
          )}
        </details>
        <p className="muted small" aria-live="polite">
          {shown.length} / {items.length} {t("dravya_shown")}
        </p>
      </div>

      {shown.length === 0 ? (
        <p className="card muted">{t("dravya_none")}</p>
      ) : (
        <ul className="dravya-grid" role="list">
          {shown.map((d) => {
            const on = picked.includes(d.id);
            return (
              <li key={d.id} id={d.anchor} className={on ? "dravya-card picked" : "dravya-card"}>
                <Link href={`/dravya/${d.id}`} className="dravya-card-link">
                  <span className="dravya-photo">
                    {d.thumb ? (
                      <img src={d.thumb} alt="" loading="lazy" decoding="async" width={360} height={270} />
                    ) : (
                      <span className="dravya-photo-soon">{t("dravya_no_photo")}</span>
                    )}
                  </span>
                  <span className="dravya-card-body">
                    {locale === "hi" ? (
                      <>
                        <span className="dravya-card-sa" lang="sa">{d.sa}</span>
                        <span className="dravya-card-en">
                          {d.en} · <i>{d.latin}</i>
                        </span>
                      </>
                    ) : (
                      <>
                        <span className="dravya-card-sa" lang="sa-Latn">{d.iast ?? d.en}</span>
                        <span className="dravya-card-en">
                          <span lang="sa">{d.sa}</span> · {d.en} · <i>{d.latin}</i>
                        </span>
                      </>
                    )}
                    <span className="dravya-chips">
                      {d.chips.map((c, i) => (
                        <span key={i} className={c.soon ? "chip chip-soon" : "chip dravya-chip"}>
                          {c.soon ? t("coming_soon") : c.label}
                        </span>
                      ))}
                    </span>
                  </span>
                  {d.order != null && <span className="dravya-no" aria-label={`${t("dravya_ncism_no")} ${d.order}`}>{d.order}</span>}
                </Link>
                <label className="dravya-pick">
                  <input type="checkbox" checked={on} onChange={() => toggle(d.id)} />
                  <span>{t("dravya_select")}</span>
                  <span className="sr-only"> {d.sa}</span>
                </label>
              </li>
            );
          })}
        </ul>
      )}

      {picked.length > 0 && (
        <div className="dravya-tray" role="region" aria-label={t("dravya_selected")}>
          <span className="dravya-tray-names">
            <b>{picked.length}</b> {t("dravya_selected")}: {picked.map((id) => byId.get(id)?.sa).join(", ")}
          </span>
          <span className="dravya-tray-actions">
            {canCompare ? (
              <Link className="btn btn-ghost" href={`/dravya/compare?ids=${picked.join(",")}`}>{t("dravya_compare")}</Link>
            ) : (
              <span className="muted small">{picked.length > COMPARE_MAX ? t("dravya_compare_max") : ""}</span>
            )}
            <Link className="btn" href={`/flashcards?deck=${deckId}&dravya=${picked.join(",")}`}>🃏 {t("dravya_revise")}</Link>
            <button type="button" className="link-btn small" onClick={() => setPicked([])}>{t("dravya_clear")}</button>
          </span>
        </div>
      )}
    </div>
  );
}
