/**
 * Review badge (audit C1): one calm label saying how far a note or shloka has been checked.
 * Server-rendered with <details> so the explanation opens on tap/click without any client JS.
 */
import type { ReviewBadge as Badge } from "@aaptakosha/core";
import { T } from "@/components/providers";

export function ReviewBadge({ badge, count, compact }: { badge: Badge; count?: number; compact?: boolean }) {
  const cls = `review-badge review-${badge.tone}`;
  if (compact) return <span className={cls} data-review={badge.status}><T k={badge.label} /></span>;
  return (
    <details className={cls} data-review={badge.status}>
      <summary>
        {count != null && <span className="review-count">{count}</span>}
        <T k={badge.label} />
        <span className="review-i" aria-hidden="true">i</span>
      </summary>
      <p className="review-hint"><T k={badge.hint} /></p>
    </details>
  );
}
