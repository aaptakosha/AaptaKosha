import Link from "next/link";
import { Bi } from "@/components/bi";
import { DailyShloka, type DailyItem } from "@/components/daily-shloka";
import { HomeGate } from "@/components/home-gate";
import { HomeStatus } from "@/components/home-status";
import { ExploreGrid, LandingStory, libraryNames, StoryCta, type ExploreCounts, type StoryMcq, type StoryShelf, type StoryVerse } from "@/components/landing-story";
import { Icon, type IconName } from "@/components/icons";
import { T } from "@/components/providers";
import { SamhitaShelf } from "@/components/samhita-shelf";
import { content, registry, titleOf } from "@/lib/content";
import { flashcardTotal, isPyqEntry } from "@aaptakosha/core";

type Duo = { hi: string; en: string };

// Texts named in the FAQ come from the library (registry), so they match /samhita.
const LIBRARY_TITLES = content.samhitaLibrary().map((g) => g.title);

const FAQ: { q: Duo; a: Duo }[] = [
  {
    q: { hi: "क्या खाता बनाना ज़रूरी है?", en: "Do I need an account?" },
    a: { hi: "नहीं। बिना साइन-इन पढ़ें और अभ्यास करें; प्रगति इसी डिवाइस पर रहती है। साइन-इन करने पर यह फ़ोन और वेब में सिंक होती है।", en: "No. Read and practise without signing in; progress stays on this device. Sign in to sync it across phone and web." },
  },
  {
    q: { hi: "कौन-से ग्रन्थ उपलब्ध हैं?", en: "Which texts are included?" },
    a: { hi: `${libraryNames(LIBRARY_TITLES, "hi")} — अध्याय लगातार जोड़े जा रहे हैं। हर अध्याय पर उसकी पूर्णता (पूर्ण / आंशिक / रूपरेखा) दिखती है।`, en: `${libraryNames(LIBRARY_TITLES, "en")}. Chapters are added steadily, and each shows whether it is full, partial or an outline.` },
  },
  {
    q: { hi: "अनुवाद कितना विश्वसनीय है?", en: "How reliable is the Hindi anuvad?" },
    a: { hi: "स्रोत संस्करण हर अध्याय में दिए गए हैं। कुछ अनुवाद समीक्षा-अधीन चिह्नित हैं — कोई त्रुटि दिखे तो श्लोक के पास ⋯ मेनू में ‘त्रुटि बताएँ’ चुनें।", en: "Source editions are cited on every chapter. Some anuvad is marked as pending review; if you spot a mistake, open the ⋯ menu beside the verse and choose 'Report a mistake'." },
  },
  {
    q: { hi: "क्या यह NCISM पाठ्यक्रम के अनुसार है?", en: "Does it follow the NCISM syllabus?" },
    a: { hi: "हाँ। प्रथम, द्वितीय और तृतीय प्रोफ़ के विषय NCISM BAMS पाठ्यक्रम के अनुसार व्यवस्थित हैं, और संबंधित अध्यायों से जुड़े हैं।", en: "Yes. 1st, 2nd and 3rd prof subjects follow the NCISM BAMS syllabus and link to the matching chapters." },
  },
  {
    q: { hi: "Android ऐप कब आएगा?", en: "When is the Android app coming?" },
    a: { hi: "क्लोज़्ड टेस्टिंग दिसम्बर 2026 में, और Google Play पर लॉन्च 1 जनवरी 2027 को।", en: "Closed testing runs in December 2026, with the Google Play launch on 1 January 2027." },
  },
  {
    q: { hi: "क्या मैं इसके योग स्वयं पर प्रयोग कर सकता हूँ?", en: "Can I use the formulations for self-treatment?" },
    a: { hi: "नहीं। सामग्री केवल शैक्षणिक अध्ययन के लिए है; यह चिकित्सकीय परामर्श नहीं है।", en: "No. The material is for academic study only; it is not medical advice." },
  },
];

async function dailyItems(): Promise<DailyItem[]> {
  const set = await content.dailySet();
  const items: DailyItem[] = [];
  for (const it of set.items) {
    const found = await content.verse(it.chapter_id, it.verse_id);
    if (!found) continue;
    items.push({
      chapter_id: it.chapter_id,
      verse_id: it.verse_id,
      chapter_title: `${found.chapter.text_title_hi} · ${found.chapter.title_hi}`,
      label: found.verse.label,
      sanskrit: found.verse.sanskrit,
      anuvad_hi: found.verse.anuvad_hi,
    });
  }
  return items;
}

/** The verse the landing story builds layer by layer, and the chapter test that asks about it. Text is used as stored. */
const STORY_CHAPTER = "madhava.nidana.01";
const STORY_VERSE = "madhava.nidana.01.04";
const STORY_TEST = "madhava.nidana.01-02.revision";

async function storyData(years: { year: number; title_hi: string; title_en: string; subjects: unknown[] }[]): Promise<{
  verse?: StoryVerse;
  mcq?: StoryMcq;
  shelf: StoryShelf;
  counts: ExploreCounts;
}> {
  const found = await content.verse(STORY_CHAPTER, STORY_VERSE);
  const verse: StoryVerse | undefined = found && {
    chapter_id: found.chapter.content_id,
    verse_id: found.verse.verse_id,
    label: found.verse.label,
    chapter_no: found.chapter.chapter_no,
    text_title_hi: found.chapter.text_title_hi,
    chapter_title_hi: found.chapter.title_hi,
    chapter_title_en: found.chapter.title_en,
    sanskrit: found.verse.sanskrit,
    anuvad_hi: found.verse.anuvad_hi,
    vyakhya_hi: found.verse.vyakhya_hi,
    tika: (found.verse.tika ?? []).map((t) => ({ label_hi: t.label_hi, author: t.author, text_hi: t.text_hi })),
  };
  let mcq: StoryMcq | undefined;
  if (content.has(STORY_TEST)) {
    const test = await content.get(STORY_TEST, "assessment");
    const q = test.questions.find((x) => x.refs?.includes(STORY_VERSE));
    if (q) {
      mcq = {
        href: `/practice/${test.content_id}`,
        prompt_hi: q.prompt_hi,
        options: q.options.map((o) => ({ id: o.option_id, text_hi: o.text_hi })),
        correct: q.correct_option_ids,
        explanation_hi: q.explanation_hi,
      };
    }
  }
  const library = content.samhitaLibrary();
  const assessments = content.list("assessment");
  const sum = (xs: { question_count?: number; card_count?: number }[], k: "question_count" | "card_count") => xs.reduce((a, e) => a + (e[k] ?? 0), 0);
  const dravyaSets = await content.getMany("dravya_set");
  return {
    verse,
    mcq,
    shelf: library.map((g) => ({ text_id: g.text_id, title: g.title, chapters: g.chapters.length })),
    counts: {
      texts: library.length,
      chapters: library.reduce((a, g) => a + g.chapters.length, 0),
      years: years.map((y) => ({ year: y.year, hi: y.title_hi, en: y.title_en, subjects: y.subjects.length })),
      questions: sum(assessments, "question_count"),
      pyqQuestions: sum(assessments.filter(isPyqEntry), "question_count"),
      // Same function as /flashcards, so authored decks + dravya cards are counted alike.
      cards: flashcardTotal(await content.decks(), dravyaSets),
      dravya: dravyaSets.reduce((a, s) => a + s.items.length, 0),
    },
  };
}

export default async function HomePage() {
  const items = await dailyItems();
  const curricula = await content.getMany("curriculum");
  const titles = Object.fromEntries(registry.entries.filter((e) => e.kind === "samhita_chapter").map((e) => [e.content_id, titleOf(e)]));
  const years = [...curricula].sort((a, b) => a.year - b.year);
  const story = await storyData(years);
  const shloka = <DailyShloka items={items} />;

  const landing = (
    <div className="landing">
      <section className="hero-split">
        <div className="hero-copy">
          <p className="eyebrow"><Bi hi="बी.ए.एम.एस. विद्यार्थियों के लिए" en="For BAMS students" /></p>
          <h1 className="hero-title">
            <Bi
              hi={<>हर दिन एक श्लोक। <span className="hero-accent">हर श्लोक याद।</span></>}
              en={<>One shloka a day. <span className="hero-accent">Remembered for good.</span></>}
            />
          </h1>
          <p className="hero-en"><Bi hi="One shloka a day. Remembered for good." en="हर दिन एक श्लोक। हर श्लोक याद।" /></p>
          <p className="hero-sub">
            <Bi
              hi="चरक से शार्ङ्गधर तक — हिन्दी अनुवाद, MCQ और स्मार्ट पुनरावृत्ति के साथ, NCISM बी.ए.एम.एस. पाठ्यक्रम पर आधारित।"
              en="Charaka to Sharangadhara, with Hindi anuvad, MCQs and smart revision, built on the NCISM BAMS syllabus."
            />
          </p>
          <div className="cta-row">
            <Link href="/samhita" className="btn btn-large"><Bi hi="पढ़ना शुरू करें" en="Start reading" /></Link>
            <Link href="/practice" className="btn btn-large btn-ghost"><Bi hi="MCQ आज़माएँ" en="Try MCQs" /></Link>
          </div>
          <p className="muted small"><Bi hi="साइन-इन ज़रूरी नहीं" en="No sign-in needed" /></p>
          <a href="#h-story" className="scroll-cue"><Bi hi="देखें, एक श्लोक आपका कैसे बनता है" en="See how a shloka becomes yours" /> <span aria-hidden>↓</span></a>
        </div>
        <div className="hero-leaf">{shloka}</div>
      </section>

      <LandingStory verse={story.verse} mcq={story.mcq} shelf={story.shelf} />

      <ExploreGrid counts={story.counts} />

      <StoryCta />

      <section className="band" aria-labelledby="h-faq">
        <h2 id="h-faq" className="band-title"><Bi hi="अक्सर पूछे जाने वाले प्रश्न" en="Frequently asked questions" /></h2>
        <div className="faq">
          {FAQ.map((f) => (
            <details key={f.q.en}>
              <summary><Bi hi={f.q.hi} en={f.q.en} /></summary>
              <p><Bi hi={f.a.hi} en={f.a.en} /></p>
            </details>
          ))}
        </div>
      </section>
    </div>
  );

  const quick: { href: string; icon: IconName; tone: string; label: Duo }[] = [
    { href: "/practice", icon: "practice", tone: "tone-nila", label: { hi: "MCQ अभ्यास", en: "Practise MCQs" } },
    { href: "/flashcards", icon: "revise", tone: "tone-haridra", label: { hi: "फ्लैशकार्ड दोहराएँ", en: "Revise flashcards" } },
    { href: "/mock", icon: "timer", tone: "tone-sindoor", label: { hi: "मॉक टेस्ट", en: "Mock test" } },
    { href: "/dravya", icon: "leaf", tone: "tone-neem", label: { hi: "द्रव्य कार्ड", en: "Dravya cards" } },
    { href: "/curriculum", icon: "curriculum", tone: "tone-plum", label: { hi: "पाठ्यक्रम", en: "Curriculum" } },
    { href: "/progress", icon: "me", tone: "tone-ochre", label: { hi: "मेरी प्रगति", en: "My progress" } },
  ];

  const today = (
    <div className="stack today">
      <header className="today-head">
        <p className="eyebrow"><Bi hi="आज" en="Today" /></p>
        <h1><T k="app_name" /></h1>
        <p className="muted"><Bi hi="आज का एक श्लोक, कुछ MCQ और बकाया कार्ड — बस इतना।" en="One shloka, a few MCQs and your due cards. That's today." /></p>
      </header>
      {shloka}
      <HomeStatus titles={titles} />
      <section aria-label="Quick actions">
        <ul className="quick-grid">
          {quick.map((q) => (
            <li key={q.href}>
              <Link href={q.href} className={`quick ${q.tone}`}>
                <span className="feature-icon"><Icon name={q.icon} size={22} /></span>
                <span><Bi hi={q.label.hi} en={q.label.en} /></span>
              </Link>
            </li>
          ))}
        </ul>
      </section>
      <section>
        <h2 className="section-title"><T k="samhita_library" /></h2>
        <SamhitaShelf />
      </section>
    </div>
  );

  return <HomeGate landing={landing} today={today} />;
}
