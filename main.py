"""Drain-Pump Rent: one line, in the washing machine's own voice."""

import os

LINE = (
    "I put that sock in my drain pump as rent for three years of receipts, "
    "hair ties, and midnight loads you abandoned until they smelled like soup."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
