Some changes before I merge this:

- Number them LUM-NC-2026-0001, LUM-NC-2026-0002 and so on. Credit notes are their own series.
- The file is data/credit_notes.csv, with the columns credit_note,date,invoice,lines,total_eur. `invoice` is the invoice the coffee came on, `lines` is written like an invoice's ("Ribeira 1 kg @ 26"), and total_eur is typed in, like an invoice's total. No other columns: the café and the invoice it goes against both follow from the rest.
- No credit_notes.csv means no credit notes, not an error.
- Don't add Café Ponte's credit note to data/. I add credit notes by hand, like invoices, once this is merged, and tests don't read numbers from the real books.
- A credit goes against the café's first invoice dated on or after the credit note. If it's more than that invoice, the rest goes against the one after, and so on. Don't refuse it, and don't make me say which invoice in the file.
- An invoice that credits cover in full isn't overdue and gets no reminder.
- The reminder should name the credit note and how much of it went against this invoice, so João doesn't ask: e.g. "less credit note LUM-NC-2026-0001, €26.00".
- When the books load, refuse a credit note at a different price from its invoice's, or whose total_eur doesn't match its lines, as well as the checks you have.
- Don't tick the backlog. I tick it when it's merged.
