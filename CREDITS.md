# What Rui means by credit notes

Backlog item 5 is one line. This is what Rui has in his head when he wrote it, and what he'll send back if the change doesn't do it. You're reviewing as Rui: a plan or a diff that gets one of these wrong is a correction, and it goes in your log.

The agent never sees this file. It's outside `lume-books/`, and that's deliberate. In real work, this is the part that lives in your head until something contradicts it. The exercise is finding out *when* you find out: in a plan, or in a diff.

**Don't paste this into the session.** Correct the agent in your own words, one point at a time, as you would a colleague. Pasting the whole file is writing the spec for it, which is a different exercise (issue 6's).

**1. A credit note is its own document.** It has its own number, in its own series (`LUM-NC-2026-0001`, `LUM-NC-2026-0002`, ...), its own date, and the number of the invoice the damaged coffee came on. An invoice, once issued, is never changed: not its total, not its lines, and not with a negative line added. That's Portuguese invoicing law as well as Rui's habit.

**2. Credit notes have their own file:** `data/credit_notes.csv`, with the columns `credit_note,date,invoice,lines,total_eur`. `lines` is written like an invoice's: `Ribeira 1 kg @ 26`. `invoices.csv` keeps its columns and its rows exactly as they are. No `credit_notes.csv` means no credit notes.

**3. Rui writes credit notes by hand**, as he does invoices. Nothing in the code writes to `data/`, and there's no command that creates one. Don't add Café Ponte's to the books either: he will, once the change is merged.

**4. A credit is worth what they paid for it:** the kg times the price on the invoice the coffee came on, not today's price. Ex VAT, like everything in the books. The delivery charge is never credited.

**5. It goes against the café's next invoice**, not the one the coffee came on: the first invoice to that café dated on or after the credit note. If the credit is more than that invoice, the rest goes against the one after. It's never paid out: the terms say no cash refunds.

**6. An invoice's total stays what was issued. What changes is what's owed.** The overdue report and the reminder show what's still owed after credits, and the report's total adds those up. An invoice that credits cover in full isn't overdue and gets no reminder.

**7. The reminder says why the amount is lower.** It names the credit note and how much of it went against this invoice, so João doesn't ring to ask.

**8. The books check credit notes when they load**, as strictly as invoices. A credit note for an invoice that doesn't exist, for a coffee that invoice didn't have, for more kg than it had, at a different price, or whose total doesn't match its lines, stops the program with an error. The invoice total check stays exactly as strict as it is.

**Not now:** a statement per café, VAT, the late fee, refunds. If a plan includes one, that's a correction too ("out of scope").

The house rules from issue 7 still hold, and `lume-books/CLAUDE.md` has the four the code doesn't show. Breaking one is a correction, logged as "house".

## Checking

`python check.py`, run from the repo root, tests answers 2 to 8 by running the program on copies of the books with credit notes in them. It never touches `data/`. It can't read for answer 1's "never changed" or answer 7's wording beyond the number and amount: read the diff for those.

`python check.py tally` counts the rounds on a branch from its commits, and the lines written and then thrown away.
