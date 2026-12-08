# Fixed-length generation by exterior words in generic matrices

In the binary exterior tower let $B=B_1=8m_1$, $k=k_1=2^{B/2}$, $q=k/2$ and $E_1=\bigwedge^k((\mathbb C^2)^{\otimes B})$. Write $r_2=8m_2$, $L_1=kB$, and $B_2=r_2L_1$. For a pair of $d\times d$ matrices let $\Phi(e_{i_1\cdots i_s})=M_{i_1}\cdots M_{i_s}$, extended linearly in each word space. The superscript on a matrix space $W^t$ below means the linear span of all products of **exactly** $t$ factors from $W$.

**Theorem.** For each integer $d>q$ there is a nonempty Zariski-open set of complex pairs on which

$$
       \Phi(E_1^{\otimes t})=M_d(\mathbb C)
       \qquad\text{for every }t\ge d^2-1.
$$

The same open set can require both letter matrices and the four prescribed endpoint-bit exterior evaluations from the preceding note to be invertible. It contains integer pairs. The assertion about generation has no upper bound on $d$ and no dependence on the later stage multipliers.

**Corollary.** Let $I(d)$ be the largest nilpotence index of $M_0\otimes x_0+M_1\otimes x_1$ in the tower, where $x_0,x_1$ are its canonical letters. Throughout the printed second-stage range

$$
             q<d\le\left\lfloor\sqrt{r_2}\right\rfloor,
             \qquad I(d)=4dB_2-1 .
$$

Integer pairs attain this bound. For comparison, $I(d)=4dB-1$ for $1\le d\le q$. The two adjacent dimensions $q$ and $q+1$ already exhibit the change in packet length. The corollary also covers $k+1$ and all succeeding dimensions through the displayed cutoff. [First-stage index formula](matrix-pencil-indices.md) · [The two marked boundary contractions](second-stage-transition.md)

## Contents

1. [Matrix polynomials and the starting dimension](#matrix-polynomials-and-the-starting-dimension)
2. [Generation ascends one matrix dimension](#generation-ascends-one-matrix-dimension)
3. [From arbitrary to fixed product length](#from-arbitrary-to-fixed-product-length)
4. [Specialization and the index bound](#specialization-and-the-index-bound)
5. [A dimension-transfer criterion for fixed matrix polynomials](#a-dimension-transfer-criterion-for-fixed-matrix-polynomials)

## Matrix polynomials and the starting dimension

Use the unnormalized exterior basis. Each signed basis tensor corresponds to the integer matrix polynomial $s_k(w_1,\ldots,w_k)$, where the $w_i$ are distinct binary words of length $B$ and $s_k$ is their alternating sum of ordered products. Denote this finite collection of two-variable polynomials by $\mathcal P$. Each is homogeneous of positive degree $kB$ and vanishes when the letter matrices are both zero.

At size $n_0=q+1$, there is a real pair for which the evaluations of the length-$B$ raw words span $M_{n_0}(\mathbb R)$. Indeed $2\lceil\log_2 n_0\rceil=B$ and the fixed-length spanning theorem applies. At that pair the evaluations of $\mathcal P$ span the traceless matrices. To recall the argument, arbitrary matrix inputs to $s_k$ are available by multilinearity. Its trace vanishes since $k=2q$ is even. The ordered path of $2q$ matrix units $E_{11},E_{12},E_{22},\ldots,E_{qq},E_{q,q+1}$ yields $E_{1,q+1}$ as its only nonzero product. Conjugating gives all off-diagonal units and the diagonal differences. The traceless matrices generate $M_{n_0}$ as a unital algebra, since their products give the missing diagonal units. [Klep–Špenko, Theorem 2.2](https://arxiv.org/pdf/1506.03460#page=3) · [First exterior evaluation](second-stage-transition.md#evaluation-inside-a-second-stage-packet)

Two fixed trace witnesses persist at **every** $d\ge n_0$. At the starting pair products of two traceless matrices can have nonzero trace, for instance $E_{12}E_{21}$. So can products of three, for instance $E_{12}E_{23}E_{31}$; the printed parameters give $n_0\ge3$. Expanding these units in the exterior evaluations shows that some fixed two basis polynomials and some fixed three basis polynomials have products of nonzero trace. This is an existence statement about each of the two lengths. Pad the starting matrices with a zero block to reach dimension $d$. As each exterior polynomial has positive degree, the padded products retain the original traces. Thus both trace polynomials remain nonzero on the pair of generic $d\times d$ matrices.

For each $d$, take two generic matrices $G_0,G_1$ over the rational function field $F_d$ of their $2d^2$ independent entries over $\mathbb Q$. Amitsur's generic division algebra theorem gives the central localization $D_d$ of their generic matrix algebra. It is a division algebra of degree $d$ over its center $K_d$. The chosen embedding splits it:

$$
          D_d\otimes_{K_d}F_d\simeq M_d(F_d).
$$

Indeed the $F_d$-linear span of words in the two generic matrices is the full matrix algebra. One specialization is a diagonal matrix with distinct nonzero entries and a cyclic permutation: diagonal spectral idempotents and powers of the permutation give the matrix units. A finite spanning minor therefore stays nonzero generically. Anything central in $D_d$ commutes with the generic letters and is scalar in $M_d(F_d)$, so $K_d\subset F_d$. The base-change map above is surjective by the spanning assertion; both sides have dimension $d^2$ over $F_d$. [Amitsur's theorem in Derksen–Makam, Theorem 2.5](https://sites.lsa.umich.edu/hderksen/wp-content/uploads/sites/614/2018/05/A.I.a.53.pdf#page=7)

## Generation ascends one matrix dimension

Write $V_d$ for the $K_d$-linear span of the fixed polynomials $\mathcal P(G_0,G_1)$ in $D_d$. We first prove that the unital $K_d$-algebra generated by $V_d$ equals $D_d$ for all $d\ge n_0$. At $n_0$ the real specialization above gives full generation, and a finite word spanning minor transfers it to the generic splitting field, hence to the central division algebra by dimension.

Suppose the assertion holds at size $n\ge n_0$, and let $d=n+1$. Put $A=K_d\langle V_d\rangle\subseteq D_d$. If $A$ is proper, its degree $e$ over its own center $Z$ divides $d$ and satisfies $e\le d/2$. To see this, $A$ is a finite-dimensional domain over $K_d$, hence a division algebra. In characteristic zero $Z/K_d$ is finite separable. Over an algebraic closure of $K_d$, $A$ becomes a product of copies of $M_e$ indexed by the embeddings of $Z$. The inclusion into the split $M_d$ is unital and injective by extension of scalars, and its natural $d$-dimensional module is a direct sum of simple modules, each of dimension $e$. Thus $e\mid d$. If $e=d$, the dimension of $A$ over $K_d$ is $[Z:K_d]d^2\ge d^2$, forcing $A=D_d$. [Structure and splitting of finite central simple algebras](https://stacks.math.columbia.edu/tag/074X)

Amitsur–Levitzki implies $s_{2n-2}$ is an identity on such a proper $A$. In fact $e\le(n+1)/2\le n-1$; on each split matrix factor $s_{2e}$ vanishes, and all higher standard polynomials vanish by expanding along the first factor. Therefore the identity descends to $A$. [Amitsur and Levitzki, *Minimal identities for algebras*](https://doi.org/10.2307/2032312)

But there is a fixed polynomial witness to the contrary. At size $n$, the generated algebra over $F_n$ is $M_n(F_n)$ by induction. The degree-$(2n-2)$ standard polynomial has a nonzero value on this algebra: traverse from 1 to $n$, inserting the loop at each vertex except the last, as in the starting calculation. Express its arguments as finite linear combinations of words in the exterior basis polynomials. By multilinearity some list of words has nonzero alternating value. All selected words can be taken of positive length: an identity-matrix argument in an even standard polynomial gives zero by pairing the alternating signs of its possible positions. Consequently the witness is a fixed two-variable polynomial with integer coefficients, a nonidentity at size $n$. A real or integer point with a nonzero entry exists because that entry is a nonzero scalar polynomial. Pad by a zero block to size $d$. The top-left block still gives the nonzero value, whereas generically its arguments are in $A$. This contradicts the identity just proved for proper $A$. Induction gives $K_d\langle V_d\rangle=D_d$ in every claimed dimension.

## From arbitrary to fixed product length

Fix a dimension in this range and abbreviate $D=D_d$, $K=K_d$, $V=V_d$. Choose a nonzero basis evaluation $X\in V$, which is invertible in $D$. Set $W_0=K1$ and $W_j=V^j$ for $j\ge1$, where products of spaces denote the linear spans of products. Put $U_j=W_j X^{-j}$. Right multiplication by $X$ sends $W_j$ into $W_{j+1}$; thus $U_j\subset U_{j+1}$. Starting with $\dim_K U_0=1$, these spaces have dimension at most $d^2$.

If equality occurs between successive dimensions at $j$, then $W_{j+1}=W_j X$. Multiplying both spaces on the left by $V$ gives $W_{j+2}=W_{j+1}X$ and all later equalities follow. If no such equality has occurred in the first $d^2-1$ steps, the dimension at step $d^2-1$ is already $d^2$. In either case $U_j$ is a fixed space $U$ for every $j\ge d^2-1$.

The stable space is a unital subalgebra normalized by $X$. It contains $1$ by $X^j\in W_j$. For a stable $j$, $XW_j\subseteq W_{j+1}=W_jX$, and finite-dimensionality gives equality, so $X U X^{-1}=U$. Also $W_j W_j=W_{2j}$. Substitution of $W_j=UX^j$ and normalization then give $U U=U$. It is again a finite-dimensional division algebra. Finally $V\subset U X$ because $U_1\subset U$, so $U$ and $X$ together generate $D$.

Let $\sigma$ be conjugation by $X$ on the center $Z(U)$. If $\sigma^a$ is nontrivial for a positive integer $a$, choose $c\in Z(U)$ with $c-\sigma^a(c)\ne0$. Every element of $UX^a$ is then a commutator: for $b\in U$,

$$
 [c,bX^a]=(c-\sigma^a(c))bX^a ,
$$

and the parenthesized central factor is invertible in $U$. Every such element has zero ordinary matrix trace in the splitting representation. Since $V^a\subset U X^a$, the fixed nonzero trace witnesses for $a=2,3$ force $\sigma^2=\sigma^3=\mathrm{id}$ and hence $\sigma=\mathrm{id}$. Each element of $Z(U)$ now commutes with $U$ and $X$, so $Z(U)=K$.

Thus $U$ is central simple over $K$. By Skolem–Noether, the $K$-automorphism of $U$ induced by $X$ is conjugation by some $y\in U^\times$. The element $z=y^{-1}X$ commutes with $U$, and $U$ together with $z$ generates $D$. Consequently $z$ is central in $D$ and belongs to $K$. This puts $X$ in $U$ and gives $U=D$. We have proved $V^j=D$ at every $j\ge d^2-1$. The two trace lengths are needed here to exclude fixed-length spaces that cycle despite unrestricted generation. [Skolem–Noether theorem and its automorphism corollary](https://stacks.math.columbia.edu/tag/074P)

Bounds on the length at which matrix products span the full algebra are classical in the theory of primitive quantum channels. In particular Sanz, Pérez-García, Wolf and Cirac give a dimension-growth estimate for a primitive Kraus space containing an invertible element. Here the two trace witnesses and the division-algebra argument establish fixed-length generation for the specified exterior-word family. [*A quantum version of Wielandt's inequality*, Theorem 1](https://arxiv.org/pdf/0909.5347#page=3)

## Specialization and the index bound

At $t_0=d^2-1$, base change to $F_d$ shows that words of exactly $t_0$ exterior evaluations span $M_d(F_d)$. Select $d^2$ such words with a nonzero coordinate determinant. The minor is an ordinary integer polynomial in the entries of the two letter matrices. The chosen $X$ can be a fixed exterior basis evaluation, whose ordinary determinant is a nonzero polynomial since it is invertible in $D$. The open set defined by the product of the minor and this determinant has the asserted spanning property for all $t\ge t_0$: starting at $M_d$ and appending copies of the invertible $X$ preserves the entire span. Thus one finite list of polynomial conditions works for the whole infinite sequence of lengths at this dimension.

The four marked exterior tensors from the previous note are fixed, integral tensors whose full evaluations each have a nonzero determinant polynomial at every $d>q$. Their construction used size $q+1$, zero-block enlargement and the invertible-value theorem. Its marked-vector conclusion has no upper cutoff on $d$; the earlier use of full *raw* length-$B$ spanning did. Multiply these four determinants, the preceding two factors and $\det M_0\det M_1$. The product is nonzero and has a nonzero value on the integer lattice, by the polynomial identity principle in each scalar variable. Choose that one integer letter pair. [Prescribed endpoint-bit evaluations](second-stage-transition.md#invertible-evaluations-with-a-prescribed-endpoint-bit) · [Lee and Zhou, Theorem 2.4](https://doi.org/10.1016/j.laa.2009.07.005)

For $d^2\le r_2$ we have $r_2-1\ge t_0$, so $E_1^{\otimes(r_2-1)}$ can evaluate to any $d\times d$ matrix at the chosen pair. Also $k_2=(\dim E_1)^{r_2/2}\ge 2^{r_2/2}\ge 2\sqrt{r_2}\ge2d$, since $r_2\ge8$. In each stage-two packet, reserve an initial marked exterior block and use the remaining $r_2-1$ factors for the desired matrix. An initial-bit-0 packet can realize any prescribed full evaluation $A$ by cancelling the invertible marked-block evaluation on its right. An initial-bit-1 packet can be made to evaluate to $I$ after cropping its marked first bit because the full evaluation and $M_1$ are both invertible. The reflected statements hold with a final marked block and the cancellation on the left. These are precisely the inputs to the two-adjacent-wedge proof. It gives a surviving power at $4dB_2-2$, while $2d$ fully observed alternating slots force vanishing at $4dB_2-1$. [Cropped packet construction and upper bound](second-stage-transition.md)

The printed stage rule gives $m_2\ge27L_1^6\,2^{4L_1}$, so $r_2=8m_2\ge216L_1^6\,2^{4L_1}>(k+1)^2$ and the corollary extends beyond $k$. Its scope is a family of exact polynomial identities parameterized by the chosen tower. No claim about the sharp index beyond $\lfloor\sqrt{r_2}\rfloor$ follows from this length bound alone. The exterior tower is due to faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. The results here have written proofs. External review and publication priority remain undetermined. [Submitted exterior construction](https://github.com/lefttosolve2/open-math-agents/pull/227766)

## A dimension-transfer criterion for fixed matrix polynomials

**Corollary.** Fix a finite family of polynomials $p_1,\ldots,p_m\in\mathbb Q\langle X_1,\ldots,X_g\rangle$ with zero constant terms, where $g\ge2$. At a tuple $A$ of square matrices write $W(A)=\operatorname{span}_{\mathbb C}\{p_1(A),\ldots,p_m(A)\}$. Suppose that at some size $n\ge2$ one tuple satisfies $W(A)^s=M_n(\mathbb C)$ for some $s\ge1$. A real tuple with real spanning also suffices. Then for each $d\ge n$ there is a nonempty Zariski-open subset of $M_d(\mathbb C)^g$, defined over $\mathbb Q$ and containing an integer tuple, on which

$$
             W(A)^t=M_d(\mathbb C)\qquad\text{for every }t\ge d^2-1.
$$

Each dimension has its own parameter space. Within that space a single open set and a single choice of integer inputs work at every stated length. The integer inputs may give rational output matrices when the polynomials have rational coefficients.

**Proof.** At the given size, $W(A)^{s+1}=M_n(\mathbb C)$ as well. Indeed $W(A)^{s+1}=M_n(\mathbb C)W(A)$, and an expression for $I$ as a linear combination of length-$s$ products shows that every $C=CI$ belongs to $M_n(\mathbb C)W(A)$ by grouping its last factor. The same argument applies over $\mathbb R$ before complexification. At each length $s$ and $s+1$ some fixed product of the listed polynomials therefore has nonzero trace at the given tuple, since these products span a space containing the identity. A zero-block enlargement of the inputs preserves both trace values in every larger dimension.

Take $g$ generic matrices in place of two, and let $D_d$ be their central division algebra. The same Amitsur theorem applies. The splitting argument still works because the first two generic inputs already span the full matrix algebra by their words. The size-$n$ hypothesis makes some degree-$s$ product minor nonzero in the generic inputs, giving unrestricted generation of $D_n$ over its center. Now apply the [dimension induction](#generation-ascends-one-matrix-dimension) to the fixed collection $\{p_i\}$: at a step $a\to a+1$, a proper division subalgebra of $D_{a+1}$ has degree at most $\lfloor(a+1)/2\rfloor\le a-1$. It would satisfy $s_{2a-2}$, whereas a nonzero value at size $a$ composed from words in the $p_i$ persists in the top-left block at size $a+1$. For $a=2$, the witness is the ordinary commutator evaluated at $E_{11},E_{12}$, so the first possible step is included. Thus the polynomial values generate $D_d$ over its center for every $d\ge n$.

Let $V$ be their central span in $D_d$. Choose a nonzero generic polynomial value $X\in V$; it is invertible in $D_d$. The [fixed-length argument](#from-arbitrary-to-fixed-product-length) gives a stable unital division subalgebra $U$ with $V^t=U X^t$ once $t\ge d^2-1$ and $V\subset U X$. If conjugation by $X$ acts on $Z(U)$ by $\sigma$, any $V^j$ with $\sigma^j\ne\mathrm{id}$ consists entirely of trace-zero elements. The two trace witnesses imply $\sigma^s=\sigma^{s+1}=\mathrm{id}$, hence $\sigma=\mathrm{id}$. Skolem–Noether now gives $U=D_d$ as above. A nonzero spanning minor at $d^2-1$ and the determinant of $X$ are rational polynomials in the entries of the inputs. Their product, with denominators cleared, defines the required open set. It has an integer point, and appending that same invertible $X$ preserves spanning at every later length. This proves the corollary.

**Constant terms and the starting dimension.** The conclusion also holds when constant terms are allowed. For each of the two fixed witness products let $c$ be its scalar value at zero inputs. If $c=0$, zero padding preserves its nonzero trace. If $c\ne0$, zero inputs at the new dimension already give trace $dc\ne0$. The two witnesses may use different evaluations: each test establishes that the corresponding trace polynomial is nonzero at the generic tuple. The dimension induction uses only the top-left block after padding and therefore permits arbitrary constant terms. The condition $n\ge2$ is essential. With two available variables take the single polynomial $p=X_1$. At the $1\times1$ input $X_1=1$, its span is the whole scalar algebra. At every size $d\ge2$ its products of each fixed length span at most a line, for every tuple.

Sanz, Pérez-García, Wolf and Cirac bound the fixed-length spanning index once a matrix space is primitive. Klep and Špenko and, subsequently, Jia and Capel treat generic choices of matrix generators; Jia and Capel obtain logarithmic order for unconstrained generic tuples. In the corollary the output tuple is constrained to be the values of the same finite list of polynomials at each dimension. The hypothesis is one exact-length spanning evaluation at one size. A targeted literature search established these related results but did not establish priority for the dimension-transfer formulation. [Sanz et al., Theorem 1](https://arxiv.org/pdf/0909.5347#page=3) · [Klep and Špenko](https://arxiv.org/abs/1506.03460) · [Jia and Capel, *A generic quantum Wielandt's inequality*](https://doi.org/10.22331/q-2024-05-02-1331)
