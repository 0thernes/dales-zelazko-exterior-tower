# The affine disk radius is strictly larger than one

This note concerns the two affine unitaries in $C^*(BS(1,2))$ paired with the submitted exterior tower in the Banach projective tensor product. The preceding generator-change paper proves that their tensor has disk spectrum and that its radius is $R=\lim_n(\max_t F_n(t))^{1/n}$, with $F_n$ defined below. For the printed tower parameters we prove **$R>1$**. Together with the earlier bound this gives $1<R<\sqrt2\,\rho<\exp(2^{-523})$. The argument gives a strict inequality without a practically evaluated lower numerical excess.

[Typeset paper](../papers/affine-endpoint/affine-endpoint.pdf) · [TeX source](../papers/affine-endpoint/affine-endpoint.tex) · [Affine coefficient algebra](matrix-images.md) · [Generator-change paper](../papers/generator-changes/generator-changes.pdf)

## Contents

- [1. The Fourier functions](#1-the-fourier-functions)
- [2. Passing from aligned blocks to stabilized windows, in Haar mean](#2-passing-from-aligned-blocks-to-stabilized-windows-in-haar-mean)
- [3. The first-stage Jensen deficit survives the higher stages](#3-the-first-stage-jensen-deficit-survives-the-higher-stages)
- [4. A negative Haar block forces a positive supremum exponent](#4-a-negative-haar-block-forces-a-positive-supremum-exponent)
- [5. Scope and periodic controls](#5-scope-and-periodic-controls)
- [6. A singular maximizing measure and a dimension bound](#6-a-singular-maximizing-measure-and-a-dimension-bound)
- [Appendix A. Recovering the radius from the Fourier envelope](#appendix-a-recovering-the-radius-from-the-fourier-envelope)
- [Appendix B. An alternative implication by entropy](#appendix-b-an-alternative-implication-by-entropy)
- [Finite controls and Lean replay](#finite-controls-and-lean-replay)

## 1. The Fourier functions

Let $Tt=2t\bmod1$ and integrate against normalized Lebesgue (Haar) measure on the circle. Write $v_n(t)=\bigotimes_{i=0}^{n-1}(e_0+e^{2\pi i2^i t}e_1)$, $F_n(t)=\|P_{H_n}v_n(t)\|_2$, and $a_j(t)=\|P_{E_j}v_{L_j}(t)\|_2$. Dyadic encoding gives every integer frequency from $0$ to $2^n-1$ exactly once. Thus

$$
\int F_n^2=d_n=\dim H_n\ge1,\qquad \int a_j^2=q_j=\dim E_j.
$$

The subproduct inclusion gives $F_{n+m}(t)\le F_n(t)F_m(T^nt)$, and $F_n\le2^{n/2}$. Each of $\log F_n$ and $\log a_j$ belongs to $L^1$. A nonzero vector-valued polynomial has at least one nonzero scalar polynomial component, whose log absolute value is integrable by factoring its finitely many zeros. The vector log norm has this integrable lower bound and a finite upper bound. Values of $-\infty$ at finitely many points do not affect integrals.

## 2. Passing from aligned blocks to stabilized windows, in Haar mean

For each fixed $j$ we prove that almost surely

$$
\limsup_{n\to\infty}n^{-1}\log F_n(t)\ \le\ L_j^{-1}\int\log a_j.
\tag{1}
$$

Write $L=L_j$, fix an integer $p\ge2$ and consider $m$ consecutive segments of length $pL$. For each one of the $L$ possible alignments of the stage-$j$ blocks, a segment contains at least $p-1$ whole aligned blocks. In the single-segment space let $Q_i$ be the orthogonal projector imposing membership in $E_j$ on exactly $p-1$ of these disjoint blocks and leaving all other letters unrestricted. The chosen offsets repeat in every segment because $pL$ is a multiple of $L$. Every window tensor with alignment $i$ belongs to the range of $Q_i^{\otimes m}$, including after exterior contraction. By the window definition $H_{mpL}$ therefore lies in the sum of those $L$ ranges.

Use a fresh segment at every test. Start with alignment $i=1$, retain it after the projection $Q_i$ and advance to $i+1$ after the complementary projection. Discard a branch once all $L$ alignments have been rejected. Every discarded branch is orthogonal to every range $Q_i^{\otimes m}$ because it rejects each $i$ on some segment. Distinct branches are orthogonal at the first segment where their outcomes differ. Early discarded branches use the identity on untested segments. Hence the orthogonal projection onto surviving branches dominates $P_{H_{mpL}}$. The surviving branch count is at most $\sum_{h=0}^{L-1}\binom{m}{h}$.

Evaluate the tests on the unit product state $2^{-mpL/2}v_{mpL}(t)$. Define

$$
b_i(t)=\log\|Q_i\,2^{-pL/2}v_{pL}(t)\|.
$$

Each $b_i$ is a sum of $p-1$ terms $\log a_j(T^d t)-(L/2)\log2$, one for each tested block beginning at offset $d$. Thus all are integrable, nonpositive, and have the common mean $\mu=(p-1)(\int\log a_j-(L/2)\log2)$. The transformation $S=T^{pL}$ is ergodic for Haar measure, as the shift on independent blocks of $pL$ binary digits. For all $i$ simultaneously Birkhoff gives $A_i(h)=\sum_{s=0}^{h-1}b_i(S^st)=h\mu+o(h)$ almost surely. In particular $\max_{i,0\le h\le m}|A_i(h)-h\mu|=o(m)$ since there are finitely many $i$. Discard the null set of points encountering a zero in any of these scalar norms.

A surviving branch has fewer than $L$ rejections and at most $L$ runs of consecutive acceptances at a fixed $i$. Its norm on the product input factors over segments. Every rejection contributes norm at most one. For an acceptance run from $s$ through $s+h-1$ its log norm is $A_i(s+h)-A_i(s)=h\mu+o(m)$, uniformly in $i,s,h$. The entire branch therefore has log norm at most $m\mu+o(m)$, uniformly over the branches. Orthogonality and the polynomial branch count now give

$$
\limsup_{m\to\infty}\frac{\log F_{mpL}(t)}{mpL}
\le\frac{\log2}{2}+\frac{\mu}{pL}.
$$

The same bound holds at all lengths by submultiplicativity and the bound $2^{pL/2}$ for any remainder of length below $pL$. Take the intersection of the probability-one sets for the countably many $p,j$ and let $p\to\infty$, proving (1). [Birkhoff's ergodic theorem](https://www.math.mcgill.ca/atserunyan/Courses/2025_S.Yerevan.MeasureTheory/Lectures/Lecture%2024%20-%202025.05.20.pdf)

## 3. The first-stage Jensen deficit survives the higher stages

Write $I_j=\int\log a_j^2$ and $h_j=(\log q_j)/L_j$. The companion tower calculation gives $h_j\to0$. At the first stage put $k=k_1$, $K=k^2=2^{B_1}$, and $p_1=\prod_{i=0}^{k-1}(1-i/K)$. The $k$ unit Fourier packets have entries $K^{-1/2}e^{2\pi i a K^u t}$ for $0\le a<K$ and packet index $u=0,\ldots,k-1$. Write $G(t)$ for their Gram matrix. Orthogonal antisymmetrization gives $a_1^2=K^k\det G/k!$, so $\int\det G=k!q_1/K^k=p_1$ by Parseval. If $X=\det G/p_1$ then $\int X=1$ and

$$
\eta:=\log q_1-I_1=\int(X-1-\log X).
$$

The union bound on a collision in $k$ uniform independent draws from $K=k^2$ points gives $p_1\ge1-\binom{k}{2}/K>1/2$. On $0\le t\le1/(32K^2)$, the distance between the first two unit packet vectors is bounded by $2\pi K^2 t\le\pi/16<1/4$, by the coordinatewise estimate $|e^{ix}-e^{iy}|\le|x-y|$. The squared volume of the full family is at most that of its first two unit vectors by Gram–Schmidt, so

$$
\det G\le1-|G_{01}|^2\le\|u_0-u_1\|^2<1/16 .
$$

Here $1-|z|^2\le2-2\Re z$ for $|z|\le1$. Thus $X<1/8$ on the interval. The integrand $X-1-\log X$ is nonnegative everywhere and exceeds $1/2$ on that interval. Consequently $\eta>1/(64K^2)=1/(64k^4)$.

At level $j\ge2$ project the inputs of each packet onto $E_{j-1}^{\otimes r_j}$. The Gram determinant for the wedge is at most the product of the squared norms of those projected packets, by Hadamard. Hence $I_j\le r_jk_jI_{j-1}-\log(k_j!)$, using invariance of Haar measure under each power of $T$. The exact dimension identity is $q_j k_j!=q_{j-1}^{r_jk_j}p_j$, with $p_j=\prod_{i=0}^{k_j-1}(1-i/k_j^2)$. Dividing by $L_j=r_jk_jL_{j-1}$ and iterating gives

$$
\frac{I_j}{L_j}
\le h_j-\frac{\eta}{L_1}+
\sum_{i=2}^j\frac{-\log p_i}{L_i}.
$$

For every $i$, $-\log p_i<1/2$ by $-\log(1-x)\le x/(1-x)$ and summation, giving the upper bound $k_i(k_i-1)/[2(k_i^2-k_i+1)]$. The lengths at least double, so $L_1\sum_{i\ge2}(-\log p_i)/L_i<L_1/L_2$. Since $q_1=\binom{k^2}{k}\ge k$, $m_2\ge17$ and $r_2=8m_2$, one has $L_1/L_2=1/(r_2 q_1^{4m_2})\le1/(136k^{68})<1/(128k^4)$. Thus (1) and $h_j\to0$ imply

$$
\limsup_n n^{-1}\log F_n(t)\le -\frac{1}{256 L_1 k^4}
\qquad\text{for Haar-almost every }t.
\tag{2}
$$

By reverse Fatou, using $n^{-1}\log F_n\le(\log2)/2$, this also bounds $\limsup_n n^{-1}\int\log F_n$. In particular some fixed $N$ has $\int\log F_N<0$.

## 4. A negative Haar block forces a positive supremum exponent

Choose a bounded function $Y$ which depends only on the first $bN$ binary digits, dominates $\log F_N$ and has mean $-\gamma<0$. To construct it, use the continuous majorants $\log(F_N+\epsilon)$, whose integrals tend downward to $\int\log F_N$ as $\epsilon\downarrow0$. Their integrals converge since the log is integrable. Choose one of negative mean, then take cellwise suprema on sufficiently fine dyadic intervals of length $2^{-bN}$. Uniform continuity keeps the mean negative.

For each $h\ge1$ put $m=bh$ and consider the $m$ samples $Y(T^{iN}t)$, $0\le i<m$. For each residue of $i\bmod b$ its $h$ samples depend on disjoint binary digits, hence are independent and identically distributed under Haar measure. With $\theta>0$ sufficiently small,

$$
c=\mathbf E\exp\{\theta(Y+\gamma/2)\}<1
$$

because at $\theta=0$ this exponential moment is one and its derivative is $-\gamma/2$. If the sum of all $m$ samples is at least $-\gamma m/2$, some residue class has sum at least $-\gamma h/2$. Exponential Markov and the union bound therefore give probability at most $b c^h$ for this event. Submultiplicativity implies $\log F_{mN}\le\sum_{i=0}^{m-1}Y(T^{iN}t)$. With $M_n=\max F_n$ we obtain the decisive pair of bounds

$$
1\le d_{mN}=\int F_{mN}^2
\le e^{-\gamma m}+b c^h M_{mN}^2 .
$$

Let $h\to\infty$. The supremum exponent exists by submultiplicativity, so $R=\lim_n M_n^{1/n}\ge c^{-1/(2bN)}>1$. The proof uses bounded independent variables only in the final finite-block sample. Different residue classes can be dependent.

## 5. Scope and periodic controls

The negative Haar rate and positive supremum rate belong to the same family. The norm lower bound comes from rare phases; the argument does not single out a maximizing phase. If the doubling orbit of $t$ has finite cardinality $D$, choose $j$ with $k_j>D$. In any complete aligned $E_j$ block, among the $k_j$ packet Fourier inputs two are equal, since each is determined by the orbit phase at the start of its packet. Their alternating projection vanishes. Every length at least $2L_j$ contains such a complete aligned block for every phase. Pairing with the window slices gives $F_n(t)=0$ for $n\ge2L_j$. In particular every rational phase is eventually annihilated. The conclusion resolves the lower endpoint for this particular affine pair. The exact numerical value of $R$ is still undetermined. The original exterior hierarchy and the preceding variational characterization retain their attributions. These are paper arguments awaiting formal or outside-person verification.

## 6. A singular maximizing measure and a dimension bound

Put $f_n=\log F_n$ with $\log0=-\infty$, and $\alpha=\log R>0$. The set

$$
E=\{t:\lim_{n\to\infty} f_n(t)/n=\alpha\}
$$

has full measure for some nonatomic, $T$-invariant Borel probability $\mu$ that is singular with respect to Haar measure. In particular $E$ is uncountable and has Haar measure zero. Moreover

$$
\dim_{\mathrm H} E\le 1-\frac{2\log R}{\log2}<1 .
\tag{3}
$$

**The maximizing measure.** Choose $t_n$ with $F_n(t_n)=M_n=\max F_n$. Compactness of the circle gives a weakly convergent subsequence of the empirical measures $\mu_n=n^{-1}\sum_{i=0}^{n-1}\delta_{T^it_n}$ with limit $\mu$. It is invariant by telescoping the integrals of continuous test functions. For every fixed $N\ge1$ and $\epsilon>0$, sum the length-$N$ subadditivity inequalities over the first-block offsets $0,\ldots,N-1$. The two boundary pieces each have length below $N$, so for $n\ge2N$

$$
N f_n(t_n)\le N^2\log2+\sum_{i=0}^{n-N}\log(F_N(T^i t_n)+\epsilon).
$$

Replacing the sum by the full $n$ terms changes it by a bounded amount for fixed $N,\epsilon$. Divide by $n$ and pass to the weak limit using continuity. Since $f_n(t_n)/n\to\alpha$, decreasing $\epsilon$ to zero now gives $\int f_N\,d\mu\ge N\alpha$ for every $N$. Each $f_N$ is bounded above by $N(\log2)/2$ and is therefore integrable under $\mu$ in view of this finite lower bound. Discard the invariant-measure null set of orbits ever encountering an infinite negative value. The subadditive ergodic theorem gives an almost sure limit $\Lambda(t)$ of $f_n(t)/n$; ergodicity of $\mu$ is unnecessary for convergence. The uniform upper envelope $\log M_n/n\to\alpha$ gives $\Lambda\le\alpha$, and reverse Fatou gives $\int\Lambda\,d\mu\ge\limsup_n\int f_n/n\,d\mu\ge\alpha$. Therefore $\Lambda=\alpha$ for $\mu$-almost every phase. The argument constructs an invariant measure; it does not require a unique maximizing measure. [Kingman's theorem](https://doi.org/10.1214/aop/1176996798) · [Morris on subadditive maximization](https://arxiv.org/abs/1109.4615)

Equation (2) gives Haar measure zero to $E$, whereas $\mu(E)=1$. Rational phases are absent from $E$ by finite-orbit annihilation. Every irrational phase has infinitely many distinct forward iterates since $T^i t=T^j t$ for $i<j$ implies $(2^j-2^i)t\in\mathbb Z$. If such a phase had atom mass $c>0$, invariance would give mass at least $c$ to each forward iterate, which is impossible in a probability measure. Hence $\mu$ has no atoms and a countable set cannot carry it.

**The dimension estimate.** Write $p_n(t)=P_{H_n}v_n(t)$, a Hilbert-valued polynomial in $e^{2\pi it}$ of degree less than $2^n$. Orthogonality of its distinct Fourier frequencies and termwise differentiation give

$$
\int_0^1\|p_n'(t)\|^2dt
=4\pi^2\sum_{|w|=n} b(w)^2\|P_{H_n}e_w\|^2
\le4\pi^2(2^n-1)^2d_n .
$$

For $g(t)=\|p_n(t)\|^2$ the derivative satisfies $|g'|\le2\|p_n'\|\|p_n\|$. On each of the $2^n$ closed dyadic cells $I$ of length $2^{-n}$, the supremum of $g$ is at most its cell average plus $\int_I|g'|$. Sum over the cells, use Cauchy–Schwarz and apply the derivative estimate. The result is

$$
\sum_I\sup_I F_n^2
\le 2^n d_n+\int_0^1 |g'|
\le(1+4\pi)2^n d_n .
$$

Fix $0<a\le(\log 2)/2$. For $0<b<a$ at most $(1+4\pi)2^n d_n e^{-2bn}$ cells meet the level $F_n\ge e^{bn}$. Every phase with $\limsup_n f_n(t)/n\ge a$ belongs to these cells at infinitely many lengths. For $s>1-2b/\log 2$ the sum over all sufficiently large $n$ of these covering counts times $2^{-ns}$ is the tail of a convergent series, since $d_n^{1/n}\to1$. The Hausdorff $s$-measure of the limsup set is zero. Taking $b\uparrow a$ gives dimension at most $1-2a/\log2$. Applying this to $a=\alpha$, which is at most $(\log2)/2$ by the uniform input norm, proves (3).

## Appendix A. Recovering the radius from the Fourier envelope

For completeness, $V=\mathbb C^2$, $E_0=V$, $q_0=2$ and $L_0=1$. Set $r_j=8m_j$, $k_j=q_{j-1}^{4m_j}$, $L_j=r_j k_j L_{j-1}$, $E_j=\bigwedge^{k_j}(E_{j-1}^{\otimes r_j})$ in the Hilbert tensor power, and $q_j=\binom{k_j^2}{k_j}$. The strict lower bound uses $m_j\ge17$. The previously established numerical upper bound $R<\exp(2^{-523})$ also uses the printed $m_1\ge128$. For each $j$ the space of length-$n$ windows is the span of arbitrary prefix and suffix contractions of aligned tensor powers of $E_j$. The stabilized space $H_n$ is the intersection over $j$ of these spaces. The algebra multiplies homogeneous tensors by concatenation followed by Hilbert projection and completes the direct sum in the norm $\sum_n e^{g(n)}\|a_n\|$, where the printed weight is monotone, submultiplicative after exponentiation and satisfies $g(n)=o(n)$. We use the submitted nonzero fibers and the inclusion $H_{n+s}\subset H_n\otimes H_s$. Completeness and the claimed radicality of the augmentation ideal play different roles. The strict endpoint proof uses the graded norm and the fiber properties alone.

Set $h_j=(\log q_j)/L_j$. The estimate $\binom{k^2}{k}\le(ek)^k$ gives $h_j\le h_{j-1}/2+1/(r_jL_{j-1})$ and hence $h_j\to0$, as $0\le h_j\le\log2$. At fixed $j$ a length-$n$ window has at most $L_j$ phases, with up to two cropped ends, fewer than $2L_j$ unconstrained letters there, and at most $\lfloor n/L_j\rfloor$ complete blocks. Thus $1\le d_n\le L_j 2^{2L_j}q_j^{\lfloor n/L_j\rfloor}$. Taking the limit in $n$ and then $j$ gives $d_n^{1/n}\to1$.

In the full group $C^*(BS(1,2))$, let $P$ be the unitary for translation by one and $D$ the one for multiplication by two, so $DPD^{-1}=P^2$. Set $U_0=D$, $U_1=PD$, and $\mathcal T=U_0\otimes x_0+U_1\otimes x_1$. For $w=i_1\cdots i_n$ the coefficient product is $U_w=P^{b(w)}D^n$, $b(w)=\sum_l2^{l-1}i_l$. The spectrum of $P$ is the whole circle. Indeed the actions on $\mathbb Z/(2^m-1)$ by doubling and unit translation yield finite permutation representations and their translation spectra contain every $(2^m-1)$-st root of unity. The union of these sets is dense.

Let $M_n=\max_t F_n(t)$. At each $n$ a norm-one extension of evaluation at $e^{2\pi it}$ from $C^*(P)$ to the coefficient algebra, composed with right multiplication by $D^{-n}$, slices $\mathcal T^n$ to $P_{H_n}v_n(t)$. Conversely, in an orthonormal basis $u$ of $H_n$ the coefficient of each simple tensor with second factor $u$ in the expansion of $\mathcal T^n$ is $\sum_w\overline{u(w)}P^{b(w)}D^n$. By unitary functional calculus its norm is at most $M_n$, since the scalar polynomial is an inner product of $u$ with $v_n(t)$. Thus

$$
e^{g(n)}M_n\le\|\mathcal T^n\|_\pi\le e^{g(n)}d_n M_n .
$$

The spectral radius formula, $g(n)=o(n)$ and $d_n^{1/n}\to1$ give $R=\lim M_n^{1/n}$. For $\lambda\ne0$ a right inverse of $\lambda1-\mathcal T$ must have degree-$n$ components $\lambda^{-n-1}\mathcal T^n$ by homogeneous recursion. They would be unbounded for $|\lambda|<R$ although each degree projection is contractive. The degree-zero equation rules out invertibility at zero. Closedness and the spectral radius formula therefore give the closed disk.

## Appendix B. An alternative implication by entropy

Assume $R=1$. Define the probability measure $d\nu_n=F_n^2\,dt/d_n$. Its density is at most $M_n^2/d_n\le e^{o(n)}$. Nonnegativity of relative entropy, together with $d_n\ge1$, gives

$$
2\int\log F_n\,d\nu_n=\int\log(d\nu_n/dt)\,d\nu_n+\log d_n\ge0.
$$

For a bounded function $f$ constant on cylinders of some fixed length $h$, the Haar probability that $n^{-1}\sum_{i=0}^{n-1}f(T^it)$ deviates from $\int f$ by a fixed positive amount is exponentially small. Split into $h$ residue classes, whose members within each class are independent, and use exponential Markov as in §4 for both signs (the classes have lengths differing by at most one). The subexponential density bound gives convergence in $\nu_n$-probability to the same constant. Boundedness gives convergence of integrals. Uniform approximation by cylinders extends this conclusion to every continuous $f$ on the circle.

Fix $N$ and $\epsilon>0$. By splitting into length-$N$ blocks at each possible starting offset $0,\ldots,N-1$, summing the subadditive inequalities and bounding both boundary pieces by $2^{N/2}$, we obtain for $n\ge2N$

$$
N\log F_n(t)\le N^2\log2+\sum_{i=0}^{n-N}\log(F_N(T^it)+\epsilon).
$$

Integrate against $\nu_n$ and divide by $n$. The left integral is nonnegative. The right converges to the Haar integral of the continuous function $\log(F_N+\epsilon)$, so that integral is nonnegative. Sending $\epsilon\downarrow0$ gives $\int\log F_N\ge0$ for every $N$, contradicting (2) and reverse Fatou. This provides a second proof of the endpoint implication.

## Finite controls and Lean replay

The exact checker tests the exterior projection at packet dimension four, complex Fourier products against nonorthogonal alignments, and a binary deviation bound with dependent residue classes. Run `python -B tools/check_affine_endpoint.py`. It enumerates 43,688 binary strings. The infinite-stage assertions have the proofs above. [Checker](../tools/check_affine_endpoint.py)

Lean 4.35.0 verified the final scalar implication of §4. Under the eventual finite mass inequality, convergence of the global root limit and the positivity assumptions, the theorem gives $c^{-1/(2bN)}\le R$ and $1<R$. Every declaration in this file reports only `propext`, `Classical.choice` and `Quot.sound`. The tower and ergodic arguments supplying its hypotheses are proved above. [Formal statement](../lean/AffineEndpoint.lean) · [Compiler receipt](../evidence/affine-endpoint-lean.txt) · [Pinned replay](../lean/README.md)
