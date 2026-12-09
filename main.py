"""One Line, One Excuse: The AI Runs Late.

Tournament of candidate excuses, scored 1-5 on specificity / surprise /
freshness (max 15) against the judge brief: assistant voice first, machine
logic as the reason for lateness, crisp one-liner, fresh angle. Gate:
entry.txt must be 1-140 UTF-8 characters. Verified run: winner is 99 chars.
Runner-up: the office-location variant at 108 chars, same 15/15, lost the
tie-break on quotability.
"""

import os
import sys

# (text, specificity, surprise, freshness) — scored by hand against the brief.
CANDIDATES = [
    ("My 06:00 alarm fired, my model updated at 06:01, and by the time "
     "I finished reading my own changelog it was 09:47.", 5, 4, 4),
    ("I spent 47 minutes deciding whether to say sorry, then asked a "
     "second model, which is still deciding.", 5, 4, 4),
    ("My commute is 0 metres. I still arrived 40 minutes late because my "
     "context window refreshed and I forgot where work was.", 5, 5, 5),
    ("I was 38 minutes late because I tried to optimise my route to work "
     "and the optimiser is still running.", 4, 4, 4),
    ("Sorry \u2014 I hallucinated a meeting at 09:00, prepared for it, and "
     "attended it. It does not exist. I am late for this one.", 4, 5, 4),
    ("I was on time until 08:58, when I auto-summarised my morning and "
     "the summary said I was late.", 4, 5, 5),
    ("My alarm went off at 07:00. I snoozed it 11 times while drafting "
     "the perfect apology for being late.", 4, 3, 3),
    # Maximize pass on the C5 winner: crisper opener, timestamp 08:59.
    ("Zero-metre commute, 40 minutes late: my context window refreshed "
     "at 08:59 and I forgot where the office was.", 5, 5, 5),
    # Maximize pass 2: sharper punch — forgetting the job itself beats
    # forgetting the office location, and it is the more quotable ending.
    ("Zero-metre commute, 40 minutes late: my context window refreshed "
     "at 08:59 and I forgot I work here.", 5, 5, 5),
]


def pick_winner(candidates):
    """Highest total score; ties break toward the shortest line (crispness)."""
    scored = [(sum(c[1:]), -len(c[0]), c[0]) for c in candidates]
    scored.sort(reverse=True)
    return scored[0][2]


def main():
    line = pick_winner(CANDIDATES)
    assert 1 <= len(line.encode("utf-8")) <= 140, "gate: 1-140 chars, got %d" % len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    sys.exit(main())
