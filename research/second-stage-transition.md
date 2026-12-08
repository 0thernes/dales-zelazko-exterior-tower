# The first change of stage in matrix-pencil nilpotence

Let $x_0,x_1$ be the canonical letters of the complex binary exterior tower. Let $I(d)$ be the maximum nilpotence index of $S=M_0\otimes x_0+M_1\otimes x_1$ over pairs in $M_d(\mathbb C)$. The index is the least positive $n$ with $S^n=0$. Write $B=B_1=8m_1$ for the first packet length, $k=k_1=2^{B/2}$ for the first wedge degree, and $q=k/2$. The first exterior block has length $L_1=kB$. At stage two a packet has length $B_2=r_2 L_1$, where $r_2=8m_2$.

**Theorem.** For every admissible printed tower and every integer $q<d\le k$,

$$
 I(d)=4d B_2-1.
$$

Integer matrices attain the maximum. The set of pairs attaining it is nonempty and Zariski open. The theorem concerns the same graded polynomial identities in each completion that embeds the finite-dimensional fibers injectively. For $d=q$ the first-stage result gives $I(q)=4qB-1$. Thus a one-dimensional increase of the coefficient matrices changes the governing packet length from $B$ to $B_2$. [First-stage theorem](matrix-pencil-indices.md)

## Contents

1. [Word evaluation and the upper bound](#word-evaluation-and-the-upper-bound)
2. [Invertible evaluations with a prescribed endpoint bit](#invertible-evaluations-with-a-prescribed-endpoint-bit)
3. [Evaluation inside a second-stage packet](#evaluation-inside-a-second-stage-packet)
4. [The last surviving power and the size of the jump](#the-last-surviving-power-and-the-size-of-the-jump)

## Word evaluation and the upper bound

Set $V=\mathbb C^2$, $F_1=V^{\otimes B}$, $E_1=\bigwedge^k F_1$, $F_2=E_1^{\otimes r_2}$ and $E_2=\bigwedge^{k_2}F_2$, using antisymmetric tensors for exterior powers. Write $\Phi_n(e_w)=M_{w_1}\cdots M_{w_n}$ on length-$n$ coordinate words. These maps multiply on tensor products. The stabilized fiber $H_n$ is invariant under coordinate conjugation, and the graded quotient is by $H_n^\perp$. Thus $S^n=0$ if and only if $\Phi_n$ kills $H_n$.

The dimension of $E_1$ is $\binom{k^2}{k}\ge k$, and $k_2=(\dim E_1)^{4m_2}\ge 2k\ge2d$ for the printed parameters. Every window of $4dB_2-1$ letters contains at least $4d-1$ whole second-stage packets. If it meets at most two exterior blocks, at least $2d$ consecutive full packets lie in one of them. Otherwise a whole intervening exterior block supplies at least $2d$ packets. A slice in either alignment is alternating on the chosen consecutive slots, and its matrix evaluation vanishes by the degree-$2d$ standard polynomial identity of $M_d$. Linear combinations of slices still vanish, proving $I(d)\le4dB_2-1$. [Amitsur and Levitzki, *Minimal identities for algebras*](https://doi.org/10.2307/2032312)

## Invertible evaluations with a prescribed endpoint bit

For the lower bound we need first-stage exterior vectors whose **entire support** begins with a prescribed bit and whose evaluation is invertible. We also need the corresponding last-bit vectors. They must work for one common matrix pair. There are fewer than $d^2$ raw words of length $B-1$ at $d=k$, so the first-stage argument for arbitrary cropped packet evaluations cannot simply be reused at this intermediate length.

First work at size $q$. Since $q=2^{B/2-1}$, Klep–Špenko's fixed-length spanning theorem supplies real $q\times q$ matrices $A_0,A_1$ whose length-$(B-2)$ words span $M_q(\mathbb R)$. We can take $A_0$ invertible. Indeed a nonzero spanning minor is a polynomial in the matrix entries, and its product with $\det A_0$ is still a nonzero polynomial. Put $v_0=0$, choose $v_1\ne0$ in $\mathbb R^q$, and define an auxiliary pair at size $q+1$ by

$$
 X_i=\begin{pmatrix}A_i&v_i\\0&0\end{pmatrix}.
$$

The span of words of length $B$ starting in 0 and ending in $c$ is exactly the space of matrices

$$
 \begin{pmatrix}A_0 Z A_c&A_0 Z v_c\\0&0\end{pmatrix},
 \qquad Z\in M_q(\mathbb R).
$$

Indeed the middle $B-2$ letters span every $Z$ in their top-left block, and their top-right entries are removed by the final multiplication. The words ending in 0 give all possible top-left blocks with zero top-right column. With $c=1$, the top-right column $A_0Zv_1$ ranges over $\mathbb R^q$. Subtracting top-left blocks already obtained shows that the span of the words starting in 0 is the whole space of matrices with bottom row zero. [Klep and Špenko, *Sweeping words and the length of a generic vector subspace of $M_n(\mathbb F)$*, Theorem 2.2](https://arxiv.org/pdf/1506.03460#page=3)

Let $s_j$ denote the unnormalized degree-$j$ standard alternating polynomial. In this bottom-row-zero space take the $2q=k$ matrices

$$
 E_{11}, E_{12}, E_{22}, E_{23},\ldots,E_{qq}, E_{q,q+1}.
$$

Their alternating product is $E_{1,q+1}$. A nonzero ordering must traverse the directed path and use the loop at each vertex before leaving it. By multilinearity, some **fixed ordered list of $k$ raw words** $w_1,\ldots,w_k$, each of length $B$ and beginning in 0, therefore gives a nonzero value of $f(X_0,X_1)=s_k(w_1(X),\ldots,w_k(X))$. The words are distinct because a repeated argument would give zero. Fix this list once. The resulting two-variable polynomial has integer coefficients. The auxiliary real linear combinations used to find it do not occur in $f$. Enlarging the pair by a zero block preserves its nonzero value for every $d\ge q+1$, since all words have positive degree.

For each such $d$, Lee and Zhou's invertible-value theorem over an infinite field implies that a polynomial which is not an identity on $M_d(\mathbb R)$ has an invertible value there. Thus $\det f(M_0,M_1)$ is a nonzero ordinary polynomial in the entries. This consequence can also be expressed using the universal division algebra of generic matrices. Relabelling $0,1$ gives the same result for a fixed list beginning in 1. Reverse the letters in every packet word to obtain fixed lists ending in 0 and 1: evaluation on the transposed pair transposes the factors, and reversing the order of the $k$ factors in $s_k$ changes only the global sign $(-1)^{k(k-1)/2}$. This yields four nonzero determinant polynomials. [Lee and Zhou, Theorem 2.4](https://doi.org/10.1016/j.laa.2009.07.005) · [Kanel-Belov, Malev and Rowen, statement of the invertible-value implication on p. 2](https://www.ams.org/proc/2012-140-02/S0002-9939-2011-10963-8/S0002-9939-2011-10963-8.pdf#page=2)

Now fix $q<d\le k$. In this interval $2\lceil\log_2 d\rceil=B$, so Klep–Špenko at size $d$ gives a nonzero coordinate minor for length-$B$ spanning. Take the product of this minor, the four determinant polynomials, and $\det M_0\det M_1$. All factors are polynomials with integer coefficients, and their product is nonzero. It is nonzero at an integer point by induction on the number of scalar variables. Choose that common pair $M_0,M_1$. For the following proof all vector spaces and tensor coefficients can be taken over $\mathbb R$; at the chosen integral pair, solvable linear systems with rational entries and right-hand sides also admit rational solutions.

Antisymmetrize the coordinate packets $e_{w_i}$ in each of the four fixed lists. Denote the two resulting vectors with prescribed first bit by $h_0,h_1\in E_1$, and the ones with prescribed final bit by $h'_0,h'_1$. The unnormalized alternating tensors have integer coordinates and their full evaluations are invertible. Crucially, **every summand** of $h_a$ begins in $a$, and every summand of $h'_a$ ends in $a$. Write $h_a=e_a\otimes t_a$, $h'_a=t'_a\otimes e_a$ in the ambient letter spaces. Then $\Phi(t_a)=M_a^{-1}\Phi(h_a)$ and $\Phi(t'_a)=\Phi(h'_a)M_a^{-1}$ are invertible. Below, $\Phi$ with no subscript denotes evaluation in the degree of its argument.

## Evaluation inside a second-stage packet

At this same pair, $\Phi(E_1)=\mathfrak{sl}_d(\mathbb R)$ on real tensors. Indeed, the length-$B$ span makes $\Phi(E_1)$ the linear span of the standard-polynomial values $s_k(Z_1,\ldots,Z_k)$ on arbitrary matrices. Every value has zero trace by cyclicity and the sign of a $k$-cycle, since $k$ is even. This span contains $E_{1,q+1}$ by the path calculation (now embedded in size $d$). It is invariant under conjugation by invertible matrices. Permutations give all off-diagonal matrix units. Conjugating $E_{ij}$ by $I+E_{ji}$ produces $E_{ij}+(E_{jj}-E_{ii})-E_{ji}$, giving the diagonal differences as well.

Products of exactly two traceless matrices linearly span $M_d$. They give $E_{ii}=E_{ij}E_{ji}$ for $j\ne i$, and $E_{ij}$ is a scalar multiple of $H E_{ij}$ for an invertible traceless diagonal matrix $H$. Products of any larger fixed length span $M_d$ too, by appending copies of $H$. Since $r_2-1\ge2$, the map $\Phi$ takes $E_1^{\otimes(r_2-1)}$ onto $M_d$.

It follows that an ordinary second-stage packet $h_0\otimes z\in F_2$ begins with 0 and may have any prescribed full evaluation $A$, by choosing $\Phi(z)=\Phi(h_0)^{-1}A$. A distinguished packet $h_1\otimes z\in F_2$ begins with 1 and may have its evaluation *after cropping that bit* prescribed equal to $I$, by choosing $\Phi(z)=\Phi(t_1)^{-1}$. The reflected construction uses ordinary $z\otimes h'_0$ with prescribed evaluation $A$ and distinguished $z\otimes h'_1$ with cropped evaluation $I$, multiplying the respective inverse factors on the right.

## The last surviving power and the size of the jump

In a left stage-two exterior block choose $2d-1$ ordinary packets with full evaluations
$E_{11},E_{12},E_{22},\ldots,E_{d-1,d},E_{dd}$, in path order, and one distinguished first-bit-1 packet. The ordinary packets are independent because their images are independent. The distinguished vector belongs to the complementary first-bit subspace and is nonzero. Extend the list to $k_2$ independent vectors in $F_2$, possible because $2d\le k_2\le\dim F_2$. Antisymmetrize, then contract the first $k_2-2d$ packet slots against dual vectors selecting exactly the added vectors. On the resulting alternating tensor contract the first bit with $e_1^*$. Only the terms with the distinguished packet first survive. The remaining $2dB_2-1$ letters evaluate to a nonzero scalar multiple of $E_{1d}$ by the path ordering.

At the beginning of the next exterior block take the decreasing path to $E_{d1}$ and the prescribed final-bit packet. Contract the last $k_2-2d$ whole packets against the corresponding duals, then the final bit against $e_1^*$. This leaves $2dB_2-1$ consecutive letters with evaluation a nonzero multiple of $E_{d1}$. The combined $4dB_2-2$ letters form a single window across the common boundary. Every slice of $E_2^{\otimes2}$ persists in the stabilized fiber: the packet $E_2^{\otimes r_3}$ is obtained by contracting a later wedge against suitable packet duals and the contractions can be continued through every higher stage. Further suffix contractions allow two adjacent blocks. Hence this real window in $H_{4dB_2-2}$ evaluates to a nonzero multiple of $E_{1d}E_{d1}=E_{11}$. This gives $S^{4dB_2-2}\ne0$ and proves sharpness. The locus of such pairs is Zariski open because the coordinates of the fixed power are polynomial functions. [Aligned packet persistence](computation.md#3-persistent-windows-and-the-lower-bound)

Combining the two sharp formulas yields

$$
 \frac{I(q+1)}{I(q)}
 =\frac{4(q+1)B_2-1}{4qB-1}
 >\left(1+\frac1q\right)\frac{B_2}{B}
 =\left(1+\frac1q\right)r_2 k .
$$

At the least first-stage multiplier, $k=2^{512}$, $B=1024$, $L_1=2^{522}$, and equation (1) on manuscript page 3 gives $m_2\ge 27 L_1^6 2^{4L_1}$. Substitution gives $r_2 k\ge 27\cdot 2^{3647+2^{524}}$. In particular, the index increases by a factor greater than $2^{2^{524}}$ between two adjacent dimensions. This is a lower bound on the ratio of two proved indices. It does not require instantiating their matrices. The argument above uses full length-$B$ matrix spanning specifically on the range $d\le k$; the [generic division algebra argument](generic-wedge-generation.md) extends the exact index through $d^2\le r_2$. The exterior hierarchy is due to faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. This derivation has a written proof. External review and historical priority remain undetermined. [Submitted tower](https://github.com/lefttosolve2/open-math-agents/pull/227766)
