"""World's Worst Alarm Clock: Wake the Cat.

Writes the entry picture to /output/entry.png. The artwork ships in this
repository as image.jpg (1024x1024 JPEG); this program copies those exact
bytes to the output path, so every run is byte-for-byte identical and no
network access is needed.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "image.jpg"
    if not source.is_file():
        raise FileNotFoundError(f"missing artwork: {source}")

    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Copy verbatim: identical bytes on every run (deterministic gate).
    shutil.copyfile(source, output)
    if output.stat().st_size != source.stat().st_size:
        raise IOError("output size does not match source artwork")


if __name__ == "__main__":
    main()
