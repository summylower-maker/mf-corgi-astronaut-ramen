#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity entry.

Writes one original picture of a cheerful corgi in a tiny astronaut
suit, floating by a window over Earth and eating instant ramen with
chopsticks, to /output/entry.png.

The picture lives in entry.png beside this file. Running the program
copies it, unchanged, to entry.png inside the output directory
(MAKEFUN_OUTPUT_DIR, or ./output when that is unset).
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> int:
    if not SOURCE.is_file() or SOURCE.stat().st_size == 0:
        print(f"missing corgi picture: {SOURCE}", flush=True)
        return 2
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
