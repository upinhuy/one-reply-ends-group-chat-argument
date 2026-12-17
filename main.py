"""The One Reply That Ends Any Group-Chat Argument.

Writes a single deadpan referee's ruling to /output/entry.txt.
The line is fixed and deterministic: no input, no network, no randomness.
"""

import os

ENTRY = (
    "Read all 47 messages twice. Nobody's winning, nobody's wrong, "
    "and the next reply buys pizza for everyone. Done."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be blank"
    assert len(words) <= 25, "entry must be 25 words or fewer"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
