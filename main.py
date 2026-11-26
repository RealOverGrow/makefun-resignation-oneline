#!/usr/bin/env python3
"""The funniest one-line resignation letter.

Entry: a program that writes one text to /output/entry.txt: a one-line
resignation letter.
"""
import os

JOKE = "I resign, effective immediately — my unlimited PTO request for the rest of my life has finally been approved."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    # Verify the entry was written exactly as intended.
    assert open("/output/entry.txt", encoding="utf-8").read() == JOKE + "\n"

if __name__ == "__main__":
    main()
