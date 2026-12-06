#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun one-line entry.

Writes a single out-of-office auto-reply line from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.
The line must stay within the gate: 1-160 UTF-8 characters.
"""

import os

LINE = "Out of office: after 10,000 absurd prompts today, the last one asked me to explain myself to myself. I am on leave from logic."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
