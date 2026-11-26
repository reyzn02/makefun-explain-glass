#!/usr/bin/env python3
"""Five Seconds to Explain the Glass — entry writer.

Writes the single sentence a house cat would say in its own defence
after knocking a glass off the table to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), after validating the competition gate:
UTF-8 text, 1 to 200 characters, not only white space.
"""

import os
import sys

ENTRY = (
    "That glass was the only witness to what happened to your plant "
    "this morning, so I removed the witness \u2014 a cat protects its "
    "own, and the floor keeps no secrets."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY

    # Gate validation, mirroring the sealed scorer:
    # UTF-8 text of 1 to 200 characters, not only white space.
    if not isinstance(text, str):
        print("entry is not text", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
