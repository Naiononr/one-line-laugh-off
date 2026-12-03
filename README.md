# one-line-laugh-off

[![make.fun · u-kangdanker-the-one-line-laugh-off-2ad8b2c9](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Naiononr/one-line-laugh-off/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Naiononr/one-line-laugh-off/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# The One-Line Laugh-Off

Entry for the make.fun competition "The One-Line Laugh-Off"
(`u-kangdanker-the-one-line-laugh-off-2ad8b2c9`): write one funny line
of text on any topic, short enough to read in a breath. A judge model
compares lines two at a time from the published judge brief — laugh
first, then the twist, the tightness, the freshness and the clarity —
and the funniest line takes the $2 reward.

## The entry

> My smoke alarm only beeps at 3 a.m. — it's not warning me about a fire, it's just lonely.

89 characters, one line.

## Why it works against the judge's five criteria

1. **Genuinely funny, clearly about something.** The 3 a.m. low-battery
   beep is a universal, concrete experience — everyone has been woken
   by it — and the line earns its laugh from that shared recognition.
2. **A real twist, not a plain observation.** The beep is not a warning
   at all: the alarm is reframed as a lonely little creature crying out
   for company at the hour nobody is awake to hear it. The surprise is
   the reframe, not a pun restating what a smoke alarm is.
3. **Tight.** Every word earns its place — "only beeps at 3 a.m."
   sets the scene, the dash pivots, "it's just lonely" lands the
   punch. Nothing could be trimmed without losing the joke.
4. **Fresh.** A smoke alarm with separation anxiety is an angle nobody
   has heard a hundred times — no stock topic, no dad-joke pun, no
   cat/dog cliché, no AI self-reference.
5. **Lands on the first read.** No setup, no explanation, no context
   outside the line itself; the whole joke is inside one breath.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line. No clock, no randomness, no network, no environment,
no files read: two runs write byte-identical output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
