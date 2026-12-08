# Sharp nilpotence indices for matrix pencils on the exterior tower

Let \(x_0,x_1\) be the degree-one generators of the complex exterior tower. Fix \(d\ge1\), let \(B=8m_1\) be its first packet length, and put \(k=2^{B/2}\). Over all pairs \(M_0,M_1\in M_d(\mathbb C)\), the largest nilpotence index of \(S=M_0\otimes x_0+M_1\otimes x_1\) is **\(4dB-1\) whenever \(2d\le k\)**. The index is the least positive \(n\) with \(S^n=0\). For the minimal tower \(B=1024\), the range is \(1\le d\le2^{511}\), and the largest index at that endpoint is \(2^{523}-1\). These are exact symbolic statements for each fixed matrix size. The finite-dimensional fibers embed in every tower norm completion under study.

## Contents

1. [The universal upper bound](#the-universal-upper-bound)
2. [Two matrices whose fixed-length words span the whole matrix algebra](#two-matrices-whose-fixed-length-words-span-the-whole-matrix-algebra)
3. [A surviving power one degree below the bound](#a-surviving-power-one-degree-below-the-bound)
4. [A small explicit example and scope](#a-small-explicit-example-and-scope)

## The universal upper bound

Write \(V=\mathbb C^2\), \(F=V^{\otimes B}\), \(k=2^{4m_1}\), and \(E_1=\bigwedge^k F\subset F^{\otimes k}\), realized as antisymmetric tensors. Let \(P_n\) be the orthogonal projection onto the stabilized window space \(H_n\subset V^{\otimes n}\). The coefficient of the matrix product along \(w=w_1\cdots w_n\) in \(S^n\) accompanies \(P_n e_w\). Define the linear map \(\Phi_n(e_w)=M_{w_1}\cdots M_{w_n}\). It sends concatenation of tensors to matrix multiplication. Testing \(S^n\) against the coordinates of a vector \(h\in H_n\) yields \(\Phi_n(\overline h)\), using coordinatewise conjugation. The tower is stable under conjugation because all its exterior spaces are built from real bases. Thus \(S^n=0\) exactly when \(\Phi_n\) vanishes on \(H_n\). [Definition of the quotient and the graded fibers](positive.md#1-exterior-blocks-that-survive-stabilization)

Suppose \(2d\le k\). A length-\((4dB-1)\) window contains at least \(4d-1\) complete \(B\)-packets in any alignment. The first full packet starts at most \(B-1\) sites after the window begins. If the window meets at most two exterior blocks, one therefore contains at least \(2d\) consecutive complete packets in the window. If it meets three or more, a whole interior block supplies \(k\ge2d\) such packets.

Fix this alignment. Every stage-one slice is alternating in those \(2d\) slots, since they lie inside one exterior block and none of them was contracted. On these slots \(\Phi_n\) applies \(\Phi_B\) to each packet and multiplies the results. On an alternated elementary tensor this produces the standard polynomial

\[
 s_{2d}(A_1,\ldots,A_{2d})
 =\sum_{\pi\in\mathfrak S_{2d}}\operatorname{sgn}(\pi)
       A_{\pi(1)}\cdots A_{\pi(2d)},\qquad A_i=\Phi_B(v_i).
\]

It vanishes by the Amitsur–Levitzki theorem. Fixing any tensors on the surrounding sites only adds left and right matrix factors. Expanding in elementary tensors proves vanishing for arbitrary correlated surrounding coordinates as well. Sum over alignments and use \(H_n\subset H_n^{[1]}\). This proves \(S^{4dB-1}=0\) for every pair \(M_0,M_1\) whenever \(2d\le k\). [Amitsur and Levitzki, *Minimal identities for algebras*, Proc. Amer. Math. Soc. 1 (1950), 449–463](https://doi.org/10.2307/2032312)

## Two matrices whose fixed-length words span the whole matrix algebra

For \(d\ge2\) and \(B\ge2d\), put \(\ell=B-1\). Index the standard real basis cyclically by \(a=0,\ldots,d-1\) and set

\[
 D e_a=\lambda_a e_a,\quad \lambda_a=2^{2^a},\qquad
 P e_a=e_{a+1\bmod d}.
\]

Use \(M_0=D\), \(M_1=P\). We claim that the image of \(\Phi_\ell\) on real tensors is all of \(M_d(\mathbb R)\).

For fixed \(1\le t<d\), the length-\(\ell\) words \(D^iP^tD^{\ell-t-i}\), \(0\le i<d\), exist since \(\ell\ge2d-1\). Their entries at row \(a+t\bmod d\) and column \(a\) are
\(\lambda_a^{\ell-t}(\lambda_{a+t}/\lambda_a)^i\).
The \(d\) nodes \(\lambda_{a+t}/\lambda_a\) are distinct. In fact the signed differences \(2^b-2^a\) for distinct ordered pairs \(a\ne b\) are distinct. Their sign specifies their orientation, their absolute value's power of two specifies the smaller index, and that absolute value then determines the larger index. The resulting Vandermonde matrix is invertible. Thus these words span all matrices on the \(t\)-th cyclic diagonal.

For the ordinary diagonal use the \(d\) words \(P^i D P^{d-i} D^{\ell-d-1}\), \(0\le i<d\), where \(\ell-d-1\ge0\) even when \(d=2,B=4\). After the common invertible right multiplier is removed, their diagonals are the cyclic rotations of \((\lambda_a)_a\). Its largest component is strictly greater than the sum of the rest, as the entries start at 2 and each next entry is the square of the preceding one. Permuting columns to place the maxima on the main diagonal yields a strictly diagonally dominant matrix. The rotations are linearly independent. This proves the claim on all \(d\) cyclic diagonals. For \(d=1\), take \(D=P=(1)\), for which \(\Phi_\ell\) is onto \(\mathbb R\).

**Full first-stage range.** For \(d\ge2\) with \(2d\le k\), set \(h=\lceil\log_2 d\rceil\). By Klep and Špenko's Theorem 2.2 over the infinite field \(\mathbb R\), there exist \(d^2\) words of degree \(2h\) in two matrices whose flattened coordinate determinant is a nonzero polynomial in the matrix entries. Multiply this polynomial by \(\det M_0\). The product is still nonzero and thus has a nonzero value even on integer matrix pairs (induct on the number of variables). Fix such a pair. Since \(h\le B/2-1\), the length \(\ell=B-1\) is at least \(2h\). Prefixing each spanning word by \(M_0^{\ell-2h}\) preserves spanning, so \(\Phi_\ell\) is onto \(M_d(\mathbb R)\) and \(M_0\) is invertible. The explicit diagonal/shift pair above gives an elementary alternative when \(B\ge2d\). In the argument below write \(D=M_0\) for either choice. [Klep and Špenko, *Sweeping words and the length of a generic vector subspace of* \(M_n(\mathbb F)\), Theorem 2.2](https://arxiv.org/pdf/1506.03460#page=3)

## A surviving power one degree below the bound

The stabilized windows include every contraction of \(E_1^{\otimes2}\). Indeed \(E_1^{\otimes r_2}\) is the stage-two packet space, spanned by persistent aligned contractions of higher wedges. Further suffix contractions recover \(E_1^{\otimes2}\), since \(r_2\ge2\). Contracting additional prefix or suffix coordinates then produces vectors in the stabilized window of the remaining length. [Proof of aligned packet persistence](computation.md#3-persistent-windows-and-the-lower-bound)

Set \(s=2d-1\). In the following matrix-unit lists use indices \(1,\ldots,d\). Take \(A_1,\ldots,A_s\) in the order

\[
 E_{11},E_{12},E_{22},E_{23},\ldots,E_{d-1,d},E_{dd}.
\]

Their alternating product \(s_s(A_1,\ldots,A_s)\) is \(E_{1d}\). A nonzero product using the entire list must traverse the directed path from 1 to \(d\) and use the loop at each vertex before leaving it. Only the displayed ordering does that. The decreasing path from \(d\) to 1 gives another ordered list with alternating product \(E_{d1}\). When \(d=1\) each list consists of \(E_{11}\) alone.

For the left block take \(2d\) packet vectors. The distinguished packet has the form \(e_1\otimes u\) where \(\Phi_{B-1}(u)=I\). The other packets have the form \(e_0\otimes u_i\), with \(\Phi_{B-1}(u_i)=D^{-1}A_i\). The fixed-length span gives real tensors meeting all these requirements. The \(s\) ordinary packets are linearly independent because their images \(A_i\) are distinct matrix units. The distinguished packet has nonzero tail and belongs to the complementary first-bit subspace. Complete this list to a set of \(k\) linearly independent vectors in \(F\), which is possible since \(2d\le k\le\dim F=2^B\).

Antisymmetrize the \(k\) vectors to obtain a vector of \(E_1\). Contract the **first \(k-2d\) whole packets** against fixed distinct dual vectors selecting the added packets. Such functionals exist by independence after extension to a basis of \(F\). What remains is a nonzero scalar times the antisymmetrization of the prescribed \(2d\) packets. Next contract the first bit against \(e_1^*\). This selects exactly the terms placing the distinguished packet first. The remaining \(2dB-1\) consecutive bits evaluate under \(\Phi_{2dB-1}\) to a nonzero scalar multiple of
\(\Phi_{B-1}(u)s_s(A_1,\ldots,A_s)=E_{1d}\).

For the right block use the decreasing list \(A'_i\) and packets \(u'_i\otimes e_0\) with \(\Phi_{B-1}(u'_i)=A'_iD^{-1}\). The distinguished last packet is \(u'\otimes e_1\) with \(\Phi_{B-1}(u')=I\). Place the distinguished packet last in the ordering used to form the exterior tensor. Contract the **last \(k-2d\) whole packets** against the corresponding added dual vectors, then contract the very last bit against \(e_1^*\). The remaining \(2dB-1\) bits evaluate to a nonzero scalar multiple of \(E_{d1}\).

The tensor product of these two slices is a single contiguous window across the boundary of two adjacent exterior blocks. All contracted coordinates are outside the window. By persistence the real witness lies in \(H_{4dB-2}\) and evaluates to a nonzero multiple of \(E_{1d}E_{d1}=E_{11}\). Consequently \(S^{4dB-2}\ne0\). The upper and lower bounds give the exact largest index throughout \(2d\le k\). Since the coordinate entries of that power are polynomials in the entries of the two matrices, attaining the maximal index is a nonempty Zariski-open condition.

## A small explicit example and scope

For a scaled first block with \(B=4,k=4,d=2\), write strings of four bits for packets and take \(D=\operatorname{diag}(2,4)\) and \(P\) the swap. On the left antisymmetrize the ordered list \((1000,0000,0001,0010)\); on the right use \((0000,0010,0100,0001)\). Contract the very first and very last bits to 1. With the unnormalized alternating sum, each of the two 15-bit halves evaluates to \(\operatorname{diag}(1376256,24379392)\). Their product has first diagonal entry \(1894080577536\). Thus degree 30 survives in any tower continuing this scaled block with two-block persistence, and the polynomial identity kills degree 31. The matrices can be checked by evaluating the six signed orderings of the three unmarked packets on each side.

The scalar case agrees with the [periodic-word calculation](computation.md#7-exact-nilpotence-indices-for-first-stage-periodic-words). The matrix lower witness uses linear combinations of raw packet words. For \(2d>k\) the first wedge does not supply \(2d\) alternating slots, and the sharp index outside the stated range remains undetermined here. The exterior construction is due to faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. Historical priority for this application and external mathematical review are open. [Construction and formal submission](https://github.com/lefttosolve2/open-math-agents/pull/227766)
