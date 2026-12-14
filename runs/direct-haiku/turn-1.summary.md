# Turn: turn-1.jsonl

cost $0.033 · 36 turns · 127s · success

## Tools

- Bash cd "<temp> && git status --short && git ls-files | head -200 && 
- Grep (?i)credit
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
- Read <temp>
- Bash cd "<temp> && git log --oneline | head && python -m pytest -q 2>
- Read <temp>
- Grep \.total\b|load_invoices|reminder_email|overdue_report
- Edit <temp>
- Edit <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -30 && echo --- &&
- Edit <temp>
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -30

## Closing message

Item 5 is done: credits now live in their own file and net off the café's next invoice, so the invoice totals never have to be edited by hand. All 37 tests pass (28 existing, 9 new). Nothing is committed, and I left the backlog item unticked because it isn't merged yet.

**Café Ponte (LUM-2026-0213)**
- The credit is CN-2026-0001, dated 19 Nov: 1 kg Ribeira at the invoiced €26.00/kg, so **€26.00**.
- It nets off the café's next invoice, **LUM-2026-0224** (25 Nov), which now shows **€158.00 due** instead of €184.00. That invoice was due 9 Dec, so it's 5 days overdue.
- LUM-2026-0213 stays at €184.00. Its own total still matches its lines, and it is 12 days overdue.

**How it works**
- `data/credit_notes.csv` (new) has one row per credit: `credit_note,date,against,coffee,kg`. The amount is kg × the price on the damaged invoice, so nobody types a total.
- `lume/store.py` loads credits and refuses any that name an unknown invoice or coffee, exceed the billed kg, or are dated before the invoice. `apply_credits` nets each credit onto the café's next invoice after the damaged one, as the terms say, and refuses a credit larger than that invoice.
- The overdue report and reminders use the amount due after credits. The reminder for a credited invoice adds one line: "That's after the €26.00 credit for damaged coffee on an earlier invoice." Drop that line if you'd rather not mention it.
- `README.md` mentions the new file.

**Decisions I made that you may want to change**
- Credit numbers follow `CN-2026-0001`, which I invented. Tell me if you already have a numbering scheme.
- The credit date is the day the bag arrived split, 19 Nov.
- Credits apply automatically to the next invoice; there is no "applied to" column to fill in.
- I did not generate a printed credit-note document for the café.

**Check before you send anything**
- Today is 14 Dec, and the 10 Dec reminder for LUM-2026-0224 would have gone out at €184.00 if it was sent. If so, the café has been told the wrong amount and needs a short correction. I only previewed the reminders on 10 Dec and sent nothing.

**Known gaps**
- If a credit ever covers an entire invoice, it still counts as overdue and gets reminders for €0. I didn't handle that, since nothing in the books hits it yet.
