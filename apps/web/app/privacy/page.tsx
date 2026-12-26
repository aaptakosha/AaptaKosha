import type { Metadata } from "next";
import Link from "next/link";
import { CONTACT_EMAIL } from "@aaptakosha/core";

export const metadata: Metadata = {
  title: "Privacy Policy",
  description: "How AaptaKosha collects, uses and protects your data.",
  alternates: { canonical: "/privacy" },
};

export default function PrivacyPage() {
  return (
    <article className="card">
      <h1>Privacy Policy</h1>
      <p>Last updated: 11 December 2026</p>

      <h2>Who we are</h2>
      <p>
        AaptaKosha (https://aaptakosha.in and the AaptaKosha Android app) is a study resource for BAMS students.
        Contact: {CONTACT_EMAIL}.
      </p>

      <h2>What we collect</h2>
      <ul>
        <li>Account: your email address, and your name and profile picture if you sign in with Google.</li>
        <li>Study data you create: progress, bookmarks, notes, flashcard reviews, quiz attempts and streaks.</li>
        <li>
          Feedback you send: the message, rating, the page it was sent from, and an email only if you give one. To stop spam, we keep a
          one-way hash of your IP address (not the address itself) for up to 24 hours.
        </li>
        <li>
          Error reports: when the website or app crashes or hits an error, we record the error message, technical details, the page
          or screen (without any search terms or codes in its address), the app version and platform, and your account ID if you are
          signed in. Error reports are deleted automatically after 30 days.
        </li>
        <li>
          Notifications (Android app): if you allow notifications, we store a push token for your device, linked to your account, so we
          can send you reminders. Daily study reminders (shloka of the day, flashcards due, streak) are scheduled on your phone itself.
        </li>
        <li>Anonymous usage statistics (pages viewed, country, device type) via Vercel Web Analytics, which uses no cookies.</li>
      </ul>
      <p>You can use the reading and practice features without an account; study data is then kept only on your device.</p>

      <h2>How we use it</h2>
      <p>
        Only to run AaptaKosha: to sign you in, sync your study data across devices, send the reminders you turned on, fix errors,
        reply to feedback and improve the content. We do not sell your data or share it with anyone for marketing. AaptaKosha does not
        show ads at present; if that changes, this policy and our Google Play listing will say so first.
      </p>

      <h2>Where it is stored</h2>
      <p>
        Data is stored with Supabase (Mumbai region) and the website is hosted on Vercel. Push notifications to the Android app are
        delivered through Expo and Google Firebase Cloud Messaging, which receive only your device&apos;s push token and the
        notification text. Each account can read only its own data, enforced by row-level security in the database. Connections are
        encrypted.
      </p>

      <h2>Your choices</h2>
      <p>You can sign out at any time, which clears study data from the device.</p>
      <p>
        You can turn reminders on or off in the Android app under <b>Me → Notifications</b>, or switch off notifications for
        AaptaKosha in your phone&apos;s settings.
      </p>

      <h2 id="delete">Deleting your account</h2>
      <p>
        You can delete your account and its data yourself, at any time: in the Android app go to <b>Me → Delete account</b>; on the
        website sign in and open <b>Progress → Delete account</b>. You type DELETE to confirm and the account is removed immediately.
        Full steps and what is removed: <Link href="/account/delete">Delete your AaptaKosha account</Link>.
      </p>
      <p>
        Deletion removes your sign-in account (email, and name and picture from Google), your profile, progress, bookmarks, notes,
        flashcard reviews, quiz attempts, streaks and device push tokens. Error reports and feedback you sent are kept without your account or email attached, so content
        corrections and bug fixes are not lost. Copies may remain in the database provider&apos;s routine backups until they expire. If you cannot
        sign in, email {CONTACT_EMAIL} from your account&apos;s address and we will delete it within 30 days.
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
