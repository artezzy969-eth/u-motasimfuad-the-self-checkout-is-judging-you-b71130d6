"""The Self-Checkout Is Judging You -- make.fun entry.

Writes one funny remark in the voice of a judgmental self-checkout
machine to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic: the same single line on every run. Python 3.13,
standard library only, no network, no randomness.

The line: the till itemises a basket of four energy drinks and one
banana, then promotes the banana -- the lone "responsible" item --
to the only adult in the transaction. The shopper, by elimination,
is the child. Short, petty, and a fresh basket instead of the
twelve-yoghurt pile half the field is scanning.
"""

import os

LINE = "Four energy drinks and a single banana. The banana is the only adult here."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
