"""Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt (the competition
artifact) and prints the same line. Deterministic, no input, no network.
"""

import os

LINE = (
    "In 2030, our family group chat will have 14 members: 9 AI assistants "
    "politely declining Sunday dinner for relatives already sitting at "
    "that same table."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
