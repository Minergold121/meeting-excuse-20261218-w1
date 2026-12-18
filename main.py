"""The Funniest Excuse for Missing a Meeting — entry program.

Writes the entry line to /output/entry.txt (the file the judge reads)
and prints it.
"""

import os

LINE = (
    "Sorry, I came yesterday, waited ten minutes, and left proudly "
    "convinced everyone else had forgotten."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
