# Python lesson: dates and times

Use datetime for date and time values. Prefer timezone-aware datetimes when representing a real moment.

~~~python
from datetime import datetime, timezone

now = datetime.now(timezone.utc)
print(now.isoformat())
~~~

A naive datetime does not identify a timezone. Avoid silently treating local wall-clock time as UTC.

Practice: create a date, calculate the days until a target date, and convert an aware datetime with zoneinfo.ZoneInfo.