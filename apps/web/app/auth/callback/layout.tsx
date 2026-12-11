import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Signing in",
  description: "Finishing your AaptaKosha sign-in.",
  robots: { index: false },
  alternates: { canonical: "/auth/callback" },
};

export default function AuthCallbackLayout({ children }: { children: React.ReactNode }) {
  return children;
}
