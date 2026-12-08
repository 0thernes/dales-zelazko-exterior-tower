"""Check a Fourier packet metric with QGTL's native differential-geometry API.

Pass a built QGTL shared library as the sole argument. The normalized packet is
u_a(t)=exp(2 pi i a t)/sqrt(K), a=0,...,K-1, with t in turns. The convention
g=Re(<u'|u'>-<u'|u><u|u'>) gives pi^2(K^2-1)/3, without the factor four
sometimes used for quantum Fisher information. An unnormalized packet would
first need division by its norm.
"""

import argparse
import cmath
import ctypes
import hashlib
import math
from pathlib import Path


class ComplexDouble(ctypes.Structure):
    _fields_ = [("real", ctypes.c_double), ("imag", ctypes.c_double)]


def as_array(values):
    return (ComplexDouble * len(values))(*(ComplexDouble(z.real, z.imag) for z in values))


def check(library_path):
    library = ctypes.CDLL(str(library_path.resolve()))
    create = library.diffgeo_engine_create
    create.argtypes, create.restype = [], ctypes.c_void_p
    destroy = library.diffgeo_engine_destroy
    destroy.argtypes, destroy.restype = [ctypes.c_void_p], None
    metric = library.diffgeo_compute_fubini_study
    array = ctypes.POINTER(ComplexDouble)
    metric.argtypes = [ctypes.c_void_p, array, ctypes.c_size_t, array,
                       ctypes.c_size_t, ctypes.POINTER(ctypes.c_double)]
    metric.restype = ctypes.c_bool

    engine = create()
    if not engine:
        raise RuntimeError("QGTL engine allocation failed")

    def evaluate(state, tangent):
        result = ctypes.c_double()
        if not metric(engine, as_array(state), len(state), as_array(tangent), 1, ctypes.byref(result)):
            raise RuntimeError("QGTL rejected the state or tangent")
        return result.value

    try:
        print(f"Shared library {library_path.name}, SHA-256 {hashlib.sha256(library_path.read_bytes()).hexdigest()}")
        maximum_error = 0.0
        for size in (4, 9, 16, 64):
            expected = math.pi**2 * (size**2 - 1) / 3
            for t in (0.0, 0.123, 0.5):
                state = [cmath.exp(2j * math.pi * a * t) / math.sqrt(size) for a in range(size)]
                for gauge in (0.0, 0.75):
                    # Add a pure phase derivative i*gauge*u at the evaluation point.
                    tangent = [1j * (2 * math.pi * a + gauge) * z for a, z in enumerate(state)]
                    value = evaluate(state, tangent)
                    if not math.isclose(value, expected, rel_tol=1e-12):
                        raise ValueError(f"incorrect metric for K={size}, t={t}, gauge={gauge}")
                    maximum_error = max(maximum_error, abs(value / expected - 1))
            # Exact trigonometric rearrangement of the squared normalized overlap:
            # 1-|<u(t),u(t+d)>|^2 = 4/K^2 sum_r (K-r) sin^2(pi r d).
            delta = 1 / (1024 * size)
            ratio = 4 * math.fsum((size-r) * math.sin(math.pi*r*delta)**2
                                  for r in range(1, size)) / (size * delta)**2
            if not math.isclose(ratio, expected, rel_tol=3e-6):
                raise ValueError("the finite-separation overlap disagrees with the metric")
            print(f"K={size}: QGTL {value:.15g}, analytic {expected:.15g}, overlap loss / d^2 {ratio:.15g}")
        doubled = evaluate(state, [2 * z for z in tangent])
        if math.isclose(doubled, expected, rel_tol=1e-12) or not math.isclose(
            doubled, 4 * expected, rel_tol=1e-12
        ):
            raise ValueError("doubling the tangent failed the fourfold metric control")
        print(f"24 phase and gauge checks, maximum relative error {maximum_error:.6g}")
        print(f"Doubled-tangent control at K=64: metric ratio {doubled / expected:.12g}")
    finally:
        destroy(engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="path to the native QGTL shared library")
    args = parser.parse_args()
    try:
        check(args.library)
    except (OSError, AttributeError, ValueError, RuntimeError) as error:
        parser.exit(1, f"packet geometry check failed: {error}\n")
