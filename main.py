#!/usr/bin/env python3
"""
Grader entrypoint for THE THURSDAY LEDGER (news-image-20261203).
Copies this repo's entry.png into $MAKEFUN_OUTPUT_DIR (fallback /output).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
