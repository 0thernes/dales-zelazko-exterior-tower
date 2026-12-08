"""Exact second-stage boundary witness for d=3, B1=k1=4, r2=2 and k2=6.

A packet's three row-major matrices evaluate its full tensor, its first-bit-1
contraction and its last-bit-1 contraction. Both boundary contractions remove
the selected bit. All alternating tensors use the unnormalized signed sum.
"""

from fractions import Fraction
from itertools import combinations, permutations, product

ZERO = (0,) * 9
IDENTITY = (1, 0, 0, 0, 1, 0, 0, 0, 1)
LETTERS = ((1, 0, 0, 0, 2, 0, 0, 0, 3), (0, 0, 1, 1, 0, 0, 0, 1, 0))
# Each label is a four-bit word, with leading zeroes retained.
WEDGES = (
    (0, 1, 2, 3),
    (0, 1, 2, 7),
    (0, 1, 3, 4),
    (0, 1, 3, 5),
    (0, 2, 3, 5),
    (1, 2, 3, 5),
    (0, 1, 2, 8),
    (0, 1, 2, 9),
)
# Six distinct pairs of first-stage wedges form one oriented second-stage block.
PACKETS = ((0, 0), (2, 5), (4, 0), (3, 5), (7, 1), (4, 6))


def multiply(a, b):
    return tuple(
        sum(a[3 * i + k] * b[3 * k + j] for k in range(3))
        for i in range(3)
        for j in range(3)
    )


def matrix_product(factors):
    result = IDENTITY
    for matrix in factors:
        result = multiply(result, matrix)
    return result


def raw_word(bits):
    return matrix_product(LETTERS[int(bit)] for bit in bits)


def word_views(bits):
    return (
        raw_word(bits),
        raw_word(bits[1:]) if bits[0] == "1" else ZERO,
        raw_word(bits[:-1]) if bits[-1] == "1" else ZERO,
    )


def tensor_views(a, b):
    return multiply(a[0], b[0]), multiply(a[1], b[0]), multiply(a[0], b[2])


def wedge_views(vectors):
    """Compute full, left and right evaluations by expanding a basis wedge."""
    if not vectors:
        raise ValueError("a boundary contraction needs a nonempty wedge")
    if len(vectors) == 1:
        return vectors[0]
    full, left, right = ([0] * 9 for _ in range(3))
    for order in permutations(range(len(vectors))):
        sign = (-1) ** sum(i > j for i, j in combinations(order, 2))
        first, last = vectors[order[0]], vectors[order[-1]]
        middle = matrix_product(vectors[i][0] for i in order[1:-1])
        prefix = multiply(first[0], middle)
        suffix = multiply(middle, last[0])
        for total, term in (
            (full, multiply(prefix, last[0])),
            (left, multiply(first[1], suffix)),
            (right, multiply(prefix, last[2])),
        ):
            for i, value in enumerate(term):
                total[i] += sign * value
    return tuple(full), tuple(left), tuple(right)


def rational_rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for col, basis in sorted(pivots.items()):
            if row[col]:
                c = row[col]
                row = [v - c * w for v, w in zip(row, basis)]
        col = next((i for i, v in enumerate(row) if v), None)
        if col is not None:
            pivots[col] = [v / row[col] for v in row]
    return len(pivots)


def unit(i, j):
    return tuple(int(k == 3 * i + j) for k in range(9))


def verify_six_fold_identity():
    # By multilinearity and alternation it suffices to test the 84 sets of
    # distinct matrix units. A noncomposable sequence already multiplies to zero.
    for labels in combinations(range(9), 6):
        result = [0] * 9
        for order in permutations(labels):
            if all(a % 3 == b // 3 for a, b in zip(order, order[1:])):
                sign = (-1) ** sum(i > j for i, j in combinations(order, 2))
                result[3 * (order[0] // 3) + order[-1] % 3] += sign
        if any(result):
            raise ValueError(f"nonzero six-fold identity on matrix units {labels}")


def check():
    verify_six_fold_identity()
    words = [word_views(f"{i:04b}") for i in range(16)]
    wedges = [wedge_views([words[i] for i in labels]) for labels in WEDGES]
    if any(sum(full[::4]) != 0 for full, _, _ in wedges):
        raise ValueError("nonzero trace of an alternating four-fold product")
    packets = [tensor_views(a, b) for a, b in product(wedges, repeat=2)]
    ranks = (
        rational_rank(v[0] for v in words),
        rational_rank(v[0] for v in wedges),
        rational_rank(v[0] for v in packets),
        rational_rank(v[0] + v[1] for v in packets),
        rational_rank(v[0] + v[2] for v in packets),
    )
    if ranks != (9, 8, 9, 18, 18):
        raise ValueError(f"unexpected image ranks {ranks}")

    # Full rank allows lifts of these unit paths with zero cut evaluation and
    # of a marked packet with zero full image and cut evaluation I.
    path = ((0, 0), (0, 1), (1, 1), (1, 2), (2, 2))
    forward = [(unit(i, j), ZERO, ZERO) for i, j in path]
    backward = [(unit(2 - i, 2 - j), ZERO, ZERO) for i, j in path]
    left_path = wedge_views(forward)[0]
    right_path = wedge_views(backward)[0]
    if (left_path, right_path, multiply(left_path, right_path)) != (
        unit(0, 2),
        unit(2, 0),
        unit(0, 0),
    ):
        raise ValueError("the two signed five-factor paths failed")

    # A direct certificate uses the SAME exterior vector at both ends. The
    # full block is zero by the six-factor identity. Only the outermost bits
    # are contracted for the adjacent 191-bit halves.
    chosen = [tensor_views(wedges[i], wedges[j]) for i, j in PACKETS]
    full, left, right = wedge_views(chosen)
    boundary = multiply(left, right)
    residues = tuple(tuple(x % 1009 for x in m) for m in (left, right, boundary))
    if full != ZERO or residues != (
        (941, 0, 0, 0, 104, 0, 0, 0, 490),
        (484, 0, 0, 0, 531, 0, 0, 0, 935),
        (385, 0, 0, 0, 738, 0, 0, 0, 64),
    ):
        raise ValueError("incorrect orientation, bit contraction or degree-382 witness")
    return ranks, residues


if __name__ == "__main__":
    ranks, residues = check()
    print(
        "Exact ranks (length 4, stage one, stage-two packets, full/left, full/right):",
        ranks,
    )
    print("Alternating five-factor paths give E13, E31 and product E11.")
    print("The six-fold identity vanished on all 84 sets of distinct matrix units.")
    print("191-bit left, 191-bit right and 382-bit product diagonals modulo 1009:")
    for matrix in residues:
        print(matrix[::4])
