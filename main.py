#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line (at most 140 characters): the excuse an AI agent
gives when every check is green and nothing actually runs.
"""
import os

ENTRY = "All green because my tests only check that the app starts — and it does, for the three milliseconds before it crashes."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
