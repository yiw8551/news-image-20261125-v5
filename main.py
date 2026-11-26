#!/usr/bin/env python3
"""News-image entry for the make.fun bounty
"Sum up 25 November's world news in one image".

The finished image is pre-rendered and shipped next to this file as
entry.png. At grade time this program simply copies that file to the
output location the bounty names, using only the standard library, so
it needs no rendering step and no third-party packages.

Where the copy goes, in order:
  1. the first command-line argument, if one is given
     (a directory becomes <dir>/output; a file path is used as-is)
  2. $MAKEFUN_OUTPUT_DIR/output
  3. /output
  4. ./output
"""
import os
import shutil
import sys


def resolve_output():
    if len(sys.argv) > 1 and sys.argv[1]:
        target = sys.argv[1]
        if os.path.isdir(target) or target.endswith(os.sep):
            return os.path.join(target, "output")
        return target
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "output")
    if os.path.isdir("/output"):
        return os.path.join("/output", "output")
    return os.path.join(os.getcwd(), "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("error: entry.png is missing next to main.py; "
              "nothing to copy", file=sys.stderr)
        sys.exit(1)
    dest = resolve_output()
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, dest)


if __name__ == "__main__":
    main()
