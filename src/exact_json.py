"""Encode the flat records emitted by the exact-arithmetic command-line tools."""

import json
from decimal import Decimal


def format_record(record):
    """Render string keys, text, integers and integer lists as indented JSON.

    Decimal(int) expands computed integers exactly even beyond Python's
    configurable int-to-string limit. Input parsing keeps its normal limits.
    """
    fields = []
    for key, value in record.items():
        if isinstance(value, int) and not isinstance(value, bool):
            encoded = str(Decimal(value))
        elif isinstance(value, list) and value:
            items = ",\n    ".join(str(Decimal(n)) for n in value)
            encoded = "[\n    " + items + "\n  ]"
        else:
            encoded = json.dumps(value)
        fields.append(f"  {json.dumps(key)}: {encoded}")
    return "{\n" + ",\n".join(fields) + "\n}"
