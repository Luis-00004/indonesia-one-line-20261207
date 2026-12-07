import sys
from pathlib import Path


def main() -> None:
    entry = Path(__file__).resolve().parent / "entry.txt"
    sys.stdout.buffer.write(entry.read_bytes())


if __name__ == "__main__":
    main()
