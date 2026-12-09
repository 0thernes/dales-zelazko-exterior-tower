"""Enclose the limiting Fourier-packet Jensen integral using rational arithmetic.

Write s(x) = sin(pi*x)/(pi*x) and I_n = integral_0^infinity s(x)^(2n) dx.
Expanding -log(1-u)-u into positive terms and applying monotone convergence
at u=s(x)^2 expresses the integral as sum_{n>=2} I_n/n. The value at zero
does not affect the integral.

The Fourier transform with kernel exp(-2*pi*i*x*t) of the unit density on
[-1/2,1/2] is s. Fourier inversion for its 2n-fold convolution therefore
gives 2 I_n as the density at zero. Translating to the sum of 2n uniforms
on [0,1] moves evaluation to n. The volume cut out by sum x_i <= y in the
positive orthant is y^(2n)/(2n)!. Inclusion-exclusion at the upper faces
x_i=1 gives the distribution function as the alternating sum of translated
simplex volumes. Differentiating at y=n gives the integer sum in sinc_moment.
The truncation below uses exact rational moments, including cancellation.

For the tail set a=sqrt(3)/(2*sqrt(pi)) and put t=pi*x. On 0<t<pi one has
sin(t)/t <= exp(-t^2/6). Indeed (1-t^2/3)*sin(t)-t*cos(t) starts at zero
and has derivative (t/3)*(sin(t)-t*cos(t)) >= 0, since the latter bracket
has derivative t*sin(t). Rearranging gives (log(sin(t)/t))' <= -t/3.
Extending the Gaussian integral to infinity gives a/sqrt(n). Integrating
t^(-2n)/pi on (pi,infinity) adds at most pi^(-2n)/(2n-1).

For 0<=t<=sqrt(6), sin(t) >= t-t^3/6. This follows by integrating
cos(t)-1+t^2/2 >= 0, whose second derivative is 1-cos(t) >= 0 and whose
initial value and derivative are zero. Integrating (1-t^2/6)^(2n) on that
interval against dt/pi gives sqrt(6)/(2*sqrt(pi))*Gamma(2n+1)/Gamma(2n+3/2)
by the beta integral. Cauchy-Schwarz in the gamma integral gives
Gamma(2n+3/2) <= sqrt(Gamma(2n+1)*Gamma(2n+2)). Hence I_n >= a/sqrt(n+1/2)
>= (a/sqrt(n))*(1-1/(4n)), by the tangent inequality for (1+y)^(-1/2).

Let S_p = sum_{n>N} n^(-p), L=N+1, B=N+1/2. Integrating x^(-p) on cells
centered at the integers dominates S_p by convexity. Thus S_(3/2) <=
2/sqrt(B) and S_(5/2) <= 2/(3*B^(3/2)). The trapezoidal upper bound on
integrals over [n,n+1], summed from L onward, also gives S_(3/2) >=
(2+1/(2L))/sqrt(L). Consequently the unknown tail is at least
a*(S_(3/2)-S_(5/2)/4) and at most a*S_(3/2)+9^(-N)/8, where the last
summand bounds sum_{n>N} pi^(-2n)/(n*(2n-1)) using pi>3. These bounds
prove integrability at the logarithmic singularity as well as convergence.

See Marengo, Farnsworth and Stefanic, A Geometric Derivation of the
Irwin-Hall Distribution (2017), https://doi.org/10.1155/2017/3571419,
for the simplex derivation of the density.
"""

from fractions import Fraction
from math import factorial, isqrt


def sinc_moment(n):
    """Return the exact half-line integral I_n by central convolution."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    signed_binomial = 1
    density_numerator = 0
    for j in range(n):
        density_numerator += signed_binomial * (n - j) ** (2 * n - 1)
        signed_binomial = -signed_binomial * (2 * n - j) // (j + 1)
    return Fraction(density_numerator, 2 * factorial(2 * n - 1))


def arctan_bounds(denominator):
    """Bound atan(1/denominator) by two successive alternating partial sums."""
    partial = Fraction(0)
    for j in range(12):
        partial += Fraction((-1) ** j, (2 * j + 1) * denominator ** (2 * j + 1))
    return partial, partial + Fraction(1, 25 * denominator**25)


def pi_bounds():
    """Machin's identity follows by taking the tangent of 4 atan(1/5)-atan(1/239)."""
    five_lo, five_hi = arctan_bounds(5)
    other_lo, other_hi = arctan_bounds(239)
    return 16 * five_lo - 4 * other_hi, 16 * five_hi - 4 * other_lo


def sqrt_bounds(value):
    """Enclose a nonnegative rational square root on an exact decimal grid."""
    scale = 10**20
    floor = isqrt(value.numerator * scale**2 // value.denominator)
    return Fraction(floor, scale), Fraction(floor + 1, scale)


def enclosure(cutoff=512):
    """Return lower and upper rational bounds for the improper integral."""
    if cutoff < 1:
        raise ValueError("the cutoff must be positive")
    exact_sum = sum((sinc_moment(n) / n for n in range(2, cutoff + 1)), Fraction(0))
    pi_lo, pi_hi = pi_bounds()
    a_lo, _ = sqrt_bounds(Fraction(3, 4) / pi_hi)
    _, a_hi = sqrt_bounds(Fraction(3, 4) / pi_lo)

    # The lower bound on S_(3/2) uses L, the two upper bounds use B.
    first = cutoff + 1
    inv_sqrt_first_lo, _ = sqrt_bounds(Fraction(1, first))
    _, inv_sqrt_mid_hi = sqrt_bounds(Fraction(2, 2 * cutoff + 1))
    lower_factor = (
        (2 + Fraction(1, 2 * first)) * inv_sqrt_first_lo
        - inv_sqrt_mid_hi**3 / 6
    )
    if lower_factor <= 0:
        raise ArithmeticError("insufficient precision for this cutoff")
    lower = exact_sum + a_lo * lower_factor
    upper = exact_sum + 2 * a_hi * inv_sqrt_mid_hi + Fraction(1, 8 * 9**cutoff)
    return lower, upper


def decimal_endpoint(value, places, *, upward):
    """Round the rational outward, returning an exact fixed-point string."""
    if places < 0:
        raise ValueError("decimal places must be nonnegative")
    scale = 10**places
    whole, remainder = divmod(value.numerator * scale, value.denominator)
    if upward and remainder:
        whole += 1
    if places == 0:
        return str(whole)
    sign = "-" if whole < 0 else ""
    units, digits = divmod(abs(whole), scale)
    return f"{sign}{units}.{digits:0{places}d}"


def main():
    controls = (Fraction(1, 2), Fraction(1, 3), Fraction(11, 40))
    for n, expected in enumerate(controls, 1):
        if sinc_moment(n) != expected:
            raise ArithmeticError(f"independent sinc moment control failed for n={n}")
    cutoff = 512
    lower, upper = enclosure(cutoff)
    lo_text = decimal_endpoint(lower, 8, upward=False)
    hi_text = decimal_endpoint(upper, 8, upward=True)
    if not Fraction(lo_text) <= lower < upper <= Fraction(hi_text):
        raise ArithmeticError("outward rounding failed")
    if not Fraction("0.77565368") <= lower < upper <= Fraction("0.77566073"):
        raise ArithmeticError("computed bounds do not certify the published Jensen interval")
    print(f"Exact sinc moments I_1, I_2, I_3: {', '.join(map(str, controls))}")
    print(f"Exact finite sum through n={cutoff}, rigorously bounded infinite tail")
    print(f"{lo_text} <= limiting Jensen integral <= {hi_text}")


if __name__ == "__main__":
    main()
