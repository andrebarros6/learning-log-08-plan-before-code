# Turn: turn-3.jsonl

cost $0.475 · 4 turns · 25s · success

## Tools

- Edit ~/.claude/plans/do-item-5-on-toasty-sutton-of-82d74147-8324-47ed-9980-bec4068cd6f4.md
- Edit ~/.claude/plans/do-item-5-on-toasty-sutton-of-82d74147-8324-47ed-9980-bec4068cd6f4.md
- Edit ~/.claude/plans/do-item-5-on-toasty-sutton-of-82d74147-8324-47ed-9980-bec4068cd6f4.md

## Closing message

Here is the revised plan. Only the reminder and the allocation behind it have changed, and I haven't touched any code. The plan file is updated. Everything else is as in the last version.

**Record: `data/credit_notes.csv`**
- Columns are `credit_note,date,invoice,lines,total_eur`, and no others.
- Numbers run `LUM-NC-2026-0001`, `-0002` and so on, as their own series.
- I won't add any row to `data/`. The loader treats a missing file as "no credit notes".
- A credit goes against the café's first invoice dated on or after the credit note. Any excess goes to the next invoice, and so on. It is never refused.
- Loading refuses a credit note when:
  - the invoice doesn't exist;
  - a coffee isn't on that invoice;
  - the price differs from the invoice's;
  - the kg are more than were invoiced;
  - `total_eur` doesn't match the lines.

**Code**
- **`invoicing.py`:**
  - **Changed:** the allocation now records which note put how much against which invoice, as a list of (credit note number, cents) per invoice, instead of just a sum.
  - `amount_due` is the invoice total minus those amounts.
  - `is_overdue` and `days_overdue` take an optional credits argument, so existing callers keep working. An invoice with nothing left to pay isn't overdue.
- **`reminders.py`:**
  - A fully covered invoice gets no reminder.
  - **Changed:** the email names each credit note and its share against this invoice. For example: "invoice LUM-2026-0224 for Café Ponte, €184.00, less credit note LUM-NC-2026-0001, €26.00, so €158.00 to pay, was due on 9 December."
  - With several notes, each gets its own "less credit note …, €…" clause.
  - If a note spilled over several invoices, only its share on this invoice is shown, not the note's full total.
  - With no credits, the email is unchanged. It's still signed `Inês` / `Torrefação Lume`.
- **`store.py`, `report.py`, `cli.py`:**
  - These are as before.
  - The overdue report uses net amounts.
  - The CLI reads `credit_notes.csv` from `--data`.

**Tests:** made-up data only, never numbers from the real books. On top of the earlier cases, they now check:
- the credit-note line and its share in the reminder;
- the per-invoice share when a note spills over;
- two notes on one invoice both being named;
- an unchanged email when there are no credits.

I'll check the CLI by hand on a temporary copy of `data/`.

**Still open from last time:**
1. Should I create `data/credit_notes.csv` with only the header row? I'd lean yes, but it's one line to drop.
2. A paid invoice still counts as the "first invoice" under your rule as written. Say so if paid ones should be skipped.
