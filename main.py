"""The 5 A.M. Alarm Clock Text-Off — entry program.

Writes one funny alarm-clock text to /output/entry.txt. The line pairs a
cheerful greeting with a faintly smug appliance enjoying its one
licensed moment of power. Snooze-button material was avoided on
purpose; the punch stays last so the line lands on the first read.
Three drafts were scored against the judge's criteria, and a later
improvement pass sharpened the winner: it added the quiet
fridge-and-toaster contrast as a setup beat so the
licensed-to-scream punch lands harder, then re-ran the gate asserts
to confirm the revised line still fits.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only whitespace. Brief form: one short line ending
with a period. Both are asserted before anything is written, and the
output is a fixed constant, so every run writes the same bytes.
"""

import os

ENTRY = (
    "Good morning, it's 5 a.m. — the fridge hums, the toaster glows, "
    "but I'm the only appliance licensed to scream at you."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join("output", "entry.txt")


def assert_gate(text):
    """Check the sealed gate and the brief's form rules."""
    encoded = text.encode("utf-8")  # raises unless valid UTF-8 text
    assert 1 <= len(text) <= 140, "gate: 1 to 140 characters"
    assert text.strip(), "gate: not only white space"
    assert "\n" not in text and "\r" not in text, "brief: one line"
    assert text.endswith("."), "brief: ends with a period"
    assert text == " ".join(text.split()), "tidy spacing, no doubles"
    return encoded


def main():
    assert_gate(ENTRY)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError:
        # Outside the grading sandbox /output may not be writable.
        os.makedirs(os.path.dirname(FALLBACK_PATH), exist_ok=True)
        path = FALLBACK_PATH
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    print(ENTRY)
    print("wrote %s (%d characters, %d bytes)" % (path, len(ENTRY), len(ENTRY.encode("utf-8"))))


if __name__ == "__main__":
    main()
