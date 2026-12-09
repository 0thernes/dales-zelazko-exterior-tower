"""Check intrinsic GIT-object identifiers without requiring a complete Git history."""

import unittest
from unittest.mock import patch

from tools import check_release


class ReleaseSwhids(unittest.TestCase):
    tree = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
    commit = "ed32887d5b863a11ad953ec6dd1903ff9d57670b"
    raw_commit = (
        f"tree {tree}\nauthor A <a@b.c> 0 +0000\n"
        "committer A <a@b.c> 0 +0000\n\nEmpty tree\n"
    ).encode("ascii")

    def test_revision_and_empty_directory(self):
        with patch.object(check_release, "git", side_effect=[self.raw_commit, b""]):
            self.assertEqual(
                check_release.release_swhids(self.commit),
                (f"swh:1:rev:{self.commit}", f"swh:1:dir:{self.tree}"),
            )

    def test_malformed_or_changed_objects(self):
        for revision, directory, error in [
            (b"tree short\n", b"", "root tree"),
            (self.raw_commit + b"x", b"", "raw Git commit"),
            (self.raw_commit, b"x", "raw Git tree"),
        ]:
            with self.subTest(error=error), patch.object(
                check_release, "git", side_effect=[revision, directory]
            ):
                with self.assertRaisesRegex(ValueError, error):
                    check_release.release_swhids(self.commit)
