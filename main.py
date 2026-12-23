"""Emit the checkout-till call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "stablecoins overtook Bitcoin at checkout, 22% to 21%; "
    "AI kept the till."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Checkout overtaken, till kept.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
