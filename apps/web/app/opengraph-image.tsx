import { ImageResponse } from "next/og";

export const alt = "AaptaKosha — BAMS study companion";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

// Latin text only: the default OG font has no Devanagari glyphs.
export default function OpengraphImage() {
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          alignItems: "center",
          background: "#24483d",
          color: "#fbfaf6",
          padding: "0 90px",
          fontFamily: "sans-serif",
        }}
      >
        <svg width="260" height="260" viewBox="0 0 512 512" style={{ marginRight: 70, flexShrink: 0 }}>
          <circle cx="256" cy="256" r="200" fill="#fbfaf6" />
          <path d="M256 90c70 88 110 144 110 205a110 110 0 1 1-220 0c0-61 40-117 110-205Z" fill="#24483d" />
        </svg>
        <div style={{ display: "flex", flexDirection: "column", width: 700, minWidth: 0 }}>
          <div style={{ fontSize: 96, fontWeight: 700, letterSpacing: -2 }}>AaptaKosha</div>
          <div style={{ fontSize: 40, marginTop: 12, color: "#d9e6dc" }}>Ancient Wisdom • Modern Learning</div>
          <div style={{ fontSize: 30, marginTop: 36, color: "#b9cfc1", lineHeight: 1.4, display: "flex", flexWrap: "wrap" }}>
            Samhita with Hindi anuvad · NCISM BAMS curriculum · MCQs · Flashcards
          </div>
        </div>
      </div>
    ),
    size,
  );
}
