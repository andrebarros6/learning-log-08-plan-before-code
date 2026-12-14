# Turn: turn-1.jsonl

cost $0.215 · 20 turns · 56s · success

## Tools

- Glob **/*
- Grep credit note|LUM-2026-0213|Ponte
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Grep ^invoice,|Café Ponte
- ToolSearch
- Write ~/.claude/plans/do-item-5-on-toasty-sutton-of-82d74147-8324-47ed-9980-bec4068cd6f4.md

## Plan 1

# Plan: credit notes (backlog item 5)

## Context
When a bag arrives damaged, the terms (docs/wholesale-terms.md, "Damaged or missing coffee") say we credit its full value against the café's next invoice, with no cash refunds. Today Rui edits the invoice total in `data/invoices.csv`, which trips `store.check()` ("total doesn't match its lines"). The books are read-only to the code (`lume/store.py` docstring), so the credit needs its own record that leaves invoices untouched.

First case: Café Ponte, 1 kg Ribeira on LUM-2026-0213 (delivered 2026-11-18, `Ribeira 2 kg @ 26`), bag split, reported 2026-11-19. That is within 48 h of delivery, so it qualifies. Credit = 1 × €26.00 = €26.00.

## Open question (needs the user's answer before implementing)
Which invoice carries the credit? "Next invoice" after the 19 Nov report is **LUM-2026-0224** (25 Nov, €184.00, unpaid). 0236 (2 Dec) is also unpaid. Recommendation: **0224**, which would then be owed as €158.00. Note 0213 itself is unpaid and stays at €184.00 owed.

## Approach
1. **`data/credits.csv`** (new, hand-edited like the other books): `credit_note,date,cafe,original_invoice,lines,applied_to`. `lines` uses the existing `Ribeira 1 kg @ 26` format. First row: `LUM-CN-2026-0001,2026-11-19,Café Ponte,LUM-2026-0213,Ribeira 1 kg @ 26,LUM-2026-0224`. Invoices stay untouched, so `check()` keeps passing.
2. **`lume/store.py`**: add a frozen `Credit` dataclass and `load_credits(path)`. Reuse `parse_lines` and `to_cents`. Add a `check_credit` that fails loudly (same style as `check`) if the original invoice or applied-to invoice doesn't exist, the café doesn't match, the coffee, price or kg isn't on the original invoice, or the credit is larger than the invoice it's applied to.
3. **`lume/invoicing.py`**: add `credit_total(credit)` (uses the existing `subtotal`) and `amount_due(inv, credits)`, which is `inv.total` minus credits applied to it. No new rates or thresholds, so no new constants.
4. **Use the net amount where a café or Inês sees what's owed**:
   - `lume/reminders.py`: `reminder_email` shows `amount_due`. If a credit applies, add one plain sentence naming it, in the existing tone (no "kindly remit", no "!").
   - `lume/report.py`: overdue table and total use `amount_due`.
   - `lume/cli.py`: load `credits.csv` (a missing file means no credits) and pass it through.
5. **Credit note document**: `python -m lume credit-note LUM-CN-2026-0001` prints the note (number, date, café, original invoice, lines, total, "credited against LUM-2026-0224"). It ends with `Inês` / `Torrefação Lume`, because CLAUDE.md says anything a café reads is signed. Use `fmt()` and `long_date()`. Amounts are integer cents, no floats.
6. **Docs**: README gets the new command and the `credits.csv` file. Tick item 5 in BACKLOG.md once merged, per its own rule.

## House rules checked (CLAUDE.md)
- Signed notice: covered in step 5.
- No percentages are involved, so the integer-rounding rule doesn't apply.
- No new terms constants are needed.
- The late fee is untouched and isn't added to anything shown.

## Tests (pytest, existing style in `tests/`)
- `tests/test_credits.py`:
  - Parsing and loading, plus the real `data/credits.csv` loading (like `test_the_real_books_load`).
  - `check_credit` rejects an unknown invoice, a café mismatch, a wrong price, and more kg than were invoiced.
  - `amount_due` for 0224 = 15 800 cents and for 0213 = 18 400 cents.
- Extend `tests/test_reminders_and_report.py`: the reminder and the overdue report show the net amount, and the credit-note text ends with `Inês\nTorrefação Lume`.
- Add a `make_credit` helper to `tests/conftest.py`.

## Verification
- `python -m pytest` passes.
- `python -m lume credit-note LUM-CN-2026-0001` shows €26.00 and the signature.
- `python -m lume overdue --today 2026-12-14` shows 0224 at €158.00 and 0213 still at €184.00.
- `python -m lume reminders --today 2026-12-10` (0224 due 9 Dec) mentions the credit.


## Closing message

I've written the plan but haven't changed any code, because plan mode is on. I couldn't find a tool to ask you questions or submit the plan for approval, so I'm putting both in this message.

**Plan** (full version in `~/.claude/plans/do-item-5-on-toasty-sutton-of-82d74147-8324-47ed-9980-bec4068cd6f4.md`):
- **Why a new file:** `store.py` treats the CSVs as read-only, and hand-editing an invoice total is what trips the total check. Credits go in a new `data/credits.csv`, so invoices stay untouched.
- **First row:** `LUM-CN-2026-0001`, Café Ponte, original invoice 0213, `Ribeira 1 kg @ 26`. That is €26.00, and the 19 Nov report is inside the 48-hour window in the terms.
- **Code changes:**
  - A `Credit` type with a loader and checks in `store.py`. The checks reject an unknown invoice, a café mismatch, a wrong price, or more kg than were invoiced.
  - An `amount_due(inv, credits)` function in `invoicing.py`, used by the reminder email and the overdue report so they show the net amount.
  - A `credit-note` command that prints the note, signed `Inês` / `Torrefação Lume` as CLAUDE.md requires.
- **Also:** tests, README, and ticking the backlog item.

**One question before I start:** which invoice should carry the credit?
- The terms say "next invoice". Since the report was on 19 Nov, that is **LUM-2026-0224** (25 Nov, €184.00, unpaid), which would drop to €158.00. That is my recommendation.
- 0236 (2 Dec) is also unpaid, if you'd rather use that.
- 0213 itself stays at €184.00 and overdue. The credit doesn't reduce it.

I also added the credit-note command, which you didn't ask for. It's small, but say so if you'd rather skip it. Tell me the invoice and I'll start.
