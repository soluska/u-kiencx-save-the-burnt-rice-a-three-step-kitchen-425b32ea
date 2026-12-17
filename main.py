"""Write a three-step burnt-rice kitchen rescue to /output/entry.txt."""

import os

ENTRY = (
    "1. Off heat, lid on: rest 5 minutes; steam loosens the top rice "
    "and keeps smoke below. "
    "2. Spoon only the pale top layer into a warm bowl, never scraping "
    "the dark bottom. "
    "3. Cover with a damp towel 2 minutes to lift burnt smell, then "
    "fluff gently and serve."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, exactly three steps.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.count("1. ") == 1
    assert ENTRY.count("2. ") == 1
    assert ENTRY.count("3. ") == 1
    assert "4. " not in ENTRY
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
