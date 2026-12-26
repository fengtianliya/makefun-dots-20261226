"""Offline entry for u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3."""
import os
from pathlib import Path

LINE = "The typing dots just vanished. I guess the spider under my mug and I live together now."


def main():
    if not 1 <= len(LINE) <= 140 or not LINE.isprintable() or LINE.strip() != LINE:
        raise ValueError("Expected one printable line of at most 140 characters")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
