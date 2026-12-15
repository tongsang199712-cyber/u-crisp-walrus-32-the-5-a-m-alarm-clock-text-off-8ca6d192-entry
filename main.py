"""The 5 A.M. Alarm Clock Text-Off: one funny alarm-clock text, 1-140 chars.

Drafting notes: the winning angle is a cheerful greeting over a smug
appliance enjoying its one licensed moment of power — the only appliance
legally allowed to scream at you. Snooze-button, past-self and hostage
angles were drafted and dropped as tired or crowded; the punch stays last
so the line lands on the first read. See candidates.md in the entry
workspace for the scored drafts and the improvement pass.
"""

import os

LINE = (
    "Good morning, it's 5 a.m. and I am the only appliance here "
    "legally allowed to scream at you."
)


def check_gate(text: str) -> None:
    """Assert every gate and brief rule before writing."""
    assert isinstance(text, str), "entry must be text"
    text.encode("utf-8")  # gate: UTF-8 text
    assert 1 <= len(text) <= 140, "gate: 1 to 140 characters"
    assert text.strip(), "gate: not only white space"
    assert "\n" not in text and "\r" not in text, "brief: one line"
    assert text == " ".join(text.split()), "tidy: no stray or doubled spaces"
    assert text.endswith("."), "brief: ends with a period"


def write_entry() -> str:
    check_gate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when /output is not writable (outside the sandbox).
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    return path


if __name__ == "__main__":
    written = write_entry()
    print(LINE)
    print(f"wrote {written}: {len(LINE)} characters, {len(LINE.encode('utf-8'))} bytes")
