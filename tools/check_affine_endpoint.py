"""Exact finite controls for the affine endpoint note. Python 3.9+, standard library."""

import itertools
import json
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd
from operator import index


def require(ok, label):
    if not ok:
        raise ValueError(label)


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def doubling(z):
    real, imag = mul(z[:2], z[:2])
    return real, imag, z[2] ** 2


def fourier(n, z):
    """Integer real and imaginary numerators, a common denominator, and T^n(z)."""
    n = index(n)
    require(n >= 0, "Fourier degree must be nonnegative")
    require(z[0] ** 2 + z[1] ** 2 == z[2] ** 2 and z[2] > 0, "phase is off the circle")
    vector, denominator = [(1, 0)], 1
    for _ in range(n):
        a, b, d = z
        vector = [out for v in vector for out in ((v[0] * d, v[1] * d), mul(v, (a, b)))]
        denominator *= d
        z = doubling(z)
    return vector, denominator, z


def real_basis(rows):
    """Complex sparse rows have coefficients i^e. Realify them and i times them."""
    basis = []
    for terms in rows:
        for turn in (0, 1):
            row = {
                2 * w + (e + turn) % 2: (-1) ** (((e + turn) % 4) // 2)
                for w, e in terms.items()
            }
            for previous, norm in basis:
                scalar = sum(v * row.get(i, 0) for i, v in previous.items())
                if scalar:
                    row = {
                        i: norm * row.get(i, 0) - scalar * previous.get(i, 0)
                        for i in row.keys() | previous.keys()
                    }
                    divisor = gcd(*row.values())
                    row = {i: v // divisor for i, v in row.items() if v}
            if row:
                basis.append((row, sum(v * v for v in row.values())))
    return basis


def squared_projection(basis, vector, denominator):
    return (
        sum(
            (
                F(sum(v * vector[i // 2][i % 2] for i, v in row.items()) ** 2, norm)
                for row, norm in basis
            ),
            F(0),
        )
        / denominator**2
    )


def haar_square(basis, frequencies):
    """Integrate each real linear functional squared by cosine/sine orthogonality."""
    total = F(0)
    for row, norm in basis:
        cosines, sines = Counter(), Counter()
        for i, v in row.items():
            frequency = frequencies[i // 2]
            if i % 2:
                sines[abs(frequency)] += -v if frequency < 0 else v
            else:
                cosines[abs(frequency)] += v
        energy = 2 * cosines[0] ** 2 + sum(a * a for k, a in cosines.items() if k)
        energy += sum(a * a for k, a in sines.items() if k)
        total += F(energy, 2 * norm)
    return total


def phase_rows(offset):
    """On a four-letter segment impose the pair state (01+i10)/sqrt(2)."""
    groups = {}
    for i, word in enumerate(itertools.product((0, 1), repeat=4)):
        pair = word[offset : offset + 2]
        if pair[0] != pair[1]:
            free = word[:offset] + word[offset + 2 :]
            groups.setdefault(free, {})[i] = pair[0]
    return list(groups.values())


def tensor_rows(rows, count):
    for factors in itertools.product(rows, repeat=count):
        terms = {0: 0}
        for factor in factors:
            terms = {
                16 * w + v: (e + f) % 4
                for w, e in terms.items()
                for v, f in factor.items()
            }
        yield terms


def branch_weights(hits):
    """Enumerate ordered histories, using a distinct Fourier segment at every site."""
    active = [(0, F(1), F(1))]
    discarded = F(0)
    for probs in hits:
        following = []
        for i, weight, accepts_only in active:
            p = probs[i]
            following.append((i, weight * p, accepts_only * p))
            if i == 0:
                following.append((1, weight * (1 - p), accepts_only))
            else:
                discarded += weight * (1 - p)
        active = following
    survive = sum(p for _, p, _ in active)
    require(
        survive + discarded == 1, "branch projections fail to partition probability"
    )
    return survive, sum(p for _, _, p in active), len(active)


def phase_controls():
    spaces = [phase_rows(i) for i in (0, 1)]
    local = [real_basis(rows) for rows in spaces]
    # The two local ranges share a nonzero off-diagonal inner product.
    require(
        any(
            sum(v * a.get(i, 0) for i, v in b.items())
            for a, _ in local[0]
            for b, _ in local[1]
        ),
        "orthogonal phases would miss the overlap",
    )
    counts = Counter()
    ranks = []
    witness = {}
    for segments in (1, 2, 3):
        basis = real_basis(
            itertools.chain.from_iterable(tensor_rows(s, segments) for s in spaces)
        )
        n = 4 * segments
        frequencies = [
            sum(bit << i for i, bit in enumerate(w))
            for w in itertools.product((0, 1), repeat=n)
        ]
        rank = F(len(basis), 2)
        require(haar_square(basis, frequencies) == rank, "Parseval rank mismatch")
        ranks.append(int(rank))
        for start in ((3, 4, 5), (-5, 12, 13)):
            vector, den, _ = fourier(n, start)
            exact = squared_projection(basis, vector, den) / (2**n)
            z = start
            hits = []
            for _ in range(segments):
                segment, d, z = fourier(4, z)
                hits.append(
                    tuple(squared_projection(phase, segment, d) / 16 for phase in local)
                )
            survivor, envelope, branches = branch_weights(hits)
            require(0 <= exact <= survivor <= min(1, envelope), "adaptive upper bound")
            require(branches == 1 + segments, "surviving branch count")
            counts["inputs"] += 1
            counts["strict_projection_bounds"] += exact < survivor
            if segments > 1:
                require(
                    len(set(hits)) > 1, "segment Fourier probabilities are constant"
                )
                counts["changing_orbits"] += 1
                counts["frozen_phase_disagreements"] += (
                    survivor != branch_weights([hits[0]] * segments)[0]
                )
                if not witness:
                    scale = 1 << 16
                    witness = {
                        "phase": "(3+4i)/5",
                        "segments": segments,
                        "denominator": scale,
                        "projection_floor": int(scale * exact),
                        "survival_floor": int(scale * survivor),
                        "first_alignment_hit_floors": [
                            int(scale * hit[0]) for hit in hits
                        ],
                    }
    require(
        counts["strict_projection_bounds"] and counts["frozen_phase_disagreements"],
        "weak controls",
    )
    return dict(counts, complex_ranks=ranks, dyadic_witness=witness)


def overlap_squared(u, w, denominator, conjugate):
    products = [mul((a, -b if conjugate else b), y) for (a, b), y in zip(u, w)]
    return F(
        sum(a for a, _ in products) ** 2 + sum(b for _, b in products) ** 2,
        denominator**2,
    )


def wedge_controls():
    # Two packets of two bits each. The packet alphabet has K=4 and wedge order k=2.
    basis = real_basis(
        [{4 * a + b: 0, 4 * b + a: 2} for a, b in itertools.combinations(range(4), 2)]
    )
    words = list(itertools.product((0, 1), repeat=4))
    frequencies = [sum(bit << i for i, bit in enumerate(w)) for w in words]
    rank = haar_square(basis, frequencies)
    wrong_mean = haar_square(basis, [sum(w) for w in words])
    require(rank == 6 and wrong_mean == 0, "dyadic Parseval negative control")
    p = F(3, 4)
    require(rank * 2 / 16 == p, "mean normalized Gram determinant")
    wrong = 0
    for start in ((1, 0, 1), (0, 1, 1), (3, 4, 5), (-5, 12, 13)):
        v, d, _ = fourier(4, start)
        u, du, z = fourier(2, start)
        w, dw, _ = fourier(2, z)

        exact = squared_projection(basis, v, d)
        require(
            exact == (16 - overlap_squared(u, w, du * dw, True)) / 2,
            "Gram determinant vs exterior projection",
        )
        wrong += exact != (16 - overlap_squared(u, w, du * dw, False)) / 2
    require(wrong > 0, "omitted conjugation escaped detection")
    return {
        "parseval_rank": int(rank),
        "aliased_frequency_mean": str(wrong_mean),
        "mean_gram_determinant": str(p),
        "wrong_conjugation_rejected": wrong,
    }


def deviation_controls():
    # Y=1 on 11 and -3 elsewhere; E[Y]=-2. Shift by gamma/2=1.
    # Exp(theta)=4/3, so the moment and every Markov bound are rational.
    base = F(4, 3)
    c = (base**2 + 3 * base**-2) / 4
    require(c < 1, "exponential moment does not contract")
    cases = 0
    dependent = 0
    final = {}
    for h in range(1, 8):
        m = 2 * h
        hist = [Counter(), Counter()]
        all_hits = union = both = 0
        for bits in itertools.product((0, 1), repeat=m + 1):
            hits = [sum(bits[i] * bits[i + 1] for i in range(r, m, 2)) for r in (0, 1)]
            for r in (0, 1):
                hist[r][hits[r]] += 1
            rare = [2 * x >= h for x in hits]
            all_hits += sum(hits) >= h
            union += any(rare)
            both += all(rare)
        size = 2 ** (m + 1)
        cases += size
        for counts in hist:
            for k in range(h + 1):
                require(
                    F(counts[k], size) == F(comb(h, k) * 3 ** (h - k), 4**h),
                    "residue independence",
                )
            actual_mgf = sum(
                F(times, size) * base ** (4 * k - 2 * h) for k, times in counts.items()
            )
            require(actual_mgf == c**h, "residue exponential moment")
        one = sum(F(times, size) for k, times in hist[0].items() if 2 * k >= h)
        require(
            F(all_hits, size) <= F(union, size) <= 2 * one <= 2 * c**h,
            "whole-window union/Markov bound",
        )
        dependent += F(both, size) != one**2
        final = {
            "h": h,
            "whole_event_probability": str(F(all_hits, size)),
            "union_probability": str(F(union, size)),
            "markov_upper": str(2 * c**h),
        }
    require(
        dependent > 0 and 2 * c**7 < 1,
        "dependent classes or nontrivial upper bound missing",
    )
    return {
        "total_binary_strings": cases,
        "moment": str(c),
        "dependent_cross_residue_events": dependent,
        "largest_block": final,
    }


def bernoulli_pressure_control():
    """Exact eight-symbol check for the separate Bernoulli comparison."""
    n = 8
    tilted_mass = F(0)
    tilted_zeros = F(0)
    fair_zeros = F(0)
    max_squared_norm = F(0)
    for word in itertools.product((0, 1), repeat=n):
        zeros = word.count(0)
        squared_norm = F(3**zeros, 2**n)
        mass = squared_norm / 2**n
        tilted_mass += mass
        tilted_zeros += zeros * mass
        fair_zeros += F(zeros, 2**n)
        max_squared_norm = max(max_squared_norm, squared_norm)
    require(tilted_mass == 1, "incorrect normalized Fourier mass in Bernoulli toy")
    require((fair_zeros, tilted_zeros) == (4, 6), "incorrect Bernoulli frequencies")
    # exp(8 * growth) = 3 ** (4 * zero frequency) / 16.
    fair = F(3 ** int(4 * fair_zeros / n), 16)
    tilted = F(3 ** int(4 * tilted_zeros / n), 16)
    peak = F(81, 16)
    require(max_squared_norm == peak**2, "incorrect Bernoulli peak growth")
    require(
        fair == F(9, 16) < 1 < tilted == F(27, 16) < peak,
        "pressure-selected and maximal growth must differ in the Bernoulli toy",
    )
    return {
        "words": 2**n,
        "exp_eight_times_fair_rate": str(fair),
        "exp_eight_times_pressure_rate": str(tilted),
        "exp_eight_times_peak_rate": str(peak),
    }


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "wedge": wedge_controls(),
                "adaptive": phase_controls(),
                "large_deviation_toy": deviation_controls(),
                "bernoulli_comparison": bernoulli_pressure_control(),
            },
            indent=2,
        )
    )
