"""The One Percent Excuse — make.fun entry (program/v1).

Writes exactly one line — the excuse a laptop gives for dying at one
percent battery — to /output/entry.txt.

Deterministic: stdlib only, no network, no clock, no randomness, no
environment input. The same bytes on every run.
"""

import os

ENTRY = (
    "I died at 1% with 214 tabs open. I closed 213 of them myself. "
    "Tab 214 was your flight check-in. "
    "It leaves in 40 minutes, with or without you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
