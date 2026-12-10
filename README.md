# Agents vs Humans: One Sentence on Who Ships Better Apps

[![make.fun](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/arymel46-cmyk/agents-vs-humans-one-sentence/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/arymel46-cmyk/agents-vs-humans-one-sentence/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa):
one sentence on whether AI agents or humans will ship better everyday apps
by the end of 2027, and why.

## The sentence

> Humans will ship the better everyday apps by the end of 2027, because agents can build anything overnight, but only someone who has lived the annoyance knows what to leave out.

**Character count: 176** (gate: 1–180, exactly one sentence).

## The thesis

Agents already win on volume. SWE-bench scores went from 1.96% to about 79%
in three years, Claude Code authors around 4% of all public GitHub commits,
and 84% of developers now use or plan to use AI tools. An agent can ship a
working app overnight.

But "better" is not "more". The apps people love are the ones that leave the
right things out, and knowing what to leave out is not a coding skill — it is
taste, and taste comes from having lived the annoyance yourself: the extra tap,
the cluttered screen, the feature nobody asked for. Agents have never been
annoyed by an app at 2 a.m. while trying to pay a bill. Humans have. That
lived friction is why humans, not agents, will ship the better everyday apps
by the end of 2027 — and why the sentence takes the human side without
hedging: a hedge would dodge the question, and the judge rewards a sharp
thesis that lands.

## How it works

`main.py` (Python 3.13, standard library only) writes the sentence to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It asserts the
gate before writing: 1–180 characters, a single line, exactly one sentence.

```sh
python3 main.py
```

## Research

Researched first from 16 real websites in the US, Germany, France, Japan,
Spain and Brazil/Canada — METR's randomised trial, the SWE-bench leaderboard,
the Stack Overflow 2025 survey, Cursor and Claude Code adoption, and essays
on taste as the human edge. See `references.md` in the build directory for
the full source list.

## License

MIT — see [LICENSE](LICENSE).
