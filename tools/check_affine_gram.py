"""Exact finite controls for the affine Fourier first-stage determinant note."""

from collections import Counter
from fractions import Fraction as F
from math import gcd
from operator import index


def determinant(matrix):
    work = [[F(entry) for entry in row] for row in matrix]
    if any(len(row) != len(work) for row in work):
        raise ValueError("determinant requires a square matrix")
    result = F(1)
    for column in range(len(work)):
        pivot_row = next((r for r in range(column, len(work)) if work[r][column]), None)
        if pivot_row is None:
            return F(0)
        if pivot_row != column:
            work[column], work[pivot_row] = work[pivot_row], work[column]
            result = -result
        pivot = work[column][column]
        result *= pivot
        for row in range(column + 1, len(work)):
            multiplier = work[row][column] / pivot
            for item in range(column + 1, len(work)):
                work[row][item] -= multiplier * work[column][item]
    return result


def log_bounds(value, terms=12):
    """Bound log(value) by the atanh series with an exact geometric tail."""
    value = F(value)
    terms = index(terms)
    if value <= 0 or terms < 1:
        raise ValueError("log bounds require a positive value and at least one term")
    if value < 1:
        lower, upper = log_bounds(1 / value, terms)
        return -upper, -lower
    ratio = (value - 1) / (value + 1)
    lower = 2 * sum(ratio**j / j for j in range(1, 2 * terms, 2))
    tail = 2 * ratio ** (2 * terms + 1) / ((2 * terms + 1) * (1 - ratio**2))
    return lower, lower + tail


def check_trial(k):
    K, q = k**2, k + 1
    phase_den = q * (K - 1)
    residues = [pow(K, i, phase_den) for i in range(k)]
    assert residues == [(1 + i * (K - 1)) % phase_den for i in range(k)]
    gram = []
    for i in range(k):
        row = []
        for j in range(k):
            if j == i:
                row.append(F(1))
                continue
            step = ((residues[j] - residues[i]) // (K - 1)) % q
            # Off-diagonal characters must be nontrivial for a complete period
            # to cancel. A trivial character would contribute 1 instead of 1/K.
            assert step == (j - i) % q and step != 0
            period = q // gcd(q, step)
            frequencies = Counter(a * step % q for a in range(K))
            assert len(frequencies) == period
            assert all(
                count == (K - 1) // period + int(label == 0)
                for label, count in frequencies.items()
            )
            # The complete set of period-th roots sums to zero. Only 1 remains.
            row.append(F(1, K))
        gram.append(row)
    predicted = (1 - F(1, K)) ** (k - 1) * (1 + F(k - 1, K))
    assert determinant(gram) == predicted
    trial_upper = (F((k - 1) ** 2) + F(k - 1) / (1 - F(1, K))) / (2 * K**2)
    assert log_bounds(1 / predicted)[1] < trial_upper < F(1, 2 * k**2)
    return k * (k - 1)


def check_telescope(k, modulus):
    # Group ring Z[X]/(X^modulus - 1), coefficient vectors indexed by exponent.
    K = k**2
    tests = 0
    for d in range(1, k - 1):
        h = (pow(K, d, modulus) - 1) % modulus
        product = Counter({0: 1})
        for r in range(1, k - d):
            step = h * pow(K, r - 1, modulus) % modulus
            packet = Counter(a * step % modulus for a in range(K))
            new_product = Counter()
            for x, cx in product.items():
                for y, cy in packet.items():
                    new_product[(x + y) % modulus] += cx * cy
            product = new_product
            end = h * pow(K, r, modulus) % modulus
            for t in range(modulus):
                # (1-X^h)Π_i (Σ_{a<K} X^(a h K^i)) = 1-X^(h K^r).
                assert product[t] - product[(t - h) % modulus] == int(t == 0) - int(
                    t == end
                )
            tests += 1
    return tests


def check_constants():
    # Independently control the logarithmic defect by a strictly rational bracket.
    for k in [2**j for j in range(2, 15)]:
        K = k**2
        log_k_upper = F(7, 10) * (k.bit_length() - 1)
        coarse = 1 - (5 + 8 * log_k_upper) / k
        if coarse > 0:
            product = (
                (1 - F(1, k)) ** 2 * (1 - F(2, k)) * (1 - (1 + 8 * log_k_upper) / k)
            )
            assert coarse <= product < 1
        trial_log = (
            -(k - 1) * log_bounds(1 - F(1, K))[1] - log_bounds(1 + F(k - 1, K))[1]
        )
        assert 0 < 2 * k * k * trial_log < 1
        # Explicit first-order comparison with the rational trial lower enclosure.
        assert trial_log >= F((k - 1) * k, 2 * K * K) - F((k - 1) ** 3, 3 * K**3)
    k = 2**512
    assert log_bounds(F(2))[1] < F(7, 10)
    relative_error_cap = (5 + 8 * 512 * F(7, 10)) / k
    assert relative_error_cap < F(1, 2**500)
    removed_fraction = F(1, k * (k - 1))
    assert removed_fraction < F(1, 2**1023)
    assert 1 - F(1, k) - F(1, k * k) > 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    pairs = sum(check_trial(k) for k in range(3, 24))
    products = sum(
        check_telescope(k, p) for k in range(3, 16) for p in (11, 17, 23, 31, 43)
    )
    check_constants()
    print(f"{pairs} off-diagonal trial character sums, 21 rational Gram determinants")
    print(f"{products} cyclic group-ring telescoping identities")
    print(
        "13 rational constant controls, printed k >= 2^512 relative-error and budget bounds"
    )
