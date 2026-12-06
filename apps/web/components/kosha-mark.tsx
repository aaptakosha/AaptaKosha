/** The Kosha mark: three palm leaves stacked and tied with a cord (a manuscript bundle). Decorative. */
export function KoshaMark({ size = 28, className }: { size?: number; className?: string }) {
  return (
    <svg viewBox="0 0 32 32" width={size} height={size} aria-hidden="true" focusable="false" className={className ?? "kosha-mark"}>
      <path d="M16 2.5v27" stroke="var(--masi)" strokeWidth="1.5" strokeLinecap="round" />
      <rect x="3" y="6" width="23" height="5.5" rx="2.75" fill="var(--haridra)" />
      <rect x="6" y="13.25" width="23" height="5.5" rx="2.75" fill="var(--neem)" />
      <rect x="3" y="20.5" width="23" height="5.5" rx="2.75" fill="var(--sindoor)" />
      <circle cx="16" cy="8.75" r="1.2" fill="var(--patra)" />
      <circle cx="16" cy="16" r="1.2" fill="var(--patra)" />
      <circle cx="16" cy="23.25" r="1.2" fill="var(--patra)" />
      <circle cx="16" cy="29.5" r="1.6" fill="var(--masi)" />
    </svg>
  );
}
