#!/usr/bin/env python3
"""The Monday Excuse Line — writes one funny one-line Monday excuse to /output/entry.txt."""
import os

LINE = "Sorry, I can't work Mondays \u2014 my context window expired on Friday, and the weekend refused to renew my subscription to weekdays."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
