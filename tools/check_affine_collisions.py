"""Exact small-orbit controls for the Haar collision and Gram determinant laws."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, prod


def direct_cell_collision(k, q):
    """Partition the circle where all qK-cell labels are constant."""
    base = k * k
    cell_count = q * base
    interval_count = q * base**k
    divisors = [base**i for i in range(k)]
    collisions = sum(
        len({(interval // divisor) % cell_count for divisor in divisors}) < k
        for interval in range(interval_count)
    )
    return Fraction(collisions, interval_count)


def falling(n, r):
    return prod(n - i for i in range(r))


def stratified_cell_collision(k, q):
    """Condition on the top digit strata of the first k+1 base-K digits."""
    base = k * k
    if base % q:
        raise ValueError("q must divide k squared")
    size = base // q
    ways = 0
    for digits in product(range(q), repeat=k + 1):
        counts = Counter(zip(digits, digits[1:]))
        ways += prod(falling(size, n) for n in counts.values())
    return 1 - Fraction(ways, q**(k + 1) * size**k)


def gram_coefficients(k):
    """Leibniz expansion of the unnormalized Fourier Gram determinant."""
    base = k * k
    powers = [base**i for i in range(k)]
    coefficients = Counter()
    for order in permutations(range(k)):
        inversions = sum(order[i] > order[j] for j in range(k) for i in range(j))
        sign = (-1)**inversions
        steps = [powers[order[i]] - powers[i] for i in range(k)]
        for digits in product(range(base), repeat=k):
            coefficients[sum(a * step for a, step in zip(digits, steps))] += sign
    return {exponent: value for exponent, value in coefficients.items() if value}


def collision_prefactor(k):
    """Return C_k/(2*pi)^(k*(k-1)) from the discrete Gram polynomial norms."""
    base = k * k
    orbit_vandermonde = base**comb(k, 3) * prod(
        (base**d - 1)**(k - d) for d in range(1, k)
    )
    normalized_norms = prod(
        Fraction(comb(base + j, 2*j + 1), comb(2*j, j)) for j in range(k)
    )
    return Fraction(orbit_vandermonde**2, base**k) * normalized_norms


def check_prefactor_moment_matrix(k):
    """Independent integer Hankel determinant via fraction-free elimination."""
    base = k * k
    moments = [sum(a**j for a in range(base)) for j in range(2*k - 1)]
    matrix = [[moments[i+j] for j in range(k)] for i in range(k)]
    previous = 1
    for i in range(k - 1):
        # All leading minors are positive Gram determinants on distinct nodes.
        pivot = matrix[i][i]
        for r in range(i + 1, k):
            for c in range(i + 1, k):
                numerator = pivot * matrix[r][c] - matrix[r][i] * matrix[i][c]
                matrix[r][c], remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError("inexact fraction-free elimination")
        previous = pivot
    orbit = [base**i for i in range(k)]
    orbit_vandermonde = prod(v-u for u, v in combinations(orbit, 2))
    independent = Fraction(
        orbit_vandermonde**2 * matrix[-1][-1],
        base**k * prod(factorial(j) for j in range(k))**2,
    )
    if independent != collision_prefactor(k):
        raise AssertionError(("Hankel determinant and closed product", k))


def check_full_collision(k, coefficients):
    """Compare derivatives in the angle variable with a sum of squared minors."""
    base = k * k
    pairs = comb(k, 2)
    order = 2 * pairs
    for degree in range(order):
        if sum(c * h**degree for h, c in coefficients.items()) != 0:
            raise AssertionError(("premature nonzero collision moment", k, degree))
    moment = sum(c * h**order for h, c in coefficients.items())
    scaled_derivative = (-1)**pairs * moment * prod(factorial(i) for i in range(k))**2

    def vandermonde(values):
        return prod(b - a for a, b in combinations(values, 2))

    orbit = tuple(base**i for i in range(k))
    squared_minors = sum(vandermonde(digits)**2 for digits in combinations(range(base), k))
    expected = factorial(order) * vandermonde(orbit)**2 * squared_minors
    if scaled_derivative != expected or expected <= 0:
        raise AssertionError(("full-collision leading coefficient", k))
    direct = Fraction((-1)**pairs * moment, factorial(order) * base**k)
    if direct != collision_prefactor(k):
        raise AssertionError(("Laurent derivative and closed product", k))
    print(f"k={k}: {comb(base, k)} squared minors, first nonzero derivative at order {order}")


def determinant_mod(matrix, prime):
    """Gaussian elimination in the prime field; handle singular frequencies."""
    a = [row[:] for row in matrix]
    result = 1
    for col in range(len(a)):
        pivot_row = next((i for i in range(col, len(a)) if a[i][col] % prime), None)
        if pivot_row is None:
            return 0
        if pivot_row != col:
            a[col], a[pivot_row] = a[pivot_row], a[col]
            result = -result
        pivot = a[col][col] % prime
        result = result * pivot % prime
        if col + 1 == len(a):
            break
        inverse = pow(pivot, -1, prime)
        for i in range(col + 1, len(a)):
            ratio = a[i][col] * inverse % prime
            for j in range(col + 1, len(a)):
                a[i][j] = (a[i][j] - ratio * a[col][j]) % prime
    return result


def goldilocks_field():
    """Certify primality by exhibiting a unit of order p-1."""
    prime, generator = 2**64 - 2**32 + 1, 7
    factors = (2, 3, 5, 17, 257, 65537)
    if 2**31 * prod(factors) != prime - 1 or any(
        q % divisor == 0 for q in factors for divisor in range(2, isqrt(q) + 1)
    ):
        raise AssertionError("incomplete prime factorization of p-1")
    if pow(generator, prime - 1, prime) != 1 or any(
        pow(generator, (prime - 1) // q, prime) == 1 for q in factors
    ):
        raise AssertionError("generator does not have order p-1")
    # This unit has p-1 distinct powers. A composite p has fewer than p-1 units.
    return prime, generator


def quadrature_parameters(k):
    if k < 2:
        raise ValueError("the Gram check needs at least two packets")
    base = k * k
    powers = [base**i for i in range(k)]
    # For m positive differences the sum is at most the largest m powers minus
    # the smallest m powers. That bound is maximal at floor(k/2); reversal
    # attains it. Digits range from 0 to base-1. Negative lags are symmetric.
    degree_bound = (base - 1) * sum(
        powers[-i - 1] - powers[i] for i in range(k // 2)
    )
    return powers, degree_bound, 1 << (2 * degree_bound).bit_length()


def quadrature_moments(k):
    """Integrate the two Laurent polynomials exactly via finite-field quadrature."""
    base = k * k
    prime, generator = goldilocks_field()
    powers, _, nodes = quadrature_parameters(k)
    if (prime - 1) % nodes or base**(2*k) >= prime:
        raise ValueError("the fixed prime cannot certify this instance")
    root = pow(generator, (prime - 1) // nodes, prime)
    if pow(root, nodes, prime) != 1 or pow(root, nodes // 2, prime) == 1:
        raise AssertionError("quadrature root has incorrect order")
    kernel = []
    point = 1
    for _ in range(nodes):
        # Horner evaluation also covers the geometric sum at point=1.
        value = 1
        for _digit in range(1, base):
            value = (value * point + 1) % prime
        kernel.append(value)
        point = point * root % prime
    sums = [0, 0]
    for node in range(nodes):
        matrix = [[kernel[(node * (v - u)) % nodes] for v in powers] for u in powers]
        d = determinant_mod(matrix, prime)
        sums[0] += d
        sums[1] += d*d
    # Nonconstant frequencies have modulus less than nodes. The integer
    # constant terms are in [0,base**(2*k)] by Hadamard on the unit circle.
    return tuple(value * pow(nodes, -1, prime) % prime for value in sums)


def main():
    for k in range(2, 17):
        check_prefactor_moment_matrix(k)
    print("k=2..16: closed full-collision prefactors match integer Hankel determinants")
    for k, q, expected in [
        (2, 2, Fraction(1, 8)), (3, 3, Fraction(25, 243)),
        (4, 2, Fraction(707, 4096)), (4, 4, Fraction(719, 8192)),
    ]:
        if not direct_cell_collision(k, q) == stratified_cell_collision(k, q) == expected:
            raise AssertionError(("cell probability", k, q))
        print(f"k={k}, q={q}: Haar cell-collision probability {expected}")
    second_moments = {2: Fraction(43, 64), 3: Fraction(106456, 177147),
                      4: Fraction(77144795, 134217728)}
    for k, expected_second in second_moments.items():
        base = k*k
        c = gram_coefficients(k)
        check_full_collision(k, c)
        if any(c.get(-h) != value for h, value in c.items()):
            raise AssertionError("Gram determinant is not real on the circle")
        _, degree_bound, nodes = quadrature_parameters(k)
        if max(map(abs, c)) > degree_bound:
            raise AssertionError(("underestimated quadrature degree", k))
        first, second = quadrature_moments(k)
        if (first, second) != (c[0], sum(x*x for x in c.values())):
            raise AssertionError(("constant-term mismatch", k))
        if first != falling(base, k):
            raise AssertionError(("Parseval mean", k))
        if Fraction(second, base**(2*k)) != expected_second:
            raise AssertionError(("normalized Haar second moment", k))
        print(f"k={k}, {nodes} nodes: E[D]={Fraction(first,base**k)}, E[D²]={expected_second}")


if __name__ == "__main__":
    main()
