import type { Metadata } from "next";
import Link from "next/link";
import { Bi } from "@/components/bi";
import { T } from "@/components/providers";
import { SignInForm } from "@/components/sign-in-form";

export const metadata: Metadata = { title: "Sign in", description: "Sign in to AaptaKosha to sync bookmarks, notes, flashcard reviews and progress across web and Android.", robots: { index: false }, alternates: { canonical: "/sign-in" } };

/** ?mode=up opens the form on "Create account", so the landing page can link straight to sign-up. */
export default async function SignInPage({ searchParams }: { searchParams: Promise<{ mode?: string }> }) {
  const { mode } = await searchParams;
  const up = mode === "up";
  return (
    <div className="stack narrow">
      <h1>{up ? <Bi en="Create your account" hi="अपना खाता बनाएँ" /> : <T k="sign_in" />}</h1>
      <p className="muted small">
        {up ? (
          <Bi en="An account keeps your reading, notes and progress on every device. You can read the whole site without one." hi="खाते से आपका पठन, नोट्स और प्रगति हर उपकरण पर रहती है। बिना खाते भी पूरी साइट पढ़ी जा सकती है।" />
        ) : (
          <Bi en="Reading needs no account. Sign in to sync progress, notes and bookmarks across web and Android." hi="पढ़ने के लिए खाता ज़रूरी नहीं। वेब और Android पर प्रगति, नोट्स और बुकमार्क सिंक करने के लिए साइन इन करें।" />
        )}
      </p>
      <SignInForm initialMode={up ? "up" : "in"} />
      {!up && (
        <p className="muted small">
          <Link href="/sign-in?mode=up" className="feature-link"><Bi en="Create a free account" hi="मुफ़्त खाता बनाएँ" /> →</Link>
        </p>
      )}
    </div>
  );
}
