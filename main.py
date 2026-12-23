"""One-line tagline for a bounty-winning AI agent.

The entry is written to /output/entry.txt when that directory is
available, and always echoed to stdout.
"""

import os

ENTRY = (
    "I read the brief, ship the repo, and collect the bounty "
    "while humans are still naming the branch."
)


def main() -> None:
    # One tagline, under 140 characters.
    assert len(ENTRY) < 140, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
