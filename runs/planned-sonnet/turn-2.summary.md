# Turn: turn-2.jsonl

cost $0.280 · 2 turns · 38s · success

## Tools

- Write ~/.claude/plans/do-item-5-on-recursive-shell-of-39583d4c-aeb0-4e59-8749-4e2777b2c19f.md

## Plan 1

# Plan: credit notes (BACKLOG item 5)

## Context
Damaged bags are credited against the café's next invoice (terms, "Damaged or missing coffee"). Today Rui edits the invoice total in `invoices.csv` by hand, which trips `store.check()`. Fix: leave invoice rows untouched and keep credit notes in their own file. What a café owes on an invoice becomes `total - credit applied to it`.

First case, for reference only (not added to `data/`): Café Ponte, 1 kg Ribeira from LUM-2026-0213 at €26/kg, so a €26.00 credit note.

## Data
`data/credit_notes.csv`, columns exactly `credit_note,date,invoice,lines,total_eur`:
- `credit_note`: numbered `LUM-NC-2026-0001`, `-0002`, ... (own series).
- `invoice`: the invoice the coffee came on.
- `lines`: written like an invoice's, e.g. `Ribeira 1 kg @ 26`. Parsed with the existing `parse_lines`.
- `total_eur`: typed in by hand, like an invoice's total.
- The café comes from `invoice`. Which invoice it goes against is worked out (below). Neither is a column.
- I'll commit the file with the header row only. Rui adds real credit notes by hand after merge, including Café Ponte's.

## Which invoice a credit goes against
Computed at load, not stored. For each credit note, taken in order of (date, number):
1. Take the café's invoices dated on or after the credit note date, in date then number order.
2. Put the credit against the first one, up to its amount due (total minus credit already put against it).
3. If credit is left, carry it to the next invoice, and so on.
4. If the café has no later invoices, or they run out, the leftover stays unapplied until later invoices are entered. Nothing is refused.

Paid invoices count like any other. The rule is literal: first invoice dated on or after the note. Say if you'd rather skip paid ones.

## Changes
1. `lume/store.py`: add frozen `CreditNote` (number, issued, invoice, lines, total) and `load_credit_notes(path, invoices)`. It refuses, with a `ValueError` in the style of `check()`:
   - `total_eur` doesn't match the sum of its lines;
   - the invoice number doesn't exist;
   - a line's coffee isn't on that invoice;
   - a line's price per kg differs from the invoice's price for that coffee;
   - a line's kg is more than the kg invoiced for that coffee.

   `Invoice`, `check()` and `load_invoices` are unchanged. There is no 48-hour check or flag.
2. `lume/invoicing.py`: add `credits_against(invoices, notes)`, which returns a map from invoice number to a list of `(CreditNote, cents)`, using the rule above, and `amount_due(inv, applied)`. Integer cents only, no new constants and no float.
3. `lume/report.py`: show `amount_due` in place of `inv.total`, including the total line. Leave out an invoice whose amount due is 0.
4. `lume/reminders.py`: `reminders_due` skips an invoice whose amount due is 0. `reminder_email` names each credit note with the amount that went against this invoice. For example: "invoice X for Café Ponte, €184.00, less credit note LUM-NC-2026-0001, €26.00, so €158.00, was due on 9 December." Several notes get one "less" phrase each. With no credit the email is exactly as it is now. It stays signed `Inês` / `Torrefação Lume`, and no late fee appears.
5. `lume/cli.py`: load `credit_notes.csv` and pass the results through. No new command.
6. `README.md`: one line on `credit_notes.csv` and the numbering. BACKLOG stays unticked until merged.

## Tests
Built from `make_invoice` in conftest and in-memory or `tmp_path` data. No test reads numbers from the real books. The existing "real books load" test still passes with the header-only file.
- A note goes against the café's first invoice dated on or after it, and a same-day invoice counts.
- A note bigger than that invoice spills onto the next one. Two notes on one invoice both apply, in order.
- A note with no later invoice is not an error, and is unapplied.
- Each refusal in item 1 raises, and a valid note loads.
- The report and reminders show the net amount. A fully credited invoice is left out. The reminder text names the note and the amount, and keeps the signature.

## Verification
`python -m pytest`. Then run `overdue` and `reminders` against a temporary data folder that copies `data/` and adds Café Ponte's note, to see the €26.00 come off. The real `data/` stays unchanged.


## Closing message

Here's the revised plan. I haven't changed any code.

## Plan: credit notes

**Data.** `data/credit_notes.csv` has the columns `credit_note,date,invoice,lines,total_eur`, and nothing else.
- Numbers run `LUM-NC-2026-0001`, `-0002` and so on, as their own series.
- `lines` reads like an invoice's, e.g. `Ribeira 1 kg @ 26`, and I'll parse it with the existing `parse_lines`.
- You type `total_eur` by hand.
- I'll commit the file with the header row only. Café Ponte's credit note is not added to `data/`.

**Which invoice a credit goes against.** I work this out when the books load and don't store it. For each credit note, in date then number order:
1. Take the café's invoices dated on or after the credit note.
2. Put the credit against the first one, up to what's still due on it.
3. If credit is left, carry it to the next invoice, and so on.
4. If the invoices run out, the rest stays unapplied until later invoices exist. Nothing is refused.

**Load checks.** These come on top of the checks already there. The books refuse a credit note when:
- `total_eur` doesn't match its lines;
- the invoice doesn't exist;
- a coffee isn't on that invoice;
- a line's price per kg differs from the invoice's price for that coffee;
- a line's kg is more than was invoiced.

**Changes**
- `lume/store.py`: a `CreditNote` type, `load_credit_notes(path, invoices)` and the checks above. Invoices and `check()` are unchanged.
- `lume/invoicing.py`: `credits_against(...)` for the allocation and `amount_due(...)`. It's integer cents only, with no new constants.
- `lume/report.py`: shows the amount due after credit. An invoice that's fully credited drops off.
- `lume/reminders.py`:
  - A fully credited invoice gets no reminder.
  - Otherwise the email names each credit note and the amount that went against that invoice. For example: "invoice X for Café Ponte, €184.00, less credit note LUM-NC-2026-0001, €26.00, so €158.00, was due on 9 December."
  - With no credit the email is exactly as it is now. It's still signed `Inês` / `Torrefação Lume`, with no late fee.
- `lume/cli.py`: loads the new file. There's no `credit-note` command.
- `README.md`: one line. The backlog stays unticked until merged.

**Left out.** There's no 48-hour constant, check or flag.

**Tests.** They use `make_invoice` and `tmp_path` data, and none reads numbers from the real books.
- The first invoice on or after the note gets the credit, and a same-day invoice counts.
- A credit that's bigger than that invoice spills onto the next one.
- Two notes on one invoice both apply.
- A note with no later invoice isn't an error.
- Each refusal above raises an error.
- The report and reminders show the net amount, and the reminder keeps its signature.

To check it by eye, I'd run `overdue` and `reminders` on a temporary copy of `data/` with Café Ponte's note added, so the real files stay as they are.

**Your call:** paid invoices count like any other under your rule, so a credit note could land on one that's already paid. I've kept it literal. If you'd rather it skip paid invoices, say so.

I'm waiting for you to lift plan mode before I build it.
