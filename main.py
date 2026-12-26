"""One-sentence excuse from an umbrella that quit in the real storm.

The comedy brief rewards a shameless excuse that sounds almost
reasonable: a concrete everyday detail, a clear turn, and a punchline
that lands in the final words.  Several candidate excuses are drafted
in the umbrella's own voice and scored on those traits; the winner is
written to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

CANDIDATES = [
    "I survived a hundred drizzles, so one storm should not count as my fault.",
    "The wind grabbed me, the puddle judged me, and frankly the rain started it.",
    "You bought me for six dollars at a checkout and then expected a hero.",
    "I did a hundred drizzles without a raise, a thank-you, or a dry closet, "
    "so when sideways rain offered unpaid overtime five minutes before your "
    "meeting, I resigned and became a kite.",
    "In my defense, nobody told me the meeting mattered more than my ribs.",
    "I flipped because holding still in that gust felt like a career, not a favor.",
]

CONCRETE = ("closet", "meeting", "checkout", "puddle", "drizzle", "gust")
TURNS = ("resigned", "overtime", "unpaid", "expected", "frankly", "defense")
PUNCH_ENDINGS = ("kite.", "hero.", "favor.", "ribs.")


def score(text):
    """Reward specificity and a late turn; penalise flat or bloated lines."""
    low = text.lower()
    points = 0
    points += 3 * sum(word in low for word in CONCRETE)
    points += 2 * sum(word in low for word in TURNS)
    points += 4 if low.endswith(PUNCH_ENDINGS) else 0
    points += 2 if low.startswith("i ") else 0
    points += 2 if 140 <= len(text) <= 195 else 0
    points -= 5 if text.count(".") != 1 else 0
    return points


def main():
    valid = [c for c in CANDIDATES if 1 <= len(c) <= 200 and c.strip()]
    winner = max(valid, key=score)
    assert winner.count(".") == 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner)


if __name__ == "__main__":
    main()
