from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from django import template


register = template.Library()

CURRENCY_SYMBOL = "₸"
NBSP = " "


def format_tenge(value):
    """
    Format an amount as whole tenge, e.g. 15000 -> "15 000 ₸".

    Thousands are separated with non-breaking spaces so the amount
    never wraps onto two lines.
    """

    try:
        amount = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return value

    amount = amount.quantize(
        Decimal("1"),
        rounding=ROUND_HALF_UP,
    )

    digits = f"{amount:,.0f}".replace(",", NBSP)

    return f"{digits}{NBSP}{CURRENCY_SYMBOL}"


@register.filter(name="tenge")
def tenge(value):
    """Template filter: {{ product.price|tenge }}."""

    return format_tenge(value)
