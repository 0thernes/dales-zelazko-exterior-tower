"""Evaluate standard polynomials on path bases and isolate triangular staircase words."""

from collections import Counter
from functools import cache
from itertools import combinations


def basis_paths(vertices, edges, depth):
    """A basis path records its endpoints and complete arrow sequence."""
    outgoing = [[] for _ in range(vertices)]
    for arrow, (source, target) in enumerate(edges):
        if not all(type(v) is int and 0 <= v < vertices for v in (source, target)):
            raise ValueError("edge endpoint outside the given vertices")
        outgoing[source].append((arrow, target))
    frontier = [(i, i, ()) for i in range(vertices)]
    paths = frontier.copy()
    for _ in range(depth):
        frontier = [
            (s, t, word + (arrow,))
            for s, u, word in frontier
            for arrow, t in outgoing[u]
        ]
        paths.extend(frontier)
    return paths


def standard(paths):
    """Use the alternating recurrence, retaining every output word coefficient."""
    @cache
    def value(indices):
        if len(indices) == 1:
            return {paths[indices[0]]: 1}
        result = Counter()
        for pos, i in enumerate(indices):
            start, end, first = paths[i]
            sign = (-1) ** pos
            for (s, t, word), coefficient in value(indices[:pos] + indices[pos+1:]).items():
                if end == s:
                    result[start, t, first + word] += sign * coefficient
        return {key: coefficient for key, coefficient in result.items() if coefficient}

    return value(tuple(range(len(paths))))


def check_staircase(n):
    """Count all permutations with nonzero product using unsigned recursion."""
    factors = [(i, j) for i in range(n) for j in range(i, min(i + 2, n))]

    @cache
    def continuations(vertex, unused):
        if not unused:
            return int(vertex == n - 1)
        # An upper triangular matrix unit never moves left. Any unused factor
        # starting before the current vertex is permanently inaccessible.
        if any(s < vertex and unused & (1 << k) for k, (s, _) in enumerate(factors)):
            return 0
        return sum(
            continuations(t, unused ^ (1 << k))
            for k, (s, t) in enumerate(factors) if s == vertex and unused & (1 << k)
        )

    full = (1 << len(factors)) - 1
    if sum(continuations(i, full) for i in range(n)) != 1:
        raise AssertionError("staircase failed to isolate a monomial")


def main():
    cases = [
        ("five parallel arrows", 2, [(0, 1)] * 5, 1, 2),
        ("single cycle with exit", 3, [(0, 1), (1, 0), (1, 2)], 2, 3),
        ("separate loop and cycle", 3, [(0, 0), (1, 2), (2, 1)], 3, 2),
        ("two loops joined by a bridge", 2, [(0, 0), (0, 1), (1, 1)], 2, 2),
    ]
    for name, vertices, edges, depth, bound in cases:
        paths = basis_paths(vertices, edges, depth)
        trials = 0
        for chosen in combinations(paths, 2 * bound):
            if standard(chosen):
                raise AssertionError((name, chosen))
            trials += 1
        if not trials:
            raise AssertionError("empty test domain")
        print(f"{name}: {trials} vanishing basis evaluations in degree {2*bound}")
    for n in range(1, 41):
        check_staircase(n)
    generators = basis_paths(1, [(0, 0), (0, 0)], 1)[1:]
    if len(standard(tuple(generators))) != 2:
        raise AssertionError("parallel free generators lost their different words")
    print("Forty staircase substitutions isolate a single monomial; two free loops fail s_2.")


if __name__ == "__main__":
    main()
