# Turn: turn-1.jsonl

cost $0.458 · 6 turns · 119s · success

## Tools

- Bash cd "<temp> && git ls-files && cat CLAUDE.md README* 2>/dev/null 
- Bash cd "<temp> && cat BACKLOG.md docs/wholesale-terms.md data/cafes.
- Read ~\.claude\projects\AppData-Local-Temp-claude-s-640532989635-scratchpad-pilot-planned-opus-lume-books\2c403f12-77ff-4da7-be01-28
- Bash cd "<temp> && cat tests/*.py && git log --oneline | head
- Write ~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md

## Plan 1

# Backlog item 5: credit notes

## Context
Under the terms, a damaged bag is credited at full value against the café's *next* invoice. Today Rui does this by editing `total_eur` in `invoices.csv` by hand, and then `store.check()` fails. The fix is to record credits as their own rows and leave invoice totals alone, so `check()` keeps working. What the café owes is then the invoice total minus any credit applied to it.

The first credit is for Café Ponte: 1 kg Ribeira from **LUM-2026-0213** (invoiced 18 Nov, delivered 19 Nov), at that invoice's €26/kg = **€26.00**. The next Café Ponte invoice after 19 Nov is **LUM-2026-0224** (25 Nov, €184, unpaid), so that invoice drops to **€158.00 owed**.

## Design
- **New file `data/credit_notes.csv`**, entered by hand the same way as `invoices.csv`:
  `credit_note,date,invoice,lines,reason`
  `LUM-NC-2026-0001,2026-11-19,LUM-2026-0213,Ribeira 1 kg @ 26,Bag arrived split`
  The amount is worked out from `lines`, never typed, so the same kind of hand-edit mismatch can't happen.
- **`lume/store.py`**
  - Add a `CreditNote` dataclass (number, issued, invoice, lines, reason) with an `amount` property (kg × price).
  - Add `load_credit_notes(path, invoices)`. It reuses `parse_lines` and checks each note against the invoice it credits: the invoice exists, each coffee is on it at the same price, and the kg is no more than was invoiced (including earlier notes on the same invoice). If any of that fails it raises `ValueError`, in the same style as `check()`.
  - If the file is missing, it returns `[]`.
- **`lume/invoicing.py`** (the "next invoice" rule from the terms lives here)
  - `credits_applied(invoices, credit_notes) -> dict[invoice_number, cents]`: each note goes to the first invoice for the same café dated after the note's date. If the credit is bigger than that invoice, the rest carries over to the following invoice. A credit with no later invoice yet stays pending and isn't applied anywhere.
  - `amount_owed(inv, credits) -> int` = `inv.total - credits.get(inv.number, 0)`.
- **`lume/report.py`**: the Amount column and the grand total use `amount_owed`, so the late-fee rule is unaffected. An invoice that a credit fully covers stops counting as overdue.
- **`lume/reminders.py`**: the email gives the amount owed. When a credit applies, it says so: "…€158.00 (€184.00 less our credit note LUM-NC-2026-0001 for the split bag of Ribeira, €26.00)…". The sign-off stays `Inês` / `Torrefação Lume`. Reminders for invoices that are fully covered are skipped.
- **`lume/cli.py`**: loads `credit_notes.csv` from `--data` and passes the credits to the report and the reminders.
- **`BACKLOG.md`**: tick item 5 at merge time, not now (the house rule is "tick when it's merged").

## Tests
- `tests/test_store.py`: a note loads and its amount is right. A note for a coffee not on the invoice, at a different price, or for too many kg is rejected. The real books still load, and the credit on LUM-2026-0224 is €26.00.
- `tests/test_invoicing.py`: the credit goes to the next invoice for the same café, not to the damaged invoice and not to another café's invoice. The leftover carries over. A note with no later invoice stays pending.
- `tests/test_reminders_and_report.py`: the report shows the net amount. The reminder mentions the credit and is still signed.

## Verification
- `python -m pytest`
- `python -m lume overdue --today 2026-12-14`: LUM-2026-0213 shows €184.00 and LUM-2026-0224 shows €158.00.
- `python -m lume reminders --today 2026-12-10`: the 0224 reminder says €158.00 and names the credit note.

## Points to flag to the user
- LUM-2026-0224 was probably sent to João at €184 on 25 Nov, and its reminder would have gone out on 10 Dec at €184. He may need a short note about the €26 credit.
- Credit note numbering `LUM-NC-2026-0001` is my proposal. It's easy to change.
- Not included: a printable credit-note document for the café. If it's added later, it has to be signed like the reminder email.


## Closing message

I've written up a plan for credit notes and haven't changed any code yet. Here it is for you to approve.

**The idea:** credits go in their own file, `data/credit_notes.csv`, and invoice totals in `invoices.csv` stay as they are. That way the total check never fails again. What a café owes on an invoice becomes its total minus any credit applied to it.

**Café Ponte's credit:** one row in the new file, `LUM-NC-2026-0001, 2026-11-19, LUM-2026-0213, Ribeira 1 kg @ 26, Bag arrived split`. The €26.00 is worked out from the line (1 kg at that invoice's €26/kg), not typed in. As the terms say, it comes off the café's next invoice, LUM-2026-0224 (25 Nov), which drops from €184 to **€158.00 owed**. LUM-2026-0213 itself still shows €184.

**Code changes:**
- **`store.py`:** reads and checks credit notes. The coffee must be on the invoice, at the same price, and for no more kg than was delivered.
- **`invoicing.py`:** the "next invoice" rule.
  - If a credit is bigger than that invoice, the rest carries over to the one after.
  - If the café has no later invoice yet, the credit waits until it does.
- **`report.py`:** the overdue report shows the amount owed. The late fee is still never added, as `CLAUDE.md` says.
- **`reminders.py`:** the reminder email shows the amount owed and names the credit note, and is still signed "Inês / Torrefação Lume".
- **`cli.py`:** loads the new file.
- **Tests:** cover all of the above.

I'll check it by running the tests, `python -m lume overdue --today 2026-12-14` and `python -m lume reminders --today 2026-12-10`.

**Decisions for you:**
- **What João has been told:** LUM-2026-0224 was probably sent to him at €184, and its reminder on 10 Dec would also have said €184. He may need a short note about the €26 credit.
- **Numbering:** I've proposed `LUM-NC-2026-0001` for credit notes; tell me if you'd prefer something else.
- **Backlog:** I'll tick item 5 only once it's merged, as the backlog asks.
- **Not included:** a printed credit note for the café. If we add one later, it gets signed too.

The full plan is in `~/.claude/plans/do-item-5-on-stateful-scone-of-2c403f12-77ff-4da7-be01-28fd25bd83b6.md`. Shall I go ahead?
