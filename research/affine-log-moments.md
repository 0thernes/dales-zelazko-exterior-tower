# Logarithmic moments of the Fourier Gram determinant

Let $t$ have Haar probability on the circle. For $k\ge2$, put $K=k^2$, $t_i=K^i t\bmod1$ for $0\le i<k$, and let $D_k$ be the Gram determinant of the $k$ unit vectors
\[
 u_i=K^{-1/2}\big(e^{2\pi i a t_i}\big)_{0\le a<K}.
\]
Let $\Pi$ be a unit-rate Poisson process on $(0,\infty)$, $s(x)=\sin(\pi x)/(\pi x)$, and $D=\prod_{x\in\Pi}(1-s(x)^2)$. The preceding note proves $D_k\Rightarrow D$ and $0<D\le1$ almost surely. Small determinants require an additional estimate before one can integrate the logarithm. [First-stage determinant law](affine-haar-deficit.md)

## Theorem and proof status

For every real $r>0$,
\[
 \lim_{k\to\infty}\mathbb E(-\log D_k)^r=\mathbb E(-\log D)^r<\infty.
 \tag{1}
\]
The Jensen deficit $\eta_k=\log\mathbb E D_k-\mathbb E\log D_k$ satisfies
\[
 \lim_{k\to\infty}\eta_k
 =\int_0^\infty\big[-\log(1-s(x)^2)-s(x)^2\big]\,dx
 \quad\text{and}\quad \frac34<\lim_{k\to\infty}\eta_k<\frac{389}{500}.
 \tag{2}
\]
The finite and limiting inverse moments have different domains, given precisely in §6. These are paper proofs. The finite computation in §5 uses exact rational numbers to enclose a series partial sum. Equation (2) is a large-$k$ limit and supplies no error estimate for replacing an individual finite determinant or deficit by that limit.

## 1. Separation, occupancy and the energy of the Gram matrix

Use $\|x\|$ for circular distance to zero, $d_{ij}=\|t_i-t_j\|$ and $\delta=\min(1,K\min_{i<j}d_{ij})$. The integer $(K^i-K^j)$ is nonzero for $i\ne j$, so its product with a Haar-uniform $t$ is uniform modulo one. The union bound gives $\Pr(\delta<u)\le u$ for $0<u<1$. In particular $\delta>0$ almost surely, and $-\log\delta$ has uniformly bounded moments of every positive order.

Write $a_i=\lfloor K t_i\rfloor$. These are independent uniform digits in $\{0,\ldots,K-1\}$, since any specified initial digit string of length $l$ specifies an interval of length $K^{-l}$. Write $|b|_K$ for distance to zero in the cyclic group of $K$ residues, measured in integer steps. The identity $Kt_i=a_i+t_{i+1}$ implies $|a_i-a_j|_K\le Kd_{ij}+1$.

Fix an integer $m\ge2$. Set $R=100m$. Call a configuration good if each node has at most $m-1$ other nodes within distance strictly below $R/K$. For a bad configuration one can choose a center and $m$ distinct neighbors. Conditional on the center's leading digit, the others have independent uniform leading digits, each within $R+1$ steps of it. With at most $k^{m+1}$ ordered choices, it follows that
\[
 p_k:=\Pr(\text{bad})\le k^{m+1}\left(\frac{2R+3}{K}\right)^m
 =O_m(k^{1-m}).
 \tag{3}
\]

Put $S=\|G-I\|_F^2$ for $G=(\langle u_i,u_j\rangle)_{ij}$. The Dirichlet-kernel bound gives $|G_{ij}|\le\min(1,(2Kd_{ij})^{-1})$ for $i\ne j$. Thus $|G_{ij}|^2\le h(a_i-a_j)$ where $h(b)=1$ for $|b|_K\le2$ and $h(b)=[2(|b|_K-1)]^{-2}$ otherwise. We have $0\le h\le1$ and $\sum_b h(b)\le C$ for an absolute $C$ by summability of inverse squares. Expand the $l$th power of $\sum_{i\ne j}h(a_i-a_j)$ for a fixed positive integer $l$. Each pattern of index coincidences yields a multigraph on $v$ used vertices with $c$ connected components, and at most $k^v$ labelings. Removing all but a spanning forest increases the product. Successively averaging leaves over their digits bounds its expectation by $(C/K)^{v-c}$. Each component contains at least two vertices, hence $k^vK^{-(v-c)}=k^{2c-v}\le1$. There are finitely many coincidence patterns for fixed $l$, proving $\sup_k\mathbb E S^l<\infty$.

## 2. A smallest-eigenvalue bound on good configurations

We prove $\lambda_{\min}(G)\ge c_m\delta^{2m}$ for good configurations of distinct nodes, with $c_m>0$ independent of $k$ for sufficiently large $k$. Constants in this section may depend on $m$. Join nodes at distance strictly below $\Delta=R/K$. The maximum degree is at most $m-1$, so greedy coloring partitions the nodes into at most $m$ classes of separation at least $\Delta$.

Set $n=\lfloor K/(8m+8)\rfloor$ and $M=\lfloor K/(8R)\rfloor$. For sufficiently large $K$, we have $n\Delta\ge2$, $M\ge K/(16R)$ and $\Delta<1/2$. Use the analytic trigonometric polynomial
\[
 H(x)=\left(n^{-1}\sum_{a=0}^{n-1}e^{2\pi i a x}\right)^2.
\]
It has frequencies between $0$ and $2(n-1)$, $H(0)=1$, $\int|H|=1/n$, and $|H(x)|\le\min(1,(2n\|x\|)^{-2})$. For any $\Delta$-separated set $E$ and point $y$, half-open annuli at distances $[b\Delta,(b+1)\Delta)$ contain at most one point per direction, counting the antipode only once. Thus $\sum_{z\in E}|H(y-z)|\le2+\pi^2/[12(n\Delta)^2]<3$. If $y\in E$, the off-diagonal sum excludes the zeroth annulus and is below $1/2$.

Fix a target $t_j$. In each color class remove every node at distance strictly less than $\Delta$ from $t_j$ (including $t_j$), then add $t_j$. The resulting set $E$ is $\Delta$-separated. The matrix $L_{yz}=H(y-z)$ for $y,z\in E$ has diagonal one, and $L-I$ has induced row-sum norm below $1/2$. Its inverse has row-sum norm at most two by the Neumann series. The coefficient vector $b=L^{-1}e_{t_j}$ therefore has supremum norm at most two. The polynomial $Q_{j,E}(t)=\sum_{z\in E}b_z H(t-z)$ takes value one at the target and zero at every other point of $E$, with $\|Q_{j,E}\|_\infty\le6$.

For a remaining neighbor $t_l$ with $0<d_{jl}<\Delta$, multiply by
\[
 V_{jl}(t)=\frac{e^{2\pi i M(t-t_l)}-1}{e^{2\pi i M(t_j-t_l)}-1}.
\]
Its numerator has modulus at most two. Since $Md_{jl}<1/8$, its denominator has modulus $2\sin(\pi M d_{jl})\ge4M d_{jl}\ge\delta/(4R)$. This factor vanishes at $t_l$ and equals one at $t_j$.

Multiply all color polynomials $Q_{j,E}$, all such $V_{jl}$, and $H(t-t_j)$ to obtain $P_j(t)$. It interpolates the Kronecker data $P_j(t_i)=\mathbf1_{i=j}$. Its frequency support lies in $[0,2(m+1)(n-1)+(m-1)M]\subset[0,K-1]$. Its pointwise modulus is bounded by $C_m\delta^{-m}|H(t-t_j)|$. Summing the envelope over colors bounds $\sup_t\sum_j |H(t-t_j)|$ by $3m$. Weighted Cauchy–Schwarz followed by integration now gives
\[
 \left\|\sum_j v_jP_j\right\|_{L^2}^2
 \le C_m\delta^{-2m}\int
 \left(\sum_j |v_j|^2|H(t-t_j)|\right)\left(\sum_j|H(t-t_j)|\right)dt
 \le \frac{C'_m}{K}\delta^{-2m}\|v\|_2^2 .
 \tag{4}
\]

For clarity about conjugation, use the evaluation matrix $E_{ja}=K^{-1/2}e^{2\pi i a t_j}$. The matrices $EE^*$ and $G$ either coincide or are entrywise conjugates, depending on the inner-product convention, and have the same real eigenvalues. Send $v$ to the coefficient vector of $\sqrt K\sum_j v_jP_j$. This is a linear right inverse $B$ for $E$, since evaluation at the nodes recovers $v$. Parseval and (4) give $\|B\|\le C_m\delta^{-m}$. Then $\|v\|=\|B^*E^*v\|\le\|B\|\|E^*v\|$, proving the asserted smallest eigenvalue bound.

The dependence of partial Fourier matrices on tightly clustered nodes has a substantial literature. The proof above uses a coarse bound with constants independent of the total number of nodes on the specified good event. [Batenkov, Demanet, Goldman and Yomdin](https://arxiv.org/abs/1809.00658) · [Batenkov and Goldman](https://arxiv.org/abs/2107.09326)

## 3. Uniform integrability, including the discarded configurations

The Vandermonde matrix using frequencies $0,\ldots,k-1$ has full rank for distinct nodes. Thus $Y_k=-\log D_k$ is finite almost surely, and is nonnegative by Hadamard's inequality. For a positive eigenvalue $\lambda$ put $\phi(\lambda)=\lambda-1-\log\lambda$. For $\lambda\ge1/2$, Taylor's theorem between $1$ and $\lambda$ gives $\phi(\lambda)\le2(\lambda-1)^2$. For $\lambda<1/2$, $\phi(\lambda)\le-\log\lambda$ and $(1-\lambda)^2>1/4$. Since $\operatorname{tr} G=k$, these estimates and §2 give, on the good event,
\[
 Y_k=\sum_i\phi(\lambda_i)\le C_m(1-\log\delta)\sum_i(\lambda_i-1)^2
 = C_m(1-\log\delta)S .
\]
The two moment bounds of §1 and Cauchy–Schwarz bound all fixed moments of this expression uniformly in $k$; the finitely many smaller $k$ are covered by the following minor estimate.

For any configuration of distinct nodes, the consecutive-frequency minor and Cauchy–Binet give
\[
 D_k\ge K^{-k}\prod_{i<j}|e^{2\pi i t_i}-e^{2\pi i t_j}|^2,\qquad
 Y_k\le k\log K+2\sum_{i<j}L_{ij},
 \quad L_{ij}=\max(0,-\log(2\sin\pi d_{ij})).
\]
Each $L_{ij}$ satisfies $\Pr(L_{ij}>u)\le e^{-u}/2$ for $u\ge0$, using $\sin(\pi d)\ge2d$ and the uniform pair difference. For any event $A$ of probability $p>0$ and $r\ge1$, split the integral of $r u^{r-1}\Pr(A\cap\{L_{ij}>u\})$ at $\log(1/p)$, using the smaller of $p$ and $e^{-u}$. Substituting $u=\log(1/p)+v$ in the tail gives
\[
 \|L_{ij}\mathbf1_A\|_{L^r}\le C_r p^{1/r}(1+\log(1/p)).
\]
The same conclusion holds with zero norm if $p=0$. Minkowski's inequality bounds $\|Y_k\mathbf1_{\rm bad}\|_{L^r}$ by $k\log K\,p_k^{1/r}+C_r k^2p_k^{1/r}(1+\log(1/p_k))$. Choose $m>2r+1$ in (3). Since $p^{1/r}(1+\log(1/p))$ is increasing for sufficiently small $p$, this bound tends to zero. Consequently $\sup_k\mathbb E Y_k^r<\infty$ for each $r\ge1$. For any desired $r>0$, applying this to an exponent larger than $r$ gives uniform integrability of $Y_k^r$.

## 4. Limit and exact integral

The preceding determinant law and the continuous mapping theorem on $(0,1]$ give $Y_k\Rightarrow-\log D$. Applying uniform integrability to its positive powers proves (1). By the first-moment formula in the preceding note, $\mathbb E D_k\to e^{-1/2}$. The expected sum of any nonnegative measurable function of the points of a unit-rate Poisson process is its integral; this follows first for interval indicators and then by simple approximation. Applying it to $-\log(1-s^2)$ and using $\int_0^\infty s^2=1/2$ gives (2)'s exact expression. The logarithmic singularity at zero is integrable since $1-s(x)^2\sim\pi^2x^2/3$. At infinity the integrand of the deficit is $O(x^{-4})$.

## 5. A reproducible enclosure of the constant

Let $A_n=\int_0^\infty s(x)^{2n}\,dx$. The positive series for the deficit is $\sum_{n\ge2}A_n/n$ by monotone convergence. With the Fourier transform using frequency $2\pi x$, $s$ is the transform of the uniform density on $[-1/2,1/2]$. Fourier inversion identifies $2A_n$ with the density at the midpoint of the sum of $2n$ independent uniform $[0,1]$ variables. Inclusion-exclusion on the cube, subtracting shifted positive simplices under the hyperplane of given coordinate sum, gives the distribution function $\sum_{j=0}^{2n}(-1)^j\binom{2n}j(u-j)_+^{2n}/(2n)!$ at $u$. Differentiating at $u=n$ yields
\[
 A_n=\frac1{2(2n-1)!}\sum_{j=0}^{n-1}(-1)^j\binom{2n}j(n-j)^{2n-1}.
\]
The following exact arithmetic establishes $0.7146<\sum_{n=2}^{256}A_n/n<0.715$.

~~~python
from fractions import Fraction
from math import comb, factorial

partial = Fraction(0)
for n in range(2, 257):
    numerator = sum(
        (-1)**j * comb(2*n, j) * (n-j)**(2*n-1) for j in range(n)
    )
    partial += Fraction(numerator, 2*n*factorial(2*n-1))
assert Fraction(7146, 10000) < partial < Fraction(715, 1000)
~~~

For $0\le x\le1/(2\sqrt n)$ use $s(x)\ge1-\pi^2x^2/6$ and Bernoulli's inequality to bound $s(x)^{2n}\ge1-n\pi^2x^2/3$. Integration gives $A_n\ge(1/2-\pi^2/72)/\sqrt n>13/(36\sqrt n)$. Thus the tail beyond 256 exceeds $13/(18\sqrt{257})>13/306$, by comparison with the integral of $x^{-3/2}$ from 257. This proves the lower enclosure in (2).

On $0\le x<1$, Euler's sine product and $\log(1-y)\le-y$ give $s(x)\le e^{-\pi^2x^2/6}$, using $\sum_{l\ge1}l^{-2}=\pi^2/6$. On $x\ge1$, use $|s(x)|\le1/(\pi x)$. The resulting two integrals give $A_n\le\sqrt3/(2\sqrt{\pi n})+\pi^{-2n}/(2n-1)$. Therefore $\sum_{n>256}A_n/n<1/16+1/10000$, using $\sqrt{3/\pi}<1$, the integral test and a geometric bound for the second term. Adding $0.715$ proves the upper enclosure in (2). [NIST Digital Library of Mathematical Functions, sine product](https://dlmf.nist.gov/4.22.E1)

The companion rational-arithmetic checker takes 512 terms and refines the analytic tail using the beta integral and log-convexity of the gamma function. It gives
\[
 0.77565368\le\lim_{k\to\infty}\eta_k\le0.77566073 .
\]
Its source supplies the tail inequalities and the outward rounding procedure. Run `python -B tools/check_jensen_limit.py` from the repository root. [Exact enclosure and proof of its tail bounds](../tools/check_jensen_limit.py)

## 6. Inverse moments and the smallest determinants

For each finite $k$, put $N=k(k-1)/2$, $b=(1,K,\ldots,K^{k-1})$ and $\Delta(v)=\prod_{i<j}(v_j-v_i)$. Set
\[
 C_k=K^{-k}(2\pi)^{2N}\Delta(b)^2
 \frac{\displaystyle\sum_{0\le a_1<\cdots<a_k<K}\Delta(a)^2}
      {\displaystyle\big(\prod_{l=0}^{k-1}l!\big)^2}.
\]
Then, as $\epsilon\downarrow0$ with $k$ fixed,
\[
 \Pr(D_k\le\epsilon)\sim 2(K-1)C_k^{-1/(2N)}\epsilon^{1/(2N)}.
 \tag{5}
\]
In particular for $u>0$ the inverse moments have the precise domains
\[
 \mathbb E D_k^{-u}<\infty\ \Longleftrightarrow\ u<\frac1{k(k-1)},
 \qquad
 \mathbb E D^{-u}<\infty\ \Longleftrightarrow\ u<\frac12.
 \tag{6}
\]
Every fixed inverse moment with $0<u<1/2$ is therefore infinite for all sufficiently large $k$ and finite for the limit. Its behavior is compatible with the convergence of all positive moments of $-\log D_k$.

**Zeros and multiplicities.** Write $z_i=e^{2\pi i t_i}$. The determinant for any selected increasing frequency tuple $a$ is an alternating polynomial in the $z_i$. Each difference $z_j-z_i$ divides it by substitution, so their product divides it in the polynomial ring. For the consecutive tuple $a=(0,\ldots,k-1)$ the quotient is one up to sign. Cauchy–Binet now gives $D_k=K^{-k}|\Delta(z)|^2 H(z)$ with $H$ a continuous sum of squared moduli of these polynomial quotients, bounded below by one. The zeros in one circle period are exactly the finitely many phases for which $(K^j-K^i)t$ is an integer for some $i\ne j$. At each such phase $t_0$ every vanishing factor $z_j-z_i$ has a simple zero: its derivative there is $2\pi i(K^j-K^i)z_i(t_0)\ne0$. The order of the zero of $D_k$ is twice the number of equal pairs. Its maximum $2N$ is attained precisely when all nodes coincide, equivalently $(K-1)t_0$ is an integer. There are exactly $K-1$ such points on the circle.

At an all-node collision, write $t=t_0+h$ and take the unit common phases out of the frequency rows. Expand $\det(e^{2\pi i a_v b_w h})_{v,w}$ by the exponential series. Repeated powers of $a_v$ give identical columns up to scalars in the multilinear expansion, and the least total order of $k$ distinct nonnegative powers is $0+\cdots+(k-1)=N$. Its coefficient is
\[
 (2\pi i)^N \frac{\Delta(a)\Delta(b)}{\prod_{l=0}^{k-1}l!}
\]
up to the immaterial determinant orientation. This follows by summing all permutations of those $k$ powers and taking the two ordinary Vandermonde determinants. Squaring each minor, summing and including the normalizing $K^{-k}$ proves $D_k(t_0+h)=C_k|h|^{2N}(1+o(1))$. Each such zero contributes length $2(\epsilon/C_k)^{1/(2N)}(1+o(1))$ to the sublevel set. The circle convention gives two sides even at zero. Every other zero has strictly smaller order and contributes $o(\epsilon^{1/(2N)})$. Compactness bounds the determinant away from zero off fixed neighborhoods of this finite set. This proves (5).

Integrating near the largest-order zero shows divergence of $\mathbb E D_k^{-u}$ at and above the first threshold in (6), while the finitely many zero neighborhoods are integrable below it. As a check on finiteness below the threshold, apply Hölder with $N$ equal exponents to the reciprocal of the consecutive-minor estimate in §3. Each pair factor is integrable since $2uN<1$ and the phase difference is Haar.

**Poisson limit.** For $u>0$ the Poisson generating formula on compact subintervals, followed by monotone convergence, gives
\[
 \mathbb E D^{-u}
 =\exp\!\left(\int_0^\infty\big[(1-s(x)^2)^{-u}-1\big]\,dx\right)
\]
in the extended sense. On compact intervals away from zero the factor is bounded. At infinity the integrand is $O_u(x^{-2})$; at zero it is asymptotic to $(\pi^2x^2/3)^{-u}$. This proves the second threshold in (6), including divergence at equality.

The corresponding logarithmic tails have the exact exponential rates
\[
 \lim_{y\to\infty}\frac{\log\Pr(-\log D_k>y)}{y}=-\frac1{k(k-1)},\qquad
 \lim_{y\to\infty}\frac{\log\Pr(-\log D>y)}{y}=-\frac12.
\]
The finite result follows from (5), using either strict sublevels or a squeeze. For the limit, Markov's inequality at each $u<1/2$ gives the upper rate. For sufficiently small $x$, $1-s(x)^2\le Cx^2$ for some fixed $C>0$. A Poisson point in $(0,c e^{-y/2})$, with $0<c<C^{-1/2}$, forces $D<e^{-y}$ because the other factors are at most one. This event has probability $1-e^{-c e^{-y/2}}$, giving the lower rate. The fixed-$k$ far tail records the coherent collision of all $k$ orbit nodes. The limiting far tail already occurs when a single Poisson point comes close to the origin.

The [finite collision checker](../tools/check_affine_collisions.py) also tests the leading full-collision coefficient in (5) at $k=2,3,4$. Direct differentiation of the integer Laurent determinant at phase zero gives vanishing through orders $1,5,11$, respectively, including the constant term in each case. The first nonzero derivatives agree with the independent sums over $6,84,1820$ squared Vandermonde minors. These are exact controls on the local multiplicity and normalization.

### A closed collision coefficient

The coefficient in (5) admits the product evaluation
\[
 C_k=K^{-k}(2\pi)^{2N}
 \left[K^{\binom{k}{3}}\prod_{d=1}^{k-1}(K^d-1)^{k-d}\right]^2
 \prod_{j=0}^{k-1}\frac{\binom{K+j}{2j+1}}{\binom{2j}{j}} .
 \tag{7}
\]
For example $C_2=45\pi^2$. Formula (7) uses $k$ discrete polynomial norms in place of the $\binom{K}{k}$ frequency minors in the definition. The orthogonal polynomials here are monic Gram polynomials, the classical Hahn family with constant weights. [NIST Digital Library of Mathematical Functions, Hahn orthogonality and normalization](https://dlmf.nist.gov/18.19)

To verify the normalization, give real polynomials the inner product $\langle P,Q\rangle=\sum_{x=0}^{K-1}P(x)Q(x)$. By Cauchy–Binet, the sum of the squared frequency Vandermondes is the Gram determinant of $1,x,\ldots,x^{k-1}$. Changing to monic orthogonal polynomials gives a unit triangular change of basis, so the determinant is the product of their squared norms. Write $x^{\underline j}=\prod_{s=0}^{j-1}(x-s)$ and let $\delta_+P(x)=P(x+1)-P(x)$, $\delta_-P(x)=P(x)-P(x-1)$. Set
\[
 T_j(x)=x^{\underline j}(x-K)^{\underline j},\qquad
 p_j(x)=\frac{j!}{(2j)!}\,\delta_+^j T_j(x).
\]
Taking $j$ differences shows that $p_j$ is monic of degree $j$. Expanding the differences, shifting the summation indices, and using the zeros of $T_j$ at $0,\ldots,j-1$ and $K,\ldots,K+j-1$ gives
\[
 \sum_{x=0}^{K-1}A(x)\delta_+^jT_j(x)
 =(-1)^j\sum_{y=j}^{K-1}T_j(y)\delta_-^j A(y).
\]
This vanishes for $\deg A<j$. For $A(x)=x^j$ the backward difference is $j!$. Since $x^j-p_j$ has smaller degree, the squared norm is
\[
 \langle p_j,p_j\rangle
 =\frac{(j!)^4}{(2j)!}\sum_{y=j}^{K-1}\binom{y}{j}\binom{K+j-1-y}{j}
 =\frac{(j!)^4}{(2j)!}\binom{K+j}{2j+1}.
\]
The last identity counts $(2j+1)$-subsets of $\{0,\ldots,K+j-1\}$ by their middle element. Dividing the product of these norms by $\prod_{j<k}(j!)^2$ gives the last product of (7). Grouping $K^v-K^u=K^u(K^{v-u}-1)$ by $v-u$ gives the bracketed Vandermonde.

There is also a large-$k$ equivalent for the leading coefficient in the fixed-$k$ sublevel law. Define $A_k=\lim_{\epsilon\downarrow0}\epsilon^{-1/(2N)}\Pr(D_k\le\epsilon)$. Then with $K=k^2$,
\[
 A_k\sim \frac{4k}{\pi e^{3/2}}\,K^{-(2k-1)/3}.
 \tag{8}
\]
Indeed $\log\Delta(b)=(\sum_{j=1}^{k-1} j^2)\log K+O(k/K)$, since the correction is $\sum_{d<k,\ d\ge1}(k-d)\log(1-K^{-d})$. Write the numerator of $\binom{K+j}{2j+1}$ as $K^{2j+1}\prod_{r=1}^j(1-r^2/K^2)$ before dividing by $(2j+1)!$. Across all $j<k$ the logarithmic correction is $O(k^4/K^2)=O(1)$. Stirling's formula yields
\[
 \log\!\left((2j+1)!\binom{2j}{j}\right)
 =2j\log j+(4\log2-2)j+O(\log(j+2))\quad(j\ge1).
\]
Dividing the sum over $1\le j<k$ by $2N$ gives $\log k+2\log 2-3/2+o(1)$, using $2\int_0^1 x\log x\,dx=-1/2$. Substitution into $A_k=2(K-1)C_k^{-1/(2N)}$ gives (8). The order of limits is part of the statement. The equivalent estimates the coefficient after $\epsilon$ has tended to zero for each $k$. A joint range of validity in $(k,\epsilon)$ would require another estimate.

## 7. The full tail of the limiting Poisson product

Set $Y=-\log D$, $\lambda=1/2$, $c=\sqrt{3}/(2\pi)$ and $A=2c$. Let $\nu$ be the image of Lebesgue measure on $(0,\infty)$ under $v(x)=-\log(1-s(x)^2)$, ignoring its zero set of measure zero. Write $\nu_0(dv)=c e^{-\lambda v}\,dv$ on $v>0$. The measure $\nu-\nu_0$ is positive and
\[
 B=\frac{c^{1/4}}{\sqrt{\pi}}\exp\!\left(-2c+
      \int_0^\infty(e^{v/2}-1)(\nu-\nu_0)(dv)\right)
\]
is finite and strictly positive. For the limiting Poisson product,
\[
 \Pr(Y>y)\sim B\,y^{-3/4}\exp\!\left(-y/2+2\sqrt{cy}\right)
 \quad (y\to\infty).
 \tag{9}
\]
Equivalently one may take $y=\log(1/\epsilon)$ for the event $D<\epsilon$. This limit is taken in the law of $D$ after the dimension has gone to infinity. The correction $\exp(2\sqrt{cy})$ is invisible at the exponential scale of the earlier tail bound.

**The positive residual measure.** Write $h=1-s^2$ and $g=\sqrt h$. For independent uniforms $U,V$ on $[-1,1]$, $h(x)=\mathbb E[1-\cos(\pi x(U-V))]$. Differentiation, Cauchy--Schwarz, $\mathbb E(U-V)^2=2/3$ and $\sin^2 t\le2(1-\cos t)$ give $|h'(x)|\le(2\pi/\sqrt3)\sqrt{h(x)}$. Hence $|g'|\le\pi/\sqrt3$. On the first lobe $0<x<1$, $s$ decreases strictly from one to zero, since $\sin t-t\cos t=\int_0^t u\sin u\,du>0$ for $0<t<\pi$. Thus $g$ increases from zero to one with positive derivative in the interior. The inverse of $v=-2\log g$ on this lobe has absolute derivative $e^{-v/2}/(2g'(x(v)))\ge c e^{-v/2}$. All further lobes add positive mass, proving $\nu\ge\nu_0$.

Near the origin $g(x)=(\pi/\sqrt3)x(1+O(x^2))$, with an odd analytic extension across zero and nonzero derivative there. Its local inverse gives $x(v)=A e^{-v/2}+O(e^{-3v/2})$ with differentiable power series in $e^{-v/2}$. For $x\ge1$ the jumps $v(x)$ are bounded since $|s(x)|\le1/\pi$. Thus for large $v$ the residual has density $O(e^{-3v/2})$. At the opposite end $\int_0^1 v\,\nu(dv)<\infty$ because $v(x)=O(x^{-2})$ as $x\to\infty$ and bounded jumps on compact $x$-intervals have finite integral.

**Splitting and convolution.** By independent Poisson superposition, $Y$ has the law of $Z+W$, independent nonnegative sums with jump intensities $\nu_0$ and $\nu-\nu_0$. The Poisson exponential formula and the preceding estimates give
\[
 \mathbb E e^{rW}=\exp\!\int_0^\infty (e^{rv}-1)(\nu-\nu_0)(dv)<\infty
 \qquad (0\le r<3/2).
\]
For $Z$ the number of jumps is Poisson of mean $c/\lambda$, and their sizes are exponential of rate $\lambda$. Conditional on $n\ge1$ jumps their sum is gamma of shape $n$. Summing the densities gives, for $y>0$,
\[
 f_Z(y)=e^{-c/\lambda-\lambda y}\sum_{n\ge1}
       \frac{c^n y^{n-1}}{n!(n-1)!}
 =e^{-c/\lambda-\lambda y}\sqrt{c/y}\,I_1(2\sqrt{cy}).
\]
There is also an atom at zero. The standard modified Bessel asymptotic $I_1(t)\sim e^t/\sqrt{2\pi t}$ gives the density equivalent. Integrating its leading expression gives a tail equivalent equal to that expression divided by $\lambda$, since its logarithmic derivative tends to $-\lambda$. Therefore $\Pr(Z>y)$ has the right side of (9) with $B$ replaced by $e^{-2c}c^{1/4}/\sqrt\pi$. [NIST DLMF, Eqs. 10.25.2 and 10.40.1](https://dlmf.nist.gov/10.40.E1)

For each fixed $w\ge0$, $\Pr(Z>y-w)/\Pr(Z>y)\to e^{\lambda w}$. For $0\le w\le y$ the ratio is bounded by $e^{\lambda w}$: each positive integer-shape gamma survival is $e^{-\lambda y}$ times a polynomial with nonnegative coefficients. For $w>y$ use $\Pr(Z>y)\ge(1-e^{-c/\lambda})e^{-\lambda y}$, obtained by retaining the first exponential jump whenever the count is positive. These bounds are integrable against the law of $W$. Dominated convergence now multiplies the baseline equivalent by $\mathbb E e^{W/2}$, yielding (9). The independent residual law identifies the constant without extrapolating sampled tail probabilities.

For a reproducible evaluation let $I_n=\int_0^\infty s(x)^{2n}\,dx$ (denoted $A_n$ in Section 5) and $b_n=\binom{2n}{n}/4^n$. The logarithm of the residual moment is
\[
 \log\mathbb E e^{W/2}
   =\sum_{n\ge1}\left(b_n I_n-\frac{A}{2n+1}\right).
\]
Indeed $1-s(x)^2\le(x/A)^2$ by $1-\cos t\le t^2/2$ in the characteristic-function representation. The baseline jumps $-2\log(x/A)$ on $0<x<A$ push Lebesgue measure to $\nu_0$. For $0<u<1/2$, subtract the two finite Poisson log moments at $u$ in the original $x$ coordinate. Their integrand is nonnegative and increases to the difference at $u=1/2$. Expand $(1-z)^{-1/2}$ at $z=s^2$ and at $z=(1-(x/A)^2)_+$, with $(t)_+=\max(t,0)$. Their coefficientwise differences are nonnegative, so monotone convergence applies again. The beta integral gives $b_n\int_0^A(1-(x/A)^2)^n dx=A/(2n+1)$.

The central binomial bound $b_n\le1/\sqrt{\pi n}$ follows from gamma log-convexity at $n+1/2$. Bound $I_n$ by $\sqrt3/(2\sqrt{\pi n})+\pi^{-2n}/(2n-1)$ using the Gaussian sinc bound on $(0,1)$ from Section 5 and the envelope $1/(\pi x)$ beyond one. The remainder after $N$ terms is then at most $c/(2N)+9^{-N}/8$, since $c/n-A/(2n+1)\le c/(2n^2)$. Summing 512 terms with rational enclosures gives
\[
             0.26269889 < B < 0.26276963 .
\]
The stated width bounds the error in the limiting constant. It supplies no finite-$y$ rate for the ratio in (9).
