"""
Delivery date and time rules.

Customers choose an exact delivery date and time. The earliest time
they can choose is one hour from now, in the shop's local time zone
(settings.TIME_ZONE).
"""

import datetime

from django.utils import timezone


MIN_DELIVERY_NOTICE = datetime.timedelta(hours=1)
TIME_FORMAT = "%H:%M"


def earliest_delivery():
    """Return the earliest delivery date and time a customer can choose."""

    now = timezone.localtime().replace(
        second=0,
        microsecond=0,
    )

    return now + MIN_DELIVERY_NOTICE


def parse_delivery(date_value, time_value):
    """
    Combine a date ("YYYY-MM-DD") and time ("HH:MM") into a
    timezone-aware datetime. Return None if either is invalid.
    """

    try:
        date = datetime.date.fromisoformat(
            (date_value or "").strip()
        )
        time = datetime.datetime.strptime(
            (time_value or "").strip(),
            TIME_FORMAT,
        ).time()
    except (TypeError, ValueError):
        return None

    return timezone.make_aware(
        datetime.datetime.combine(date, time)
    )


def is_available(delivery):
    """Return True if a delivery datetime is far enough in the future."""

    return delivery is not None and delivery >= earliest_delivery()


def session_delivery(request):
    """
    Return the delivery datetime stored in the session, or None if
    there is none (or it is in an old format, such as a time range).
    """

    details = request.session.get("delivery_details") or {}

    return parse_delivery(
        details.get("delivery_date"),
        details.get("delivery_time"),
    )


def session_delivery_is_too_soon(request):
    """
    Return True if the bag has delivery details that are no longer
    at least one hour away (for example, the customer waited too long
    before paying).
    """

    details = request.session.get("delivery_details")

    if not details:
        return False

    return not is_available(session_delivery(request))
