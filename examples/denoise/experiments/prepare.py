"""Build the image pools: 13,600 COCO train2017 images and 200 COCO val2017 images, center-cropped and resized to
256x256 RGB, stored as uint8 arrays. The draw is seeded, so the pools are the same on every machine.

Usage: python prepare.py /path/to/coco/images /path/to/cache
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

S, N_TRAIN, N_TEST = 256, 13600, 200


def square(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    m = min(w, h)
    im = im.crop(((w - m) // 2, (h - m) // 2, (w - m) // 2 + m, (h - m) // 2 + m))
    return np.asarray(im.resize((S, S), Image.BICUBIC))


def build(files, out, name):
    arr = np.lib.format.open_memmap(out / f"{name}.npy", "w+", np.uint8, (len(files), S, S, 3))
    for i, f in enumerate(files):
        arr[i] = square(f)
    arr.flush()
    (out / f"{name}_files.txt").write_text("\n".join(f.name for f in files) + "\n")


def main(images, out):
    images, out = Path(images), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(2026)
    tr = sorted((images / "train2017").glob("*.jpg"))
    te = sorted((images / "val2017").glob("*.jpg"))
    tr = [tr[i] for i in rng.choice(len(tr), N_TRAIN, replace=False)]
    te = [te[i] for i in rng.choice(len(te), N_TEST, replace=False)]
    build(tr, out, "train")
    build(te, out, "test")
    print("train", len(tr), "test", len(te))


if __name__ == "__main__":
    main(*sys.argv[1:3])
