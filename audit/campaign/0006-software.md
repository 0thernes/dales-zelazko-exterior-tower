# Software review of the 0.3.0 release

The frozen [v0.3.0 commit](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/a127e9dcb33da2061b8ca82fa8d07d52430a2c8c) supplies this inventory. This review covers the 45 software, test, example, build and workflow paths in the [pinned Git tree](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/a127e9dcb33da2061b8ca82fa8d07d52430a2c8c). Their 4,273 source lines matched the Git blobs after newline normalization. The tests and findings below apply to the tagged source. Follow-up repairs were exercised separately in the working tree.

## Findings

- **Blindspot in the native basis order.** Reversing every qubit index of every native Moonlab state still passed the singlet-overlap test and all 8,190 coordinate comparisons. A single X gate on qubit zero of a three-qubit register moved from index 1 to index 4 under that mutation. Reflection preserves the reported projector diagonals. The follow-up checker tests the three single-X states at indices 1, 2 and 4. The original native DLL passes and the reflected mutation fails at qubit zero.
- **Error on an unreduced modular representative.** The five-dimensional rank routine attempted to invert 1009 modulo 1009 on the one-row input 1009 E00. The correct rank is zero. The follow-up normalizes each row on entry. All matrices used by the published certificate were already reduced. The degree-958 product still has determinant 324 modulo 1009.
- **Two domain gaps.** The Fourier helper returned its degree-zero vector for degree −1. The lamplighter helper accepted an empty word on a zero-length cycle and a negative letter produced a floating-point numerator. The follow-up accepts integer-like parameters, enforces nonnegative Fourier degree, positive cycle length and binary letters, and preserves the valid degree-zero and empty-word identities.
- **Gap in the review inventory.** In a temporary copy of the real campaign records, deleting the entire review description for `tools/verify.py` while retaining its numeric line-count cell still passed every inventory. Check the disposition cell itself. The main Make target and hosted workflow also omit an unmocked campaign replay. A full-history checkout can exercise the recorded pins.
- **Release index maintenance.** Version 0.3.0 is present in the pinned CFF and changelog. At the pin, standards entry A08 discusses 0.2.0 and the historic default of the release checker is explicitly 0.1.0. The later 0.3.0 release receipt supplies the hosted asset digest and generic invocation. Update the active standards index to reference that receipt, preserving the immutable historical records.

## Verification

The pinned CPython 3.12 Windows suite discovered 47 tests, with one POSIX-only skip. CPython 3.9 under optimization discovered 47, with three skips. Ruff passed. The full Rust-backed JSON report matched the committed bytes, including all 8,190 projector coordinates. Both standalone matrix witnesses, the finite affine controls, the tensor verifier and the three small-algebra controls ran successfully. The example reported first zero powers 4095, 2048 and 2731.

Twenty small 13-by-25 integer matrices with a constructed row dependence agreed between exact rational elimination and reduced modular elimination. Removing signs from the dimension-five determinant and cut check was detected. Repeating a single first-stage wedge in the dimension-three certificate dropped its measured ranks to 9,1,1,1,1 and was rejected. The native CPU Moonlab binary reproduced the published maximum error of 4.4408920985006262e-16.

The 0.1.0 and 0.2.0 downloaded archives matched 62 and 109 blobs with their standalone PDFs. The 0.3.0 archive matched 133 blobs, 1,800,336 uncompressed bytes, 22 directory entries and all four standalone PDFs. The manifest digest came from the public GitHub release metadata. The restoration clone predated the local 0.3.0 tag, so the public checker function was called with the full known commit and manifest digest. The public release receipt documents the ordinary tagged CLI. [Release metadata](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/tag/v0.3.0)

## Source dispositions

| Pinned path | Lines | What was checked |
|---|---:|---|
| `.github/workflows/ci.yml` | 82 | Reviewed pinned actions, token permissions, three-OS matrix, four companion modules and six Lean contracts. It exercises the finite checkers and both Rust binaries. It omits the unmocked campaign validator. |
| `Makefile` | 38 | Compared verify recipes with CI and the four paper targets with their fixed source epochs. Ran the constituent finite commands directly on Windows. |
| `examples/word_powers.py` | 23 | Ran all examples and checked the squared-word ceiling identity at each word. |
| `src/decimal_output.py` | 29 | Checked the bit-length upper bound, cooperating RLock, exception restoration and unlimited-digit mode against tests. |
| `src/dimer_window.py` | 59 | Checked parity cases, merged equal probabilities, exact multiplicities and full-fiber cases against contraction tests. |
| `src/exact_json.py` | 23 | Traced Decimal conversion and ordinary JSON quoting for the calculators’ flat records. Large-result subprocess tests passed. |
| `src/tower_radius.py` | 92 | Checked the finite-sum recurrence, geometric Taylor remainder, tail hypothesis and outward lattice rounding against direct rational sums. |
| `src/word_index.py` | 57 | Checked primitive rotations, packet-period gcd, exclusions and transition from longest supported length to word-power index. |
| `tests/test_affine_gram.py` | 53 | Inspected integer-cancellation determinants, decimal log reference and detection of a corrupted determinant under optimization. |
| `tests/test_audit_regressions.py` | 113 | Inspected signed cosine/sine aggregation, synchronized overlapping digit-limit test and redirected CP1252 subprocess. |
| `tests/test_campaign.py` | 85 | Covered duplicate paths, missing reports and wrong revisions with a mocked Git tree. The live three-column blank-disposition mutation escaped. |
| `tests/test_decimal_output.py` | 50 | Replayed exact JSON output beyond 4,300 decimal digits and unaffected interpreter guard. |
| `tests/test_dimer_window.py` | 85 | Inspected signed finite supports, endpoint contexts, multiple alphabet sizes and high-length trace identities. |
| `tests/test_generated_output.py` | 111 | Reviewed and ran Windows transient/persistent error cases, unrelated errors and fsync failure. POSIX mode and symlink case skipped on this host. |
| `tests/test_generator_changes.py` | 107 | Verified histogram multiplicities against combinations, commutation on every basis coordinate, and singular matrices. |
| `tests/test_lamplighter.py` | 49 | Checked wrapped products, census totals and six placement endpoints. Added domain regressions after the pin. |
| `tests/test_matrix_images.py` | 67 | Reviewed shift domains, dyadic affine fixed-point counts and conjugation in the two-vector Gram test. |
| `tests/test_projection_domains.py` | 30 | Verified exclusion of zero rows, negative degrees, words outside their degree and fractional indices. |
| `tests/test_second_stage.py` | 73 | Compared independent column actions with a cycle-parity sign convention and window-boundary enumeration at both sides of the cutoff. |
| `tests/test_tower_radius.py` | 123 | Compared committed/CLI certificates, negative rounding and a rational adaptive bound for intersecting local spaces. |
| `tests/test_word_index.py` | 107 | Inspected injective slot matching on small labeled packets, periodic edge words and large decimal outputs. |
| `tools/agent_context.py` | 34 | Regenerated expected bytes in check mode and verified both declared inputs. |
| `tools/check_affine_endpoint.py` | 347 | Ran exact phase, Haar, Gram, dependent-residue and Bernoulli controls. Negative degree incorrectly returned the empty tensor at the pin. |
| `tools/check_affine_gram.py` | 143 | Ran 4,046 character sums, 21 rational Gram determinants and 2,275 cyclic identities. Inspected logarithmic bounds at both sides of one. |
| `tools/check_campaign.py` | 122 | Replayed actual recorded Git trees and reproduced the three-column disposition issue above in a disposable copy. |
| `tools/check_five_dimensional.py` | 161 | Checked field reduction, sign, cyclic shift and all 480 window offsets. Corrected the out-of-certificate input normalization after the pin. |
| `tools/check_lamplighter.py` | 134 | Followed basis shift and sign through wraparound, Fourier rows and explicit window placements. Found the out-of-domain cycle and letter cases above. |
| `tools/check_marginals.py` | 110 | Recomputed disjoint signed supports and phase-weighted local marginals through degree five over 20,160 upper words. |
| `tools/check_matrix_pencil.py` | 95 | Ran the signed two-dimensional boundary check, extra whole-packet contractions and every one of the 1,820 complete basis wedges. |
| `tools/check_moonlab_singlet.py` | 119 | Checked state prefix, CPU buffer ownership, copy-before-free, gate statuses, normalization and SVD cutoff. The reflected-column experiment exposed an ordering ambiguity. |
| `tools/check_nanoda.py` | 94 | Ran the native kernel on both inputs. The pinned export passed all 54,927 declarations with exit 0. The changed proof value failed the definitional-equality check with exit 101. |
| `tools/check_principal_ideals.py` | 105 | Recomputed 597 quiver cases, 1,702 maximal left ideals, and 24 generators of each of the three matrix-block ideals. |
| `tools/check_release.py` | 141 | Compared the three published archives and standalone PDFs with Git objects. Verified the precise version, digest and revision used for each case. |
| `tools/check_second_stage.py` | 171 | Replayed integer contractions, rational joint-image ranks and all 84 six-unit subsets. The mutated collapsed basis failed. |
| `tools/fourier_packets.esk` | 49 | Inspected every cyclotomic sign pair and loop limit. A fresh independent gcd calculation yielded 136 first-pair cancellations among 1,016 cases. |
| `tools/generated_output.py` | 42 | Checked staging, fsync, replacement retry bounds, error propagation, cleanup and the direct device branch. |
| `tools/plot_singlet.py` | 104 | Rendered to a temporary PNG, checking all 256 exact formula coordinates and the two degree-eight maxima 25/144. |
| `tools/plot_tree_resolvent.py` | 55 | Rendered a temporary PNG and checked the built-in direct sums. Depth 1024 at radius 2 yielded 444.615719557894 on the base-ten log scale. |
| `tools/replay.sh` | 68 | Inspected pin/digest checks, scratch build, literal theorem guard, axiom output and optional checker path. Git Bash syntax check passed. |
| `tools/replay_companion_contracts.py` | 39 | Traced pinned compiler identity, isolated prefix and four checked compilations before the six-contract guard. Lean execution belongs to the separate proof review. |
| `tools/second_stage.rs` | 221 | Compiled with overflow checks and ran its last-factor recurrence, commutator orientation, 84 matrix-unit sets, 192 offsets and three boundary diagonals. |
| `tools/singlet_check.py` | 76 | All 8,190 rational projections and 12 maxima agreed with the independent sparse Gram basis and saved census. |
| `tools/tensor_check.py` | 65 | Recomputed 5,460 Gaussian-unit coefficient comparisons and six allowed-word ranks. |
| `tools/verify.py` | 226 | Ran the entire exterior, window and adaptive census with both Rust binaries. Byte-compared the temporary output with the release artifact. |
| `tools/window.rs` | 96 | Replayed fraction-free minors with pivot swaps and exact division checks for all 8,190 reported coordinates. |

The optional plots were rendered with the installed Matplotlib, without requiring a historical PNG byte match. The Eshkol arithmetic was rechecked independently in Python in this pass. The recorded Eshkol JIT run and full upstream Lean rebuild are separate from the executions reported here.
