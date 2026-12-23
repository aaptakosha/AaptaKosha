import type { Metadata } from "next";
import Link from "next/link";
import { CONTACT_EMAIL } from "@aaptakosha/core";
import { DeleteAccount } from "@/components/delete-account";

export const metadata: Metadata = {
  title: "Delete your account",
  description: "How to delete your AaptaKosha account and data, in the Android app or on the website, and what is removed.",
  alternates: { canonical: "/account/delete" },
};

/** Public page for Google Play's "delete account" URL: how to delete an AaptaKosha account and what happens to the data. */
export default function DeleteAccountPage() {
  return (
    <article className="card">
      <h1>Delete your AaptaKosha account</h1>
      <p lang="hi">अपना AaptaKosha खाता और उसका डेटा हटाने का तरीका (हिन्दी नीचे है)।</p>

      <h2>In the Android app</h2>
      <ol>
        <li>Open AaptaKosha and go to the <b>Me</b> tab.</li>
        <li>Tap <b>Delete account</b>.</li>
        <li>Type <b>DELETE</b> and tap <b>Delete my account permanently</b>.</li>
      </ol>

      <h2>On the website</h2>
      <ol>
        <li>
          <Link href="/sign-in">Sign in</Link> at aaptakosha.in with the account you want to delete.
        </li>
        <li>Open <b>Progress</b> (or come back to this page) and choose <b>Delete account</b>.</li>
        <li>Type <b>DELETE</b> and confirm.</li>
      </ol>
      <DeleteAccount showSignIn />

      <h2>What is deleted</h2>
      <ul>
        <li>Your sign-in account: email address, and name and profile picture if you used Google.</li>
        <li>Your profile, reading progress, bookmarks, notes, flashcard reviews, quiz attempts, study days and streaks.</li>
        <li>The study data stored on the device you delete from.</li>
      </ul>
      <p>Deletion happens immediately and cannot be undone.</p>

      <h2>What is kept</h2>
      <p>
        Feedback and &ldquo;report a mistake&rdquo; messages you sent are kept so content corrections are not lost, but your account
        and any reply email are removed from them, so they are no longer linked to you. Data may remain in the database
        provider&apos;s routine backups until they expire.
      </p>

      <h2>Can&apos;t sign in?</h2>
      <p>
        Email <a href={`mailto:${CONTACT_EMAIL}?subject=Delete%20my%20AaptaKosha%20account`}>{CONTACT_EMAIL}</a> from the
        address you signed up with, asking us to delete your account. We will delete it within 30 days.
      </p>

      <section lang="hi">
        <h2>खाता कैसे हटाएँ</h2>
        <p>
          <b>Android ऐप में:</b> मैं (Me) टैब → खाता हटाएँ → DELETE लिखें → &ldquo;मेरा खाता स्थायी रूप से हटाएँ&rdquo;।
          <br />
          <b>वेबसाइट पर:</b> साइन इन करें → Progress (या यही पेज) → खाता हटाएँ → DELETE लिखें।
        </p>
        <p>
          आपका साइन-इन खाता, प्रोफ़ाइल, प्रगति, बुकमार्क, नोट्स, फ्लैशकार्ड समीक्षा, क्विज़ प्रयास और स्ट्रीक तुरंत और स्थायी रूप से
          हट जाते हैं। आपकी भेजी प्रतिक्रिया आपके खाते या ईमेल के बिना रखी जाती है। साइन इन न हो पाए तो
          {CONTACT_EMAIL} पर अपने खाते के ईमेल से लिखें; 30 दिनों के भीतर खाता हटा दिया जाएगा।
        </p>
      </section>

      <p>
        <Link href="/privacy">Privacy policy</Link> · <Link href="/">← AaptaKosha</Link>
      </p>
    </article>
  );
}
