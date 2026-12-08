# The Hilbert joint radius of the growing exterior tower

The Dales–Żelazko counterexample manuscript constructs a graded algebra from exterior powers of binary word spaces. Its Corollary 1.2 claims radius one in an unweighted quotient norm. For the Hilbert quotient on p. 4, the exact answer depends on the stage parameters. This note derives a convergent product and an effective error bound for that norm and its weighted completion. The construction is due to faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. The argument here is a paper proof with separate finite arithmetic checks. Historical priority of the radius calculation is undetermined. [Manuscript and formal submission](https://github.com/lefttosolve2/open-math-agents/pull/227766)

## Contents

1. Objects and result
2. Resolving overlapping alignments
3. Persistent windows and the lower bound
4. Collision probabilities and a certified interval
5. Reproduction and scope
6. Exact finite-window model for every alphabet size
7. Exact nilpotence indices for first-stage periodic words

## 1. Objects and result

Put $V=\mathbb C^2$, with its orthonormal binary basis. At stage zero set $E_0=V$, $q_0=2$, $L_0=1$. For a stage $j\ge1$ the manuscript chooses a multiplier $m_j$ satisfying its inequality (1) and defines

$$
r_j=8m_j,\qquad k_j=q_{j-1}^{4m_j},\qquad B_j=r_jL_{j-1},
\qquad L_j=k_jB_j,\qquad
E_j=\bigwedge^{k_j}\!\big(E_{j-1}^{\otimes r_j}\big)
\subset V^{\otimes L_j}.
$$

The packet space inside the wedge has dimension $k_j^2$, so $q_j=\dim E_j=\binom{k_j^2}{k_j}$. Write $H_n(E)$ for the span of length-$n$ contiguous slices of aligned powers of a block subspace $E$, allowing arbitrary prefix and suffix contractions. Write $H_n=\bigcap_j H_n(E_j)$, with orthogonal projector $P_n$. Window splitting gives $H_{a+b}\subset H_a\otimes H_b$. Thus

$$
b_n=\max_{|w|=n}\|P_n e_w\|,\qquad b_{n+m}\le b_n b_m.
$$

In the graded quotient the product of the coordinate generators along $w$ equals $P_ne_w$. Consequently their Hilbert-fiber joint radius is $\rho=\lim_n b_n^{1/n}$. In the weighted algebra the maximum norm is $e^{g(n)}b_n$. Since $g(n)/n\to0$, it gives the same $\rho$.

**Theorem.** For every admissible choice of the manuscript's multipliers,

$$
\boxed{\displaystyle
\rho=\prod_{j\ge1}(k_j!)^{-1/(2L_j)}
=\frac{1}{\sqrt2}\exp\left(\frac12\sum_{j\ge1}
       \frac{c(k_j)}{L_j}\right),\qquad
c(k)=-\log\left(\frac{(k^2)_k}{(k^2)^k}\right).}
$$

Here $(x)_k=x(x-1)\cdots(x-k+1)$. In particular $2^{-1/2}<\rho<1$. The computation uses the exterior fibers and the sublinear weight. The proof of radicality is a separate result of the submitted manuscript.

## 2. Resolving overlapping alignments

**Phase lemma.** Let $K_1,\ldots,K_p$ be subspaces of a finite-dimensional Hilbert space $U$. Let $v_1,\ldots,v_t$ be unit vectors, and suppose $\|P_{K_i}v_h\|\le\beta$ for every $i,h$, with $0<\beta\le1$. For $W=\sum_i K_i^{\otimes t}$,

$$
\|P_W(v_1\otimes\cdots\otimes v_t)\|^2
\le\sum_{f=0}^{\min(p-1,t)}\binom tf\beta^{2(t-f)}.
$$

To prove it, start at $i=1$. At site $h$, decompose the site by the complementary orthogonal projectors $P_{K_i}$ and $I-P_{K_i}$. On the first outcome retain $i$. On the second advance to $i+1$. After the $p$-th advance discard that branch and leave the remaining sites unrestricted. Continue all other branches through site $t$. The leaves are tensor products of orthogonal projectors on distinct sites, using identity on untested sites. Their sum is the identity. Two distinct leaves have orthogonal ranges because their first differing outcome used complementary projectors on the same site.

Each discarded leaf contains a factor $I-P_{K_i}$ on some site for every $i$. It therefore annihilates $K_i^{\otimes t}$ for every $i$, including vectors entangled across its sites. The orthogonal sum of the surviving leaves contains $W$ in its range. On the product input a particular leaf with $f<p$ advances has squared norm at most $\beta^{2(t-f)}$ by factorization over the tested sites. There are $\binom tf$ such words of outcomes. This proves the bound. Directly taking the largest individual phase projection can underestimate the projection onto their sum.

**Fixed-block consequence.** Let $0\ne E\subset V^{\otimes L}$ and $a=\max_{|w|=L}\|P_Ee_w\|$. The Hilbert word radius of the full window system $H_n(E)$ equals $a^{1/L}$.

For the upper bound choose $Q\ge2$ and a word of length $tQL$. Split it into $t$ units of length $QL$. A window starting in phase $i$ modulo $L$ has at least $Q-1$ complete $E$-blocks inside each unit. For that phase let $K_i$ be the tensor product of one $E$ factor for every complete block in a unit and unrestricted letter spaces at its partial boundaries. Allowing unrestricted boundaries also permits arbitrary correlations across units. The entire fixed-phase window belongs to $K_i^{\otimes t}$: in an aligned power every complete block is supported in $E$, a property preserved by contracting the external coordinates. All $L$ phases therefore lie in the sum used by the lemma. Each coordinate basis vector of one unit has projection onto each $K_i$ of norm at most $a^{Q-1}$.

For fixed $Q,L$, applying the lemma and taking $1/(2tQL)$-th powers bounds the limiting word radius by $a^{(Q-1)/(QL)}$. The sum has at most $L$ terms, growing only polynomially in $t$ after extracting $(a^{Q-1})^{2t}$. The limit over all lengths exists by window splitting and submultiplicativity, so the lengths $tQL$ suffice. Sending $Q\to\infty$ proves the upper bound. For the lower bound $E^{\otimes t}\subset H_{tL}(E)$. Repeating a maximizing coordinate word $t$ times gives a projection onto $E^{\otimes t}$ of norm $a^t$, proving equality.

## 3. Persistent windows and the lower bound

**Prefix survival.** If $F_j=E_j^{\otimes r_{j+1}}$, every vector of $F_j$ belongs to the span of initial packet slices of $E_{j+1}$. Indeed, extend an arbitrary basis vector of $F_j$ to a list of $k_{j+1}$ distinct basis vectors. In their alternating tensor, contract all but the first packet against the ordered duals of the remaining list. Only one permutation survives, producing the chosen vector up to a nonzero scalar. The map taking the span of prefix slices respects inclusions. Further suffix contraction gives all of $E_j$ in the span of initial $L_j$-slices of $E_{j+1}$. Composing suffix contractions shows that $E_j$ persists as prefix slices of every later $E_i$. The same argument propagates $F_j$ into every $E_i$ with $i>j$. Contractions on a block subspace extend to the full ambient word space. Earlier stages contain $E_j$ in aligned tensor powers. In particular $E_j\subset H_{L_j}$.

An effective version is

$$
H_n=H_n(E_j)\qquad (1\le n\le (r_{j+1}-1)L_j+1).
$$

For any starting phase $s\in\{0,\ldots,L_j-1\}$ one has $s+n\le r_{j+1}L_j$. A stage-$j$ slice of that phase fits in $F_j$: first contract any whole blocks outside the window, then pad a shorter aligned block string to $r_{j+1}$ blocks and contract the padding. It therefore belongs to every later window space by persistence of $F_j$. Nesting supplies the reverse inclusion. In particular the first $8m_1$ positive-degree stabilized fibers are full binary word spaces.

**Exterior recurrence.** Set $a_j=\max_{|w|=L_j}\|P_{E_j}e_w\|$. Initially the orthonormal basis of $E_0$ consists of single coordinate words. Inductively choose a real orthonormal basis of $E_{j-1}$ with disjoint word supports, every nonzero entry having common magnitude $a_{j-1}$. Packet basis vectors have disjoint supports and nonzero magnitude $a_{j-1}^{r_j}$. Wedge an increasing list of $k_j$ distinct packets and normalize the alternating sum by $1/\sqrt{k_j!}$. Distinct lists have disjoint word supports. For a fixed list the different permutations have disjoint supports because one reads off the ordered labels from the disjoint packet supports. The resulting vectors form an orthonormal basis of $E_j$ with common nonzero magnitude

$$
a_j=\frac{a_{j-1}^{r_j k_j}}{\sqrt{k_j!}},\qquad a_0=1.
$$

A coordinate word has either zero projection or a projection of norm exactly this magnitude, since it belongs to at most one basis support. The sequence $u_j=a_j^{1/L_j}$ decreases, with
$\log u_j=-\tfrac12\sum_{i=1}^j\log(k_i!)/L_i$.

As $H_n\subset H_n(E_j)$, the fixed-block consequence yields $\rho\le u_j$ for every $j$. Prefix survival gives $b_{L_j}\ge a_j$. Since $L_j\to\infty$, submultiplicativity yields $b_{L_j}^{1/L_j}\to\rho$. Hence $\rho=\lim_j u_j$. Also $u_1<1$. Positivity and the strict lower endpoint follow below.

## 4. Collision probabilities and a certified interval

Set $h_j=\log(q_j)/L_j$. The elementary bound $q_j\le(e k_j)^{k_j}$ gives
$0\le h_j\le h_{j-1}/2+1/B_j$. Since $0\le h_j\le\log 2$ and $B_j\to\infty$, taking the upper limit gives $h_j\to0$. The identity
$q_j\,k_j!=(k_j^2)_{k_j}$ gives the exact telescoping relation

$$
\frac{\log(k_j!)}{L_j}=h_{j-1}-h_j-\frac{c(k_j)}{L_j}.
$$

This proves the second formula for $\rho$. Since $c(k)>0$ for $k\ge2$, $\rho>2^{-1/2}$. Writing $c(k)=\sum_{i=0}^{k-1}-\log(1-i/k^2)$ and using $x\le-\log(1-x)\le x/(1-x)$ gives

$$
\frac{k-1}{2k}\le c(k)
\le \frac{k(k-1)}{2(k^2-k+1)}<\frac12.
$$

Every subsequent block length at least doubles. Thus after stage $j$ the remaining contribution to $\log(\sqrt2\,\rho)$ is positive and bounded above by $1/(2L_{j+1})$. In particular for the manuscript's $m_1\ge128$,

$$
0<\log(\sqrt2\,\rho)<1/(2L_1)\le 2^{-523}.
$$

**Numerical example with exact rounding.** Choose the least first-stage multiplier permitted by the PDF, $m_1=128$. Then $k_1=2^{512}$, $L_1=2^{522}$. This specifies an example within the manuscript's family. All admissible continuations obey

$$
\frac{12297829382473034410}{2^{64}}
\le k_1\big[1-4L_1\log(\sqrt2\,\rho)\big]
\le\frac{12297829382473034411}{2^{64}} .
$$

Thus the logarithmic excess is nearly $2^{-524}$. The two numbers in the displayed interval for the rescaled residual are adjacent dyadic grid points. Evaluating the radius in ordinary double precision would lose the excess.

The verifier uses $p$ Taylor terms for each $-\log(1-x)$. The remainder lies between zero and $x^{p+1}/((p+1)(1-x_{\max}))$. It sums integer powers $i^r$ by telescoping $(i+1)^{r+1}-i^{r+1}$, so the work needs no enumeration of $2^{512}$ labels. The stage bounds imply $L_2\ge 2^{L_1}$ since $m_2\ge L_1$, and $L_j$ at least doubles thereafter. The verifier checks $L_1\ge(p+2)\operatorname{bitlength}(L_1)$, giving $L_2\ge L_1^{p+2}$. It adds $1/(2 L_1^{p+2})$ to the upper bound for the logarithmic excess and rounds the residual outwards using integer division.

## 5. Reproduction and scope

From the repository root run the following with Python 3.9 or later.

~~~sh
python -B src/tower_radius.py --multiplier 128 --order 3 --bits 64
python -B -m unittest discover -s tests -p test_tower_radius.py -v
~~~

The first command reproduces the saved certificate. The tests compare the power-sum algorithm to direct rational sums and independently narrower Taylor enclosures for $2\le k\le30$. A separate test builds the exact projector of a sum of three nonorthogonal tensor-power spaces by Gram orthogonalization. For every ternary coordinate word of lengths one through four, it compares the exact projector diagonal with the adaptive bound. Some actual projections exceed every individual phase projection. This is precisely the obstruction addressed by the phase lemma. These bounded checks exercise the implementation. The proof above supplies the quantifiers over all lengths and all stages. [Arithmetic certificate](../data/tower-radius-certificate.json) · [Verifier](../src/tower_radius.py) · [Tests](../tests/test_tower_radius.py)

## 6. Exact finite-window model for every alphabet size

Let $d\ge2$, let $\pi$ permute the $d$ symbols, and take complex numbers $|z_i|=1$. Consider the one-dimensional two-site block
$$
E=\operatorname{span}\{u\},\qquad
u=d^{-1/2}\sum_i z_i\,e_i\otimes e_{\pi(i)}.
$$
This includes the signed binary singlet. Its fixed-block radius is $d^{-1/4}$ by §2. The following formulas give the full finite-length distribution of $\langle e_w,P_{H_n(E)}e_w\rangle$, including the overlap between the two starting phases. They are independent of $\pi$ and the phases $z_i$.

For $n=1,2$ the projector is identity, since the one-letter boundary slices span the entire letter space. For $n=2m+1\ge3$ put $x=d^m$. A phase pairs either the first $2m$ sites or the last $2m$, leaving one free end. Write $A,B$ for the two supports.

| Word membership | Squared projection | Multiplicity |
|---|---:|---:|
| Both | $2/(x+1)$ | $d$ |
| Exactly one | $x/(x^2-1)$ | $2d(x-1)$ |
| Neither | $0$ | $d^n-2dx+d$ |

For each fixed endpoint, the normalized row for either phase has $x$ nonzero coordinates of modulus $x^{-1/2}$. A shared word satisfies $w_{h+1}=\pi(w_h)$ at every site. Thus its first site fixes its last and vice versa, leaving exactly $d$ shared words. The combined Gram matrix splits into $d$ pairs of unit vectors with inner-product modulus $1/x$. Each pair shares exactly one coordinate. Inverting its $2\times2$ Gram matrix gives $x/(x^2-1)$ on a single-supported coordinate and $2/(x+1)$ on the shared one. The phases cancel in the latter calculation because the shared coordinate supplies the entire inner product.

For $n=2m\ge4$ put $x=d^{m-1}$. Let $A$ be the support for the alignment with no free ends, and $B$ the support for the alignment with two free ends. Call a pair of free ends compatible if $w_n=\pi^{n-1}(w_1)$.

| Word membership | Squared projection | Multiplicity |
|---|---:|---:|
| Both | $((d+1)x+d-1)/(dx(x+1))$ | $d$ |
| $B$ alone, compatible ends | $1/x+1/(dx(x^2-1))$ | $d(x-1)$ |
| $A$ alone | $x/(d(x^2-1))$ | $d(x-1)$ |
| $B$ alone, incompatible ends | $1/x$ | $d(d-1)x$ |
| Neither | $0$ | $d^n-d(d+1)x+d$ |

To obtain the projector, start with the $d^2$ mutually orthogonal unit rows for $B$, one for each pair of ends, each supported on $x$ coordinates. The normalized row $a$ for $A$ has $dx$ coordinates. It meets each compatible boundary row once and every incompatible row zero times. Hence $\|a-P_Ba\|^2=1-x^{-2}$. Add the rank-one projector onto $a-P_Ba$ to $P_B$. At a shared coordinate the residual there is $(1-1/x)a_w$. On the rest of a compatible boundary row its modulus is $1/(x\sqrt{dx})$. These values give the displayed diagonal and the rank $d^2+1$. Equal diagonal values in a table are combined when forming a histogram.

The implementation evaluates the five rational classes without enumerating words. Its independent check expands signed tensor powers, contracts every exterior coordinate for each starting offset, orthogonalizes the resulting rows over the rationals and counts all projector entries. It covers 62 combinations of alphabet, permutation and window length. The alphabet sizes are $2,3,4,5$ with maximum lengths $12,8,6,5$ respectively. The binary length-12 maximum $97/2112$ occurs twice among the $4096$ words. Additional tests verify multiplicities and the projector trace through selected lengths up to 1002.

~~~sh
python -B src/dimer_window.py --alphabet 2 --length 12
python -B -m unittest discover -s tests -v
~~~

[Finite-window calculator](../src/dimer_window.py) · [Direct contraction and trace checks](../tests/test_dimer_window.py)

## 7. Exact nilpotence indices for first-stage periodic words

**Theorem.** Put $B=B_1=8m_1$. For a nonempty binary word $w$, let $p$ be the least period of the infinite repeated string $w^\infty$. Suppose $p\le B$, and put $t=p/\gcd(p,B)$. The largest length of a factor of this periodic string with a nonzero stabilized coordinate projection is exactly

$$
S(p)=2(t+1)B-2.
$$

In fact every factor of length $S(p)$ has nonzero projection, and every factor of length $S(p)+1$ has zero projection. Thus the monomial represented by $w$ has nilpotence index $\lfloor S(p)/|w|\rfloor+1$, with index one when the monomial is zero already.

**Why a window disappears.** On the given periodic string, consecutive aligned $B$-packets visit $t$ starting residues modulo $p$ before the cycle repeats. The $t$ packet labels are distinct: agreement on $B\ge p$ consecutive letters would identify two cyclic rotations of a primitive period. Write $k=k_1$. In this tower $k=2^{4m_1}>B\ge t$. A first-stage exterior block has zero coefficient on every string of packet labels with a repeat. For a window of length $2(t+1)B-1$, even after the two partial packet ends are allowed, it contains at least $2t+1$ full consecutive packets. For instance the first full packet begins at most $B-1$ positions from the window start. If the window intersects at most two exterior blocks, one contains at least $t+1$ of these full packets, hence a repeat. If it intersects at least three, it contains a whole intervening block with $k>t$ full packets. In every alignment any extension outside the window still has this forbidden repetition. Thus all stage-one slices, and consequently the stabilized fiber, have zero coordinate there.

**Why the preceding length survives.** Center $2(t+1)B-2$ periodic letters across one boundary between two exterior blocks, with $(t+1)B-1$ letters on each side. On each side there are $t$ full packets with the distinct labels just described, and a further boundary packet missing a single outside letter. Complete this last packet by changing its outside letter from the periodic continuation. For $p<B$, the fixed $B-1$ letters include a full period, which determines its cyclic rotation. Hence the changed label differs from every one of the $t$ full labels. For $p=B$ there is only one full label per side and changing one letter distinguishes the new one. This argument allows any alphabet with two or more symbols.

The $t+1$ distinct labels on each side fit in the $k$ slots. Fill the other slots with distinct labels disjoint from them, possible since the packet alphabet has $2^B\ge k$ labels. Wedge the labels of each block. The indicated coordinate of the product of the two wedge vectors is nonzero because a prescribed ordered list of distinct labels occurs in just one signed summand. By §3 the two-block space $E_1^{\otimes2}$ is contained in the span of persistent slices: it is itself a suffix contraction of $E_1^{\otimes r_2}$. Contracting the coordinates outside our window therefore exhibits a nonzero coordinate of the stabilized fiber. The same construction works for every starting position in the periodic sequence. Cropping gives all shorter factors as well.

**Degree-one vectors.** Simultaneous application of a unitary $U\in U(2)$ to every letter preserves the initial $E_0$ and every tensor and alternating space in the tower. The transformed prefix and suffix functionals are again arbitrary functionals, so every $H_n$ is invariant under $U^{\otimes n}$, and $P_n$ commutes with that unitary. For $v\ne0$ one can choose $U e_0=v/\|v\|$. Hence $P_n v^{\otimes n}\ne0$ if and only if $P_n e_0^{\otimes n}\ne0$. Every nonzero degree-one element has the same nilpotence index $4B-1=32m_1-1$. For the minimal choice $m_1=128$, **its 4094th power survives and its 4095th power vanishes**. In that example $x_0x_1$ has index 2048 and $x_0^2x_1$ has index 2731. All three conclusions hold in the weighted completion because each is an equality or inequality in one finite-dimensional fiber.

The conditions on the first block used in the packet argument are a full alphabet of packet labels, wedge order greater than $t$, and persistence of two neighboring blocks. An independent finite test uses binary and ternary alphabets. It considers every alignment and finds injective assignments of concrete packet labels compatible with the partial packets, using a bipartite matching algorithm. It checks both adjacent lengths at every primitive word in each specified parameter range. [Index calculator](../src/word_index.py) · [Matching and boundary tests](../tests/test_word_index.py)

~~~sh
python -B src/word_index.py 001 --multiplier 128
python -B -m unittest discover -s tests -p test_word_index.py -v
~~~
