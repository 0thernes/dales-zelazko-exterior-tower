"""Replay the pinned OMA.disproof export with nanoda and an optional false proof value."""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXPORT_HASH = "7b4d06ff3fad3e0c61db4ce98becdc6ef4a43ebafc403e95251338f6cfc0dc34"
CONTROL_HASH = "ff24d325193ff355bd5a19f97444747f922ee9031aa12d333361e557a74be51c"


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def check(binary, export, directory):
    config = {
        "export_file_path": str(export),
        "num_threads": 2,
        "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"],
        "unpermitted_axiom_hard_error": True,
        "nat_extension": True,
        "string_extension": True,
        "pp_declars": ["OMA.disproof"],
        "pp_to_stdout": True,
        "print_axioms": True,
        "print_success_message": True,
    }
    config_path = directory / "nanoda.json"
    config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    result = subprocess.run(
        [str(binary), str(config_path)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        encoding="utf-8", errors="replace", check=False,
    )
    print(result.stdout, end="")
    print("nanoda exit", result.returncode)
    return result


def corrupt_target(source, destination):
    """Replace the final proof-value reference with the theorem's proposition in a copy."""
    shutil.copyfile(source, destination)
    with destination.open("r+b") as target:
        target.seek(-256, 2)
        start = target.tell()
        tail = target.read()
        last = tail.rstrip(b"\n").rsplit(b"\n", 1)[-1]
        theorem = json.loads(last)["thm"]
        if (theorem["name"], theorem["type"], theorem["value"]) != (340531, 3742482, 6974628):
            raise ValueError("unexpected final theorem in the pinned export")
        modified = last.replace(b'"value":6974628', b'"value":3742482')
        target.seek(start + tail.index(last))
        target.write(modified)
    if digest(destination) != CONTROL_HASH:
        raise ValueError("negative-control export digest differs from the recorded mutation")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path, help="nanoda_bin built at the revision in audit/nanoda.md")
    parser.add_argument("export", type=Path, help="the pinned declaration's NDJSON export")
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    binary, export = args.binary.resolve(), args.export.resolve()
    if digest(export) != EXPORT_HASH:
        raise SystemExit("input differs from the recorded OMA.disproof export")
    print(f"Export SHA-256 {EXPORT_HASH}\nChecker binary SHA-256 {digest(binary)}", flush=True)
    with tempfile.TemporaryDirectory(prefix="dz-nanoda-") as temp:
        directory = Path(temp)
        accepted = check(binary, export, directory)
        if (accepted.returncode != 0 or "theorem OMA.disproof :" not in accepted.stdout
                or "Checked 54927 declarations with no errors" not in accepted.stdout):
            raise SystemExit("expected acceptance and target declaration were not both recorded")
        if args.negative_control:
            corrupted = directory / "negative.ndjson"
            corrupt_target(export, corrupted)
            print(f"Negative-control SHA-256 {CONTROL_HASH}", flush=True)
            rejected = check(binary, corrupted, directory)
            if rejected.returncode == 0 or "assertion failed: self.def_eq(u, v)" not in rejected.stdout:
                raise SystemExit("expected rejection at the definitional-equality check")


if __name__ == "__main__":
    # Preserve the printed Lean theorem and its Unicode symbols in redirected logs.
    sys.stdout.reconfigure(encoding="utf-8")
    main()
