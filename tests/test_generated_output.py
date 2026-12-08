"""A write failure must preserve the preceding generated report."""

import errno
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from generated_output import write_generated_bytes


class GeneratedOutput(unittest.TestCase):
    def test_interrupted_write_preserves_existing_report(self):
        with tempfile.TemporaryDirectory() as work:
            directory = Path(work)
            report = directory / "evidence.json"
            write_generated_bytes(report, b"previous completed result")
            error = OSError(errno.ENOSPC, "injected device write failure")
            with patch("generated_output.os.fsync", side_effect=error):
                with self.assertRaises(OSError):
                    write_generated_bytes(report, b"incomplete replacement")
                with self.assertRaises(OSError):
                    write_generated_bytes(directory / "new.json", b"uncommitted")
            self.assertEqual(report.read_bytes(), b"previous completed result")
            self.assertEqual(list(directory.iterdir()), [report])
            write_generated_bytes(report, b"successful retry")
            self.assertEqual(report.read_bytes(), b"successful retry")

    @unittest.skipUnless(os.name == "posix", "POSIX file modes and symbolic links")
    def test_symbolic_link_and_file_mode_survive(self):
        with tempfile.TemporaryDirectory() as work:
            target = Path(work) / "target"
            target.write_bytes(b"previous")
            target.chmod(0o640)
            link = Path(work) / "alias"
            link.symlink_to(target.name)
            write_generated_bytes(link, b"replacement")
            self.assertTrue(link.is_symlink())
            self.assertEqual(target.read_bytes(), b"replacement")
            self.assertEqual(stat.S_IMODE(target.stat().st_mode), 0o640)
