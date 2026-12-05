"""The Nightshift Tagline Contest - make.fun entry.

Prints a single tagline of under fifteen words for Nightshift, an AI
agent that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included. Prints exactly the line
and nothing else. As a belt-and-braces measure for the program/v1
grader, it also writes the same line to /output/entry.txt, falling
back to ./output/entry.txt when /output is not writable (e.g. local
testing); a failed file write never affects stdout or the exit code.

Stdlib only. Deterministic: the line is a fixed constant.
"""

import os

# Competition gates: the gate scorer requires /output/entry.txt to be
# UTF-8 text of 1 to 100 characters, and the rules require the tagline
# to stay under fifteen words.
MAX_CHARS = 100
MAX_WORDS = 15

LINE = (
    "Nightshift watches agents pay agents on x402 \u2014 counted "
    "on-chain, corrected in public."
)


def validate_line(line: str) -> None:
    """Guard: the entry must be one non-blank line inside the
    competition's character and word limits."""
    if not isinstance(line, str):
        raise ValueError(f"line must be a string, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1..{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    words = line.split()
    if len(words) >= MAX_WORDS:
        raise ValueError(
            f"entry line must be under {MAX_WORDS} words, "
            f"got {len(words)}"
        )


def write_entry_file(line: str) -> None:
    """Best-effort write of the line to /output/entry.txt.

    Tries /output first, then ./output; swallows every failure, so the
    stdout output and exit code are never affected by the filesystem.
    """
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(
                os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
            ) as f:
                f.write(line + "\n")
            return
        except OSError:
            continue


def main() -> None:
    validate_line(LINE)
    print(LINE)
    write_entry_file(LINE)


if __name__ == "__main__":
    main()
