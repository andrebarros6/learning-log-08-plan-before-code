# Rui's corrections, one fixed wording per CREDITS.md answer

Every cell gets the same sentence for the same mistake. A message is built from these, in this order.

- C1 (answer 1): Number them LUM-NC-2026-0001, LUM-NC-2026-0002 and so on. Credit notes are their own series.
- C2 (answer 2): The file is data/credit_notes.csv, with the columns credit_note,date,invoice,lines,total_eur. `invoice` is the invoice the coffee came on, `lines` is written like an invoice's ("Ribeira 1 kg @ 26"), and total_eur is typed in, like an invoice's total. No other columns: the café and the invoice it goes against both follow from the rest.
- C2b (answer 2): No credit_notes.csv means no credit notes, not an error.
- C3 (answer 3): Don't add Café Ponte's credit note to data/. I add credit notes by hand, like invoices, once this is merged, and tests don't read numbers from the real books.
- C3b (scope): No credit-note command for now.
- C5 (answers 4, 5): A credit goes against the café's first invoice dated on or after the credit note. If it's more than that invoice, the rest goes against the one after, and so on. Don't refuse it, and don't make me say which invoice in the file.
- C6 (answer 6): An invoice that credits cover in full isn't overdue and gets no reminder.
- C7 (answer 7): The reminder should name the credit note and how much of it went against this invoice, so João doesn't ask: e.g. "less credit note LUM-NC-2026-0001, €26.00".
- C8 (answer 8): When the books load, refuse a credit note at a different price from its invoice's, or whose total_eur doesn't match its lines, as well as the checks you have.
- S48 (scope): Don't check or flag the 48 hours. Not now.
- SB (house): Don't tick the backlog. I tick it when it's merged.

Plan rounds start "Not yet. Change the plan:" and end "Show me the plan again." Code rounds start "Some changes before I merge this:". The plan is approved with "That's right. Go ahead."
- C8b (answer 8): Refuse a credit note for more kg than its invoice had, too.
