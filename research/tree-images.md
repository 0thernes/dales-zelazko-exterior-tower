# Exact disk spectrum under separating finite matrix evaluations

The affine construction in [Matrix images](matrix-images.md) uses two unitaries and bounds the radius of its disk. Finite binary trees give a different coefficient algebra for which both the disk and every finite-coordinate resolvent norm can be computed exactly. This uses the same submitted exterior tower and the stable nil property of its positive polynomial core. It does not settle the exact radius for the affine unitaries.

## Statement

Let $A_g$ be the tower's weighted algebra, $x_0,x_1$ its letter generators, $H_n$ its stabilized Hilbert fibers, $d_n=\dim H_n$, and $\omega(n)=\exp g(n)$. There exists a unital, residually finite-dimensional and stably finite $C^*$-algebra $C$ with two contractions $s_0,s_1$ for which

$$
T=s_0\otimes x_0+s_1\otimes x_1\in C\widehat\otimes_\pi A_g,\qquad
\sigma(T)=\{\lambda\in\mathbb C:|\lambda|\le1\}.
$$

Every finite-dimensional coefficient representation maps $T$ to a nilpotent element. The explicit tree-coordinate images $T_m$ have **nilpotence index exactly $m+1$**, for every $m\ge0$. The tree-coordinate evaluations jointly separate all elements even after taking the completed projective tensor product with $A_g$. Each evaluation keeps the infinite-dimensional $A_g$ factor. It is the coefficient algebra that acts on a finite matrix space.

## Finite word shifts

Let $\mathcal F_m$ have orthonormal basis $e_w$ for binary words of lengths $0$ through $m$, including the empty word. The operator $s_i^{(m)}$ sends $e_w$ to $e_{iw}$ if $|w|<m$, and to zero otherwise. Put $s_i=(s_i^{(m)})_{m\ge0}$ in the bounded product of these matrix algebras and $C=C^*(1,s_0,s_1)$. The depth-zero Hilbert space is one-dimensional and its two shifts are zero. Evaluation on the coordinates separates $C$. Amplify this embedding to any fixed matrix size. An isometry in the amplified algebra is unitary on every finite coordinate and hence in the product. This proves stable finiteness. These coefficient generators are partial isometries.

For words of equal length $n$, the ranges of the $s_w^{(m)}$ are pairwise orthogonal and their initial projections are the same, onto words of length at most $m-n$ (zero for $n>m$). Thus, for $m\ge n$,

$$
\Big\|\sum_{|w|=n}c_ws_w^{(m)}\Big\|=\Big(\sum_w|c_w|^2\Big)^{1/2}.
$$

The same identity holds in $C$ by taking the supremum over the tree depths. In particular the word space has a Euclidean coefficient norm at every length even though the ambient coefficient algebra has separating finite matrix representations.

## Exact powers and the spectrum

The product along the letters of $w$ equals $P_ne_w$ in $A_g$, where $P_n$ projects onto $H_n$. Expand $T^n=\sum_{|w|=n}s_w\otimes P_n e_w$. For an orthonormal basis $\{h_j\}_{j=1}^{d_n}$ of $H_n$, regroup this sum as

$$
\sum_{j=1}^{d_n}\left(\sum_w\overline{h_j(w)}s_w\right)\otimes h_j .
$$

Each first factor has norm one by the word-shift identity. Each homogeneous second factor has norm $\omega(n)$. This gives the projective upper bound $\omega(n)d_n$, also in every tree of sufficient depth. For the lower bound in such a tree take the contraction $B\mapsto((B e_\varnothing)_w)_{|w|=n}$ and the contraction $a\mapsto\omega(n)a_n$ into the same ambient Euclidean word space. Pair their outputs by the complex bilinear form $(u,v)\mapsto\sum_w u_wv_w$. Evaluating on $T_m^n$ gives $\omega(n)\operatorname{tr}P_n$. The coordinate map from the full tensor algebra is contractive, so

$$
\|T^n\|_\pi=\omega(n)d_n,\qquad
\|T_m^n\|_\pi=
\begin{cases}
\omega(n)d_n,&0\le n\le m,\\
0,&n>m.
\end{cases}
$$

Nonzero fibers give the exact finite indices. The estimates $d_n^{1/n}\to1$ and $\omega(n)^{1/n}\to1$ give $r(T)=1$. For $0<|\lambda|<1$, the degree recursion for a right inverse to $\lambda1-T$ forces its degree-$n$ coefficient to be $\lambda^{-n-1}T^n$, which has unbounded norm. The degree-zero equation precludes an inverse at zero, and closedness gives the boundary circle. Finally any fixed finite matrix representation of the coefficient algebra gives two finite matrices $B_i$. The stable nil theorem applies to $B_0\otimes x_0+B_1\otimes x_1$ in the polynomial algebra, including representations that are not coordinate evaluations. [Growth and stable nil proofs](positive.md)

## Tensor faithfulness and exact resolvents

For any Banach space $E$, the projective tensor of $E$ with a weighted $\ell^1$ sum of Banach spaces is isometric to the weighted $\ell^1$ sum of the projective tensors with those spaces. On an elementary tensor the sum of the norms of its homogeneous components is its elementary tensor norm. Taking sums and then infima yields one inequality. Decompose each of finitely many components into nearly optimal sums of elementary tensors and add them to obtain the reverse inequality. Finite truncations and completion give the assertion in general.

Apply this with $E=C$. A homogeneous component in $C\widehat\otimes_\pi H_n$ has a finite expansion $\sum_j c_j\otimes h_j$ because $H_n$ is finite-dimensional. If every matrix evaluation kills it then every $\rho_m(c_j)$ vanishes, so $c_j=0$. Evaluation commutes with degree projections. Hence an element of the full tensor algebra whose image vanishes in all tree coordinates is zero. This use of finite-dimensional gradings avoids any general presumption that tensoring a Banach embedding preserves injectivity.

For each $\lambda\ne0$, the finite nilpotent resolvent is a sum of distinct homogeneous components. Its projective norm is therefore

$$
\|(\lambda1-T_m)^{-1}\|_\pi
=\sum_{n=0}^m\frac{\omega(n)d_n}{|\lambda|^{n+1}} .
$$

For $|\lambda|>1$ the infinite series converges by the root test and gives the norm of $(\lambda1-T)^{-1}$ by the same isometry. For $0<|\lambda|\le1$ the finite-coordinate norms diverge with $m$, even though each individual coordinate resolvent exists. This explains how the jointly faithful family can send the disk-spectrum element to elements with spectrum $\{0\}$.

## A large resolvent outside the disk

For every admissible printed tower the first 1,024 fibers are full word spaces and $g(n)=n$ in this range. For $0\le m\le1024$, the tree resolvent norm reduces to the geometric sum $|\lambda|^{-1}\sum_{n=0}^{m}(2e/|\lambda|)^n$. At $\lambda=2$ the full tensor is invertible after subtraction from $2I$, yet

$$
\|(2I-T)^{-1}\|_\pi\ \ge\ \|(2I-T_{1024})^{-1}\|_\pi\
=\frac{e^{1025}-1}{2(e-1)}\ >\ \frac{e^{1024}}2\ >10^{444}.
$$

The exact sum uses the specified norm and degree weight. It is a statement about an analytic resolvent. The numbers plotted below are evaluations of the formula. The proof does not allocate the depth-1,024 matrix. [Full initial fibers](computation.md#3-persistent-windows-and-the-lower-bound) · [Plot source](../tools/plot_tree_resolvent.py)

![Base-ten logarithm of the finite-tree resolvent norm versus depth to 1,024 for parameter moduli 1, 2 and 4. At modulus 2 the final ordinate exceeds 444.](../paper/tree-resolvent.png)

## Credit and scope

The exterior tower is the work of faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. Truncated Fock shifts already occur in [Helton et al., *Noncommutative ball maps*, p. 71](https://mathweb.ucsd.edu/~helton/BILLSPAPERSscanned/HKMS09.pdf#page=25). Roch studies a related finite-section construction for Cuntz algebras. [*Spatial discretization of Cuntz algebras*](https://arxiv.org/abs/0811.3072)

The trace and orthogonal-word calculation adapts the [Cuntz tensor calculation](../audit/referee.md#tensor-spectral-consequence) to those truncated creation operators. The result is a paper proof. The existence of spectra that outgrow their finite-section spectra is a classical phenomenon. The specific norm identities, use of a stably nil core, and quantifier over every finite-dimensional coefficient representation identify the statements proved here. No priority or external review claim is made.
