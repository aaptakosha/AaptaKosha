"use client";
/**
 * Fills the reader's on-demand layers. The server renders, per verse, an empty
 * <div data-study-slot> inside the closed "पदच्छेद · अन्वय · शब्दार्थ" panel and an empty
 * <div data-tika-slot> for its टीकाएँ (plus <div data-tika-block> for range commentaries).
 * The text for all of them is one static JSON per chapter (/samhita-layers/<id>), fetched the
 * first time the reader opens a study panel or switches to the टीका layer, so the first HTML
 * carries only श्लोक, भावार्थ, हिन्दी अनुवाद and व्याख्या. DOM is built with textContent only.
 * It also forwards a #verse anchor that lives on another part of a split chapter after client-side
 * navigation or a hash change (the inline boot script covers full page loads).
 */
import { useEffect } from "react";
import type { ReaderLayerPayload } from "@aaptakosha/core";
import { versePageRedirect } from "@/lib/reader-settings";

function el<K extends keyof HTMLElementTagNameMap>(tag: K, text?: string, attrs?: Record<string, string>): HTMLElementTagNameMap[K] {
  const n = document.createElement(tag);
  if (text != null) n.textContent = text;
  for (const [k, v] of Object.entries(attrs ?? {})) n.setAttribute(k, v);
  return n;
}

function fillStudy(slot: HTMLElement, e: ReaderLayerPayload["v"][string] | undefined) {
  const frag = document.createDocumentFragment();
  const row = (label: string, text: string) => {
    const p = el("p");
    p.append(el("b", `${label}:`), " ", el("span", text, { lang: "sa" }));
    frag.append(p);
  };
  if (e?.p) row("पदच्छेद", e.p);
  if (e?.a) row("अन्वय", e.a);
  if (e?.s?.length) {
    const dl = el("dl", undefined, { class: "shabdartha" });
    for (const [pada, artha] of e.s) {
      const d = el("div");
      d.append(el("dt", pada, { lang: "sa" }), el("dd", artha, { lang: "hi" }));
      dl.append(d);
    }
    frag.append(dl);
  }
  slot.replaceChildren(frag);
}

function fillTika(slot: HTMLElement, list: [string, string, string][] | undefined) {
  const frag = document.createDocumentFragment();
  for (const [label, author, text] of list ?? []) {
    const box = el("div", undefined, { class: "layer layer-tika tika" });
    const head = el("p", label, { class: "layer-label" });
    if (author) head.append(el("span", ` · ${author}`, { class: "muted" }));
    box.append(head, el("p", text, { lang: "hi" }));
    frag.append(box);
  }
  slot.replaceChildren(frag);
}

function fillBlock(slot: HTMLElement, entries: [string, string][] | undefined) {
  const frag = document.createDocumentFragment();
  for (const [label, text] of entries ?? []) {
    const p = el("p", undefined, { lang: "hi" });
    p.append(el("b", `${label}:`), ` ${text}`);
    frag.append(p);
  }
  slot.replaceChildren(frag);
}

/** Slots in compact verse HTML carry no id: they belong to the enclosing <article>. */
const verseOf = (n: HTMLElement, own: string | undefined) => own || n.closest("article")?.id || "";

export function LayerLoader({ contentId, rootId = "reader" }: { contentId: string; rootId?: string }) {
  useEffect(() => {
    const root = document.getElementById(rootId);
    if (!root) return;
    let alive = true;
    let pending: Promise<ReaderLayerPayload> | null = null;
    const load = () =>
      (pending ??= fetch(`/samhita-layers/${encodeURIComponent(contentId)}`)
        .then((r) => {
          if (!r.ok) throw new Error(`layers ${r.status}`);
          return r.json() as Promise<ReaderLayerPayload>;
        })
        .catch((err: unknown) => {
          pending = null; // allow a retry on the next open / layer switch
          root.querySelectorAll<HTMLElement>("[data-layer-pending]").forEach((n) => n.setAttribute("data-layer-pending", "error"));
          throw err;
        }));

    const run = (nodes: HTMLElement[], fill: (n: HTMLElement, d: ReaderLayerPayload) => void) => {
      const todo = nodes.filter((n) => n.dataset.filled !== "1");
      if (!todo.length) return;
      todo.forEach((n) => n.setAttribute("data-layer-pending", "1"));
      load()
        .then((d) => {
          if (!alive) return;
          for (const n of todo) {
            fill(n, d);
            n.dataset.filled = "1";
            n.removeAttribute("data-layer-pending");
          }
        })
        .catch(() => {});
    };

    const showTika = () => {
      if (root.dataset.layer !== "tika") return;
      run(Array.from(root.querySelectorAll<HTMLElement>("[data-tika-slot]")), (n, d) => fillTika(n, d.v[verseOf(n, n.dataset.tikaSlot)]?.t));
      run(Array.from(root.querySelectorAll<HTMLElement>("[data-tika-block]")), (n, d) => fillBlock(n, d.b[n.dataset.tikaBlock!]));
    };
    const showStudy = (details: HTMLDetailsElement) => {
      const slot = details.querySelector<HTMLElement>("[data-study-slot]");
      if (slot) run([slot], (n, d) => fillStudy(n, d.v[verseOf(n, n.dataset.studySlot)]));
    };

    versePageRedirect();
    window.addEventListener("hashchange", versePageRedirect);
    showTika();
    root.querySelectorAll<HTMLDetailsElement>("details[data-study][open]").forEach(showStudy);
    const mo = new MutationObserver(showTika);
    mo.observe(root, { attributes: true, attributeFilter: ["data-layer"] });
    const onToggle = (e: Event) => {
      const d = e.target;
      if (d instanceof HTMLDetailsElement && d.open && d.dataset.study != null) showStudy(d);
    };
    root.addEventListener("toggle", onToggle, true);
    return () => {
      alive = false;
      window.removeEventListener("hashchange", versePageRedirect);
      mo.disconnect();
      root.removeEventListener("toggle", onToggle, true);
    };
  }, [contentId, rootId]);
  return null;
}
