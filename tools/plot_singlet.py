"""Render the degree-eight singlet figure. Tested with matplotlib==3.9.4, numpy==2.0.2.

From the repository root, run: python tools/plot_singlet.py
The rational calculations use only the standard library and local verifiers.
"""

from fractions import Fraction
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch

if __package__:
    from .generated_output import write_generated_bytes
    from .singlet_check import projection
    from .verify import orthogonalize, window_rows
else:
    from generated_output import write_generated_bytes
    from singlet_check import projection
    from verify import orthogonalize, window_rows

OUTPUT = Path(__file__).resolve().parents[1] / "paper" / "singlet-projections.png"
LENGTH = 8
INK = "#192d3c"


def diagonal(rows):
    basis = orthogonalize(rows)
    values = [
        sum((Fraction(v.get(word, 0) ** 2, norm) for v, norm in basis), Fraction(0))
        for word in range(2**LENGTH)
    ]
    if sum(values) != len(basis):
        raise ValueError("The projector trace differs from its rank.")
    return values, len(basis)


def exact_panels():
    # Degree eight has one row for four complete pairs in the first phase,
    # and four rows for the two free endpoint bits in the second phase.
    rows = window_rows(LENGTH)
    first, second, combined = [diagonal(part) for part in (rows[:1], rows[1:], rows)]
    if [first[1], second[1], combined[1]] != [1, 4, 5]:
        raise ValueError("Unexpected projector ranks.")
    if any(value != projection(LENGTH, word) for word, value in enumerate(combined[0])):
        raise ValueError("Gram computation differs from the closed form.")
    peak = max(combined[0])
    maximizers = {i for i, value in enumerate(combined[0]) if value == peak}
    if peak != Fraction(25, 144) or maximizers != {0b01010101, 0b10101010}:
        raise ValueError("Unexpected maximizers in the full span.")
    return first, second, combined


def word_index(odd, even):
    odd_bits = f"{odd:04b}"
    even_bits = f"{even:04b}"
    return int("".join(a + b for a, b in zip(odd_bits, even_bits)), 2)


def main():
    panels = exact_panels()
    levels = sorted({value for values, _ in panels for value in values})
    colors = ["#f0f3f3", "#b9dfc7", "#6fc8bb", "#3493a1", "#386495", "#412b67"]
    if len(levels) != len(colors):
        raise ValueError("The palette must cover every distinct exact value.")
    level_index = {value: i for i, value in enumerate(levels)}
    cmap = ListedColormap(colors)
    norm = BoundaryNorm([i - 0.5 for i in range(len(colors) + 1)], len(colors))
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
    fig, axes = plt.subplots(1, 3, figsize=(12.4, 6.05))
    fig.subplots_adjust(left=0.071, right=0.979, bottom=0.262, top=0.785, wspace=0.25)
    fig.text(0.041, 0.95, "Singlet window projections in degree eight",
             fontsize=21, weight="bold", va="top")
    fig.text(0.042, 0.873,
             "Each cell is one binary word. Rows encode its odd-position bits and columns its even-position bits, in hexadecimal.",
             fontsize=11)
    titles = ["Pairs starting at position 1", "Pairs starting at position 2", "Span of both phases"]
    ticks = [f"{i:X}" for i in range(16)]
    for ax, (values, rank), title in zip(axes, panels, titles):
        grid = [[level_index[values[word_index(odd, even)]] for even in range(16)]
                for odd in range(16)]
        ax.imshow(grid, interpolation="nearest", cmap=cmap, norm=norm)
        ax.set_title(title, fontsize=12.2, weight="bold", pad=9)
        ax.set_xticks(range(16), ticks)
        ax.set_yticks(range(16), ticks)
        ax.tick_params(axis="both", labelsize=6.8, length=0, pad=2.8, colors=INK)
        for edge in ax.spines.values():
            edge.set_color("#b4c4c9")
            edge.set_linewidth(0.65)
        nonzero = sum(value > 0 for value in values)
        ax.set_xlabel(f"Rank {rank}   ·   {nonzero} nonzero cells", fontsize=9, color=INK, labelpad=9)
    axes[0].set_ylabel("Odd-position bits   (hex)", fontsize=9, color=INK, labelpad=6)
    handles = [Patch(facecolor=color, edgecolor="#839198", linewidth=0.45, label=str(value))
               for value, color in zip(levels, colors)]
    fig.legend(handles=handles, title="Exact squared projection norm", loc="lower center",
               bbox_to_anchor=(0.5, 0.067), ncol=len(handles), frameon=False, handlelength=1.5,
               columnspacing=2.1, fontsize=10, title_fontsize=10)
    fig.text(0.5, 0.035,
             "Finite binary model with pair state (01 − 10)/√2.  The two alternating words attain 25/144 in the full span.",
             ha="center", fontsize=9)
    with BytesIO() as image:
        fig.savefig(image, format="png", dpi=220, facecolor="white",
                    metadata={"Title": "Singlet window projections in degree eight"})
        write_generated_bytes(OUTPUT, image.getvalue())
    plt.close(fig)
    print(f"Wrote {OUTPUT} from three exact Gram calculations.")


if __name__ == "__main__":
    main()
