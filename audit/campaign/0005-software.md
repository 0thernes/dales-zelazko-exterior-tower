# Pass 0005 software review at f770065

This review covers every tracked file under `src/`, `tests/`, `tools/` and `examples/`, as well as the Makefile and CI workflow, at commit `f77006545e4511232f5b660dcaa5ba8a067ba3cb`. The detached baseline contained 37 paths in this scope. Its working tree stayed clean. The table records source inspection and the checks performed for each path. [Frozen tree](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/f77006545e4511232f5b660dcaa5ba8a067ba3cb)

## Findings at the frozen revision

| Class | Observation | Disposition sent to the maintainer |
|---|---|---|
| Bug | The documented Nanoda wrapper failed on Windows when stdout was redirected with the default CP1252 encoding. It decoded the proof checker's output as UTF-8, then raised `UnicodeEncodeError` on the logical arrow while printing the theorem. The negative control never started on that run. | Emit the captured UTF-8 transcript without depending on the redirected console encoding. Test a CP1252 parent stream. Setting `PYTHONIOENCODING=utf-8` allowed the full genuine/negative replay described below. |
| Bug | The default GNU Make goal changed from finite verification to lint when the lint recipe was inserted first. On the pinned checkout, `mingw32-make -n` printed only the Ruff command. An explicit `mingw32-make verify` ran the finite suite. | Restore the original default with `.DEFAULT_GOAL := verify` or put the verify recipe first. |
| Bug | The affine endpoint helper grouped signed frequencies by their integer labels. On the row with equal cosine coefficients at frequencies −1 and +1, `haar_square` returned 1/2 instead of 1. For equal sine coefficients it returned 1/2 instead of zero. Both rows have squared Euclidean norm two. The released computations use nonnegative frequencies. | Combine cosine coefficients at the same absolute frequency and combine sine coefficients with the sign of the frequency, or declare and enforce the nonnegative input domain. Include the two analytic controls. |
| Bug | Overlapping entries into the old decimal-output context manager can change the interpreter's limit permanently. From a limit of 640, two contexts for inputs near 900 and 1500 digits were entered and exited in interleaved order. The second context lost its requested limit and the final setting was 901. The current calculators all use `exact_json.py`. | Resolve the unused helper's compatibility status, and retire it or synchronize supported writers and test restoration. The current CLI test suite uses no process-wide limit changes when serializing results. |
| Issue | Six groups of 12 writers simultaneously replaced one temporary regular file on Windows. In this run 54 writes succeeded and 18 raised WinError 5. After every group the final file was a complete 16,384-byte payload from one writer. Staging directories were cleaned. | If concurrent writers must succeed, retry transient Windows replacement failures with a finite budget and propagate permanent failures. The result here establishes preservation of complete output under contention. |

## Kernel, release and output controls

* The genuine 395,793,184-byte export and the native Windows checker matched the recorded digests. With UTF-8 output the checker printed the negated universal statement and the three named axioms, checked 54,927 declarations and exited 0. The altered final proof-value export matched `ff24d325193ff355bd5a19f97444747f922ee9031aa12d333361e557a74be51c`; the same checker rejected it at definitional equality and exited 101. The wrapper exited 0 after both expected outcomes. This was a fresh check of existing exported bytes. The source-to-export build is documented separately. [Recorded inputs and reproducer](../nanoda.md)
* The downloaded v0.1.0 package matched 62 Git blobs, 828,602 bytes, 18 directory entries and both PDFs. The downloaded v0.2.0 package matched 109 blobs, 1,500,265 bytes, 22 directories and all separate PDFs. Supplying the tag alone failed with exit 2. In a disposable copy, changing a standalone PDF, updating its manifest entry and providing that new manifest digest still failed the independent comparison to the Git blob. [Historic asset verification](../review-index.md)
* The archive comparator checks names, file bytes, directory contents and the revision comment. Changing only the Unix executable bit on a ZIP member passed the inner content comparison but changed the SHA-256 of the ZIP. The authenticated outer digest detects that change for both distributed packages. Release claims about uploaded bytes and cross-format claims about Git file modes should keep this distinction.
* Independent injected failures during `fsync` and final replacement both preserved the preceding report, and the following write succeeded. A directory destination failed. A second hard link retained the former inode contents when the named target was replaced. These results concern atomic replacement of one directory entry.
* CPython 3.12 ran 33 tests with one POSIX-only skip, both at its normal input limit and with `PYTHONINTMAXSTRDIGITS=640`. The complete GNU Make verification target also passed using the local default Python 3.9, with two compatibility skips. Ruff passed for source, tools, tests and examples. Hosted CI, the mathematical papers and the separate companion Lean module build carry their own evidence.

## File dispositions

| Pinned path | Lines | What was checked |
|---|---:|---|
| `.github/workflows/ci.yml` | 78 | Reviewed the two jobs, read-only token, pinned actions, Python and Rust versions, three operating systems and subprocess boundaries. The finite commands ran through Make, and Ruff ran separately. |
| `Makefile` | 35 | Examined goal ordering, all verification commands and four paper recipes with fixed epochs. Explicit verification passed. The default-goal regression is recorded above. |
| `examples/word_powers.py` | 23 | Ran the normal entry point. It computed indices 4095, 2048 and 2731 and verified the ceiling-halving rule after squaring. |
| `src/decimal_output.py` | 22 | Traced the configurable process-wide limit through overlapping contexts and reproduced the restoration failure. |
| `src/dimer_window.py` | 59 | Reviewed integer dimensions, both parity formulas, duplicate-value aggregation and rational key serialization. Signed contractions and 15,000-site output passed. |
| `src/exact_json.py` | 23 | Reviewed string escaping and unrestricted serialization of already-computed integers. Checked with a 640-digit input guard. |
| `src/tower_radius.py` | 92 | Reviewed power sums, geometric tail and outward rounding. The CLI/golden and high-precision exact-data tests passed. |
| `src/word_index.py` | 57 | Examined the finite-period search, zero cutoff and binary restrictions. Example and invalid-input tests passed. |
| `tests/test_affine_gram.py` | 53 | Checked integer cancellation, log enclosure and deliberate incorrect determinant under optimized Python. All three methods passed. |
| `tests/test_decimal_output.py` | 50 | Large-result subprocesses and guard restoration passed under both parent configurations. The explicit 4,300-digit input ran under its stated subprocess guard. |
| `tests/test_dimer_window.py` | 85 | Replayed direct signed contractions on multiple alphabets and permutations, multiplicity sums and trace checks. |
| `tests/test_generated_output.py` | 45 | Disk-full injection and retry passed. POSIX symlink and mode checks were platform-skipped on Windows. The separate replacement and contention controls are above. |
| `tests/test_generator_changes.py` | 107 | Executed the subset-weight histogram, projection commutation and singular-sector comparisons. |
| `tests/test_lamplighter.py` | 49 | Replayed wrapped lamp cancellation, signed word orientation, exact counts and the six finite placement indices. |
| `tests/test_matrix_images.py` | 67 | Replayed truncated shifts, affine fixed-point congruences and Gaussian-coordinate conjugation tests. |
| `tests/test_projection_domains.py` | 30 | Tested rejection of words outside their lengths and elimination of explicit sparse zero rows. |
| `tests/test_tower_radius.py` | 123 | Tested the committed certificate in parsed and printed forms, bounded series against direct sums and nonorthogonal phase spaces. |
| `tests/test_word_index.py` | 107 | Tested six bounded label-matching models and the documented CLI examples, including error status for a nonbinary word. |
| `tools/agent_context.py` | 34 | Its source comparison passed in check mode. The write path uses the shared complete-file replacement helper. |
| `tools/check_affine_endpoint.py` | 308 | Replayed Gram/Parseval, varying phase and dependent-residue controls including 43,688 binary strings. Challenged the signs of aliased frequencies in the Haar integral. |
| `tools/check_affine_gram.py` | 143 | Replayed 4,046 off-diagonal sums, 21 Gram determinants, 2,275 telescoping identities and the rational constants. The optimized-process rejection test passed. |
| `tools/check_lamplighter.py` | 134 | Checked group shifts, cyclic character evaluation, repeated symbols and finite packet placements by execution. |
| `tools/check_marginals.py` | 110 | Checked wedge-support disjointness and phase histograms. The two scaled first deviations and the two-level marginal comparison passed. |
| `tools/check_matrix_pencil.py` | 95 | Ran the signed two-block witness and its extra whole-packet boundary tests. All 1,820 complete basis wedges vanished. |
| `tools/check_nanoda.py` | 91 | Ran the native checker on the pinned export. The encoding failure and complete UTF-8 positive/negative replay are recorded above. |
| `tools/check_principal_ideals.py` | 105 | Ran the finite enumeration, giving 597 quivers, 1,702 maximal ideals and 24 generators for each of the three matrix ideals. |
| `tools/check_release.py` | 141 | Exercised default and tagged trust inputs, standalone-PDF agreement, file-mode metadata and the independent archive hash. |
| `tools/fourier_packets.esk` | 49 | Inspected residue pairing, range termination and geometric-sum predicate. This source is byte-identical to the prior native replay. Its two successful Eshkol execution paths are recorded in the [earlier audit](0003-software.md). |
| `tools/generated_output.py` | 32 | Tested failure before replacement, failure during replacement, hard links, directory destinations, concurrent writers and retry. |
| `tools/plot_singlet.py` | 104 | Checked projector ranks, exact maximum and the pre-rendering assertions. Source matches the previously reproduced figure generator. |
| `tools/plot_tree_resolvent.py` | 55 | Checked log-sum rescaling, radius domain and direct-sum comparison. Source matches the previously reproduced figure generator. |
| `tools/replay.sh` | 68 | Examined input hashes, package-revision checks, scratch isolation and literal statement/axiom guards. The fresh Rust replay used its previously exported proof object. |
| `tools/replay_companion_contracts.py` | 39 | Traced the pinned Lean compiler check, temporary object precedence and sequential checking of three modules and five guarded public contracts. |
| `tools/singlet_check.py` | 76 | All 8,190 word coordinates and all 12 archived maxima agreed with the independent rational Gram computation. |
| `tools/tensor_check.py` | 65 | Ran 5,460 complex coefficient comparisons with integer phases, including nonreal cases and trace checks. |
| `tools/verify.py` | 230 | Ran exact exterior, phase and window checks with the native Rust comparator. Output serialization now uses the shared writer. |
| `tools/window.rs` | 96 | The checked-overflow Rust executable recomputed all 8,190 coordinates using sparse phase structure, Gram minors and exact Bareiss divisions. |

The 37 paths constitute the software contribution to one indexed review of this commit. Scientific input cases, binaries and reruns are counted only where they describe the domain of a particular check.
