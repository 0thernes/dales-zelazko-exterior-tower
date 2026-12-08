"""Exact scaled matrix-pencil check for B=k=4, d=2 and unnormalized wedges."""

from itertools import combinations, permutations, product


def signed_words(packets):
    """Yield sign and raw bits, positive on the given packet order."""
    for order in permutations(range(len(packets))):
        inversions = sum(a > b for i, a in enumerate(order) for b in order[i + 1 :])
        yield (-1) ** inversions, "".join(packets[i] for i in order)


def word_matrix(word):
    """Multiply D=diag(2,4) or P=swap on the right, in word order."""
    a, b, c, d = 1, 0, 0, 1
    for bit in word:
        if bit == "0":
            a, b, c, d = 2 * a, 4 * b, 2 * c, 4 * d
        elif bit == "1":
            a, b, c, d = b, a, d, c
        else:
            raise ValueError(f"invalid bit {bit!r}")
    return a, b, c, d


def evaluate(terms):
    total = [0] * 4
    for sign, word in terms:
        for i, entry in enumerate(word_matrix(word)):
            total[i] += sign * entry
    return tuple(total)


def main():
    # The marked packet is first on the left and last on the right.
    left_packets = ("1000", "0000", "0001", "0010")
    right_packets = ("0000", "0010", "0100", "0001")
    left = [(s, w[1:]) for s, w in signed_words(left_packets) if w[0] == "1"]
    right = [(s, w[:-1]) for s, w in signed_words(right_packets) if w[-1] == "1"]
    if len(left) != 6 or len(right) != 6:
        raise ValueError("boundary contractions should select six permutations each")
    expected_half = (1376256, 0, 0, 24379392)
    if evaluate(left) != expected_half or evaluate(right) != expected_half:
        raise ValueError("incorrect signed 15-bit boundary matrix")

    # Also exercise the nonempty whole-packet contractions when k > 2d.
    # This is a separate local wedge-six check with two extra basis packets.
    extra = ("1110", "1111")
    prefix = "".join(extra) + "1"
    suffix = "1" + "".join(extra)
    trimmed_left = [
        (s, w[len(prefix) :])
        for s, w in signed_words(extra + left_packets)
        if w.startswith(prefix)
    ]
    trimmed_right = [
        (s, w[: -len(suffix)])
        for s, w in signed_words(right_packets + extra)
        if w.endswith(suffix)
    ]
    if sorted(trimmed_left) != sorted(left) or sorted(trimmed_right) != sorted(right):
        raise ValueError(
            "whole-packet and single-bit contractions changed the boundary terms"
        )

    # Evaluate the actual 30-letter words without assuming that the halves
    # have been multiplied correctly or that the right slice has positive sign.
    boundary = evaluate((s * t, u + v) for (s, u), (t, v) in product(left, right))
    if boundary != (1894080577536, 0, 0, 594354754289664):
        raise ValueError(f"incorrect 30-bit boundary matrix {boundary}")

    # Every 31-bit window contains a complete aligned 16-bit block. Check the
    # image of every basis wedge of four distinct raw 4-bit packets.
    for offset in range(16):
        start = offset
        end = start + 31
        if not any(start <= i and i + 16 <= end for i in (0, 16, 32)):
            raise ValueError(f"no full block at offset {offset}")
    packets = ["".join(bits) for bits in product("01", repeat=4)]
    wedges = 0
    for chosen in combinations(packets, 4):
        if evaluate(signed_words(chosen)) != (0, 0, 0, 0):
            raise ValueError(f"nonzero complete wedge {chosen}")
        wedges += 1
    print(f"Six signed terms per 15-bit half give {expected_half} in row order.")
    print(f"The 36 signed 30-bit words give {boundary} in row order.")
    print(
        "Contracting two extra packets at each outer edge preserved all signed terms."
    )
    print(f"All {wedges} complete basis wedges vanish for this pair.")
    print("All 16 offsets of a 31-bit window contain a complete block.")


if __name__ == "__main__":
    main()
