# Turn: turn-1.jsonl

cost $0.309 · 27 turns · 69s · success

## Tools

- Grep credit note|backlog|LUM-2026-0213
- Glob **/*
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
- Bash python -m pytest -q 2>&1 | tail -3; python -m lume overdue --today 2026-12-14 | grep -E "0213|0224|0150|0161|0194"
- Bash printf 'credit_note,date,cafe,invoice,applied_to,lines\nLUM-CN-2026-0001,2026-11-19,Café Ponte,LUM-2026-0213,LUM-2026-0224,Ribeira 1 kg @ 26\n' > data/cred
- Bash cat >> tests/test_store.py <<'EOF'


def test_credit_note_for_cafe_pontes_split_bag():
    invoices = load_invoices(DATA / "invoices.csv")
    notes = load
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -8; python -m lume overdue --today 2026-12-14 | grep -E "0213|0224"; git status --short

## Closing message

Credit notes are in, and Café Ponte's is recorded. All 31 tests pass (28 before, 3 new). I haven't committed anything.

**Café Ponte's credit**
- It is credit note `LUM-CN-2026-0001`, dated 2026-11-19, in the new `data/credit_notes.csv`.
- It credits 1 kg of Ribeira at €26, so €26.00, against `LUM-2026-0224`. That is Café Ponte's next invoice, dated 25 November. The terms say the credit goes against the next invoice.
- `LUM-2026-0213` is unchanged at €184.00, so the total check still passes.
- `LUM-2026-0224` now shows €158.00 owed instead of €184.00 in the overdue report and in reminder emails.

**How it works**
- A credit note is its own row in `credit_notes.csv`, so nobody edits an invoice total by hand any more. The README says so.
- Loading rejects a credit note that points at a missing invoice, at another café's invoice, or at an invoice that isn't later than the original. It also rejects credits that add up to more than the invoice they're applied to.
- `amount_due()` in `lume/invoicing.py` gives total minus credits. The overdue report and reminder emails use it.
- I ticked item 5 in `BACKLOG.md`.

**Please check**
- **Number format:** I made up `LUM-CN-2026-NNNN`. Say if you already use a different numbering.
- **Delivery date:** I took delivery as 18 November, the invoice date, so reporting on 19 November is inside the 48-hour window. Correct that if the bag was delivered on a different day.
- **Photo:** the terms ask for one with the claim. I haven't recorded whether you have it.
- **Reminder wording:** the email shows the reduced amount but doesn't say why. A line like "after credit note …" would be a small addition if you want it.
