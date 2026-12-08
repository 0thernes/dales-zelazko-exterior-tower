# A uniform Haar deficit from collisions of Fourier packets

For the first exterior stage with $k$ packets and $K=k^2$ Fourier coordinates, six nested events of close returns give a Jensen deficit $\eta>1/4$ for the printed tower. Consequently, for Haar-almost every phase $t$,
\[
 \limsup_{n\to\infty}n^{-1}\log F_n(t)<-\frac{1}{9 L_1}.
\]
Here $L_1$ is the length of the first stage. The previous short-interval argument gave an upper bound of $-1/(256 L_1 k^4)$. The improvement applies to Haar-typical growth. The exact spectral radius remains open. [Endpoint paper, §§2–3](affine-endpoint.md)

## 1. A collision law on the expanding orbit

Let $t$ be uniform on $[0,1)$, $t_i=\{K^it\}$ for $0\le i<k$, and $q\ge2$ an integer divisor of $K$. Partition $[0,1)$ into $qK$ equal half-open cells. Write $C_q$ for the event that two of the $t_i$ occupy the same cell. If $k>q^2$, then
\[
 \mathbb P(C_q)\ \ge\ 1-\exp\!\left[-\frac{1-q^2/k}{2q}\right].
 \tag{1}
\]
For fixed $q$, along integers $k\to\infty$ with $q\mid k^2$,
\[
 \lim_{k\to\infty}\mathbb P(C_q)=1-e^{-1/(2q)}.
 \tag{2}
\]

**Proof.** Put $M=K/q$. The base-$K$ digits $a_i=\lfloor Kt_i\rfloor$ are independent and uniform, since each prescribed initial string of length $l$ occupies one interval of length $K^{-l}$. Use terminal zeros at the countably many ambiguous expansions. Write $a_i=M A_i+B_i$. The variables $A_i$ are uniform on $\{0,\ldots,q-1\}$, the $B_i$ are uniform on $\{0,\ldots,M-1\}$, and all these variables are independent. From $Kt_i=a_i+t_{i+1}$ we obtain
\[
 \lfloor qK t_i\rfloor=q a_i+A_{i+1}.
\]
Condition on $A_0,\ldots,A_k$, and group the indices $0,\ldots,k-1$ by the ordered pair $(A_i,A_{i+1})$. Two cell labels coincide precisely when their indices are in the same group and their $B_i$ coincide. For a group of size $m$ the conditional probability of avoiding any collision is $p(m)=\prod_{j=0}^{m-1}(1-j/M)$ for $m\le M$, and zero for $m>M$. Distinct groups now depend on disjoint independent digits. With group sizes $n_s$, $s\in\{0,\ldots,q-1\}^2$, the conditional probability of no collision is $\prod_s p(n_s)$. Applying $1-x\le e^{-x}$ and $\sum_s n_s^2\ge k^2/q^2$ gives
\[
 \prod_s p(n_s)\le\exp\!\left[-\frac{\sum_s n_s^2-k}{2M}\right]
 \le \exp\!\left[-\frac{1-q^2/k}{2q}\right].
\]
Averaging proves (1). The conditional count is the classical uniform birthday formula. The conditioning accounts for the shared digit between adjacent orbit labels. [Stanford Statistics 366 notes](https://web.stanford.edu/class/stats366/Mixt.html)

For (2), each $n_s$ is a sum of $k$ indicators of mean $q^{-2}$. Indicators whose indices differ by at least two depend on disjoint digits. Thus $\operatorname{Var}(n_s)\le3k$, giving $n_s/k\to q^{-2}$ in probability, jointly over the fixed $q^2$ groups. For $k\ge2q$, $j/M\le1/2$ in the group products. The inequality $0\le-\log(1-x)-x\le x^2$ on this interval bounds the combined logarithmic remainder by $\sum_s n_s^3/M^2\le k^3/M^2=q^2/k$. Hence the logarithm of the conditional no-collision probability converges in probability to $-1/(2q)$. The probabilities lie in $[0,1]$, so their expectations converge to the same limiting probability $e^{-1/(2q)}$. This proves (2).

## 2. The Jensen deficit

Let $G(t)$ be the Gram matrix of the $k$ unit vectors $K^{-1/2}(e^{2\pi i a t_i})_{0\le a<K}$. For the binary tower $K=2^{B_1}$, $p_1=\int_0^1\det G(t)\,dt=\prod_{i=0}^{k-1}(1-i/K)>1/2$. The equality follows from the first-stage Parseval identity and the exterior-power dimension. The union bound for repeated labels among $k$ independent uniform $K$-valued draws gives the inequality. Define $X=\det G/p_1$ and $\eta=\int(X-1-\log X)$, with natural logarithms. The endpoint paper establishes log integrability.

Take $q=8$ and $k\ge4096$ with $8\mid K$, as for the printed parameters. On $C_8$ some two orbit points have difference of absolute value $d<1/(8K)$. At $d=0$ the Gram determinant vanishes. Otherwise put $x=\pi Kd$. Summing the geometric series, using $\sin(\pi d)\le\pi d$ and $\sin x\ge x-x^3/6$, gives
\[
 |G_{ij}|=\frac{\sin x}{K\sin(\pi d)}\ge 1-x^2/6,\qquad
 1-|G_{ij}|^2\le x^2/3<\pi^2/192<1/16 .
\]
Placing this pair first in Gram–Schmidt, each remaining unit vector contributes a squared residual norm at most one. Thus $\det G\le1-|G_{ij}|^2<1/16$, including singular configurations. On $C_8$ we have $X<1/8$. There $X-1-\log X>1$ since $\log 8>2$. Elsewhere the integrand is nonnegative. By (1), $k\ge4096$, and $e^x\ge1+x$,
\[
 \eta\ \ge\ \mathbb P(C_8)
 \ \ge\ 1-e^{-63/1024}\ \ge\ \frac{63}{1087}\ >\ \frac1{18}.
 \tag{3}
\]
The bound uses one close pair per event. It does not require a model of independent Fourier vectors or an asymptotic formula for their full determinant.

## 3. Propagation through the printed tower

Let $F_n(t)$ be the projected Fourier norm on the stabilized length-$n$ window and put $L_j$ for the lengths of the successive exterior stages. The Haar block bound, propagated Hadamard inequality and zero dimension entropy of the endpoint paper give almost surely
\[
 \limsup_n \frac{\log F_n(t)}{n}
 \le \frac{1}{2L_1}\left(-\eta+L_1\sum_{i\ge2}\frac{-\log p_i}{L_i}\right).
\]
The factor $1/2$ converts squared norms into norms. For the printed tower the sum multiplied by $L_1$ is less than $1/(136k^{68})$ because $-\log p_i<1/2$, the lengths at least double, and $L_2/L_1\ge136k^{68}$. Since $1/(136k^{68})<1/666=1/18-2/37$, (3) already gives a rate strictly below $-1/(37L_1)$. Section 4 improves it by using the distance of the closest pair. [Endpoint proof, §§2–3](affine-endpoint.md)

This is a paper proof specific to the packet orbit and the exterior tower. The birthday count, variance estimate and Gram–Schmidt bound are classical. The cited probability source covers the birthday count. No publication-priority claim is made for their combination.


## 4. Unbinned separations have a Poisson limit

Write $d_{ij}=\|t_i-t_j\|_{\mathbb R/\mathbb Z}$ and $x_{ij}=Kd_{ij}$. For integer $k\to\infty$, $K=k^2$, the point measures $\sum_{i<j}\delta_{x_{ij}}$ converge in distribution on bounded intervals to a Poisson process of unit intensity. For each fixed $a>0$ the count in $[0,a]$ has total variation distance $O_a(1/k)$ from a Poisson random variable of mean $a$. In particular $K\min_{i<j}d_{ij}$ converges in law to an exponential variable of mean one.

**Two-digit approximation.** Put $y_i=a_i/K+a_{i+1}/K^2$ and $\tilde x_{ij}=K\|y_i-y_j\|_{\mathbb R/\mathbb Z}$. The distance function is Lipschitz, so $|x_{ij}-\tilde x_{ij}|\le2/K$. Each $(K^i-K^j)t$ is exactly uniform modulo one. Thus $x_{ij}$ has constant density $2/K$ on $(0,K/2)$. For any fixed endpoint $a$ the probability of crossing it upon replacement is at most $8/K^2$ per pair, or $4/K$ after summing over all pairs. For a fixed collection of bins, the same argument bounds the expected total number of changed indicators by $O(1/K)$.

**Dependencies.** The indicator for a two-digit pair in a bin of $[0,A]$ depends only on digits indexed by $\{i,i+1,j,j+1\}$. For a given pair, at most $6k$ other pairs intersect this digit set, including the pair itself, since one endpoint must be within one of $i$ or $j$. Its occurrence requires the circular distance of $a_i,a_j$ modulo $K$ to be at most $A+1$. This condition has probability at most $c_A/K$, with $c_A=2\lfloor A+1\rfloor+1$. For two distinct pairs the corresponding two necessary digit conditions together have probability at most $(c_A/K)^2$. Their two edges form a forest on independent digits, and exposing the root and then each child gives this bound even when the edges share a vertex.

Apply Arratia, Goldstein and Gordon's Theorems 1 and 2 to the indicators indexed by a pair and a bin. Each indicator is independent of the family outside its overlapping-digit neighborhood. Distinct bins for the same pair are mutually exclusive. For a fixed number $b$ of disjoint bins the sum of products of neighboring marginals and the sum of joint probabilities for distinct neighbors are each at most $\binom{k}{2}6k b^2(c_A/K)^2=O_{A,b}(1/k)$. The joint bin counts are consequently within $O_{A,b}(1/k)$ in total variation of independent Poisson variables with their respective means. Each true count for a bin of length $l$ has mean $(1-1/k)l$ for $K>2A$ by the exact pair marginal. The mean of the two-digit count differs by $O(1/K)$ using the endpoint estimate. Poisson variables of means $v,w$ can be coupled to disagree with probability at most $|v-w|$ by adding an independent Poisson increment. This proves the stated count limits. For bounded intervals, tightness of the total number of points follows from its bounded mean. Approximating continuous functions by step functions on partitions now gives convergence against continuous test functions on each such interval. [Arratia, Goldstein and Gordon, Theorems 1–2](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/AGG-1.pdf)

**Finite bound for the printed parameters.** Write $U=\min_{i<j}x_{ij}$. Every cutoff $0<a\le1/8$ admits $c_a=3$. The two neighborhood sums together are at most $54/k$. The zero-count estimate of Theorem 1 has coefficient at most one. For the event $U>a$ only the upper endpoint $a$ can be crossed under truncation, since all distances are nonnegative. Its crossing probability costs at most $4/K$, and changing the approximate mean to $a$ costs at most $4/K+a/k$. Thus, uniformly over these cutoffs,
\[
 \left|\mathbb P\{U>a\}-e^{-a}\right|
 \le 54/k+8/K+a/k<56/k \quad (k\ge8).
\]
This is an absolute error bound, so extracting a positive lower bound at a very small cutoff requires $1-e^{-a}>56/k$ when using the coarser error $56/k$. For $j=0,\ldots,5$ set $a_j=2^{-j}/8$ and $E_j=\{U\le a_j\}$. The smallest cutoff is $1/256$. Since $1-e^{-a}\ge a/(1+a)\ge 8a/9$ throughout this range, $\mathbb P(E_j)\ge8a_j/9-56/k$, positive at all six cutoffs for the printed $k\ge2^{512}$.

On $E_j$, choose one pair $i<l$ and the signed circular representative $\delta\in[-1/2,1/2)$ of $t_i-t_l$ with $K|\delta|\le a_j$. Either sign gives the same Gram modulus, and each unordered pair occurs once. By §2 and $p_1>1/2$,
\[
 X\le \frac{\pi^2(K|\delta|)^2}{3p_1}
 \le\frac{2\pi^2}{3}a_j^2<\frac{4^{-j}}8 .
\]
This bound includes a coincidence, where $X=0$. For $\phi(X)=X-1-\log X$ put $\phi(0)=+\infty$. On $E_j$ we have $\phi(X)>1+(4/3)j$ since $\log 8>2$ and $\log 4>4/3$. The events are nested and $\phi$ is everywhere nonnegative. Applying the bound at the deepest occupied level gives $\phi(X)\ge {\bf1}_{E_0}+(4/3)\sum_{j=1}^{5}{\bf1}_{E_j}$. Taking expectations and using $\sum_{j=1}^5 a_j=31/256$ yields
\[
 \eta\ge\frac{55}{216}-\frac{56\cdot23}{3k}>\frac14
 \qquad(k\ge 2^{512}).
\]
In §3 the tail satisfies $1/(136k^{68})<1/36=1/4-2/9$. Substitution gives the almost-sure rate strictly below $-1/(9L_1)$.

## 5. Limiting law of the first Gram determinant

Let $\Pi$ denote a unit-intensity Poisson process on $(0,\infty)$ and put $s(x)=\sin(\pi x)/(\pi x)$, extended by $s(0)=1$. As $k\to\infty$,
\[
 D_k=\det G(t)\ \Longrightarrow\ D=\prod_{x\in\Pi}(1-s(x)^2).
 \tag{4}
\]
In particular all positive moments converge. The mean tends to $e^{-1/2}$, agreeing with the exact first-stage Parseval mean on the binary tower. For $z>0$ the moment formula is
\[
 \mathbf E D^z=\exp\!\left[\int_0^\infty\big((1-s(x)^2)^z-1\big)\,dx\right].
 \tag{5}
\]

**Finite distance cutoff.** Fix $A\ge1$. Form $B$ from $G$ by keeping its diagonal and the entries with $x_{ij}\le A$. With probability tending to one the retained pairs form a matching. Indeed two pairs sharing an endpoint must satisfy both leading-digit conditions in §4 for the true instead of the truncated points. The residuals in $Kt_i=a_i+t_{i+1}$ lie in $[0,1)$, so the same bound $(c_A/K)^2$ applies. There are at most $k^3$ such edge pairs. On a matching, $B$ is a direct sum of singleton and two-by-two Gram matrices, so its determinant equals the product of $1-|G_{ij}|^2$ over the retained pairs. At $x=x_{ij}$, the modulus equals $|\sin(\pi x)/(K\sin(\pi x/K))|$, extended by one at zero. This converges uniformly to $|s(x)|$ on $[0,A]$. The number of retained points is tight by the pair mean. Section 4 and continuity of the finite product, with zero probability of an endpoint atom for $\Pi$, imply convergence of this product to $\prod_{x\in\Pi,\ x\le A}(1-s(x)^2)$.

**Removing the cutoff.** Write $H=G-B$. For $d_{ij}>0$, $\sin(\pi d_{ij})\ge2d_{ij}$, hence $|G_{ij}|\le1/(2Kd_{ij})$. Integrating its square against the exact density $2$ of $d_{ij}$ and counting the $k(k-1)$ ordered pairs gives
\[
 \mathbb E\|H\|_F^2\le\frac{1}{2A}.
\]
Choose $0<\epsilon<1$. The expected number of pairs with $x_{ij}<\epsilon$ is at most $\epsilon$. Exclude that event and a failure of the matching. Then $B\ge c_\epsilon I$ for all sufficiently large $k$, uniformly in $A$. Indeed on $[\epsilon,1]$ the uniform kernel limit has modulus strictly below one, and on $x\ge1$ the modulus is at most $1/(2x)\le1/2$. These control the smallest eigenvalue $1-|G_{ij}|$ of each retained block.

If $\|H\|_F<c_\epsilon/2$, every $B+uH$ for $0\le u\le1$ has smallest eigenvalue at least $c_\epsilon/2$. For $g(u)=\log\det(B+uH)$ one has $g'(0)=\operatorname{tr}(B^{-1}H)=0$ because $H$ vanishes on all the blocks supporting $B^{-1}$. Differentiating once more and bounding the squared Frobenius norm of $(B+uH)^{-1/2}H(B+uH)^{-1/2}$ gives $|g''(u)|\le4\|H\|_F^2/c_\epsilon^2$. Consequently $|\log\det G-\log\det B|\le2\|H\|_F^2/c_\epsilon^2$. Both determinants lie in $[0,1]$ on this event by Hadamard, so this also bounds their absolute difference. For any fixed tolerance the probability of exceeding it therefore has $\limsup_{k\to\infty}$ at most $\epsilon+O_{\epsilon,\mathrm{tolerance}}(1/A)$, by Markov's inequality and the matching bound. Sending $A$ to infinity and then $\epsilon$ to zero gives (4) by approximation in distribution.

**Moments and limitation.** Almost surely $\Pi$ is finite on $(0,1]$, misses zero, and $\sum_{x\in\Pi,\ x>1}s(x)^2$ is finite because its expectation is the finite integral of $s^2$ on $(1,\infty)$. Thus the product in (4) exists and is positive. Since $0\le D_k\le1$, bounded continuous convergence gives convergence of all positive moments. For a step function taking values $f_j\in[0,1]$ on disjoint intervals of lengths $l_j$, independent Poisson counts give expected product $\exp(\sum l_j(f_j-1))$. Approximating $(1-s^2)^z$ on finite intervals and letting the cutoff increase proves (5). The integral is finite since the integrand is bounded near zero and $O_z(x^{-2})$ at infinity. For $z=1$, $\int_0^\infty s^2=1/2$ by Plancherel applied to the unit-interval indicator. For $z=2$, $\int_0^\infty s^4=1/3$ by Plancherel for the convolution of that indicator with its reflection, the triangular density of squared integral $2/3$. Hence $\mathbb E D^2=e^{-2/3}$ and $\operatorname{Var}(D)=e^{-2/3}-e^{-1}>0$. This first-stage law concerns a Haar-distributed initial phase. The [logarithmic moment paper](affine-log-moments.md) controls the small determinants and proves convergence of the mean logarithm and all its positive absolute moments.

**Exact finite controls.** The [checker](../tools/check_affine_collisions.py) partitions the circle into intervals of constant cell labels and independently conditions on the leading digit strata. It also integrates squared Gram determinants by prime-field quadrature and checks the integer Laurent coefficients directly. The first two moments at $k=4$ are exactly $1365/2048$ and $77144795/134217728$. Equations (4) and (5) concern a limit in distribution and use the analytic estimates above.

**Literature.** The scaling here samples $k$ points on one orbit of the map with multiplier $K=k^2$, with the multiplier changing with sample size. Research on shortest returns for a fixed expanding system and on random Vandermonde matrices with independent phases provides related settings. Priority for the determinant law in (4) has not been established. [Almost sure orbits closeness](https://arxiv.org/abs/2510.13277) · [Ryan and Debbah on Gram moments](https://arxiv.org/abs/0802.3570) · [Tucci and Whiting on Vandermonde singular values](https://arxiv.org/abs/1202.3184)
