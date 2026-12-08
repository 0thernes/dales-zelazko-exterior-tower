# Pass 0003 software and configuration review

The baseline is commit `3e13632d749e2851fa21f90a66f05d0e245e2037`. A detached local clone supplied the original 34 files below. The baseline tests and paper recipes ran there. Candidate fixes ran separately in the main working checkout. These are the software and configuration portions of one review. The case counts measure finite inputs inspected by particular tools.

## Findings and dispositions

| Class | Finding at the pinned commit | Candidate repair and evidence |
|---|---|---|
| Bug | `determinant([[n,n-1],[n+1,n]])` returned zero for integer `n=10**35`, although the determinant is one. Python integer division introduced a floating-point intermediate. | Convert input entries to exact fractions, check squareness, and test this matrix and its row reversal. Existing trial matrices already used fractions. |
| Bug | `log_bounds(2)` returned floats, and zero or negative input followed the reciprocal branch without a valid domain. | Convert the argument to an exact fraction before division and require a positive value and a positive integral term count. The new test checks rational types, reciprocal bounds and invalid arguments. |
| Blindspot | Changing every off-diagonal phase step to zero still passed the complete affine verifier. The zero character has Gram entry one. Its single residue class passed the frequency test. | Check the calculated step against the independently derived difference of its indices and require a nontrivial character. The same isolated fault now raises an assertion. A separate finite-field calculation evaluated all 4,046 off-diagonal raw geometric sums over 21 prime fields and obtained residue one before normalization. |
| Issue | The historical large-word regression hard-coded a 4,300-digit input but inherited the user's input limit. With `PYTHONINTMAXSTRDIGITS=640`, the test failed before its output assertion. | Set the intended input guard in that subprocess. All 29 revised tests passed with the external guard set to 640. |
| Bug | On the Windows workflow shell a successful native process can mask the previous failing process in a multi-line step. A local PowerShell replay using exit 7 followed by exit 0 returned 0 even with `ErrorActionPreference=Stop`. | The lamplighter and marginal commands now have individual CI steps. Parsed workflow has 12 individual execution commands in the three-platform finite job. |
| Gap | Git ignored the generator-paper build intermediates and left the same four lamplighter output types visible. | Applied existing auxiliary-file patterns under both companion-paper directories. Checked all four new matches and that the delivered PDF stays outside the patterns. |

Fixed existing files are `tools/check_affine_gram.py`, `tests/test_decimal_output.py`, `.github/workflows/ci.yml` and `.gitignore`. New regression file `tests/test_affine_gram.py` covers integer determinants and rational log enclosures. Historical finite witness totals were unchanged.

## Path-level checks

| Pinned path | Inspection or execution |
|---|---|
| `.editorconfig` | Checked LF, UTF-8, four-space code, YAML two-space indentation and the tab override for make recipes. Both make targets executed. |
| `.gitattributes` | Git reported binary PDF and PNG attributes, LF text handling for Python and binary treatment of the archived CRLF Lean receipt. |
| `.github/ISSUE_TEMPLATE/research-correction.yml` | Parsed YAML, verified ten distinct classifications and reviewed the location, evidence and impact fields. |
| `.github/workflows/ci.yml` | Inspected read-only permissions, pinned actions, three finite hosts, Rust setup, report comparison, Lean imports and commands. The command-masking defect and local fix are recorded above. |
| `.gitignore` | Tested Python cache, Lake, and paper build matches with Git. Fixed the uncovered companion-paper intermediates. |
| `Makefile` | GNU Make on Windows ran `verify` and all three Tectonic paper recipes successfully. All three rebuilt PDFs matched the pinned Git blobs. Tectonic printed a fontconfig warning during each build. |
| `src/decimal_output.py` | Reviewed the former process-wide conversion-limit context manager, including its restoration on exceptions. Current calculator entry points have no reference to this helper. |
| `src/dimer_window.py` | Checked domain validation, both parities and rational-label serialization. The documented binary degree-12 census summed to 4096. Direct finite contractions passed. |
| `src/exact_json.py` | Reviewed integer and list paths, JSON quoting and Decimal conversion. Large-output and exception tests preserved the existing interpreter setting. |
| `src/tower_radius.py` | Reviewed exact power sums, remainder bounds, scale and dyadic outward rounding. The documented default invocation reproduced its archived certificate byte-for-byte. |
| `src/word_index.py` | Reviewed the primitive period and divisor formula. Examples for 0, 01 and 001 yielded indices 4095, 2048 and 2731. |
| `tests/test_decimal_output.py` | Executed the three wide-output regressions. Their scope includes JSON, guard restoration and CLI output wider than input. Corrected the input-guard dependency. |
| `tests/test_dimer_window.py` | Executed all four methods, including independent signed contractions, rank, invalid dimensions and large exact output. |
| `tests/test_generator_changes.py` | Reviewed and executed subset-population histograms, sector extrema and exact commutation of projection and basis substitution. |
| `tests/test_lamplighter.py` | Executed wrapped collision, orientation, exhaustive character count and six periodic cutoff tests. |
| `tests/test_matrix_images.py` | Executed the truncated shifts, affine fixed-point congruences, and complex conjugation and equality controls. |
| `tests/test_projection_domains.py` | Executed rejection of oversized and negative word indices and checked the rank of rows with explicit sparse zeros. |
| `tests/test_tower_radius.py` | Executed exact sums, dyadic rounding, the numerical radius enclosure, committed certificate and nonorthogonal phase tests. |
| `tests/test_word_index.py` | Executed the injective-packet matching oracle, end-to-end large index and the advertised examples. |
| `tools/agent_context.py` | Checked both source paths and generated bytes with the normal check command. |
| `tools/check_affine_gram.py` | Ran 4,046 off-diagonal trials, 21 Gram determinants, 2,275 telescoping identities and 13 rational controls. Probed zero characters, integer cancellation, reciprocal bounds and the optimized-Python guard. |
| `tools/check_lamplighter.py` | Enumerated 491 finite lamp products, 10,850 Fourier rows and six independent placement thresholds. Reviewed shift orientation and wrapped phases. |
| `tools/check_marginals.py` | Checked signed expansions, disjoint support and counts across two-block boundaries. Scaled first deviations appeared in degrees 3 and 5. |
| `tools/check_matrix_pencil.py` | Evaluated both signed partial wedges, 36 boundary terms and all 1,820 complete basis wedges. Examined the separate whole-packet contractions and all 16 degree-31 alignments. |
| `tools/check_principal_ideals.py` | Reproduced 597 quiver algebras and 1,702 maximal-left-ideal checks; examined arrow orientation and dual-number matrix multiplication. The three matrix ideals each had 24 generators. |
| `tools/check_release.py` | Checked all 62 historic v0.1.0 Git blobs, both separate PDFs, archive metadata and attached manifest against the received package. Its target is deliberately frozen to that release. |
| `tools/fourier_packets.esk` | Reviewed cyclotomic pairing and ranges. Eshkol's run mode and separately compiled Windows executable each printed 136 with LLVM 21, MSVC, Windows SDK and CUDA libraries configured. |
| `tools/plot_singlet.py` | Reviewed exact projector ranks and peak before rendering. With matplotlib 3.9.4 and NumPy 2.0.2 the regenerated PNG matched Git, SHA-256 `488ad1628e3798ebeceb278f81349d8a408127415f62c94bb8a4a5588684ef20`. |
| `tools/plot_tree_resolvent.py` | Checked scaled logarithmic evaluation and its finite direct-sum controls. Depth 1024, radius 2 gave 444.615719557894. PNG matched Git, SHA-256 `cd53e22d809078f9577f291e90caf7059c1dd86239a94ecbf728d0243b465f6a`. |
| `tools/replay.sh` | Bash syntax passed. Inspected input SHA-256 checks, dependency revisions, scratch isolation, two literal type guards, axiom check and optional object recheck. Lean kernel execution is outside this software replay. |
| `tools/singlet_check.py` | Compared formulas and finite Gram diagonal on all 8,190 words and 12 archived maxima. Boundary validation is covered by the projection-domain tests. |
| `tools/tensor_check.py` | Executed 5,460 complex coefficient comparisons using integer phase pairs; ranks 2, 3, 5, 8, 13, 21. |
| `tools/verify.py` | Reviewed support enumeration, rational orthogonalization, phase recurrence, Rust result parsing and missing/duplicate detection. Its Rust-backed report matched the archived SHA-256 `39bf08cc548fede759c0163607b06411980177e7654f754cf8bcade8a3497d62`. |
| `tools/window.rs` | Inspected Bareiss exact divisibility, pivoting and bordered minors. Compiled rustc 1.94.1 with denied warnings, optimization and overflow checks. All 8,190 rows matched the Python oracle in the normal verification path. |

## Verification scope

The pinned suite ran 27 tests on CPython 3.12, with all passing. On CPython 3.9.13 one unavailable interpreter-guard test skipped. The revised suite ran 29 tests on both interpreters, with that same compatibility skip on 3.9.13. Ruff with target Python 3.9 and Git whitespace checks passed in the edited working tree. The three-platform workflow was parsed locally; the remote jobs for these changes require separate hosted evidence. These checks establish finite arithmetic, packaging and executable behavior in the domains identified above.
