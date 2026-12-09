"""Enclose the constant in the proposed far-tail law by exact positive moments.

For the rate-one Poisson process on x>0, put s(x)=sin(pi*x)/(pi*x),
A=sqrt(3)/pi, c=A/2 and Y=-sum log(1-s(x)^2). The Poisson Laplace
functional gives K(t)=log E exp(tY)=integral ((1-s^2)^(-t)-1) dx.
The comparison profile v(x)=max(1-(x/A)^2,0) has cumulant
c/(1/2-t)-A. On [0,A], sin(u)/u >= 1-u^2/6 >= 0 (u=pi*x), hence
s^2 >= 1-u^2/3 = v. Outside [0,A] we also have s^2 >= v.

Let b_n=binom(2n,n)/4^n and I_n=integral_0^infty s(x)^(2n) dx.
All coefficients in the binomial expansion of the difference of profiles
are nonnegative and increase to their t=1/2 values as t increases to 1/2.
Monotone convergence and the beta integral b_n*integral v^n=A/(2n+1)
therefore give the finite part

    R = lim [K(t)-c/(1/2-t)] = -A + sum_{n>=1} [b_n I_n - A/(2n+1)].

By gamma log-convexity, Gamma(n+1/2)^2 <= Gamma(n)*Gamma(n+1), so
b_n <= 1/sqrt(pi*n). The sinc bound in check_jensen_limit.py gives
I_n <= sqrt(3)/(2*sqrt(pi*n)) + pi^(-2n)/(2n-1). Thus each difference
is at most c*(1/n-1/(n+1/2)) + 9^(-n). After N terms the tail is in
[0,c/(2N)+9^(-N)/8] by integration of x^(-2) and a geometric sum.

The positive Eulerian recurrence computes the sampled moments independently
of the alternating inclusion-exclusion implementation in check_jensen_limit.
Indeed the central uniform convolution density gives 2 I_n = E(2n-1,n-1)
/(2n-1)! where E(m,k) counts permutations of m symbols with k ascents.
Consequently b_n I_n = n*E(2n-1,n-1)/(4^n*(n!)^2).

The tail theorem predicts P(Y>y) ~ B*y^(-3/4)*exp(-y/2+2*sqrt(c*y)),
where B = exp(R)*c^(1/4)/sqrt(pi). The arithmetic here certifies R and
this expression for B. The tail equivalence itself requires an analytic
argument. No sampled probability or fitted asymptotic enters this check.
"""

from fractions import Fraction

if __package__:
    from .check_jensen_limit import decimal_endpoint, pi_bounds, sqrt_bounds
else:
    from check_jensen_limit import decimal_endpoint, pi_bounds, sqrt_bounds


def partial_sum(cutoff):
    """Return sum b_n I_n and 1+sum 1/(2n+1), the two rational coefficients."""
    if cutoff < 1:
        raise ValueError("the cutoff must be positive")
    previous = [1]
    denominator = 1
    weighted = Fraction(0)
    baseline = Fraction(1)
    for m in range(1, 2 * cutoff):
        # Inserting the largest symbol in a permutation preserves k ascents
        # in k+1 slots or increases k-1 ascents to k in m-k slots.
        row = [(k + 1) * (previous[k] if k < len(previous) else 0)
               + ((m - k) * previous[k - 1] if k else 0)
               for k in range(m)]
        if m % 2:
            n = (m + 1) // 2
            denominator *= 4 * n**2
            weighted += Fraction(n * row[n - 1], denominator)
            baseline += Fraction(1, 2 * n + 1)
        previous = row
    return weighted, baseline


def exp_bounds(value):
    """Enclose exp(value) on [-1,0] with two alternating Taylor partial sums."""
    value = Fraction(value)
    if not -1 <= value <= 0:
        raise ValueError("exponential certificate needs an argument in [-1,0]")
    term = partial = Fraction(1)
    for degree in range(1, 20):
        term *= value / degree
        partial += term
    return partial, partial + term * value / 20


def enclosure(cutoff):
    weighted, baseline = partial_sum(cutoff)
    pi_lo, pi_hi = pi_bounds()
    sqrt3_lo, sqrt3_hi = sqrt_bounds(Fraction(3))
    a_lo, a_hi = sqrt3_lo / pi_hi, sqrt3_hi / pi_lo
    lo = weighted - a_hi * baseline
    hi = weighted - a_lo * baseline + a_hi / (4 * cutoff) + Fraction(1, 8 * 9**cutoff)

    # Short outward-rounded arguments prevent the Taylor terms from raising
    # the large denominators of the exact Eulerian sum to their 20th power.
    exp_lo, _ = exp_bounds(Fraction(decimal_endpoint(lo, 16, upward=False)))
    _, exp_hi = exp_bounds(Fraction(decimal_endpoint(hi, 16, upward=True)))
    sqrt_c_lo, _ = sqrt_bounds(a_lo / 2)
    _, sqrt_c_hi = sqrt_bounds(a_hi / 2)
    fourth_lo, _ = sqrt_bounds(sqrt_c_lo)
    _, fourth_hi = sqrt_bounds(sqrt_c_hi)
    sqrt_pi_lo, _ = sqrt_bounds(pi_lo)
    _, sqrt_pi_hi = sqrt_bounds(pi_hi)
    return (lo, hi), (exp_lo * fourth_lo / sqrt_pi_hi, exp_hi * fourth_hi / sqrt_pi_lo)


def main():
    # I_1=1/2, I_2=1/3 and I_3=11/40 give independent small partial sums.
    if partial_sum(3) != (Fraction(59, 128), Fraction(176, 105)):
        raise ArithmeticError("Eulerian weighted moments or baseline sums differ from controls")
    coarse = enclosure(32)
    fine = enclosure(512)
    controls = (("-0.44223911", "-0.44196989"), ("0.26269889", "0.26276963"))
    for label, (outer_lo, outer_hi), (lo, hi), (published_lo, published_hi) in zip(
        ("Cumulant finite part R", "Far-tail coefficient B"), coarse, fine, controls
    ):
        if not outer_lo < lo < hi < outer_hi:
            raise ArithmeticError(f"enclosures failed to nest for {label}")
        if not Fraction(published_lo) <= lo < hi <= Fraction(published_hi):
            raise ArithmeticError(f"computed bounds fail to certify the stated interval for {label}")
        print(f"{label} in [{decimal_endpoint(lo, 8, upward=False)}, "
              f"{decimal_endpoint(hi, 8, upward=True)}]")


if __name__ == "__main__":
    main()
