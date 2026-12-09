"""Check path growth by comparing a graph certificate with exact rational poles."""

import argparse
import json
import sys
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.exact_json import format_rational, format_record


def validate(matrix):
    if not isinstance(matrix, (list, tuple)) or not all(isinstance(row, (list, tuple)) for row in matrix):
        raise ValueError("expected an array of adjacency rows")
    n = len(matrix)
    if not n or any(len(row) != n for row in matrix):
        raise ValueError("the adjacency matrix must be square and nonempty")
    if any(type(a) is not int or a < 0 for row in matrix for a in row):
        raise ValueError("arrow multiplicities must be nonnegative integers")
    return tuple(tuple(row) for row in matrix)


def components(matrix):
    n = len(matrix)
    reach = [{i} | {j for j, a in enumerate(row) if a} for i, row in enumerate(matrix)]
    for k in range(n):
        for row in reach:
            if k in row:
                row.update(reach[k])
    unseen = set(range(n))
    result = []
    while unseen:
        v = min(unseen)
        block = sorted(w for w in reach[v] if v in reach[w])
        unseen.difference_update(block)
        result.append(block)
    return result


def return_word(matrix, block, edge):
    """Close the selected first arrow by a shortest path inside its component."""
    u, v, _ = edge
    seen = {v: None}
    queue = deque([v])
    while u not in seen:
        w = queue.popleft()
        for z in block:
            if matrix[w][z] and z not in seen:
                seen[z] = w
                queue.append(z)
    suffix = []
    w = u
    while seen[w] is not None:
        suffix.append((seen[w], w, 0))
        w = seen[w]
    return [edge] + list(reversed(suffix))


def graph_certificate(matrix):
    blocks = components(matrix)
    cyclic = []
    for block in blocks:
        cyclic.append(len(block) > 1 or matrix[block[0]][block[0]] > 0)
        for v in block:
            edges = [(v, w, j) for w in block for j in range(min(matrix[v][w], 2))]
            if len(edges) > 1:
                a, b = [return_word(matrix, block, e) for e in edges[:2]]
                return {"free_loops": [a + b, b + a]}

    owner = {v: i for i, block in enumerate(blocks) for v in block}
    children = [set() for _ in blocks]
    for v, row in enumerate(matrix):
        for w, multiplicity in enumerate(row):
            if multiplicity and owner[v] != owner[w]:
                children[owner[v]].add(owner[w])
    degree = [0] * len(blocks)
    for row in children:
        for child in row:
            degree[child] += 1
    ready = deque(i for i, d in enumerate(degree) if d == 0)
    height = list(map(int, cyclic))
    while ready:
        i = ready.popleft()
        for j in children[i]:
            height[j] = max(height[j], height[i] + cyclic[j])
            degree[j] -= 1
            if degree[j] == 0:
                ready.append(j)
    return {"max_cycles_on_path": max(height)}


def path_counts(matrix, limit):
    """Sum the counts of all paths starting at any vertex, including empty paths."""
    counts = [1] * len(matrix)
    total = [sum(counts)]
    for _ in range(limit):
        counts = [sum(a * b for a, b in zip(row, counts)) for row in matrix]
        total.append(sum(counts))
    return total


def trim(coeffs):
    coeffs = list(coeffs)
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    return tuple(coeffs)


def quotient_remainder(a, b):
    if not b:
        raise ZeroDivisionError
    a = list(a)
    q = [0] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b):
        degree = len(a) - len(b)
        c = Fraction(a[-1], b[-1])
        q[degree] = c
        for j, value in enumerate(b):
            a[degree + j] -= c * value
        a = list(trim(a))
    return trim(q), tuple(a)


@lru_cache(maxsize=65536)
def reduced(numerator, denominator):
    a, b = numerator, denominator
    while b:
        _, r = quotient_remainder(a, b)
        a, b = b, r
    p, r = quotient_remainder(numerator, a)
    q, s = quotient_remainder(denominator, a)
    if r or s:
        raise ArithmeticError("polynomial gcd failed to divide both inputs")
    scale = q[0]
    return tuple(x / scale for x in p), tuple(x / scale for x in q)


def generating_function(matrix, counts):
    # Newton identities give det(I-zA) from traces of the first n powers.
    n = len(matrix)
    columns = tuple(zip(*matrix))
    power = matrix
    traces = []
    denom = [1]
    for k in range(1, n + 1):
        traces.append(sum(power[i][i] for i in range(n)))
        value = -sum(traces[j] * denom[k - j - 1] for j in range(k))
        if value % k:
            raise ArithmeticError("nonintegral characteristic coefficient")
        denom.append(value // k)
        if k < n:
            power = tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in columns)
                          for row in power)
    # The adjugate in 1^T adj(I-zA) 1 has degree at most n-1.
    products = [sum(denom[j] * counts[k-j] for j in range(min(n, k)+1))
                for k in range(len(counts))]
    if any(products[n:]):
        raise ArithmeticError("characteristic recurrence failed on held-out lengths")
    return reduced(trim(products[:n]), trim(denom))


def variations(values):
    signs = [x > 0 for x in values if x]
    return sum(i != j for i, j in zip(signs, signs[1:]))


@lru_cache(maxsize=65536)
def poles(denominator):
    order = 0
    q = denominator
    while sum(q) == 0:
        q, r = quotient_remainder(q, (-1, 1))
        if r:
            raise ArithmeticError("root at one failed to factor")
        order += 1
    deriv = tuple(j * q[j] for j in range(1, len(q)))
    chain = [q]
    if deriv:
        chain.append(deriv)
        while True:
            _, r = quotient_remainder(chain[-2], chain[-1])
            if not r:
                break
            chain.append(tuple(-v for v in r))
    interior = variations(p[0] for p in chain) - variations(sum(p) for p in chain)
    return order, interior


def coefficient_text(value):
    return format_rational(value)


def check(matrix):
    matrix = validate(matrix)
    counts = path_counts(matrix, 2 * len(matrix) + 3)
    p, q = generating_function(matrix, counts)
    at_one, inside = poles(q)
    cert = graph_certificate(matrix)
    if "free_loops" in cert:
        a, b = cert["free_loops"]
        if not inside or not a or len(a) != len(b) or a[0][0] != b[0][0] or a[0] == b[0]:
            raise AssertionError((matrix, cert, q))
        for loop in (a, b):
            for edge, nxt in zip(loop, loop[1:] + loop[:1]):
                u, v, j = edge
                if (any(type(i) is not int for i in edge) or not 0 <= u < len(matrix)
                        or not 0 <= v < len(matrix)
                        or not 0 <= j < matrix[u][v] or v != nxt[0]):
                    raise AssertionError(("invalid loop", edge, nxt))
    elif inside or at_one != cert["max_cycles_on_path"]:
        raise AssertionError((matrix, cert, q))
    return {"certificate": cert, "numerator_ascending": list(map(coefficient_text, p)),
            "denominator_ascending": list(map(coefficient_text, q)), "poles_in_open_unit_interval": inside,
            "pole_order_at_one": at_one, "path_counts": counts}


def controls():
    examples = [
        ("no arrows", [[0, 0], [0, 0]], 0),
        ("parallel acyclic bridge", [[0, 119], [0, 0]], 0),
        ("parallel loops", [[2]], None),
        ("parallel recurrent arrows", [[0, 2], [1, 0]], None),
        ("two cycles sharing a vertex", [[0, 1, 1], [1, 0, 0], [1, 0, 0]], None),
        ("two separate poles", [[1, 0], [0, 2]], None),
        ("two disjoint cycles", [[1, 0], [0, 1]], 1),
        ("parallel exits", [[1, 119], [0, 1]], 2),
        ("periodic lower term", [[0, 1, 0, 0], [0, 0, 1, 1],
                                 [0, 1, 0, 0], [0, 0, 0, 0]], 1),
        ("two- and three-cycle", [[0, 1, 0, 0, 0], [1, 0, 3, 0, 0],
                                  [0, 0, 0, 1, 0], [0, 0, 0, 0, 1], [0, 0, 1, 0, 0]], 2),
        ("bridge between three cycles", [[1, 1, 0, 0], [0, 0, 1, 0],
                                         [0, 1, 0, 1], [0, 0, 0, 1]], 3),
    ]
    for name, matrix, height in examples:
        result = check(matrix)
        if result["certificate"].get("max_cycles_on_path") != height:
            raise AssertionError(name)
        if name == "periodic lower term" and result["path_counts"][2:6] != [5, 4, 5, 4]:
            raise AssertionError(name)
        if name == "two separate poles" and result["pole_order_at_one"] != 1:
            raise AssertionError(name)
    return len(examples)


def exhaustive(n, multiplicities):
    counts = Counter()
    for entries in product(multiplicities, repeat=n*n):
        matrix = [entries[i*n:(i+1)*n] for i in range(n)]
        cert = check(matrix)["certificate"]
        category = str(cert.get("max_cycles_on_path", "exponential"))
        counts[category] += 1
    return dict(sorted(counts.items()))


def rejected_invalid_inputs():
    matrices = [[], [[0, 1]], [[-1]], [[True]], [[1.5]], [[0], [0]], None, 1, {}, [1], ["0"]]
    for matrix in matrices:
        try:
            check(matrix)
        except ValueError:
            continue
        raise AssertionError(("accepted invalid matrix", matrix))
    return len(matrices)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", help="square JSON adjacency matrix, with multiplicities")
    args = parser.parse_args()
    if args.matrix is None:
        report = {
            "named_controls": controls(), "invalid_matrices_rejected": rejected_invalid_inputs(),
            "multiplicities_0_through_2": {n: exhaustive(n, range(3)) for n in (1, 2, 3)},
            "four_vertices_multiplicities_0_and_1": exhaustive(4, range(2)),
        }
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        try:
            result = check(json.loads(args.matrix))
        except ValueError as exc:
            parser.error(str(exc))
        print(format_record(result))
