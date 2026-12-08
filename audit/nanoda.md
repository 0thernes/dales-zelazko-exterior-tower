# Independent Rust kernel replay of the submitted disproof

On December 8, 2026, nanoda checked all 54,927 declarations in the dependency closure of `OMA.disproof`. It printed the negation of the universal complex Banach algebra conjecture, listed three axioms and exited 0 with zero errors. On a control export with one invalid proof reference, the same binary rejected the final declaration at a definitional-equality check. The theorem and exterior tower construction are due to the upstream submission authors. The contribution here is an independent implementation check of their exported proof. [Recorded results](../evidence/nanoda-replay.txt) · [Submitted proof](https://github.com/faddat/open-math-agents/blob/a358092faa634f786353a2ae8cd056f1d0bd0394/proofs/dales-zelazko-conjecture.lean)

## What was checked

The original source replay compiled the pinned upstream statement and proof, matched the root theorem to the literal conjecture in a second declaration, and ran Lean's object checker. This audit used that replay's `Submitted.olean` and checked the statement, proof and object digests before export. Lean4Export was built from its 4.33.0 tag with the exact Lean 4.33.1 compiler used for the submitted proof. The NDJSON metadata records Lean 4.33.1 and its compiler commit. A scan of the 7,371,181 NDJSON records resolved the final name to `OMA.disproof`, confirmed it carried a proof value, and found axiom records for `propext`, `Quot.sound`, and `Classical.choice`. [Source replay and literal type guard](replay.md) · [Lean4Export source](https://github.com/leanprover/lean4export/tree/15f6055e299ad5b89345e533cc2192f4cc00f659)

Nanoda is a Rust implementation of Lean's type checker. Its only proof input was the serialized export. The configuration treated every unlisted axiom as a hard error. The natural-number and string extensions were enabled. The checker also printed the target type, including the universal quantification over complete unital complex normed algebras and the algebraic finite generation of each maximal left ideal. The pretty printer hides proof terms as `_` in this display. The theorem record itself has a proof value and the checker verified it. The positive conjecture's upstream placeholder does not appear among the exported axioms. [Nanoda source and configuration](https://github.com/ammkrn/nanoda_lib/tree/7aa17cf6d5aca6a298db935f5a317076db2d1e25) · [Export format](https://github.com/leanprover/lean4export/blob/15f6055e299ad5b89345e533cc2192f4cc00f659/format_ndjson.md)

The export is 395,793,184 bytes. The clean native Windows run took 35.126 seconds with two checking workers, a 4 GiB process memory limit and 536,530,944 bytes of peak process commit. An initial native run accepted the same mathematical declarations but lacked a pretty-printer output destination. The recorded clean run printed the theorem and all three axioms. Two earlier Linux checker launches were interrupted during WSL service transitions. Only the completed native run supplies the clean checker verdict. Independent kernel agreement still relies on the stated axioms, the intended interpretation of the mathematical statement and the provenance of the pinned input. Historical priority and the subsequent tower papers require separate evidence.

## Reproduce from source

Use the [Linux source replay instructions](replay.md#reproduce-on-linux) first. Keep its Mathlib checkout and the directory printed after `Fresh project build`. The commands below use Bash, Git, Elan, Rust with Cargo, and Python 3.8 or later. Replace `mathlib` and `submitted` with absolute paths from that run. Set `repo` to the absolute path of this repository.

```bash
set -euo pipefail
repo=$(pwd -P)
mathlib=/absolute/path/to/pinned/mathlib
submitted=/absolute/path/to/dz-lean-replay.directory
audit=$(mktemp -d)
export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
git clone https://github.com/leanprover/lean4export.git "$audit/exporter"
git -C "$audit/exporter" checkout --detach 15f6055e299ad5b89345e533cc2192f4cc00f659
(cd "$audit/exporter" && lake build lean4export)
(
  cd "$mathlib"
  export LEAN_PATH="$submitted:$(lake env printenv LEAN_PATH)"
  "$audit/exporter/.lake/build/bin/lean4export" Submitted -- OMA.disproof > "$audit/disproof.ndjson"
)
git clone https://github.com/ammkrn/nanoda_lib.git "$audit/nanoda"
git -C "$audit/nanoda" checkout --detach 7aa17cf6d5aca6a298db935f5a317076db2d1e25
cargo build --manifest-path "$audit/nanoda/Cargo.toml" --release --locked -j 2
python3 "$repo/tools/check_nanoda.py" "$audit/nanoda/target/release/nanoda_bin" \
  "$audit/disproof.ndjson" --negative-control
```

The [portable checker driver](../tools/check_nanoda.py) verifies the recorded export SHA-256 and generates the three-axiom configuration. It requires the checker's own successful declaration count and printed target name. With `--negative-control` it makes a temporary copy, replaces the last theorem's proof-value reference with its own statement, verifies the changed digest, and checks that nanoda rejects this copy. The genuine export and the corrupted copy have identical lengths. The test uses about 396 MB of temporary disk space in addition to the genuine export. The pinned exporter can be run on Linux and the resulting file checked on Windows, substituting `nanoda_bin.exe` for the executable name. The binary digests in the receipt identify local builds and can vary with compiler and platform.

Credit for the export implementation belongs to the Lean4Export contributors, and credit for the independent Rust kernel belongs to nanoda's authors and contributors. [Lean4Export](https://github.com/leanprover/lean4export) · [Nanoda](https://github.com/ammkrn/nanoda_lib)
