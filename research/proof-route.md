# Finite generation modulo compact operators

This note gives a positive Dales–Żelazko theorem under a commutation hypothesis on the radical. It then studies what happens in the graded counterexample of faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. In that example the left and right regular representations remain faithful after passage to the Calkin algebra. On a specified initial range of homogeneous degrees, their essential norms admit an exact formula. The arguments below are paper proofs. Historical priority for these formulations has not been established. [Submitted construction](https://github.com/lefttosolve2/open-math-agents/pull/227766)

## Contents

1. [Division modulo compact operators](#1-division-modulo-compact-operators)
2. [A positive theorem for scalar commutation](#2-a-positive-theorem-for-scalar-commutation)
3. [Prescribing an exterior block at one end](#3-prescribing-an-exterior-block-at-one-end)
4. [Essential norms of the regular representations](#4-essential-norms-of-the-regular-representations)
5. [Dependencies and scope](#5-dependencies-and-scope)

## 1. Division modulo compact operators

Let $X$ be an infinite-dimensional Banach space, $D\subset X$ finite-dimensional, and $T_1,\ldots,T_m\in\mathcal B(X)$. Suppose every $x\in X$ admits a decomposition

$$
x=d+\sum_{i=1}^mT_i y_i,\qquad d\in D,\qquad \sum_i\|y_i\|\le C\|x\|.
$$

The open mapping theorem supplies some such $C>0$ whenever the displayed row map from $D\oplus_1 X^m$ is onto. For $T\in\mathcal B(X)$, write $\|T\|_{\rm e}=\inf_{K\in\mathcal K(X)}\|T-K\|$.

**Essential division estimate.** For each $n\ge1$, writing $T_w=T_{i_1}\cdots T_{i_n}$ for a word $w=i_1\cdots i_n$, one has

$$
1\le C^n\max_{|w|=n}\|T_w\|_{\rm e}.
$$

Indeed, iterating gives $x=d_n+\sum_{|w|=n}T_w y_w$, where $d_n$ belongs to the finite-dimensional space spanned by all $T_vD$ with $|v|<n$, and $\sum_w\|y_w\|\le C^n\|x\|$. For $x$ in the unit ball the norms of $d_n$ are bounded by $1+C^n\max_w\|T_w\|$. Choose compact $K_w$ within $\max_w\|T_w\|_{\rm e}+\varepsilon$ of each $T_w$. The possible sums $d_n+\sum K_w y_w$ lie in a relatively compact set. The remaining terms have norm at most $C^n(\max_w\|T_w\|_{\rm e}+\varepsilon)$. The unit ball of an infinite-dimensional space cannot be covered to radius strictly less than one by a relatively compact set. In fact a finite net for that set would then lie in a finite-dimensional subspace whose quotient map has norm strictly below one. Taking $\varepsilon\downarrow0$ proves the estimate. No linear choice of the decompositions is required.

The bound is sharp as a universal inequality, already for $D=0$, $m=C=1$ and $T_1=I_X$.

## 2. A positive theorem for scalar commutation

**Sorting lemma.** In any unital complex Banach algebra $B$, suppose $b_jb_i=q_{ij}b_i b_j$ for $i<j$, where all $q_{ij}$ are nonzero complex scalars. Then the joint spectral radius of the finite tuple is $\max_i r(b_i)$, including when some $|q_{ij}|\ne1$.

For a word $w$, let $c_i$ count occurrences of $i$ and $N_{ij}(w)$ count ordered pairs of positions with $j$ before $i$, for $i<j$. Bubble sorting writes $b_w$ as $\prod q_{ij}^{N_{ij}(w)}$ times the ascending block product $b_1^{c_1}\cdots b_m^{c_m}$. Pick one occurrence independently and uniformly from each letter present, and order whole blocks of sizes $c_i$ by the selected positions. Call the grouped word $v$. For each pair present,

$$
\mathbf E\,N_{ij}(v)
=c_i c_j\,\Pr(j\text{ selected before }i)
=N_{ij}(w).
$$

The expected logarithm of the modulus of the sorting scalar for $v$ therefore agrees with that for $w$. Some $v$ attains at least this value. The two sorted base products coincide, so $\|b_w\|\le\|b_v\|\le\prod_i\|b_i^{c_i}\|$, even if the base product vanishes. For any $t>\max_i r(b_i)$ the spectral radius formula supplies a common $M\ge1$ with $\|b_i^k\|\le Mt^k$ for every $k\ge1$. Thus $\|b_w\|\le M^m t^{|w|}$. The constant words give the reverse radius inequality.

**Positive finite-quotient theorem.** Let $A$ be a complex unital Banach algebra with finite-dimensional $A/J$, where $J=\mathrm{Jac}(A)$. Assume every maximal proper left ideal is algebraically finitely generated. If for every $a,b\in J$ the right multiplication operators $R_a:x\mapsto xa$ and $R_b$ commute modulo compact operators, then $A$ is finite-dimensional. More generally it suffices that $J$ has some finite left generating tuple $x_1,\ldots,x_m$ for which the Calkin images of $R_{x_i}$ obey the scalar commutation relations of the sorting lemma.

By Dales–Żelazko's Lemma 2.8, the hypotheses on $A/J$ and the maximal left ideals supply a finite set of left generators of $J$. If $J=0$, the conclusion holds directly. Otherwise choose a finite-dimensional linear complement $D$ of $J$ and apply §1 to $X=A$, $T_i=R_{x_i}$. Infinite dimension would give joint essential radius at least $1/C>0$. On the other hand $r(R_{x_i})=0$, since $R_{x_i}^n=R_{x_i^n}$, $\|R_{x_i^n}\|\le\|x_i^n\|$, and $x_i$ is radical. The quotient map cannot increase spectral radius. The sorting lemma in the Calkin algebra would give joint essential radius zero. This proves the assertion. [Dales–Żelazko, Lemma 2.8](https://arxiv.org/pdf/1209.3530#page=9)

## 3. Prescribing an exterior block at one end

For the remainder use the graded algebra $A_g$ of the submitted paper. Put $V=\mathbb C^2$. The degree-$s$ word space is $V^{\otimes s}$ with its Hilbert norm. At level $j$ the aligned block space is $E_j\subset V^{\otimes L_j}$, with $E_0=V$, $L_0=1$. The next packet space is $F=E_j^{\otimes r}$, where $r=r_{j+1}$ is even. If $q=\dim E_j$, the next block space is $E_{j+1}=\bigwedge^kF$ in its antisymmetric tensor realization, with $k=q^{r/2}$. The stabilized fiber $H_s$ is the intersection over levels of the spans of contiguous length-$s$ window slices. The multiplication of homogeneous elements is concatenation followed by Hilbert orthogonal projection $P_s$ at the output degree. The aligned survival lemma establishes $E_j\subset H_{L_j}$, and $H_{a+b}\subset H_a\otimes H_b$. [Aligned survival proof](positive.md#1-exterior-blocks-that-survive-stabilization)

**Suffix lemma.** Fix a unit $h\in E_j^{\otimes m}$ with $1\le m\le r_{j+1}/2$. For every $\ell>j$ there is a unit tensor $\eta_\ell$ in the prefix word space such that $\eta_\ell\otimes h\in E_\ell$. There is also a prefix version with $h$ on the left.

Indeed $\dim E_j^{\otimes(r-m)}=q^{r-m}\ge k$. Choose orthonormal prefixes $u_1,\ldots,u_k$ there and take the normalized antisymmetrization of the orthonormal packets $u_i\otimes h$. This tensor has norm one. Every summand ends with exactly $h$, giving the required tensor at level $j+1$. At each subsequent level fix the entire previously obtained unit block at the end, using $m=1$ in the same construction. The prefix statement follows by placing $h$ at the other end of every packet. The argument uses the exact inequality between packet dimension and exterior degree in the submitted tower.

## 4. Essential norms of the regular representations

For $b\in H_s$, let $R_b(z)=zb$, $L_b(z)=bz$ on $A_g$, and write $\|\cdot\|_2$ for unweighted Hilbert norm in a fiber. Then

1. For $0\le s\le r_1/2=B_1/2$, one has $H_s=V^{\otimes s}$ and
   $$
   \|R_b\|_{\rm e}=\|L_b\|_{\rm e}=\|b\|_2 .
   $$
2. For every $a\in A_g$, compactness of $R_a$ or compactness of $L_a$ implies $a=0$.
3. As maps from the weighted Banach space $A_g$ to its Calkin algebra, $a\mapsto[R_a]$ and $a\mapsto[L_a]$ are compact injections with nonclosed range.

For (1), the degree-zero claim follows because the space is infinite-dimensional. Given unit $b\in V^{\otimes s}$, $1\le s\le r_1/2$, apply §3 with $j=0$ to get $\eta_\ell\otimes b\in E_\ell\subset H_{L_\ell}$. Partial contraction and the subproduct inclusion give $\eta_\ell\in H_{L_\ell-s}$ and $b\in H_s$. Their product is exactly $\eta_\ell\otimes b$. Write $\omega(t)=e^{g(t)}$. An input of weighted norm one supported on degree $L_\ell-s$ therefore yields output in degree $L_\ell$ of norm $\omega(L_\ell)/\omega(L_\ell-s)$. These ratios tend to one since the discrete slopes of $g$ tend to zero. For every compact $K$, the output projections onto degree $L_\ell$ satisfy $\|\pi_{L_\ell}K\|\to0$. Indeed degree projections converge pointwise to zero in the weighted direct sum and uniformly on relatively compact sets. This proves the essential lower bound without assuming the input vectors converge weakly to zero.

For the upper bound, delete the finite-dimensional input degrees $t<M$. On the remaining weighted $\ell^1$ sum the operator norm is at most
$\|b\|_2\sup_{t\ge M}\omega(t+s)/\omega(t)$. Sending $M\to\infty$ proves the formula. The same reasoning using the prefix lemma gives the left formula.

For (2), begin with a unit $b\in H_s$, $s\ge1$. Pick a level $j$ with $L_j\ge s$. Since $b$ lies in the span of length-$s$ windows at level $j$, it has nonzero inner product with at least one of these windows. We can choose a unit $h\in E_j^{\otimes m}$, $m\le2$, and unit word-space tensors $u,v$ with
$$
c=|\langle h,u\otimes b\otimes v\rangle|>0.
$$
To see this, a window meets at most two aligned blocks. Contracting all other complete blocks leaves an element of their one- or two-block tensor power. Arbitrary exterior functionals expand in finite sums of products across those blocks and their two cropped edges. One summand has nonzero pairing. Either edge can be empty.

Section 3 supplies unit $\eta_\ell$ with $\eta_\ell\otimes h\in H_{L_\ell}$ for arbitrarily large $\ell$, since $m\le2\le r_{j+1}/2$. Let $a_0=|u|$, $t_0=|v|$ denote their word-space degrees and put $p=L_\ell-mL_j+a_0$. Define $z_\ell=P_p(\eta_\ell\otimes u)$. The subproduct inclusion gives
$$
\eta_\ell\otimes h\in H_{p+s+t_0}
\subset H_{p+s}\otimes V^{\otimes t_0}
\subset H_p\otimes H_s\otimes V^{\otimes t_0}.
$$
Pairing this unit tensor with $\eta_\ell\otimes u\otimes b\otimes v$ gives modulus $c$. The pairing is unchanged by projecting the first $p$ letters onto $H_p$, and then the first $p+s$ letters onto $H_{p+s}$. Consequently $\|z_\ell b\|_2=\|P_{p+s}(z_\ell\otimes b)\|_2\ge c$, while $\|z_\ell\|_2\le1$. The weighted inputs $z_\ell/\omega(p)$ are bounded by one. At the distinct output degrees $p+s$, their images have norm at least $c\,\omega(p+s)/\omega(p)\ge c$. The compact-projection argument used for (1) yields $\|R_b\|_{\rm e}\ge c>0$. Reversing the construction proves the corresponding assertion for $L_b$.

Finally the grading has isometric automorphisms $U_\theta a=\sum_{s\ge0}e^{is\theta}a_s$. For $a\in A_g$ this series converges absolutely in norm, uniformly in $\theta$. If $R_a$ is compact, $R_{U_\theta a}=U_\theta R_aU_\theta^{-1}$ is compact for each $\theta$. The norm-continuous operator-valued Fourier integral against $e^{-is\theta}$, normalized by $2\pi$, gives $R_{a_s}$. The compact operators are norm closed, hence every $R_{a_s}$ is compact. The homogeneous result gives $a_s=0$ for every $s$. The left case uses the same conjugation identity. Thus left multiplication induces an injective homomorphism into the Calkin algebra and right multiplication induces an injective antihomomorphism.

In particular the quadratic commutator has right and left essential norms exactly $\sqrt2$. More generally the essential norm of either multiplier for $\alpha x_0x_1+\beta x_1x_0$ is $\sqrt{|\alpha|^2+|\beta|^2}$. Both words belong to the initial range in (1) and are distinct orthonormal word vectors.

For (3), the finite-head argument giving the upper bound in (1) works at every fixed homogeneous degree. Thus $\|[R_{a_s}]\|\le\|a_s\|_2$ and likewise on the left. The weight tends to infinity. Indeed, in the manuscript its discrete slope is $1/j$ on each nonempty integer interval $[T_{j-1},T_j)$, so $g(T_j)\ge\sum_{i=1}^j1/i$. Monotonicity gives $\omega(s)\to\infty$. On the unit ball of $A_g$, the norm of the Calkin image of $\sum_{s\ge M}a_s$ is at most $1/\omega(M)$. Degree truncations of the representation maps have finite-dimensional range and therefore converge to them in operator norm. A compact injection from an infinite-dimensional Banach space into another Banach space has nonclosed range, by the bounded inverse theorem. This proves (3).

There are also explicit high-degree subspaces with the exact norm formula. For each $j$ and $1\le m\le r_{j+1}/2$, it holds on the entire copy of $E_j^{\otimes m}\subset H_{mL_j}$. Apply §3 with a unit $h=b$ in that subspace, then use the high-degree inputs from the proof of (1) without cropping. The uniform upper bound for fixed degree applies as before.

**Essential joint radius.** Let $b_n=\max_{|w|=n}\|P_ne_w\|_2$ and $\alpha_j=\max_{|w|=L_j}\|P_{E_j}e_w\|_2$. For a unit $h\in E_j$, §3 gives unit vectors $\eta_\ell$ with $\eta_\ell\otimes h\in H_{L_\ell}$. For every $b\in H_{L_j}$ one has
$$
\|P_{L_\ell}(\eta_\ell\otimes b)\|_2
\ge |\langle\eta_\ell\otimes h,\eta_\ell\otimes b\rangle|
=|\langle h,b\rangle|.
$$
Here $\eta_\ell\in H_{L_\ell-L_j}$ by contracting the suffix. The inputs $\eta_\ell/\omega(L_\ell-L_j)$ have weighted norm one. Their outputs are supported in degree $L_\ell$ and have weighted norm at least $\omega(L_\ell)|\langle h,b\rangle|/\omega(L_\ell-L_j)$. For fixed $j$ the ratio tends to one, while $\|\pi_{L_\ell}K\|\to0$ for each compact $K$. Maximizing over $h$ gives $\|[R_b]\|\ge\|P_{E_j}b\|_2$. For $b=P_{L_j}e_w$ the latter is $\|P_{E_j}e_w\|_2$, since $E_j\subset H_{L_j}$. Thus some length-$L_j$ word has essential multiplier norm at least $\alpha_j$. At every degree $n$, deleting input degrees $t<M$ bounds each length-$n$ word's essential multiplier norm by $b_n\lim_{M\to\infty}\sup_{t\ge M}\omega(t+n)/\omega(t)=b_n$. Products of right multipliers reverse the word order, which preserves the set over which the maximum is taken. The [radius calculation](../papers/generator-changes/generator-changes.tex) identifies $\lim_j\alpha_j^{1/L_j}=\lim_n b_n^{1/n}$. The maximum essential norm over words also has an $n$-th root limit by submultiplicativity. Consequently the right and left generator pairs retain exactly their original joint spectral radius in the Calkin algebra, using the prefix argument for left multipliers.

One can use the unweighted Hilbert Fock space $\mathcal F=\bigoplus_2 H_n$ instead. On homogeneous input the compressed right shift by $b\in H_s$ uses the same projection $P_{t+s}(z\otimes b)$, has norm at most $\|b\|_2$, and shifts degree by $s$. Summing the shifts for $a=\sum_s a_s\in A_g$ converges in operator norm since $\sum_s\|a_s\|_2\le\|a\|_g$. The same proof gives faithfulness modulo compact operators and the same essential joint radius, with all weight ratios in the shift estimates replaced by one. The polynomial nilpotence result in [§3 of the companion note](positive.md#3-nilpotence-of-polynomial-matrices) transfers to these Hilbert-space operators and their Calkin images.

## 5. Dependencies and scope

The positive theorem in §2 applies to arbitrary complex unital Banach algebras satisfying its finite-quotient and commutation hypotheses. Existing theory relates the joint radius to Calkin images and to spectral radii of products. Section 1 bounds the essential norm at each word length using the coefficient constant of a surjective row and elementary compactness. The sorting argument also accommodates scalar commutation factors of unequal modulus. [Shulman and Turovskii, *Formulae for joint spectral radii of sets of operators*](https://doi.org/10.4064/sm149-1-2)

Sections 3–4 concern the specific exterior tower. They use its surviving aligned blocks, its exponent $k=q^{r/2}$, and its slowly varying weight ratios. They do not require the manuscript's assertion that $J_g$ is radical. If that assertion is used, §4 places the radical by an injective continuous representation inside a Calkin algebra. The exact homogeneous norm formula covers the stated initial range and the aligned higher-degree subspaces. At other vectors the proof supplies positivity with a witness-dependent constant. Related work studies creation operators on the Hilbert direct sum of a subproduct system and associated Toeplitz quotients. Here the operator space is the weighted Banach $\ell^1$ sum and §3 supplies the needed lower estimates. [Hartz and Shalit, Definition 1.2](https://arxiv.org/abs/2212.12729) · [Viselter, *Cuntz–Pimsner algebras for subproduct systems*](https://arxiv.org/abs/1107.2812)
