#!/usr/bin/env python3
"""Report LAQ prompts that name a topic instead of asking a question.

A 10-mark question needs a verb: describe, explain, compare, define, or the Hindi equivalents
(बताइए, लिखिए, समझाइए, गिनाइए). A prompt with none of them and under 80 characters is a label.
An SAQ may legitimately be a bare term - a short note is written on a term - so only LAQ is checked.
"""
import glob
import json
import os
import re
import sys

DATA = os.path.join(os.path.dirname(__file__), "..", "data")
VERB = re.compile(
    r"\b(describe|explain|define|discuss|write|compare|classify|state|give|list|add|name|"
    r"differentiate|enumerate|mention|justify|illustrate|outline|draw|derive|conjugate|decline|"
    r"analyse|analyze|show|take|why|what|which|how|who|when|critically|elaborate|note|comment|"
    r"बताइए|लिखिए|समझाइए|गिनाइए|कीजिए|कीजिये)\b",
    re.I,
)


def main():
    bad = 0
    for path in sorted(glob.glob(os.path.join(DATA, "assessments", "*.json"))):
        doc = json.load(open(path))
        if doc.get("kind") != "assessment":
            continue
        for block in doc.get("written") or []:
            for q in block.get("questions") or []:
                if q.get("kind") != "laq":
                    continue
                prompt = (q.get("prompt_hi") or "").strip()
                if not VERB.search(prompt) and len(prompt) <= 80:
                    bad += 1
                    print(f"{doc['content_id']}  {q['question_id']}  {prompt}")
    print(f"\n{bad} LAQ prompts look like labels")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
