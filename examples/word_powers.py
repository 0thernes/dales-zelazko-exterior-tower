"""Run python -B examples/word_powers.py to compare exact word indices in the minimal tower."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from word_index import word_index


def main():
    print("word   last nonzero power   first zero power")
    for word in ("0", "01", "001"):
        index = word_index(word, 128)["nilpotence_index"]
        print(f"{word:<6} {index - 1:18} {index:18}")
        # Squaring an element halves its index, rounded upward. Compare this
        # identity with a new evaluation of the doubled word via its period.
        doubled = word_index(word * 2, 128)["nilpotence_index"]
        if doubled != (index + 1) // 2:
            raise ArithmeticError(f"word-power identity failed for {word}")


if __name__ == "__main__":
    main()
