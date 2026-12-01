"""Admin dashboard API."""
from datetime import datetime, timedelta

from app.db import fetch_signups, fetch_checkout_opens


def dashboard_summary(now: datetime) -> dict:
    start = now - timedelta(days=30)
    signups = fetch_signups(start, now)          # every signup, internal included
    opened = fetch_checkout_opens(start, now)    # accounts that opened checkout
    conversion = (len(opened) / len(signups)) if signups else 0.0
    return {
        "signups_30d": len(signups),
        "trial_to_paid": round(conversion * 100, 1),
        "window_start": start.isoformat(),
    }
