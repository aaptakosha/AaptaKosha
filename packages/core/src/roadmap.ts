/** Upcoming features shown on the website (landing, /roadmap) and the Android app (Me → Roadmap). Keep it honest: no dates beyond those that are fixed. */
export type RoadmapStatus = "in_progress" | "next" | "planned";

export type RoadmapItem = {
  id: string;
  status: RoadmapStatus;
  title: { hi: string; en: string };
  line: { hi: string; en: string };
  when?: { hi: string; en: string };
};

export const ROADMAP_STATUS_LABEL: Record<RoadmapStatus, { hi: string; en: string }> = {
  in_progress: { hi: "काम जारी", en: "In progress" },
  next: { hi: "अगला", en: "Next" },
  planned: { hi: "योजना में", en: "Planned" },
};

export const ROADMAP: RoadmapItem[] = [
  {
    id: "android",
    status: "in_progress",
    title: { hi: "Google Play पर Android ऐप", en: "Android app on Google Play" },
    line: { hi: "वही पाठ, अभ्यास और प्रगति — फ़ोन पर, ऑफ़लाइन-प्रथम।", en: "The same reader, practice and progress on your phone, offline-first." },
    when: { hi: "क्लोज़्ड टेस्टिंग दिसम्बर 2026 · लॉन्च 1 जनवरी 2027", en: "Closed testing Dec 2026 · launch 1 Jan 2027" },
  },
  {
    id: "night-theme",
    status: "in_progress",
    title: { hi: "रात्रि / डार्क थीम", en: "Dark / night reading theme" },
    line: { hi: "रात में आँखों पर हल्का। पाठक में रात्रि-पृष्ठ पहले से उपलब्ध है; पूरी साइट के लिए आ रहा है।", en: "Easy on the eyes at night. The reader already has a night paper tint; the whole site is next." },
  },
  {
    id: "verse-mcq",
    status: "next",
    title: { hi: "श्लोक से जुड़े MCQ", en: "Verse-linked MCQs" },
    line: { hi: "हर उत्तर की व्याख्या मूल श्लोक खोलेगी, और हर श्लोक पर दिखेगा कि कौन-से MCQ उसे परखते हैं।", en: "Every explanation opens its source verse, and every verse shows the MCQs that test it." },
  },
  {
    id: "onboarding",
    status: "next",
    title: { hi: "वर्ष / प्रोफ़ चुनें", en: "Year / prof picker onboarding" },
    line: { hi: "प्रथम, द्वितीय या तृतीय प्रोफ़ चुनें — आपके विषय और संहिता-अध्याय पहले दिखेंगे।", en: "Pick 1st, 2nd or 3rd prof and see your own subjects and Samhita chapters first." },
  },
  {
    id: "fsrs",
    status: "next",
    title: { hi: "FSRS स्मार्ट पुनरावृत्ति", en: "FSRS smart revision" },
    line: { hi: "श्लोक, छूटे MCQ और द्रव्य — सब एक ही वैज्ञानिक पुनरावृत्ति-क्रम में, कल का अनुमान सहित।", en: "Shlokas, missed MCQs and dravya in one spaced-repetition queue, with an honest forecast for tomorrow." },
  },
  {
    id: "challenge",
    status: "next",
    title: { hi: "60-सेकंड श्लोक चुनौती", en: "60-second shloka challenge" },
    line: { hi: "आज का श्लोक, उसका अर्थ और 3 प्रश्न — परिणाम WhatsApp पर ताड़पत्र कार्ड के रूप में भेजें।", en: "Today's shloka, its meaning and 3 questions, with a palm-leaf result card to share on WhatsApp." },
  },
  {
    id: "exam-countdown",
    status: "planned",
    title: { hi: "परीक्षा उलटी गिनती और गति", en: "Exam countdown and pacing" },
    line: { hi: "परीक्षा की तारीख़ दें — रोज़ का लक्ष्य और ‘समय पर / पीछे’ का शांत संकेत मिलेगा।", en: "Set your exam date and get a daily target with a calm 'on pace / behind' note." },
  },
  {
    id: "offline",
    status: "planned",
    title: { hi: "ऑफ़लाइन स्थान डाउनलोड", en: "Offline Sthana downloads" },
    line: { hi: "पूरा स्थान एक बार डाउनलोड करें, फिर बिना नेटवर्क पढ़ें।", en: "Download a whole Sthana once and read it with no network." },
  },
  {
    id: "audio",
    status: "planned",
    title: { hi: "श्लोक-पाठ ऑडियो", en: "Audio recitation" },
    line: { hi: "हर श्लोक का शुद्ध उच्चारण सुनें, चलती पंक्ति हाइलाइट के साथ।", en: "Hear each shloka recited, with the current line highlighted." },
  },
  {
    id: "weekly",
    status: "planned",
    title: { hi: "साप्ताहिक प्रगति सारांश", en: "Weekly progress summary" },
    line: { hi: "हर रविवार: कितने श्लोक, कितने MCQ, और किस विषय में सुधार हुआ।", en: "Every Sunday: shlokas read, MCQs done and where your accuracy improved." },
  },
  {
    id: "reminders",
    status: "planned",
    title: { hi: "पुश रिमाइंडर", en: "Push reminders" },
    line: { hi: "दिन में अधिकतम एक, आपके चुने समय पर — ‘आज का श्लोक’ के साथ, बिना अपराध-बोध।", en: "At most one a day, at the time you choose, carrying today's shloka, never guilt." },
  },
];
