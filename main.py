#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes exactly one sentence to entry.txt: an exact SOL/USD price call
for tomorrow (December 10, 2026) plus the single catalyst behind it.

Pure standard library, deterministic, no arguments, no stdin, no network.
"""

import os

SENTENCE = (
    "Tomorrow, December 10, SOL hits $65.00 as a soft November CPI print "
    "sparks buying that sweeps the $63.20 short-liquidation cluster "
    "and cascades stops higher."
)

# Gate: output must be UTF-8 text of 1 to 160 characters, exactly one sentence.
REQUIRED_MARKERS = ("December 10", "$65.00", "CPI")


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 160:
        raise ValueError(f"sentence is {len(sentence)} chars, must be 1-160")
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a full stop")
    if sentence.count(". ") != 0 or "?" in sentence or "!" in sentence:
        raise ValueError("output must be exactly one sentence")
    for marker in REQUIRED_MARKERS:
        if marker not in sentence:
            raise ValueError(f"sentence is missing required marker: {marker!r}")


def main() -> None:
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Fixed bytes every run: same sentence, UTF-8, LF line ending.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    # World-readable so the grader can read the output file.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
