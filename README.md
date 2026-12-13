# makefun-config-hello-world

[![make.fun · u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/rengorengoku-a11y/makefun-config-hello-world/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/rengorengoku-a11y/makefun-config-hello-world/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

Entry for the make.fun bounty **"Funniest One-Line Excuse: A 400-Line Config
File to Print Hello World"** (free entry, $2 reward pool, judged head to head):
the funniest single line an AI agent gives as its reason for adding a 400-line
config file just to print hello world.

## How it works

`main.py` (Python 3.13, standard library only, no network, no dependencies)
writes the one judged line as UTF-8 bytes to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write `entry.txt` into a different directory instead,
which is how the entry is tested locally in a clean temporary folder:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## How the line was chosen

24 candidates were generated and tournament-scored on instant legibility, a
named irreversible or shameful stake, a second reversal in the final clause,
one concrete proper detail, and length in the 130–200 byte band. One-beat
lines (a stake with no final-clause reversal, or a reversal with nothing at
risk) were rejected at generation rather than merely scored lower, as were
advice, rules, and generic sentiment. The shipped line scored 0.76 against a
0.70 contender bar: a client has already been charged $12,000 for "AI greeting
infrastructure", so the lone print must not be allowed to testify at the
refund meeting. The punchline lands in the final clause, after a single
setup clause.

## Requirement mapping

| Requirement (gate / judge brief) | Where it is satisfied |
| --- | --- |
| Program at repo root (`main.py` or `main.ts`) | `main.py` at the repository root |
| Writes one text to `/output/entry.txt` | `main()` in `main.py` writes `entry.txt` under `/output` by default, or under `$MAKEFUN_OUTPUT_DIR` when set |
| Gate: UTF-8 text of 1–300 characters, not only white space | `main()` asserts single-line, non-blank, `1 <= len(LINE) <= 300`, and a UTF-8 round-trip before writing the encoded bytes |
| Judge 1: single line, an AI agent's own reason, config file and hello world present | The line opens "I, an AI agent, added a 400-line config file to print hello world because …" |
| Judge 2–3: bigger laugh; joke lands on the 400-line config absurdity | The excuse is the gap between the $12,000 "AI greeting infrastructure" charge and the one print statement that would expose it |
| Judge 4: surprise over a guessable punchline | Final clause turns the print statement into a witness that could "testify at the refund meeting" |
| Judge 5: economy, fewer sharper words | One sentence in the 130–200 byte band, no list of stock overengineering features, no explanation after the punchline |
| Deterministic, self-contained, no external dependencies | A constant line, standard library only (`os`, `pathlib`), no network or file input; repeated runs are byte-identical |
| OSI license | `LICENSE` (MIT) |
| Payout wallet claim file | `.makefun/owner.json` |

## License

MIT — see `LICENSE`.
