"""Encode computed integers in JSON without changing the input digit limit."""

import json
from decimal import Decimal


def integer_text(value):
    """Decimal construction from a Python integer is exact at every precision."""
    return str(Decimal(value))


def format_rational(value):
    """Render exact rational values without changing the integer conversion limit."""
    numerator = integer_text(value.numerator)
    return numerator if value.denominator == 1 else numerator + "/" + integer_text(value.denominator)


def _encode(value, depth):
    if isinstance(value, int) and not isinstance(value, bool):
        return integer_text(value)
    if isinstance(value, dict):
        opening, closing = "{", "}"
        entries = (json.dumps(key) + ": " + _encode(item, depth + 1)
                   for key, item in value.items())
    elif isinstance(value, (tuple, list)):
        opening, closing = "[", "]"
        entries = (_encode(item, depth + 1) for item in value)
    else:
        return json.dumps(value)
    if not value:
        return opening + closing
    padding = "  " * depth
    separator = "\n" + padding + "  "
    return opening + separator + ("," + separator).join(entries) + "\n" + padding + closing


def format_record(record):
    """Return indented JSON for a record with string keys and exact integer values."""
    return _encode(record, 0)
