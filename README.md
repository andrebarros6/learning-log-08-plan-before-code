# Learning Log · Exercise 08: Plan before code

**Issue 8 of 30 · Coding with agents** · [Read the issue](https://barrosbuilds.com/log) · [All exercises](https://github.com/andrebarros6/learning-log)

**Kind:** inside Claude Code · **Needs:** Claude Code (a paid Claude plan, Pro or above, or an Anthropic API key), git, Python 3.10+ · **Cost:** covered by a Pro plan's usage; on an API key, about $2 for both runs on Sonnet and $4 on Opus (Claude Code's own estimate, December 2026)
<!-- COST: provisional, scaled from issues 6 and 7. Replace with the pilot's figures before this repo goes public. -->

The same feature twice: once straight to code, once from a plan you correct first. Count the rounds each one takes.

---

## The theory

Correcting a wrong plan costs a sentence. Correcting wrong code costs a review, a round of changes, another review, and the risk that you miss something because the diff was long and mostly fine.

That asymmetry is the whole argument for planning first. When an agent has misunderstood the task, the misunderstanding is already there before it writes a line: in which files it means to touch, how it means to store things, what it thinks is out of scope. A plan puts that on the page where you can read it in a minute. Without one, you find it in the diff, spread across four files and wrapped in tests that pass.

What a plan worth reviewing contains:

- **The files it will touch**, and what changes in each. If a file you expected is missing, or one you didn't expect is there, that's the first question.
- **The approach**: the data shape, where the new logic lives, what it changes about existing behaviour.
- **What it won't do.** An explicit out-of-scope list is where you catch scope creep before it's code.

The review is the point, not the plan. You're checking the *approach*, not the wording: does this agent understand the task the way you do? If it doesn't, this is the cheapest place to find out.

## What you'll do

1. **Predict two diffs.** Before anything else, for a one-line fix and for credit notes.
2. **Run A, direct.** Credit notes, straight to code. Review against what Rui means, correct until you'd merge it, and count the rounds.
3. **Run B, planned.** The same request in plan mode. Correct the plan, then the code. Count again.

## When this is not the right tool

**For a small, obvious change, planning is ceremony.** The test: could you confidently predict the diff yourself? If you can, ask for the change and read the diff. A plan for a one-line wording fix is longer than the fix. Step 1 is there to show you the difference before you need it.

---

## Setup

1. **Install Claude Code**, following the [quickstart](https://code.claude.com/docs/en/quickstart), if you haven't already. The free plan doesn't include it.
2. **Clone the repo and check the codebase runs:**

```bash
git clone https://github.com/andrebarros6/learning-log-08-plan-before-code
cd learning-log-08-plan-before-code/lume-books
python -m pip install pytest
python -m pytest                              # 28 passed
cd ..
python check.py                               # mostly FAIL: nothing is built yet
```

On some systems `python` is `python3` (or `py` on Windows).

**Always run Claude Code from inside `lume-books/`**, not the repo root. The root has Rui's answers and the check, and the agent mustn't see them.

**Your own CLAUDE.md.** `lume-books/` has its own: the four house rules from issue 7. If you keep one in your home folder (`~/.claude/CLAUDE.md`), Claude Code loads that too. Type `/memory` in a session to see what's loaded. Move yours aside for this exercise, or note in LOG.md that it was there.

What's in the repo:

| Path | What it is |
|---|---|
| [`TASK.md`](TASK.md) | The business, the request, the two runs, and what counts as a round. **Read it first** |
| [`CREDITS.md`](CREDITS.md) | What Rui means by credit notes: eight answers the backlog line doesn't give. You review as Rui |
| [`check.py`](check.py) | The mechanical half of Rui's review. Runs the program on copies of the books with credit notes in them. Also counts rounds |
| [`LOG.md`](LOG.md) | Your log: predictions, both runs, the scoreboard |
| [`lume-books/`](lume-books/) | The codebase: a coffee roaster's books, as in issues 6 and 7, two weeks later |

## Run it

### 1. Predict two diffs

Read [`lume-books/BACKLOG.md`](lume-books/BACKLOG.md). For item 1 (the "kindly remit" wording) and item 5 (credit notes), write in table 0 of LOG.md which files you'd expect each change to touch, and how. Then answer the question under the table honestly.

Item 1 is the control. You can probably write its diff now, which is exactly when a plan isn't worth it. If you like, do it directly in a session and check your prediction: it takes two minutes. Then `git restore .` before the next step.

### 2. Run A, direct

```bash
cd lume-books
git switch -c direct
claude
```

Check the model with `/model` and note it in LOG.md. Paste the request from [TASK.md](TASK.md), exactly as it is. Approve what it asks, reading each request first.

When it says it's done, review it before you say anything:

```bash
cd ..
python check.py              # answers 2 to 8, by number
git -C lume-books diff main  # and read the rest: answers 1 and 7 are yours to check
```

Run `python check.py` once here and note the score: that's the "first done" number. Then commit (`git add -A`, `git commit -m "round 1"`), and give your corrections in the session, in your own words. Log each one in table 1. Commit after each round, check again, and repeat until it passes and you'd merge it.

Finish with `python check.py tally` and fill in the last line of table 1.

### 3. Run B, planned

Back to `main`, a new branch, a fresh session:

```bash
cd lume-books
git switch main
git switch -c planned
claude
```

**Switch to plan mode before you paste anything**: press Shift+Tab until the line under the prompt says plan mode is on. In plan mode the agent reads the code and writes a plan, but doesn't edit files. Paste the same request.

Read the plan against CREDITS.md, slowly. This is the step the exercise exists for. For each thing it gets wrong, tell it, and ask for the plan again. Claude Code offers to start when the plan is ready: say no and type your corrections. Log each plan round in table 2. **Don't approve it until it's right.**

When it is, approve it, let it write the code, and review it exactly as in Run A: `check.py`, the diff, a commit per round, then the tally.

Fill in the scoreboard, table 3.

## Checking your work

```bash
git switch solution
```

`SOLUTION.md` has my runs on three models, both ways, with every plan, every correction and the diffs in `runs/`. **Compare your scoreboard with mine.** Then look at your code rounds in Run B: was each one something the plan showed and you missed, or something no plan would have shown?

## Bring your own repo

`lume-books` is scaffolding. **The exercise is the next real feature you build.**

1. Predict its diff first. If you can, skip the plan, and you've saved a step.
2. If you can't, plan it first. Read the plan for files, approach and scope, and correct it before you approve it.
3. Keep the round count for both kinds, for a couple of weeks. It tells you where your own line between "obvious" and "plan it" sits.

---

## Questions, corrections, things that broke

[Discussions on the hub repo](https://github.com/andrebarros6/learning-log/discussions) are one place for all exercises.

Found a step that's gone stale because a tool changed? Open an issue here. Corrections are genuinely welcome; things breaking in public is the format.

## Licence

MIT. See [LICENSE](LICENSE). The exercise is yours to keep.
