"""Plot the exact early-degree tree resolvent formula in logarithmic coordinates."""

import math
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

if __package__:
    from .generated_output import write_generated_bytes
else:
    from generated_output import write_generated_bytes

OUTPUT = Path(__file__).resolve().parents[1] / "paper" / "tree-resolvent.png"


def log10_resolvent(depth, radius):
    """Log10 of radius^-1 sum_{n=0}^depth (2e/radius)^n for the full fibers."""
    if not 0 <= depth <= 1024 or not math.isfinite(radius) or radius <= 0:
        raise ValueError("use depths 0 through 1024 and a positive finite radius")
    slope = math.log(2) + 1 - math.log(radius)
    peak = max(0, depth * slope)
    scaled = math.fsum(math.exp(n * slope - peak) for n in range(depth + 1))
    return (peak + math.log(scaled) - math.log(radius)) / math.log(10)


def main():
    # Check the stable numerical evaluation against direct summation in a safe range.
    for radius in (1, 2, 2 * math.e, 8):
        for depth in range(18):
            direct = math.log10(math.fsum((2 * math.e / radius)**n / radius for n in range(depth + 1)))
            if not math.isclose(log10_resolvent(depth, radius), direct, abs_tol=1e-12):
                raise ArithmeticError("resolvent sum differs from its reference")
    depths = list(range(0, 1025, 8))
    fig, axis = plt.subplots(figsize=(8.6, 4.75))
    fig.subplots_adjust(left=.12, right=.95, bottom=.16, top=.82)
    fig.suptitle("Resolvent growth on finite trees", x=.12, ha="left", fontsize=19, weight="bold")
    axis.set_title("Each finite tree image is nilpotent. The tensor in the full algebra has unit disk spectrum.",
                   loc="left", fontsize=10, pad=12)
    for radius, color in ((1, "#75436e"), (2, "#126b71"), (4, "#ad6027")):
        ys = [log10_resolvent(depth, radius) for depth in depths]
        axis.plot(depths, ys, color=color, linewidth=2.4, label=rf"$|\lambda|={radius}$")
    endpoint = log10_resolvent(1024, 2)
    axis.scatter([1024], [endpoint], c="#126b71", zorder=4)
    axis.annotate(f"{endpoint:.2f}", (1024, endpoint), xytext=(-2, 10), ha="right",
                  textcoords="offset points", color="#126b71", weight="bold")
    axis.set(xlabel="Tree depth", ylabel=r"$\log_{10}$ resolvent norm", xlim=(0, 1050))
    axis.set_xticks([0, 256, 512, 768, 1024])
    axis.grid(axis="y", alpha=.22)
    axis.spines[["top", "right"]].set_visible(False)
    axis.legend(loc="upper left", frameon=False)
    with BytesIO() as image:
        fig.savefig(image, format="png", dpi=170, facecolor="white")
        write_generated_bytes(OUTPUT, image.getvalue())
    plt.close(fig)
    print(f"Depth 1024, radius 2: log10 resolvent norm = {endpoint:.12f}")


if __name__ == "__main__":
    main()
