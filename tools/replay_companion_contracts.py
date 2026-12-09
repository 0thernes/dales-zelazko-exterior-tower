"""Compile the five companion modules and check their seven literal public contracts."""

import hashlib
import os
import subprocess
import tempfile
from pathlib import Path


def main():
    project = Path(__file__).resolve().parents[1] / "lean"
    compiler = subprocess.check_output(["lean", "--githash"], text=True).strip()
    if compiler != "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9":
        raise SystemExit(f"unexpected Lean compiler commit {compiler}")

    modules = ("PhaseBound", "FiniteDivision", "AffineEndpoint", "WedgePlateau", "JustInfinite")
    with tempfile.TemporaryDirectory(prefix="dz-companion-") as temp:
        stage = Path(temp)
        # Hash the very bytes the compiler will consume, including the literal contracts.
        for name in (*modules, "CompanionContracts"):
            filename = f"{name}.lean"
            source = (project / filename).read_bytes()
            (stage / filename).write_bytes(source)
            print(f"{hashlib.sha256(source).hexdigest()}  {filename}", flush=True)
        flags = ["lean", "-j1", "-DwarningAsError=true", "-R", str(stage)]
        env = os.environ.copy()
        env["LEAN_PATH"] = os.pathsep.join(
            path for path in (temp, env.get("LEAN_PATH")) if path
        )
        for name in modules:
            subprocess.run(
                [*flags, "-o", str(stage / f"{name}.olean"), str(stage / f"{name}.lean")],
                check=True,
                cwd=project,
                env=env,
            )
        subprocess.run(
            [*flags, str(stage / "CompanionContracts.lean")],
            check=True,
            cwd=project,
            env=env,
        )
    print("Seven public theorem types and their exact axiom reports passed.")


if __name__ == "__main__":
    main()
