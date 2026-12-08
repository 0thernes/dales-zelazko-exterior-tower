# A tensor with disk spectrum and nilpotent finite matrix images

Let $A_g$ be the submitted exterior-tower Banach algebra of faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators, with degree-one generators $x_0,x_1$. The coefficient algebra in this note is the full group $C^*$-algebra $C=C^*(BS(1,2))$. Two explicit unitaries $U_0,U_1\in C$ give an element
$$
T=U_0\otimes x_0+U_1\otimes x_1\in C\widehat\otimes_\pi A_g
$$
whose spectrum is a closed disk of radius $R$ with $1\le R\le\sqrt2$. For **every** finite-dimensional representation $\rho:C\to M_d(\mathbb C)$ by *-homomorphisms, the element $(\rho\otimes1)T$ is nilpotent. The coefficient algebra is nuclear, stably finite, and has a separating countable family of finite-dimensional representations. The norm throughout is the Banach projective tensor norm. The strict lower bound $1<R$ for the printed parameters follows from a Haar-average estimate and Parseval's identity. [Endpoint proof](affine-endpoint.md) · [Submitted construction](https://github.com/lefttosolve2/open-math-agents/pull/227766)

## Contents

1. [The finite permutations and the coefficient algebra](#1-the-finite-permutations-and-the-coefficient-algebra)
2. [A lower bound that grows with the matrix size](#2-a-lower-bound-that-grows-with-the-matrix-size)
3. [The disk and its finite images](#3-the-disk-and-its-finite-images)
4. [Relation to the radicality questions](#4-relation-to-the-radicality-questions)

## 1. The finite permutations and the coefficient algebra

For $m\ge2$ put $q_m=2^m-1$ and $X_m=\mathbb Z/q_m\mathbb Z$. Let $D_m$ and $P_m$ be the permutation unitaries on $\ell^2(X_m)$ induced by $a\mapsto2a$ and $a\mapsto a+1$, using the convention $U_f e_a=e_{f(a)}$. Both are permutations since $q_m$ is odd. In the bounded product of these matrix algebras put
$$
D=(D_m)_m,\qquad P=(P_m)_m,\qquad U_0=D,\qquad U_1=PD.
$$
They generate $C^*(D,P)$ because $P=U_1U_0^*$. Their relation $DPD^{-1}=P^2$ gives a surjection from the full group $C^*(G)$, where $G=BS(1,2)=\mathbb Z[1/2]\rtimes\mathbb Z$, onto $C^*(D,P)$. Identify a group element with $a\mapsto2^k a+b$, $b\in\mathbb Z[1/2]$, $k\in\mathbb Z$. Reduction modulo $q_m$ is defined because 2 is invertible in $X_m$. [Pooya and Valette, §2](https://arxiv.org/abs/1604.05607)

This concrete quotient is faithful. The normalized matrix trace of a permutation counts the proportion of points fixed by it. For a nonidentity $g=(b,k)$, clear the fixed powers of two from $(2^k-1)a+b=0$. If $k\ne0$ this gives a congruence $u a+v=0$ with fixed nonzero integer $u$, so there are at most $\gcd(|u|,q_m)\le|u|$ fixed points. For $k=0$ a nontrivial translation has no fixed points for large $m$. Thus the normalized traces converge to the canonical group trace on group elements. Linearity, norm density of the group ring and contractivity of the states extend convergence to $C^*(G)$. The group is solvable, hence amenable, so its full and reduced group algebras coincide and the canonical group trace is faithful. A kernel element $a$ would have zero canonical trace on $a^*a$ by convergence. Therefore $C^*(D,P)\cong C^*(G)$. The amenable group theorem also gives nuclearity. [Amenability and nuclearity, Theorem 4](https://www.unige.ch/~laharpe/articles/21Orleans%3A1995.pdf#page=15)

The coordinate maps $\rho_m$ separate points by construction. The state $\sum_{m\ge2}2^{1-m}\operatorname{tr}_{q_m}\circ\rho_m$ is an explicit faithful tracial state, since all weights are positive and each normalized matrix trace is faithful. The same matrix embeddings after each fixed amplification rule out proper isometries, giving stable finiteness. Residual finite dimensionality and stable finiteness of these group algebras are established results. The argument here specifies one separating family with a convenient decoding of positive words. [Published Lemma 6.1 on $C^*(BS(1,n))$](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/noncomputability-of-ktheory-for-computably-presented-calgebras/4F37881F3F1AC243D51A30BFE51133EC)

## 2. A lower bound that grows with the matrix size

Write $\omega(n)=e^{g(n)}$, $P_n$ for the Hilbert projection onto the stabilized fiber $H_n\subset(\mathbb C^2)^{\otimes n}$, and $d_n=\dim H_n$. In word coordinates the projective-tensor power is
$$
T^n=\sum_{|w|=n}U_w\otimes P_n e_w.
$$
For $w=i_1\cdots i_n$, the permutation $\rho_m(U_w)$ sends $0$ to the residue of $b(w)=\sum_{t=1}^n2^{t-1}i_t$. At $m=n+1$, all $2^n$ values are distinct. The order convention follows by applying the rightmost affine map first.

The map $\Phi_n:M_{q_m}(\mathbb C)\to\mathbb C^{2^n}$ taking $S$ to the coordinates $((S e_0)_{b(w)})_w$ is contractive into Euclidean norm, and sends $\rho_m(U_w)$ to $e_w$. The map $\Psi_n:A_g\to\mathbb C^{2^n}$, $a\mapsto\omega(n)a_n$, is also contractive. Pair their images by the **complex bilinear** form $(v,z)\mapsto\sum_w v_w z_w$, which has norm one by Cauchy–Schwarz. On $T_m^n=((\rho_m\otimes1)T)^n$, this projective-tensor functional takes value $\omega(n)\sum_w(P_ne_w)_w=\omega(n)d_n$. The coordinate *-homomorphism is contractive. The opposite estimate follows from the triangle inequality, $\|U_w\|=1$, and $\sum_w\|P_ne_w\|_2^2=d_n$. Consequently
$$
\omega(n)d_n\le\|T_{n+1}^n\|_\pi\le\|T^n\|_\pi
\le\omega(n)\sqrt{2^n d_n}.
$$
The tower gives $d_n\ge1$, $d_n^{1/n}\to1$ and $\omega(n)^{1/n}\to1$. The spectral radius formula proves $1\le R=r(T)\le\sqrt2$. The two inequalities suffice here; the precise value of $R$ for these unitaries remains undetermined by this proof. [Fiber dimension estimate](positive.md#2-growth-of-the-graded-algebra)

## 3. The disk and its finite images

The [generator-change paper, §6](../papers/generator-changes/generator-changes.pdf) sharpens the interval from §2 to $1\le R<\sqrt2\,\rho<\exp(2^{-523})$ for the printed tower parameters. It reduces the exact value to a one-variable extremum at each exterior stage. The strict upper estimate uses both the projective tensor norm and the Fourier structure of these particular affine permutations.

At the first exterior stage, let $k$ be the exterior degree and $\delta_k$ the negative logarithm of the maximum normalized Fourier-packet Gram determinant. For the printed parameters, $(1-2^{-500})/(2k^2)<\delta_k<1/(2k^2)$. Using this optimum and the same later-stage estimates removes less than a fraction $1/[k(k-1)]$ of $\log(\sqrt2\,\rho)$. That upper estimate alone allows equality at the lower endpoint. A separate proof using all Fourier phases establishes $R>1$. [Strict lower bound](affine-endpoint.md) [First-stage proof and reproducible checks](affine-gram.md)

For $\lambda\ne0$, a solution of $(\lambda1-T)Y=1$ in the completed projective tensor algebra must have $n$-th degree component $Y_n=\lambda^{-n-1}T^n$. This follows from $Y_0=\lambda^{-1}1$ and $\lambda Y_{n+1}=TY_n$. The identities extend from finite sums by continuity of multiplication and the degree projections $1\otimes\pi_n$, each of norm at most one. If $0<|\lambda|<R$ the required components have unbounded norm by the spectral radius formula, whereas $\|Y_n\|\le\|Y\|$. At zero the degree-zero equation is impossible. Closedness gives the boundary, and $|\lambda|>R$ belongs to the resolvent set. This proves the full disk assertion.

For every $d\ge1$ and arbitrary $B_0,B_1\in M_d(\mathbb C)$, the matrix $B_0\otimes x_0+B_1\otimes x_1$ has entries of positive degree one in the algebraic core. By the stable nil result, its power $2L_j$ vanishes for any stage with $k_j>d^2$. Indeed the marker automaton for degree-one entries uses just $d$ states. Alternation of a complete aligned block with more than $d^2$ packet slots annihilates evaluation in $M_d(\mathbb C)$. The matrix product already vanishes in the algebraic core, so it vanishes after Banach completion. Taking $B_i=\rho(U_i)$ proves nilpotence simultaneously for every $d$-dimensional coefficient representation. The statement uses no radicality hypothesis. [Stable nil proof, §3](positive.md#3-nilpotence-of-polynomial-matrices)

The nilpotence indices cannot be uniformly bounded. In coordinate $m$, the estimate in §2 gives $T_m^{m-1}\ne0$. For $\lambda\ne0$, the resolvent of the nilpotent $T_m$ is a finite geometric series. Contractively projecting to degree $m-1$ gives
$$
\|(\lambda1-T_m)^{-1}\|_\pi
\ge|\lambda|^{-m}\omega(m-1)d_{m-1}.
$$
For $0<|\lambda|\le1$ these norms tend to infinity, including the unit circle since $g(n)\to\infty$. Each coordinate spectrum is exactly $\{0\}$.

## 4. Relation to the radicality questions

The companion calculation with two Cuntz isometries gives an exact unit disk by a different upper norm estimate. Here the finite-dimensional coefficient representations separate points of $C$, and every such representation yields a nilpotent tensor image. The arguments use degree-specific bounded maps on the projective tensor products. They require no assumption about injectivity of the completed tensor product of the coordinate embedding. [Cuntz coefficient calculation](../audit/referee.md#tensor-spectral-consequence)

If $J_g$ is radical as proved in the submitted work, these unitaries exhibit $C^*(BS(1,2))$ as a particular nuclear, stably finite, residually finite-dimensional coefficient algebra that fails to preserve radicality under completed Banach projective tensor product with $J_g$. Indeed the degree-zero projection splitting $A_g=\mathbb C1\oplus_1J_g$ embeds $C\widehat\otimes_\pi J_g$ isometrically in the unital tensor algebra. The powers of its element $T$ have radius at least one in this ideal as well. Shul'man asks which factors preserve radicality in his Question 14. This result supplies one named excluded factor. The original construction, classic free-word tensor method, and existing group-algebra properties retain their respective attributions. The tensor example above is a paper deduction with no publication-priority claim. [Shul'man, Questions 13–15](https://doi.org/10.4064/-30-1-313-325) · [Shulman and Turovskii on tensor radicals](https://arxiv.org/abs/1208.4573)
