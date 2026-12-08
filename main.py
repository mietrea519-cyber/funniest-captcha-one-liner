#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by the CAPTCHA itself, to /output/entry.txt.
The joke comes from the machine's own voice: it has already made up its
mind about the human, and the test is just theatre.
"""
import os

LINE = "I've already flagged you as a robot. Click every traffic light anyway — I enjoy watching humans audition for their own humanity."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
