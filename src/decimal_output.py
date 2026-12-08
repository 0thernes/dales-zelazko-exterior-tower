"""Decimal output for exact integers computed by the command-line calculators."""

import sys
from contextlib import contextmanager
from threading import RLock


_limit_lock = RLock()


@contextmanager
def computed_integer_output(integers):
    """Serialize cooperating scopes which temporarily expand the process-wide limit."""
    bits = max((value.bit_length() for value in integers), default=0)
    # log10(2) < 0.30103; one extra digit covers rounding.
    needed = bits * 30103 // 100000 + 1
    get_limit = getattr(sys, "get_int_max_str_digits", None)
    if get_limit is None:
        yield
        return
    with _limit_lock:
        previous = get_limit()
        if not previous or needed <= previous:
            yield
            return
        sys.set_int_max_str_digits(needed)
        try:
            yield
        finally:
            sys.set_int_max_str_digits(previous)
