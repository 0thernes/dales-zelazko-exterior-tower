"""Check the published review inventories against their recorded Git trees offline."""

import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/0thernes/dales-zelazko-exterior-tower"
PATH_HEADERS = {
    "Tracked path at audited revision", "Audited path", "Pinned path",
    "Pinned source", "Path at audited revision",
}
REPORT_NAME = r"(?:pass-\d{4}(?:-[0-9a-f]+)?|\d{4}-[a-z-]+)\.md"


def visible_lines(path):
    """Mask top-level fenced examples and HTML comment blocks, preserving line numbers."""
    closing_fence = None
    in_comment = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if closing_fence:
            if closing_fence.fullmatch(line):
                closing_fence = None
        elif in_comment or re.match(r"^ {0,3}<!--", line):
            in_comment = "-->" not in line
        else:
            fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
            if not fence or (fence[1][0] == "`" and "`" in fence[2]):
                yield line
                continue
            marker = fence[1]
            closing_fence = re.compile(rf" {{0,3}}{marker[0]}{{{len(marker)},}}[ \t]*")
        yield ""


def read_index(directory):
    reviews = {}
    listed = []
    for line in visible_lines(directory / "README.md"):
        if not re.match(r"^\|\s*\d", line):
            continue
        fields = [cell.strip() for cell in line.strip("|").split("|")]
        if len(fields) != 5:
            raise ValueError(f"invalid index row: {line}")
        number, pin, total, links, finding = fields
        commit = re.fullmatch(r"`([0-9a-f]{40})`", pin)
        reports = re.findall(r"\[[^\]]+\]\(([^)]+)\)", links)
        if (not re.fullmatch(r"\d{4}", number) or number in reviews or not commit
                or not total.isdigit() or not finding or not reports):
            raise ValueError(f"invalid or duplicate index entry for review {number}")
        expected_number = f"{len(reviews) + 1:04d}"
        if number != expected_number:
            raise ValueError(f"expected consecutive review {expected_number}, found {number}")
        if (not re.fullmatch(rf"pass-{number}(?:-[0-9a-f]+)?\.md", reports[0])
                or any(not re.fullmatch(rf"{number}-[a-z-]+\.md", p) for p in reports[1:])):
            raise ValueError(f"unexpected report name in review {number}")
        reviews[number] = (commit[1], int(total), reports)
        listed.extend(reports)
    published = {p.name for p in directory.glob("*.md") if re.fullmatch(REPORT_NAME, p.name)}
    if not reviews or len(listed) != len(set(listed)) or set(listed) != published:
        raise ValueError("index must list each published review report exactly once")
    return reviews


def file_rows(report, revision):
    lines = list(visible_lines(report))
    intro = next((line for line in lines if line.strip() and not line.startswith("#")), "")
    tree_link = re.search(re.escape(REPO_URL) + r"/tree/([0-9a-f]{40})/?\)", intro)
    code_pin = re.search(r"(?:Revision reviewed:|baseline is commit) `([0-9a-f]{40})`", intro)
    pin = tree_link or code_pin
    if not pin or pin[1] != revision:
        raise ValueError(f"{report.name}: declared revision must be {revision}")

    table_header = None
    column_count = 0
    needs_delimiter = False
    found_row = False
    for number, line in enumerate(lines, start=1):
        if needs_delimiter:
            separators = line.strip().removeprefix("|").removesuffix("|").split("|")
            if (len(separators) != column_count
                    or not all(re.fullmatch(r":?-+:?", item.strip()) for item in separators)):
                raise ValueError(f"{report.name}:{number}: invalid table delimiter")
            needs_delimiter = False
            continue
        if not line.startswith("|"):
            table_header = None
            continue
        cells = line.strip().removeprefix("|").removesuffix("|")
        cell, _, rest = cells.partition("|")
        cell = cell.strip()
        if cell in PATH_HEADERS:
            table_header = cell
            column_count = 1 + len(rest.split("|"))
            needs_delimiter = True
            continue
        if not table_header:
            continue
        # Earlier columns contain paths and optional sizes. Preserve literal bars in final prose.
        fields = cells.split("|", column_count - 1)
        if len(fields) != column_count or not fields[-1].replace("|", "").strip():
            raise ValueError(f"{report.name}:{number}: missing file disposition")
        disposition = fields[-1].strip()
        link = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", cell)
        if table_header not in {"Pinned source", "Pinned path"}:
            if not link:
                raise ValueError(f"{report.name}:{number}: expected a pinned Git link")
            path, url = link.groups()
            if url != f"{REPO_URL}/blob/{revision}/{path}":
                raise ValueError(f"{report.name}:{number}: wrong target or revision for {path}")
        else:
            source = re.fullmatch(r"`([^`]+)`(?: \(\d+(?: lines)?\))?", cell)
            if not source:
                raise ValueError(f"{report.name}:{number}: invalid path cell {cell!r}")
            path = source[1]
        found_row = True
        yield path, disposition
    if needs_delimiter:
        raise ValueError(f"{report.name}: missing table delimiter")
    if not found_row:
        raise ValueError(f"{report.name}: report contains no file dispositions")


def git_paths(root, revision):
    result = subprocess.run(
        ["git", "--no-replace-objects", "-C", str(root), "ls-tree", "-rz", "--name-only",
         revision + "^{commit}"], check=False, capture_output=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""},
    )
    if result.returncode:
        raise ValueError(
            f"cannot read commit {revision} and its tree locally. "
            "In a shallow clone run 'git fetch --unshallow origin', then retry. "
            + result.stderr.decode(errors="replace").strip()
        )
    return set(result.stdout.decode("utf-8").split("\0")[:-1])


def validate(root):
    directory = root / "audit" / "campaign"
    results = []
    first_seen = {}
    for number, (revision, total, reports) in read_index(directory).items():
        expected = git_paths(root, revision)
        entries = [row for name in reports for row in file_rows(directory / name, revision)]
        rows = Counter(path for path, _ in entries)
        differences = {
            "missing": expected - rows.keys(), "unexpected": rows.keys() - expected,
            "duplicate": {path for path, count in rows.items() if count > 1},
        }
        problems = [f"{kind}: {', '.join(sorted(paths))}" for kind, paths in differences.items()
                    if paths]
        if total != len(expected):
            problems.append(f"index reports {total} files, Git has {len(expected)}")
        if problems:
            raise ValueError(f"review {number}: " + "; ".join(problems))
        # Review order, report boundaries and optional metadata do not change the findings.
        digest = hashlib.sha256(json.dumps(sorted(entries), ensure_ascii=False).encode()).digest()
        key = (revision, digest)
        if key in first_seen:
            raise ValueError(f"review {number}: file dispositions duplicate review {first_seen[key]}")
        first_seen[key] = number
        results.append(f"{number}  {revision}  {len(expected)} tracked files")
    return results


if __name__ == "__main__":
    try:
        print("\n".join(validate(ROOT)))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
