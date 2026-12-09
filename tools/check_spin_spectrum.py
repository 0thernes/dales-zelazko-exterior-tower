"""Compare exact spin covariances with signed exterior expansions on small towers."""

from fractions import Fraction as F

if __package__:
    from .check_marginals import exterior_level, support
else:
    from check_marginals import exterior_level, support

try:
    popcount = int.bit_count
except AttributeError:  # Python 3.9
    def popcount(value):
        return bin(value).count("1")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def predicted_step(f, g, width, order, alphabet):
    """Apply the real, even multipliers to one component of Laurent coefficients."""
    result_f = dict(f)
    result_g = {}
    for lag, value in g.items():
        for distance in range(1 - order, order):
            index = lag + distance * width
            h = F(order - abs(distance), order**2)
            result_f[index] = result_f.get(index, 0) - (
                value * (order * h - int(distance == 0)) / (alphabet - 1)
            )
            result_g[index] = result_g.get(index, 0) + (
                value * h * (alphabet - order) / (alphabet - 1)
            )
    return (
        {lag: value for lag, value in result_f.items() if value},
        {lag: value for lag, value in result_g.items() if value},
    )


def direct_spectra(basis, length, width):
    """Get spin products from word bits and conditional means from basis supports."""
    words = support(basis)
    nwords = len(words)
    label_size = len(basis[0])
    label_sums = []
    for vector in basis:
        # Bit 0 is the rightmost spin. Reversing all coordinates leaves the
        # autocorrelations unchanged. Below we reverse phase indices explicitly.
        label_sums.append([
            sum(1 - 2 * ((word >> i) & 1) for word in vector)
            for i in range(length)
        ])
    for i in range(length):
        require(sum(row[i] for row in label_sums) == 0, "single-site mean is nonzero")

    f, g = {}, {}
    for lag in range(length):
        mask = (1 << (length - lag)) - 1
        unequal = sum(popcount((word ^ (word >> lag)) & mask) for word in words)
        # Terms crossing into the next independent upper block vanish.
        pooled = F((length - lag) * nwords - 2 * unequal, length * nwords)
        label = F(
            sum(row[i] * row[i + lag] for row in label_sums for i in range(length - lag)),
            length * len(basis) * label_size**2,
        )
        if pooled:
            f[lag] = f[-lag] = pooled
        if label:
            g[lag] = g[-lag] = label
    phase_means = []
    for phase in range(length):
        if phase + width < length:
            index = length - 1 - phase - width
            unequal = sum(((word ^ (word >> width)) >> index) & 1 for word in words)
            phase_means.append(F(nwords - 2 * unequal, nwords))
        else:
            # Factor the boundary product over two independent raw word draws.
            first = length - 1 - phase
            second = length - 1 - ((phase + width) % length)
            phase_means.append(F(
                sum(row[first] for row in label_sums) * sum(row[second] for row in label_sums),
                nwords**2,
            ))
    return f, g, phase_means


def check_tower(stages):
    basis, length = [{0: 1}, {1: 1}], 1
    f = g = {0: F(1)}
    variance = F(1)
    for packet_order, wedge_order in stages:
        width = length * packet_order
        alphabet = len(basis) ** packet_order
        f, g = predicted_step(f, g, width, wedge_order, alphabet)
        basis, length = exterior_level(basis, length, packet_order, wedge_order)
        measured_f, measured_g, phase_means = direct_spectra(basis, length, width)
        require(f == measured_f, "word spectrum differs from recurrence")
        require(g == measured_g, "conditional-mean spectrum differs from recurrence")
        expected = [-variance / (alphabet - 1)] * (length - width) + [F(0)] * width
        require(phase_means == expected, "lag-B conditional covariance differs by phase")
        variance *= F(alphabet - wedge_order, wedge_order * (alphabet - 1))
        require(g.get(0, 0) == variance, "label mean square differs from recurrence")
        words = sum(map(len, basis))
        print(
            f"B={width}, k={wedge_order}, K={alphabet}, L={length}: {words} words, "
            f"{len(basis)} labels, {2 * length - 1} lags in both spectra, "
            f"{length} phases, label variance {variance}"
        )


def centered_cylinder_rows(words, length):
    """Two valid five-bit windows in a six-bit block; omit the four boundary offsets."""
    scale = len(words)
    raw = {}
    for word in words:
        values = []
        for offset in range(length - 4):
            bits = (word >> (length - 5 - offset)) & 31
            real = 2 * (bits >> 4) + int(bits == 0b00011)
            imag = (bits & 1) - int(bits == 0b00001)
            values.append((real, imag))
        raw[word] = values
    means = [
        (sum(row[i][0] for row in raw.values()), sum(row[i][1] for row in raw.values()))
        for i in range(length - 4)
    ]
    require(means == [(26, 12), (25, 11)] and scale == 24, "incorrect per-offset means")
    return {
        word: [(i, scale * a - means[i][0], scale * b - means[i][1])
               for i, (a, b) in enumerate(row)]
        for word, row in raw.items()
    }


def add_cylinder_products(row, totals):
    """Add the nonnegative lags of Y(t+h) times the complex conjugate of Y(t)."""
    for index, (i, a, b) in enumerate(row):
        for j, c, d in row[index:]:
            coefficient = totals[j - i]
            coefficient[0] += c * a + d * b
            coefficient[1] += d * a - c * b


def cylinder_spectra(basis, length, block_length, values):
    """Count individual word products and products of label means directly."""
    word_total = [[0, 0] for _ in range(length)]
    label_total = [[0, 0] for _ in range(length)]
    mask = (1 << block_length) - 1
    for vector in basis:
        sums = [[0, 0] for _ in range(length)]
        for word in vector:
            row = []
            for offset in range(0, length, block_length):
                block = (word >> (length - offset - block_length)) & mask
                for i, a, b in values[block]:
                    pos = offset + i
                    sums[pos][0] += a
                    sums[pos][1] += b
                    row.append((pos, a, b))
            add_cylinder_products(row, word_total)
        add_cylinder_products([(i, a, b) for i, (a, b) in enumerate(sums) if a or b], label_total)
    scale = len(values)
    label_size = len(basis[0])
    word_den = length * len(basis) * label_size * scale**2
    spectra = []
    for totals, denominator in ((word_total, word_den), (label_total, word_den * label_size)):
        real, imag = {}, {}
        for lag, (a, b) in enumerate(totals):
            if a:
                real[lag] = real[-lag] = F(a, denominator)
            if b:
                require(lag > 0, "imaginary constant coefficient")
                imag[lag], imag[-lag] = F(b, denominator), F(-b, denominator)
        spectra.append((real, imag))
    return spectra


def check_quarter_turn_densities(basis, length, values, spectra):
    """Check both signed densities by direct Gaussian-integer word and label powers."""
    # At z=direction*i the density uses F(conj(z)). Each marked word has
    # amplitude Y_0 + conj(z)*Y_1 at its only two nonzero offsets.
    label_size = len(basis[0])
    denominator = length * len(basis) * label_size * len(values)**2
    cosine = (1, 0, -1, 0)
    sine = (0, 1, 0, -1)
    for direction, control in ((1, (F(647, 1728), F(67, 1728))),
                               (-1, (F(715, 1728), F(7, 192)))):
        word_power = label_power = 0
        for vector in basis:
            label_real = label_imag = 0
            for word in vector:
                (first, a, b), (second, c, d) = values[word]
                require((first, second) == (0, 1), "quarter-turn control assumes offsets 0 and 1")
                real, imag = a + direction * d, b - direction * c
                word_power += real**2 + imag**2
                label_real += real
                label_imag += imag
            label_power += label_real**2 + label_imag**2
        direct = F(word_power, denominator), F(label_power, denominator * label_size)
        require(direct == control, "incorrect direct quarter-turn word or label density")
        reflected = tuple(
            sum(a * cosine[h % 4] for h, a in real.items())
            + direction * sum(b * sine[h % 4] for h, b in imag.items())
            for real, imag in spectra
        )
        require(reflected == direct, "quarter-turn density has the wrong Fourier orientation")


def check_complex_cylinder():
    lower, size = exterior_level([{0: 1}, {1: 1}], 1, 2, 3)
    values = centered_cylinder_rows(support(lower), size)
    f, g = cylinder_spectra(lower, size, size, values)
    check_quarter_turn_densities(lower, size, values, (f, g))
    # Explicit signed witnesses distinguish orientation from its complex conjugate.
    require((f[0][1], f[1][1]) == (F(-7, 1728), F(-17, 1728)), "word lag +1")
    require((g[0][1], g[1][1]) == (F(5, 1728), F(1, 1728)), "label lag +1")
    upper, length = exterior_level(lower, size, 2, 2)
    observed_f, observed_g = cylinder_spectra(upper, length, size, values)
    for part in (0, 1):
        expected = predicted_step(f[part], g[part], 2 * size, 2, len(lower)**2)
        require(expected == (observed_f[part], observed_g[part]), "complex cylinder recurrence")
    require(observed_f[1][2 * size + 1] == F(-1, 51840), "imaginary upper lag +13")
    print(f"Five-bit complex cylinder: {sum(map(len, upper))} words, {len(upper)} labels, "
          f"{2 * length - 1} signed lags in both spectra; upper lag +13 has imaginary part -1/51840")
    print("Word density at +i and -i: 647/1728 and 715/1728; "
          "label density: 67/1728 and 7/192.")


if __name__ == "__main__":
    check_tower([(2, 2), (2, 2)])
    check_tower([(4, 4)])
    check_complex_cylinder()
