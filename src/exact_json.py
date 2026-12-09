"""Encode computed integer and rational quantities without relaxing input limits."""

import json
from decimal import Decimal


def format_rational(value):
    """Render a rational as exact decimal integers separated by a fraction bar."""
    numerator = str(Decimal(value.numerator))
    if value.denominator == 1:
        return numerator
    return numerator + "/" + str(Decimal(value.denominator))


def format_record(value, indent=0):
    """Render nested, string-keyed JSON records with exact integer number tokens."""
    if isinstance(value, int) and not isinstance(value, bool):
        return str(Decimal(value))
    next_indent = indent + 2
    if isinstance(value, dict):
        opening, closing = "{", "}"
        items = [json.dumps(key) + ": " + format_record(item, next_indent)
                 for key, item in value.items()]
    elif isinstance(value, (tuple, list)):
        opening, closing = "[", "]"
        items = [format_record(item, next_indent) for item in value]
    else:
        return json.dumps(value)
    if not items:
        return opening + closing
    separator = ",\n" + " " * next_indent
    return (opening + "\n" + " " * next_indent + separator.join(items)
            + "\n" + " " * indent + closing)
