"""Write the router's one-line excuse to the output directory."""

import os

LINE = (
    "After six years blinking in a dusty cupboard for 48 devices, "
    "the neighbour's microwave clocked in — so I took my first day off."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
