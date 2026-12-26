import Link from "next/link";
import { Bi } from "./bi";
import { FeedbackButton } from "./feedback";
import { KoshaMark } from "./kosha-mark";
import { SocialLinks } from "./social-links";

const COLS: { title: { hi: string; en: string }; links: { href: string; hi: string; en: string }[] }[] = [
  {
    title: { hi: "अध्ययन", en: "Study" },
    links: [
      { href: "/samhita", hi: "संहिता पुस्तकालय", en: "Samhita library" },
      { href: "/curriculum", hi: "NCISM पाठ्यक्रम", en: "NCISM curriculum" },
      { href: "/practice", hi: "MCQ अभ्यास", en: "MCQ practice" },
      { href: "/mock", hi: "मॉक टेस्ट", en: "Mock test" },
      { href: "/flashcards", hi: "फ्लैशकार्ड", en: "Flashcards" },
      { href: "/dravya", hi: "द्रव्य कार्ड", en: "Dravya cards" },
    ],
  },
  {
    title: { hi: "मेरा", en: "Your space" },
    links: [
      { href: "/progress", hi: "प्रगति", en: "Progress" },
      { href: "/bookmarks", hi: "बुकमार्क", en: "Bookmarks" },
      { href: "/notes", hi: "मेरे नोट्स", en: "My notes" },
      { href: "/search", hi: "खोजें", en: "Search" },
    ],
  },
  {
    title: { hi: "आप्तकोश", en: "AaptaKosha" },
    links: [
      { href: "/about", hi: "परिचय", en: "About" },
      { href: "/roadmap", hi: "आगामी सुविधाएँ", en: "Roadmap" },
      { href: "/privacy", hi: "गोपनीयता नीति", en: "Privacy policy" },
      { href: "/terms", hi: "उपयोग की शर्तें", en: "Terms of use" },
      { href: "/account/delete", hi: "खाता हटाएँ", en: "Delete account" },
    ],
  },
];

export function SiteFooter() {
  return (
    <footer className="site-footer">
      <div className="footer-inner">
        <div className="footer-brand">
          <p className="footer-logo">
            <KoshaMark size={28} /> <span>आप्तकोश · AaptaKosha</span>
          </p>
          <p className="muted small">
            <Bi
              hi="बी.ए.एम.एस. विद्यार्थियों के लिए अध्ययन-साथी — संहिता, अनुवाद, MCQ और पुनरावृत्ति।"
              en="A study companion for BAMS students: Samhita, Hindi anuvad, MCQs and revision."
            />
          </p>
          <SocialLinks />
          <FeedbackButton />
        </div>
        {COLS.map((c) => (
          <nav key={c.title.en} className="footer-col" aria-label={c.title.en}>
            <p className="footer-title"><Bi hi={c.title.hi} en={c.title.en} /></p>
            <ul>
              {c.links.map((l) => (
                <li key={l.href}><Link href={l.href}><Bi hi={l.hi} en={l.en} /></Link></li>
              ))}
            </ul>
          </nav>
        ))}
      </div>
      <div className="footer-legal">
        <p>
          <Bi
            hi="NCISM-संरेखित अध्ययन सामग्री। शास्त्रीय योग केवल शैक्षणिक अध्ययन हेतु हैं — यह चिकित्सकीय परामर्श या स्व-उपचार निर्देश नहीं है।"
            en="NCISM-aligned study material. Classical formulations are for academic study only — not medical advice or self-treatment instructions."
          />
        </p>
        <p>© {new Date().getFullYear()} AaptaKosha</p>
      </div>
    </footer>
  );
}
