#!/usr/bin/env python3
"""Write the oversleeping excuse to /output/entry.txt (deterministic)."""
import os

LINE = "My mattress has a loyalty program: sleep nine hours, get the tenth free. I was just redeeming points."


def main():
    text = LINE
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"line is {len(text)} chars, must be 1-120")
    if not text.strip():
        raise SystemExit("line is only whitespace")
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("written entry differs from the line")


if __name__ == "__main__":
    main()
