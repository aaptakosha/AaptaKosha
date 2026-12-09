/** Reader settings shared by the server-rendered reader and its client controls. */
export const READER_KEY = "aaptakosha:reader";
export const LAYERS = ["shloka", "anuvad", "vyakhya", "tika"] as const;
export type Layer = (typeof LAYERS)[number];
export const TINTS = ["patra", "neem", "night"] as const;
export type Tint = (typeof TINTS)[number];
export type Settings = { layer: Layer; shloka: number; hindi: number; lh: number; tint: Tint };
export const DEFAULTS: Settings = { layer: "vyakhya", shloka: 22, hindi: 18, lh: 1.9, tint: "patra" };

/** Inline script run before paint, so saved settings apply without a flash. Mirrors read()/apply(). */
export const READER_BOOT = `(function(){try{var s=JSON.parse(localStorage.getItem(${JSON.stringify(READER_KEY)})||"{}"),r=document.getElementById("reader");if(!r)return;if(["shloka","anuvad","vyakhya","tika"].indexOf(s.layer)>-1)r.dataset.layer=s.layer;if(["patra","neem","night"].indexOf(s.tint)>-1)r.dataset.tint=s.tint;function n(v,a,b){return typeof v==="number"&&v>=a&&v<=b}if(n(s.shloka,16,30))r.style.setProperty("--shloka-size",s.shloka+"px");if(n(s.hindi,15,24))r.style.setProperty("--hindi-size",s.hindi+"px");if(n(s.lh,1.5,2.4))r.style.setProperty("--reader-lh",String(s.lh))}catch(e){}})();`;


/**
 * Long chapters are split into parts (/samhita/<id>, /samhita/<id>/2 …). A link to a verse that sits
 * on another part (#<verse_id> on the wrong URL: old bookmarks, search results, shared links) is
 * forwarded to the right part with the same anchor. #reader carries data-pages: each part's verse id
 * suffixes, space-separated, parts separated by "|" (no quotes, so it stays small in both the HTML and
 * the RSC payload), plus data-prefix (the chapter's "<id>." prefix), data-base and data-page.
 * Runs as an inline script on load (stringified, so keep it self-contained: no imports or outer names)
 * and from the reader's client code after client-side navigation and on hashchange.
 */
export function versePageRedirect(): void {
  try {
    const r = document.getElementById("reader");
    if (!r || !r.dataset.pages || !location.hash) return;
    const h = decodeURIComponent(location.hash.slice(1));
    const pre = r.dataset.prefix || "";
    const s = h.indexOf(pre) === 0 ? h.slice(pre.length) : h;
    const parts = r.dataset.pages.split("|");
    for (let i = 0; i < parts.length; i++) {
      if (parts[i]!.split(" ").indexOf(s) > -1) {
        const p = String(i + 1);
        if (p !== r.dataset.page) location.replace(r.dataset.base + (p === "1" ? "" : "/" + p) + location.hash);
        return;
      }
    }
  } catch {
    /* a malformed hash just stays on this part */
  }
}
export const VERSE_PAGE_BOOT = `(${versePageRedirect.toString()})();`;
