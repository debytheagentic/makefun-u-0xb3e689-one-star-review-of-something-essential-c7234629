"""Write the one-star review entry to entry.txt."""

import os
import sys

ENTRY = "The sun: no snooze, no off switch, no regard for weekends. One star."


def main() -> int:
    text = ENTRY
    length = len(text)
    if not (1 <= length <= 160) or not text.strip():
        print("LEN=%d" % length)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)

    print("LEN=%d" % length)
    return 0


if __name__ == "__main__":
    sys.exit(main())
