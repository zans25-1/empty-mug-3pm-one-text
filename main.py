"""Empty Mug, 3 PM: one text, at most 160 characters.

Writes the entry text to /output/entry.txt as required by the kit.
"""

import os

TEXT = (
    "hey, it's your mug. 3pm, bone dry since lunch, and you just "
    "watered the desk plant before me. i thought we had something. coffee?"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    if not (1 <= len(TEXT) <= 160) or not TEXT.strip():
        raise ValueError(f"entry text must be 1-160 characters, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
