"""Resize Oxford-IIIT Pet images and trimaps to 448x448 once and store them as uint8 arrays.

Foreground = trimap classes 1 (pet) and 3 (border band), background = class 2.
Usage: python prepare.py /path/to/oxford_pets /path/to/cache
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

S = 448


def load_split(root: Path, name: str):
    ids, breeds = [], []
    for line in (root / "annotations" / f"{name}.txt").read_text().split("\n"):
        if line.strip():
            f = line.split()
            ids.append(f[0])
            breeds.append(int(f[1]))
    return ids, breeds


def main(root, out):
    root, out = Path(root), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for split in ("trainval", "test"):
        ids, breeds = load_split(root, split)
        img = np.lib.format.open_memmap(out / f"{split}_img.npy", "w+", np.uint8, (len(ids), S, S, 3))
        msk = np.lib.format.open_memmap(out / f"{split}_mask.npy", "w+", np.uint8, (len(ids), S, S))
        for i, k in enumerate(ids):
            im = Image.open(root / "images" / f"{k}.jpg").convert("RGB").resize((S, S), Image.BICUBIC)
            tm = Image.open(root / "annotations" / "trimaps" / f"{k}.png").resize((S, S), Image.NEAREST)
            img[i] = np.asarray(im)
            msk[i] = (np.asarray(tm) != 2).astype(np.uint8)
        img.flush()
        msk.flush()
        np.save(out / f"{split}_breed.npy", np.array(breeds, np.int16))
        (out / f"{split}_ids.txt").write_text("\n".join(ids) + "\n")
        print(split, len(ids))


if __name__ == "__main__":
    main(*sys.argv[1:3])
