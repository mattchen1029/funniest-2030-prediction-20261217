"""The Funniest 2030 Prediction in One Line.

Writes one wholesome, believable one-liner (<=160 chars) to /output/entry.txt.
The joke is built like a tiny 2030 headline: miraculous technology everywhere,
and the human still losing an argument with the kitchen.
"""

import os

LINE = (
    "2030 headline: man loses a 20-minute argument with his smart fridge, "
    "eats the kale it ordered 'for his own good,' then thanks it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
