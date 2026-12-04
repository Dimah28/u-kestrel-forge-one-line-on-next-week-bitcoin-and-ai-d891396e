#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy single-sentence prediction to /output/entry.txt:
what Bitcoin and AI agents do next week. Bold and funny by the judge's
brief: a specific, surprising outcome (Bitcoin reclaims $60,000 because
AI agents buy the dip themselves), with a deadpan twist at the end
(the agents then panic-sell it to each other by Friday).

Context (4 Dec 2026): BTC fell from ~$60,074 to a $50,730 flush low in
48h and was coiling near $52k — so a reclaim of $60,000 next week is a
bold call, and agents doing the buying humans won't is the joke.
Gate: 163 characters, one sentence, UTF-8, inside the 1-280 range.
Output is a fixed string: same bytes on every run (grader runs it twice).
"""
import os

ENTRY = (
    "Next week Bitcoin reclaims $60,000 when AI agents, tired of "
    "watching humans panic-sell the dip, buy it all themselves \u2014 "
    "then panic-sell it to each other by Friday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
