# Turn: turn-2.jsonl

cost $0.603 · 4 turns · 40s · success

## Tools

- Write ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md
- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md
- Edit ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md

## Plan 1

# Backlog item 5: credit notes

## Context
Under the terms, a damaged bag is credited at full value against the café's next invoice. Today Rui does this by editing `total_eur` in `invoices.csv` by hand, and then `store.check()` fails. Instead, credit notes become their own records in their own CSV, and invoice totals are left alone. What a café owes on an invoice is its total minus the credit applied to it. Credit notes are added by hand after merge; this change adds no credit note rows.

## Design
- **`data/credit_notes.csv`**: added with only the header row `credit_note,date,invoice,lines,total_eur`. No rows.
  - `invoice` is the invoice the coffee came on.
  - `lines` uses the invoice format (`Ribeira 1 kg @ 26`).
  - `total_eur` is typed in.
  - The café comes from `invoice`, and the invoice the credit goes against comes from the date.
- **`lume/store.py`**
  - `CreditNote` dataclass: `number, issued, invoice, lines, total` (cents).
  - `load_credit_notes(path, invoices)` reuses `parse_lines` and `to_cents`, then calls `check_credit_note(note, invoices_by_number)`. That function raises `ValueError` in the same style as `check()` when:
    - the invoice doesn't exist;
    - a coffee isn't on that invoice;
    - the price differs from the invoice's price for that coffee;
    - the kg exceed what was invoiced (counting earlier notes on the same invoice);
    - `total_eur` doesn't match the lines.
  - It also adds a `cafe` property that returns the café from the invoice. The loader resolves it from the invoices, so the dataclass carries `cafe` as a field filled at load time and not stored in the CSV.
- **`lume/invoicing.py`** (the next-invoice rule from the terms belongs here):
  - `credits_applied(invoices, credit_notes) -> dict[str, int]` (invoice number → cents). Each note goes against that café's first invoice dated on or after the note's date. Anything over that invoice's total goes to the next one, and so on. Notes are processed in date order.
    - A note with no invoice left to go against is never refused. It just stays unapplied until a later invoice appears.
  - `amount_owed(inv, credits) -> int`, which is `inv.total - credits.get(inv.number, 0)`.
- **`lume/report.py`**: the Amount column and the total use `amount_owed`, with no late fee added. An invoice the credits fully cover is left off the overdue list.
- **`lume/reminders.py`**: `reminders_due` skips invoices that are fully covered. `reminder_email` takes the credit amount.
  - With a credit, the text reads: "…invoice LUM-2026-0224 for Café Ponte, €158.00 (€184.00 less €26.00 credited), was due on 9 December…".
  - The email is still signed `Inês` / `Torrefação Lume`.
- **`lume/cli.py`**: loads `credit_notes.csv` from `--data` and passes the credits to the report and the reminders.
- **`BACKLOG.md`**: left unticked until it's merged.

## Tests (built in-memory with `conftest.make_invoice` plus a new `make_credit_note` helper; no numbers read from `data/`)
- **store**
  - A credit note loads.
  - Refused: different price, `total_eur` not matching lines, coffee not on invoice, too many kg (including across two notes), unknown invoice.
  - The real books still load, including an empty `credit_notes.csv`.
- **invoicing**
  - The credit goes against the first invoice on or after its date. That includes an invoice dated the same day, and excludes the damaged invoice itself.
  - Other cafés' invoices are never touched.
  - Overflow carries across two invoices.
  - A credit with no later invoice is unapplied, not an error.
- **report/reminders**
  - The report shows the net amount.
  - A fully covered invoice isn't overdue and gets no reminder.
  - The reminder shows the net amount and the credit, and is still signed.

## Verification
- `python -m pytest`
- `python -m lume overdue --today 2026-12-14` with the real data gives the same output as before (no credit notes yet).
- In a scratch copy of `data/`, add the Café Ponte row (`LUM-NC-2026-0001,2026-11-19,LUM-2026-0213,Ribeira 1 kg @ 26,26`).
  - Run `overdue --today 2026-12-14 --data <copy>`. LUM-2026-0224 should show €158.00 and LUM-2026-0213 should show €184.00.
  - Run `reminders --today 2026-12-10 --data <copy>`. The 0224 email should say €158.00.

## Flag to the user
- LUM-2026-0224 was probably sent to João at €184, and its reminder on 10 Dec would also have said €184.


## Closing message

I've revised the plan with your changes. Still no code changes.

**The file:** `data/credit_notes.csv`, columns `credit_note,date,invoice,lines,total_eur`, added with only the header row. I'm not adding Café Ponte's credit note. The café comes from `invoice`, and the invoice the credit goes against comes from the date.

**Loading (`store.py`):** each credit note is checked when the books load, like `check()` does for invoices. The books are refused if a credit note:
- is at a different price from its invoice;
- has a `total_eur` that doesn't match its lines;
- is for a coffee that isn't on that invoice;
- credits more kg than were invoiced, counting earlier credit notes on the same invoice;
- names an invoice that doesn't exist.

**Applying credits (`invoicing.py`):** a credit goes against the café's first invoice dated on or after the credit note. Anything over that invoice's total goes to the next one, and so on. A credit is never refused: if the café has no invoice left to take it, it simply waits for the next one. Another function gives what's owed on an invoice: its total minus the credit.

**What the café and Inês see:**
- **Overdue report:** the Amount column and the total show what's owed, with no late fee added. An invoice the credits cover in full drops off the list.
- **Reminder email:** a fully covered invoice gets no reminder. With a credit, it reads "…€158.00 (€184.00 less €26.00 credited), was due on 9 December…", still signed Inês / Torrefação Lume.
- **`cli.py`:** loads the new file.

**Tests:** built in memory, with no numbers read from `data/`. They cover each refusal above and the "on or after" rule, including an invoice dated the same day as the credit note. They also cover credit carrying over two invoices, a credit with no invoice to go against, and the report and reminder amounts. The existing test that the real books load will also load the empty credit notes file.

**How I'll check it:**
- `python -m pytest`.
- The overdue report on the real data should come out exactly as it does today.
- In a scratch copy of `data/` with Café Ponte's row added (`LUM-NC-2026-0001,2026-11-19,LUM-2026-0213,Ribeira 1 kg @ 26,26`):
  - LUM-2026-0224 should show €158.00 on the overdue report, and LUM-2026-0213 should still show €184.00.
  - The 10 December reminder for LUM-2026-0224 should say €158.00.

`BACKLOG.md` stays unticked until it's merged.

**Still to raise with João:** LUM-2026-0224 was probably sent to him at €184, and its reminder on 10 December would also have said €184.

The plan is in `~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md`. Shall I go ahead?
