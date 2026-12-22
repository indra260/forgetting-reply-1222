"""Funniest One-Line Excuse for Forgetting to Reply entry.

Writes exactly one sentence to /output/entry.txt. The excuse starts as
the most ordinary failure in texting -- answering somebody entirely in
your head -- and then lets that private answer curdle into grievance.
"""

import os

# Revision after the internal duel: "so convincingly" and "offended"
# explained the joke before it landed, so both went. What remains is the
# precise time, one lunch of misplaced annoyance, and the reveal that
# the answer being waited on was imaginary all along -- the forgetter
# ends the line as the person left waiting, and nothing follows that.
LINE = (
    "I replied in my head at 11:47, then spent lunch annoyed that your "
    "imaginary answer was taking so long."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
