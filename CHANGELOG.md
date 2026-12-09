# Change history

## 0.5.0 - December 9, 2026 (UTC)

Determined the minimum polynomial coefficient-variable count and minimum coefficient-field transcendence degree for regular monomial algebras of polynomial growth. An ordered-alphabet family attains the sharp row and variable bounds simultaneously. [Manuscript](paper/regular-monomial-embeddings.pdf) · [Finite controls](tools/check_regular_monomials.py)

Added an evaluator for rational complex polynomials, corrected the PI abstract, and recorded the eleventh whole-tree review. Graph certificates now reject negative vertex indices and invalid positive-weight witnesses. The graph CLI writes large computed integer counts exactly. [Evaluator](examples/evaluate_polynomial.py) · [Review](audit/campaign/pass-0011-3fd4434.md)

Proved the affirmative Dales–Żelazko implication for polynomial-identity Banach algebras and constructed finite-degree free polynomial evaluations on the exterior tower. Extended the principal classification to quotients recognized through right approximate identities or C*-algebra structure. [PI paper](paper/pi-maximal-ideals.pdf) · [Quotient criterion](paper/tower.pdf)

Determined the algebraic generator cardinal of a closed left ideal in a C*-algebra, the Tukey type of its principal left ideals and sharp codimension bounds for polynomial-identity Banach algebras. The paper joins the `paper` target. [Generator cardinals](paper/ideal-generator-cardinals.pdf) · [Claims](CLAIMS.md)

Recorded the Software Heritage visit of revision 1f84e56, content identifiers for ten paper files and two pending OpenTimestamps receipts. A checker recomputes the identifiers from the Git objects. [Citation, archive and timestamp evidence](audit/provenance.md) · [Paper identifiers](evidence/paper-identifiers.json) · [Checker](tools/check_paper_ids.py)

Moved the five Lean modules, their literal contracts and the statement-review witness to Lean and Mathlib 4.36.0. All five modules and the witness compile with warnings treated as errors and pass the kernel checker. [Lean replay](lean/README.md)

## 0.4.0 - December 9, 2026 (UTC)

Added a classification of radical quivers that force finite dimension and a sharp identity-degree theorem for ordinary path algebras. The directed ray answers Question 6.9. A separate paper answers Question 5.9 for both grading conventions. [Local gradings](paper/locally-graded-quivers.pdf). [Banach algebra paper](paper/quiver-dichotomy.pdf) · [Path algebra paper](paper/infinite-quiver-identities.pdf)

Proved the Bernoulli decomposition over the recovered odometer and classified the measured support shifts within the tower family. Corrected the spectral-density orientation for complex marks. Evaluated the fixed-dimension small-determinant prefactor as a closed product and derived its large-dimension equivalent. Identified a positive exponential-jump component of the limiting determinant law and obtained its full tail equivalent. [Product theorem](paper/spin-spectrum.pdf) · [Collision coefficient](paper/affine-log-moments.pdf)

Computed the complete measurable spectrum of the support shift. The signed letter has a continuous density, and two-letter averages recover the periodic phases. On the affine Fourier orbit the first-stage Gram determinant has a Poisson product limit. All positive logarithmic moments converge, although the finite and limiting thresholds for inverse moments differ. [Spin-spectrum paper](paper/spin-spectrum.pdf) · [Collision law](paper/affine-collisions.pdf) · [Logarithmic moments](paper/affine-log-moments.pdf)

Two independent reviews examined the 155-file tree. The campaign reader now checks every revision declaration in its introduction. [Ninth indexed review](audit/campaign/pass-0009-4d0588f.md)

Corrected signed rounding in the Jensen checker and rejected contradictory revision declarations in review reports. [Eighth frozen review](audit/campaign/pass-0008-4d0588f.md)

## 0.3.0 — December 8, 2026

Five indexed whole-tree reviews are recorded. The fifth repaired redirected theorem logs, signed Fourier bins, the default Make goal and concurrent output state. Rust independently checked the scaled two-block boundary by subset recurrence. A Moonlab native state-vector calculation checked the finite singlet projections. [Review 5](audit/campaign/pass-0005-f770065.md) · [Moonlab evidence](evidence/moonlab-singlet.txt)

A one-dimensional increase in the matrix size at the first exterior threshold raises the maximum nilpotence index by a factor exceeding $2^{2^{524}}$ for the minimal first multiplier. Two proofs cover the first transition. A generic division algebra argument extends the exact second-stage index through $d^2\le r_2$ and gives fixed-length block generation for every $d>2^{511}$ in this example. The same proof gives an upward propagation theorem for arbitrary rational polynomial families starting at size two or above. Scaled integer witnesses reach degrees 382 and 958, with the latter using five-dimensional coefficients beyond the raw four-letter-word spanning range. [Transition theorem](research/second-stage-transition.md) · [Cropped alternator proof](research/cropped-alternator.md) · [Finite witness](tools/check_second_stage.py)

The expanded affine paper bounds the Hausdorff dimension of phases with a positive growth limit strictly between $1-2^{-521}$ and one. It gives an exact dimension formula at an existential positive growth rate. [Revised paper](papers/affine-endpoint/affine-endpoint.pdf) · [Proof and definitions](research/affine-endpoint.md#7-entropy-and-the-dimension-of-positive-fourier-growth)

The completed lamplighter tensor has a nilpotent image under every finite-dimensional unital complex algebra representation. The formal verification now checks the literal statements and axiom sets of five companion theorems. [Representation proof](research/lamplighter-representations.md) · [Formal contracts](lean/CompanionContracts.lean)

Added command-line regression cases for the documented word examples and stricter checks for rational Fourier Gram expressions. The verification receipt records a fresh download and byte comparison of all six v0.2.0 assets. [Release receipt](audit/release-0.2.0.md)

## 0.2.0 — December 8, 2026

An independent Rust kernel checked the original disproof and rejected a corrupted proof reference. Three indexed repository reviews are available. The third found and corrected determinant arithmetic, a Fourier character validation error, and hosted failure reporting. [Independent kernel record](audit/nanoda.md) · [Third indexed review](audit/campaign/pass-0003-3e13632.md)

The positive classification now covers every finite-dimensional semisimple quotient. A cardinality corollary treats algebras with fewer than continuum many principal maximal left ideals. The matrix-pencil theorem gives sharp nilpotence indices through half the first wedge order.

Bounded the loss in the first-stage affine Gram determinant, repaired the depth-zero tree coordinate, clarified the range of compact substitutions and tested a 4,300-digit word-index input. [Matrix-pencil proof](research/matrix-pencil-indices.md) · [Gram bound](research/affine-gram.md) · [Indexed review](audit/campaign/pass-0001.md)

Added a kernel-checked classification of the principal-radical case, a second replay of the submitted proof at the object-file level, and a paper on a lamplighter tensor whose finite matrix models recover initial power norms exactly. The symbolic-dynamics note identifies the first nonuniform cylinder probability. The generator-change paper now treats affine matrix images, and the tree model gives exact resolvent norms. The numerical tools cover large exact outputs, finite group-ring cross-checks and malformed projection input. The Eshkol verifier checks a finite Fourier packet inequality. See the [claim ledger](CLAIMS.md).

## 0.1.0 — December 8, 2026

Initial public research draft. Added the referee review, joint-radius formula, word counts and norm moments, positive finite-dimensionality criterion, operator-valued spectra, reproducible finite witnesses and two Lean replay records. Research status and assumptions are recorded per claim in [CLAIMS.md](CLAIMS.md).
