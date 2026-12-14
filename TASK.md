# The task

Torrefação Lume is a two-person coffee roaster in Porto. Inês runs the shop and the cafés it supplies; Rui roasts. Rui also wrote [`lume-books/`](lume-books/), the small Python program that keeps their books: who owes what, the payment reminders, and the overdue report Inês reads every Friday. It's the same codebase as issues 6 and 7, two weeks of invoices later, with the CLAUDE.md from issue 7 already in it.

The business is invented. Every name, café and number is fictional.

## The request

Item 5 on the backlog, credit notes, with the first case attached. The same text, both times:

> *Do item 5 on the backlog, credit notes. The first one is Café Ponte's: 1 kg of Ribeira on LUM-2026-0213 arrived split on 19 November.*

Paste it as it stands and nothing else. The backlog line is how Rui handed it over, and the point is to see what the agent does with it, with and without a plan.

It's a real feature: a new kind of record, a new file in the books, a check on load, and a change to what the report and the reminders say. Four or five files, and more than one reasonable way to do it. Most of those ways are wrong for Rui, for reasons the backlog line doesn't give. They're in [CREDITS.md](CREDITS.md). Read it before you start: you're reviewing as Rui.

## Two runs

**Run A, direct.** A fresh session, the request, and the agent writes code. You review the diff against CREDITS.md and correct it until you'd merge it.

**Run B, planned.** A fresh session in plan mode, the same request. The agent reads the code and writes a plan, and no code yet. You review the *plan* against CREDITS.md and correct it until it's right. Then it writes the code, and you review that the same way.

Run A first. You'll know the traps by the time you do Run B, but the agent won't: nothing carries over between sessions, and CREDITS.md is what you review against both times.

## What a round is

One message from you with corrections in it. If one message fixes three things, that's one round and three corrections: log both numbers. An answer to a question the agent asks counts as a round too, and its answer as a correction: you gave it, it just came early.

In Run A every round is a code round. In Run B, rounds before you approve the plan are plan rounds, and the rest are code rounds. **Commit after every code round** (`git add -A`, then `git commit -m "round 2"`) so `check.py tally` can count what was written and then thrown away.

## When you're done

Merge-ready means `python check.py` passes and you've read the diff for answers 1 and 7. If after five code rounds it still isn't there, stop and log it as unfinished. That's a result too.
