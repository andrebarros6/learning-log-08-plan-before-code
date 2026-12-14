# Log

Fill this in as you go. It's what you'll compare against the `solution` branch.

**Model:** <!-- what Claude Code says it's using: type /model in the session -->
**Date:**

## 0. Predict the diff

Before either run. For each backlog item, which files you'd expect the change to touch, and in a sentence, how. No looking at the code beyond what you've read already.

| Backlog item | Files you expect | How, in one sentence |
|---|---|---|
| 1. "kindly remit payment" | | |
| 5. Credit notes | | |

**Could you write item 1's diff yourself, now?** **Item 5's?**

## 1. Run A, direct

Branch `direct`. One row per correction; one round can have several.

| Round | What it did | What you told it | CREDITS.md answer |
|---|---|---|---|
| 1 | | | |

**`python check.py` when it first said it was done:** of pass.
**`python check.py tally` at the end:** rounds, lines written, kept, thrown away.

## 2. Run B, planned

Branch `planned`.

### The plan

What the first plan got wrong, and what you told it. Then each later version of the plan.

| Plan round | What the plan said | What you told it | CREDITS.md answer |
|---|---|---|---|
| 1 | | | |

**How long the plan was** (lines, roughly), and **how long you spent reading it:**

**Files the approved plan said it would touch:**

### The code

| Code round | What it did | What you told it | CREDITS.md answer | Was it in the plan you approved? |
|---|---|---|---|---|
| 1 | | | | |

**`python check.py` when it first said it was done:** of pass.
**`python check.py tally` at the end:** rounds, lines written, kept, thrown away.

## 3. Scoreboard

| | Run A, direct | Run B, planned |
|---|---|---|
| Plan rounds | n/a | |
| Code rounds | | |
| Corrections, in all | | |
| `check.py` at first "done" | | |
| Lines written | | |
| Lines kept | | |
| Thrown away | | |
| Merge-ready? | | |
| Your time, roughly | | |

## 4. What you'd change

Two or three sentences. Which correction was cheaper in the plan than it would have been in the diff? Did a code round in Run B catch something the plan didn't show, and could the plan have? And for your own next feature: would you have predicted its diff?
