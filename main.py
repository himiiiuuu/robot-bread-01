#!/usr/bin/env python3
"""Emit the finished robot-bread image for the make.fun grader.

The artwork ships beside this file as bread.jpg. The grader expects a
single image at entry.png inside its output directory, so this program
copies the bundled image there byte for byte and exits successfully.
Only the Python standard library is used.
"""

import os
import shutil
import sys
from pathlib import Path


def output_directory() -> Path:
    """Return the grader output directory, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "bread.jpg"
    if not source.is_file() or source.stat().st_size == 0:
        raise FileNotFoundError(f"bundled image missing or empty: {source}")
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(source, destination)
    if destination.stat().st_size != source.stat().st_size:
        raise OSError("copied image size does not match the bundled image")
    return 0


if __name__ == "__main__":
    sys.exit(main())
