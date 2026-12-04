"""Entry point for the news-image-20261203 submission.

The front page itself is rendered ahead of time by build_page.py and
committed to this repository as entry.png. At judging time this script
only has to place that image where the harness expects it: the folder
named by the MAKEFUN_OUTPUT_DIR environment variable, falling back to
/output when the variable is not set.
"""

import os
import shutil
import sys
from pathlib import Path


def destination_dir() -> Path:
    """Return the folder the harness reads the finished image from."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"entry image missing next to main.py: {source}", file=sys.stderr)
        return 1

    target_dir = destination_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)

    size = target.stat().st_size
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
