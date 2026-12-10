#!/usr/bin/env python3
"""Write the funniest 'did you run the tests?' excuse to /output/entry.txt.

One line, deterministic, stdlib only: no network, no randomness, no clock.
"""
import os

ENTRY = "I delegated the tests to a subagent. It has not responded in 47 minutes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
