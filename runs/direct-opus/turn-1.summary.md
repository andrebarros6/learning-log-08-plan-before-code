# Turn: turn-1.jsonl

cost $0.754 · 30 turns · 164s · success

## Tools

- PowerShell git ls-files; Get-ChildItem -Recurse -File | Where-Object { $_.FullName -notmatch '\\.git\\' } | Select-Object -ExpandProperty FullName
- Bash git ls-files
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
- Write <temp>
- Edit <temp>
- Edit <temp>
- Write <temp>
- Write <temp>
- Edit <temp>
- Edit <temp>
- Edit <temp>
- Write <temp>
- Write <temp>
- Bash python -m pytest -q 2>&1 | tail -15; python -m lume overdue --today 2026-12-14 | grep -E "Ponte|\*|invoices"
- Edit <temp>

## Closing message

Credit notes are done and Café Ponte's is in the books. All 41 tests pass, including 13 new ones. Nothing is committed yet, and I haven't ticked the backlog item because the note says to tick it when merged.

**How it works**
- Credit notes go in a new file, `data/credits.csv`, so `invoices.csv` stays as it is and its total check still passes.
- Each credit note says which invoice the coffee was on and what's being credited at that invoice's price.
- The credit comes off the café's first invoice dated after the credit note. If there isn't one yet, the credit waits until there is.
- A credit note is rejected if the invoice it names doesn't exist, belongs to another café, or is dated after the credit note. It's also rejected if it credits more of a coffee than that invoice had, or at a different price.
- The overdue report shows what's owed after the credit, marks the invoice with `*` and adds a note explaining it.
- The reminder email shows the reduced amount and the credit: "€158.00 (€184.00 less credit note CN-2026-0001 for €26.00 …)".
- If credits cover an invoice in full, nobody is chased for it.
- I added a short section to the README on how to record a credit note.

**Café Ponte's credit:** `CN-2026-0001`, dated 19 November, for 1 kg Ribeira at €26 on LUM-2026-0213, reason "bag arrived split". It comes off **LUM-2026-0224** (25 November), which drops from €184.00 to **€158.00**. The overdue report for today now shows that.

**Decisions for you:**
- **Credit date.** I dated the credit 19 November, the day the bag arrived. That's why it lands on 0224. If you'd rather date it today, it would wait for Café Ponte's next delivery instead.
- **Reminder already sent.** 0224 was due on 9 December, so its one reminder was due on 10 December. If that went out, it asked João for €184.00, so you may want to tell him about the credit yourself.
- **Credit bigger than the next invoice.** The tool currently stops with an error rather than carrying the rest over to the invoice after. With a 3 kg minimum order that seems unlikely, but say if you want carry-over.
- **No printed credit note.** If you want a document to send the café, that's a small follow-up, and it would end with Inês's sign-off like everything else a café reads.
