"""The 5 A.M. Alarm Clock Text-Off — make.fun entry (v2 upgrade).

Writes one line, the text an alarm clock sends its owner at 5 A.M.,
to /output/entry.txt. Gate: UTF-8 text of 1 to 140 characters,
not only whitespace; the line ends with a period.

Why this line (25 candidates, sliced gate per judge criterion —
see CANDIDATES.md for the field, revisions, and the v2-vs-v1
head-to-head):
  C1 alarm-clock text at 5 A.M.: names 5 A.M. in the first beat.
  C2 fresh surprise: the clock has pre-won the argument the owner
     is about to start — no snooze-button or plain-tired material.
  C3 one text: a single short line ending in a period.
  C4 cheerful smug appliance: "Good morning" supplies the cheer
     and "already won" the smugness — the negotiation is declared
     over before the owner has said a word.
  C5 lands first read: one idea, punch phrase "about to have"
     last, nothing to unpack for a half-asleep reader.
v1 ("told the sun you're a morning person... liar") needed two
inference steps, ran three clauses, and had smugness without
cheer; the second editing pass fixed all three slices. A variant
that explained the joke ("you just haven't had it yet") and a
"Wake up" opener were both cut in that pass — see CANDIDATES.md.
"""

import os

LINE = (
    "Good morning, it's 5 A.M. and I've already won "
    "the argument we're about to have."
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
