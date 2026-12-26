/** Upcoming features shown on the website (landing, /roadmap) and the Android app (Me → Roadmap). Keep it honest: no dates beyond those that are fixed, and nothing under a status the code does not support. */
export type RoadmapStatus = "shipped" | "in_progress" | "next" | "planned";

export type RoadmapItem = {
  id: string;
  status: RoadmapStatus;
  title: { hi: string; en: string };
  line: { hi: string; en: string };
  when?: { hi: string; en: string };
};

export const ROADMAP_STATUS_LABEL: Record<RoadmapStatus, { hi: string; en: string }> = {
  shipped: { hi: "उपलब्ध", en: "Shipped" },
  in_progress: { hi: "काम जारी", en: "In progress" },
  next: { hi: "अगला", en: "Next" },
  planned: { hi: "योजना में", en: "Planned" },
};

export const ROADMAP: RoadmapItem[] = [
  // ---------------------------------------------------------------- shipped
  {
    id: "verse-source",
    status: "shipped",
    title: { hi: "हर उत्तर के नीचे मूल श्लोक", en: "Source verse under every answer" },
    line: {
      hi: "अभ्यास में व्याख्या अपना मूल श्लोक दिखाती है — श्लोक-संख्या, संस्कृत और हिन्दी अनुवाद, उत्तर के ठीक नीचे।",
      en: "In practice, an explanation shows the verse it comes from: its number, the Sanskrit and the Hindi anuvad, right under the answer.",
    },
  },
  {
    id: "reminders",
    status: "shipped",
    title: { hi: "अध्ययन रिमाइंडर", en: "Study reminders" },
    line: {
      hi: "तीन रिमाइंडर, हर एक का अपना समय: हर सुबह आज का श्लोक, शाम को बकाया फ़्लैशकार्ड, और रात को लगातार दिनों की याद — केवल उन दिनों जब अभी पढ़ाई नहीं हुई। हर समय सेटिंग्स में बदल सकते हैं।",
      en: "Three reminders, each at its own time: today's shloka every morning, flashcards due in the early evening, and a streak nudge at night only on days you haven't studied. Every time can be changed in settings.",
    },
  },
  // ------------------------------------------------------------ in progress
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
    id: "onboarding",
    status: "in_progress",
    title: { hi: "वर्ष / प्रोफ़ चुनें", en: "Year / prof picker onboarding" },
    line: { hi: "प्रथम, द्वितीय या तृतीय प्रोफ़ चुनें — आपके विषय और संहिता-अध्याय पहले दिखेंगे।", en: "Pick 1st, 2nd or 3rd prof and see your own subjects and Samhita chapters first." },
  },
  {
    id: "exam-countdown",
    status: "in_progress",
    title: { hi: "परीक्षा उलटी गिनती और गति", en: "Exam countdown and pacing" },
    line: { hi: "परीक्षा की तारीख़ दें — रोज़ का लक्ष्य और ‘समय पर / पीछे’ का शांत संकेत मिलेगा।", en: "Set your exam date and get a daily target with a calm 'on pace / behind' note." },
  },
  {
    id: "weekly",
    status: "in_progress",
    title: { hi: "साप्ताहिक प्रगति सारांश", en: "Weekly progress summary" },
    line: { hi: "हर रविवार: कितने श्लोक, कितने MCQ, और किस विषय में सुधार हुआ।", en: "Every Sunday: shlokas read, MCQs done and where your accuracy improved." },
  },
  // ------------------------------------------------------------------- next
  {
    id: "verse-mcq",
    status: "next",
    title: { hi: "हर श्लोक पर उसके MCQ", en: "MCQs under every verse" },
    line: { hi: "हर श्लोक पर दिखेगा कि कौन-से MCQ उसे परखते हैं, ताकि पढ़ना और अभ्यास एक-दूसरे से जुड़ें।", en: "Every verse shows the MCQs that test it, so reading and practice point at each other." },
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
  // ---------------------------------------------------------------- planned
  {
    id: "offline",
    status: "planned",
    title: { hi: "वेबसाइट पर ऑफ़लाइन पढ़ना", en: "Offline reading on the web" },
    line: {
      hi: "Android ऐप पूरी तरह ऑफ़लाइन पढ़ता है — सारी सामग्री ऐप के अंदर है। वेबसाइट को हर पन्ने के लिए नेटवर्क चाहिए; यही अंतर बाकी है।",
      en: "The Android app already reads fully offline: all content ships inside it. The website still needs a network for every page, and that is the gap.",
    },
  },
  {
    id: "audio",
    status: "planned",
    title: { hi: "श्लोक-पाठ ऑडियो", en: "Audio recitation" },
    line: { hi: "हर श्लोक का शुद्ध उच्चारण सुनें, चलती पंक्ति हाइलाइट के साथ।", en: "Hear each shloka recited, with the current line highlighted." },
  },
];
