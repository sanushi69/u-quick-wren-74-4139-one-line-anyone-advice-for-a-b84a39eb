"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt — one sentence, plain words, actionable today.
"""

import os

LINE = "Call the friend who still believes in you and borrow their belief until yours grows back."


def main():
    # The gate requires 1-120 characters of non-blank UTF-8 text.
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
