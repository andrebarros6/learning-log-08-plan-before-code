# Turn: turn-2.jsonl

cost $0.287 · 2 turns · 34s · success

## Tools

- Write ~/.claude/plans/do-item-5-on-toasty-sutton-of-82d74147-8324-47ed-9980-bec4068cd6f4.md

## Plan 1

# Plan: credit notes (backlog item 5)

## Context
When a bag arrives damaged, the terms (docs/wholesale-terms.md, "Damaged or missing coffee") say we credit its full value against the café's next invoice, with no cash refunds. Today Rui edits the invoice total in `data/invoices.csv`, which trips `store.check()`. The books are read-only to the code, so credits get their own record that leaves invoices untouched. First case, for later: Café Ponte, 1 kg Ribeira on LUM-2026-0213, reported 2026-11-19.

## The record: `data/credit_notes.csv`
Columns, and no others: `credit_note,date,invoice,lines,total_eur`.
- `credit_note`: its own series, `LUM-NC-2026-0001`, `-0002`, and so on.
- `invoice`: the invoice the coffee came on. The café comes from that invoice.
- `lines`: written like an invoice's, e.g. `Ribeira 1 kg @ 26`.
- `total_eur`: typed in by hand, like an invoice's total.
- I won't add Café Ponte's credit note, or any row, to `data/`. You add them by hand after merge.
- Open point: I'd create the file with just the header row, so the columns are there for you. It's one line to drop if you'd rather not have it. The loader treats a missing file as "no credit notes" either way.

## Where a credit goes (derived, never stated in the file)
- A credit note goes against the café's **first invoice dated on or after the credit note's date**.
- If the credit is more than that invoice, the rest goes against the next invoice, and so on.
- A credit that outruns every invoice on file is not refused. The remainder simply waits for invoices not yet in the books.
- Several credit notes are applied oldest first (date, then number), each taking up whatever room the earlier ones left.
- Assumption to confirm: I follow the rule literally, so an invoice that is already paid still counts as the "first invoice". Say if paid invoices should be skipped.

## Code changes
1. **`lume/store.py`**
   - Add a frozen `CreditNote` (number, date, invoice number, lines, total) and `load_credit_notes(path, invoices)`.
   - Reuse `parse_lines` and `to_cents`.
   - Add `check_credit_note(note, invoice)`. It fails loudly, in the style of `check`, when:
     - the invoice doesn't exist;
     - a line's coffee isn't on that invoice;
     - a line's price differs from the invoice's price for that coffee;
     - a line's kg is more than was invoiced;
     - `total_eur` doesn't match the lines.
   - The earlier "café mismatch" and "credit bigger than its invoice" checks are gone: the café is derived, and spilling over is allowed.
2. **`lume/invoicing.py`**
   - `credited(invoices, notes) -> dict[invoice number, cents]`, implementing the allocation above.
   - `amount_due(inv, credited)` is the invoice total minus what's credited against it.
   - `is_overdue` and `days_overdue` take an optional `credited` mapping, so existing callers and tests still work. An invoice whose `amount_due` is 0 is not overdue.
   - No new rates or thresholds, so no new constants.
3. **`lume/reminders.py`**
   - `reminders_due` skips an invoice that credits cover in full, via `is_overdue` or `amount_due`.
   - `reminder_email` shows the amount due. When a credit applies, it adds one plain sentence saying so. It's still signed `Inês` / `Torrefação Lume`.
4. **`lume/report.py`**: the table and total use `amount_due`. Fully covered invoices drop out.
5. **`lume/cli.py`**: load `credit_notes.csv` from `--data` (missing means none), compute `credited`, and pass it to the report and reminders.
6. **README, BACKLOG**: document the file and the allocation rule. Tick item 5 once merged.

Not in this plan: a credit-note command or printed document. If one comes later, it must be signed per CLAUDE.md.

## House rules checked (CLAUDE.md)
- Signed: the only café-facing text is the reminder, which stays signed.
- No percentages are involved.
- No new terms constants are needed.
- The late fee is untouched.

## Tests
They use made-up invoices and credit notes in `tests/`, and never numbers from the real books.
- `tests/conftest.py`: a `make_credit_note` helper.
- `tests/test_credit_notes.py`:
  - Parsing and loading.
  - Each refusal in `check_credit_note`: unknown invoice, unknown coffee, different price, too many kg, wrong `total_eur`.
  - Allocation: it lands on the first invoice on or after its date, spills over to the following invoice(s), applies several notes oldest first, and leaves a remainder when it outruns the invoices.
  - `amount_due`.
- Extend `tests/test_reminders_and_report.py`:
  - A fully covered invoice has no reminder and isn't in the overdue report.
  - A partly covered one shows the net amount.
- `tests/test_store.py`: the real books still load. It asserts nothing about specific credit notes.

## Verification
- `python -m pytest` passes.
- Manual check against a temporary copy of `data/` in the scratchpad, with a throwaway credit_notes.csv. `python -m lume overdue --data <copy>` and `reminders` show the net amounts and the skipped invoice. The real `data/` is not touched.


## Closing message

Here is the revised plan. I've updated the plan file and haven't changed any code.

**Record: `data/credit_notes.csv`**
- Columns are `credit_note,date,invoice,lines,total_eur`, and no others.
- Numbers run `LUM-NC-2026-0001`, `-0002` and so on, as their own series.
- The café comes from `invoice`.
- I won't add Café Ponte's credit note or any other row to `data/`. The loader treats a missing file as "no credit notes".

**Where a credit goes (derived, not stated in the file)**
- A credit note goes against the café's first invoice dated on or after the credit note's date.
- If the credit is more than that invoice, the rest goes against the next one, and so on.
- It is never refused. If it outruns every invoice on file, the remainder waits for invoices not yet in the books.
- Several credit notes apply oldest first, each taking whatever room the earlier ones left.

**Code**
- **`store.py`:** a `CreditNote` type and a loader. Loading refuses a credit note when:
  - the invoice doesn't exist;
  - a coffee isn't on that invoice;
  - the price differs from the invoice's;
  - the kg are more than were invoiced;
  - `total_eur` doesn't match the lines.
- **`invoicing.py`:**
  - A function that works out how much is credited against each invoice.
  - `amount_due(inv, credited)`.
  - `is_overdue` and `days_overdue` take an optional `credited` argument, so existing callers and tests keep working. An invoice with nothing left to pay isn't overdue.
- **`reminders.py`:** a fully covered invoice gets no reminder. A partly covered one shows the net amount plus a sentence about the credit, and the email is still signed.
- **`report.py` and `cli.py`:** the overdue report uses the net amounts, and the CLI reads `credit_notes.csv` from `--data`.
- The credit-note command is gone, and the plan notes that any future one would need the signature.

**Tests:** made-up invoices and credit notes only, never numbers from the real books. They cover each refusal, the allocation cases (first invoice on or after, spill-over, several notes, leftover), `amount_due`, and the reminder and report behaviour. The real-books test only checks that the books still load. I'll check the CLI by hand on a temporary copy of `data/`, so the real files stay untouched.

**Two things to confirm:**
1. I'd create `data/credit_notes.csv` with only the header row, so the columns are there for you. That's one line to drop if you'd rather it not exist until you add the first credit note.
2. I follow your rule literally, so an invoice that is already paid still counts as the "first invoice". If paid invoices should be skipped, say so.
