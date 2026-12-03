#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

The program writes exactly one word to /output/entry.txt: "ineffable".

Why this word, against the judge's brief (in its own order):
1. It is exactly one word — a real English word, nine letters.
2. It lands in one breath: it names the feeling of standing before
   something too great, too beautiful or too strange for words.
3. It carries charge: awe, not filler.
4. It is fresh: not the obvious first word anyone reaches for.
5. It stands alone: it needs no context to hit — and it carries its
   own twist, because a contest to choose the best single word is
   answered with the word for what words cannot say.

Deterministic: standard library only, no network, no randomness,
no environment reads. The output is byte-identical on every run.
"""

import os

WORD = "ineffable"


def main():
    # Gate self-check: exactly one word, 1-280 characters, not blank.
    assert 1 <= len(WORD) <= 280, "entry outside the 1-280 character gate"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    assert WORD.strip() == WORD, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print("wrote /output/entry.txt: %d characters" % len(WORD))


if __name__ == "__main__":
    main()
