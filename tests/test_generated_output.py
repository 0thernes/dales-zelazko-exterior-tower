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
    def test_transient_windows_replace_retries_staged_bytes(self):
        real_replace = Path.replace
        for code in (5, 32, 33):
            with self.subTest(winerror=code), tempfile.TemporaryDirectory() as work:
                directory = Path(work)
                report = directory / "report"
                report.write_bytes(b"old")
                error = PermissionError(errno.EACCES, "injected Windows contention")
                error.winerror = code
                attempts = []

                def replace(staged, target, *, attempts=attempts, error=error):
                    attempts.append(staged)
                    self.assertEqual(staged.read_bytes(), b"replacement")
                    self.assertEqual(target.read_bytes(), b"old")
                    if len(attempts) <= 2:
                        raise error
                    return real_replace(staged, target)

                mock_replace = patch.object(Path, "replace", autospec=True, side_effect=replace)
                with mock_replace, patch("generated_output.time.sleep") as sleep:
                    write_generated_bytes(report, b"replacement")
                self.assertEqual(len(attempts), 3)
                self.assertEqual(len(set(attempts)), 1)
                self.assertEqual(sleep.call_count, 2)
                self.assertEqual(report.read_bytes(), b"replacement")
                self.assertEqual(list(directory.iterdir()), [report])

    def test_persistent_windows_replace_fails_after_bounded_retries(self):
        for code in (5, 32, 33):
            with self.subTest(winerror=code), tempfile.TemporaryDirectory() as work:
                directory = Path(work)
                report = directory / "report"
                report.write_bytes(b"old")
                error = PermissionError(errno.EACCES, "injected persistent failure")
                error.winerror = code
                mock_replace = patch.object(Path, "replace", side_effect=error)
                mock_sleep = patch("generated_output.time.sleep")
                with mock_replace as replace, mock_sleep as sleep, self.assertRaises(PermissionError) as failure:
                    write_generated_bytes(report, b"replacement")
                self.assertIs(failure.exception, error)
                self.assertGreater(replace.call_count, 1)
                self.assertLessEqual(replace.call_count, 6)
                self.assertEqual(sleep.call_count, replace.call_count - 1)
                self.assertEqual(report.read_bytes(), b"old")
                self.assertEqual(list(directory.iterdir()), [report])

    def test_unrelated_replace_errors_propagate_without_retry(self):
        protected = PermissionError(errno.EACCES, "injected write protection")
        protected.winerror = 19
        for error in (protected, PermissionError(errno.EACCES, "access denied"),
                      OSError(errno.ENOSPC, "no space")):
            with self.subTest(error=error), tempfile.TemporaryDirectory() as work:
                directory = Path(work)
                report = directory / "report"
                report.write_bytes(b"old")
                mock_replace = patch.object(Path, "replace", side_effect=error)
                mock_sleep = patch("generated_output.time.sleep")
                with mock_replace as replace, mock_sleep as sleep, self.assertRaises(OSError) as failure:
                    write_generated_bytes(report, b"replacement")
                self.assertIs(failure.exception, error)
                replace.assert_called_once()
                sleep.assert_not_called()
                self.assertEqual(report.read_bytes(), b"old")
                self.assertEqual(list(directory.iterdir()), [report])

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
