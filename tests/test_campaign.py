"""Negative controls for revision-aware, path-by-path campaign records."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_campaign as campaign

REV = "a" * 40
OTHER = "b" * 40


class CampaignInventory(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.root = Path(self.work.name)
        archive = self.root / "audit" / "campaign"
        archive.mkdir(parents=True)
        self.report = archive / "pass-0001-aaaaaaa.md"
        self.part = archive / "0001-mathematics.md"
        self.index = archive / "README.md"
        self.index.write_text(
            f"| 0001 | `{REV}` | 2 | [Review]({self.report.name}) · "
            f"[Math]({self.part.name}) | Found a boundary case. |\n", encoding="utf-8"
        )
        self.report.write_text(
            f"Review at [aaaaaaa]({campaign.REPO_URL}/tree/{REV}/).\n\n"
            "| Class | Result |\n|---|---|\n| Bug | not a path |\n\n"
            "| Audited path | Review |\n|---|---|\n"
            f"| [README.md]({campaign.REPO_URL}/blob/{REV}/README.md) | Read. |\n",
            encoding="utf-8",
        )
        self.part.write_text(
            f"Revision reviewed: `{REV}`.\n\n| Pinned source | Result |\n|---|---|\n"
            "| `proof.lean` (10 lines) | Checked. |\n", encoding="utf-8",
        )
        git = patch.object(campaign, "git_paths", return_value={"README.md", "proof.lean"})
        self.tree = git.start()
        self.addCleanup(git.stop)

    def change(self, path, old, new):
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_split_tables_and_line_annotations(self):
        self.assertEqual(campaign.validate(self.root), [f"0001  {REV}  2 tracked files"])
        self.tree.assert_called_once_with(self.root, REV)

    def test_wrong_path_with_correct_row_count(self):
        self.change(self.part, "proof.lean", "other.lean")
        with self.assertRaisesRegex(ValueError, "missing: proof.lean; unexpected: other.lean"):
            campaign.validate(self.root)

    def test_duplicate_across_reports(self):
        self.change(self.part, "proof.lean", "README.md")
        with self.assertRaisesRegex(ValueError, "missing: proof.lean; duplicate: README.md"):
            campaign.validate(self.root)

    def test_link_label_and_revision_must_match_destination(self):
        original = self.report.read_text(encoding="utf-8")
        for wrong in (f"/blob/{OTHER}/README.md", f"/blob/{REV}/proof.lean"):
            with self.subTest(wrong=wrong):
                self.report.write_text(original, encoding="utf-8")
                self.change(self.report, f"/blob/{REV}/README.md", wrong)
                with self.assertRaisesRegex(ValueError, "wrong target or revision"):
                    campaign.validate(self.root)

    def test_wrong_revision_in_split_report(self):
        self.change(self.part, REV, OTHER)
        with self.assertRaisesRegex(ValueError, "declared revision"):
            campaign.validate(self.root)

    def test_conflicting_revision_declarations(self):
        original = self.part.read_text(encoding="utf-8")
        code = f"Revision reviewed: `{REV}`"
        tree = f"[Tree]({campaign.REPO_URL}/tree/{REV}/)"
        for first, second in ((code, tree), (tree, code), (tree, tree), (code, code)):
            with self.subTest(first=first, second=second):
                self.part.write_text(original, encoding="utf-8")
                self.change(self.part, code, first + ". " + second.replace(REV, OTHER))
                with self.assertRaisesRegex(ValueError, "declared revision"):
                    campaign.validate(self.root)

    def test_agreeing_revision_declarations(self):
        code = f"Revision reviewed: `{REV}`"
        self.change(self.part, code, f"{code}. [Tree]({campaign.REPO_URL}/tree/{REV})")
        self.assertEqual(len(campaign.validate(self.root)), 1)

    def test_omitted_split_report(self):
        self.change(self.index, f" · [Math]({self.part.name})", "")
        with self.assertRaisesRegex(ValueError, "list each published review report"):
            campaign.validate(self.root)

    def add_review(self, number, second_result="Checked."):
        report = self.index.parent / f"pass-{number}.md"
        report.write_text(
            f"Revision reviewed: `{REV}`.\n\n| Pinned path | Lines | Review |\n|---|---|---|\n"
            f"| `proof.lean` | 7 | {second_result} |\n| `README.md` | 11 | Read. |\n",
            encoding="utf-8",
        )
        with self.index.open("a", encoding="utf-8") as index:
            index.write(f"| {number} | `{REV}` | 2 | [Review]({report.name}) | Rechecked. |\n")

    def test_missing_review_and_out_of_order_index(self):
        self.add_review("0003")
        with self.assertRaisesRegex(ValueError, "expected consecutive review 0002"):
            campaign.validate(self.root)
        rows = self.index.read_text(encoding="utf-8").splitlines()
        self.index.write_text("\n".join(reversed(rows)) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "expected consecutive review 0001"):
            campaign.validate(self.root)

    def test_report_requires_its_own_file_rows(self):
        extra = self.index.parent / "0001-extra.md"
        extra.write_text(f"Revision reviewed: `{REV}`.\n", encoding="utf-8")
        self.change(self.index, "| Found a boundary case.", f"· [Extra]({extra.name}) | Found a boundary case.")
        with self.assertRaisesRegex(ValueError, "no file dispositions"):
            campaign.validate(self.root)

    def test_middle_metadata_cannot_replace_final_disposition(self):
        self.change(self.part, "| Pinned source | Result |", "| Pinned source | Lines | Result |")
        self.change(self.part, "|---|---|", "|---|---|---|")
        self.change(self.part, "| Checked. |", "| 10 | |")
        with self.assertRaisesRegex(ValueError, "missing file disposition"):
            campaign.validate(self.root)
        self.change(self.part, "| 10 | |", "| 10 |")
        with self.assertRaisesRegex(ValueError, "missing file disposition"):
            campaign.validate(self.root)
        self.change(self.part, "| 10 |", "| 10 | | |")
        with self.assertRaisesRegex(ValueError, "missing file disposition"):
            campaign.validate(self.root)

    def test_copied_dispositions_ignore_order_metadata_and_part_boundaries(self):
        self.add_review("0002")
        with self.assertRaisesRegex(ValueError, "duplicate review 0001"):
            campaign.validate(self.root)

    def test_hidden_tables_do_not_supply_dispositions_or_index_rows(self):
        for path, message in ((self.index, "list each published review"),
                              (self.part, "no file dispositions")):
            original = path.read_text(encoding="utf-8")
            intro, table = ("", original) if path == self.index else original.split("\n\n", 1)
            for start, end in ((" ````markdown", "````"), (" ~~~", "  ~~~~"), ("<!--", "-->")):
                with self.subTest(path=path.name, start=start):
                    path.write_text(f"{intro}\n\n{start}\n{table}{end}\n", encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, message):
                        campaign.validate(self.root)
            path.write_text(original, encoding="utf-8")

    def test_report_requires_correctly_sized_delimiter(self):
        original = self.part.read_text(encoding="utf-8")
        for delimiter in ("", "|---|", "|---|---|---|", "|---|text|", "||---|---|"):
            with self.subTest(delimiter=delimiter):
                self.part.write_text(original.replace("|---|---|", delimiter), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "invalid table delimiter"):
                    campaign.validate(self.root)

    def test_different_review_at_same_revision_and_unrelated_markdown(self):
        self.add_review("0002", "Used a different example with |x| = 1.")
        (self.index.parent / "notes.md").write_text("Scratch notes.\n", encoding="utf-8")
        self.assertEqual(len(campaign.validate(self.root)), 2)


if __name__ == "__main__":
    unittest.main()
