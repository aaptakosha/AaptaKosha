/**
 * Public web origin of AaptaKosha. The app opens pages there (privacy policy, account deletion etc.)
 * and loads static assets from the web app's public/ folder (note infographics /notes/img/*.png).
 * Override per build with EXPO_PUBLIC_SITE_URL; the fallback matches apps/web/lib/site.ts.
 */
export const SITE_URL = (process.env.EXPO_PUBLIC_SITE_URL || "https://aaptakosha.in").replace(/\/+$/, "");
/** Host shown to people ("aaptakosha.in"). */
export const SITE_HOST = SITE_URL.replace(/^https?:\/\//, "");

/** Official social profiles. Same handles and order as apps/web/lib/site.ts; keep the two in step. */
export type SocialPlatform = "facebook" | "instagram" | "youtube" | "telegram";

export const SOCIAL_LINKS: readonly { platform: SocialPlatform; name: string; href: string }[] = [
  { platform: "facebook", name: "Facebook", href: "https://www.facebook.com/aaptakosha" },
  { platform: "instagram", name: "Instagram", href: "https://www.instagram.com/aaptakosha" },
  { platform: "youtube", name: "YouTube", href: "https://www.youtube.com/@AaptaKosha" },
  { platform: "telegram", name: "Telegram", href: "https://t.me/aaptakosha" },
];
