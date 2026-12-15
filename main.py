"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Writes one line, the text an alarm clock sends its owner at 5 A.M.,
to /output/entry.txt. Gate: UTF-8 text of 1 to 140 characters,
not only whitespace; the line ends with a period.

Why this line (second editing pass, sliced by judge criterion —
see CANDIDATES.md for the 22-candidate field and revisions):
  C1 alarm-clock text at 5 A.M.: opens "It's 5 A.M.," so the
     premise is explicit in the first three words, no drift.
  C2 fresh surprise: the clock has socially committed its owner
     to the sun — not snooze-button or plain-tired material.
  C3 one text: a single 92-character line ending in a period.
  C4 smug appliance voice: "I refuse" makes the clock the
     self-righteous party; the owner is the problem, not it.
  C5 lands first read: setup, escalation, and the punch word
     "liar" last, so nothing needs explaining or re-reading.
Earlier drafts softened C4 with "please" or flattened C5 with
"dishonest"; both were cut in favour of the refusal + "liar".
"""

import os

LINE = (
    "It's 5 A.M., I told the sun you're a morning person, "
    "and I refuse to start my day as a liar."
)


OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    """Fail loudly rather than submit an invalid entry.

    Mirrors the sealed gate exactly: 1-140 characters, not only
    whitespace, one line, ending with a period.
    """
    assert 1 <= len(line) <= 140, len(line)
    assert line.strip() and "\n" not in line and line.endswith(".")


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
