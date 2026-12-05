"""Entry for make.fun's Wallet Horoscopes for Next Week bounty.

Writes a single line, at most 20 words, forecasting the week ahead for a
crypto wallet in horoscope form, to /output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_entry() -> str:
    """Return the horoscope: one line, funny and painfully true."""
    return (
        "Mercury enters your wallet: a surprise airdrop, three gas fees, "
        "and the joke token you forgot quietly doubling without you."
    )


def main() -> None:
    entry = build_entry().strip()
    # The gate caps the line at 20 words, single line.
    words = entry.split()
    assert "\n" not in entry, "entry must be a single line"
    assert 0 < len(words) <= 20, f"entry is {len(words)} words"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
