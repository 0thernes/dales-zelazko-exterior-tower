"""Compile the five companion modules and check their seven literal public contracts."""

import os
import subprocess
import tempfile
from pathlib import Path


def main():
    project = Path(__file__).resolve().parents[1] / "lean"
    compiler = subprocess.check_output(["lean", "--githash"], text=True).strip()
    if compiler != "eb6cafb7290e8bd5f2937522d8d804f58f02bafc":
        raise SystemExit(f"unexpected Lean compiler commit {compiler}")

    flags = ["lean", "-j1", "-DwarningAsError=true", "-R", str(project)]
    with tempfile.TemporaryDirectory(prefix="dz-companion-") as temp:
        env = os.environ.copy()
        env["LEAN_PATH"] = os.pathsep.join(
            path for path in (temp, env.get("LEAN_PATH")) if path
        )
        for name in ("PhaseBound", "FiniteDivision", "AffineEndpoint", "WedgePlateau", "JustInfinite"):
            target = Path(temp) / f"{name}.olean"
            subprocess.run(
                [*flags, "-o", str(target), str(project / f"{name}.lean")],
                check=True,
                cwd=project,
                env=env,
            )
        subprocess.run(
            [*flags, str(project / "CompanionContracts.lean")],
            check=True,
            cwd=project,
            env=env,
        )
    print("Seven public theorem types and their exact axiom reports passed.")


if __name__ == "__main__":
    main()
