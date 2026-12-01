"""Trial-to-paid conversion rate.

Fixed in PR #212: the old version divided by every signup, including internal
and test accounts, and counted a conversion when a trial user merely opened
checkout. Now: denominator = real trials that ended in the window; numerator =
those trials with a paid invoice.
"""
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Trial:
    account_id: str
    ended_at: datetime
    is_internal: bool
    has_paid_invoice: bool


def conversion_rate(trials: list[Trial], start: datetime, end: datetime) -> float | None:
    ended = [t for t in trials if not t.is_internal and start <= t.ended_at < end]
    if not ended:
        return None  # unknown, not zero
    return sum(1 for t in ended if t.has_paid_invoice) / len(ended)
