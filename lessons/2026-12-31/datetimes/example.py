"""Demonstrate timezone-aware datetime conversion."""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

def tokyo_time(moment: datetime) -> datetime:
    if moment.tzinfo is None:
        raise ValueError("moment must be timezone-aware")
    return moment.astimezone(ZoneInfo("Asia/Tokyo"))

if __name__ == "__main__":
    utc_now = datetime.now(timezone.utc)
    print("UTC:  ", utc_now.isoformat())
    print("Tokyo:", tokyo_time(utc_now).isoformat())