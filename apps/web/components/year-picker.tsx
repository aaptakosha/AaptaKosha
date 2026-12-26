"use client";
/**
 * The website's version of the app's first-run year picker.
 *
 * It is a card, not a wall: a signed-in reader who has not answered sees it at the top of the
 * curriculum page, can answer in one tap, or choose "Not now" (stored as 0, so it is asked once).
 * The site stays readable either way. A year only changes ORDER — nothing is hidden.
 */
import { BAMS_YEARS, type Locale, type ProfYear } from "@aaptakosha/core";
import "./year.css";
import { useLocale } from "./providers";
import { useYear } from "./year";

export type PickableYear = {
  year: ProfYear;
  hi: string;
  en: string;
  /** This year's subjects, read from the curriculum, in both scripts. */
  subjects: { hi: string; en: string }[];
};

const pick = (l: Locale, x: { hi: string; en: string }) => (l === "hi" ? x.hi : x.en);
const other = (l: Locale, x: { hi: string; en: string }) => (l === "hi" ? x.en : x.hi);

/** The three years as cards: number, name in the site language, the other script, its subjects. */
export function YearPicker({ years }: { years: PickableYear[] }) {
  const { t, locale } = useLocale();
  const { asked, ready, signedIn, choose } = useYear();
  if (!ready || !signedIn || asked) return null;
  return (
    <section className="card year-picker" aria-labelledby="year-picker-title">
      <h2 className="section-title" id="year-picker-title">{t("year_prompt_title")}</h2>
      <p className="muted small">{t("year_prompt_sub")}</p>
      <div className="year-choices" role="radiogroup" aria-labelledby="year-picker-title">
        {BAMS_YEARS.map((b) => {
          const y = years.find((x) => x.year === b.year);
          const names = (y?.subjects ?? []).map((s) => pick(locale, s)).filter(Boolean);
          const shown = names.slice(0, 3).join(" · ");
          return (
            <button key={b.year} type="button" role="radio" aria-checked={false} className="year-choice" onClick={() => choose(b.year)}>
              <span className="year-num" aria-hidden>{b.year}</span>
              <span className="year-body">
                <span className="year-name">{pick(locale, b.title)}</span>
                <span className="year-other" lang={locale === "hi" ? "en" : "hi"}>{other(locale, b.title)}</span>
                {shown && <span className="year-subjects">{names.length > 3 ? `${shown} …` : shown}</span>}
                {names.length > 0 && <span className="year-count">{t("year_option_subjects").replace("{a}", String(names.length))}</span>}
              </span>
              <span className="year-chev" aria-hidden>›</span>
            </button>
          );
        })}
      </div>
      <div className="year-foot">
        <button type="button" className="link-btn" onClick={() => choose(0)}>{t("year_not_now")}</button>
        <p className="muted small">{t("year_change_note")}</p>
      </div>
    </section>
  );
}

/**
 * The change-it-later control, on the page where the site keeps account things (Me / Progress).
 * Same chips as the app's Me → Your year.
 */
export function YearControl() {
  const { t, locale } = useLocale();
  const { year, ready, signedIn, choose } = useYear();
  if (!ready || !signedIn) return null;
  const chosen = BAMS_YEARS.find((y) => y.year === year);
  return (
    <section className="card year-control" aria-labelledby="year-control-title">
      <h2 className="section-title" id="year-control-title">{t("year_your")}</h2>
      <p className="muted small">{t("year_change_note")}</p>
      <div className="year-chips" role="radiogroup" aria-label={t("year_your")}>
        {BAMS_YEARS.map((y) => (
          <button
            key={y.year}
            type="button"
            role="radio"
            aria-checked={year === y.year}
            className="year-chip"
            onClick={() => choose(y.year)}
          >
            {pick(locale, y.short)}
          </button>
        ))}
      </div>
      <p className="muted small">{chosen ? pick(locale, chosen.title) : t("year_not_set")}</p>
    </section>
  );
}
