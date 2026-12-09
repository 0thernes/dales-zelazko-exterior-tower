"""Check exact multiplication tables for finite models of the quiver construction.

The coefficient algebra has the two-letter words of lengths 0 through d as a
basis. Products above degree d vanish. All structure constants are zero or one,
so support computations here are exact linear algebra over the rationals.
Run with Python 3.9 or later. No dependencies or input files are required.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Entry:
    row: int
    column: int
    word: str = ""
    extra: int = -1  # Distinguishes independent square-zero arrows.

    def is_diagonal_unit(self) -> bool:
        return self.row == self.column and self.word == "" and self.extra == -1


@dataclass(frozen=True)
class Shape:
    name: str
    # Nonroot vertices 1,...,k have zero-cost arrows to these parents.
    parents: tuple[int, ...]
    heads: tuple[int, int]
    isolated: int = 0
    extra_edges: tuple[tuple[int, int], ...] = ()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def ancestor_sets(parents: tuple[int, ...]) -> list[set[int]]:
    require(all(type(parent) is int and 0 <= parent <= len(parents) for parent in parents),
            "invalid return-tree parent index")
    ancestors = []
    for vertex in range(len(parents) + 1):
        seen = {vertex}
        while vertex != 0:
            vertex = parents[vertex - 1]
            require(vertex not in seen, "cycle in return tree")
            seen.add(vertex)
        ancestors.append(seen)
    return ancestors


def multiply(left: Entry, right: Entry, degree: int) -> Entry | None:
    if left.column != right.row:
        return None
    if left.extra >= 0 or right.extra >= 0:
        if left.is_diagonal_unit():
            return right
        if right.is_diagonal_unit():
            return left
        return None
    word = left.word + right.word
    if len(word) > degree:
        return None
    return Entry(left.row, right.column, word)


def model(shape: Shape, degree: int):
    ancestors = ancestor_sets(shape.parents)
    core_size = len(ancestors)
    require(type(degree) is int and degree >= 1, "truncation degree must be a positive integer")
    require(type(shape.isolated) is int and shape.isolated >= 0, "invalid isolated vertex count")
    require(len(shape.heads) == 2 and all(type(v) is int and 0 <= v < core_size for v in shape.heads),
            "the two marked arrows must end at core vertices")
    total = core_size + shape.isolated
    letters = "xy"
    words = ["".join(w) for n in range(1, degree + 1) for w in product(letters, repeat=n)]
    basis = []
    for row in range(core_size):
        for col in range(core_size):
            if col in ancestors[row]:
                basis.append(Entry(row, col))
            last_letters = {letter for head, letter in zip(shape.heads, letters) if col in ancestors[head]}
            basis.extend(Entry(row, col, w) for w in words if w[-1] in last_letters)
    basis.extend(Entry(v, v) for v in range(core_size, total))
    root_corner = {entry.word for entry in basis if entry.row == 0 and entry.column == 0}
    require(root_corner == {"", *words}, "core corner differs from the entire coefficient algebra")
    generators = [Entry(child, parent) for child, parent in enumerate(shape.parents, start=1)]
    generators.extend(Entry(0, head, letter) for head, letter in zip(shape.heads, letters))
    for index, (row, col) in enumerate(shape.extra_edges):
        require(all(type(v) is int and 0 <= v < total for v in (row, col)), "invalid added arrow")
        arrow = Entry(row, col, extra=index)
        generators.append(arrow)
        basis.append(arrow)
    return basis, generators, total


def check(shape: Shape, degree: int) -> dict:
    basis, generators, total = model(shape, degree)
    index = {entry: i for i, entry in enumerate(basis)}
    require(len(index) == len(basis), "repeated coordinate in the matrix basis")
    table = {}
    by_left = defaultdict(list)
    by_right = defaultdict(list)
    units = {i for i, b in enumerate(basis) if b.is_diagonal_unit()}
    require(len(units) == total, "wrong number of scalar diagonal units")
    for i, a in enumerate(basis):
        for j, b in enumerate(basis):
            entry = multiply(a, b, degree)
            if entry is None:
                require(not (i == j and i in units), "scalar quotient product is wrong")
                continue
            require(entry in index, f"multiplication left the matrix space on {a}, {b}")
            k = index[entry]
            table[i, j] = k
            by_left[i].append((j, k))
            by_right[j].append((i, k))
            require((k in units) == (i == j and i in units), "scalar quotient product is wrong")
    for i, b in enumerate(basis):
        require(table.get((index[Entry(b.row, b.row)], i)) == i, "left unit fails")
        require(table.get((i, index[Entry(b.column, b.column)])) == i, "right unit fails")

    # Compare every triple with a nonzero value under either bracketing.
    # All other triples give zero on both sides by the definition of the table.
    triples = 0
    for (a, b), ab in table.items():
        for c, result in by_left[ab]:
            bc = table.get((b, c))
            require(table.get((a, bc)) == result, "left-associated triple disagrees")
            triples += 1
    for (b, c), bc in table.items():
        for a, result in by_right[bc]:
            ab = table.get((a, b))
            require(table.get((ab, c)) == result, "right-associated triple disagrees")

    radical = set(range(len(basis))) - units
    powers = [radical]
    while powers[-1]:
        following = {k for i in powers[-1] for j, k in by_left[i] if j in radical}
        require(following < powers[-1], "candidate radical failed the nilpotency test")
        powers.append(following)
    square = powers[1]
    ids = {index[g] for g in generators}
    require(len(ids) == len(generators), "displayed arrows were duplicated")
    generated = {k for j in ids for _, k in by_right[j]}
    require(generated == radical, "displayed arrows do not generate the full radical on the left")
    require(radical - square == ids, "the displayed arrows are not precisely a basis modulo the square")

    # Count each arrow in its own Peirce block, including multiple arrows.
    recovered = Counter((basis[i].row, basis[i].column) for i in radical - square)
    expected = Counter(enumerate(shape.parents, start=1))
    expected.update((0, head) for head in shape.heads)
    expected.update(shape.extra_edges)
    require(recovered == expected, "Gabriel quiver differs from the prescribed multigraph")
    core_corner_dimension = 2 ** (degree + 1) - 1
    final_corner_dimension = sum(b.row == 0 == b.column for b in basis)
    require(final_corner_dimension == core_corner_dimension + shape.extra_edges.count((0, 0)),
            "an added loop was lost from the final root corner")
    return {
        "shape": shape.name,
        "maximum_word_degree": degree,
        "dimension": len(basis),
        "core_corner_dimension": core_corner_dimension,
        "final_corner_dimension": final_corner_dimension,
        "radical_nilpotency_index": len(powers),
        "arrows": len(ids),
        "nonzero_products": len(table),
        "nonzero_associative_triples": triples,
    }


def check_amplification() -> dict:
    """Test a nonbasic lift with matrix blocks of sizes 2, 3 and 1."""
    shape = Shape("unequal matrix blocks", (0,), (1, 1), 1, ((1, 0), (0, 2), (2, 0)))
    degree, sizes = 2, (2, 3, 1)
    base, arrows, _ = model(shape, degree)
    # (a,i,j) is copy (i,j) of the basic entry a, even when a is a scalar unit.
    basis = {(a, i, j) for a in base
             for i in range(sizes[a.row]) for j in range(sizes[a.column])}
    constants = {x for x in basis if x[0].is_diagonal_unit()}
    radical = basis - constants
    table = {}
    for x in basis:
        a, i, j = x
        for y in basis:
            b, k, ell = y
            z = multiply(a, b, degree) if j == k else None
            if z is not None:
                table[x, y] = (z, i, ell)
                require(table[x, y] in basis, "amplified product leaves the basis")
            # Directly compare the quotient with M_2 x M_3 x M_1, off-diagonals included.
            expected = (a, i, ell) if x in constants and y in constants and a == b and j == k else None
            actual = table.get((x, y))
            require((actual if actual in constants else None) == expected, "matrix-unit quotient fails")

    def span_product(left, right):
        return {z for (x, y), z in table.items() if x in left and y in right}

    square = span_product(radical, radical)
    power, nil_index = radical, 1
    while power:
        following = span_product(power, radical)
        require(following < power, "block radical is not nilpotent")
        power, nil_index = following, nil_index + 1
    units = {x for x in constants if x[1] == x[2]}
    reps = {x for x in units if x[1] == 0}
    require(span_product(span_product(basis, reps), basis) == basis, "chosen corner is not full")
    corner = span_product(span_product(reps, radical), reps)
    require(corner == {(a, 0, 0) for a in base if not a.is_diagonal_unit()}, "primitive radical fails")
    corner_square = span_product(corner, corner)
    require(span_product(span_product(reps, square), reps) == corner_square, "compression loses a product")
    require(corner - corner_square == {(a, 0, 0) for a in arrows}, "wrong primitive quiver")
    expected_top = {(a, i, j) for a in arrows
                    for i in range(sizes[a.row]) for j in range(sizes[a.column])}
    require(radical - square == expected_top, "incorrect rectangular arrow multiplicities")

    # Left multiplication supplies each target row, but preserves the source column.
    lifts = {x for x in expected_top if x[1] == 0}
    require(span_product(basis, lifts) == radical, "one arrow lift per source column failed")
    require(span_product(basis, {x for x in lifts if x[2] == 0}) < radical,
            "forgetting the other source columns escaped the negative control")
    for unit in units:
        # Kill the selected standard basis vector in the corresponding simple representation.
        annihilator = radical | {x for x in constants if (x[0], x[2]) != (unit[0], unit[2])}
        require(span_product(basis, lifts | (units - {unit})) == annihilator,
                "coordinate maximal left ideal has incorrect generated span")
    return {"shape": shape.name, "block_sizes": sizes, "maximum_word_degree": degree,
            "dimension": len(basis), "semisimple_dimension": len(constants),
            "radical_dimension": len(radical), "radical_square_dimension": len(square),
            "radical_nilpotency_index": nil_index, "primitive_arrows": len(corner - corner_square),
            "amplified_arrow_coordinates": len(expected_top), "left_arrow_lifts": len(lifts),
            "coordinate_maximal_ideals_checked": len(units)}


def main() -> None:
    shapes = (
        Shape("two loops", (), (0, 0)),
        Shape("parallel heads", (0,), (1, 1)),
        Shape("loop and nested head", (0, 1), (0, 2)),
        Shape("strictly nested nonroot heads", (0, 1, 2), (1, 3)),
        Shape("merged return paths", (0, 1, 2, 2), (3, 4)),
        Shape("separate return paths", (0, 1, 0, 3), (2, 4)),
        Shape("isolated vertex and square-zero arrows", (0, 1, 1), (0, 2), 1,
              ((0, 0), (0, 2), (2, 0), (4, 4), (4, 0), (0, 4))),
    )
    results = [check(shape, degree) for shape in shapes for degree in (2, 3)]
    results.append(check_amplification())
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
