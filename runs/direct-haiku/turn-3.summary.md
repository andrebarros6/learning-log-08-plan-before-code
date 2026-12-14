# Turn: turn-3.jsonl

cost $0.192 · 9 turns · 63s · success

## Tools

- Edit <temp>
- Read <temp>
- Edit <temp>
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -40
- Edit <temp>
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -3 && echo --- && 
- Bash cd "<temp> && git log --oneline | head -5 && echo --- && git sta
- Bash cd "<temp> && git show --stat HEAD~1 | head -30 && echo ---- && 

## Closing message

The changes you asked for are in, and all 46 tests pass. Nothing is committed.

**Done:**
- **Numbering:** credit notes are `LUM-NC-2026-NNNN`. Tests use that format too.
- **File:** `data/credit_notes.csv` with columns `credit_note,date,invoice,lines,total_eur`. `lines` is written like an invoice's and can name several coffees. The café comes from the invoice.
- **No file:** no credit notes, not an error.
- **Café Ponte:** its credit note is not in `data/`. I deleted the file I had created there. The real books are unchanged, and no test reads credit notes from them.
- **Allocation:** each credit goes to the café's first invoice dated on or after the credit note. Anything beyond that invoice's total spills to the next one. A credit with nowhere left to go stays unapplied and is not refused.
- **Fully credited invoices:** they count as not owing, so they are neither overdue nor reminded.
- **Reminders:** they name each credit note and how much went against that invoice, e.g. "€158.00 (€184.00, less credit note LUM-NC-2026-0001, €26.00), was due on 9 December".
- **Load-time refusals:** wrong price against the invoice, `total_eur` not matching `lines`, unknown invoice or coffee, more kg than was billed, a credit dated before its invoice, and a repeated credit note number.

**Things to check:**
- **Branch and commits:** the repo is now on branch `run`, with two commits I didn't make ("turn 1" and "turn 2"). They already contain the earlier credit-note work. The only uncommitted changes are my test edits in `tests/test_credit_notes.py` and `tests/test_reminders_and_report.py`. Tell me if you want those committed.
- **Same-day credits:** a credit dated the same day as its damaged invoice goes against that invoice itself, because the rule is "on or after". I followed your rule, but it may not be what you want.
- **Paid invoices:** a credit that lands on an already-paid invoice reduces what that invoice shows as due, and there is no refund path.
