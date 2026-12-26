import os
import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
HOLES = [("sum", 203), ("fizz", 247), ("letters", 206),
         ("say", 234), ("roman", 417), ("spiral", 398)]


def validate(data):
    assert 0 < len(data) <= MAX_BYTES
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", data[16:24])
    assert 0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE
    assert sum(b for _, b in HOLES) == 1705


def main():
    validate(SOURCE.read_bytes())
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
