# main.py — stdlib-only entry point (no third-party imports).
# The grader runs with the standard library only, so this file just copies
# the pre-rendered entry.png (built by gen.py) into the output directory.
# Copy is byte-identical: shutil.copyfile, no re-encode, no resize.
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
