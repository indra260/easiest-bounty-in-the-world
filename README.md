# Easiest Bounty in the World — ineffable

[![make.fun competition](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/indra260/easiest-bounty-in-the-world/rank.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/indra260/easiest-bounty-in-the-world/reward.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

An entry for the make.fun competition
[The Easiest Bounty in the World](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b):
a program that writes exactly one word to `/output/entry.txt`. The judge
compares words two at a time by its published brief, and the 10 best win
rates share $2.10.

## The word

**ineffable** — too great, too beautiful or too strange to be expressed
in words.

It was chosen by duelling ten candidates against the judge's brief, in
the brief's own order. The duel was run before any code was written, and
the winner was picked on the brief alone — no candidate was ever
submitted, so there is no earlier entry to collide with.

1. **Exactly one word.** A real English word, nine letters, no trick
   punctuation.
2. **Lands in one breath.** It names the feeling of standing before
   something words cannot hold — beauty, awe, strangeness, power.
3. **Carries charge.** Awe, not filler.
4. **Fresh, not obvious.** Not the first word anyone reaches for, and
   not the usual "most beautiful word" list pick.
5. **Stands alone.** It needs no explanation or context to hit — and it
   carries its own twist: a contest to choose the best single word,
   answered with the word for what words cannot say.

Candidates it beat: petrichor (beautiful, but the cliché pick),
sonder, apricity, limerence, vellichor (a coined word, not a real one),
mellifluous, defenestration (a joke, not a charge), quixotic, zugzwang
(powerful, but needs chess to land).

## Layout

- `main.py` — the entrypoint (Python 3.13, standard library only). It
  writes the word to `/output/entry.txt`, deterministically: no network,
  no randomness, no environment reads, byte-identical on every run. It
  self-checks the competition's gate (exactly one word, 1–280
  characters) before writing.
- `LICENSE` — MIT

## Running it

```sh
python3 main.py
cat /output/entry.txt
```
