# A one-bit contraction and the sharp second-stage pencil index

Let $B=B_1$ be the first packet length, $k=k_1=2^{B/2}$, $L_1=kB$, and $r=r_2$. A second-stage packet has $B_2=rL_1$ raw bits. For the exterior tower, let $I(d)$ be the largest nilpotence index of $M_0\otimes x_0+M_1\otimes x_1$ over pairs of complex $d\times d$ matrices. Then
$$
                 I(d)=4dB_2-1,\qquad k/2<d\le k.
$$
A pair whose length-$B$ words span $M_d$ and whose two matrices are invertible attains this index. This note gives a paper proof. It uses a rank-one test to show that cropping a single raw bit can recover a nonzero matrix from a packet with zero full evaluation.

## Contents

1. [A row identity for alternating products](#a-row-identity-for-alternating-products)
2. [Evaluation of a second-stage packet](#evaluation-of-a-second-stage-packet)
3. [Cropping a packet in the kernel](#cropping-a-packet-in-the-kernel)
4. [The sharp upper and lower bounds](#the-sharp-upper-and-lower-bounds)

## A row identity for alternating products

Write $s_j(Y_1,\ldots,Y_j)=\sum_\sigma\operatorname{sgn}(\sigma)Y_{\sigma(1)}\cdots Y_{\sigma(j)}$. On $M_h$, this polynomial has a nonzero value for every $1\le j<2h$. For $j=2m-1$ use the matrix units $E_{11},E_{12},E_{22},E_{23},\ldots,E_{mm}$. For $j=2m$ append $E_{m,m+1}$. In each case exactly the displayed ordering yields a nonzero product, as the path visits successive vertices and must use each loop before leaving its vertex. Conjugating the arguments conjugates the value. The column spaces of all the values therefore span the entire column space whenever $j<2h$.

**Lemma.** Let $2\le k\le 2d-2$ and let $g:M_d(\mathbb C)\to(\mathbb C^d)^*$ be linear. If
$$
 \sum_{\sigma\in\mathfrak S_k}\operatorname{sgn}(\sigma)
     g(Y_{\sigma(1)})Y_{\sigma(2)}\cdots Y_{\sigma(k)}=0
$$
for every $k$-tuple, then $g=0$.

*Proof.* Fix $A=u\ell$ with $u$ a column and $\ell\ne0$ a row. Put $W=\ker\ell$ and choose a projection $P$ onto $W$. Take as arguments $A,S_1,\ldots,S_{k-1}$ with the $S_j$ any endomorphisms of $W$, extended by zero on the chosen complement. Right-multiply the identity by $P$. If $A$ occurs anywhere after the first position, it is followed by an $S_j$ or by $P$. Both products are zero since $A$ kills $W$. The surviving terms give $g(A)s_{k-1}(S_1,\ldots,S_{k-1})P=0$. Now $k-1<2(d-1)$, so the column-span observation in dimension $d-1$ gives $g(A)|_W=0$. Thus $g(u\ell)$ is proportional to $\ell$.

For fixed $u$, the linear map $\ell\mapsto g(u\ell)$ preserves every one-dimensional row subspace. Applying it to the sum of two independent rows shows that it multiplies both rows by the same scalar. This scalar depends linearly on $u$, as one sees by fixing a nonzero $\ell$. Hence $g(Y)=vY$ for some fixed row $v$, first on rank-one matrices and then on their span. The assumed identity becomes $v s_k(Y_1,\ldots,Y_k)=0$, and the column-span observation in dimension $d$ gives $v=0$. $\square$

The same test applies to a surjection $a:F\to M_d$ from a vector space. If a row-valued linear map $b:F\to(\mathbb C^d)^*$ satisfies the displayed alternating identity with $b$ in the first position and $a$ in the others, insert $p\in\ker a$. Only terms with $p$ first survive. The column spaces of $s_{k-1}$ on $M_d$ span $\mathbb C^d$, so $b(p)=0$. Hence $b$ descends through $a$, and the lemma gives $b=0$.

## Evaluation of a second-stage packet

For $V=\mathbb C^2$, let $\Phi_n:V^{\otimes n}\to M_d$ send each binary word to the corresponding product of $M_0,M_1$. Evaluation respects concatenation. For $d\le k$, the length-$B$ words span $M_d$ for a nonempty open set of pairs. Indeed, Klep and Špenko supply a nonzero spanning determinant for words of length $2\lceil\log_2 d\rceil\le B$. Multiply this determinant by $\det(M_0)\det(M_1)$, choose a pair where the product is nonzero, and pad by the requisite power of $M_0$. The determinant conditions can be satisfied over the reals. Fix any such pair. [Klep and Špenko, Theorem 2.2](https://arxiv.org/pdf/1506.03460#page=2)

Set $F=V^{\otimes B}$, $E=\bigwedge^k F\subset F^{\otimes k}$, $G=E^{\otimes r}$, and $a=\Phi_B$. Write $A_E=\Phi_{L_1}|_E$ and $A_G=\Phi_{B_2}|_G$. The image $A_E(E)$ is precisely the trace-zero matrices. It is the linear span of all $s_k$ values on $M_d$ by surjectivity of $a$. Cyclically permuting the $k$ factors reverses sign, since $k$ is even, so their alternator has trace zero. Conversely the even matrix-unit path above gives $E_{1,k/2+1}$, since $k/2<d$. Its conjugates span all trace-zero matrices. Permutations give all off-diagonal units, and conjugating one such unit by $I+E_{ji}$ also gives the diagonal differences after subtracting the off-diagonal terms.

Products of two trace-zero matrices linearly span $M_d$. For diagonal units use $E_{ij}E_{ji}$, $i\ne j$. For an off-diagonal unit multiply it by the invertible trace-zero diagonal matrix $H=\operatorname{diag}(1,\ldots,1,1-d)$, then rescale. Right multiplication by $H$ proves the same spanning statement at every length at least two. Thus $A_G$ is onto and the last $r-1$ first-stage blocks already evaluate onto $M_d$, since $r-1\ge2$.

## Cropping a packet in the kernel

Let $T_i$ on a tensor of raw bits mean contraction of its first bit by $e_i^*$ followed by evaluation of all remaining bits. Use $T_i^F,T_i^E,T_i^G$ for the restrictions to the three packet spaces above.

**Proposition.** For $i=0,1$ there exists $p\in\ker A_G$ with $T_i^G(p)\ne0$. The same assertion holds for contraction of the last bit.

*Proof.* Suppose $T_i^G$ vanishes on $\ker A_G$. It factors as $L\circ A_G$ for a linear map $L:M_d\to M_d$. Evaluating the final $r-1$ first-stage blocks gives, for every $z\in E$ and $X\in M_d$,
$$
                   L(A_E(z)X)=T_i^E(z)X .
$$
Choose $z_0$ with $A_E(z_0)=H$. As $X$ varies this shows $L(Y)=K Y$ for $K=T_i^E(z_0)H^{-1}$. Setting $X=I$ in the displayed formula gives $T_i^E=K A_E$.

Apply this relation to antisymmetrized $k$-tuples of first-stage packets. For each row of the map $p\mapsto T_i^F(p)-K a(p)$, it is exactly the alternating identity over the surjection $a:F\to M_d$ from the first section. Since $k$ is even and $k<2d$, we have $k\le2d-2$. The lemma gives $T_i^F=K a$. Evaluating this on a packet with first bit $b$ and a tail of $B-1$ zeros yields
$$
    \delta_{ib}M_0^{B-1}=K M_b M_0^{B-1},\qquad b=0,1 .
$$
Both $M_b$ and the tail matrix are invertible. The equation with $b\ne i$ forces $K=0$, and the one with $b=i$ then fails.

For a last-bit contraction, reverse the order of every raw bit and transpose each matrix in the pair. Reversal preserves $E$ because it reverses the order of the $k$ packets and acts by the same invertible reversal on the interior of each packet. It also preserves $G=E^{\otimes r}$. Evaluation after reversal and transposition is the transpose of ordinary evaluation. The transposed pair satisfies the same length-$B$ spanning and invertibility hypotheses. Its first-bit result gives the required last-bit result for the original pair. $\square$

## The sharp upper and lower bounds

The second-stage wedge $E_2=\bigwedge^{k_2}G$ has $k_2\ge2d$ slots in the stated range. Indeed $\dim E=\binom{k^2}{k}\ge k^2\ge2k$ and $k_2=(\dim E)^{4m_2}$. Any interval of $4dB_2-1$ raw bits contains at least $4d-1$ full second-stage packets. If it intersects at most two second-stage blocks, one contains $2d$ consecutive full packets. If it meets three or more, a whole interior block contains them. In every alignment the slice is alternating in those $2d$ slots. Evaluating gives zero there by Amitsur–Levitzki. This proves the universal upper bound on the stabilized fiber. [First-stage alignment and evaluation argument](matrix-pencil-indices.md#the-universal-upper-bound) · [Amitsur and Levitzki](https://doi.org/10.2307/2032312)

For the lower bound use the proposition to choose a left packet $p\in\ker A_G$ whose first-bit contraction gives $C\ne0$ and a right packet $q\in\ker A_G$ whose last-bit contraction gives $D\ne0$. Select indices $a,c$ with $C e_a\ne0$ and $e_c^*D\ne0$. Choose $b$ distinct from both, possible since the second-stage range has $d\ge3$. Relabeling the length-$(2d-1)$ path through all $d$ vertices gives an alternating product $E_{ab}$ in one list and $E_{bc}$ in another. The connecting product
$$
                C E_{ab}E_{bc}D=(C e_a)(e_c^*D)
$$
is nonzero, including when $a=c$.

Lift the $2d-1$ matrix units in the first list to packets in $G$ using $A_G$. Their full evaluations are independent. Adjoining $p$ preserves independence because $p\ne0$ and $A_G(p)=0$. Extend to $k_2$ independent vectors in $G$, antisymmetrize, and contract the first $k_2-2d$ whole packets using coordinate functionals dual to the added vectors. The residual tensor is a nonzero scalar multiple of the alternator on the selected $2d$ packets. Contract its very first raw bit. Every summand placing $p$ outside the first slot has the zero factor $A_G(p)$. The surviving terms evaluate to a nonzero scalar multiple of $C E_{ab}$. On the right, freeze the final $k_2-2d$ packets instead, use the second list and $q$, and contract the last raw bit. The result evaluates to a nonzero scalar multiple of $E_{bc}D$.

The two retained segments meet at the common boundary of adjacent $E_2$ blocks. Each has length $2dB_2-1$, and all contracted sites lie outside their union. The aligned packet persistence argument places $E_2^{\otimes r_3}$ in the span of aligned persistent slices. Since $r_3\ge2$, further suffix contractions give $E_2^{\otimes 2}$; prefix and suffix contractions then give the constructed vector in $H_{4dB_2-2}$. Its evaluation is nonzero by the connecting product. Coordinate conjugation preserves the stabilized fiber, so nonzero evaluation is equivalent to a nonzero power in the graded quotient. This proves the matching lower bound in every tower norm completion under study. [Persistent window argument](computation.md#3-persistent-windows-and-the-lower-bound) · [Evaluation on stabilized windows](matrix-pencil-indices.md#the-universal-upper-bound)
