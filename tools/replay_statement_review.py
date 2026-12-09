"""Replay the pinned 0thernes/HumanLean comparison on the cofinite-ideal theorem."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "audit" / "statement-review"
REVISION = "9242c138ebd718d26f001d09cdc73a0bf00a4747"
NAME = "ExteriorTower.exists_maximal_infinite_codim"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("humanlean_checkout", type=Path)
    args = parser.parse_args()

    # Upstream opens Lean source with the platform default encoding.
    if not sys.flags.utf8_mode:
        return subprocess.call(
            [sys.executable, "-X", "utf8", "-B", str(Path(__file__).resolve()), *sys.argv[1:]]
        )

    with tempfile.TemporaryDirectory(prefix="dz-humanlean-") as raw:
        scratch = Path(raw)
        package = scratch / "humanlean"
        package.mkdir()
        for name in ("__init__", "util", "comparator", "banned"):
            data = subprocess.check_output(
                ["git", "-C", str(args.humanlean_checkout), "show",
                 f"{REVISION}:humanlean/{name}.py"]
            )
            (package / f"{name}.py").write_bytes(data)
        sys.path.insert(0, str(scratch))
        from humanlean.banned import check
        from humanlean.comparator import compare_files

        challenge = REVIEW / "Challenge.lean"
        solution = ROOT / "lean" / "JustInfinite.lean"
        ok, report = compare_files(challenge, solution, [NAME])
        print(report)
        if not ok:
            return 1

        # Scan the working sources. Dependency caches and ignored build products
        # are outside the scope of the six local proof/contract files.
        source = scratch / "companion"
        source.mkdir()
        for path in (ROOT / "lean").glob("*.lean"):
            shutil.copyfile(path, source / path.name)
        shutil.copyfile(REVIEW / "PolynomialWitness.lean", source / "PolynomialWitness.lean")
        ok, report = check(source)
        print(report)
        if not ok:
            return 1

        text = solution.read_text(encoding="utf-8")
        old = "∀ J : Ideal R, Q < J"
        if text.count(old) != 1:
            raise ValueError("strict-extension mutation no longer has exactly one target")
        mutation = scratch / "NonStrict.lean"
        mutation.write_text(text.replace(old, "∀ J : Ideal R, Q ≤ J"), encoding="utf-8")
        ok, report = compare_files(challenge, mutation, [NAME])
        if ok or report != f"{NAME} signature mismatch":
            raise ValueError(f"unexpected verdict for the non-strict extension: {report}")
        print("Non-strict extension rejected by HumanLean.")
        return 0


if __name__ == "__main__":
    sys.exit(main())