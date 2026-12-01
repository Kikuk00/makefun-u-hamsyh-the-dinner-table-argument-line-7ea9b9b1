"""The Dinner Table Argument Line.

Writes one sharp, funny sentence stating an unpopular food opinion
to /output/entry.txt. Deterministic: the same line on every run,
standard library only, no network, no randomness.
"""

import os

LINE = (
    "Mashed potatoes are baby food for adults who never grew up, "
    "and the gravy is only there to hide the shame from the table."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
