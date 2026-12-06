import Link from "next/link";
import { Bi } from "@/components/bi";
import { DailyShloka, type DailyItem } from "@/components/daily-shloka";
import { HomeGate } from "@/components/home-gate";
import { HomeStatus } from "@/components/home-status";
import { Icon, type IconName } from "@/components/icons";
import { T } from "@/components/providers";
import { RoadmapCards } from "@/components/roadmap-cards";
import { SamhitaShelf } from "@/components/samhita-shelf";
import { content, registry, titleOf } from "@/lib/content";
import { ROADMAP } from "@/lib/roadmap";

type Duo = { hi: string; en: string };

const FEATURES: { icon: IconName; tone: string; title: Duo; text: Duo; href: string; cta: Duo }[] = [
  {
    icon: "samhita",
    tone: "tone-neem",
    title: { hi: "पढ़ें", en: "Read" },
    text: { hi: "श्लोक, हिन्दी अनुवाद, व्याख्या और टीका — एक ताड़पत्र-जैसे पाठक में, अपनी गहराई चुनकर।", en: "Shloka, Hindi anuvad, vyakhya and tika in a manuscript-style reader. Pick your depth once." },
    href: "/samhita",
    cta: { hi: "संहिता खोलें", en: "Open the Samhitas" },
  },
  {
    icon: "practice",
    tone: "tone-nila",
    title: { hi: "अभ्यास करें", en: "Practise" },
    text: { hi: "विषयवार MCQ, AIAPGET के पिछले वर्षों के प्रश्न (NTA उत्तर-कुंजी सहित) और समयबद्ध मॉक टेस्ट।", en: "Subject-wise MCQs, AIAPGET previous-year questions with NTA's answer keys, and a timed mock test." },
    href: "/practice",
    cta: { hi: "MCQ शुरू करें", en: "Start MCQs" },
  },
  {
    icon: "revise",
    tone: "tone-haridra",
    title: { hi: "याद रखें", en: "Remember" },
    text: { hi: "स्पेस्ड-रिपीटिशन फ्लैशकार्ड — सही समय पर दोहराएँ, ताकि श्लोक परीक्षा तक याद रहें।", en: "Spaced-repetition flashcards bring each card back just before you'd forget it." },
    href: "/flashcards",
    cta: { hi: "दोहराना शुरू करें", en: "Start revising" },
  },
];

const WHY: { icon: IconName; title: Duo; text: Duo }[] = [
  { icon: "heart", title: { hi: "निःशुल्क", en: "Free" }, text: { hi: "कोई सिक्के, वॉलेट या पेवॉल नहीं। पढ़ना और अभ्यास — सब मुफ़्त।", en: "No coins, wallets or paywalls. Reading and practice are free." } },
  { icon: "leaf", title: { hi: "विज्ञापन-रहित", en: "Ad-free" }, text: { hi: "श्लोक के बीच कोई विज्ञापन नहीं। सिर्फ़ आप और पाठ।", en: "No ads between verses. Just you and the text." } },
  { icon: "offline", title: { hi: "कमज़ोर नेटवर्क पर भी", en: "Works offline-first" }, text: { hi: "प्रगति पहले आपके डिवाइस पर सहेजी जाती है; पूरे स्थान के ऑफ़लाइन डाउनलोड आ रहे हैं।", en: "Progress is saved on your device first; full Sthana downloads are on the way." } },
  { icon: "translate", title: { hi: "हिन्दी अनुवाद", en: "Hindi anuvad" }, text: { hi: "हर श्लोक के साथ सरल हिन्दी अनुवाद और व्याख्या — हिन्दी या English इंटरफ़ेस।", en: "Plain Hindi anuvad and vyakhya with each shloka, in a Hindi or English interface." } },
];

const FAQ: { q: Duo; a: Duo }[] = [
  {
    q: { hi: "क्या आप्तकोश सच में मुफ़्त है?", en: "Is AaptaKosha really free?" },
    a: { hi: "हाँ। पढ़ना, MCQ, फ्लैशकार्ड और प्रगति — सब मुफ़्त और विज्ञापन-रहित है।", en: "Yes. Reading, MCQs, flashcards and progress are free and ad-free." },
  },
  {
    q: { hi: "क्या खाता बनाना ज़रूरी है?", en: "Do I need an account?" },
    a: { hi: "नहीं। बिना साइन-इन पढ़ें और अभ्यास करें; प्रगति इसी डिवाइस पर रहती है। साइन-इन करने पर यह फ़ोन और वेब में सिंक होती है।", en: "No. Read and practise without signing in; progress stays on this device. Sign in to sync it across phone and web." },
  },
  {
    q: { hi: "कौन-सी संहिताएँ उपलब्ध हैं?", en: "Which Samhitas are included?" },
    a: { hi: "चरक, सुश्रुत, अष्टाङ्गहृदय, माधवनिदान और शार्ङ्गधर — अध्याय लगातार जोड़े जा रहे हैं। हर अध्याय पर उसकी पूर्णता (पूर्ण / आंशिक / रूपरेखा) दिखती है।", en: "Charaka, Sushruta, Ashtanga Hridaya, Madhava Nidana and Sharangadhara. Chapters are added steadily, and each shows whether it is full, partial or an outline." },
  },
  {
    q: { hi: "अनुवाद कितना विश्वसनीय है?", en: "How reliable is the Hindi anuvad?" },
    a: { hi: "स्रोत संस्करण हर अध्याय में दिए गए हैं। कुछ अनुवाद समीक्षा-अधीन चिह्नित हैं — कोई त्रुटि दिखे तो श्लोक के नीचे ‘त्रुटि बताएँ’ दबाएँ।", en: "Source editions are cited on every chapter. Some anuvad is marked as pending review; if you spot a mistake, tap 'Report a mistake' under the verse." },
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

export default async function HomePage() {
  const items = await dailyItems();
  const curricula = await content.getMany("curriculum");
  const titles = Object.fromEntries(registry.entries.filter((e) => e.kind === "samhita_chapter").map((e) => [e.content_id, titleOf(e)]));
  const years = [...curricula].sort((a, b) => a.year - b.year);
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
              hi="चरक से शार्ङ्गधर तक — हिन्दी अनुवाद, MCQ और स्मार्ट पुनरावृत्ति के साथ, NCISM बी.ए.एम.एस. पाठ्यक्रम पर आधारित। निःशुल्क।"
              en="Charaka to Sharangadhara, with Hindi anuvad, MCQs and smart revision, built on the NCISM BAMS syllabus. Free."
            />
          </p>
          <div className="cta-row">
            <Link href="/samhita" className="btn btn-large"><Bi hi="पढ़ना शुरू करें" en="Start reading" /></Link>
            <Link href="/practice" className="btn btn-large btn-ghost"><Bi hi="MCQ आज़माएँ" en="Try MCQs" /></Link>
          </div>
          <p className="muted small"><Bi hi="साइन-इन ज़रूरी नहीं · विज्ञापन-रहित" en="No sign-in needed · Ad-free" /></p>
        </div>
        <div className="hero-leaf">{shloka}</div>
      </section>

      <section className="band" aria-labelledby="h-features">
        <h2 id="h-features" className="band-title"><Bi hi="पठन · अभ्यास · स्मरण" en="Read · Practise · Remember" /> <span className="band-sub"><Bi hi="Read · Practise · Remember" en="पठन · अभ्यास · स्मरण" /></span></h2>
        <ul className="feature-strip">
          {FEATURES.map((f) => (
            <li key={f.href} className={`feature ${f.tone}`}>
              <span className="feature-icon"><Icon name={f.icon} size={26} /></span>
              <h3><Bi hi={f.title.hi} en={f.title.en} /></h3>
              <p><Bi hi={f.text.hi} en={f.text.en} /></p>
              <Link href={f.href} className="feature-link"><Bi hi={f.cta.hi} en={f.cta.en} /> →</Link>
            </li>
          ))}
        </ul>
      </section>

      <section className="band" aria-labelledby="h-shelf">
        <h2 id="h-shelf" className="band-title"><Bi hi="संहिता शेल्फ़" en="The Samhita shelf" /></h2>
        <p className="muted"><Bi hi="हर संहिता का अपना रंग — पुस्तकालय, पाठक और प्रगति में एक जैसा।" en="Each Samhita has its own colour, the same in the library, the reader and your progress." /></p>
        <SamhitaShelf />
      </section>

      <section className="band" aria-labelledby="h-year">
        <h2 id="h-year" className="band-title"><Bi hi="आप किस वर्ष में हैं?" en="Which year are you in?" /></h2>
        <ul className="year-grid">
          {years.map((c) => (
            <li key={c.content_id}>
              <Link href={`/curriculum#year-${c.year}`} className={`year-card year-${c.year}`}>
                <span className="year-no" aria-hidden>{c.year}</span>
                <span className="year-name"><Bi hi={c.title_hi} en={c.title_en} /></span>
                <span className="year-en"><Bi hi={c.title_en} en={c.title_hi} /></span>
                <span className="year-subjects">{c.subjects.length} <Bi hi="विषय" en="subjects" /></span>
              </Link>
            </li>
          ))}
        </ul>
      </section>

      <section className="band" aria-labelledby="h-why">
        <h2 id="h-why" className="band-title"><Bi hi="आप्तकोश क्यों?" en="Why AaptaKosha?" /></h2>
        <ul className="why-grid">
          {WHY.map((w) => (
            <li key={w.title.en} className="why">
              <span className="why-icon"><Icon name={w.icon} size={22} /></span>
              <h3><Bi hi={w.title.hi} en={w.title.en} /></h3>
              <p><Bi hi={w.text.hi} en={w.text.en} /></p>
            </li>
          ))}
        </ul>
      </section>

      <section className="band" aria-labelledby="h-roadmap">
        <div className="band-head">
          <h2 id="h-roadmap" className="band-title"><Bi hi="जल्द आ रहा है" en="Coming soon" /></h2>
          <Link href="/roadmap" className="feature-link"><Bi hi="पूरा रोडमैप" en="Full roadmap" /> →</Link>
        </div>
        <RoadmapCards items={ROADMAP.filter((r) => r.status !== "planned")} />
      </section>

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
