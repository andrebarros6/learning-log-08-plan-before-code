# Turn: turn-2.jsonl

cost $1.591 · 32 turns · 162s · success

## Tools

- Read <temp>
- Edit <temp>
- Read <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Write <temp>
- Edit <temp>
- Write <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Bash git rm -q --cached data/credits.csv 2>/dev/null; rm data/credits.csv; git status --short
- Bash rm data/credits.csv && git status --short
- Bash git log --oneline -5 && git show --stat HEAD | head -20
- Write <temp>
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -20
- Read <temp>
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -20
- Bash S="<temp> mkdir -p "$S" && cp data/invoices.csv 
- Bash S="<temp> mkdir -p "$S"; cp data/invoices.csv da
- PowerShell $S = "<temp> New-Item -ItemType Directory 
- Write <temp>
- Bash cp data/invoices.csv data/cafes.csv <temp>
- Bash python -m lume overdue --today 2026-12-14 --data <temp>
- Bash python -m lume reminders --today 2026-12-10 --data <temp>
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -2; git status --short

## Closing message

I've made all five changes and all 47 tests pass. Nothing is committed: last round's work was already committed as "turn 1", and these changes sit on top of it, uncommitted.

- **Numbering:** credit notes are their own series, `LUM-NC-2026-0001` and so on. The code doesn't check the format; you type the numbers, like invoice numbers.
- **File:** the tool reads `data/credit_notes.csv` with the columns `credit_note,date,invoice,lines,total_eur`. The café comes from the invoice the coffee came on. If the file doesn't exist, there are simply no credit notes.
- **No real data:** I deleted the `data/credits.csv` I added last time; it shows as a deletion because it was in "turn 1". No test reads the real books. To check the whole thing, I ran the report and reminders on a copy of the books with Café Ponte's credit note added. LUM-2026-0224 showed €158.00 with the note explaining the credit, and the reminder for 10 December said "€158.00 (€184.00 less €26.00 from credit note LUM-NC-2026-0001 for coffee on invoice LUM-2026-0213)". `data/` itself is unchanged apart from that deletion.
- **Which invoice:** a credit goes against the café's first invoice dated on or after the credit note. Anything left over goes against the next one, and so on. If the café runs out of invoices, the rest waits for its next one. When there are several credit notes, the oldest is used up first. An invoice the credits cover completely isn't on the overdue report and doesn't get a reminder.
- **Checks when the books load:** a credit note is refused if:
  - its invoice doesn't exist, or it's dated before that invoice
  - the coffee isn't on that invoice, or is at a different price from that invoice's
  - `total_eur` doesn't match its lines
  - together with earlier credit notes, it credits more of a coffee than the invoice had

**Decision for you:** a credit never goes against the invoice the coffee came on, even when the credit note has the same date. Read literally, your rule would put a same-day credit note on that invoice, but the terms say "against your next invoice". That exclusion is one condition in `credits_applied` in `lume/credits.py` if you want it the other way.

The README now explains how to add a credit note by hand.
