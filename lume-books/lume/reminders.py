"""Payment reminders. The terms promise one, the day after the due date, and no more."""

from datetime import date, timedelta

from lume.invoicing import due_date
from lume.money import fmt
from lume.store import Cafe, Invoice

REMINDER_AFTER_DAYS = 1


def reminders_due(invoices: list[Invoice], today: date) -> list[Invoice]:
    """Unpaid invoices whose due date was exactly REMINDER_AFTER_DAYS ago."""
    return [
        inv
        for inv in invoices
        if not inv.is_paid and today - due_date(inv) == timedelta(days=REMINDER_AFTER_DAYS)
    ]


def long_date(d: date) -> str:
    """20 November. Customers read this, so no ISO dates."""
    return f"{d.day} {d:%B}"


def reminder_email(inv: Invoice, cafe: Cafe) -> str:
    first_name = cafe.contact.split()[0]
    return (
        f"To: {cafe.email}\n"
        f"Subject: Invoice {inv.number}\n"
        f"\n"
        f"Dear {first_name},\n"
        f"\n"
        f"A quick reminder that invoice {inv.number} for {cafe.name}, "
        f"{fmt(inv.total)}, was due on {long_date(due_date(inv))}. "
        f"We'd be grateful if you could kindly remit payment by bank transfer.\n"
        f"\n"
        f"If you've already paid, thank you, and please ignore this.\n"
        f"\n"
        f"Inês\n"
        f"Torrefação Lume\n"
    )
