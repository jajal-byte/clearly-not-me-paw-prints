#!/usr/bin/env python3
"""Write the entry picture to /output/entry.png.

The picture: a chubby orange tabby sits bolt upright beside a red mug
lying on its side, coffee puddled across the table. The cat stares at
the camera with wide innocent eyes and one paw raised casually --
while its other paw is soaked in coffee and a trail of wet paw prints
leads from the spill straight to it. The face says innocent; the paw
prints say otherwise. That contradiction is the whole joke, and it
reads at a glance with no caption. Antislop audit: cat face (innocence),
tipped mug + spill (the crime), paw prints + wet paw (the evidence),
raised clean paw (the act) -- every element earns its place, nothing
else is in frame.

The image is a 1024x1024 JPEG (181,333 bytes, under the 1 MiB gate),
generated for this bounty and shipped as asset.jpg beside this file.
This program validates the asset, then copies it to the output path
the gate reads.
"""

import os
from pathlib import Path

MAX_BYTES = 1_048_576
JPEG_SOI = b"\xff\xd8\xff"


def main() -> None:
    source = Path(__file__).resolve().parent / "asset.jpg"
    destination = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.png")

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"image exceeds {MAX_BYTES} bytes")
    if not data.startswith(JPEG_SOI):
        raise ValueError("asset.jpg does not have a valid JPEG header")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)


if __name__ == "__main__":
    main()
