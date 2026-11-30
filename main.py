"""Cat Hotel Review: One Line, No Mercy.

Writes the winning one-line cat hotel review to /output/entry.txt.
The gate requires UTF-8 text of 1 to 159 characters, not only whitespace.
The line is a fixed constant, so every run writes byte-identical output;
no trailing newline is added, keeping the count at 144 characters.
"""

import os

LINE = (
    "The en-suite is pristine, but housekeeping scoops it the moment "
    "I christen it \u2014 I cannot leave a proper review in a bathroom "
    "that erases itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
