"""Replace a generated file after its complete contents have been written."""

import os
import stat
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
        staged.replace(target)
