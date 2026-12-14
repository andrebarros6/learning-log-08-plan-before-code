# Turn: turn-3.jsonl

cost $0.728 · 34 turns · 170s · success

## Tools

- Read <temp>
- Read <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Write <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- PowerShell python -m pytest -q 2>&1 | Select-Object -Last 30
- Bash python -m pytest -q 2>&1 | tail -30
- Bash cd tests && sed -i 's/cafe="Ponte Nova"/cafe="Mercado 23"/' test_credit_notes.py && sed -i 's/assert reminders_due(books(), date(2026, 12, 10), applied) ==
- Bash cd tests && sed -i 's/cafe="Ponte Nova"/cafe="Mercado 23"/' test_credit_notes.py && sed -i 's/assert reminders_due(books(), date(2026, 12, 10), applied) ==
- Edit <temp>
- Edit <temp>
- Bash python -m pytest -q
- Bash D="<temp> mkdir -p "$D" && cp data/*.csv "$D/" &
- Write <temp>
- Bash python "<temp> . | grep -E "^---|Ponte|l
- Bash git status --short

## Closing message

Credit notes now work, and the 48 tests pass. I haven't committed anything.

I tried Café Ponte's note, 1 kg Ribeira at €26, dated 19 Nov, on a temporary copy of the data. The credit lands on LUM-2026-0224 (25 Nov), the first invoice dated on or after it. The overdue report shows that invoice at €158.00, and João's reminder reads: "invoice LUM-2026-0224 for Café Ponte, €184.00, less credit note LUM-NC-2026-0001, €26.00, so €158.00, was due on 9 December."

**What I built**
- **Loading:** `data/credit_notes.csv` has the five columns you specified and is committed with the header row only. Café Ponte's note is not in `data/`. The books refuse a note whose total doesn't match its lines. They also refuse one whose invoice is missing, whose coffee isn't on the invoice, whose price differs, or whose kg is more than was invoiced.
- **Allocation:** the credit goes to the café's first invoice dated on or after the note, and spills onto the next ones if it's more than that invoice. If the invoices run out, nothing is refused. The leftover waits for later invoices.
- **Report and reminders:** both show the amount due after credit. An invoice that credit has cleared drops off both.
- **Left out, as you asked:** no `credit-note` command, no 48-hour check, and no late fee.
- **Files:** I added `tests/test_credit_notes.py`, and one line in `tests/test_store.py` loads whatever is in the real credit-notes file. The README has a short paragraph on the file.

**Before you add the real note**
- **Paid invoices:** they count like any other, as you agreed. If 0224 had been paid, the credit would sit on it.
- **LUM-2026-0213 itself:** it is still unpaid and overdue at €184.00 on 14 Dec. That's by design, since the credit goes to the later invoice.
- **Backlog:** item 5 is still unticked, because your rule is to tick it once merged.
