import type { Metadata } from "next";
import Link from "next/link";
import { CONTACT_EMAIL, CONTACT_MAILTO } from "@aaptakosha/core";

export const metadata: Metadata = {
  title: "Terms of Use",
  description: "The terms for using the AaptaKosha website and Android app: study use only, not medical advice, your account, content sources and corrections.",
  alternates: { canonical: "/terms" },
};

/** Terms of Use — AaptaKosha editorial, plain language, matching the privacy policy. */
export default function TermsPage() {
  return (
    <article className="card">
      <h1>Terms of Use</h1>
      <p>Last updated: 11 December 2026</p>
      <p className="muted small">AaptaKosha editorial. Plain-language terms, written to match our <Link href="/privacy">Privacy Policy</Link>.</p>

      <h2>Who we are</h2>
      <p>
        AaptaKosha (https://aaptakosha.in and the AaptaKosha Android app) is a study resource for BAMS students. Contact:
        {CONTACT_EMAIL}. By using the website or app you agree to these terms. If you do not agree, please do not use them.
      </p>

      <h2>Cost</h2>
      <p>
        You do not pay anything to use AaptaKosha, and there are no paid plans at present. AaptaKosha may show advertisements or offer
        optional paid features in future; if that happens, these terms, the Privacy Policy and our Google Play listing will say so first.
      </p>

      <h2>For study only, not medical advice</h2>
      <p>
        Everything on AaptaKosha is for academic study. It is not medical advice, diagnosis or treatment, and classical formulations are
        not instructions for self-treatment. Always consult a qualified, registered practitioner about any health problem. In an
        emergency (for example a poisoning or a bite), go to the nearest hospital.
      </p>

      <h2>Accuracy of content</h2>
      <ul>
        <li>Sanskrit verse text is taken from citable sources (such as Sanskrit Wikisource, GRETIL and carakasamhitaonline) and credited.</li>
        <li>
          Translations, explanations, notes, MCQs and examples are AaptaKosha editorial. Some are AI-drafted and marked as such; each
          note and chapter shows its review status. Expert review is in progress.
        </li>
        <li>
          We work to keep content correct but cannot promise it is free of errors. Check important points against your prescribed
          textbooks and teachers. AIAPGET and university questions are reproduced for practice; the official answer keys and syllabus
          documents are the final word.
        </li>
        <li>If you spot a mistake, use <b>Report a mistake</b> on the page or the Feedback button. We review every report.</li>
      </ul>

      <h2>Your account</h2>
      <ul>
        <li>You can read and practise without an account. An account lets you sync progress, bookmarks and notes across devices.</li>
        <li>Keep your sign-in details to yourself; you are responsible for activity on your account.</li>
        <li>
          You can delete your account at any time: see <Link href="/account/delete">Delete your AaptaKosha account</Link>. What we
          collect and how we use it is in the <Link href="/privacy">Privacy Policy</Link>.
        </li>
      </ul>

      <h2>Fair use</h2>
      <p>Please do not:</p>
      <ul>
        <li>misuse the service, try to break or overload it, or get at other people&apos;s data;</li>
        <li>scrape or bulk-copy AaptaKosha&apos;s own notes, translations, MCQs or images to republish them, or present them as your own;</li>
        <li>send spam, abuse or unlawful material through the feedback form.</li>
      </ul>
      <p>We may limit or close access for anyone who does.</p>

      <h2>Copyright</h2>
      <p>
        The classical Sanskrit texts are in the public domain. AaptaKosha&apos;s own writing, design and code belong to AaptaKosha; photos
        and other third-party material belong to their credited owners under their stated licences. You may use AaptaKosha content for
        your own study and share links to it freely.
      </p>

      <h2>Availability and liability</h2>
      <p>
        AaptaKosha is provided as it is. We may change, pause or remove features or content at any time. To the extent the law allows,
        AaptaKosha is not liable for any loss arising from use of the website or app, including from errors in the content.
      </p>

      <h2>Changes and governing law</h2>
      <p>
        If these terms change, the date above will be updated; continuing to use AaptaKosha after that means you accept the new terms.
        These terms are governed by the laws of India.
      </p>

      <p>
        Questions: <a href={CONTACT_MAILTO}>{CONTACT_EMAIL}</a>
      </p>
    </article>
  );
}
