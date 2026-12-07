import sys
from pathlib import Path

sys.stdout.buffer.write(Path(__file__).with_name("entry.txt").read_bytes())
