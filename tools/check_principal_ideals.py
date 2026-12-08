"""Exhaust small split, radical-square-zero algebras over the two-element field."""

from itertools import product


def rank(vectors):
    pivots = {}
    for vector in vectors:
        while vector:
            bit = vector.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = vector
                break
            vector ^= pivots[bit]
    return len(pivots)


def quiver_maximal_ideals(vertices, arrows):
    # A basis consists of vertex idempotents followed by individual arrows.
    # Distinct paths of length at least two vanish. The jth maximal ideal
    # contains exactly the vectors with zero idempotent coefficient at j.
    dimension = vertices + len(arrows)
    left_vertex_masks = [1 << i for i in range(vertices)]
    left_arrow_products = [[] for _ in range(vertices)]
    for i, (source, target) in enumerate(arrows, vertices):
        left_vertex_masks[target] |= 1 << i
        left_arrow_products[source].append(1 << i)
    cyclic = [False] * vertices
    for generator in range(1 << dimension):
        if generator == 0:
            if dimension == 1:
                cyclic[0] = True
            continue
        missing = [i for i in range(vertices) if not (generator >> i) & 1]
        if not any(not cyclic[i] for i in missing):
            continue
        images = [generator & mask for mask in left_vertex_masks]
        for source in range(vertices):
            if (generator >> source) & 1:
                images.extend(left_arrow_products[source])
        if rank(images) == dimension - 1:
            for i in missing:
                cyclic[i] = True
    expected = []
    for i in range(vertices):
        outgoing = [target for source, target in arrows if source == i]
        expected.append(outgoing in ([], [i]))
    if cyclic != expected:
        raise AssertionError((vertices, arrows, cyclic, expected))
    return cyclic


def matrix_product(a, b):
    # Four 2-bit entries represent a matrix over F2[t]/t^2, in row order.
    result = 0
    for i, j, k in product(range(2), repeat=3):
        x = a >> (4*i + 2*k) & 3
        y = b >> (4*k + 2*j) & 3
        constant = (x & 1) & (y & 1)
        linear = ((x >> 1) & (y & 1)) ^ ((y >> 1) & (x & 1))
        result ^= (constant | (linear << 1)) << (4*i + 2*j)
    return result


def check_matrix_block():
    # For each simple quotient vector check the full set of principal ideals
    # against its annihilator, directly multiplying the 256 elements.
    algebra = range(256)
    ideals = {}
    for v in (1, 2, 3):
        ideals[v] = frozenset(
            a for a in algebra if all(
                sum(((a >> (4*i + 2*j)) & 1) * ((v >> j) & 1)
                    for j in range(2)) % 2 == 0 for i in range(2)
            )
        )
    counts = {v: 0 for v in ideals}
    for g in algebra:
        generated = frozenset(matrix_product(a, g) for a in algebra)
        for v, ideal in ideals.items():
            counts[v] += generated == ideal
    if len(set(ideals.values())) != 3 or any(len(i) != 64 for i in ideals.values()):
        raise AssertionError("unexpected simple quotient kernel")
    if set(counts.values()) != {24}:
        raise AssertionError(counts)
    return counts


def main():
    cases = maximal = complete = 0
    for vertices, cap in [(1, 3), (2, 2), (3, 1)]:
        pairs = list(product(range(vertices), repeat=2))
        for multiplicities in product(range(cap + 1), repeat=len(pairs)):
            arrows = [edge for edge, count in zip(pairs, multiplicities) for _ in range(count)]
            cyclic = quiver_maximal_ideals(vertices, arrows)
            cases += 1
            maximal += vertices
            complete += all(cyclic)
    print(f"{cases} quiver algebras, {maximal} maximal left ideals, "
          f"{complete} algebras with all maximal ideals principal")
    print(f"Generators for the three maximal ideals of the matrix block: {check_matrix_block()}")


if __name__ == "__main__":
    main()
