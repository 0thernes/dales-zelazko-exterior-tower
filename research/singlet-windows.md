# Exact coordinate projections for binary singlet windows

The finite verifier in this repository takes overlapping windows of a tensor product of two-letter singlets. The boundary cuts leave two possible alignments. This note calculates every coordinate of the diagonal of the orthogonal projection onto their sum, for every word length. The calculation gives a closed-form test of the independently implemented Python and Rust verifiers.

## The window space

Let $V=\mathbb C^2$ have orthonormal basis $e_0,e_1$, and put $s=(e_0\otimes e_1-e_1\otimes e_0)/\sqrt2$. For $n=2k$, let $U=\mathbb C s^{\otimes k}$ and $T=V\otimes \mathbb C s^{\otimes(k-1)}\otimes V$. For $n=2k+1$, let $U=\mathbb C s^{\otimes k}\otimes V$ and $T=V\otimes\mathbb C s^{\otimes k}$. Set $H_n=U+T$ and write $P_n$ for its orthogonal projector. These two spaces span exactly the aligned singlet windows. A cut through a singlet supplies the entire one-letter edge space because contracting either leg ranges over $V$.

A word $w$ is **compatible** with an alignment when every pair constrained by a singlet consists of two different bits. Write $p_n(w)=\|P_n e_w\|^2$ and $p_n^*=\max_w p_n(w)$. For $n=1,2$ the whole word space is present and all diagonal entries equal one.

The two singlet alignments and their free boundary spins also describe the finite-chain ground spaces for the open-chain sum of three-site spin-$3/2$ projectors in the Majumdar–Ghosh model. Affleck, Kennedy, Lieb and Tasaki give these states in §5.1, equations (5.4)–(5.5), and study their overlaps. This supplies historical context for the window spaces and their dimensions. [Valence Bond Ground States in Isotropic Quantum Antiferromagnets](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-115/issue-3/Valence-bond-ground-states-in-isotropic-quantum-antiferromagnets/cmp/1104161001.full)

## Odd lengths

For $n=2k+1$, $k\ge1$, put $h=2^{-k}$. The orthonormal bases $u_a=s^{\otimes k}\otimes e_a$ and $v_b=e_b\otimes s^{\otimes k}$, with $a,b\in\{0,1\}$, have cross inner products zero for $a\ne b$. Their supports intersect only on words alternating in every position, and the first and last bits of an alternating word of odd length agree. For $a=b$ there is exactly one common word, so $|\langle u_a,v_a\rangle|=h$. Change the sign of $v_a$ to make this inner product positive. Then on the common word the two nonzero coordinates have the same sign. The two resulting two-dimensional spans are orthogonal.

On either span the Gram matrix has diagonal entries one and off-diagonal entries $h$. Its inverse is $(1-h^2)^{-1}\left(\begin{smallmatrix}1&-h\\-h&1\end{smallmatrix}\right)$. Each nonzero coordinate of a basis vector has modulus $\sqrt h$. Substitution in the Gram projection formula gives

| Word compatibility | $p_n(w)$ |
|---|---|
| Both alignments | $2h/(1+h)$ |
| Exactly one alignment | $h/(1-h^2)$ |
| Neither | $0$ |

Since $h\le1/2$, the first row is maximal, with ties possible at $k=1$. An alternating word realizes it. Thus $p_{2k+1}^*=2/(2^k+1)$.

## Even lengths

For $n=2k$, $k\ge2$, put $h=2^{1-k}$, $u=s^{\otimes k}$ and $v_{ab}=e_a\otimes s^{\otimes(k-1)}\otimes e_b$. The four $v_{ab}$ are orthonormal. Denote their span's projector by $Q$. The unique fully alternating word starting in $a$ ends in $1-a$. It is the only common coordinate of $u$ and $v_{a,1-a}$. Therefore $|\langle u,v_{a,1-a}\rangle|=h/\sqrt2$, while $\langle u,v_{a,a}\rangle=0$. This yields $\|Qu\|^2=h^2$.

The window projector adds the unit direction of $(1-Q)u$ to $Q$. Coordinates of $u$ on its support have modulus $\sqrt{h/2}$. For every $T$-compatible word, $\|Qe_w\|^2=h$. Its coordinate in $Qu$ has modulus $h\sqrt{h/2}$ if its endpoints differ and is zero if they agree. On either common alternating word this coordinate equals $h$ times the coordinate in $u$, including its sign, because the inner product defining it has just that one term. Evaluating

$$
p_n(w)=\|Qe_w\|^2+\frac{|\langle e_w,(1-Q)u\rangle|^2}{1-h^2}
$$

gives the complete diagonal.

| Word compatibility | $p_n(w)$ |
|---|---|
| Both alignments | $h+(h/2)(1-h)/(1+h)$ |
| Only $U$ | $(h/2)/(1-h^2)$ |
| Only $T$, different endpoints | $h+(h/2)h^2/(1-h^2)$ |
| Only $T$, equal endpoints | $h$ |
| Neither | $0$ |

The first row dominates the third because $(1-h)^2\ge h^2$, and the second is at most $h$ because $h\le1/2$. Alternating words realize the maximum. Including the directly checked $k=1$ case, this gives

$$
p_{2k}^*=\frac{3\cdot2^{k-1}+1}{2^k(2^{k-1}+1)}.
$$

## Consequences and scope

Both parity formulas give $\lim_{n\to\infty}(p_n^*)^{1/(2n)}=2^{-1/4}$. In the unweighted graded singlet-window quotient, products of the two letter generators are $P_n e_w$. Their joint spectral radius is therefore exactly $2^{-1/4}$. Further stages of an exterior tower can shrink its window spaces. This calculation concerns the two-alignment singlet model alone. We obtained these formulas to validate the repository's finite-model computation. Their historical priority has not been established.

Run `python tools/singlet_check.py` from the project root to compare the formulas word by word with exact rational Gram orthogonalization and to compare the maxima with the saved census. For the independent determinant computation, run `python tools/verify.py --rust`. [Analytical oracle](../tools/singlet_check.py) · [Archived census](../evidence/finite-models.json)
