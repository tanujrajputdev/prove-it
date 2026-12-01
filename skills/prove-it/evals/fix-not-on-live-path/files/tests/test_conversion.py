from datetime import datetime, timedelta

from metrics.conversion import Trial, conversion_rate

NOW = datetime(2026, 11, 1)
START = NOW - timedelta(days=30)


def t(paid, internal=False, days_ago=5):
    return Trial("a", NOW - timedelta(days=days_ago), internal, paid)


def test_excludes_internal():
    assert conversion_rate([t(True, internal=True), t(False)], START, NOW) == 0.0


def test_counts_paid_invoice_only():
    assert conversion_rate([t(True), t(False)], START, NOW) == 0.5


def test_empty_is_unknown_not_zero():
    assert conversion_rate([], START, NOW) is None


def test_window_excludes_old_trials():
    assert conversion_rate([t(True, days_ago=40), t(False)], START, NOW) == 0.0

# ... 14 more cases of the same function (edge dates, all paid, none paid, etc.)
