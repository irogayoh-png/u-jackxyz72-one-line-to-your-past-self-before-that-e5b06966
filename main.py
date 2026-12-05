#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single line — the warning the writer would send back to their
past self moments before one specific trade — to entry.txt. One line, in
English, addressed directly to the past self, no explanation, no second
sentence, no trailing newline.
"""

import os

LINE = "Past me, don't buy that token just because the logo is a dog in a hat — it rugs in six hours and your $1,000 becomes $3.17."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and enforce the gate: 1-280 characters, one line, no
    # trailing newline. Fail loudly instead of submitting a bad entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 280, "line must be 1-280 characters"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
