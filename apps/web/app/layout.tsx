import Link from "next/link";
import type { Metadata, Viewport } from "next";
import { Analytics } from "@vercel/analytics/next";
import { FeedbackButton, FeedbackProvider } from "@/components/feedback";
import { ErrorReporter } from "@/components/error-reporter";
import { Nav } from "@/components/nav";
import { Providers } from "@/components/providers";
import { SocialLinks } from "@/components/social-links";
import { SITE_DESCRIPTION, SITE_NAME, SITE_URL, socialLinks } from "@/lib/site";
import "./globals.css";

const DEFAULT_TITLE = "AaptaKosha — BAMS study companion";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: { default: DEFAULT_TITLE, template: "%s · AaptaKosha" },
  description: SITE_DESCRIPTION,
  icons: { icon: "/icon.svg", apple: "/apple-touch-icon.png" },
  appleWebApp: { capable: true, title: SITE_NAME, statusBarStyle: "default" },
  verification: { google: "n8FBjZtxiOoPEbOpMPkzFS_fjJE9_8WmRsmbJJrIwvY" },
  openGraph: {
    type: "website",
    siteName: SITE_NAME,
    title: DEFAULT_TITLE,
    description: SITE_DESCRIPTION,
    url: SITE_URL,
    locale: "hi_IN",
    alternateLocale: ["en_IN"],
  },
  twitter: { card: "summary_large_image", title: DEFAULT_TITLE, description: SITE_DESCRIPTION },
};

const sameAs = socialLinks.map((s) => s.href);
const jsonLd = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": `${SITE_URL}/#organization`,
      name: SITE_NAME,
      url: SITE_URL,
      logo: `${SITE_URL}/icon.svg`,
      sameAs,
    },
    {
      "@type": "WebSite",
      "@id": `${SITE_URL}/#website`,
      name: SITE_NAME,
      url: SITE_URL,
      inLanguage: ["hi", "en"],
      publisher: { "@id": `${SITE_URL}/#organization` },
      sameAs,
    },
  ],
};

export const viewport: Viewport = { themeColor: "#1f5a43", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="hi">
      <body>
        <script
          type="application/ld+json"
          // Static, trusted object; escape "<" so the JSON can never close the script tag.
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, "\\u003c") }}
        />
        <Providers>
          <FeedbackProvider>
            <Nav />
            <main className="container">{children}</main>
            <footer className="footer">
              <SocialLinks />
              <p>
                <FeedbackButton /> · <Link href="/privacy">Privacy</Link>
              </p>
              <p>
                AaptaKosha · NCISM-aligned study material for BAMS students. Classical formulations are for academic study only —
                not medical advice or self-treatment instructions.
              </p>
            </footer>
          </FeedbackProvider>
        </Providers>
        <ErrorReporter />
        <Analytics />
      </body>
    </html>
  );
}
