#!/usr/bin/env python3
"""Entry for u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.

Writes one honest line from the wallet to /output/entry.txt.
"""
import os

ENTRY = "He said one small treat. Then the £38 ramen set arrived at 1am, and the only thing left in me is the delivery receipt and a soy sauce stain."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
