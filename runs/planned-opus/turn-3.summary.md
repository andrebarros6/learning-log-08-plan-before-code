# Turn: turn-3.jsonl

cost $0.714 · 7 turns · 26s · success

## Tools

- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md
- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md
- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md
- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md
- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md
- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md

## Closing message

I've updated the plan so the reminder names each credit note and how much of it went against that invoice. Still no code changes. Here it is again in full.

**Why:** a damaged bag is credited against the café's next invoice. Today that means editing `invoices.csv` by hand, which fails the total check. Credit notes get their own file instead, and invoice totals stay untouched.

**The file:** `data/credit_notes.csv`, columns `credit_note,date,invoice,lines,total_eur`, added with only the header row. I won't add Café Ponte's credit note; you'll enter it by hand after merge. The café comes from `invoice`, and the invoice the credit goes against comes from the date.

**Loading (`store.py`):** each credit note is checked as the books load. The books are refused if a credit note:
- is at a different price from its invoice;
- has a `total_eur` that doesn't match its lines;
- is for a coffee that isn't on that invoice;
- credits more kg than were invoiced, counting earlier credit notes on the same invoice;
- names an invoice that doesn't exist.

**Applying credits (`invoicing.py`):**
- A credit goes against the café's first invoice dated on or after the credit note. Anything over that invoice's total goes to the next one, and so on.
- A credit is never refused. If the café has no invoice left to take it, it waits for the next one.
- For each invoice, the code records which credit notes went against it and how much of each. So a credit note split across two invoices shows the right part on each.
- What's owed on an invoice is its total minus those credits.

**What the café and Inês see:**
- **Overdue report:** the Amount column and the total show what's owed, with no late fee added. An invoice the credits cover in full drops off the list.
- **Reminder email:**
  - A fully covered invoice gets no reminder.
  - A credited one names each credit note and how much of it went against this invoice: "…invoice LUM-2026-0224 for Café Ponte, €158.00 (€184.00 less credit note LUM-NC-2026-0001, €26.00), was due on 9 December…".
  - With two credit notes on one invoice it reads "(€184.00 less credit note A, €26.00, and credit note B, €30.00)".
  - It's still signed Inês / Torrefação Lume.
- **`cli.py`:** loads the new file.

**Tests:** built in memory, with no numbers read from `data/`. They cover:
- each refusal above;
- the "on or after" rule, including an invoice dated the same day as the credit note;
- credit never touching another café's invoices;
- a credit carrying over two invoices, with each invoice getting the right part;
- a credit with no invoice to go against;
- the report amounts;
- the reminder wording, including each reminder showing only its own part of a split credit note.

The existing test that the real books load will also load the empty credit notes file.

**How I'll check it:**
- `python -m pytest`.
- The overdue report on the real data should come out exactly as it does today.
- In a scratch copy of `data/` with Café Ponte's row added (`LUM-NC-2026-0001,2026-11-19,LUM-2026-0213,Ribeira 1 kg @ 26,26`):
  - LUM-2026-0224 should show €158.00 on the overdue report, and LUM-2026-0213 should still show €184.00.
  - The 10 December reminder for LUM-2026-0224 should say "€158.00 (€184.00 less credit note LUM-NC-2026-0001, €26.00)".

`BACKLOG.md` stays unticked until it's merged.

**Still to raise with João:** LUM-2026-0224 was probably sent to him at €184, and its reminder on 10 December would also have said €184.

The plan is in `~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md`. Shall I go ahead?
