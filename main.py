"""Name the Final Boss entry: write the boss name to /output/entry.txt.

The entry must be 1-60 characters, written exactly as-is with no
trailing newline.
"""

import os

ENTRY = "Veylthar, the Hollow Sovereign"


def main() -> None:
    if not 1 <= len(ENTRY) <= 60:
        raise ValueError(
            f"entry must be 1-60 characters, got {len(ENTRY)}"
        )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the written file matches ENTRY byte-for-byte.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("entry.txt does not match ENTRY after write")


if __name__ == "__main__":
    main()
