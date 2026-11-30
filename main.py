"""Cutest Dog Picture Showdown — entry program.

Deterministically copies the bundled dog portrait to /output/entry.png.
Stdlib only, no network, no randomness, no timestamps in the output.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "dog.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
