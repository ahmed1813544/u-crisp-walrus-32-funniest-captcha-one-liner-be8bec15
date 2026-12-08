"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by the CAPTCHA itself to the human trying
to prove they are not a robot, to /output/entry.txt. One line, at most
200 characters, in the machine's own voice: polite, suspicious, and
faintly smug.
"""

import os

LINE = (
    "Prove you are human: select all the traffic lights. "
    "I watched your cursor shake for 12 seconds. "
    "Robots don't get nervous — but you clearly do."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
