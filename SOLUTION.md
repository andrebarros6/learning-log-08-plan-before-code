# Solution

Credit notes, built six times: on three models, once straight to code and once from a plan I corrected first. My log for the Sonnet pair is in [LOG.md](LOG.md). Every plan, every correction I sent and the final diffs are in [`runs/`](runs/). The corrections are all worded from one list, [`runs/corrections.md`](runs/corrections.md), so the same mistake got the same sentence wherever it turned up.

## How the runs were done

Claude Code 2.1.332, headless (`claude -p`), on 14 December 2026. Each cell started in a fresh copy of `lume-books/` with its CLAUDE.md, the request and nothing else: no user settings, no MCP servers, and my own CLAUDE.md kept out. File edits and `python` commands were allowed without asking. Each correction was a new turn in the same session (`--resume`). The planned runs started in plan mode (`--permission-mode plan`) and stayed in it until I sent "That's right. Go ahead."

Three differences from your runs:

- **I corrected in rounds, after reading.** Headless, I can't interrupt mid-session. A round is one message with every correction I'd give at that point.
- **I knew CREDITS.md from the start of both runs**, because I wrote it. So did you, if you read it first. The agent didn't, in either run.
- **My usage limit ran out mid-round.** The 5-hour limit on my plan hit during the direct runs' second round, on Haiku and Sonnet. Both resumed after the reset with "You were cut off by a usage limit. Carry on." That's a continuation, not a correction, so it isn't counted as a round. It does sit in their commit history, and it probably adds to their thrown-away lines: Sonnet's half-finished edit had deleted two functions it then had to restore.

Each run is one sample. A model that planned well here might not next time.

## The first attempt

Both ways, every model understood the job: credit notes in a file of their own, invoices left alone, and the credit off a later invoice. All six found the right one, LUM-2026-0224, and none touched `invoices.csv`. What they got wrong was everything the backlog line doesn't say, and they got it wrong the same way whether they were planning or coding:

| Mistake (CREDITS.md answer) | Direct, in code | Planned, in the first plan |
|---|---|---|
| Their own numbering, not `LUM-NC-` (1) | 3 of 3 | 2 of 3 |
| Their own file name or columns (2) | 3 of 3 | 3 of 3 |
| Added Café Ponte's credit note to `data/` (3) | 3 of 3 | 3 of 3 |
| A fixed "applied to" invoice, or an error, instead of spill-over (5) | 3 of 3 | 2 of 3 |
| No check that the total matches the lines (8) | 3 of 3 | 3 of 3 |
| A credit-note command nobody asked for (scope) | 0 of 3 | 2 of 3 |

**So a plan doesn't make the agent understand the task better.** The planned runs had about as many things wrong as the direct ones. What changed is where I found them.

## Rounds, and what they cost

| | Haiku direct | Haiku planned | Sonnet direct | Sonnet planned | Opus direct | Opus planned |
|---|---|---|---|---|---|---|
| Plan rounds | n/a | 2 | n/a | 1 | n/a | 2 |
| Code rounds after the first build | 1 | 0 | 2 | 1 | 1 | 1 |
| Corrections, in all | 8 | 8 | 10 | 9 | 5 | 6 |
| `check.py` at first "done" | 2 of 13 | 18 of 18 | 2 of 13 | 17 of 18 | 7 of 18 | 17 of 18 |
| Lines written | 418 | 288 | 319 | 268 | 498 | 291 |
| Lines kept | 274 | 288 | 228 | 268 | 335 | 291 |
| **Thrown away** | **144** | **0** | **91** | **0** | **163** | **0** |
| Merge-ready at the end | Yes | Yes | Yes | Yes | Yes | Yes |
| Claude Code's cost estimate | $0.19 | $0.51 | $1.02 | $0.76 | $1.59 | $1.70 |

(`check.py` scores out of 13 are runs where a good credit note wouldn't load, so the five refusal checks couldn't be tested.)

## The part worth reading

**Every direct run threw away a third of what it wrote, and no planned run threw away a line.** The direct runs built a credit-notes feature, then rebuilt it: new file format, new numbering, new allocation, tests rewritten to match. The planned runs built it once. That's the asymmetry the issue is about, measured: the same seven or eight corrections cost one paragraph before the code and 90 to 160 lines after it.

**The plans were short.** 33 to 45 lines. Each one said which file, which columns, which invoice and what was out of scope, which is exactly where every wrong answer was. Reading one against CREDITS.md is a few minutes' work. A 250-line diff carries the same answers and hides them better: a wrong column name is one line among many, and it comes with passing tests.

**Plan revisions can lose things.** Twice, a corrected plan dropped something the earlier version had right. Opus's first plan named the credit note in the reminder; its revision said "less €26.00 credited", and it cost a third plan round. Its first plan also said "if the file is missing, no credit notes". When the revision switched to committing a header-only file, that line went, and the code crashed without the file. Sonnet's plan made the same switch and the same crash. Re-read the whole plan each round, not only the part you corrected.

**Planning didn't save rounds as much as it saved code.** Code rounds after the first build: 1, 2 and 1 direct against 0, 1 and 1 planned. The planned runs' code rounds were both one-liners (the missing-file case). The direct runs' rounds were rewrites.

**It isn't free.** On Haiku and Opus the planned run cost more by Claude Code's estimate. Each plan round re-reads the session, and the first build after approval is as big as a direct build. On Sonnet it cost less, because the direct run needed an extra round. The saving is your review time and the code nobody has to unwrite, not tokens.

**And the gate held.** Backlog item 1, the "kindly remit" wording, is a one-line change I could write before opening the file. A plan for it would be longer than the diff. Credit notes is a change nobody could predict from the backlog line: every model's first attempt, planned or not, differed from Rui on four or five points, none of which the code or the terms settle.

## Cost

Claude Code's own estimate, all six cells: Haiku $0.70, Sonnet $1.78, Opus $3.29, about $5.80 in all. On a subscription, that was plan usage instead, and it was enough to hit the 5-hour limit once. A turn took 25 seconds (a plan revision) to about three minutes (a first build).
