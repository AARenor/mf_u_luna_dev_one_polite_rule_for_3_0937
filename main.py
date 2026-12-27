import os
import sys
from pathlib import Path

TEXT = "At 2 p.m., the fish is still introducing itself to the next meeting. A covered bowl keeps the minutes focused on the agenda."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
