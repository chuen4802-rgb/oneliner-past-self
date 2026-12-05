"""Write one line to your past self, right before that trade.

Running this program produces /output/entry.txt with a single warning: do
not buy the dip at 2 a.m. — the chart is not bottoming, you are just tired,
and the "discount" is your sleep talking.
"""

import os

LINE = (
    "Don't buy the dip at 2 a.m. — the chart isn't bottoming, you're just "
    "tired, and the \"discount\" is your sleep talking."
)


def main() -> None:
    text = LINE.strip() + "\n"
    if not 1 <= len(text.strip()) <= 280:
        raise ValueError("line must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
