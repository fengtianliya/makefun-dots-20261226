"""A thought while waiting for help with a spider."""
import os
from pathlib import Path

LINE = "The typing dots vanished. I guess the spider under my mug and I live together now."


def render(thought):
    if not 1 <= len(thought) <= 140 or not thought.isprintable() or thought.strip() != thought:
        raise ValueError("Expected one printable line of at most 140 characters")
    return thought.encode("utf-8")


def main():
    message = render(LINE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(message)


if __name__ == "__main__":
    main()
