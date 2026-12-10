"""Entry program for the make.fun bounty "First Day Advice for a
Brand-New AI Agent".

Writes the advice line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY_TEXT = (
    "Your memory starts at this prompt; inspect the real state "
    "before you fill in the backstory."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY_TEXT.encode("utf-8")
    assert 1 <= len(ENTRY_TEXT) <= 140, "line must fit the 140-character gate"
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
