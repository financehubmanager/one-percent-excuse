"""The One Percent Excuse — make.fun entry (program/v1).

Writes exactly one line — the excuse a laptop gives for dying at one
percent battery — to /output/entry.txt.

Deterministic: stdlib only, no network, no clock, no randomness, no
environment input. The same bytes on every run.
"""

import os

# The entry is built from three named beats so each part of the joke is
# visible and editable on its own; joining them yields exactly one line.
BEAT_DEATH = "I died at 1% with 214 tabs open. "
BEAT_TRIAGE = "I closed 213 of them myself. Tab 214 was your flight check-in. "
BEAT_FLIGHT = "It leaves in 40 minutes, with or without you."

ENTRY = BEAT_DEATH + BEAT_TRIAGE + BEAT_FLIGHT

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write ENTRY verbatim to OUTPUT_PATH (UTF-8, no trailing newline)."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back guard: the bytes on disk must be exactly ENTRY. If the
    # filesystem or a later edit ever truncates or re-encodes the file,
    # fail loudly instead of shipping a silently altered entry.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != ENTRY.encode("utf-8"):
            raise RuntimeError("entry.txt on disk does not match ENTRY")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
