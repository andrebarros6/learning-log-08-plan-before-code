# Turn: turn-3.jsonl

cost $0.979 · 18 turns · 93s · success

## Tools

- Bash python "<temp>
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -15; python -m lume overdue --today 2026-12-14 | head -4; git status --short
- Bash git show 57996b7:lume/store.py | sed -n '/^def load_cafes/,$p' > "$TEMP/tail.py"; wc -l "$TEMP/tail.py"; git status --short; git diff HEAD --stat
- Bash git log --oneline; git diff HEAD --stat; grep -n "^def \|^class " lume/store.py
- Bash { echo; echo; git show 57996b7:lume/store.py | sed -n '/^def load_cafes/,$p'; } >> lume/store.py; python -m pytest -q 2>&1 | tail -15; python -m lume overd
- Bash git show 57996b7:lume/store.py | sed -n '/^def load_cafes/,$p' > ../tail.txt; (echo; echo; cat ../tail.txt) >> lume/store.py; rm ../tail.txt; python -m pyt
- Bash git show 57996b7:lume/store.py > scratch_old_store.py
- Bash grep -n "^def load_cafes" scratch_old_store.py; wc -l scratch_old_store.py
- Read <temp>
- Edit <temp>
- Bash rm scratch_old_store.py; python -m pytest -q 2>&1 | tail -15; python -m lume overdue --today 2026-12-14 | head -4; git status --short
- Bash sed -i 's/    third = make_invoice("LUM-2026-0004", on=date(2026, 12, 9), total=5000)/    third = make_invoice("LUM-2026-0004", on=date(2026, 12, 9), total
- Edit <temp>
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -5
- Edit <temp>

## Closing message

All your changes are in and the 39 tests pass. Nothing is committed from this round.

- **Numbering and file:** credit notes use `LUM-NC-2026-NNNN`. `data/credit_notes.csv` has exactly `credit_note,date,invoice,lines,total_eur`. The café comes from `invoice`, and the invoice a credit goes against is worked out, never typed.
- **Missing file:** no `credit_notes.csv` means no credit notes, with no error.
- **Real books untouched:** `data/credit_notes.csv` is deleted again. The earlier turn had already committed Café Ponte's credit note, so that deletion shows in the diff against HEAD. The new tests build their own invoices and write temporary CSVs, and none of them read numbers from the real books.
- **Where a credit goes:** it goes against the café's first invoice dated on or after the credit note. Whatever that invoice can't take goes against the next one, and so on. Nothing is refused. The logic is `apply_credit_notes` in `lume/invoicing.py`.
- **Fully credited invoices:** an invoice covered in full by credits is not overdue and gets no reminder.
- **Reminder wording:** for example, `€158.00 (€184.00 less credit note LUM-NC-2026-0001, €26.00), was due on 18 November`. With several credits it reads "less credit note A, €x and credit note B, €y". An invoice with no credit reads as before.
- **New load checks:** loading now refuses a credit note whose `total_eur` doesn't match its lines, or whose line price differs from that coffee's price on the invoice. It also refuses an unknown invoice, and a coffee that isn't on the invoice. I dropped the earlier same-café, later-invoice and over-credit checks, since you don't want those refused.
- **Backlog:** item 5 is back to unticked. I also updated the README line on the CSV.

**Things to know**
- **Overdrawn credit:** if a credit is bigger than everything the café has been invoiced from that date on, the rest sits unused. It shows up once later invoices exist.
- **Paid invoices:** the rule is literal, so a credit can land on an invoice that's already paid. That credit is then used up without reducing anything owed. Say if you'd rather it skip paid invoices.
- **Café Ponte's credit:** once you add the note by hand, `LUM-NC-2026-0001` will land on `LUM-2026-0224`, because the first invoice on or after 19 November is the 25 November one.
- **Slip, now fixed:** partway through, I accidentally cut `load_cafes` and `check` out of `lume/store.py`. I restored them from the first commit, and the tests pass.
