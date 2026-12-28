"""The song that will not leave the headphones.

Two hundred plays in, the whisper at the desk is still
quieter than the resignation it keeps rehearsing.
"""

import os

LINE = (
    'Mr. Brightside — 214 plays since March, and I still whisper '
    '"coming out of my cage" at my desk like it\'s a resignation '
    "letter I keep not sending."
)

LIMIT = 200


def validate(candidate):
    """Song title plus the detail, one line, nothing extra."""
    if candidate.strip() != candidate or "\n" in candidate:
        raise ValueError("line must be single and unpadded")
    if not candidate or len(candidate) > LIMIT:
        raise ValueError("line outside the allowed length")
    return candidate


def main():
    sentence = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print("song repeat:", len(sentence), "characters written")


if __name__ == "__main__":
    main()
