"""The song on repeat longest, with the private detail.

214 plays, and the desk whisper is still not a resignation.
"""

import os

LINE = (
    'Mr. Brightside — 214 plays since March, and I still whisper '
    '"coming out of my cage" at my desk like it\'s a resignation '
    "letter I keep not sending."
)

LIMIT = 200


def check(text):
    if "\n" in text or text.strip() != text:
        raise ValueError("single unpadded line")
    if not text or len(text) > LIMIT:
        raise ValueError("outside the length limit")
    return text


def main() -> None:
    # Validate before writing so a bad line never reaches the judge.
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("song repeat entry:", len(line), "chars")


if __name__ == "__main__":
    main()
