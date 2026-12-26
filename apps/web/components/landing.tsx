import Link from "next/link";
import { Bi } from "./bi";
import { Icon, type IconName } from "./icons";
import { KoshaMark } from "./kosha-mark";

/**
 * Signed-out landing page sections: plain, static, server-rendered. No scroll-driven effects,
 * no observers, no client code beyond the language toggle (<Bi>). Counts and names come from the
 * content package, so they always match the library.
 */

export type LandingLinks = {
  /** the verse the "four layers" card links to, e.g. "/samhita/madhava.nidana.01#madhava.nidana.01.04" */
  verseHref: string;
  /** "माधवनिदान 1.4 · पञ्चनिदानलक्षणम्" */
  verseRef?: string;
  /** a chapter test on that verse */
  testHref?: string;
};

export type LandingTitle = { hi: string; en: string };

export type ExploreCounts = {
  texts: number;
  chapters: number;
  years: { year: number; hi: string; en: string; subjects: number }[];
  questions: number;
  pyqQuestions: number;
  cards: number;
  dravya: number;
};

type Duo = { hi: string; en: string };

/** How it works: the same copy the old scroll story carried, as a calm grid of cards. */
export function HowItWorks({ links, titles }: { links: LandingLinks; titles: LandingTitle[] }) {
  return (
    <section className="band" aria-labelledby="h-how">
      <h2 id="h-how" className="band-title"><Bi hi="एक श्लोक आपका कैसे बनता है" en="How a shloka becomes yours" /></h2>
      <ol className="how-grid">
        <li className="how-card">
          <p className="eyebrow"><span lang="sa">ताडपत्र</span> · Tāḍapatra</p>
          <h3><Bi hi="हर ग्रन्थ एक पत्ते से शुरू होता है" en="Every text begins as a leaf" /></h3>
          <p>
            <Bi
              hi="सदियों तक आयुर्वेद ताड़पत्रों पर लिखा गया, और पत्ते एक डोरी से बँधे — एक कोश। आप्तकोश वही रूप रखता है: एक पत्ता, एक श्लोक, ध्यान से पढ़ा गया।"
              en="For centuries Ayurveda was written on palm leaves, tied together with a cord into a bundle, a kosha. AaptaKosha keeps that shape: one leaf, one verse, read with care."
            />
          </p>
        </li>
        <li className="how-card">
          {/* Count and names come from the library (registry), so they always match /samhita. */}
          <p className="eyebrow"><Bi hi={`${countWord(titles.length, "hi")} ग्रन्थ`} en={`${countWord(titles.length, "en")} classical texts`} /></p>
          <h3><Bi hi="हर ग्रन्थ का अपना रंग" en="Each text in its own colour" /></h3>
          <p>
            <Bi
              hi={`${libraryNames(titles, "hi")}। वही रंग पुस्तकालय, पाठक और आपकी प्रगति में साथ चलता है।`}
              en={`${libraryNames(titles, "en")}. The same colour follows you through the library, the reader and your progress.`}
            />
          </p>
          <Link href="/samhita" className="feature-link"><Bi hi="संहिता पुस्तकालय" en="Open the library" /> →</Link>
        </li>
        <li className="how-card">
          <p className="eyebrow"><Bi hi="एक श्लोक, चार परतें" en="One shloka, four layers" /></p>
          <h3><Bi hi="श्लोक · अनुवाद · व्याख्या · टीका" en="Shloka · anuvad · vyakhya · tika" /></h3>
          <ul className="how-layers">
            <li><b lang="hi">श्लोक</b> — <Bi hi="मूल संस्कृत, जैसा स्रोत संस्करण में है — बिना बदले।" en="The Sanskrit exactly as in the source edition, unchanged." /></li>
            <li><b lang="hi">हिन्दी अनुवाद</b> — <Bi hi="सरल हिन्दी में अर्थ, श्लोक के ठीक नीचे।" en="The meaning in plain Hindi, right under the verse." /></li>
            <li><b lang="hi">व्याख्या</b> — <Bi hi="श्लोक को अध्याय और परीक्षा से जोड़ने वाली व्याख्या।" en="An explanation that ties the verse to its chapter and to your exams." /></li>
            <li><b lang="hi">टीका</b> — <Bi hi="टीका और अध्ययन-टिप्पणियाँ, लेखक के नाम के साथ। पाठक में अपनी गहराई एक बार चुनें — वह याद रहती है।" en="Commentary and study notes, each with its author named. Pick your depth once in the reader and it stays." /></li>
          </ul>
          {links.verseRef && <p className="muted small" lang="hi">{links.verseRef}</p>}
          <Link href={links.verseHref} className="feature-link"><Bi hi="यह अध्याय पढ़ें" en="Read this chapter" /> →</Link>
        </li>
        <li className="how-card">
          <p className="eyebrow"><Bi hi="अभ्यास" en="Practise" /></p>
          <h3><Bi hi="फिर वही श्लोक आपको परखता है" en="Then the verse tests you" /></h3>
          <p>
            <Bi
              hi="इस अध्याय का टेस्ट इसी श्लोक पर प्रश्न पूछता है। व्याख्या बताती है कि उत्तर किस श्लोक से है। फ्लैशकार्ड तथ्य को ठीक भूलने से पहले वापस लाते हैं; श्लोक-कार्ड रोडमैप पर अगले हैं।"
              en="The chapter test asks about this very verse. The explanation names the verse the answer comes from. Flashcards bring facts back just before you'd forget them; shloka cards are next on the roadmap."
            />
          </p>
          {links.testHref && <Link href={links.testHref} className="feature-link"><Bi hi="यह टेस्ट आज़माएँ" en="Try this chapter test" /> →</Link>}
        </li>
        <li className="how-card">
          <p className="eyebrow"><Bi hi="स्मरण" en="Remember" /></p>
          <h3><Bi hi="थोड़ा-थोड़ा, हर दिन" en="A little, every day" /></h3>
          <p>
            <Bi
              hi="रोज़ थोड़ा पढ़ें। आपकी लगातार पढ़ाई और अध्याय-प्रगति इसी डिवाइस पर सहेजी जाती है, और साइन-इन करने पर फ़ोन और वेब में सिंक होती है।"
              en="Read a little each day. Your streak and chapter progress are saved on this device, and sync across phone and web when you sign in."
            />
          </p>
        </li>
      </ol>
    </section>
  );
}

type Tile = {
  icon: IconName;
  tone: string;
  title: Duo;
  line: Duo;
  href?: string;
  links?: { href: string; label: Duo }[];
  soon?: Duo[];
};

export function ExploreGrid({ counts }: { counts: ExploreCounts }) {
  const n = (x: number) => x.toLocaleString("en-IN");
  const tiles: Tile[] = [
    {
      icon: "samhita",
      tone: "tone-neem",
      title: { hi: "संहिताएँ", en: "Samhitas" },
      line: { hi: `${counts.texts} ग्रन्थ · ${n(counts.chapters)} अध्याय · श्लोक, अनुवाद, व्याख्या, टीका`, en: `${counts.texts} texts · ${n(counts.chapters)} chapters · shloka, anuvad, vyakhya, tika` },
      href: "/samhita",
    },
    {
      icon: "curriculum",
      tone: "tone-plum",
      title: { hi: "BAMS पाठ्यक्रम", en: "BAMS Course" },
      line: { hi: "NCISM पाठ्यक्रम, वर्षवार विषय और जुड़े अध्याय", en: "NCISM syllabus, year by year, linked to the chapters" },
      href: "/curriculum",
      links: counts.years.map((y) => ({ href: `/curriculum/${y.year}`, label: { hi: `${y.year} प्रोफ़ · ${y.subjects} विषय`, en: `${ordinal(y.year)} Prof · ${y.subjects} subjects` } })),
    },
    {
      icon: "timer",
      tone: "tone-sindoor",
      title: { hi: "परीक्षा · P-NET (AIAPGET)", en: "Exams · P-NET (AIAPGET)" },
      line: { hi: `${n(counts.pyqQuestions)} पिछले वर्षों के प्रश्न (NTA उत्तर-कुंजी सहित) और समयबद्ध मॉक टेस्ट`, en: `${n(counts.pyqQuestions)} previous-year questions with NTA's answer keys, and a timed mock test` },
      href: "/practice/aiapget",
      links: [
        { href: "/practice/aiapget", label: { hi: "P-NET (AIAPGET) PYQ", en: "P-NET (AIAPGET) PYQ" } },
        { href: "/mock", label: { hi: "मॉक टेस्ट", en: "Mock test" } },
      ],
    },
    {
      icon: "practice",
      tone: "tone-nila",
      title: { hi: "MCQ अभ्यास", en: "Practice MCQs" },
      line: { hi: `${n(counts.questions)} प्रश्न · विषयवार और अध्याय टेस्ट`, en: `${n(counts.questions)} questions · by subject and chapter tests` },
      href: "/practice",
    },
    {
      icon: "revise",
      tone: "tone-haridra",
      title: { hi: "दोहराएँ", en: "Revise" },
      line: { hi: `${n(counts.cards)} स्पेस्ड-रिपीटिशन फ्लैशकार्ड`, en: `${n(counts.cards)} spaced-repetition flashcards` },
      href: "/flashcards",
      soon: [{ hi: "श्लोक-कार्ड", en: "Shloka cards" }],
    },
    {
      icon: "leaf",
      tone: "tone-ochre",
      title: { hi: "टूल्स", en: "Tools" },
      line: { hi: `${n(counts.dravya)} द्रव्य कार्ड — पर्याय, गण, कर्म, मात्रा`, en: `${n(counts.dravya)} dravya cards: paryaya, gana, karma, dose` },
      href: "/dravya",
      soon: [{ hi: "और क्लिनिकल टूल्स", en: "More clinical tools" }],
    },
    {
      icon: "search",
      tone: "tone-nila",
      title: { hi: "खोजें", en: "Search" },
      line: { hi: "श्लोक, अध्याय, विषय और द्रव्य — एक ही जगह", en: "Verses, chapters, subjects and dravya in one place" },
      href: "/search",
    },
    {
      icon: "me",
      tone: "tone-neem",
      title: { hi: "मेरी प्रगति", en: "My progress" },
      line: { hi: "लगातार पढ़ाई, अध्याय-प्रगति, बुकमार्क और नोट्स", en: "Streak, chapter progress, bookmarks and notes" },
      href: "/progress",
    },
    {
      icon: "roadmap",
      tone: "tone-plum",
      title: { hi: "Android ऐप", en: "Android app" },
      line: { hi: "क्लोज़्ड टेस्टिंग दिसम्बर 2026 · Google Play पर 1 जनवरी 2027", en: "Closed testing Dec 2026 · Google Play on 1 Jan 2027" },
      href: "/roadmap",
      soon: [{ hi: "Google Play", en: "Google Play" }],
    },
  ];
  return (
    <section className="explore" aria-labelledby="h-explore">
      <div className="band-head">
        <h2 id="h-explore" className="band-title"><Bi hi="देखें" en="Explore" /></h2>
        <Link href="/roadmap" className="feature-link"><Bi hi="आगे क्या आ रहा है" en="What's coming" /> →</Link>
      </div>
      <ul className="explore-grid">
        {tiles.map((t) => (
          <li key={t.title.en} className={`explore-tile ${t.tone}`}>
            <span className="feature-icon"><Icon name={t.icon} size={24} /></span>
            <h3>
              {t.href ? <Link href={t.href} className="explore-link"><Bi hi={t.title.hi} en={t.title.en} /></Link> : <Bi hi={t.title.hi} en={t.title.en} />}
            </h3>
            <p className="explore-line"><Bi hi={t.line.hi} en={t.line.en} /></p>
            {(t.links || t.soon) && (
              <ul className="explore-chips">
                {t.links?.map((l) => (
                  <li key={l.href}><Link href={l.href} className="chip explore-chip"><Bi hi={l.label.hi} en={l.label.en} /></Link></li>
                ))}
                {t.soon?.map((s) => (
                  <li key={s.en}><span className="chip chip-soon"><Bi hi={s.hi} en={s.en} />{" · "}<Bi hi="जल्द आ रहा है" en="coming soon" /></span></li>
                ))}
              </ul>
            )}
          </li>
        ))}
      </ul>
    </section>
  );
}

const COUNT_WORDS: Record<"hi" | "en", string[]> = {
  en: ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve"],
  hi: ["शून्य", "एक", "दो", "तीन", "चार", "पाँच", "छह", "सात", "आठ", "नौ", "दस", "ग्यारह", "बारह"],
};
function countWord(n: number, lang: "hi" | "en"): string {
  return COUNT_WORDS[lang][n] ?? String(n);
}
/** "Charaka, Sushruta, … and Bhavaprakasha" for the library's texts, in the given language. */
export function libraryNames(titles: { hi: string; en: string }[], lang: "hi" | "en"): string {
  return joinNames(titles.map((t) => shortName(t[lang], lang)), lang === "hi" ? "और" : "and");
}
/** "Charaka Samhita" → "Charaka", "चरकसंहिता" → "चरक" (other titles unchanged). */
export function shortName(title: string, lang: "hi" | "en"): string {
  return lang === "en" ? title.replace(/\s+Samhita$/, "") : title.replace(/संहिता$/, "");
}
export function joinNames(names: string[], and: string): string {
  return names.length < 2 ? names.join("") : `${names.slice(0, -1).join(", ")} ${and} ${names.at(-1)}`;
}

function ordinal(n: number): string {
  return n === 1 ? "1st" : n === 2 ? "2nd" : n === 3 ? "3rd" : `${n}th`;
}

export function LandingCta() {
  return (
    <section className="landing-cta" aria-labelledby="h-cta">
      <KoshaMark size={56} className="cta-mark" />
      <h2 id="h-cta" className="band-title"><Bi hi="एक पत्ते से शुरू करें" en="Begin with one leaf" /></h2>
      <p className="muted"><Bi hi="साइन-इन ज़रूरी नहीं। आज का श्लोक पढ़ें, कुछ MCQ करें, और कल फिर आएँ।" en="No sign-in needed. Read today's shloka, try a few MCQs, come back tomorrow." /></p>
      <div className="cta-row cta-center">
        <Link href="/samhita" className="btn btn-large"><Bi hi="पढ़ना शुरू करें" en="Start reading" /></Link>
        <Link href="/sign-in?mode=up" className="btn btn-large btn-ghost"><Bi hi="मुफ़्त खाता बनाएँ" en="Create a free account" /></Link>
        <span className="btn btn-large btn-ghost btn-soon" aria-disabled="true">
          <Bi hi="Android ऐप" en="Get the Android app" /> <span className="soon-pill"><Bi hi="जल्द" en="Coming soon" /></span>
        </span>
      </div>
      <p className="academic-note small">
        <Bi
          hi="सामग्री केवल शैक्षणिक अध्ययन के लिए है — स्वयं-चिकित्सा या चिकित्सकीय परामर्श के लिए नहीं।"
          en="For academic study only. Not for self-treatment, and not medical advice."
        />
      </p>
    </section>
  );
}
