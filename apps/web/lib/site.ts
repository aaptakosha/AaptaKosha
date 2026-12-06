/** Site-wide constants: canonical URL and the official social profiles. */
export const SITE_URL = "https://aaptakosha.vercel.app";
export const SITE_NAME = "AaptaKosha";
export const SITE_DESCRIPTION =
  "Samhita reader (shloka, Hindi anuvad, vyakhya), NCISM BAMS curriculum, MCQ practice, flashcards with spaced repetition, and dravya cards.";

export type SocialPlatform = "facebook" | "instagram" | "youtube" | "telegram";

export const socialLinks: readonly { platform: SocialPlatform; name: string; href: string }[] = [
  { platform: "facebook", name: "Facebook", href: "https://www.facebook.com/aaptakosha" },
  { platform: "instagram", name: "Instagram", href: "https://www.instagram.com/aaptakosha" },
  { platform: "youtube", name: "YouTube", href: "https://www.youtube.com/@AaptaKosha" },
  { platform: "telegram", name: "Telegram", href: "https://t.me/aaptakosha" },
];
