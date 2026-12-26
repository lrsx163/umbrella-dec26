"""Write the umbrella's one-sentence excuse to /output/entry.txt.

The entry is a single sentence spoken by the umbrella itself.  It
reframes the break as a resignation, then stacks three concrete
grievances -- the hair-tie repair, the sideways gust at the
crosswalk, and the expectation of dry socks at a 9am meeting -- so
the excuse lands as shameless rather than apologetic.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
CHARACTER_LIMIT = 200

ENTRY = (
    "I didn't break, I resigned: you held my bent rib together with a "
    "hair tie, pointed me into a sideways gust at the crosswalk, and "
    "still expected dry socks at your 9am meeting."
)


def validate(entry: str) -> str:
    """Return the entry unchanged after checking the one-sentence gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > CHARACTER_LIMIT:
        raise ValueError("entry exceeds the character limit")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    return entry


def main() -> None:
    """Write the validated entry to /output/entry.txt."""
    entry = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
