"""One-Liner Laughs entry: writes a single original joke to /output/entry.txt.

The joke is a fixed, hand-written one-liner (no network, no randomness),
so both grader runs produce the exact same valid entry.
"""

JOKE = "I asked my smart speaker for a joke \u2014 it read out my search history, and the whole room laughed."


def main() -> None:
    import os

    # Gate: the entry must be 1-200 characters of non-blank UTF-8 text.
    assert 1 <= len(JOKE) <= 200 and JOKE.strip(), "joke out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
