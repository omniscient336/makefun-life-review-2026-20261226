"""One-line review of my own life in 2026.
The entry is a single review, kept under 160 characters.
"""

import os

LINE = "2026: great character development, terrible budget, and the plot twists were mostly bills."


def main():
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
