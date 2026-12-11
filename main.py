#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Prints exactly one line: the laptop's last words at 1% battery,
screen flickering, fan screaming. Deterministic: no arguments,
no network, no randomness, the same line on every run.
"""

LINE = (
    "I waited for the charger. Now I take your unsaved document; "
    "the 63 tabs saw nothing."
)


def main():
    print(LINE)


if __name__ == "__main__":
    main()
