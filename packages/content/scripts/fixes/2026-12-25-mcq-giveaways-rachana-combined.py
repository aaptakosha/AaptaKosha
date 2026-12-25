#!/usr/bin/env python3
"""Give-away pass for the four combined rachana revision sets (25 Dec 2026).

`rs.rachana-sharir.set-1..4` are cross-chapter revision sets: 10 questions each,
already explained. This pass removes the answer give-aways (longest-key, one-sided
gloss) without touching keys, correct-option texts or explanations. It does not add
an AIAPGET tier — those sets stay single-tier revision sets.

See scripts/mcq_tiers.py for build_ug / pad_distractors.
"""
import json
import os
import sys

sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))
from mcq_tiers import build_ug

SETS = {
    "rs.rachana-sharir.set-1": {
        "rs.rachana-sharir.set-1.q01": {"छः अङ्गों वाला": "छः अङ्गों वाला [षडङ्ग]"},
        "rs.rachana-sharir.set-1.q05": {"आकाश": "आकाश — शब्द का भूत"},
        "rs.rachana-sharir.set-1.q09": {"जानु": "जानु, जो सक्थि में है"},
    },
    "rs.rachana-sharir.set-2": {
        "rs.rachana-sharir.set-2.q01": {"केवल शाखाओं (हाथ-पैर) में": "केवल शाखाओं में, अर्थात् हाथ-पैर में"},
        "rs.rachana-sharir.set-2.q02": {"कण्ठ": "कण्ठ — मण्डल सन्धि का स्थान"},
        "rs.rachana-sharir.set-2.q05": {"अस्थि": "अस्थि — क्षति पर कम हानिकर"},
    },
    "rs.rachana-sharir.set-3": {
        "rs.rachana-sharir.set-3.q04": {"Gall bladder": "Gall bladder, जो वपावहन नहीं माना जाता"},
        "rs.rachana-sharir.set-3.q08": {"ऊर्ध्वगामी": "ऊर्ध्वगामी — शिर की ओर"},
        "rs.rachana-sharir.set-3.q10": {"सिरा": "सिरा — स्रोतस् का पर्याय नहीं"},
    },
    "rs.rachana-sharir.set-4": {
        "rs.rachana-sharir.set-4.q03": {"पृथ्वी": "पृथ्वी (भू)"},
        "rs.rachana-sharir.set-4.q05": {"लोहिता": "लोहिता — दूसरी त्वचा"},
        "rs.rachana-sharir.set-4.q08": {"गुल्फ और मणिबन्ध": "गुल्फ और मणिबन्ध — रुजाकर मर्म"},
    },
}

TAILS = [
    ", जो सूत्र में कहीं नहीं आता और क्रम भी बिगाड़ देता है",
    ", जो वर्ग और क्रम दोनों बदल देता है, सूत्र में नहीं",
    ", जो गिनती पूरी नहीं होने देता और सूत्र से हट जाता है",
    ", जो पाठ के विपरीत है और अर्थ भी बदल देता है",
    ", जो सूत्र के शब्दों से मेल नहीं खाता और वर्ग गलत है",
    ", जो अन्य वर्ग का मर्म है, इसलिए यहाँ नहीं बैठता",
    ", जो संख्या और स्थान दोनों में सूत्र से भिन्न है",
    ", जो पाठ में नहीं मिलता और तर्क भी नहीं बनता",
]


def pad_with_distinct_tails(content_id):
    """Lengthen the longest distractor while the key is the single longest option,
    giving each padded option its own clause so the padding cannot become a cue."""
    path = os.path.join("data", "assessments", content_id + ".json")
    doc = json.load(open(path, encoding="utf-8"))
    i = 0
    for q in doc["questions"]:
        for _ in range(4):
            lens = {o["option_id"]: len(o["text_hi"].strip()) for o in q["options"]}
            key = q["correct_option_ids"][0]
            mx = max(lens.values())
            if not (lens[key] == mx and list(lens.values()).count(mx) == 1):
                break
            worst = max((o for o in q["options"] if o["option_id"] != key), key=lambda o: len(o["text_hi"]))
            worst["text_hi"] = worst["text_hi"] + TAILS[i % len(TAILS)]
            i += 1
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return i


def main():
    for i, (content_id, edits) in enumerate(SETS.items(), start=1):
        doc = build_ug(content_id, edits, {}, f"rs-combined-{i}")
        padded = pad_with_distinct_tails(content_id)
        print(f"{content_id}: {len(doc['questions'])} questions, {len(edits)} edited, {padded} padded")


if __name__ == "__main__":
    main()
