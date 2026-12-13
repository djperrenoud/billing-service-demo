"""Helpers for formatting invoice amounts."""

CURRENCY_SYMBOLS = {"USD": "$", "EUR": "EUR", "GBP": "GBP"}
DEFAULT_CURRENCY = "USD"


def format_amount(amount, currency=DEFAULT_CURRENCY):
    """Return a readable string for a monetary amount."""
    symbol = CURRENCY_SYMBOLS.get(currency, "")
    return f"{symbol}{amount:.2f}"
