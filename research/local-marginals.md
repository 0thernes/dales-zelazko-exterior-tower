# The first detectable correlation in the exterior-tower shift

Let \(\mu\) denote the unique shift-invariant measure of maximal entropy on the two-sided binary support shift of the exterior tower. For the least first-stage multiplier, its first 1,024 consecutive bits are independent fair bits. At 1,025 bits an endpoint correlation of exactly \(-1/[2^{512}(2^{512}+1)]\) appears. This note gives the entire distribution at the first exceptional length, along with an exact formula for finite marginals at higher stages.

## Contents

1. [The finite law at every fixed length](#the-finite-law-at-every-fixed-length)
2. [The first exceptional binary window](#the-first-exceptional-binary-window)
3. [Finite checks, attribution and scope](#finite-checks-attribution-and-scope)

## The finite law at every fixed length

Write \(L_j\) for the length of a stage-\(j\) exterior block, \(W_j\) for its set of supported coordinate words, and \(q_j\) for the number of exterior basis labels. Set \(L_0=1\), \(W_0=\{0,1\}\). At stage \(j+1\) a packet consists of \(r_{j+1}\) stage-\(j\) blocks, with packet length \(B_{j+1}=r_{j+1}L_j\). Each stage-\((j+1)\) block is a wedge of \(k_{j+1}\) packets. The measure \(\nu_j\) concatenates independent uniform \(W_j\)-words in both directions and gives the origin a uniform phase modulo \(L_j\). For a measure \(\eta\), let \(\eta_n\) be its marginal on coordinates \(0,\ldots,n-1\). The basis construction and the existence and uniqueness of \(\mu\) are proved in the [support-shift note, §§2 and 8](pdf-audit.md#8-the-unique-measure-of-maximal-entropy).

**Exact finite marginal theorem.** For every \(j\ge0\),

\[
 1\le n\le B_{j+1}-L_j+1 \quad\Longrightarrow\quad \mu_n=(\nu_j)_n .
\]

To sample one uniform \(W_{j+1}\)-word, first draw \(k_{j+1}\) ordered distinct packet labels uniformly without replacement from \(\{1,\ldots,q_j\}^{r_{j+1}}\). A packet label specifies one basis label for each of its lower blocks. For each occurrence of a lower label, independently draw a uniform word in that basis vector's support. This produces the desired uniform law because the basis supports are disjoint and of the same size, and the ordered packet labels are recoverable from the resulting word. The signs in the exterior tensor affect coefficients. Each admissible ordering contributes to its own disjoint set of coordinates. [Exterior basis construction](pdf-audit.md#2-an-aligned-exterior-basis)

Put \(L=L_j\) and \(r=r_{j+1}\). A window in the stated range meets at most \(r\) consecutive lower blocks in each alignment, including the partial blocks at its ends. Indeed its last coordinate has offset at most \(L-1+n-1\le rL-1\) from the beginning of the first lower block it meets. If all the lower blocks are in one packet, the observed lower labels are independent and uniform.

Suppose the window crosses a packet boundary. It reads a suffix of the first packet's list of lower labels and a prefix of the second. Since it reads at most \(r\) lower blocks, the index sets of this suffix and prefix are disjoint inside \(\{1,\ldots,r\}\). For packets belonging to different upper blocks of the independent \(\nu_{j+1}\) process, the two labels are independent. For packets in the same upper block, their law is that of two independent uniform packet labels conditioned on being unequal. Under independence their observed components are independent uniform lower labels. Conditional on equality, the observed components on the two sides are still independent and uniform, as they are disjoint components of a single uniform product label. The conditional law under inequality must therefore have that same observed marginal. Given the labels, the realized lower words are sampled independently on all the observed blocks. After averaging over the uniform phase, which projects to a uniform phase modulo \(L\), this proves \((\nu_{j+1})_n=(\nu_j)_n\).

The cutoff just proved is at most \(B_{j+1}\le L_{j+1}\). The next cutoff \((r_{j+2}-1)L_{j+1}+1\) exceeds \(L_{j+1}\) since all \(r_i\ge2\). Thus \((\nu_i)_n=(\nu_j)_n\) for all \(i\ge j\). The compactness and entropy argument in the support-shift note identifies every weak limit of \(\nu_i\) with \(\mu\). This proves the theorem. For a specified \(n\), the first stage meeting the displayed bound gives a finite, exact law. A higher-stage cutoff need not be the earliest length where that stage changes the distribution.

**Corollary.** The measure \(\mu\) has full topological support on \(X\). The shift \(X\) is topologically transitive, and every proper nonempty closed shift-invariant subset \(Y\) has strictly smaller topological entropy.

Indeed, let \(w\) be any legal length-\(n\) word in \(X\), and choose \(j\) large enough that \(\mu_n=(\nu_j)_n\). Since \(X\subset X_j\), some alignment and some finite list of \(W_j\)-blocks realize \(w\). Their joint probability under the independent uniform stage-\(j\) law, including the chosen phase, is positive. Thus \(\mu\) gives positive probability to each nonempty cylinder. Its uniqueness as a maximizing measure implies ergodicity, since entropy is affine under ergodic decomposition and its components also attain the maximum almost everywhere. Given two nonempty relatively open sets, ergodicity and their positive measures give an iterate of the first meeting the second. This proves transitivity.

For a nonempty finite-alphabet subshift \(Y\), a maximizing measure exists. For example, place the uniform law on its length-\(n\) words, extend each word to a point of \(Y\), and average over the first \(n\) shifts. A weak limit is invariant. The block-entropy inequality in §9 of the support-shift note, applied to these words, shows that its entropy is at least \(\lim_n n^{-1}\log|\mathcal L_n(Y)|=h(Y)\), hence equal to it. If \(h(Y)=h(X)\), this measure on \(Y\) must be \(\mu\), contradicting full support when \(Y\) is proper. In particular, forbidding any legal word either empties the resulting shift or strictly lowers its entropy. [Block-entropy argument](pdf-audit.md#9-word-norm-moments-and-limiting-statistics)

## The first exceptional binary window

Put \(B=B_1=8m_1\), \(k=k_1=2^{4m_1}\), and \(Q=2^B=k^2\). For \(\sigma(b)=(-1)^b\), the first two regimes are

\[
\begin{aligned}
\mu_n(w)&=2^{-n} &&(1\le n\le B),\\
\mu_{B+1}(w)&=2^{-(B+1)}
 \left(1-\frac{\sigma(w_0)\sigma(w_B)}{k(k+1)}\right)
 &&(w\in\{0,1\}^{B+1}).
\end{aligned}
\]

The first identity is the theorem with \(j=0\). For the second identity use \(j=1\), since \(B+1\le L_1=kB\) and the stage-two cutoff exceeds \(L_1\). Every \(B+1\) window of \(\nu_1\) meets two consecutive packets. The endpoints occupy the same component index in the two packets. The intervening \(B-1\) letters use each of the other component indices exactly once. A uniform phase puts the boundary between these packets at a wedge boundary with probability \(1/k\), where the packets are independent uniform labels. In the remaining phases they belong to the same wedge and have the independent-packet law conditioned on inequality.

For independent packet labels, let \(E\) be their equality event, of probability \(1/Q\). Without conditioning, the window has the fair binary law. Conditional on \(E\), it has equal endpoints and independent fair values for the common endpoint and all the intervening letters. Its density relative to the fair binary law is therefore \(1+\sigma(w_0)\sigma(w_B)\). Subtracting the contribution of \(E\) and dividing by \(1-1/Q\) gives conditional density \(1-\sigma(w_0)\sigma(w_B)/(Q-1)\) under inequality. Mixing the two kinds of boundary gives the formula, since \((1-1/k)/(Q-1)=1/[k(k+1)]\).

In particular the endpoints in sign coordinates have mean zero and covariance \(-1/[k(k+1)]\). The \(B-1\) intervening bits are independent of the endpoint pair and of each other. Windows of length \(B\) are exactly fair, so \(B+1\) is the first length that distinguishes the maximizing law from the fair binary product measure. No claim about independence at arbitrary nonconsecutive coordinate sets follows from the short-window equality.

## Finite checks, attribution and scope

Run the following command from the repository root with Python 3.9 or later.

~~~sh
python -B tools/check_marginals.py
~~~

The verifier expands signed exterior basis vectors in smaller models, checks disjoint coordinate supports, and counts every window of each tested length at every phase using integer multiplicities. It compares all the first-stage cylinder probabilities with the two formulas above for \(B=2,4\). A two-level model uses 2 packets per wedge, 2 lower blocks per packet and 4 letters per lower block. It verifies equality of the two stage laws through length 5, the cutoff in the theorem, including phases straddling an upper-block boundary. At level two its packet alphabet has 36 labels. The finite-law argument allows every wedge size between 2 and the packet alphabet size. These are scaled finite instances. The proof uses the tower's exact parameters without enumerating the \(2^{1024}\) first-stage packets in the minimal example.

The exterior tower is due to faddat, OpenAI Astra, Gemini 4 Neon and the Hydrogen collaborators. The calculation here uses the independently derived support shift and its maximizing measure. Historical priority for these finite marginal formulas and outside replication are undetermined. [Supplied construction and formal submission](https://github.com/lefttosolve2/open-math-agents/pull/227766)
