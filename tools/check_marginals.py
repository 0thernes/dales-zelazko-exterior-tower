"""Exhaustive signed exterior expansions and phase counts for small towers."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product


def tensor_coordinates(vectors, width):
    """Concatenate words of fixed width, multiplying signed coefficients."""
    terms = {0: 1}
    for vector in vectors:
        terms = {
            (prefix << width) | suffix: coefficient * sign
            for prefix, coefficient in terms.items()
            for suffix, sign in vector.items()
        }
    return terms


def exterior_level(basis, width, packet_order, wedge_order):
    """Expand a wedge basis over tensor packets in the raw word coordinates."""
    packets = [
        tensor_coordinates(factors, width)
        for factors in product(basis, repeat=packet_order)
    ]
    packet_width = width * packet_order
    ordered_signs = []
    for perm in permutations(range(wedge_order)):
        inversions = sum(a > b for a, b in combinations(perm, 2))
        ordered_signs.append((perm, (-1) ** inversions))
    result = []
    for selection in combinations(packets, wedge_order):
        vector = Counter()
        for perm, sign in ordered_signs:
            factors = [selection[i] for i in perm]
            for word, coefficient in tensor_coordinates(factors, packet_width).items():
                vector[word] += sign * coefficient
        if any(abs(value) != 1 for value in vector.values()):
            raise AssertionError("a wedge coordinate canceled or repeated")
        result.append(dict(vector))
    return result, packet_width * wedge_order


def support(basis):
    """Return all supported words after checking multiplicity and disjointness."""
    words = [word for vector in basis for word in vector]
    if len(set(words)) != len(words) or len({len(vector) for vector in basis}) != 1:
        raise AssertionError("basis supports overlap or have different sizes")
    return words


def phased_histogram(words, width, n):
    """Count windows in two independent words for all possible starting phases."""
    if not 1 <= n <= width + 1:
        raise ValueError("this two-word count requires 1 <= n <= width + 1")
    denominator = width * len(words) ** 2
    counts = Counter()
    for phase in range(width):
        remaining = width - phase
        if n <= remaining:
            shift = remaining - n
            mask = (1 << n) - 1
            for word in words:
                counts[(word >> shift) & mask] += len(words)
        else:
            suffix_mask = (1 << remaining) - 1
            prefix_bits = n - remaining
            left = Counter(word & suffix_mask for word in words)
            right = Counter(word >> (width - prefix_bits) for word in words)
            for suffix, left_count in left.items():
                for prefix, right_count in right.items():
                    counts[(suffix << prefix_bits) | prefix] += left_count * right_count
    if sum(counts.values()) != denominator:
        raise AssertionError("phase count is incomplete")
    return [Fraction(counts[word], denominator) for word in range(1 << n)]


def check_first_level(packet_width, wedge_order):
    if packet_width < 1 or not 2 <= wedge_order <= 1 << packet_width:
        raise ValueError("require a positive packet width and 2 <= wedge order <= alphabet size")
    alphabet = 1 << packet_width
    covariance_magnitude = Fraction(wedge_order - 1, wedge_order * (alphabet - 1))
    basis, width = exterior_level([{0: 1}, {1: 1}], 1, packet_width, wedge_order)
    words = support(basis)
    for n in range(1, packet_width + 2):
        observed = phased_histogram(words, width, n)
        for word, probability in enumerate(observed):
            expected = Fraction(1, 1 << n)
            if n == packet_width + 1:
                same = (word >> packet_width) == (word & 1)
                sign_product = 1 if same else -1
                expected *= 1 - sign_product * covariance_magnitude
            if probability != expected:
                raise AssertionError((packet_width, n, word, probability, expected))
    print(f"B={packet_width}, k={wedge_order}: exact first deviation in degree {packet_width + 1}")
    return basis, width


def main():
    basis, width = check_first_level(2, 2)
    check_first_level(4, 4)
    check_first_level(2, 3)
    upper_basis, upper_width = exterior_level(basis, width, 2, 2)
    lower_words = support(basis)
    upper_words = support(upper_basis)
    for n in range(1, width + 2):
        lower = phased_histogram(lower_words, width, n)
        upper = phased_histogram(upper_words, upper_width, n)
        if lower != upper:
            raise AssertionError(f"two-level distributions differ at length {n}")
    print(f"{len(upper_words)} upper words: all phased marginals agree through degree {width + 1}")


if __name__ == "__main__":
    main()
