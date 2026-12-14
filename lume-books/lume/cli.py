"""python -m lume overdue | reminders [--today YYYY-MM-DD] [--data DIR]"""

import argparse
import io
import sys
from datetime import date
from pathlib import Path

from lume.reminders import reminder_email, reminders_due
from lume.report import overdue_report
from lume.store import load_cafes, load_invoices

DATA = Path(__file__).resolve().parent.parent / "data"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m lume", description="Torrefação Lume's books.")
    parser.add_argument("command", choices=["overdue", "reminders"])
    parser.add_argument("--today", type=date.fromisoformat, default=date.today(), help="YYYY-MM-DD")
    parser.add_argument("--data", type=Path, default=DATA, help="folder with invoices.csv and cafes.csv")
    args = parser.parse_args(argv)
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")  # € and Inês on a Windows console

    invoices = load_invoices(args.data / "invoices.csv")
    cafes = load_cafes(args.data / "cafes.csv")

    if args.command == "overdue":
        sys.stdout.write(overdue_report(invoices, cafes, args.today))
    else:
        due = reminders_due(invoices, args.today)
        if not due:
            print(f"No reminders due on {args.today.isoformat()}.")
        for inv in due:
            print(reminder_email(inv, cafes[inv.cafe]))
            print("=" * 60)
    return 0
