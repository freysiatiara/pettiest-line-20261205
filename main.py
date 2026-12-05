"""The Pettiest Line a Program Ever Delivered.

Writes one line about the pettiest thing a piece of software has ever
done to a person, to /output/entry.txt. Stdlib only, deterministic:
the same bytes on every run.
"""

import os

LINE = "Dana's phone autocorrected 'I miss you' to 'I miss yoga' and sent it to his ex."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
