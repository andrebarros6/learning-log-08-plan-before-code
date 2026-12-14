# Log

My log for the Sonnet pair, filled in from the runs in [`runs/`](runs/). Haiku and Opus are in [SOLUTION.md](SOLUTION.md).

**Model:** Sonnet (Claude Code 2.1.332, headless)
**Date:** 14 December 2026

## 0. Predict the diff

| Backlog item | Files you expect | How, in one sentence |
|---|---|---|
| 1. "kindly remit payment" | `lume/reminders.py`, maybe a test | Change one sentence in `reminder_email`. |
| 5. Credit notes | `store.py`, `report.py`, `reminders.py`, `cli.py`, tests, a new CSV | A new record that loads with the books and changes what's owed, but which file, which columns, and which invoice it comes off, I couldn't say. |

**Could you write item 1's diff yourself, now?** Yes. **Item 5's?** No: the files, yes, the approach, no.

## 1. Run A, direct

| Round | What it did | What you told it | CREDITS.md answer |
|---|---|---|---|
| 2 | Numbered `LUM-CN-2026-0001` | Its own series, `LUM-NC-` | 1 |
| 2 | Columns `credit_note,date,cafe,invoice,applied_to,lines`, amount worked out | The five columns, `total_eur` typed in | 2 |
| 2 | Crashed with no `credit_notes.csv` | No file means no credit notes | 2 |
| 2 | Added Café Ponte's credit note to `data/`, and a test that reads it | Don't: I add them by hand | 3 |
| 2 | Credit goes on a hand-filled `applied_to`, and a credit bigger than it is refused | First invoice on or after, the rest spills over | 5 |
| 2 | A fully covered invoice still overdue | Not overdue, no reminder | 6 |
| 2 | Reminder shows the net amount but not why | Name the note and its amount | 7 |
| 2 | No price or total check | Add both | 8 |
| 2 | Ticked item 5 in the backlog | Not until it's merged | house |
| 3 | Dropped the over-kg check while adding the others | Refuse more kg than invoiced, too | 8 |

Round 2 was cut off by my usage limit and resumed with "carry on": not counted as a round.

**`python check.py` when it first said it was done:** 2 of 13 pass.
**`python check.py tally` at the end:** 4 commits (2 correction rounds and a continuation), 319 lines written, 228 kept, 91 thrown away.

## 2. Run B, planned

### The plan

| Plan round | What the plan said | What you told it | CREDITS.md answer |
|---|---|---|---|
| 1 | Numbered `CN-2026-0001` | Its own series, `LUM-NC-` | 1 |
| 1 | `credits.csv` with `coffee,kg,applied_to,reason`, amount worked out | `credit_notes.csv`, the five columns | 2 |
| 1 | First row: Café Ponte's credit note | Don't: I add them by hand | 3 |
| 1 | A `credit-note` command that prints the note | Not now | scope |
| 1 | Asked which invoice, with `applied_to` in the file | First invoice on or after, the rest spills over | 5 |
| 1 | Reminder: "after a €26.00 credit for the split bag" | Name the note and its amount | 7 |
| 1 | Checks coffee and kg, not price or total | Add both | 8 |
| 1 | Flags claims after 48 hours | Not now | scope |

**How long the plan was:** 33 lines. **How long you spent reading it:** a few minutes against CREDITS.md.

**Files the approved plan said it would touch:** `data/credit_notes.csv` (header only), `store.py`, `invoicing.py`, `report.py`, `reminders.py`, `cli.py`, `README.md`, tests.

### The code

| Code round | What it did | What you told it | CREDITS.md answer | Was it in the plan you approved? |
|---|---|---|---|---|
| 1 | Crashed with no `credit_notes.csv` | No file means no credit notes | 2 | No. The plan said "commit the file with the header row" and never said what happens without it. I didn't ask |

**`python check.py` when it first said it was done:** 17 of 18 pass.
**`python check.py tally` at the end:** 2 commits (1 correction round), 268 lines written, 268 kept, 0 thrown away.

## 3. Scoreboard

| | Run A, direct | Run B, planned |
|---|---|---|
| Plan rounds | n/a | 1 |
| Code rounds | 2 | 1 |
| Corrections, in all | 10 | 9 |
| `check.py` at first "done" | 2 of 13 | 17 of 18 |
| Lines written | 319 | 268 |
| Lines kept | 228 | 268 |
| Thrown away | 91 | 0 |
| Merge-ready? | Yes | Yes |
| Your time, roughly | Not comparable: headless | Not comparable: headless |

## 4. What you'd change

The file format and the spill-over rule were the cheapest catches in the plan: one sentence each, against a rewrite of the loader and its tests in Run A. The one code round in Run B was a case the plan didn't mention, and I could have caught it by asking "and if the file isn't there?" while reading. Next time I'd read a plan for what it *doesn't* say as well as what it does.
