# Hardening record for the public research draft

## Mathematical review

The [referee report](referee.md) tracks all eight pages of the input and the additional claims outside the final Lean declaration. We checked the ring, scalar field, side of multiplication, quantification over maximal ideals, notion of finite generation, conclusion, source hashes and axiom set. The page 2 surjectivity argument fails for the Hilbert completion. The repaired trace argument and the explicit radius formula both preserve positive joint spectral radius. The finite-generation reduction on finite-codimension ideals is credited to Dales and Żelazko, Lemmas 2.8–2.9. [2012 paper](https://arxiv.org/pdf/1209.3530#page=9)

For the new paper we tested whether a phase argument could silently assume orthogonality. In general the projection onto a span can exceed the projection onto each individual phase. The proof expands one tensor factor at a time and removes a term only after it is orthogonal to every phase. We checked the cases $p=1,2,\infty$, arbitrary changes of admissible degree weight, the order of the limits in block size and tower stage, and the survival of entire aligned blocks. The explicit $2^{-522}$ bound requires the numerical choice rule printed in the PDF. The [claim ledger](../CLAIMS.md) specifies one way to challenge each main claim.

## Executable review

| Test | Domain and observed outcome |
|---|---|
| Exterior contraction | 1,841 packet words across six spaces. A two-level expansion produced 630 basis vectors with 20,160 disjoint signed word coordinates. |
| Overlapping windows | All 8,190 binary words of lengths 1–12. Python rational orthogonalization and Rust fraction-free minors agreed. A separate all-degree formula reproduced each finite value. |
| Nonorthogonal phase bound | 3,066 word-and-phase cases. The inequality held in each case and was strict in 3,058. |
| Complex tensor coefficients | 5,460 exact Gaussian-integer coefficient pairs. Non-real entries test conjugation conventions. |
| Negative controls | Six deliberate changes to the algorithms produced six rejections, including an incorrect sign and a missing degree. [Details](standards.md) |
| Source-level Lean | The 8,185-line submitted proof and a literal guard compiled with pinned dependencies. The additional phase recurrence compiled with warnings treated as errors. The geometric argument, norm formula and growth results have written proofs. [Disproof](replay.md) · [Phase estimate](../lean/README.md) |

## December 8 follow-up checks

The submitted object was rebuilt, guarded against the literal conjecture, and accepted by the pinned Lean object checker. The separate principal-radical source compiled with warnings fatal and eight declarations audited for axioms. [Original object replay](replay.md) · [Positive classification](../lean/README.md)

Two concrete projection errors were corrected. A row containing only explicit zero coefficients could enter rational orthogonalization with zero norm, and the analytical projector accepted words wider than the supplied bit length. Tests now exercise both inputs. The three exact-arithmetic calculators print computed decimal integers without changing the interpreter's global conversion limit. The default radius CLI output is compared with the archived certificate byte for byte.

The lamplighter oracle checked 491 word products and 10,850 Fourier-character rows, including 372 products wrapping around a finite cycle. It found 248 zero products. Enumeration over packet permutations and offsets reproduced all six small-model nilpotence indices. Separate disposable changes to lamp signs, translation, character permutation, packet repetition and partial-block alignment failed the oracle. The signed marginal oracle expanded 20,160 upper words and matched all cylinder probabilities in its two-level model through degree five. [Lamplighter checks](../tools/check_lamplighter.py) · [Marginal checks](../tools/check_marginals.py)

The principal-ideal oracle directly enumerated candidate generators of 1,702 maximal left ideals in 597 finite path algebras with radical square zero over the two-element field. Exactly 14 of these algebras have all maximal left ideals principal. In the two-by-two matrix ring over the dual numbers over the same field, full multiplication identified all three maximal left ideals and 24 generators for each. These are finite checks of the module argument in the complex Banach classification. [Finite multiplication and rank verifier](../tools/check_principal_ideals.py)

Independent direct set multiplication reproduced all 204 principal-ideal decisions in the 81 small quivers of dimension at most five and all 65,536 ordered products in the matrix-ring calculation. Changing rank by one, swapping multiplication side, and swapping arrow orientation were each detected. The projection, lamp and arithmetic tests together with the previously integrated suites passed on Python 3.12; Python 3.9 passed its applicable cases. The positive Lean sources were elaborated on the hosted Linux runner with the committed Lake lockfile. [Hosted run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48179197130)

## Package and restore review

We cloned the public repository at commit `43b2699d4bb8b9d689151916c83edcd95e0a251b` into a fresh directory. The Rust-backed report, analytical singlet oracle, complex tensor check and generated agent context all reproduced. Rebuilding the six-page PDF with Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1796688000` reproduced its exact SHA-256, `e77f887f1735c2f5aad777101155f94f9a4a461de08d8db51bc9965f472bf156`. Git reported no change to the tracked artifacts after this restore. [Restored commit](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/43b2699d4bb8b9d689151916c83edcd95e0a251b)

The initial Ubuntu 26.04 hosted image lacked Python 3.12.10. Pinning Ubuntu 24.04 allowed the same explicit interpreter version to run on all three hosts. The Linux, macOS and Windows jobs then passed, including the Rust-backed comparison with the committed JSON. [Initial run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48170920816) · [Three successful jobs](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48171139796)

The degree-eight figure was regenerated from three exact projections. Its PNG hash is 488ad1628e3798ebeceb278f81349d8a408127415f62c94bb8a4a5588684ef20. A final local check resolved 102 authored Markdown file or section references. Python source passed Ruff with the supported Python 3.9 target, Rust compiled with warnings denied and checked overflow, and the replay shell script passed a Bash syntax check.

The source paper was rebuilt with embedded title metadata and active internal references. Every PDF page contains extractable text. Document links and the two mathematical bibliographies were checked against the source or publisher. The research and build checklists have 90 individually identified dispositions. [Checklists](standards.md)

The first two indexed reviews cover 70 paths at b1a2ed2. The third covers 91 at 3e13632. At the third checkpoint 2,997 comprehensive passes remained. The numerical checks are reported in their own units. External mathematical peer review and historical priority remain open. [Review 1](campaign/pass-0001.md) · [Review 2](campaign/pass-0002.md) · [Review 3](campaign/pass-0003-3e13632.md)

## Integration with concurrent research

Commit 199259a added a second paper on generator substitutions along with exact word-index, dimer and radius-certificate tests. Its authorship and claim scope are recorded in the [generator and operator ledger](../research/generator-index.md). We retained that work on main, ran all ten additional tests, and independently rebuilt the second PDF from the public checkout using its own source-date epoch 1796716800. The SHA-256 matched the committed PDF, 3d06c3399ab8e89ba0807a32f04a2b7bd0ba21ae9777340fdb5124001ac7d126. The combined finite suites passed on all three hosted operating systems. [Integrated CI run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48172297615)
### Product overlap and finite matrix images

The seven-page generator paper extends the earlier revision with Theorem 5 and Corollary 6. The exact disk radius is characterized by finite-stage maxima. The proof gives a strict upper bound and leaves the equality $R=1$ undecided in that revision. The subsequent [endpoint proof](../research/affine-endpoint.md) rules out equality. We checked the nonorthogonal phase argument on arbitrary product vectors, the rank-one generator substitution, the determinant-one shear, the finite-matrix quantifiers and the complex bilinear pairing. See the [updated claim index](../research/generator-index.md).

The generator PDF at commit 315f224 reproduced byte for byte from two local checkouts with Tectonic 0.17.0 and source-date epoch 1796716800. Its SHA-256 is a382150fb1d31b223a8c6227b58e539e60cecd6c9df0ae8d121c796d78d5daba. Python 3.9 passed all 13 test methods. Ruff passed over src, tests and tools with Python 3.9 as target. The two scalar Lean lemmas also compiled with warnings treated as errors under Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.

The following seven isolated mutations each caused the stated test to fail. Each mutation ran in a fresh temporary copy using Python's standard unittest discovery.

| Mutation | Detecting test |
|---|---|
| Omit the greatest-common-divisor correction to the packet period | test_bounded_label_matcher |
| Return the highest surviving power as the index | test_tower_indices |
| Drop the upper Taylor remainder | test_collision_series_against_direct_sums |
| Round the upper interval endpoint down | test_actual_parameter_enclosure |
| Change the dimer denominator from $x+1$ to $x+2$ | test_direct_contractions |
| Reverse the affine composition convention | test_affine_words_and_fixed_points |
| Change the archived first multiplier from 128 to 129 | test_committed_certificate |

A CLI boundary review subsequently found that Python 3.12's default 4,300-digit decimal conversion guard stopped two valid calculations during output. The arithmetic produced the required integers. In that revision both calculators sized the temporary output limit from the computed result and restored the interpreter setting, including on an exception. The 15-test Python 3.12 suite passed, including the 15,000-bit radius certificate and the length-10,000 ternary dimer distribution. Python 3.9 passed 14 tests and skipped the restoration test on the installed version, which has no conversion guard.

The archived JSON uses the historical key `distinct_packet_words` for 1,841 alphabet/degree/word cases. Some letter tuples occur in multiple configurations, and tuples with repeated letters are included. The value counts cases across configurations.

The merged calculator implementation renders exact integers through Decimal and preserves the caller's integer-string limit throughout. The word-index test exercises a valid 4,300-digit input whose output is larger. The formatter test covers a successful large value and a rejected non-serializable value under the minimum supported guard.

## Affine endpoint working paper

Two isolated Tectonic 0.17.0 builds at SOURCE_DATE_EPOCH=1796716800 produced identical seven-page PDFs (SHA-256 `b80274c29f62aa3cce6f2ae546157e6247beb93079d2b0f719a847e75cf23a48`). Each of the seven pages was rendered and inspected. Adding the title, author, subject and keyword metadata preserved the rendered image of every page. The PDF contains 13 link annotations. On Windows the TeX engine emitted a fontconfig configuration diagnostic during both successful builds. [Released seven-page PDF](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/download/v0.2.0/affine-endpoint.pdf) · [Proof assumptions and checks](../research/affine-endpoint.md)

The exact finite controls check Parseval rank six and mean normalized Gram determinant $3/4$ in a tractable exterior space, all six nonorthogonal projection models and 43,688 binary strings for the deviation step. Omitting conjugation, freezing the phase and aliasing frequencies change the indicated results. The proof of the infinite-stage theorem uses the analytic arguments in the paper. [Finite verifier](../tools/check_affine_endpoint.py)

## Revised affine endpoint paper

The nine-page revised edition adds the entropy and Hausdorff dimension arguments. Its PDF SHA-256 is `4c91bfed3940e2532a72f361291f82d7e8992bad55ca0aca9792460bd1dbd9f8`. Two builds using the recorded epoch produced identical bytes. All nine pages were rendered for inspection and yielded extractable text. The PDF contains 23 link annotations. The seven-page edition remains in the immutable v0.2.0 release. [Nine-page edition at its reviewed commit](https://github.com/0thernes/dales-zelazko-exterior-tower/blob/b8b639f11733c69652b8f3dddfa9c1461bfdd1bb/papers/affine-endpoint/affine-endpoint.pdf) · [Released edition](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/download/v0.2.0/affine-endpoint.pdf)

Separate mathematical reviews checked the entropy inequalities on clopen binary cylinders, the passage through ergodic decomposition, the correspondence at dyadic endpoints and the covering depth in the strict dimension bound. The result identifies at least one positive exponent with an exact level-set dimension. Its value and its relationship to the maximizing exponent remain undetermined. [Detailed argument](../research/affine-endpoint.md#7-entropy-and-the-dimension-of-positive-fourier-growth)

## Spectral and determinant papers

The Windows checkout based on commit 62ced38 reproduced the four pre-existing paper PDFs and built the three additional papers twice at epoch 1796716800 with Tectonic 0.17.0. The complete set comprises 53 pages, with extractable text and a nonempty raster on each page. The source and compiled PDF of each addition are in the same directory. The published v0.3.0 release describes an earlier revision.

| Manuscript | Pages | PDF bytes | SHA-256 |
|---|---:|---:|---|
| [Measurable spectrum of the support shift](https://github.com/0thernes/dales-zelazko-exterior-tower/blob/4d0588fefe3c45892a2bf93f752475b23e31bcf4/paper/spin-spectrum.pdf) | 6 | 89,453 | 90efeffddde129da6cbfb40164904c14b4036f82498c126bd6fd810fa08ea31e |
| [Affine collision law](../paper/affine-collisions.pdf) | 7 | 104,587 | bd66a9e5caf226b2c4c939e3d65e7688ea39ef993512ec7d373f894f4fafc16b |
| [Logarithmic and inverse moments](https://github.com/0thernes/dales-zelazko-exterior-tower/blob/4d0588fefe3c45892a2bf93f752475b23e31bcf4/paper/affine-log-moments.pdf) | 6 | 99,073 | d20bf2b5d28ff14978f602341330db77f6b2837138471900338cdbd72b809604 |

Python 3.12.10 ran 56 unit tests with one POSIX-only skip. The pinned Rust calculation agreed on 8,190 window coordinates. A nonlinear complex observable on 311,040 finite words verified all 47 signed lags, including a nonreal coefficient. Two exact methods gave the first-stage second determinant moment at wedge order four of 77144795/134217728. The Jensen checker summed 512 rational terms and enclosed the infinite remainder analytically. The convergence theorems and full measurable spectrum are paper proofs. The finite calculations, compiler receipts and article builds establish different claims. [Claim ledger](../CLAIMS.md) · [Whole-tree review](campaign/pass-0007-b8b639f.md)

## Bernoulli decomposition and Poisson determinant tail

Two isolated cached Tectonic builds of each updated source at epoch 1796716800 produced identical PDF bytes. Each of the 17 pages rendered and yielded text. The eight-page [spectrum and classification paper](../paper/spin-spectrum.pdf) has 40 link annotations and SHA-256 `dc49ba5a0722a74f85b939c665e21b7a14a0d63ff9f1bc8f113ac9c0b8d8a536`. The nine-page [determinant and tail paper](../paper/affine-log-moments.pdf) has 20 link annotations and SHA-256 `ce999e31310ac6dee893ae16acf42b348c0ec44339bc0706df5450ab3b10106d`.

The local Python 3.12 suite ran 65 tests with one POSIX-specific skip on Windows. The full Make verification command list, including the Rust comparison, passed. The [coupling checker](../tools/check_block_repair.py) enumerated both scaled stages, including every retained and resampled word. The observed word laws were uniform on 12 and 20,160 words. Exact mean bit differences were 1/12 and 53/7560. The [tail checker](../tools/check_poisson_tail.py) used 512 exact Eulerian terms and analytic remainder bounds to enclose the multiplicative constant between 0.26269889 and 0.26276963. The existence of the Bernoulli complement and the probability equivalent are analytic results. [Inputs and frozen review](campaign/pass-0008-4d0588f.md)

## Positive theorem for polynomial-identity Banach algebras

At the [first PI revision](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/7bfb0e4), the six-page [PI paper](https://github.com/0thernes/dales-zelazko-exterior-tower/blob/7bfb0e4/paper/pi-maximal-ideals.pdf) and nine-page [tower paper](../paper/tower.pdf) reproduced byte for byte in two isolated builds. All 15 pages rendered, with 49 and 48 link annotations respectively. PDF SHA-256 values were `8e1b5e4c821a6c94857361ef61f0e1a93702a350326c6f56d75cb7d3b03a56b4` and `cafbbf67d1697878b4eaf759105198c60cbdacebc04446b7bc921815ec181fdc`. The finite packet program explicitly recovered 1,554 orthogonal monomials through degree four in its scaled model. The commutator-square example and its complex perturbation gave normalized squared norms four and five.

Under the published finite-generation premise, the algebraic selection of a maximal infinite-codimension two-sided ideal passed Lean on the locked compiler and Mathlib revisions. The native replay verified five source modules and seven literal theorem contracts. The topological and PI-theoretic implications and the primeness of the original completion have written proofs. [Compiler receipt](../evidence/just-infinite-lean.txt) · [Constructive packet checks](../tools/check_free_packets.py)

## Eleventh review and arbitrary polynomial evaluations

The [eleventh review](campaign/pass-0011-3fd4434.md) covers 183 frozen paths. All eleven PDFs in that revision reproduced exactly. Their 77 pages include a six-page PI proof added after v0.4.0. The review corrected the PI abstract by restoring its finite-generation hypothesis, and clarified exactly which ideal is maximal in the Lean statement. The revised six-page PDF has 50 links and SHA-256 `df706d24712a58b1c49b1d2c39cafbf0e82762300c65da5cd15612837eb17b82`. Two builds from its source gave identical bytes.

The [polynomial evaluator](../examples/evaluate_polynomial.py) accepts rational complex coefficients and returns a compressed substitution into the tower with exact homogeneous squared norms. Controls include cancellation, the stage change at degree 1,025, a three-variable substitution and a 10,001-digit output. The Windows suite ran 76 tests under both Python 3.12.10 and 3.9.13, with one and four platform or version skips respectively. [Software findings and repairs](campaign/0011-software.md) · [Mathematical counterchecks](campaign/0011-mathematics.md)
