"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one joke (at most 140 characters) to /output/entry.txt: the last
percent of battery as a hostage negotiation that ends the only way it can.
"""

import os

ENTRY = (
    "At 1%, my phone holds my boarding pass, my Uber, and my dignity "
    "hostage, then dies mid-negotiation like it planned the whole\u2014"
)


def main() -> None:
    # The cut-off ending is the joke demonstrating itself: at 1% the phone
    # does not finish sentences, negotiations, or boarding-pass displays.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
