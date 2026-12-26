import type { Metadata } from "next";
import { Bi } from "@/components/bi";

export const metadata: Metadata = {
  title: "About",
  description:
    "What AaptaKosha is: notes for every NCISM subject and unit, the samhita library, practice with an answer and explanation on every item, and P-NET (AIAPGET) papers.",
  alternates: { canonical: "/about" },
};

/** The approved copy, one entry per point: the English is his words, the Hindi the same point in Hindi. */
const INTRO = {
  en: "AaptaKosha is a study library for the BAMS course, built by a second professional student at the All India Institute of Ayurveda, Goa.",
  hi: "आप्तकोश बी.ए.एम.एस. पाठ्यक्रम के लिए एक अध्ययन पुस्तकालय है, जिसे अखिल भारतीय आयुर्वेद संस्थान, गोवा में द्वितीय व्यावसायिक वर्ष के एक विद्यार्थी ने बनाया है।",
};

const IN_IT = [
  {
    en: "Notes for every subject and unit, mapped to the NCISM syllabus, with the topic explained in order.",
    hi: "हर विषय और हर इकाई के लिए नोट्स, NCISM पाठ्यक्रम से जुड़े हुए, जिनमें विषय को क्रम से समझाया गया है।",
  },
  {
    en: "The verses each chapter rests on, with पदच्छेद and the Hindi and English meaning.",
    hi: "हर अध्याय के आधारभूत श्लोक, पदच्छेद के साथ, और उनका हिन्दी तथा अंग्रेज़ी अर्थ।",
  },
  {
    en: "Tables that gather what has to be remembered, and the clinical and common-mistake points beside the text.",
    hi: "याद रखने योग्य बातों को समेटने वाली सारणियाँ, और पाठ के साथ-साथ चिकित्सकीय तथा सामान्य भूल के बिंदु।",
  },
  {
    en: "The samhita library, the classical texts chapter by chapter, so you can read the source rather than a summary.",
    hi: "संहिता पुस्तकालय, यानी शास्त्रीय ग्रंथ अध्याय-दर-अध्याय, ताकि आप सारांश के बजाय मूल पढ़ सकें।",
  },
  {
    en: "Practice for every unit: MCQs and written questions, with an answer and an explanation on every item.",
    hi: "हर इकाई के लिए अभ्यास: MCQ और लिखित प्रश्न, हर प्रश्न पर उत्तर और व्याख्या के साथ।",
  },
  {
    en: "P-NET (AIAPGET) papers, with the full paper timed.",
    hi: "P-NET (AIAPGET) के प्रश्नपत्र, पूरे प्रश्नपत्र के साथ समय-सीमा में।",
  },
];

const HONEST = [
  {
    en: "The library is being rebuilt subject by subject to one standard, and it is not finished.",
    hi: "पुस्तकालय को एक ही मानक पर, विषय-दर-विषय फिर से बनाया जा रहा है, और वह अभी पूरा नहीं हुआ है।",
  },
  {
    en: "Where a chapter has no classical source behind it, the chapter says so.",
    hi: "जिस अध्याय के पीछे कोई शास्त्रीय स्रोत नहीं है, वह अध्याय यह बताता है।",
  },
  {
    en: "Where a reading is uncertain, it says that too.",
    hi: "जहाँ कोई पाठ या अर्थ अनिश्चित है, वहाँ भी यह बताया जाता है।",
  },
  {
    en: "A study aid is only worth having if a student can check it.",
    hi: "कोई अध्ययन-सहायक तभी उपयोगी है जब विद्यार्थी उसे जाँच सके।",
  },
];

function Points({ items }: { items: { en: string; hi: string }[] }) {
  return (
    <ul className="about-points">
      {items.map((p) => (
        <li key={p.en}>
          <Bi hi={p.hi} en={p.en} />
        </li>
      ))}
    </ul>
  );
}

export default function AboutPage() {
  return (
    <div className="stack about-page">
      <header className="page-head">
        <h1>AaptaKosha</h1>
        <p className="lead muted">
          <Bi hi={INTRO.hi} en={INTRO.en} />
        </p>
      </header>

      <section aria-labelledby="about-in-it">
        <h2 id="about-in-it" className="band-title">
          <Bi hi="इसमें क्या है" en="What is in it" />
        </h2>
        <div className="card">
          <Points items={IN_IT} />
        </div>
      </section>

      <section aria-labelledby="about-honest">
        <h2 id="about-honest" className="band-title">
          <Bi hi="जिन बातों में हम ईमानदार हैं" en="What we are honest about" />
        </h2>
        <div className="card">
          <Points items={HONEST} />
        </div>
      </section>
    </div>
  );
}
