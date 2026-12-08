"""Replace a generated file after its complete contents have been written."""

import os
import stat
import time
from pathlib import Path
from tempfile import TemporaryDirectory


def write_generated_bytes(path, contents):
    target = path.resolve()
    try:
        mode = target.stat().st_mode
    except FileNotFoundError:
        mode = None
    if mode is not None and not stat.S_ISREG(mode):
        # A caller can explicitly direct a report to a device such as /dev/null.
        target.write_bytes(contents)
        return
    if mode is not None and os.name == "posix":
        # rename() alone only checks directory permissions. Respect an existing
        # file's write permissions before replacing it.
        os.close(os.open(target, os.O_WRONLY))

    with TemporaryDirectory(prefix=".generated-", dir=target.parent) as scratch:
        staged = Path(scratch) / "output"
        with staged.open("wb") as stream:
            stream.write(contents)
            stream.flush()
            os.fsync(stream.fileno())
        if mode is not None and os.name == "posix":
            staged.chmod(stat.S_IMODE(mode))
        # Windows may briefly hold a replacement open during another rename.
        # Keep the fully staged file until a retry succeeds or the error persists.
        for delay in (0.01, 0.02, 0.04, 0.08, 0.16, None):
            try:
                staged.replace(target)
                break
            except PermissionError as exc:
                if delay is None or getattr(exc, "winerror", None) not in (5, 32, 33):
                    raise
                time.sleep(delay)
