# The affine disk radius is strictly larger than one

This note concerns the two affine unitaries in $C^*(BS(1,2))$ paired with the submitted exterior tower in the Banach projective tensor product. The preceding generator-change paper proves that their tensor has disk spectrum and that its radius is $R=\lim_n(\max_t F_n(t))^{1/n}$, with $F_n$ defined below. For the printed tower parameters we prove **$R>1$**. Together with the earlier bound this gives $1<R<\sqrt2\,\rho<\exp(2^{-523})$. The argument gives a strict inequality without a practically evaluated lower numerical excess.

[Typeset paper](../papers/affine-endpoint/affine-endpoint.pdf) · [TeX source](../papers/affine-endpoint/affine-endpoint.tex) · [Affine coefficient algebra](matrix-images.md) · [Generator-change paper](../papers/generator-changes/generator-changes.pdf)

**Revised edition, December 8, 2026.** The [entropy and dimension theorem](#7-entropy-and-the-dimension-of-positive-fourier-growth) identifies an exact positive exponent level and confines the Hausdorff dimension of all positive-limit phases to $(1-2^{-521},1)$.

## Contents

- [1. The Fourier functions](#1-the-fourier-functions)
- [2. Passing from aligned blocks to stabilized windows, in Haar mean](#2-passing-from-aligned-blocks-to-stabilized-windows-in-haar-mean)
- [3. The first-stage Jensen deficit survives the higher stages](#3-the-first-stage-jensen-deficit-survives-the-higher-stages)
- [4. A negative Haar block forces a positive supremum exponent](#4-a-negative-haar-block-forces-a-positive-supremum-exponent)
- [5. Scope and periodic controls](#5-scope-and-periodic-controls)
- [6. A singular maximizing measure and a dimension bound](#6-a-singular-maximizing-measure-and-a-dimension-bound)
- [7. Entropy and the dimension of positive Fourier growth](#7-entropy-and-the-dimension-of-positive-fourier-growth)
  - [Maximum-phase dimension and a fourth-moment criterion](#maximum-phase-dimension-and-a-fourth-moment-criterion)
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

## 7. Entropy and the dimension of positive Fourier growth

Let $E_\beta=\{t:\lim_{n\to\infty} f_n(t)/n=\beta\}$, where $f_n=\log F_n$ and $\log 0=-\infty$. Put $G=\bigcup_{\beta>0}E_\beta$, $U=\{t:\limsup_n f_n(t)/n\ge0\}$ and $\alpha=\log R$. For some $\beta\in(0,\alpha]$ there is an ergodic doubling-invariant probability $\eta$ on the circle with $\eta(E_\beta)=1$ and
$$
\dim_{\mathrm H} E_\beta=\frac{h_\eta(T)}{\log 2}
=1-\frac{2\beta}{\log 2}.
$$
For the printed parameters the dimensions also satisfy
$$
1-2^{-521}<1-\frac{2\alpha}{\log 2}
\le\dim_{\mathrm H}G\le\dim_{\mathrm H}U
\le1+\frac{\log c}{bN\log 2}<1,
$$
with $b,N,c$ from the negative Haar block estimate. All logarithms are natural. The result leaves open whether any level attaining the dimension formula has $\beta=\alpha$.

**The finite partition sums.** Let $\Sigma=\{0,1\}^{\mathbb N}$ with left shift $\sigma$, fair Bernoulli measure $m$ and continuous coding $\kappa(x)=\sum_{j\ge1}x_j2^{-j}\bmod1$. Then $\kappa\sigma=T\kappa$ and $\kappa_*m$ is Haar. Pull $F_n,f_n$ back along $\kappa$, retaining their names. Cylinders $[w]$ are clopen and their images are the closed dyadic intervals. For $Z_n=\sum_{|w|=n}\sup_{[w]}F_n^2$, Parseval and the dyadic supremum estimate give
$$
2^n d_n\le Z_n\le (1+4\pi)2^n d_n.
$$
The lower bound uses the average on each cell. Since $\log d_n=o(n)$, the exponential growth rate of $Z_n$ is $\log 2$. We now identify this pressure with an entropy supremum. The general subadditive thermodynamic formalism is classical. The finite argument below allows zeros of the Fourier norms. [Cao, Feng and Huang](https://doi.org/10.3934/dcds.2008.20.639)

For a probability $\xi$ on $\Sigma$ let $H_n(\xi)=-\sum_{|w|=n}\xi[w]\log\xi[w]$, with $0\log 0=0$. For an invariant $\xi$, write $h_\xi=\lim H_n(\xi)/n$ and $\lambda_\xi=\inf_{n\ge1}n^{-1}\int f_n\,d\xi$. Subadditivity makes this infimum the limit, possibly $-\infty$. The log-sum inequality for the cell weights $\sup_{[w]}F_n^2$ yields
$$
H_n(\xi)+2\int f_n\,d\xi\le\log Z_n.
$$
Consequently $h_\xi+2\lambda_\xi\le\log 2$ for every invariant $\xi$.

**An invariant measure attaining equality.** For $d\nu_n=F_n^2\,dm/d_n$, Jensen's inequality on each length-$n$ cylinder applied to $s\log s$ yields
$$
n\log 2-H_n(\nu_n)\le
\int\log(d\nu_n/dm)\,d\nu_n=2\int f_n\,d\nu_n-\log d_n.
$$
The zero-density terms have value zero. The integrals are finite because the density is bounded at each fixed $n$. Put $\xi_n=n^{-1}\sum_{i=0}^{n-1}\sigma_*^i\nu_n$. Compactness gives a subsequential limit $\xi$, invariant by telescoping. Fix $k\ge1$, $n\ge2k$ and $A>0$. Set $C=(\log 2)/2$ and $g_{k,A}=\log\max(F_k,e^{-A})$, a bounded continuous majorant of $f_k$. For each initial offset $0\le r<k$, partition the first $n$ symbols into its leading $r$ symbols, full $k$-blocks, and the final remainder. Sum the $k$ inequalities from entropy subadditivity and use concavity of $H_k$. The boundary pieces have at most $2(k-1)$ symbols and every admissible block start appears exactly once. Thus
$$
\frac{H_n(\nu_n)}n
\le\frac{H_k(\xi_n)}k+\frac{2(k-1)\log 2}{n}.
$$
Each $f_s\le sC$. The same offset count for subadditivity of $f_n$ gives the sum over starts $0,\ldots,n-k$ divided by $k$, plus $2(k-1)C$. Replace the summands by $g_{k,A}$ and add the last $k-1$ starts at a cost of at most $(k-1)A/k$. Integration gives
$$
\frac1n\int f_n\,d\nu_n\le
\frac1k\int g_{k,A}\,d\xi_n+
\frac{2(k-1)C+(k-1)A/k}{n}.
$$
The cylinder probabilities and $g_{k,A}$ are continuous in the required weak-limit tests. Combine the three inequalities, let $n$ tend to infinity along the chosen subsequence, and then let $A\to\infty$ by monotone truncation from above. For every $k$,
$$
k\log 2\le H_k(\xi)+2\int f_k\,d\xi.
$$
In particular $\int f_k\,d\xi\ge0$, and $f_k$ is integrable. Sending $k\to\infty$ and using the upper bound proves
$$
h_\xi+2\lambda_\xi=\max_{\zeta\ {\rm invariant}}(h_\zeta+2\lambda_\zeta)=\log 2.
$$

**Ergodic components and an exact level.** Let $\tau$ be the ergodic decomposition law of $\xi$. For each invariant $\eta$, the sequence $a_j(\eta)=2^{-j}\int f_{2^j}\,d\eta$ decreases to $\lambda_\eta$ by subadditivity and Fekete's lemma. Monotone convergence applied to $C-a_j(\eta)\ge0$ yields $\lambda_\xi=\int\lambda_\eta\,d\tau(\eta)$, including possible negative infinite values of $\lambda_\eta$. Since $\lambda_\xi$ is finite here, almost every component has finite $\lambda_\eta$. The upper bounds on $f_n$ then give integrability of every $f_n$ on such a component. Kingman's subadditive theorem identifies its almost sure exponent with $\lambda_\eta$. Metric entropy also decomposes affinely. Since each component satisfies $h_\eta+2\lambda_\eta\le\log 2$, equality holds for almost every component. [Kingman](https://doi.org/10.1214/aop/1176996798) · [Morris, Appendix A](https://arxiv.org/abs/1109.4615) · [Lindenstrauss, Meiri and Peres, §9](https://www.emis.de/journals/Annals/149_3/lindens.pdf#page=27)

Choose such an ergodic component. Its exponent $\beta=\lambda_\eta$ is nonnegative since $h_\eta\le\log 2$. Equality $\beta=0$ would force $h_\eta=\log 2$, hence $H_k(\eta)=k\log 2$ for every $k$ and uniform probability for every cylinder. This characterizes the fair Bernoulli measure, whose exponent is strictly negative by the Haar estimate. Thus $\beta>0$. The uniform envelope gives $\beta\le\alpha$. Rational phases eventually have $F_n=0$, so the component gives zero mass to every code of a rational phase. Away from the countable set of double codings the shift and doubling are measurably conjugate. Its projection, also written $\eta$, therefore has the same entropy and gives full measure to $E_\beta$. The circle and shift entropy suprema agree. A doubling-invariant probability lifts by the binary expansion using terminal zeros at dyadic points, and the equilibrium just constructed projects with its entropy unchanged.

For an ergodic doubling-invariant probability, the Hausdorff dimension of the measure equals $h_\eta(T)/\log 2$ by Shannon--McMillan--Breiman and the dyadic covering lemma. In particular that number lower-bounds the dimension of every full-measure Borel set. One direct lower-bound proof restricts to a positive-measure subset of $E_\beta$ on which the masses of all sufficiently fine cylinders containing the point are at most $2^{-ns}$, for $s<h_\eta(T)/\log 2$. An interval of length between $2^{-n-1}$ and $2^{-n}$ meets at most two such cells up to endpoints. Its restricted measure is at most $2^{1+s}$ times its length to the power $s$. The earlier level-set cover gives $\dim_{\mathrm H} E_\beta\le1-2\beta/\log 2$. The entropy identity proves equality. [Lindenstrauss, Meiri and Peres, equation (30)](https://www.emis.de/journals/Annals/149_3/lindens.pdf#page=27)

**A strict bound for the whole nondecaying set.** Use the dyadic majorant $Y$, $\gamma=-\int Y$ and $0<c<1$ from the deviation argument. For $h\ge1$ set $m=bh$ and
$$
B_h=\left\{t:\sum_{i=0}^{m-1}Y(T^{iN}t)\ge-\gamma m/2\right\}.
$$
In the terminal-zero convention $B_h$ is a union of half-open dyadic cells of depth $D_h=(bh+b-1)N$. Indeed the last sampled block starts after $(bh-1)N$ digits and uses $bN$ more. Its Haar probability is at most $bc^h$, so it uses at most $bc^h2^{D_h}$ cells. Outside $B_h$ one has $f_{bhN}<-\gamma bh/2$. If only finitely many $B_h$ contain a phase, writing $n=bhN+r$ with $0\le r<bN$ gives $f_n\le f_{bhN}+rC$ and hence $\limsup f_n/n\le-\gamma/(2N)$. Thus $U\subset\limsup_h B_h$. For $s>1+\log c/(bN\log 2)$ the cover costs at most $\sum_{h\ge h_0}bc^h2^{(1-s)D_h}$, a geometric tail tending to zero. This proves the strict upper bound. The lower bound follows from $E_\beta\subset G\subset U$, $\beta\le\alpha<2^{-523}$ and $\log 2>1/2$. It also gives $\beta\ge-\log c/(2bN)$ for every ergodic component attaining the entropy identity.

**Scope of the exponent.** For a separate shift model choose $p=(3/4,1/4)$ and set $W_n^2(x)=\prod_{i=1}^n 2p_{x_i}$. Then $\int W_n^2\,dm=1$. For Bernoulli symbol frequencies $q$, its entropy plus twice its exponent is $\log 2-\sum_i q_i\log(q_i/p_i)$. The pressure is attained at $q=p$, where the exponent is strictly below the supremum attained on the all-zero sequence. This illustrates why the pressure identity alone cannot identify the exterior tower's $\beta$ with $\alpha$.

### Maximum-phase dimension and a fourth-moment criterion

Put $E_\alpha^+=\{t:\limsup_n f_n(t)/n=\alpha\}$, where $\alpha=\log R$. Let $h_*$ be the largest entropy of a doubling-invariant probability $\mu$ with $\lambda_\mu=\alpha$. Then
\[
 \dim_{\mathrm H}E_\alpha=\dim_{\mathrm H}E_\alpha^+
 =h_*/\log2\le1-2\alpha/\log2.
\]
Feng and Huang's Theorem 1.1 gives the Bowen entropy of the maximal limiting level for asymptotically subadditive potentials; their framework permits nonnegative continuous functions before taking logarithms. The following dyadic argument gives the circle dimension and treats the limsup set as well. [Feng and Huang, Theorem 1.1 and Proposition A.5](https://doi.org/10.1007/s00220-010-1031-x)

On the binary shift let $W_n(\epsilon)$ comprise the length-$n$ cylinders on which $\sup f_n\ge n(\alpha-\epsilon)$. Write $L=\lim_{\epsilon\downarrow0}\limsup_n n^{-1}\log |W_n(\epsilon)|$. The sets are nonempty since $\log M_n/n\ge\alpha$. Take a sequence $\epsilon_j\downarrow0$ and lengths $n_j\to\infty$ realizing this double limit. Give one maximizing witness in each selected cylinder equal mass, defining $\nu_j$, and take a weak limit $\mu$ along a subsequence of their orbit averages of length $n_j$. This limit is invariant. The entropy and truncated block inequalities of §7 apply since $H_{n_j}(\nu_j)=\log|W_{n_j}(\epsilon_j)|$ and $\int f_{n_j}\,d\nu_j\ge n_j(\alpha-\epsilon_j)$. For every fixed $k$, first passing to the subsequence limit and then decreasing $\log\max(F_k,e^{-A})$ to $f_k$ gives $H_k(\mu)/k\ge L$ and $\int f_k\,d\mu/k\ge\alpha$. Thus $h_\mu\ge L$ and $\lambda_\mu=\alpha$. Each $E_\alpha^+$ point is covered by the images of $W_n(\epsilon)$ infinitely often for every $\epsilon>0$. These dyadic intervals of length $2^{-n}$ give $\dim_{\mathrm H} E_\alpha^+\le L/\log 2$ by the geometric series test and then $\epsilon\downarrow0$.

Conversely, the entropy and exponent functions on invariant symbolic measures are upper semicontinuous, being infima of continuous cylinder-entropy and truncated block-integral bounds, respectively. Thus entropy attains its maximum on the nonempty compact family $\lambda_\mu=\alpha$. By the affine decomposition of entropy and exponent in §7, almost every ergodic component of such an entropy maximizer has both exponent $\alpha$ and entropy $h_*$. Kingman gives full mass to $E_\alpha$ on each such component; the dyadic entropy dimension bound in §7 gives dimension at least $h_*/\log2$. Every dyadic phase is eventually annihilated, so neither binary coding of one has positive mass in these measures. Coding therefore preserves their entropy, and any maximizing circle measure lifts via terminal-zero expansions. This identifies the symbolic maximum with the stated circle maximum. The numerical value of $h_*$ remains undetermined.

There is an exact fourth-moment test for equality in the displayed upper bound. Put $J_n=\int F_n^4\,dt$ and $Z_n(4)=\sum_{|w|=n}\sup_{[w]}F_n^4$. Applying the dyadic derivative estimate of §6 to $p_n\otimes p_n$, a vector polynomial of degree less than $2^{n+1}$ and norm $F_n^2$, gives
\[
 2^nJ_n\le Z_n(4)\le(1+8\pi)2^nJ_n .
\]
The cylinder sums are submultiplicative by the concatenation bound. Their logarithmic rate equals $\max_\mu(h_\mu+4\lambda_\mu)$: the log-sum inequality gives one direction. For the other, give one maximizing witness per positive-weight cylinder mass proportional to its $\sup F_n^4$. Then $H_n(\nu_n)+4\int f_n\,d\nu_n=\log Z_n(4)$, and the same truncated block inequalities give an invariant measure attaining the rate. Consequently the limit $J=\lim_n J_n^{1/n}$ exists. Since $h_\mu+2\lambda_\mu\le\log2$ and $\lambda_\mu\le\alpha$, one has $J\le R^2$. Equality holds exactly when one measure attains both upper bounds, equivalently when $h_*=\log2-2\alpha$. Any ergodic component selected in §7 with exponent $\beta$ gives $J\ge e^{2\beta}>1$. Whether $J=R^2$ in this tower remains open. Equality would give **at least one** equilibrium component at exponent $\alpha$ for the pressure of $2f_n$.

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

The finite-block entropy inequalities, ergodic decomposition and Hausdorff dimension conclusions in §7 are paper proofs. The Lean endpoint declaration covers the scalar implication of §4.

The Bernoulli comparison in §7 is also checked exactly. Over 256 binary words of length eight, the exponential of eight times the fair, pressure-selected and maximal growth rates is respectively $9/16$, $27/16$ and $81/16$. This tests the distinction between the two extremization problems in that comparison model.
