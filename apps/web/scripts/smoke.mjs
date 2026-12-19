// Page smoke test: starts the built site and checks key pages render.
// Run after `next build`: pnpm --filter @aaptakosha/web smoke
import { spawn } from "node:child_process";
import assert from "node:assert/strict";

const PORT = 3123;
const base = `http://127.0.0.1:${PORT}`;
const pages = [
  ["/", "हर दिन एक श्लोक"],
  ["/", "पञ्चनिदानलक्षणम्"],
  ["/", "how-grid"],
  ["/", "/curriculum/3"],
  // card IA phase 2: curriculum, practice, flashcards, notes
  ["/curriculum", "/curriculum/3"],
  ["/curriculum/3", "kcard-off"],
  ["/curriculum/1", "/curriculum/1/AyUG-KS"],
  ["/curriculum/1/AyUG-KS", "/curriculum/1/AyUG-KS/y1-ks-1"],
  ["/curriculum/1/AyUG-KS/y1-ks-1", "hub-tabs"],
  ["/practice", "/practice/samhita"],
  ["/practice/aiapget", "/practice/aiapget/2024"],
  ["/practice/aiapget/2024", "/practice/paper/aiapget-2024-ayurveda"],
  ["/practice/samhita/charaka", "/samhita/charaka/sutrasthana/1#practice"],
  ["/practice/subjects", "/practice/subject/AyUG-KS"],
  ["/notes", "/notes/AyUG-SA2"],
  ["/notes/AyUG-KS", "/study/note.kriya-sharir.01-sharir"],
  ["/flashcards", "flashcards"],
  ["/roadmap", "Android"],
  ["/samhita", "चरक"],
  ["/samhita", "/samhita/charaka"],
  // card IA (Dec 2026): text → sthana → chapter hub; the reader stays the Read tab
  ["/samhita/charaka", "/study/note.intro.charaka-samhita"],
  ["/samhita/charaka", "Agniveśa"],
  ["/samhita/charaka", "/samhita/charaka/sutrasthana"],
  ["/samhita/charaka/sutrasthana", "भेषजचतुष्क"],
  ["/samhita/charaka/sutrasthana", "/samhita/charaka/sutrasthana/13"],
  ["/samhita/charaka/sutrasthana/1", "/samhita/charaka.sutra.01"],
  ["/samhita/charaka/sutrasthana/1", "hub-tabs"],
  ["/samhita/charaka/sutrasthana/13", "/study/note.sa2.su13-sneha-adhyaya"],
  ["/samhita/charaka.sutra.01", "/samhita/charaka/sutrasthana/1#notes"],
  ["/samhita/charaka.sutra.01/2", "/samhita/charaka/sutrasthana/1#practice"],
  ["/samhita/madhava-nidana", "/samhita/madhava-nidana/annavaha"],
  ["/samhita/madhava-nidana/annavaha", "अतिसारनिदान"],
  ["/samhita/bhavaprakasha/purva", "/samhita/bhavaprakasha/purva/nighantu-1"],
  ["/samhita/bhavaprakasha/purva/nighantu-1", "/samhita/bhavaprakasha.nighantu.01"],
  ["/samhita/sushruta/uttaratantra", "kcard-off"],
  ["/samhita/sarangadhara/madhyama/1", "/practice/rb.bhaishajya-kalpana.set-1"],
  ["/samhita", "/study/note.intro.kashyapa-samhita"],
  ["/study/note.intro.charaka-samhita", "आयुर्वेददीपिका"],
  ["/samhita/charaka.sutra.06", "अनुवाद"],
  ["/samhita/charaka.sutra.06", "reader-toolbar"],
  ["/samhita/sarangadhara.madhyama.01", "पदच्छेद · अन्वय"],
  ["/study/note.rb.02-panchavidha-kashaya-swarasa", "SHLOKA"],
  ["/study/note.dg.06-virya-dvividha-ashtavidha", "च. सू. २६/६४"],
  ["/practice/dg.fundamentals.set-1", "द्रव्यगुण"],
  ["/samhita/sarangadhara.madhyama.02", "पदच्छेद · अन्वय"],
  ["/samhita/sarangadhara.madhyama.07", "पदच्छेद · अन्वय"],
  ["/samhita/sarangadhara.madhyama.06", "पदच्छेद · अन्वय"],
  ["/samhita/ashtanga.hridaya.sutra.05", "नारिकेलोदकं"],
  // टीकाएँ and पदच्छेद/अन्वय/शब्दार्थ load on demand from the chapter's static layer JSON (perf, Dec 2026)
  ["/samhita-layers/ashtanga.hridaya.sutra.07", "क्लिनिकल संकेत"],
  ["/samhita-layers/charaka.sutra.01", "\"v\""],
  // long chapters are split into parts; later parts are their own static pages
  ["/samhita/charaka.sutra.01/2", "part-nav"],
  ["/samhita/ashtanga.hridaya.sutra.06", "data-pages"],
  ["/samhita/charaka.sutra.01", "पदच्छेद · अन्वय"],
  ["/samhita/charaka.sutra.01/3", "विरेचन में प्रयोग करनी चाहिए"],
  ["/study/note.at.07-sarpa-visha-darvikara-mandali-rajimanta", "च. चि. २३/१२४–१२६"],
  ["/practice/at.agada-tantra.set-1", "अगद तन्त्र"],
  ["/study/note.at.19-vidhi-vaidyaka-intro-bns-bnss-bsa", "BNSS"],
  ["/study/note.dg.18-nmpb-ccras-api-gctm-pcimh", "PCIM&amp;H"],
  ["/study/note.roga-nidan.23-paper2-vyadhi-vigyan-overview", "मा. नि. १०/२"],
  ["/study/note.sw.17-primary-health-care", "च. सू. ९/३"],
  ["/study/note.rs.05-sandhi-sharira", "सु. शा. ५/२७"],
  ["/practice/rs.rachana-sharir.set-1", "रचना शारीर"],
  ["/study/note.kriya-sharir.19-cardiovascular-physiology-hridaya-rasa-samvahana", "च. वि. ५/७"],
  ["/practice/ks.reproductive-physiology-shukra-artava.set-1", "क्रिया शारीर"],
  ["/study/note.sa2.ni04-prameha-nidana", "च. नि. ४/३८–३९"],
  ["/practice/sa2.charaka-nidana.set-1", "निदानस्थान"],
  ["/study/note.sa2.sha04-mahati-garbhavakranti-masanumasika-vriddhi-sattva", "च. शा. ४/२४"],
  ["/study/note.sa2.in11-anujyotiya-kala-maryada-arishta-paribhasha", "च. इ. ११/२९"],
  ["/practice/sa2.sharirasthana.set-1", "शारीरस्थान"],
  ["/study/note.sa2.su13-sneha-adhyaya", "च. सू. १३/१३"],
  ["/study/note.sa2.su30-arthedashamahamuliya-adhyaya", "च. सू. ३०/२८"],
  ["/practice/sa2.charaka-sutra.set-2", "सूत्रस्थान २२–३०"],
  ["/study/note.rb.13-itihasa-rasashala", "र. र. स. ७/३"],
  ["/practice/rb.rasashastra.set-3", "रसशास्त्र"],
  ["/study/note.sa2.vi05-sroto-vimana", "च. वि. ५/२४"],
  ["/practice/sa2.charaka-vimana.set-1", "विमानस्थान"],
  ["/samhita/bhavaprakasha.nighantu.01", "पञ्चरसाऽलवणा"],
  ["/samhita/bhavaprakasha.nighantu.01", "पदच्छेद · अन्वय"],
  ["/samhita/bhavaprakasha.nighantu.03", "गुडूची"],
  ["/samhita", "भावप्रकाश"],
  ["/samhita/ashtanga.hridaya.sutra.06", "पदच्छेद · अन्वय"],
  ["/samhita/ashtanga.hridaya.sutra.06", "एकयोनींल्लघून्"],
  ["/samhita/ashtanga.hridaya.sutra.08", "प्रयुञ्जीताहारं"],
  // AH Sutrasthana 13–15 (Dec 2026) and tiers in Su 4
  ["/samhita/ashtanga.hridaya.sutra.13", "वातस्योपक्रमः स्नेहः स्वेदः संशोधनं मृदु"],
  ["/samhita/ashtanga.hridaya.sutra.13", "पदच्छेद · अन्वय"],
  ["/samhita/ashtanga.hridaya.sutra.14", "उपक्रम्यस्य हि द्वित्वाद्द्विधैवोपक्रमो मतः"],
  ["/samhita/ashtanga.hridaya.sutra.15", "त्रयस्त्रिंशदिति प्रोक्ता"],
  ["/samhita/ashtanga.hridaya.sutra.04", "★ महत्त्वपूर्ण श्लोक"],
  ["/study/note.dg.bp-01-bhavaprakasha-nighantu-parichaya", "भा. प्र. नि., हरीतक्यादि वर्ग ३४"],
  ["/practice/dg.bhavaprakasha-nighantu.set-1", "भावप्रकाश"],
  // Year 1: Kriya Sharir 10–16 and Sanskrit/Itihas notes (Dec 2026)
  ["/study/note.kriya-sharir.16-nidra-swapna", "च. सू. २१/५८–५९"],
  ["/study/note.kriya-sharir.11-ashraya-ashrayi-bhava", "अ. हृ. सू. ११/२६"],
  ["/study/note.kriya-sharir.03-vata-pitta-kapha-bheda", "note-section"],
  ["/study/note.kriya-sharir.03-vata-pitta-kapha-bheda", "पित्तं पञ्चात्मकं तत्र पक्वामाशयमध्यगम्"],
  ["/study/note.kriya-sharir.03-vata-pitta-kapha-bheda", "/notes/img/ks-05-pitta-types.svg"],
  ["/study/note.kriya-sharir.25-vata-dosha", "प्राणादिभेदात्पञ्चात्मा वायुः प्राणोऽत्र मूर्धगः"],
  ["/study/note.kriya-sharir.25-vata-dosha", "/notes/img/ks-04-vata-types.svg"],
  ["/study/note.kriya-sharir.02-tridosha", "हिन्दी अनुवाद"],
  ["/study/note.kriya-sharir.02-tridosha", "Must know"],
  ["/study/note.sanskrit.paper-2.part-b.01-ayurveda-itihas", "सु. सू. १/२०–२१"],
  ["/practice/ks.ayurveda-mool-siddhanta.set-1", "क्रिया शारीर"],
  ["/study/note.rs.18-marma-sharira-saptottara-shata", "सु. शा. ६/८"],
  ["/practice/rs.rachana-sharir.set-4", "मर्म"],
  // Ashtanga Hridaya Sutrasthana 9–12 in the samhita reader (Dec 2026)
  ["/samhita/ashtanga.hridaya.sutra.09", "द्रव्यमेव रसादीनां"],
  ["/samhita/ashtanga.hridaya.sutra.12", "पाचकं नाम"],
  ["/samhita/ashtanga.hridaya.sutra.12", "पदच्छेद · अन्वय"],
  ["/curriculum", "Third (Final) Professional BAMS"],
  ["/practice", "MCQ"],
  ["/practice", "AIAPGET PYQ"],
  ["/practice/aiapget.2024.ayurveda.01", "NTA AIAPGET 2024 Ayurveda question paper"],
  ["/practice/aiapget.2024.ayurveda.02", "Pancreatitis"],
  ["/flashcards", ""],
  ["/dravya", "Tinospora cordifolia"],
  ["/dravya", "Gmelina arborea"],
  // Dravya rebuild (Dec 2026): photo cards, filters, dossier, compare; Dravyaguna 97 merge
  ["/dravya", "dravya-browser"],
  ["/dravya", "/img/dravya/amalaki/whole_plant-sm.webp"],
  ["/dravya/bala", "बला"],
  ["/dravya/ashwagandha", "Dravyaguna 97"],
  ["/dravya/ashwagandha", "creativecommons.org/licenses"],
  ["/dravya/kokum", "Coming soon"],
  ["/dravya/compare", "Compare dravya"],
  ["/img/dravya/amalaki/whole_plant.webp", ""],
  ["/search", ""],
  ["/privacy", "Privacy"],
  ["/terms", "Terms of Use"],
  ["/account/delete", ""],
  ["/sitemap.xml", "<urlset"],
  ["/robots.txt", "Sitemap"],
  ["/manifest.webmanifest", "\"short_name\""],
  ["/opengraph-image", ""],
  // Batch-2 fixes (Dec 2026): one ⋯ menu per verse, chapter prev/next, khanda headings, sources disclosure
  ["/samhita/charaka.sutra.01", "data-verse-menu"],
  ["/samhita/charaka.sutra.01", "chapter-nav"],
  ["/samhita/charaka.sutra.01", "sources-notes"],
  ["/samhita/sarangadhara.madhyama.01", "/samhita/sarangadhara.purva.07"],
  ["/samhita/sarangadhara", "Madhyama Khaṇḍa"],
];

const server = spawn("pnpm", ["exec", "next", "start", "-p", String(PORT)], { stdio: "inherit", env: process.env });
const stop = () => server.kill("SIGTERM");
try {
  for (let i = 0; ; i++) {
    try {
      await fetch(base);
      break;
    } catch {
      if (i > 60) throw new Error("server did not start");
      await new Promise((r) => setTimeout(r, 500));
    }
  }
  const failures = [];
  for (const [path, needle] of pages) {
    const res = await fetch(base + path);
    const body = path === "/opengraph-image" ? "" : await res.text();
    if (res.status !== 200) failures.push(`${path}: HTTP ${res.status}`);
    else if (needle && !body.includes(needle)) failures.push(`${path}: missing "${needle}"`);
    else console.log(`ok ${path}`);
  }
  const csp = (await fetch(base + "/")).headers.get("content-security-policy") ?? "";
  if (!csp.includes("frame-ancestors 'none'") || !csp.includes("supabase.co")) failures.push(`CSP header missing or incomplete: ${csp}`);
  const missing = await fetch(base + "/no-such-page-xyz");
  if (missing.status !== 404) failures.push(`404 page returned ${missing.status}`);
  assert.deepEqual(failures, [], "smoke test failures");
  console.log("smoke test passed");
} finally {
  stop();
}
