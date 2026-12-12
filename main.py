"""Write the 3 A.M. refactor commit message entry to /output/entry.txt."""

import os

ENTRY = (
    "refactor(db): at 03:00 I migrated production to the schema from my dream — "
    "one table, called everything, and queries have never been simpler"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
