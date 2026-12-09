"""Compare native Moonlab singlet-span projector diagonals with the rational formula."""

import argparse
import ctypes
import os
from contextlib import ExitStack
from pathlib import Path

if __package__:
    from .singlet_check import projection
else:
    from singlet_check import projection


class StateHead(ctypes.Structure):
    """CPU state prefix from Moonlab src/quantum/state.h. Moonlab owns the allocation."""

    _fields_ = [
        ("num_qubits", ctypes.c_size_t),
        ("state_dim", ctypes.c_size_t),
        ("amplitudes", ctypes.POINTER(ctypes.c_double)),
    ]


def bind(library):
    state = ctypes.POINTER(StateHead)
    library.quantum_state_create.argtypes = [ctypes.c_int]
    library.quantum_state_create.restype = state
    library.quantum_state_destroy.argtypes = [state]
    library.quantum_state_destroy.restype = None
    for name, arity in (("gate_hadamard", 1), ("gate_cnot", 2), ("gate_pauli_x", 1), ("gate_pauli_z", 1)):
        gate = getattr(library, name)
        gate.argtypes = [state] + [ctypes.c_int] * arity
        gate.restype = ctypes.c_int


def apply(gate, state, *qubits):
    status = gate(state, *qubits)
    if status:
        raise RuntimeError(f"Moonlab {gate.__name__} on {qubits} returned {status}")


def native_column(library, np, length, pairs, free, label):
    state = library.quantum_state_create(length)
    if not state:
        raise MemoryError(f"Moonlab could not allocate {length} qubits")
    try:
        size = 1 << length
        head = state.contents
        if head.num_qubits != length or head.state_dim != size or not head.amplitudes:
            raise ValueError("Moonlab state header disagrees with the requested CPU state")
        for bit, qubit in enumerate(free):
            if label & (1 << bit):
                apply(library.gate_pauli_x, state, qubit)
        for a, b in pairs:
            apply(library.gate_hadamard, state, a)
            apply(library.gate_cnot, state, a, b)
            apply(library.gate_pauli_x, state, b)
            apply(library.gate_pauli_z, state, a)
        # The C99 double _Complex array is interleaved real and imaginary doubles.
        raw = np.ctypeslib.as_array(head.amplitudes, shape=(2 * size,))
        return raw.view(np.complex128).copy()
    finally:
        library.quantum_state_destroy(state)


def check_qubit_order(library, np, tolerance):
    """Single X gates distinguish qubit numbering even when the projector is reflection-invariant."""
    for qubit in range(3):
        column = native_column(library, np, 3, [], [qubit], 1)
        if len(column) != 8 or not all(
            abs(abs(value) - int(word == 1 << qubit)) <= tolerance
            for word, value in enumerate(column)
        ):
            raise ValueError(f"X on qubit {qubit} must prepare basis index {1 << qubit}")


def compare(library, np):
    tolerance = 1e-12
    check_qubit_order(library, np, tolerance)
    singlet = native_column(library, np, 2, [(0, 1)], [], 0)
    target = np.array([0, -1, 1, 0]) / np.sqrt(2)
    overlap = abs(np.vdot(target, singlet))
    if not (abs(np.linalg.norm(singlet) - 1) <= tolerance and abs(overlap - 1) <= tolerance):
        raise ValueError("Native two-qubit preparation failed the signed singlet overlap check")
    print("Single X gates on qubits 0, 1, 2 prepare basis indices 1, 2, 4.")
    print("length columns rank max_abs_error")
    count = 0
    worst = 0.0
    for length in range(1, 13):
        columns = []
        for offset in (0, 1):
            pairs = [(a, a + 1) for a in range(offset, length - 1, 2)]
            occupied = {q for pair in pairs for q in pair}
            free = [q for q in range(length) if q not in occupied]
            for label in range(1 << len(free)):
                columns.append(native_column(library, np, length, pairs, free, label))
        basis, values, _ = np.linalg.svd(np.column_stack(columns), full_matrices=False)
        rank = int(np.count_nonzero(values > tolerance))
        diagonal = (abs(basis[:, :rank]) ** 2).sum(axis=1)
        exact = [float(projection(length, word)) for word in range(1 << length)]
        error = float(np.max(np.abs(diagonal - exact)))
        if not error <= tolerance:
            raise ValueError(f"Length {length} exceeds tolerance: {error}")
        print(length, len(columns), rank, format(error, ".17g"))
        count += len(exact)
        worst = max(worst, error)
    print(f"{count} coordinates, maximum absolute error {worst:.17g}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Moonlab CPU shared library")
    parser.add_argument("--dll-dir", type=Path, action="append", default=[],
                        help="Windows directory containing dependent DLLs (repeatable)")
    args = parser.parse_args()
    if args.dll_dir and os.name != "nt":
        parser.error("--dll-dir requires Windows")
    try:
        import numpy as np
    except ImportError:
        parser.error("this optional control requires NumPy")
    with ExitStack() as resources:
        try:
            for directory in args.dll_dir:
                resources.enter_context(os.add_dll_directory(str(directory.resolve(strict=True))))
            library = ctypes.CDLL(str(args.library.resolve(strict=True)))
            bind(library)
        except (OSError, AttributeError) as exc:
            parser.error(str(exc))
        compare(library, np)


if __name__ == "__main__":
    main()
