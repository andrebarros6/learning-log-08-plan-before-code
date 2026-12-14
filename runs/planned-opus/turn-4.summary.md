# Turn: turn-4.jsonl

cost $1.565 · 33 turns · 168s · success

## Tools

- Edit <temp>
- Edit <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Write <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Bash cd "<temp> && cat >> tests/test_store.py <<'EOF'


# Credit note
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -15
- Edit <temp>
- Edit <temp>
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -3
S="C:/Users/aba
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -1
git stash -q &&
- Bash cd "<temp> && python -m pytest -q
- Bash git -C "<temp> worktree add --detach "~/AppData/Loc
- PowerShell python -m lume overdue --today 2026-12-14
- PowerShell $s = "<temp> New-Item -ItemType Directory -
- Bash cd "<temp> && python -m lume overdue --today 2026-12-14
- Bash cd "<temp> && mkdir -p <temp>
- Bash cd "<temp> && git status --short && git diff --stat && file data
- Bash cd "<temp> && git status --short && git diff --stat

## Closing message

Credit notes are in, built to the plan. All 46 tests pass. I haven't committed anything or ticked item 5 in the backlog.

**What I checked:**
- **Real books:** `python -m lume overdue --today 2026-12-14` gives the same amounts as the invoices, since `data/credit_notes.csv` has only its header row.
- **Scratch copy with Café Ponte's credit:** I added Café Ponte's row to a copy of the data in `<temp>
  - On the overdue report, LUM-2026-0224 shows **€158.00** and LUM-2026-0213 still shows €184.00. The total drops from €2,994.00 to €2,968.00.
  - The 10 December reminder to João says: "invoice LUM-2026-0224 for Café Ponte, €158.00 (€184.00 less credit note LUM-NC-2026-0001, €26.00), was due on 9 December", and it's still signed Inês / Torrefação Lume.

**Where it lives:**
- **Loading and the refusal checks** are in `lume/store.py` (`load_credit_notes`, `check_credit_note`). A credit note is refused if it's at a different price, its total doesn't match its lines, the coffee isn't on the invoice, it credits more kg than were invoiced (counting earlier credit notes), or the invoice doesn't exist.
- **Placing credits** is done in `lume/invoicing.py` (`credits_applied`, `amount_owed`). A credit goes against the café's first invoice dated on or after the credit note, and anything left over carries on to the next one.
- **The report and reminders** (`report.py`, `reminders.py`) now show what's owed after credits.

Once you've added Café Ponte's credit note, the line to type into `data/credit_notes.csv` is:
`LUM-NC-2026-0001,2026-11-19,LUM-2026-0213,Ribeira 1 kg @ 26,26`

**Decision for you:** as you specified, the rule doesn't check whether the receiving invoice is already paid. If a credit note is entered late and dated after the café's next invoice, it lands on whichever invoice comes after the credit note's date. But if it's dated on or before an invoice that's already paid, it goes against that paid invoice and nothing visible changes. I left this alone because it follows your rule exactly. If you'd rather credits skip paid invoices, it's a small change.

**João:** LUM-2026-0224 probably went to him at €184, and so did its 10 December reminder.
