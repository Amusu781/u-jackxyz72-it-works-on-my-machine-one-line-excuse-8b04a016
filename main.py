#!/usr/bin/env python3
"""make.fun bounty entry: It Works on My Machine: One Line Excuse.

Writes a single one-line excuse to /output/entry.txt (or $MAKEFUN_OUT).
"""

import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    text = (
        "It works on my machine \u2014 the undocumented env var is my laptop's "
        "name, at 3 a.m. the on-call engineer watched the suite go green "
        "on the only machine that didn't matter."
    )

    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    assert text.count(".") >= 1, "entry must be a sentence"

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
