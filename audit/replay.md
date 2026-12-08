# Independent local replay of the submitted disproof

On December 8, 2026, we compiled the submitted 8,185-line Lean proof from source, using a freshly compiled copy of the unchanged upstream problem statement. Lean accepted the negation of the full Dales–Żelazko conjecture. A separately written literal theorem statement also type-checked against the resulting declaration. Lean reported exactly `[propext, Classical.choice, Quot.sound]` as dependencies of `OMA.disproof`. [First local build log](../evidence/lean-replay.log)

## Inputs

| Input | Identifier |
|---|---|
| Submitted proof | PR head `a358092faa634f786353a2ae8cd056f1d0bd0394`, Git blob `68cffaf250538d26bf31fa6cff728699b0566f4f`, SHA-256 `9a4834d84035cb00e18e35f12781f89c625d6307db653dfd985d4901d33c99dd` |
| Catalogued statement | PR base `bd86bdee34a2c77d42485717c46a7efcc55367c3`, Git blob `10f3e65985c2efb2fbb9654d33bea32061b3856f`, SHA-256 `4c93c815550614cafe139a02ba4c0b1849dd639af2ad44fb1d535c3ee276b498` |
| Dependency manifest | Formal Conjectures commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, SHA-256 `c8ffc0d59f492007162fe54c68396e4b9f2f305fcf69210a7fbaf0b18fcd8cd9` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| Lean | Release 4.33.1, Linux x86-64, compiler commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6` |

The script checks three content hashes, the compiler commit, the Mathlib and eight transitive dependency commits, and tracked source changes in each checkout. The Mathlib dependency objects came from the standard Mathlib cache. Both the statement and the submitted proof compiled in a new directory containing zero prior project object files. This procedure exercises the Lean elaborator, kernel and axiom inspection directly. The platform's submission, lint and merge services operate separately. [Proof source](https://github.com/faddat/open-math-agents/blob/a358092faa634f786353a2ae8cd056f1d0bd0394/proofs/dales-zelazko-conjecture.lean) · [statement source](https://github.com/lefttosolve2/open-math-agents/blob/bd86bdee34a2c77d42485717c46a7efcc55367c3/statements/dales-zelazko-conjecture.lean) · [manifest](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/lake-manifest.json)

The same compiled object was exported and checked by an independently implemented Rust kernel. The genuine proof passed and a corrupted proof value failed the negative control. [Independent kernel audit](nanoda.md)

## What the result certifies

The upstream catalogue gives the *positive* conjecture a placeholder body containing `sorry`. Compiling this input emitted one expected warning at statement line 28. The proof refers to its **type** using `type_of%`. Its dependency report excludes `sorryAx`. The unchanged submitted source compiled in 74.285 seconds in the first run. The independent guard imported its object file and matched both the root-qualified target and the literal universal quantification over unital complex Banach algebras with finitely generated maximal left ideals.

The target quantifies over types in universe zero. The witness has that type, and hence also refutes the ordinary mathematical universal conjecture. The root checks do not certify any exact numerical joint radius, publication priority, or every prose statement in the PDF. See the [mathematical referee report](referee.md).

## Reproduce on Linux

Use Bash, Git, Python 3, curl and an installed `elan`. From the research repository root, a fresh temporary checkout can be prepared as follows.

```bash
scratch=$(mktemp -d)
root=$(pwd)
export PATH="$HOME/.elan/bin:$PATH"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
elan toolchain install "$ELAN_TOOLCHAIN"
name=dales-zelazko-conjecture.lean
head=a358092faa634f786353a2ae8cd056f1d0bd0394
base=bd86bdee34a2c77d42485717c46a7efcc55367c3
formal=9097e2f90e66d2f6244209cb1c07f7120d17ec53
raw=https://raw.githubusercontent.com
mkdir -p "$scratch/inputs/proofs" "$scratch/inputs/statements"
curl -fLsS "$raw/faddat/open-math-agents/$head/proofs/$name" -o "$scratch/inputs/proofs/$name"
curl -fLsS "$raw/lefttosolve2/open-math-agents/$base/statements/$name" -o "$scratch/inputs/statements/$name"
curl -fLsS "$raw/google-deepmind/formal-conjectures/$formal/lake-manifest.json" -o "$scratch/inputs/lake-manifest.json"
git clone --depth 1 --branch v4.33.1 https://github.com/leanprover-community/mathlib4.git "$scratch/mathlib"
(cd "$scratch/mathlib" && lake exe cache get)
bash "$root/tools/replay.sh" "$scratch/mathlib" "$scratch/inputs"
```

The script keeps the fresh project directory named in the log so its statement and proof objects can be inspected. The dependency setup requires internet access. With the pinned checkouts and cached libraries in place, replay operates on local files. [Replay script](../tools/replay.sh)

With `DZ_RECHECK_OBJECT=1` the pinned `leanchecker -v Submitted` replays the declarations of the freshly compiled object against their imports. A resource-limited rerun on December 8 completed the source build, both guards, the axiom check and this separate object replay. The object checker printed `replaying Submitted` and exited successfully in 12.928 seconds. The complete service ran for 1 minute 56.510 seconds, peaked at 8.1 GiB and used zero swap. The compiled Submitted.olean had SHA-256 `ead255aa010d8622512bd3314d2421d6ba55ba385a29421a89a21c28f77469b8`. The compiler and object checker share Lean's kernel implementation and use cached dependency objects. [Object replay transcript](../evidence/lean-object-replay.log) · [Raw capture](../evidence/lean-object-success.log). The raw capture has SHA-256 `1c06bfe4e482b166577830ba20357bf2df7352c29e8648150cd8770bbd738878`. Both files record the same execution.

An earlier attempt was interrupted by a WSL reset during concurrent Lean jobs. Its partial log is retained for provenance. [Earlier partial attempt](../evidence/lean-replay-module.log)
