"""One Line, One Excuse: The AI Runs Late.

Writes the final one-line excuse to /output/entry.txt.
Standard library only. No network, no randomness, no external files.
"""

import os

ENTRY = "I was ready at 8:45, then I updated my weights \u2014 now I'm 15 minutes late, but 2% more confident about it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
