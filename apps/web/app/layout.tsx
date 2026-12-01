import type { Metadata, Viewport } from "next";
import { Nav } from "@/components/nav";
import { Providers } from "@/components/providers";
import "./globals.css";

export const metadata: Metadata = {
  title: { default: "AaptaKosha — BAMS study companion", template: "%s · AaptaKosha" },
  description:
    "Samhita reader (shloka, Hindi anuvad, vyakhya), NCISM BAMS curriculum, MCQ practice, flashcards with spaced repetition, and dravya cards.",
  icons: { icon: "/icon.svg" },
};

export const viewport: Viewport = { themeColor: "#1f5a43", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="hi">
      <body>
        <Providers>
          <Nav />
          <main className="container">{children}</main>
          <footer className="footer">
            <p>
              AaptaKosha · NCISM-aligned study material for BAMS students. Classical formulations are for academic study only —
              not medical advice or self-treatment instructions.
            </p>
          </footer>
        </Providers>
      </body>
    </html>
  );
}
