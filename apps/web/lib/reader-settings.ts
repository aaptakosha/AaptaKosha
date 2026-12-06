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

