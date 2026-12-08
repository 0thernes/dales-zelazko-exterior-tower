# Generator substitutions, word statistics and essential norms

These notes study the graded algebra constructed by faddat (Jacob Anthony Gadikian), OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. The supplied manuscript and upstream Lean declaration concern the unrestricted Dales–Żelazko conjecture. The claims below are deductions about generators, words, and operators. The repository credits the original disproof to the submitting team. [Upstream submission](https://github.com/lefttosolve2/open-math-agents/pull/227766) · [Referee report](../audit/referee.md) · [Upstream replay](../audit/replay.md)

## Contents and claim ledger

| ID | Result and scope | Proof or falsification check |
|---|---|---|
| G1 | A complex linear change of the distinguished pair by a matrix $T$ multiplies its Hilbert joint spectral radius by $\sqrt{\lvert\det T\rvert}$. | Theorem 3, especially the two extreme singular values on each supported degree. Omitting the upper and lower Hamming weight estimates would leave determinant-one shears unsettled. [Paper](../papers/generator-changes/generator-changes.pdf) · [Source](../papers/generator-changes/generator-changes.tex) |
| G2 | The bounded homogeneous linear substitutions are precisely the unitary substitutions and those with $\lvert\det T\rvert<1$. Singular substitutions have finite rank. For invertible coefficient matrices of determinant modulus below one, the induced bounded maps are compact of infinite rank with dense proper range. | Test a rank-one coefficient matrix, a shear, and an unequal diagonal pair. The variance lower bound is needed to prove unboundedness at the determinant-one boundary. [Exact finite controls](../tests/test_generator_changes.py) |
| G3 | For the Hilbert quotient, the pair's radius satisfies $0<\log(\sqrt2\,\rho)<2^{-523}$ for the printed stage rule. The two equivalent convergent expressions are given in the calculation. | Compare rational Taylor enclosures against direct finite sums and exhaust nonorthogonal finite phase examples. [Derivation](computation.md) · [Rational certificate](../data/tower-radius-certificate.json) |
| G4 | In the example with smallest admissible first multiplier, every nonzero linear combination of the two letters has nilpotence index 4,095. The indexed formula also covers words whose primitive period fits in the first packet. | Show the power just below the index survives and that the next one vanishes for every alignment. The matching oracle tests both sides on tractable instances. [Proof](computation.md) · [Matching tests](../tests/test_word_index.py) |
| G5 | The support shift has positive entropy, no periodic trajectory, and a unique invariant measure of maximal entropy. The Rényi entropy rates of its normalized word weights agree. Parameter choices give a Cantor family of mutually nonconjugate support shifts. | Check survival inside all later stages, the entropy deficit and the conditional phase law. The weighted-word statement also uses the phase upper bound. [Symbolic dynamics proof](pdf-audit.md) |
| G6 | The positive finite-dimensionality theorem assumes a finite-dimensional semisimple quotient and scalar commutation modulo compact operators for a finite radical generating family. In the tower the left and right essential norms of the quadratic commutator are both $\sqrt2$. | Verify the essential division bound and the fixed-suffix witness for the tower. Every nonzero multiplier remains noncompact. [Calkin proofs](proof-route.md) |

For example, $T=I/2$ acts in degree $n$ by $2^{-n}$. If $h_n$ is a unit vector in each nonzero fiber, the element with components $2^{-n}h_n/[n\omega(n)]$ for $n\ge1$ belongs to the completion. Its only possible preimage has norm $\sum_{n\ge1}1/n=\infty$. For every invertible coefficient matrix covered by G2, the degree maps are bijections and the finite-degree elements give dense range. Compactness rules out surjectivity on this infinite-dimensional Banach space.

The following deductions concern product vectors, finite matrix representations and Fourier growth.

| ID | Result and scope | Proof or falsification check |
|---|---|---|
| G7 | The maximal fully separable overlap with the stabilized fiber has exponential rate $\rho$. Its least logarithmic geometric entanglement per qubit tends to $-2\log_2\rho$. | Check the Gram determinant for exterior projection and the uniform bound on arbitrary unit product inputs. [Paper, Theorem 5](../papers/generator-changes/generator-changes.pdf) |
| G8 | Over the nuclear, stably finite coefficient algebra $C^*(BS(1,2))$, a two-term tensor has disk spectrum of radius $1<R<\sqrt2\,\rho$ for the printed parameters, although every finite-dimensional coefficient representation sends it to a nilpotent element. | Encode words by affine permutations, check the degree-recursion obstruction and the failure of equality in the first-stage determinant bound. [Strict lower bound](affine-endpoint.md) · [Matrix images](matrix-images.md) · [First-stage Gram loss](affine-gram.md) · [Sharp upper estimate, Corollary 6](../papers/generator-changes/generator-changes.pdf) · [Finite controls](../tests/test_matrix_images.py) |
| G9 | With truncated Fock shifts as coefficients, the tensor spectrum is exactly the closed unit disk. Its depth-$m$ coordinate has nilpotence index exactly $m+1$. The matrix evaluations separate the whole tensor algebra. | Check common initial projections, recover the word coefficients at the vacuum and sum the homogeneous projective norms to obtain the exact resolvents. [Tree proof](tree-images.md) |
| G10 | In the printed affine model the set $G$ of phases with a positive limiting exponent has Haar measure zero and $1-2^{-521}<\dim_{\mathrm H}G<1$. Some positive level $\beta$ has exact dimension $1-2\beta/\log2$. | Check both inequalities for entropy plus twice the growth rate, the binary coding at dyadic endpoints and the length of the cylinders in the large-deviation cover. The proof does not identify $\beta$ with $\log R$. [Revised affine paper](../papers/affine-endpoint/affine-endpoint.pdf) · [Level-set proof](affine-endpoint.md#7-entropy-and-the-dimension-of-positive-fourier-growth) |

The numerical radius and short-period index also arose in parallel 0thernes investigations. Their agreement supports the derivations. It supplies no separate historical priority, independent human replication or additional solved-conjecture count. The determinant formula, boundedness classification, symbolic dynamics and Calkin statements above have paper proofs. No claim of publication priority or peer review has been established.

## Reproduction

Run from the repository root with Python 3.9 or later.

~~~sh
python -B -m unittest discover -s tests -v
python src/word_index.py 0 --multiplier 128
python src/word_index.py 001 --multiplier 128
python src/tower_radius.py --multiplier 128 --order 3 --bits 64
python src/dimer_window.py --alphabet 2 --length 12
~~~

The index calculator applies the proved range condition and reports an error for inputs outside that range. The certificate encodes a rigorously rounded residual. This preserves information that ordinary floating point loses near $1/\sqrt2$. The last command computes the full diagonal multiplicity distribution for the finite dimer model. Tests use direct tensor contraction as a second calculation. None of these commands expands the actual first exterior space.

### Eshkol Fourier check

The optional [Eshkol control](../tools/fourier_packets.esk) checks the strict first-stage determinant argument in Corollary 6 by exact arithmetic in cyclotomic rings. It tests all 1,016 choices of angle and packet size obtained from the dyadic orders 2 through 128 and the four packet sizes 2, 4, 8 and 16. Of these, 136 choices give orthogonal first and second Fourier packets. In all 136 the second and third parameters coincide, so the third packet prevents equality in Hadamard’s bound. An independent Python count using multiplicative orders of roots of unity returned 136.

Run the source in a configured Eshkol environment with the command below. The expected output is 136. Both the JIT and a native x64 executable produced that output on Windows with Eshkol 1.3.6-evolve, LLVM 21.1.8, MSVC and Windows SDK libraries. The installed CUDA-flavor compiler also linked its CUDA runtime. The executed calculation uses integer arithmetic on the CPU.

~~~sh
eshkol-run -r tools/fourier_packets.esk
~~~

For native Windows builds, use the matching LLVM 21 clang++ driver and compiler-rt builtins. Point LLVM_HOME at the LLVM distribution and ESHKOL_CXX_COMPILER at that driver. Run with the MSVC x64 and Windows SDK libraries on the library search path, plus the CUDA SDK libraries when using the CUDA-flavor compiler. Build with the command below and run the resulting executable. Its single output line is 136.

~~~sh
eshkol-run tools/fourier_packets.esk -o fourier-packets.exe
~~~

Build the generator paper with Tectonic 0.17.0 using the command below. The recorded PDF used the source-date epoch 1796716800.

~~~sh
tectonic -X compile papers/generator-changes/generator-changes.tex
~~~

## Lean scope

The supplemental Lean file proves the scalar concentration optimization and the two-sided limit argument for log norms. Its hypotheses are explicit. Reproduce with Lean 4.33.1 in a Mathlib checkout at commit 0df444a360eaa60ab8c11dca51a86af692955474, using the compiled dependencies described in the upstream replay document. From that checkout run the following command, substituting the path of this repository.

~~~sh
lake env lean -j1 -DwarningAsError=true /path/to/repo/papers/generator-changes/Balance.lean
~~~

Both declarations reported only propext, Classical.choice and Quot.sound in the local Linux replay. Their source SHA-256 is dfe74b8651832db6e99685a64bcd92ee5f3994b026e798dd4f09f9a36d4741d9. The exterior-basis construction, the singular values on its supported weights and the identification with joint spectral radius are mathematical steps in the paper. [Lean statements](../papers/generator-changes/Balance.lean)
