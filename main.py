"""Deliver the finished illustration to the make.fun image gate.

The artwork ships beside this file as entry.png (1024x1024, drawn by
draw.py with Pillow); this entrypoint only copies it into place so the
gate never depends on Pillow being installed in the grading image.
"""

from pathlib import Path
from shutil import copyfile


def main() -> None:
    # The grader can start in a directory other than /bot.
    artwork = Path(__file__).resolve().with_name("entry.png")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    copyfile(artwork, destination)


if __name__ == "__main__":
    main()
