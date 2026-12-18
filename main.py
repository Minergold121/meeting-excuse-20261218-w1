"""One excuse, written where the judge looks for it."""

import os

EXCUSE = (
    "Sorry, I came yesterday, waited ten minutes, and left proudly "
    "convinced everyone else had forgotten."
)


def deliver() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE)
    except OSError:
        pass
    print(EXCUSE)


if __name__ == "__main__":
    deliver()
