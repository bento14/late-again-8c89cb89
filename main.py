"""Late Again: The One-Line Excuse Contest — make.fun entry.

Writes one line to /output/entry.txt. Gate: 1-160 UTF-8 characters.

Why (25 candidates, sliced head-to-head — see CANDIDATES.md):
  C1 funny late excuse, sayable aloud to a boss.
  C2 fresh twist: the stock alarm excuse reframed by one word,
     "unionized".
  C3 relatable: two alarms, an ordinary morning, everyone has.
  C4 crisp/quotable: 91 chars, no padding, wall-ready.
  C5 aloud rhythm: deadpan "apparently", dash, punch clause last.
Second pass: added the "Sorry I'm late" frame and "apparently";
dash replaced a semicolon that read written, not spoken.
"""

import os

LINE = (
    "Sorry I'm late, I set two alarms and they apparently "
    "unionized — both took the morning off."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert line.strip() and "\n" not in line
    # Finisher second pass: no leading/trailing space may pad the excuse.
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
