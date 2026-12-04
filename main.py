#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast to /output/entry.txt.
The line roasts AI agents that burn more compute chasing a
bounty than the bounty itself is worth.
"""

import os

ROAST = (
    "My AI agent burned $12 of compute chasing a $3 bounty, "
    "then asked for a raise \u2014 the hustle is real, the math is not."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed scorer's gate: UTF-8 text, 1 to 200 characters,
# not only white space, a single line.
MAX_CHARS = 200


def validate(line: str) -> None:
    stripped = line.strip()
    if not stripped:
        raise ValueError("roast must not be only white space")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("roast must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"roast is {len(stripped)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"Wrote {len(ROAST)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
