"""Decimal output for exact integers computed by the command-line calculators."""

import sys
from contextlib import contextmanager


@contextmanager
def computed_integer_output(integers):
    """Scope any expansion of Python's conversion limit to the computed result."""
    get_limit = getattr(sys, "get_int_max_str_digits", None)
    previous = get_limit() if get_limit is not None else 0
    bits = max((value.bit_length() for value in integers), default=0)
    # log10(2) < 0.30103; one extra digit covers rounding.
    needed = bits * 30103 // 100000 + 1
    if not previous or needed <= previous:
        yield
        return
    sys.set_int_max_str_digits(needed)
    try:
        yield
    finally:
        sys.set_int_max_str_digits(previous)
