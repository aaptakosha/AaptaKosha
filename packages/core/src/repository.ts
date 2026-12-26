/**
 * ContentRepository: typed, cached access to the content registry. The
 * loader is injected so the same code works with bundled JSON (mobile,
 * offline), build-time imports (web) and tests.
 */
import type {
  AnyContent,
  Assessment,
  ContentByKind,
  ContentKind,
  DailyShlokaSet,
  FlashcardDeck,
  Registry,
  RegistryEntry,
  SamhitaChapter,
  Verse,
} from "./schema";
import { SCHEMAS_BY_KIND } from "./schema";

export type Loader = (entry: RegistryEntry) => Promise<unknown>;

export type RepositoryOptions = {
  /** Parse every loaded file with its zod schema (CI already does this; off by default for speed). */
  validate?: boolean;
};

export const TEXT_ORDER = ["charaka", "sushruta", "ashtanga-hridaya", "madhava-nidana", "sarangadhara", "bhavaprakasha", "tarka-sangraha", "rasaratna-samucchaya", "ashtangasangraha"] as const;

export const TEXT_TITLES: Record<string, { hi: string; en: string }> = {
  charaka: { hi: "चरकसंहिता", en: "Charaka Samhita" },
  sushruta: { hi: "सुश्रुतसंहिता", en: "Sushruta Samhita" },
  "ashtanga-hridaya": { hi: "अष्टाङ्गहृदय", en: "Ashtanga Hridaya" },
  "madhava-nidana": { hi: "माधवनिदान", en: "Madhava Nidana" },
  sarangadhara: { hi: "शार्ङ्गधरसंहिता", en: "Sharangadhara Samhita" },
  bhavaprakasha: { hi: "भावप्रकाश", en: "Bhavaprakasha" },
  "tarka-sangraha": { hi: "तर्कसंग्रह", en: "Tarka Sangraha" },
  "rasaratna-samucchaya": { hi: "रसरत्नसमुच्चय", en: "Rasaratna Samuccaya" },
  // Classics the library has an introduction for but no chapters yet: they appear as one-line
  // "coming" rows, so their names live here rather than being parsed from a note title.
  "ashtanga-sangraha": { hi: "अष्टाङ्गसंग्रह", en: "Ashtanga Sangraha" },
  ashtangasangraha: { hi: "अष्टाङ्गसंग्रह", en: "Ashtanga Sangraha" },
  bhela: { hi: "भेल संहिता", en: "Bhela Samhita" },
  kashyapa: { hi: "काश्यप संहिता", en: "Kashyapa Samhita" },
  yogaratnakara: { hi: "योगरत्नाकर", en: "Yoga Ratnakara" },
  bhaishajyaratnavali: { hi: "भैषज्यरत्नावली", en: "Bhaishajya Ratnavali" },
  chakradatta: { hi: "चक्रदत्त", en: "Chakradatta" },
  vangasena: { hi: "वङ्गसेन संहिता", en: "Vangasena Samhita" },
  gadanigraha: { hi: "गदनिग्रह", en: "Gadanigraha" },
  sahasrayoga: { hi: "सहस्रयोग", en: "Sahasrayoga" },
  bhojanakutuhalam: { hi: "भोजनकुतूहलम्", en: "Bhojanakutuhalam" },
  kshemakutuhalam: { hi: "क्षेमकुतूहलम्", en: "Kshemakutuhalam" },
  basavarajeeyam: { hi: "वासवराजीयम्", en: "Basavarajeeyam" },
  rasamrita: { hi: "रसामृतम्", en: "Rasamritam" },
  rasatarangini: { hi: "रसतरङ्गिणी", en: "Rasa Tarangini" },
  rasendrasarasangraha: { hi: "रसेन्द्र सारसङ्ग्रह", en: "Rasendra Sara Sangraha" },
  siddhayogasangraha: { hi: "सिद्धयोगसङ्ग्रह", en: "Siddha Yoga Sangraha" },
  ayurvedaprakasha: { hi: "आयुर्वेदप्रकाश", en: "Ayurveda Prakasha" },
  ayurvedasarasangraha: { hi: "आयुर्वेद सार सङ्ग्रह", en: "Ayurveda Sara Sangraha" },
  ayurvedicformularyofindia: { hi: "आयुर्वेदिक फॉर्मुलरी ऑफ इंडिया", en: "Ayurvedic Formulary of India" },
  ayurvedicpharmacopoeiaofindia: { hi: "आयुर्वेदिक फार्माकोपोया ऑफ इंडिया", en: "Ayurvedic Pharmacopoeia of India" },
};

/**
 * A text id the way a translator happened to spell it: "rasaratnasamuccaya" and
 * "rasaratna-samucchaya" are the same text. Compare ids on this key, so a variant spelling in one
 * introduction note can never invent a chapter-less row for a text the library already holds.
 */
const textIdKey = (id: string) => id.toLowerCase().replace(/[^a-z0-9]/g, "").replace(/ch/g, "c");

export class ContentRepository {
  readonly registry: Registry;
  private readonly byId: Map<string, RegistryEntry>;
  private readonly cache = new Map<string, Promise<AnyContent>>();

  constructor(
    registry: Registry,
    private readonly loader: Loader,
    private readonly options: RepositoryOptions = {},
  ) {
    this.registry = registry;
    this.byId = new Map(registry.entries.map((e) => [e.content_id, e]));
  }

  entry(contentId: string): RegistryEntry | undefined {
    return this.byId.get(contentId);
  }

  has(contentId: string): boolean {
    return this.byId.has(contentId);
  }

  list<K extends ContentKind>(kind: K): RegistryEntry[] {
    return this.registry.entries.filter((e) => e.kind === kind).sort((a, b) => a.order - b.order);
  }

  listBySubject(subjectId: string, kind?: ContentKind): RegistryEntry[] {
    return this.registry.entries.filter((e) => e.subject_ids?.includes(subjectId) && (!kind || e.kind === kind));
  }

  /**
   * Samhita chapters grouped by text. Known texts come first in canonical order;
   * any text present in the registry but not in TEXT_ORDER still appears, after
   * them, so a new Samhita can never silently vanish from the library or search.
   */
  samhitaLibrary(): { text_id: string; title: { hi: string; en: string }; chapters: RegistryEntry[] }[] {
    const byText = new Map<string, RegistryEntry[]>();
    for (const c of this.list("samhita_chapter")) {
      if (!c.text_id) continue;
      const list = byText.get(c.text_id);
      if (list) list.push(c);
      else byText.set(c.text_id, [c]);
    }
    const known = (TEXT_ORDER as readonly string[]).filter((t) => byText.has(t));
    const rest = [...byText.keys()].filter((t) => !(TEXT_ORDER as readonly string[]).includes(t)).sort();
    return [...known, ...rest].map((t) => ({
      text_id: t,
      title: TEXT_TITLES[t] ?? { hi: t, en: t },
      chapters: byText.get(t) ?? [],
    }));
  }

  /** The introduction note for a library text: a study_note "note.intro.*" whose registry entry carries that text_id. */
  introNote(textId: string): RegistryEntry | undefined {
    const key = textIdKey(textId);
    return this.registry.entries.find((e) => e.kind === "study_note" && !!e.text_id && textIdKey(e.text_id) === key && e.content_id.startsWith("note.intro."));
  }

  /** Introduction notes for classics that have no chapters in the library yet (e.g. Ashtanga Sangraha, Bhela, Kashyapa). */
  introNotesWithoutChapters(): RegistryEntry[] {
    const withChapters = new Set(this.list("samhita_chapter").flatMap((c) => (c.text_id ? [textIdKey(c.text_id)] : [])));
    return this.list("study_note").filter((e) => e.content_id.startsWith("note.intro.") && !!e.text_id && !withChapters.has(textIdKey(e.text_id)));
  }

  async get<K extends ContentKind>(contentId: string, kind?: K): Promise<ContentByKind[K]> {
    const entry = this.byId.get(contentId);
    if (!entry) throw new Error(`Unknown content_id: ${contentId}`);
    if (kind && entry.kind !== kind) throw new Error(`${contentId} is a ${entry.kind}, not a ${kind}`);
    let p = this.cache.get(contentId);
    if (!p) {
      p = this.loader(entry).then((raw) => {
        const data = (raw as { default?: unknown })?.default ?? raw;
        if (this.options.validate) return SCHEMAS_BY_KIND[entry.kind].parse(data) as AnyContent;
        return data as AnyContent;
      });
      this.cache.set(contentId, p);
      p.catch(() => this.cache.delete(contentId));
    }
    return p as Promise<ContentByKind[K]>;
  }

  async getMany<K extends ContentKind>(kind: K, filter?: (e: RegistryEntry) => boolean): Promise<ContentByKind[K][]> {
    const entries = this.list(kind).filter((e) => !filter || filter(e));
    return Promise.all(entries.map((e) => this.get(e.content_id, kind)));
  }

  assessments(subjectIds?: readonly string[]): Promise<Assessment[]> {
    const wanted = subjectIds?.length ? new Set(subjectIds) : null;
    return this.getMany("assessment", (e) => !wanted || (e.subject_ids ?? []).some((s) => wanted.has(s)));
  }

  decks(): Promise<FlashcardDeck[]> {
    return this.getMany("flashcard_deck");
  }

  async verse(chapterId: string, verseId: string): Promise<{ chapter: SamhitaChapter; verse: Verse } | undefined> {
    const chapter = await this.get(chapterId, "samhita_chapter");
    const verse = chapter.verses.find((v) => v.verse_id === verseId || v.legacy_id === verseId);
    return verse ? { chapter, verse } : undefined;
  }

  dailySet(): Promise<DailyShlokaSet> {
    return this.get("daily-shloka.set", "daily_shloka_set");
  }

  /** Subjects that have at least one assessment, for "practice by subject". */
  practiceSubjects(): string[] {
    const s = new Set<string>();
    for (const e of this.list("assessment")) for (const id of e.subject_ids ?? []) s.add(id);
    return [...s];
  }
}

/** Previous-year exam sets (AIAPGET PYQ) are listed apart from chapter tests. */
export const PYQ_SUBJECT_ID = "AIAPGET";
export function isPyqEntry(e: { subject_ids?: string[] }): boolean {
  return e.subject_ids?.includes(PYQ_SUBJECT_ID) ?? false;
}

/** Chapter id a verse id belongs to (verse ids are "<chapter_id>.<suffix>"). */
export function chapterIdOfVerse(verseId: string, knownChapterIds: Iterable<string>): string | undefined {
  let best: string | undefined;
  for (const id of knownChapterIds) {
    if (verseId.startsWith(id + ".") && (!best || id.length > best.length)) best = id;
  }
  return best;
}
