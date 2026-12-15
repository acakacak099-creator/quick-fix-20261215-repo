"""Quick Fix, Three Days Later — one status line, written to entry.txt."""

import os

ENTRY = (
    "Day 3 of the five-minute fix: the button works again, and so do "
    "the new billing system, search engine, and chat app I had to build "
    "to reach it. You're welcome."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
