#!/usr/bin/env python3
"""Entry for make.fun bounty
"One Instant Noodle Pack, One Genius Upgrade"
(u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

Writes a single plain-text sentence describing the single best
real-world upgrade for a packet of instant noodles to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic: identical output on every run.
"""

import os
import stat

LINE = (
    "Drop a soft-boiled egg marinated overnight in soy sauce and mirin "
    "into the bowl, its jammy golden yolk spilling into the broth and "
    "turning a 50-cent packet into a ramen-shop bowl."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
