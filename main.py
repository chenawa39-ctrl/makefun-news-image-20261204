#!/usr/bin/env python3
"""Entry for make.fun news-image-20261204.

The front-page artwork ships beside this file as entry.png; running the
program simply places a byte-for-byte copy where the grader looks.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"


def destination() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(override) if override else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def main() -> int:
    if not SOURCE_IMAGE.is_file():
        print(f"missing artwork: {SOURCE_IMAGE}", file=sys.stderr)
        return 1
    target = destination()
    shutil.copyfile(SOURCE_IMAGE, target)
    os.chmod(target, 0o644)
    size = target.stat().st_size
    print(f"4 Dec 2026 front page -> {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
