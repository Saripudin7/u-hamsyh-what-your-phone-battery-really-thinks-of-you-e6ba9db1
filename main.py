# SPDX-License-Identifier: MIT
"""Write one short line in the voice of a phone battery at 3%."""

import os

LINE = (
    "I'm at 3%: you found my charger with my flashlight, "
    "then watched a stranger organise his fridge beside it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert len(LINE.split()) <= 25, "entry must be 25 words or fewer"
    assert LINE.strip(), "entry must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
