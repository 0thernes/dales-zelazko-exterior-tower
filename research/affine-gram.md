# The first exterior block on the affine Fourier orbit

Fix an integer $k\ge3$, put $K=k^2$, and set $t_i=K^it\bmod1$ for $0\le i<k$. In $\mathbb C^K$, take the unit vectors

$$
u_i=K^{-1/2}(e^{2\pi i a t_i})_{0\le a<K}.
$$

Let $G(t)$ be their Gram matrix, $D_*=\max_{t\in\mathbb R/\mathbb Z}\det G(t)$, and $\delta_k=-\log D_*$. This note estimates the optimum of this single block. It applies the upper bound in Corollary 6 of the companion paper. The conclusion concerns the first exterior stage of the credited construction. [Generator-change paper, §6](../papers/generator-changes/generator-changes.pdf) · [Affine tensor and its disk spectrum](matrix-images.md)

## Contents

1. [Finite bounds and their asymptotic constant](#1-finite-bounds-and-their-asymptotic-constant)
2. [The actual first-stage parameter](#2-the-actual-first-stage-parameter)
3. [Reproducibility and context](#3-reproducibility-and-context)

## 1. Finite bounds and their asymptotic constant

For every $k\ge3$,

$$
\begin{aligned}
\frac{(1-1/k)^2}{K^2}\sum_{r=1}^{k-2}r K^{-2/r}
&\le \delta_k\\
&\le -\log\!\left[(1-1/K)^{k-1}(1+(k-1)/K)\right]\\
&\le \frac{(k-1)^2+(k-1)/(1-1/K)}{2K^2}
<\frac1{2k^2}.
\end{aligned}
\tag{1}
$$

In particular $2k^2\delta_k\to1$, with relative error $O(\log k/k)$.

**Trial orbit.** Let $q=k+1$, and take $t=1/[q(K-1)]$. Since $q\mid(K-1)$, the $k$ successive orbit points are $t+i/q\bmod1$. In fact $Kt=t+1/q$, and $K i/q=i/q\bmod1$. For two distinct points, summing the $K$ characters in their inner product gives $1$ before division by $K$. The first $K-1$ terms split into whole periods. The last term is 1. Thus the trial Gram matrix has diagonal one, every off-diagonal entry $1/K$, and eigenvalues $1-1/K$ with multiplicity $k-1$ and $1+(k-1)/K$ once. This proves the logarithmic upper bound. Use $-\log(1-x)\le x+x^2/[2(1-x)]$ and $\log(1+y)\ge y-y^2/2$ at $x=1/K$, $y=(k-1)/K$ for the rational upper bound. Its numerator is $k(k-1)+1/(k+1)<k^2$.

**All optimizing orbits.** Compactness supplies an optimizer, and the trial determinant is positive. Let $\lambda_i$ denote its Gram eigenvalues. Since the trace is $k$, for $\phi(x)=x-1-\log x$,

$$
\sum_i\phi(\lambda_i)=\delta_k,\qquad
\phi(x)\ge\frac{(x-1)^2}{2\max(1,x)^2}\quad (x>0).
\tag{2}
$$

The second inequality follows by integrating $\phi''(x)=1/x^2$ between $x$ and 1 with the Taylor weight. Each summand is nonnegative. The strict trial bound $\delta_k<1/(2k^2)$ therefore places all eigenvalues between $1-1/k$ and $(1-1/k)^{-1}$. In particular
$\|G-I\|_{\rm op}\le1/(k-1)$, which bounds every off-diagonal entry in modulus.

For $i\ne j$, $t_i\ne t_j$ because $\det G>0$. Writing $s_{ij}=|\sin\pi(t_i-t_j)|$, the geometric series gives

$$
|G_{ij}|=\frac{|\sin\pi K(t_i-t_j)|}{K s_{ij}}.
$$

If the circular distance between two points were at most $1/(2K)$, this modulus would be at least $2/\pi$, by $\sin x\ge2x/\pi$ on $[0,\pi/2]$ and $\sin x\le x$. This exceeds $1/(k-1)$. It follows that all $s_{ij}\ge1/K$, using $\sin(\pi y)\ge2y$ for $0\le y\le1/2$.

Fix $1\le d\le k-2$ and write $r=k-d-1$. For $0\le i<r$, both $i+1$ and $i+d+1$ lie within the sampled orbit segment. Thus

$$
\prod_{i=0}^{r-1}|G_{i,i+d}|=K^{-r}\frac{s_{r,r+d}}{s_{0,d}}\ge K^{-r-1}.
\tag{3}
$$

The arithmetic–geometric mean inequality gives
$\sum_{i=0}^{r-1}|G_{i,i+d}|^2\ge rK^{-2-2/r}$. Each counted entry above the main diagonal has a conjugate below it, so $\|G-I\|_F^2\ge(2/K^2)\sum_{r=1}^{k-2}r K^{-2/r}$ for the Frobenius norm. Now (2) gives $\delta_k\ge(1-1/k)^2\|G-I\|_F^2/2$. This completes (1).

**Asymptotic check.** Since $r e^{-2\log(K)/r}\ge r-2\log K$, the lower bound in (1) gives

$$
2k^2\delta_k\ge (1-1/k)^2(1-2/k)(1-(1+4\log K)/k).
\tag{4}
$$

For positive factors this is at least $1-(5+8\log k)/k$. Together with $2k^2\delta_k<1$, this proves the stated constant. The trial eigenvalues give an independent check on the coefficient. Expanding $-(k-1)\log(1-k^{-2})-\log(1+(k-1)k^{-2})$ gives $(k-1)k/(2k^4)+O(k^{-3})$. The linear terms cancel.

## 2. The actual first-stage parameter

For the supplied tower, let $R$ denote the affine tensor's disk radius and $\rho$ the joint spectral radius of its two original generators in the Hilbert-fiber norm. Here $k=2^{4m_1}$, $m_1\ge128$, $B_1=8m_1$ and $L_1=kB_1$. In particular $k\ge2^{512}$. The error $(5+8\log k)/k$ is decreasing on this interval. Because $\log 2<7/10$, its value at $2^{512}$ is less than $2^{-500}$. Thus

$$
\frac{1-2^{-500}}{2k^2}<\delta_k<\frac1{2k^2}.
\tag{5}
$$

The upper reduction in the logarithm of the radius is $\delta_k/(2L_1)$ exactly when the pointwise first-stage optimum is used and only Hadamard estimates are made at later stages. Indeed the first-stage projector norm squared for the unnormalized packets is $K^k\det G(t)/k!$. Replacing the unrestricted first-stage maximum in the propagated bound therefore multiplies $\sqrt2\,\rho$ by $e^{-\delta_k/(2L_1)}$.

Set $p_j=\prod_{i=0}^{k_j-1}(1-i/k_j^2)$ as in the companion paper. Its exact radius formula and its entropy limit give

$$
\log(\sqrt2\,\rho)=\frac12\sum_{j\ge1}\frac{-\log p_j}{L_j}
\ge\frac{-\log p_1}{2L_1}
\ge\frac{1-1/k}{4L_1}.
$$

The last inequality uses $-\log(1-x)\ge x$. Thus the first-stage improvement consumes a fraction less than $1/[k(k-1)]$ of $\log(\sqrt2\,\rho)$, and the resulting **upper bound** remains at least

$$
\exp\left(\frac{1-1/k-1/k^2}{4L_1}\right)>1.
\tag{6}
$$

This lower estimate concerns the numerical value of that particular upper bound. The strict lower bound $R>1$ follows from a separate Haar-average argument. [Endpoint proof](affine-endpoint.md) For $k\ge2^{512}$, the inexpensive logarithm-free lower bound for $\delta_k$ in (5) supplies a concrete improved upper bound $R\le\sqrt2\,\rho\exp[-(1-2^{-500})/(4k^2 L_1)]$.

## 3. Reproducibility and context

Run `python -B tools/check_affine_gram.py` from the repository root using Python 3.9 or later. It checks the trial phases as rational residues, the exact character cancellations, rational Gram determinants using elimination, the telescoping identity after clearing its denominator in finite cyclic group rings, and the printed-parameter estimates. The proof covers all real phases. [Exact checker](../tools/check_affine_gram.py)

The exterior tower is due to faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. The generator-change paper gives the variational radius argument used in §2. [Submitted proof](https://github.com/lefttosolve2/open-math-agents/pull/227766)

The use of Dirichlet kernels, wrap-around node separation, and singular-value bounds for rectangular Fourier–Vandermonde matrices has extensive prior literature. Aubel and Bölcskei develop such estimates via the large sieve. Here it is the orbit condition $t_{i+1}=Kt_i$ that produces the exact telescoping identity (3). A targeted search did not establish publication priority for estimate (1). [Aubel and Bölcskei](https://arxiv.org/abs/1701.02538)
