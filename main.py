"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Writes one line, the text an alarm clock sends its owner at 5 A.M.,
to /output/entry.txt. Gate: UTF-8 text of 1 to 140 characters,
not only whitespace; the line ends with a period.
"""

import os

LINE = (
    "It's 5 A.M., I told the sun you're a morning person, "
    "and I refuse to start my day as a liar."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() and "\n" not in LINE and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
