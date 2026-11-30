"""Funniest Robot Vacuum Dating Bio — make.fun one-line entry.

The line is a dating-app bio in the voice of a robot vacuum. The joke
is built on the vacuum's own habits turned into dating confessions:
it has eaten one sock but zero hearts, it maps your whole place on
the first date and still gets stuck under the couch, and the turn at
the end — "Low maintenance, high suction" — lands as the punchline,
a dating-profile cliché rewritten as a vacuum spec. First-person
vacuum voice throughout, no explanation of the joke. The line is
142 characters, plain ASCII, so it survives any encoding unchanged.

The output is fully deterministic: the text is a single fixed string
constant, with no randomness, no clock, no network, and no input of
any kind, so every run writes byte-identical output.
"""

import os

LINE = "I've eaten one sock, zero hearts. I map your whole place on the first date and still get stuck under the couch. Low maintenance, high suction."

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Guard the competition rules: 1-160 chars, not only whitespace,
    and a single line (no newline or carriage return).

    Raises ValueError on any violation so a bad line can never be
    written out silently; the entry is rejected instead.
    """
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline or carriage return)")


def main() -> None:
    validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
