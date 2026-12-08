"""Exact modular certificate for d=5, B1=k1=4, r2=3, k2=10.

D=diag(1,2,3,5,7) and P e_j=e_((j+1) mod 5) are integer matrices.
Labels 0..15 denote four-bit words, including leading zeros. All standard
polynomials are unnormalized and have positive sign on the displayed order.
Nonzero residues certify nonzero integer evaluations at this same matrix pair.
Every s4 value is traceless by signed cyclic rotation, so the modular rank
24 lower bound exhausts the real traceless subspace. The analogous rank 25
certifies that pairs of first-stage wedges span all five-by-five matrices.

Each half of the witness contracts one bit of an aligned ten-packet wedge.
Two-block persistence places their concatenation in the stabilized fiber.
At length 959 every alignment contains a full 480-bit stage-two wedge, whose
evaluation vanishes by the Amitsur-Levitzki identity on five-by-five matrices.
"""

from functools import cache
from itertools import combinations, permutations, product
from math import prod

PRIME = 1009
DIM = 5
ZERO = (0,) * 25
IDENTITY = tuple(int(i == j) for i, j in product(range(DIM), repeat=2))
D = tuple((1, 2, 3, 5, 7)[j] if i == j else 0 for i, j in product(range(DIM), repeat=2))
P = tuple(int(i == (j + 1) % DIM) for i, j in product(range(DIM), repeat=2))
BASIS = (
    (0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5), (0, 1, 2, 6), (0, 1, 2, 7),
    (0, 1, 2, 8), (0, 1, 2, 11), (0, 1, 2, 13), (0, 1, 2, 15),
    (0, 1, 3, 4), (0, 1, 3, 7), (0, 1, 3, 11), (0, 1, 3, 13), (0, 1, 3, 14),
    (0, 1, 3, 15), (0, 1, 4, 8), (0, 1, 5, 15), (0, 1, 6, 15), (0, 1, 7, 11),
    (0, 1, 7, 13), (0, 1, 7, 15), (0, 1, 11, 15), (0, 2, 3, 4), (1, 2, 3, 4),
)
MARKS = ((0, 1, 2, 3), (8, 9, 10, 11), (0, 2, 4, 6), (1, 3, 5, 7))


def mul(a, b):
    rows = [a[i:i + DIM] for i in range(0, len(a), DIM)]
    cols = [b[j::DIM] for j in range(DIM)]
    return tuple(sum(x * y for x, y in zip(row, col)) % PRIME for row in rows for col in cols)


def sign(order):
    return (-1) ** sum(i > j for i, j in combinations(order, 2))


def det(a):
    return sum(sign(order) * prod(a[DIM * i + j] for i, j in enumerate(order))
               for order in permutations(range(DIM))) % PRIME


def rank(rows):
    pivots = {}
    for matrix in rows:
        row = [entry % PRIME for entry in matrix]
        for i, basis in sorted(pivots.items()):
            c = row[i]
            if c:
                row = [(a - c * b) % PRIME for a, b in zip(row, basis)]
        pivot = next((i for i, x in enumerate(row) if x), None)
        if pivot is not None:
            scale = pow(row[pivot], -1, PRIME)
            pivots[pivot] = [a * scale % PRIME for a in row]
        if len(pivots) == DIM ** 2:
            break
    return len(pivots)


def standard(matrices):
    """Expand at the first factor, caching the subset of remaining factors."""
    @cache
    def alternating(indices):
        if not indices:
            return IDENTITY
        total = [0] * 25
        for pos, i in enumerate(indices):
            tail = alternating(indices[:pos] + indices[pos + 1:])
            term = mul(matrices[i], tail)
            coefficient = (-1) ** pos
            for j, x in enumerate(term):
                total[j] += coefficient * x
        return tuple(x % PRIME for x in total)

    return alternating(tuple(range(len(matrices))))


def word(bits):
    result = IDENTITY
    for bit in bits:
        result = mul(result, (D, P)[int(bit)])
    return result


def cut(labels, first):
    """Select raw permutations with outer bit 1 and delete that single bit."""
    result = [0] * 25
    for order in permutations(range(4)):
        bits = "".join(format(labels[i], "04b") for i in order)
        if bits[0 if first else -1] == "1":
            term = word(bits[1:] if first else bits[:-1])
            coefficient = sign(order)
            for j, x in enumerate(term):
                result[j] += coefficient * x
    return tuple(x % PRIME for x in result)


def check():
    words = [word(format(i, "04b")) for i in range(16)]
    wedges = [standard([words[i] for i in labels]) for labels in BASIS]
    ranks = rank(wedges), rank(mul(a, b) for a, b in product(wedges, repeat=2))
    if any(sum(a[::DIM + 1]) % PRIME for a in wedges) or ranks != (24, 25):
        raise ValueError(f"incorrect traceless basis or image ranks {ranks}")
    marks = [standard([words[i] for i in labels]) for labels in MARKS]
    first0, first1, last0, last1 = marks
    for labels, position, bit in zip(MARKS, (0, 0, -1, -1), "0101"):
        if any(format(i, "04b")[position] != bit for i in labels):
            raise ValueError("a basis packet violates its prescribed boundary bit")
    determinants = tuple(det(matrix) for matrix in (D, P, *marks))
    if determinants != (210, 1, 355, 84, 355, 84):
        raise ValueError(f"incorrect letter or marked-wedge determinants {determinants}")
    left_cut, right_cut = cut(MARKS[1], True), cut(MARKS[3], False)
    if mul(P, left_cut) != first1 or mul(right_cut, P) != last1:
        raise ValueError("outer bit crop disagrees with the full marked wedge")
    if cut(MARKS[0], True) != ZERO or cut(MARKS[2], False) != ZERO:
        raise ValueError("a zero-marked wedge survived contraction against bit 1")

    # Ordinary packets contain three wedges and begin (respectively end) in 0.
    # The sole 1-marked packet is ordered first on the left and last on the right.
    center = wedges[0]
    center2 = mul(center, center)
    left_ord = [mul(mul(first0, center), w) for w in wedges[:9]]
    right_ord = [mul(mul(w, center), last0) for w in wedges[:9]]
    if standard([mul(first1, center2), *left_ord]) != ZERO:
        raise ValueError("the uncropped left ten-fold wedge survived")
    if standard([*right_ord, mul(center2, last1)]) != ZERO:
        raise ValueError("the uncropped right ten-fold wedge survived")
    left = mul(mul(left_cut, center2), standard(left_ord))
    right = mul(standard(right_ord), mul(center2, right_cut))
    boundary = mul(left, right)
    cyclic = tuple(boundary[((j + 2) % DIM) * DIM + j] for j in range(DIM))
    if cyclic != (223, 655, 233, 515, 237) or sum(x != 0 for x in boundary) != DIM:
        raise ValueError(f"incorrect signed degree-958 product {boundary}")
    boundary_dets = tuple(map(det, (left, right, boundary)))
    if boundary_dets != (196, 640, 324):
        raise ValueError(f"incorrect boundary determinants {boundary_dets}")
    # (-offset) % block is the distance to the next aligned block start.
    block = 4 * 4 * 3 * 10
    if any((-offset) % block + block > 959 for offset in range(block)):
        raise ValueError("a 959-bit alignment misses all complete second-stage blocks")
    return ranks, determinants, cyclic, boundary_dets


if __name__ == "__main__":
    ranks, determinants, cyclic, boundary_dets = check()
    print("Modulo 1009, E1 and E1^2 image ranks:", *ranks)
    print("Determinants of D, P and the four endpoint wedges:", *determinants)
    print("Degree-958 product on cyclic diagonal +2 (column order):", *cyclic)
    print("Determinants at lengths 479, 479, and 958:", *boundary_dets)
    print("Both complete 480-bit witnesses vanish. Bit-1 contraction kills both bit-0 controls.")
    print("Every one of the 480 offsets at length 959 contains a complete second-stage block.")
    print("With two-block persistence and the Amitsur-Levitzki upper bound, the index is 959.")
