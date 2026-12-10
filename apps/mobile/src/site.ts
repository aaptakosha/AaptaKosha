/**
 * Public web origin of AaptaKosha. The app opens pages there (privacy policy, account deletion etc.)
 * and loads static assets from the web app's public/ folder (note infographics /notes/img/*.png).
 * Override per build with EXPO_PUBLIC_SITE_URL; the fallback matches apps/web/lib/site.ts.
 */
export const SITE_URL = (process.env.EXPO_PUBLIC_SITE_URL || "https://aaptakosha.in").replace(/\/+$/, "");
/** Host shown to people ("aaptakosha.in"). */
export const SITE_HOST = SITE_URL.replace(/^https?:\/\//, "");
