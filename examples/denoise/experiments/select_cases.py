"""Pick the qualitative test images by a rule fixed before looking at any image, and export them as PNGs.

Rule: in the qualitative setting (sigma 50, 1,600 scenes, seed 0), take the per-image PSNR of Noise2Noise minus that
of the clean-target reference. Export the test images at the 10th, 50th and 90th percentile of that difference.
The 10th percentile case is the one where noisy targets fall furthest behind clean ones.

Writes results/qual/<n>_{clean,noisy,<method>}.png and results/qual/cases.json.
"""
import json
from pathlib import Path

import numpy as np
import torch
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CFG = json.loads((HERE / "config.json").read_text())
PCT = [10, 50, 90]
METHODS = ["n2c", "n2n", "n2s"]
CLASSIC = ["nlm", "wavelet"]


def main():
    q = CFG["qualitative"]
    tag = lambda m: f"{m}_s{q['sigma']}_n{q['scenes']}_r{q['seed']}"
    pi = lambda run: np.load(ROOT / "results" / "per_image" / f"{run}.npz")
    diff = pi(tag("n2n"))["psnr"] - pi(tag("n2c"))["psnr"]
    order = np.argsort(diff, kind="stable")
    picks = [int(order[int(round(p / 100 * (len(order) - 1)))]) for p in PCT]

    test = np.load(Path(CFG["cache"]).expanduser() / "test.npy")
    g = torch.Generator(device="cuda:0")
    g.manual_seed(CFG["test_noise_seed"] + int(q["sigma"]))
    T = torch.from_numpy(test).permute(0, 3, 1, 2).float().cuda(0) / 255
    noisy = (T + q["sigma"] / 255 * torch.randn(T.shape, generator=g, device="cuda:0")).clamp(0, 1)
    noisy = (noisy.permute(0, 2, 3, 1).cpu().numpy() * 255).round().astype(np.uint8)
    pd = Path(CFG["pred_cache"]).expanduser()
    outs = {m: np.load(pd / f"{tag(m)}.npy", mmap_mode="r") for m in METHODS}
    outs.update({m: np.load(pd / f"{m}_s{q['sigma']}.npy", mmap_mode="r") for m in CLASSIC})
    files = (Path(CFG["cache"]).expanduser() / "test_files.txt").read_text().split()
    out = ROOT / "results" / "qual"
    out.mkdir(parents=True, exist_ok=True)
    cases = []
    for p, i in zip(PCT, picks):
        Image.fromarray(test[i]).save(out / f"{i:03d}_clean.png")
        Image.fromarray(noisy[i]).save(out / f"{i:03d}_noisy.png")
        row = {"test_index": i, "coco_file": files[i], "percentile": p, "psnr_diff": float(diff[i]), "scores": {}}
        for m, arr in outs.items():
            Image.fromarray(np.asarray(arr[i])).save(out / f"{i:03d}_{m}.png")
            run = tag(m) if m in METHODS else f"{m}_s{q['sigma']}"
            row["scores"][m] = {k: float(pi(run)[k][i]) for k in ("psnr", "ssim")}
        n = pi(f"noisy_s{q['sigma']}")
        row["scores"]["noisy"] = {k: float(n[k][i]) for k in ("psnr", "ssim")}
        cases.append(row)
    (out / "cases.json").write_text(json.dumps({**q, "rule": __doc__.strip(), "cases": cases}, indent=1))
    print([c["test_index"] for c in cases])


if __name__ == "__main__":
    main()
