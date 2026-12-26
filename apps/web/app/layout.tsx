import type { Metadata, Viewport } from "next";
import { Mukta, Noto_Serif_Devanagari, Tiro_Devanagari_Sanskrit } from "next/font/google";
import { Analytics } from "@vercel/analytics/next";
import { FeedbackProvider } from "@/components/feedback";
import { ErrorReporter } from "@/components/error-reporter";
import { Nav, TabBar } from "@/components/nav";
import { Providers } from "@/components/providers";
import { SiteFooter } from "@/components/site-footer";
import { SITE_DESCRIPTION, SITE_NAME, SITE_URL, socialLinks } from "@/lib/site";
import "./globals.css";

// Self-hosted at build time by next/font (no request to Google from the visitor's browser).
// Fonts (perf, Dec 2026): every face keeps its full Devanagari + Latin @font-face (unicode-range, so a
// file downloads only when a page uses those glyphs). Only the UI face (Mukta, which paints the first
// text on every page) is preloaded; the large serif and shloka faces load when the page uses them.
// Fewer weights: Mukta drops 700 (bold headings use its 600 face: one ~65 KB preload fewer on every
// page) and Noto Serif drops 500, which nothing used.
const mukta = Mukta({ weight: ["400", "600"], subsets: ["devanagari", "latin"], display: "swap", variable: "--font-mukta" });
const notoSerif = Noto_Serif_Devanagari({ weight: ["400", "600"], subsets: ["devanagari", "latin"], display: "swap", variable: "--font-noto-serif", preload: false });
const tiro = Tiro_Devanagari_Sanskrit({ weight: "400", subsets: ["devanagari", "latin"], display: "swap", variable: "--font-tiro", preload: false });

const DEFAULT_TITLE = "AaptaKosha — BAMS study companion";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: { default: DEFAULT_TITLE, template: "%s · AaptaKosha" },
  description: SITE_DESCRIPTION,
  icons: { icon: "/icon.svg", apple: "/apple-touch-icon.png" },
  appleWebApp: { capable: true, title: SITE_NAME, statusBarStyle: "default" },
  verification: { google: "n8FBjZtxiOoPEbOpMPkzFS_fjJE9_8WmRsmbJJrIwvY" },
  // No openGraph.title/description/url here on purpose: Next fills them from each page's own
  // title and description, so a chapter shares as that chapter instead of as the homepage.
  openGraph: {
    type: "website",
    siteName: SITE_NAME,
    locale: "en_IN",
    alternateLocale: ["hi_IN"],
  },
  twitter: { card: "summary_large_image" },
};

const sameAs = socialLinks.map((s) => s.href);
// alternateName carries the spellings people actually type and say: the Devanagari name, and the
// two-word form. Google ties a query to an entity through these, and the single-word brand token
// alone is still being auto-corrected to a similar-sounding brand.
const alternateName = ["आप्तकोश", "Aapta Kosha", "AaptaKosha BAMS"];
const jsonLd = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": `${SITE_URL}/#organization`,
      name: SITE_NAME,
      alternateName,
      url: SITE_URL,
      description: SITE_DESCRIPTION,
      logo: {
        "@type": "ImageObject",
        url: `${SITE_URL}/icon-512.png`,
        width: 512,
        height: 512,
      },
      sameAs,
    },
    {
      "@type": "WebSite",
      "@id": `${SITE_URL}/#website`,
      name: SITE_NAME,
      alternateName,
      url: SITE_URL,
      description: SITE_DESCRIPTION,
      inLanguage: ["en", "hi"],
      publisher: { "@id": `${SITE_URL}/#organization` },
      sameAs,
    },
  ],
};

// Runs before first paint: if the visitor chose Hindi earlier, mark <html> so the English
// server HTML stays hidden until React applies Hindi (CSS reveals it anyway after 1.5s).
// On "/", a saved Supabase session marks auth-hint so the landing page doesn't flash before the Today view.
const LOCALE_BOOT = `try{var d=document.documentElement;if(localStorage.getItem("aaptakosha:locale")==="hi"){d.lang="hi";d.classList.add("locale-pending")}if(location.pathname==="/"){for(var i=0;i<localStorage.length;i++){if(/^sb-.+-auth-token$/.test(localStorage.key(i)||"")){d.classList.add("auth-hint");break}}}}catch(e){}`;

// Follows the device by default; the header's appearance switch pins data-theme="light|dark" (see theme-toggle.tsx).
const THEME_BOOT = `try{var t=localStorage.getItem("aaptakosha:theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}`;

// The address bar keeps the brand green in both schemes, darkened for the dark paper.
export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#1F5A43" },
    { media: "(prefers-color-scheme: dark)", color: "#123B2D" },
  ],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${mukta.variable} ${notoSerif.variable} ${tiro.variable}`} suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: LOCALE_BOOT }} />
        <script dangerouslySetInnerHTML={{ __html: THEME_BOOT }} />
      </head>
      <body>
        <script
          type="application/ld+json"
          // Static, trusted object; escape "<" so the JSON can never close the script tag.
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, "\\u003c") }}
        />
        <Providers>
          <FeedbackProvider>
            <Nav />
            <main id="main" className="container">{children}</main>
            <SiteFooter />
            <TabBar />
          </FeedbackProvider>
        </Providers>
        <ErrorReporter />
        <Analytics />
      </body>
    </html>
  );
}
