import Link from "next/link";
import type { CSSProperties, ReactNode } from "react";
import { Bi } from "./bi";
import { Count } from "./providers";
import { Icon, type IconName } from "./icons";
import { KoshaMark } from "./kosha-mark";
import { StoryObserver } from "./story-observer";
import { accentClass, SAMHITA_SHORT } from "@/lib/samhita-style";

/**
 * Signed-out landing page as a scroll story. Server-rendered; the only client code is
 * StoryObserver (one IntersectionObserver). All verse, MCQ and count data comes from the
 * content package unchanged. Without JS or with reduced motion, every scene is shown statically.
 */

export type StoryVerse = {
  chapter_id: string;
  verse_id: string;
  label: string;
  chapter_no: number;
  text_title_hi: string;
  chapter_title_hi: string;
  chapter_title_en?: string;
  sanskrit: string;
  anuvad_hi?: string;
  vyakhya_hi?: string;
  tika: { label_hi: string; author?: string; text_hi: string }[];
};

export type StoryMcq = {
  href: string;
  prompt_hi: string;
  options: { id: string; text_hi: string }[];
  correct: string[];
  explanation_hi?: string;
};

export type StoryShelf = { text_id: string; title: { hi: string; en: string }; chapters: number }[];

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

function Step({ scene, sub, children }: { scene: number; sub?: number; children: ReactNode }) {
  return (
    <li className="story-step" data-scene={scene} data-sub={sub}>
      <div className="step-card">{children}</div>
    </li>
  );
}

export function LandingStory({ verse, mcq, shelf }: { verse?: StoryVerse; mcq?: StoryMcq; shelf: StoryShelf }) {
  const lines = verse ? verse.sanskrit.split("\n") : [];
  const tika = verse?.tika[0];
  const verseHref = verse ? `/samhita/${verse.chapter_id}#${verse.verse_id}` : "/samhita";
  const ref = verse ? `${verse.text_title_hi} ${verse.chapter_no}.${verse.label}` : "";
  return (
    <section className="story" data-scene="0" aria-labelledby="h-story">
      <StoryObserver />
      <h2 id="h-story" className="sr-only"><Bi hi="एक श्लोक आपका कैसे बनता है" en="How a shloka becomes yours" /></h2>

      {/* ---------- the sticky stage: one visual that changes as you scroll ---------- */}
      <div className="story-stage">
        <div className="stage-inner">
          {/* scenes 0, 1, 3: the palm leaf */}
          <figure className="art art-leaf accent-madhava-nidana">
            <span className="leaf-roll leaf-roll-l" aria-hidden />
            <span className="leaf-roll leaf-roll-r" aria-hidden />
            <div className="leaf-sheet">
              <div className="leaf-text">
                <div className="sl-layer sl-shloka">
                  <p className="sl-label" aria-hidden><span lang="hi">श्लोक</span></p>
                  <p className="sanskrit stage-shloka" lang="sa">
                    {lines.map((l, i) => (
                      <span key={i} className="shloka-line">{l}</span>
                    ))}
                  </p>
                </div>
                {verse?.anuvad_hi && (
                  <div className="sl-layer sl-anuvad">
                    <p className="sl-label"><span lang="hi">हिन्दी अनुवाद</span></p>
                    <p lang="hi">{verse.anuvad_hi}</p>
                  </div>
                )}
                {verse?.vyakhya_hi && (
                  <div className="sl-layer sl-vyakhya">
                    <p className="sl-label"><span lang="hi">व्याख्या</span></p>
                    <p lang="hi">{verse.vyakhya_hi}</p>
                  </div>
                )}
                {tika && (
                  <div className="sl-layer sl-tika">
                    <p className="sl-label">
                      <span lang="hi">टीका · {tika.label_hi}</span>
                      {tika.author && <span className="sl-author" lang="en"> ({tika.author})</span>}
                    </p>
                    <p lang="hi">{tika.text_hi}</p>
                  </div>
                )}
              </div>
            </div>
            {verse && (
              <figcaption className="leaf-ref">
                <span lang="hi">{ref} · {verse.chapter_title_hi}</span>
              </figcaption>
            )}
          </figure>

          {/* scene 2: the library's texts, each in its colour */}
          <ul className="art art-shelf" aria-label="Samhita library">
            {shelf.map((s, i) => (
              <li key={s.text_id} className={`shelf-leaf ${accentClass(s.text_id)}`} style={{ "--i": i } as CSSProperties}>
                <span className="shelf-abbr" aria-hidden>{SAMHITA_SHORT[s.text_id]?.hi}</span>
                <span className="shelf-name" lang="sa">{s.title.hi}</span>
                {/* sr-only separators: read as "चरकसंहिता, Charaka Samhita, 12 chapters", not run together */}
                <span className="sr-only">, </span>
                <span className="shelf-en" lang="en">{s.title.en}</span>
                <span className="sr-only">, </span>
                <span className="shelf-count"><Count n={s.chapters} noun="chapters" /></span>
              </li>
            ))}
          </ul>

          {/* scene 4: the same verse as an MCQ and a flashcard */}
          <div className="art art-practice">
            {mcq && (
              <div className="mcq-card">
                <p className="mcq-kicker"><Icon name="practice" size={16} /> <Bi hi="अध्याय टेस्ट · MCQ" en="Chapter test · MCQ" /></p>
                <p className="mcq-q" lang="hi">{mcq.prompt_hi}</p>
                <ol className="mcq-opts">
                  {mcq.options.map((o, i) => (
                    <li key={o.id} className={mcq.correct.includes(o.id) ? "opt opt-correct" : "opt"}>
                      <span className="opt-key" aria-hidden>{String.fromCharCode(65 + i)}</span>
                      <span lang="hi">{o.text_hi}</span>
                    </li>
                  ))}
                </ol>
                {mcq.explanation_hi && <p className="mcq-why" lang="hi">✓ {mcq.explanation_hi}</p>}
              </div>
            )}
            {verse && (
              <div className="flashcard-demo" aria-label="Flashcard">
                <div className="fc-face fc-front">
                  <p className="fc-kicker"><Icon name="revise" size={14} /> <Bi hi="फ्लैशकार्ड" en="Flashcard" /></p>
                  <p className="sanskrit" lang="sa">{lines[0]}…</p>
                </div>
                <div className="fc-face fc-back">
                  <p className="fc-kicker"><Bi hi="उत्तर" en="Answer" /></p>
                  <p lang="hi">{verse.anuvad_hi}</p>
                </div>
              </div>
            )}
          </div>

          {/* scene 5: a streak that grows (illustration) */}
          <div className="art art-streak" aria-label="Example streak">
            <div className="streak-demo">
              <p className="streak-fire">
                <span aria-hidden>🔥</span>
                <span className="streak-roll" aria-hidden>
                  <span className="streak-digits">
                    {[1, 2, 3, 4, 5, 6, 7].map((n) => <span key={n}>{n}</span>)}
                  </span>
                </span>
                <span className="sr-only">7</span>
              </p>
              <p className="streak-label"><Bi hi="दिन लगातार" en="day streak" /></p>
              <ol className="streak-week" aria-hidden>
                {["S", "M", "T", "W", "T", "F", "S"].map((d, i) => (
                  <li key={i} style={{ "--i": i } as CSSProperties}><span className="streak-dot" /><span className="streak-day">{d}</span></li>
                ))}
              </ol>
              <div className="streak-chapter">
                <p className="small"><span lang="hi">{verse?.chapter_title_hi ?? "पञ्चनिदानलक्षणम्"}</span></p>
                <div className="progress-track"><div className="progress-fill streak-fill" /></div>
              </div>
              <span className="story-tag streak-tag"><Bi hi="उदाहरण" en="Example" /></span>
            </div>
          </div>
        </div>
      </div>

      {/* ---------- the steps that scroll past it ---------- */}
      <ol className="story-steps">
        <Step scene={1}>
          <p className="eyebrow"><span lang="sa">ताडपत्र</span> · Tāḍapatra</p>
          <h3><Bi hi="हर ग्रन्थ एक पत्ते से शुरू होता है" en="Every text begins as a leaf" /></h3>
          <p>
            <Bi
              hi="सदियों तक आयुर्वेद ताड़पत्रों पर लिखा गया, और पत्ते एक डोरी से बँधे — एक कोश। आप्तकोश वही रूप रखता है: एक पत्ता, एक श्लोक, ध्यान से पढ़ा गया।"
              en="For centuries Ayurveda was written on palm leaves, tied together with a cord into a bundle, a kosha. AaptaKosha keeps that shape: one leaf, one verse, read with care."
            />
          </p>
        </Step>
        <Step scene={2}>
          {/* Count and names come from the library (registry), so they always match /samhita. */}
          <p className="eyebrow"><Bi hi={`${countWord(shelf.length, "hi")} ग्रन्थ`} en={`${countWord(shelf.length, "en")} classical texts`} /></p>
          <h3><Bi hi="हर ग्रन्थ का अपना रंग" en="Each text in its own colour" /></h3>
          <p>
            <Bi
              hi={`${libraryNames(shelf.map((s) => s.title), "hi")}। वही रंग पुस्तकालय, पाठक और आपकी प्रगति में साथ चलता है।`}
              en={`${libraryNames(shelf.map((s) => s.title), "en")}. The same colour follows you through the library, the reader and your progress.`}
            />
          </p>
          <Link href="/samhita" className="feature-link"><Bi hi="संहिता पुस्तकालय" en="Open the library" /> →</Link>
        </Step>
        {verse && (
          <>
            <Step scene={3} sub={1}>
              <p className="eyebrow"><Bi hi="एक श्लोक, चार परतें · 1/4" en="One shloka, four layers · 1/4" /></p>
              <h3><span lang="hi">श्लोक</span> · <Bi hi="मूल पाठ" en="The original" /></h3>
              <p><Bi hi="मूल संस्कृत, जैसा स्रोत संस्करण में है — बिना बदले।" en="The Sanskrit exactly as in the source edition, unchanged." /></p>
              <p className="muted small" lang="hi">{ref} · {verse.chapter_title_hi}</p>
            </Step>
            {verse.anuvad_hi && (
              <Step scene={3} sub={2}>
                <p className="eyebrow"><Bi hi="परत 2/4" en="Layer 2/4" /></p>
                <h3><span lang="hi">हिन्दी अनुवाद</span></h3>
                <p><Bi hi="सरल हिन्दी में अर्थ, श्लोक के ठीक नीचे।" en="The meaning in plain Hindi, right under the verse." /></p>
              </Step>
            )}
            {verse.vyakhya_hi && (
              <Step scene={3} sub={3}>
                <p className="eyebrow"><Bi hi="परत 3/4" en="Layer 3/4" /></p>
                <h3><span lang="hi">व्याख्या</span></h3>
                <p><Bi hi="श्लोक को अध्याय और परीक्षा से जोड़ने वाली व्याख्या।" en="An explanation that ties the verse to its chapter and to your exams." /></p>
              </Step>
            )}
            {tika && (
              <Step scene={3} sub={4}>
                <p className="eyebrow"><Bi hi="परत 4/4" en="Layer 4/4" /></p>
                <h3><span lang="hi">टीका</span></h3>
                <p>
                  <Bi
                    hi="टीका और अध्ययन-टिप्पणियाँ, लेखक के नाम के साथ। पाठक में अपनी गहराई एक बार चुनें — वह याद रहती है।"
                    en="Commentary and study notes, each with its author named. Pick your depth once in the reader and it stays."
                  />
                </p>
                <Link href={verseHref} className="feature-link"><Bi hi="यह अध्याय पढ़ें" en="Read this chapter" /> →</Link>
              </Step>
            )}
          </>
        )}
        <Step scene={4} sub={1}>
          <p className="eyebrow"><Bi hi="अभ्यास" en="Practise" /></p>
          <h3><Bi hi="फिर वही श्लोक आपको परखता है" en="Then the verse tests you" /></h3>
          <p>
            <Bi
              hi="इस अध्याय का टेस्ट इसी श्लोक पर प्रश्न पूछता है। सोचिए — कौन-सा अंग पञ्चनिदान में नहीं है?"
              en="The chapter test asks about this very verse. Think: which one is not part of the five?"
            />
          </p>
        </Step>
        <Step scene={4} sub={2}>
          <p className="eyebrow"><Bi hi="उत्तर और पुनरावृत्ति" en="Answer, then revise" /></p>
          <h3><Bi hi="उत्तर श्लोक की ओर लौटता है" en="The answer points back to the verse" /></h3>
          <p>
            <Bi
              hi="व्याख्या बताती है कि उत्तर किस श्लोक से है। फ्लैशकार्ड तथ्य को ठीक भूलने से पहले वापस लाते हैं; श्लोक-कार्ड रोडमैप पर अगले हैं।"
              en="The explanation names the verse the answer comes from. Flashcards bring facts back just before you'd forget them; shloka cards are next on the roadmap."
            />
          </p>
          {mcq && <Link href={mcq.href} className="feature-link"><Bi hi="यह टेस्ट आज़माएँ" en="Try this chapter test" /> →</Link>}
        </Step>
        <Step scene={5}>
          <p className="eyebrow"><Bi hi="स्मरण" en="Remember" /></p>
          <h3><Bi hi="थोड़ा-थोड़ा, हर दिन" en="A little, every day" /></h3>
          <p>
            <Bi
              hi="रोज़ थोड़ा पढ़ें। आपकी लगातार पढ़ाई और अध्याय-प्रगति इसी डिवाइस पर सहेजी जाती है, और साइन-इन करने पर फ़ोन और वेब में सिंक होती है।"
              en="Read a little each day. Your streak and chapter progress are saved on this device, and sync across phone and web when you sign in."
            />
          </p>
        </Step>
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
      links: counts.years.map((y) => ({ href: `/curriculum#year-${y.year}`, label: { hi: `${y.year} प्रोफ़ · ${y.subjects} विषय`, en: `${ordinal(y.year)} Prof · ${y.subjects} subjects` } })),
    },
    {
      icon: "timer",
      tone: "tone-sindoor",
      title: { hi: "परीक्षा · AIAPGET", en: "Exams · AIAPGET" },
      line: { hi: `${n(counts.pyqQuestions)} पिछले वर्षों के प्रश्न (NTA उत्तर-कुंजी सहित) और समयबद्ध मॉक टेस्ट`, en: `${n(counts.pyqQuestions)} previous-year questions with NTA's answer keys, and a timed mock test` },
      href: "/practice#aiapget-pyq",
      links: [
        { href: "/practice#aiapget-pyq", label: { hi: "AIAPGET PYQ", en: "AIAPGET PYQ" } },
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

export function StoryCta() {
  return (
    <section className="story-cta" aria-labelledby="h-cta">
      <KoshaMark size={56} className="cta-mark" />
      <h2 id="h-cta" className="band-title"><Bi hi="एक पत्ते से शुरू करें" en="Begin with one leaf" /></h2>
      <p className="muted"><Bi hi="साइन-इन ज़रूरी नहीं। आज का श्लोक पढ़ें, कुछ MCQ करें, और कल फिर आएँ।" en="No sign-in needed. Read today's shloka, try a few MCQs, come back tomorrow." /></p>
      <div className="cta-row cta-center">
        <Link href="/samhita" className="btn btn-large"><Bi hi="पढ़ना शुरू करें" en="Start reading" /></Link>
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
