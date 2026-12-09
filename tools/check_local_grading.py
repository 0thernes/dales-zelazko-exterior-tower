"""Finite controls for local gradings of path algebras. Run with Python 3.9+.

An arrow is (source, target, parallel index). The empty path has degree zero.
The ordinary length grading is locally one-dimensional if for every start,
end and length there is at most one path. Integer weights allow different
lengths to have the same degree, so those must also be compared.
"""

import argparse
import json
from collections import Counter, deque
from itertools import product

if __package__:
    from .check_quiver_growth import components, graph_certificate, validate
else:
    from check_quiver_growth import components, graph_certificate, validate

from src.exact_json import format_record


def outgoing(matrix):
    return [[(v, w, j) for w, multiplicity in enumerate(row) for j in range(multiplicity)]
            for v, row in enumerate(matrix)]


def shortest_collision(edges):
    """BFS remembers whether two synchronized paths have ever used different arrows."""
    queue = deque((v, v, False) for v in range(len(edges)))
    parent = dict.fromkeys(queue)
    while queue:
        state = queue.popleft()
        u, v, different = state
        if different and u == v:
            left, right = [], []
            while parent[state] is not None:
                state, a, b = parent[state]
                left.append(a)
                right.append(b)
            return left[::-1], right[::-1]
        for a in edges[u]:
            for b in edges[v]:
                child = (a[1], b[1], different or a != b)
                if child not in parent:
                    parent[child] = state, a, b
                    queue.append(child)
    return None


def first_collision_by_count(matrix):
    """Saturating DP keeps the number of paths for each ordered endpoint pair."""
    n = len(matrix)
    counts = [[int(i == j) for j in range(n)] for i in range(n)]
    columns = tuple(zip(*matrix))
    # The synchronized graph has at most 2*n*n states. A shortest path to
    # a divergent diagonal state repeats no state, hence has length < 2*n*n.
    for length in range(1, 2*n*n + 1):
        counts = [[min(2, sum(a*b for a, b in zip(row, col))) for col in columns]
                  for row in counts]
        if any(2 in row for row in counts):
            return length
    return None


def separating_weights(matrix, edges, certificate=None):
    cert = graph_certificate(matrix) if certificate is None else certificate
    if "free_loops" in cert or cert["max_cycles_on_path"] > 1:
        return None
    block = {v: k for k, part in enumerate(components(matrix)) for v in part}
    bridges = [a for row in edges for a in row if block[a[0]] != block[a[1]]]
    weights = {a: 1 << i for i, a in enumerate(bridges)}
    cycle_weight = 1 << len(bridges)
    # The residue modulo cycle_weight identifies the set of bridges. Their
    # order is forced in the condensation DAG. With at most one cyclic
    # component on the route, the quotient counts all internal unit steps.
    return {a: weights.get(a, cycle_weight) for row in edges for a in row}


def check_weights(edges, weights, depth):
    if weights.keys() != {a for row in edges for a in row} or any(
        type(value) is not int or value <= 0 for value in weights.values()
    ):
        raise ArithmeticError("expected one positive integer weight for every arrow")
    count = 0
    for start in range(len(edges)):
        frontier = [(start, 0)]
        seen = set(frontier)
        for _ in range(depth):
            following = []
            for u, total in frontier:
                for a in edges[u]:
                    key = (a[1], total + weights[a])
                    if key in seen:
                        raise ArithmeticError(("weighted path collision", start, key))
                    seen.add(key)
                    following.append(key)
            frontier = following
        count += len(seen)
    return count


def check(matrix):
    matrix = validate(matrix)
    # Two copies of each arrow type preserve a shortest collision. For two
    # walks, only equality of their labels at each simultaneous step matters.
    witnesses = outgoing([[min(2, count) for count in row] for row in matrix])
    pair = shortest_collision(witnesses)
    length = first_collision_by_count(matrix)
    if pair is None:
        if length is not None:
            raise ArithmeticError("the counting method detected a missing collision")
    else:
        left, right = pair
        if (left == right or len(left) != length or len(right) != length or
                (left[0][0], left[-1][1]) != (right[0][0], right[-1][1])):
            raise ArithmeticError("shortest witness disagrees with exact-length counts")
        for path in pair:
            if any(a not in witnesses[a[0]] for a in path) or any(a[1] != b[0] for a, b in zip(path, path[1:])):
                raise ArithmeticError("witness does not compose")
    cert = graph_certificate(matrix)
    weights = None
    depth = 2 * len(matrix) + 3
    walks = None
    if "free_loops" not in cert and cert["max_cycles_on_path"] <= 1:
        edges = outgoing(matrix)
        weights = separating_weights(matrix, edges, cert)
        walks = check_weights(edges, weights, depth)
    if pair is None and weights is None:
        raise ArithmeticError("unit weights separate paths but the structural criterion disagrees")
    return {"shortest_length_collision": length, "paths": pair,
            "positive_arrow_weights": None if weights is None else list(weights.items()),
            "weighted_check_depth": depth, "weighted_paths_checked": walks}


def signed_obstruction():
    # For a loop, bridge, loop in that order, resolve both signs and zero
    # without dividing by a weight. Common bridge degree cancels.
    cases = 0
    for x, bridge, y in product(range(-2, 3), repeat=3):
        if x == 0:
            a, b = (1, 0), (0, 0)
        elif y == 0:
            a, b = (0, 1), (0, 0)
        elif x * y > 0:
            a, b = (abs(y), 0), (0, abs(x))
        else:
            a, b = (abs(y), abs(x)), (0, 0)
        if a == b or x*a[0] + bridge + y*a[1] != x*b[0] + bridge + y*b[1]:
            raise ArithmeticError(("signed two-cycle obstruction", x, bridge, y))
        cases += 1
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", help="square JSON adjacency matrix of arrow multiplicities")
    args = parser.parse_args()
    if args.matrix is not None:
        try:
            report = check(json.loads(args.matrix))
        except ValueError as exc:
            parser.error(str(exc))
        print(format_record(report))
        return
    delayed = [[0, 1, 0, 0, 0], [1, 0, 1, 0, 0], [0, 0, 0, 1, 0],
               [0, 0, 0, 0, 1], [0, 0, 1, 0, 0]]
    examples = [([[0, 2], [0, 0]], 1), (delayed, 7),
                ([[0, 1, 1], [0, 0, 1], [0, 0, 0]], None)]
    for matrix, expected in examples:
        if check(matrix)["shortest_length_collision"] != expected:
            raise ArithmeticError(("incorrect shortest length", matrix, expected))
    counts = Counter()
    for n in (1, 2, 3):
        for cells in product(range(3), repeat=n*n):
            result = check([cells[i:i+n] for i in range(0, n*n, n)])
            counts["matrices"] += 1
            counts["length_grading_separates"] += result["paths"] is None
            counts["constructive_positive_gradings"] += result["positive_arrow_weights"] is not None
            counts["weighted_paths_checked"] += result["weighted_paths_checked"] or 0
    print(json.dumps({"exhaustive": dict(counts), "signed_obstruction_controls": signed_obstruction(),
                      "parallel_arrow_example": check(examples[0][0]),
                      "two_then_three_cycle_collision_length": 7}, indent=2))


if __name__ == "__main__":
    main()
