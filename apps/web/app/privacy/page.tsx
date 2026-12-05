import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = {
  title: "Privacy Policy",
  description: "How AaptaKosha collects, uses and protects your data.",
  alternates: { canonical: "/privacy" },
};

export default function PrivacyPage() {
  return (
    <article className="card">
      <h1>Privacy Policy</h1>
      <p>Last updated: 5 December 2026</p>

      <h2>Who we are</h2>
      <p>
        AaptaKosha (https://aaptakosha.vercel.app and the AaptaKosha Android app) is a free study resource for BAMS students.
        Contact: aaptakosha@gmail.com.
      </p>

      <h2>What we collect</h2>
      <ul>
        <li>Account: your email address, and your name and profile picture if you sign in with Google.</li>
        <li>Study data you create: progress, bookmarks, notes, flashcard reviews, quiz attempts and streaks.</li>
        <li>Feedback you send: the message, rating, the page it was sent from, and an email only if you give one.</li>
        <li>Anonymous usage statistics (pages viewed, country, device type) via Vercel Web Analytics, which uses no cookies.</li>
      </ul>
      <p>You can use the reading and practice features without an account; study data is then kept only on your device.</p>

      <h2>How we use it</h2>
      <p>
        Only to run AaptaKosha: to sign you in, sync your study data across devices, reply to feedback and improve the content.
        We do not sell your data, show ads, or share it with anyone for marketing.
      </p>

      <h2>Where it is stored</h2>
      <p>
        Data is stored with Supabase (Mumbai region) and the site is hosted on Vercel. Each account can read only its own
        data, enforced by row-level security in the database. Connections are encrypted.
      </p>

      <h2>Your choices</h2>
      <p>You can sign out at any time, which clears study data from the device.</p>

      <h2 id="delete">Deleting your account</h2>
      <p>
        You can delete your account and its data yourself, at any time: in the Android app go to <b>Me → Delete account</b>; on the
        website sign in and open <b>Progress → Delete account</b>. You type DELETE to confirm and the account is removed immediately.
        Full steps and what is removed: <Link href="/account/delete">Delete your AaptaKosha account</Link>.
      </p>
      <p>
        Deletion removes your sign-in account (email, and name and picture from Google), your profile, progress, bookmarks, notes,
        flashcard reviews, quiz attempts and streaks. Feedback you sent is kept without your account or email attached, so content
        corrections are not lost. Copies may remain in the database provider&apos;s routine backups until they expire. If you cannot
        sign in, email aaptakosha@gmail.com from your account&apos;s address and we will delete it within 30 days.
      </p>

      <h2>Children</h2>
      <p>AaptaKosha is meant for college students and is not directed at children under 13.</p>

      <h2>Changes</h2>
      <p>If this policy changes, the date above will be updated.</p>

      <p>
        <Link href="/">← AaptaKosha</Link>
      </p>
    </article>
  );
}
