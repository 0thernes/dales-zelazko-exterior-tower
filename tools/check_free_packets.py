"""Exact signed contractions for a finite model of the free packet windows.

Take the six exterior pairs of distinct two-bit words as unnormalized basis
vectors of E. At the next level a packet contains four E factors. For every
word of n=1,2,3,4 basis labels we pad to four labels, choose a different
packet, expand their alternating tensor in 32-bit binary word coordinates,
and contract a raw suffix to recover the input labels. A contraction onto
the other packet checks the minus sign. The upper wedge order is two in this
scaled check. The full tower statement requires the aligned-survival proof.

Each E basis vector has squared norm 2. We can therefore work entirely
with signed integers and divide the resulting squared norm by 2**n to get
the homogeneous Hilbert norm squared for orthonormal substitutions.
"""

from itertools import combinations, product

if __package__:
    from .check_marginals import exterior_level, tensor_coordinates
else:
    from check_marginals import exterior_level, tensor_coordinates


def wedge(left, right, width):
    """Return the unnormalized antisymmetric tensor, including cancellations."""
    terms = tensor_coordinates((left, right), width)
    for word, coefficient in tensor_coordinates((right, left), width).items():
        terms[word] = terms.get(word, 0) - coefficient
    return {word: value for word, value in terms.items() if value}


def contract_suffix(vector, width, suffix, sign):
    """Apply sign times one raw coordinate functional to the last width bits."""
    mask = (1 << width) - 1
    return {word >> width: sign * value for word, value in vector.items()
            if word & mask == suffix}


def signed_coordinate(vector):
    """Use a negative coordinate when present, including its sign in the dual."""
    word = min(vector, key=lambda raw: (vector[raw], raw))
    return word, vector[word]


def check():
    basis, width = exterior_level([{0: 1}, {1: 1}], 1, 2, 2)
    raw_pairs = [{(a << 2) | b: 1, (b << 2) | a: -1}
                 for a, b in combinations(range(4), 2)]
    if width != 4 or basis != raw_pairs:
        raise AssertionError("incorrect signs or bit order in the six first-stage wedges")

    arity = 4
    packet_width = width * arity
    companion = [tensor_coordinates([v] * arity, width) for v in basis[:2]]
    if wedge(companion[0], companion[0], packet_width):
        raise AssertionError("wedging a packet with itself must give zero")

    totals = []
    commutator_square = {(0, 1, 0, 1): 1, (0, 1, 1, 0): -1,
                         (1, 0, 0, 1): -1, (1, 0, 1, 0): 1}
    polynomial = {}
    for degree in range(1, arity + 1):
        occupied = set()
        for labels in product(range(len(basis)), repeat=degree):
            factors = [basis[i] for i in labels]
            padding = [basis[0]] * (arity - degree)
            packet = tensor_coordinates(factors + padding, width)
            other = companion[int(packet == companion[0])]
            block = wedge(packet, other, packet_width)
            if len(block) != 2 * 4**arity:
                raise AssertionError("unexpected overlapping or missing exterior coordinates")
            raw, sign = signed_coordinate(other)
            recovered = contract_suffix(block, packet_width, raw, sign)
            if recovered != packet:
                raise AssertionError("selecting the second packet failed to return the first")
            raw, sign = signed_coordinate(packet)
            reverse = contract_suffix(block, packet_width, raw, sign)
            if reverse != {raw: -coef for raw, coef in other.items()}:
                raise AssertionError("selecting the first packet failed the reversed-sign control")

            raw, sign = signed_coordinate(tensor_coordinates(padding, width))
            recovered = contract_suffix(recovered, width * len(padding), raw, sign)
            expected = tensor_coordinates(factors, width)
            if recovered != expected or not occupied.isdisjoint(recovered):
                raise AssertionError("a recovered monomial changed or overlaps another monomial")
            if sum(v * v for v in recovered.values()) != 2**degree:
                raise AssertionError("a recovered monomial has the wrong squared norm")
            occupied.update(recovered)
            if labels in commutator_square:
                # Evaluate [X,Y]^2 + i*XYXY as pairs of signed integers.
                coefficient = commutator_square[labels]
                extra = int(labels == (0, 1, 0, 1))
                for raw, v in recovered.items():
                    polynomial[raw] = (coefficient * v, extra * v)
        if len(occupied) != (2 * len(basis))**degree:
            raise AssertionError("incorrect number of supported raw words")
        totals.append(len(basis)**degree)

    # An independent route first evaluates XY-YX on raw coordinates and then
    # squares the resulting tensor. Norm alone would miss a flipped real sign.
    commutator = wedge(basis[0], basis[1], width)
    direct_real = tensor_coordinates((commutator, commutator), width * 2)
    direct_imag = tensor_coordinates((basis[0], basis[1]) * 2, width)
    if polynomial != {raw: (v, direct_imag.get(raw, 0)) for raw, v in direct_real.items()}:
        raise AssertionError("complex polynomial disagrees with the raw commutator square")
    real_norm = sum(a*a for a, _ in polynomial.values())
    full_norm = sum(a*a + b*b for a, b in polynomial.values())
    if (real_norm, full_norm) != (4 * 2**arity, 5 * 2**arity):
        raise AssertionError("incorrect polynomial norm at degree four")
    return totals, real_norm // 2**arity, full_norm // 2**arity


if __name__ == "__main__":
    counts, real, full = check()
    print(f"Recovered {counts} orthogonal monomials in degrees 1 through 4 "
          "by signed raw suffix contractions.")
    print(f"Normalized squared norms: [X,Y]^2 gives {real} and [X,Y]^2 + i*XYXY gives {full}.")
