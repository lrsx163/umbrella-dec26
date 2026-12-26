"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "I didn't break, I resigned: you held my bent rib together with a "
    "hair tie, pointed me into a sideways gust at the crosswalk, and "
    "still expected dry socks at your 9am meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
