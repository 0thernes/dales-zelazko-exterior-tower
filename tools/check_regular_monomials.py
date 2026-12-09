"""Exact finite controls for polynomial-matrix representations of factorial languages.

Each row of a live deterministic automaton maps letters to destination states.
Every state accepts; an absent arrow rejects. Row zero is initial. A matrix row
is either zero (None) or a pair (column, exponent tuple) with coefficient one.
This sparse representation suffices for the image of a word. Run on Python 3.9+.
"""

import json
from itertools import product
from math import comb


def require(ok, message):
    if not ok:
        raise ValueError(message)


def analyze(rows, alphabet):
    n = len(rows)
    require(n > 0 and len(set(alphabet)) == len(alphabet), "invalid state or letter set")
    edges = [(v, a, w) for v, row in enumerate(rows) for a, w in row.items()]
    require(all(a in alphabet and type(w) is int and 0 <= w < n for _, a, w in edges), "invalid arrow")
    reach = [{i, *row.values()} for i, row in enumerate(rows)]
    for v in range(n):
        for entry in reach:
            if v in entry:
                entry.update(reach[v])
    require(len(reach[0]) == n, "inaccessible state")
    # Each state's continuation language must be contained in the initial
    # language. Then every suffix, and by prefix closure every factor, is legal.
    pairs = {(i, 0) for i in range(n)}
    todo = list(pairs)
    for u, v in todo:  # At most n^2 pairs, including newly appended pairs.
        for a, w in rows[u].items():
            require(a in rows[v], "language is not factorial")
            pair = (w, rows[v][a])
            if pair not in pairs:
                pairs.add(pair)
                todo.append(pair)

    owner = [min(j for j in reach[i] if i in reach[j]) for i in range(n)]
    cyclic = {owner[v] for v, _, w in edges if owner[v] == owner[w]}
    if any(sum(owner[v] == owner[w] for w in row.values()) > 1 for v, row in enumerate(rows)):
        return None  # Branching inside an SCC supplies a free two-word submonoid.
    tops = set(owner)
    incoming = {c: {owner[v] for v, _, w in edges if owner[w] == c != owner[v]} for c in tops}
    heights = {c: int(c in cyclic) for c in tops}
    for _ in range(len(tops) - 1):
        heights = {c: int(c in cyclic) + max((heights[d] for d in incoming[c]), default=0)
                   for c in tops}
    h = max(heights.values())
    if h == 0:
        return h, {}
    bridges = [e for e in edges if owner[e[0]] != owner[e[2]]]
    weights = {e: (1 << j,) + (0,) * (h - 1) for j, e in enumerate(bridges)}
    common = 1 << len(bridges)
    for e in edges:
        if e not in weights:
            level = heights[owner[e[0]]] - 1
            weights[e] = tuple(common if i == level else 0 for i in range(h))
    return h, weights


def finite_regular_rows(rows):
    # No cyclic component means no path has length >= number of states.
    # Splitting merged DFA states by word gives the variable-free regular action.
    words = [("", 0)]
    current = words[:]
    for _ in range(len(rows) - 1):
        current = [(word + a, t) for word, s in current for a, t in rows[s].items()]
        words.extend(current)
    index = {w: i for i, (w, _) in enumerate(words)}
    return [{a: index[w + a] for a in rows[s]} for w, s in words]


def word_matrix(rows, weights, h, word):
    matrix = []
    for start in range(len(rows)):
        v, degree = start, (0,) * h
        for a in word:
            if a not in rows[v]:
                matrix.append(None)
                break
            w = rows[v][a]
            if h:
                degree = tuple(x+y for x, y in zip(degree, weights[v, a, w]))
            v = w
        else:
            matrix.append((v, degree))
    return tuple(matrix)


def multiply(left, right):
    result = []
    for entry in left:
        if entry is None or right[entry[0]] is None:
            result.append(None)
        else:
            j, exponent = right[entry[0]]
            result.append((j, tuple(a+b for a, b in zip(entry[1], exponent))))
    return tuple(result)


def check_case(name, alphabet, rows, forbidden, count_at, h, depth):
    data = analyze(rows, alphabet)
    require(data is not None and data[0] == h, "wrong variable count")
    _, weights = data
    matrix_rows = rows if h else finite_regular_rows(rows)
    images, seen, counts = {}, set(), []
    split_checks = 0
    for n in range(depth + 1):
        count = 0
        for letters in product(alphabet, repeat=n):
            word = "".join(letters)
            matrix = word_matrix(matrix_rows, weights, h, word)
            live = not any(pattern in word for pattern in forbidden)
            require(any(x is not None for x in matrix) == live, "annihilator or forbidden word mismatch")
            require((matrix[0] is not None) == live, "initial row differs from the language")
            if live:
                require(matrix[0] not in seen, "two basis words share a column and monomial")
                seen.add(matrix[0])
                count += 1
            images[word] = matrix
            for i in range(n+1):
                require(multiply(images[word[:i]], images[word[i:]]) == matrix, "factor product differs")
                split_checks += 1
        require(count == count_at(n), "wrong path count in a length class")
        counts.append(count)
    return {"case": name, "variables": h, "matrix_size": len(matrix_rows),
            "counts_by_length": counts, "distinct_initial_terms": len(seen),
            "word_products_checked": split_checks}


def ordered_alphabet(m, depth):
    """Independently evaluate x_j = t_j P_j with explicit integer matrices."""
    def matrix(entry):
        return tuple(tuple(entry(i, j) for j in range(m)) for i in range(m))

    def times(a, b):
        return matrix(lambda i, j: sum(a[i][k] * b[k][j] for k in range(m)))

    def prefix_column(last_row, column):
        return matrix(lambda r, c: int(r <= last_row and c == column))

    letters = [prefix_column(a, a) for a in range(m)]
    zero = matrix(lambda i, j: 0)
    identity = matrix(lambda i, j: int(i == j))
    frontier = {(): identity}
    exponents = set()
    tested = 0
    for n in range(depth+1):
        for word, value in frontier.items():
            ordered = all(i <= j for i, j in zip(word, word[1:]))
            require((value != zero) == ordered, "dense matrix missed a descent")
            if ordered:
                expected = prefix_column(word[0], word[-1]) if n else identity
                require(value == expected, "wrong surviving dense coefficient")
                exponent = tuple(word.count(i) for i in range(m))
                require(exponent not in exponents, "ordered monomials have a shared exponent")
                exponents.add(exponent)
            tested += 1
        require(len(exponents) == comb(n+m, m), "cumulative count misses a stars-and-bars class")
        if n < depth:
            frontier = {word+(j,): times(value, p) for word, value in frontier.items()
                        for j, p in enumerate(letters)}
    # Specialize every t_i to 1. Successive products down column j differ
    # by precisely one matrix unit, giving all of the upper triangular basis.
    units = 0
    for j in range(m):
        previous = zero
        for i in range(j+1):
            current = times(letters[i], letters[j])
            require(all(current[r][c]-previous[r][c] == int((r, c) == (i, j))
                        for r in range(m) for c in range(m)), "missing triangular matrix unit")
            previous = current
            units += 1
    return {"alphabet": m, "through_length": depth, "words_checked": tested,
            "distinct_exponents": len(exponents), "triangular_units_recovered": units}


def main():
    # Ordered-letter languages are noncommutative: ab survives while ba vanishes.
    cases = [
        ("avoid ba", "ab", [{"a": 0, "b": 1}, {"b": 1}], ("ba",), lambda n: n+1, 2),
        ("avoid all adjacent descents", "abc", [{"a": 0, "b": 1, "c": 2}, {"b": 1, "c": 2},
          {"c": 2}], ("ba", "ca", "cb"), lambda n: comb(n+2, 2), 3),
        ("alternating words", "ab", [{"a": 1, "b": 2}, {"b": 2}, {"a": 1}],
         ("aa", "bb"), lambda n: 1 if n == 0 else 2, 1),
        ("finite merged states", "ab", [{"a": 1, "b": 1}, {}],
         ("aa", "ab", "ba", "bb"), lambda n: (1, 2)[n] if n < 2 else 0, 0),
        ("empty alphabet", "", [{}], (), lambda n: int(n == 0), 0),
    ]
    results = [check_case(*args, depth=7) for args in cases]
    free = [{"a": 0, "b": 0}]
    require(analyze(free, "ab") is None, "two free loops passed the tame criterion")
    free_counts = [sum(1 for w in product("ab", repeat=n)
                       if all(letter in free[0] for letter in w)) for n in range(11)]
    require(free_counts == [2**n for n in range(11)], "free counts failed")
    try:
        analyze([{"a": 1}, {"b": 2}, {}], "ab")
    except ValueError as error:
        require(str(error) == "language is not factorial", "wrong invalid-fixture failure")
    else:
        raise AssertionError("legal ab but forbidden b escaped the factoriality check")
    print(json.dumps({"finite_controls": results, "free_counts": free_counts,
                      "ordered_alphabets": [ordered_alphabet(m, 5) for m in range(1, 6)]}, indent=2))


if __name__ == "__main__":
    main()
