# Turn: turn-4.jsonl

cost $0.512 · 19 turns · 170s · success

## Tools

- Edit <temp>
- Edit <temp>
- Write <temp>
- Write <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Write <temp>
- Edit <temp>
- Bash cd "<temp> && python -m pytest -q 2>&1 | tail -30
- Bash cd "<temp> && S="<temp>
- Bash cd "<temp> && mkdir -p "<temp>
- Bash mkdir -p "<temp> && cp data/cafes.csv data
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -2

## Closing message

Credit notes are implemented as planned. All 48 tests pass, and I haven't committed anything.

**What changed**
- **`data/credit_notes.csv`** is new and holds only the header row. I didn't add Café Ponte's credit note.
- **`lume/store.py`** loads credit notes and refuses one when:
  - its invoice doesn't exist;
  - a coffee isn't on that invoice;
  - the price differs from the invoice's;
  - `total_eur` doesn't match its lines;
  - the credited kg across all notes exceed what was invoiced.
- **`lume/invoicing.py`** spreads each note over the café's invoices, oldest first, and works out what's still owed on each. An invoice covered in full isn't overdue.
- **`lume/reminders.py`** skips fully covered invoices. For partly covered ones it names each note and its share, for example: "invoice LUM-2026-0224 for Café Ponte, €184.00, less credit note LUM-NC-2026-0001, €26.00, so €158.00 to pay, was due on 9 December." The signature is unchanged.
- **`lume/report.py`** and **`lume/cli.py`** use the net amounts and read `credit_notes.csv` from `--data`.
- **`README.md`** describes the file and the allocation rule.

**Checks**
- The tests use made-up data only. They cover each refusal, the allocation cases, and the reminder and report wording.
- I ran the CLI on a temporary copy of `data/` with a throwaway note for Café Ponte's split bag (LUM-NC-2026-0001 against 0213, €26.00). The overdue report showed 0224 at €158.00, and the reminder named the note. The real `data/` was not touched.

**Decisions to check**
- **Kg limit is cumulative.** I read "more kg than invoiced" as the total credited for a coffee on one invoice across all notes. Your plan didn't spell this out.
- **Paid invoices count as candidates.** Your rule says "first invoice dated on or after", so a paid invoice can receive a credit. That credit is then shown against it, and it would take up room that an unpaid invoice later in the sequence should get. Say if paid invoices should be skipped.
- **The backlog is not ticked.** I'll tick item 5 once this is merged.

Nothing is committed. When you're ready I'll commit on a branch with the Haiku co-author line from your reminder.
