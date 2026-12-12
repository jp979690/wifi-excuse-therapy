"""Write the Wi-Fi router's one-line excuse for dropping the connection.

The entry is a single funny line, at most 200 characters, in the
router's own voice: too many devices, a neighbour's microwave, and a
blinking light that has seen enough.
"""

import os

EXCUSE = (
    "Sorry, between 47 devices, your neighbour's microwave, and one "
    "4K stream called 'final_final', my blinking light filed for "
    "early retirement."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # Local runs without a writable /output still show the excuse.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
