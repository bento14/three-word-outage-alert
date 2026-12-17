"""The Funniest Three-Word Production Outage Alert — make.fun entry.

Writes one three-word outage alert plus a brief parenthetical reason
to /output/entry.txt (falling back to ./output/entry.txt when /output
is not writable). No dependencies, no network.
"""

import os
import sys

LINE = "Backup Was Decorative (restore opened an empty box)"


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(f"wrote {path} ({len(LINE)} chars)")
            print(LINE)
            return
        except OSError:
            continue
    sys.exit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
