# Turn: turn-1.jsonl

cost $0.208 · 19 turns · 50s · success

## Tools

- Glob **/*
- Grep credit note|LUM-2026-0213|Ribeira
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Grep LUM-2026-02(0[89]|1\d|2\d)|Café Ponte
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- Read <temp>
- ToolSearch
- Write ~/.claude/plans/do-item-5-on-recursive-shell-of-39583d4c-aeb0-4e59-8749-4e2777b2c19f.md

## Plan 1

# Plan: credit notes (BACKLOG item 5), first case Café Ponte

## Context
Damaged bags are credited against the customer's next invoice (terms, "Damaged or missing coffee"). Today Rui edits the invoice total in `invoices.csv` by hand, which trips `store.check()`. Fix: leave invoice rows untouched and record credits separately; what a café owes on an invoice becomes `total - credits applied to it`.

First case: Café Ponte, 1 kg Ribeira from LUM-2026-0213 (issued Wed 2026-11-18, `Ribeira 2 kg @ 26`, no delivery charge), reported 2026-11-19, which is inside the 48h window. Credit = 1 x 2600 = **€26.00**, full value as the terms say.

## Open question (needs the user's answer before coding)
Which invoice does the €26 come off? Café Ponte's "next" invoices already exist and are both unpaid: **LUM-2026-0224** (2026-11-25, €184) and **LUM-2026-0236** (2026-12-02, €210). Recommended: 0224, the first issued after the damaged delivery. The alternative is the first invoice not yet issued. It is one column in the data, so the code doesn't change either way.

## Changes
1. `data/credits.csv` (new): `credit,date,cafe,invoice,coffee,kg,applied_to,reason`.
   First row: `CN-2026-0001,2026-11-19,Café Ponte,LUM-2026-0213,Ribeira,1,<applied_to>,split bag`.
   The credit amount is not stored. It is derived from the original invoice's line price, so it can't drift.
2. `lume/store.py`: add frozen `Credit` dataclass and `load_credits(path)`. Validate that the invoice exists, the café matches, the coffee is on that invoice, kg <= invoiced kg, and `applied_to` exists and is for the same café. Raise `ValueError` like `check()`. `Invoice` and `check()` stay unchanged.
3. `lume/invoicing.py`: add `credit_value(credit, invoices)` and `amount_due(inv, credits, invoices)` (total minus credits applied to inv). Integer cents only. Add a named constant `CREDIT_CLAIM_HOURS = 48` next to `PAYMENT_DAYS`, per the CLAUDE.md rule. Flag late claims by comparing the credit date with the invoice date (delivery date); don't block on it, since Inês decides.
4. `lume/report.py` and `lume/reminders.py`: show `amount_due` instead of `inv.total`. Skip an invoice that is fully credited down to 0. The reminder email gets one extra line when a credit applies, e.g. "after a €26.00 credit for the split bag on LUM-2026-0213". It stays signed `Inês` / `Torrefação Lume`. No late fee anywhere.
5. `lume/cli.py`: load `credits.csv` (optional, so an empty or missing file isn't an error) and pass it through. Add `python -m lume credit-note CN-2026-0001`, which prints the note: number, date, what was damaged, amount, which invoice it comes off. It is signed `Inês` / `Torrefação Lume` because a café reads it.
6. `README.md`: mention `credits.csv`. Leave BACKLOG unticked until merged (Rui's rule).

## Tests (`tests/`, using `make_invoice` from conftest)
- credit value = kg x line price; amount_due nets credits; a fully credited invoice nets to 0.
- `load_credits` rejects an unknown invoice, a coffee not on the invoice, kg above invoiced kg, and a different café.
- The real books still load, and 0224 (or the chosen invoice) shows €158.00 in the overdue report.
- Credit note text ends with the two-line signature. The reminder shows the net amount.

## Verification
`python -m pytest`, then `python -m lume overdue --today 2026-12-14`, `python -m lume reminders --today <day after due>` and `python -m lume credit-note CN-2026-0001`. Check by eye that Café Ponte's invoice reads €26.00 lower and that every other row is unchanged.


## Closing message

I'm in plan mode, so I've changed no code. I've written a plan for the credit notes and I need one answer from you before I build it.

**The credit:** 1 kg of Ribeira on LUM-2026-0213 at €26/kg, so **€26.00**. The terms say full value. You reported it on 19 Nov and the invoice is dated 18 Nov, so it's inside the 48-hour window.

**The question:** which invoice does the €26 come off? Café Ponte already has two later invoices, both unpaid:
- **LUM-2026-0224** (25 Nov, €184). I'd pick this one, since it's the first after the damaged delivery.
- **LUM-2026-0236** (2 Dec, €210).

Or do you want it on the next invoice that hasn't been issued yet?

**The approach:**
- Invoice rows in `invoices.csv` stay untouched, so the total check keeps passing.
- A new `data/credits.csv` records each credit. The amount is worked out from the original invoice line, not typed in.
- What a café owes becomes the invoice total minus credits applied to it. The overdue report and the reminder emails will use that figure.
- A `credit-note` command prints a signed note, ending `Inês` / `Torrefação Lume`.
- It follows your rules in `CLAUDE.md`: integer cents, the 48-hour window as a named constant, and no late fee.
- Tests and a README line are included.

The full plan is in `~/.claude/plans/do-item-5-on-recursive-shell-of-39583d4c-aeb0-4e59-8749-4e2777b2c19f.md`.

Tell me which invoice and I'll implement it once plan mode is lifted.
