"""Gravity Did It

Drafts considered included a forensic trail of pawprints and a tail in
the puddle. The dripping smoking paw won. One drop gives the game away.

Revision note — The spotless paw stays in frame so the cat can offer
it as evidence for the defense.
"""

import os
from pathlib import Path
from shutil import copyfile


def main():
    source = Path(__file__).resolve().with_name("cat.jpg")
    assert source.is_file(), f"Missing picture at {source}"
    size = source.stat().st_size
    assert size <= 1024**2, f"Picture exceeds 1 MiB at {size} bytes"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.jpg"
    copyfile(source, entry)
    if entry.stat().st_size != size:
        raise OSError(f"Copy size mismatch for {entry}, expected {size} bytes")
    print(f'entry.jpg ({size} bytes) — "I never touched that mug. Gravity did it."')


if __name__ == "__main__":
    main()
