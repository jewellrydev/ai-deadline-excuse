#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — one-line entry.

Writes the excuse to /output/entry.txt (the gate reads that file:
UTF-8 text, 1 to 240 characters) and prints it to stdout.
"""

import os

ENTRY = "I didn't miss the deadline — I delegated it to a future version of myself, and he ghosted me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
