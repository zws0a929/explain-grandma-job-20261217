"""Entry for Explain Your Job to Grandma in One Line.

One sentence, at most 25 words, explaining a modern job so a
grandmother both understands it and laughs.  The candidates below are
scored on brevity, plain household imagery (fridge, shelves, kitchen),
and a concrete payoff grandma cares about; the winner is written to
/output/entry.txt.
"""

import os
import re

MAX_WORDS = 25
MAX_CHARS = 200

CANDIDATES = [
    "Grandma, I'm a cloud engineer: I rent invisible shelves in other "
    "people's warehouses so your photos never fall off the fridge.",
    "Grandma, I'm a data analyst: I read the company's diary and tell "
    "the boss which pages made everyone cry.",
    "Grandma, I do cybersecurity: I'm the lock on the bank door, except "
    "the burglars are invisible and work weekends.",
    "Grandma, I'm a product manager: I decide which buttons the app "
    "gets, then apologize to everyone who wanted other buttons.",
    "Grandma, I'm a UX designer: I move the chairs in a digital "
    "waiting room until nobody bumps into the table.",
    "Grandma, I'm a DevOps engineer: I keep the restaurant kitchen "
    "running so the waiters never have to cook.",
    "Grandma, I train AI models: I teach a very fast parrot to read "
    "the whole library and mind its manners.",
    "Grandma, I'm a social media manager: I throw parties on the "
    "internet and sweep up after strangers argue.",
]

HOUSEHOLD_WORDS = ("fridge", "shelves", "kitchen", "chairs", "table",
                   "door", "diary", "photos", "laundry", "garden")


def word_count(line):
    return len(re.findall(r"[A-Za-z0-9']+", line))


def score(line):
    """Higher is better: short, concrete, household-flavoured."""
    words = word_count(line)
    if words > MAX_WORDS or len(line) > MAX_CHARS:
        return -1000
    points = 0
    points += sum(6 for w in HOUSEHOLD_WORDS if w in line.lower())
    points += 10 if line.startswith("Grandma") else 0
    points += 8 if "so " in line or "until" in line else 0
    points += 4 if "never" in line or "nobody" in line else 0
    points -= max(0, words - 18)  # tight phrasing wins ties
    points -= line.count(",")     # fewer clauses, easier to follow
    return points


def pick():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    best = ranked[0]
    assert word_count(best) <= MAX_WORDS, best
    assert len(best) <= MAX_CHARS, best
    assert best.count(".") == 1 and best.endswith("."), best
    return best


def main():
    line = pick()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print("%d words, %d chars: %s" % (word_count(line), len(line), line))


if __name__ == "__main__":
    main()
