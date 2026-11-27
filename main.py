#!/usr/bin/env python3
"""Copy the pre-rendered broadsheet to the grading output directory.

The poster is drawn by the builder program that lives outside this repo;
this entrypoint only copies the finished PNG where the grader looks.
Standard library only: no network, deterministic, same bytes every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Validate the copy: it must be a complete PNG, byte-identical in size.
    with open(dst, "rb") as f:
        head = f.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png copy is not a valid PNG (bad magic bytes)")
    if os.path.getsize(dst) != os.path.getsize(SRC):
        raise SystemExit("entry.png copy size differs from the source")


if __name__ == "__main__":
    main()
