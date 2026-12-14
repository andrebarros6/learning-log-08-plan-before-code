# Turn: turn-4.jsonl

cost $1.018 · 4 turns · 67s · success

## Tools

- Edit <temp>
- Edit <temp>
- Bash python -m pytest -q 2>&1 | tail -5

## Closing message

Loading now refuses a credit note for more kg of a coffee than its invoice had. I added two tests, and all 41 pass.

The check is per coffee. If a credit note lists the same coffee on two lines, the lines are added together before comparing. The check is in `check_credit_note` in `lume/store.py`, and the error reads like `LUM-NC-2026-0002: 3 kg of Ribeira but LUM-2026-0213 had 2 kg`.

The check covers each credit note on its own. Two notes for the same invoice can still add up to more kg than it had. Say if you want that refused as well.
