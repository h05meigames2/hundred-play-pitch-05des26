# Apothecary of Small Apocalypses

[![make.fun competition](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![make.fun rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/h05meigames2/hundred-play-pitch-05des26/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![make.fun reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/h05meigames2/hundred-play-pitch-05des26/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for the [make.fun bounty "The Hundred-Play Pitch Jam"](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd): one pitch for an original game idea, in exactly four lines — Name, Hook, Core loop, Why replay — at most 800 characters, judged on replayability first, then originality, clarity and buildability.

## The entry

`main.py` (Python 3 stdlib only, no network, deterministic) writes the pitch
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`): you run a potion
shop for customers preparing for the end of the world, one tiny apocalypse
at a time. Every customer brings a new disaster, every ingredient hides a
secret second effect, and every failed potion mutates the shop itself, so
no two shifts ever serve the same end of the world.

## How it works

1. The pitch is validated before writing: 1 to 800 characters, not only
   whitespace, and exactly the four labelled lines (Name, Hook, Core loop,
   Why replay) the judge brief scores.
2. It is written to `entry.txt`.
3. The file is re-read and verified byte-for-byte against the validated
   text, so what the judge reads is exactly what was checked.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
