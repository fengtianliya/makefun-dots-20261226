"""A curbside thought in the gap where a reply should be."""
import os
from pathlib import Path

LINE = "The typing dots just vanished. How long do I keep waving at what might not be your car?"


def render(thought):
    if not 1 <= len(thought) <= 140:
        raise ValueError("Thought must be 1 to 140 characters long")
    if not thought.isprintable() or thought.strip() != thought:
        raise ValueError("Use one printable line without padding")
    return thought.encode("utf-8")


def main():
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(render(LINE))


if __name__ == "__main__":
    main()
