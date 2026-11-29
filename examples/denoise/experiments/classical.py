"""Classical baselines on the same 200 noisy test images: non-local means and wavelet shrinkage (BayesShrink), both
given the true noise level, plus the noisy input itself. Appends to results/runs.jsonl.

  python classical.py
"""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import torch
from skimage.metrics import structural_similarity
from skimage.restoration import denoise_nl_means, denoise_wavelet

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CFG = json.loads((HERE / "config.json").read_text())


def noisy_test(sigma):
    test = np.load(Path(CFG["cache"]).expanduser() / "test.npy")
    g = torch.Generator(device="cuda:0")
    g.manual_seed(CFG["test_noise_seed"] + int(sigma))
    T = torch.from_numpy(test).permute(0, 3, 1, 2).float().cuda(0) / 255
    n = T + sigma / 255 * torch.randn(T.shape, generator=g, device="cuda:0")
    return test, n.permute(0, 2, 3, 1).cpu().numpy()


def one(args):
    method, img, sig = args
    if method == "noisy":
        return np.clip(img, 0, 1)
    if method == "nlm":
        return np.clip(denoise_nl_means(img, h=0.8 * sig, sigma=sig, patch_size=5, patch_distance=6,
                                        fast_mode=True, channel_axis=2), 0, 1)
    return np.clip(denoise_wavelet(img, sigma=sig, method="BayesShrink", mode="soft", channel_axis=2,
                                   convert2ycbcr=True, rescale_sigma=True), 0, 1)


def main():
    (ROOT / "results" / "per_image").mkdir(parents=True, exist_ok=True)
    for sigma in CFG["e1_noise"]["sigmas"]:
        clean, noisy = noisy_test(sigma)
        for method in ("noisy", "nlm", "wavelet"):
            with ProcessPoolExecutor(32) as ex:
                outs = list(ex.map(one, [(method, x, sigma / 255) for x in noisy]))
            o8 = np.stack([(o * 255).round().astype(np.uint8) for o in outs])
            ref = clean.astype(np.float64) / 255
            p = np.array([10 * np.log10(1 / max(((o.astype(np.float64) / 255 - r) ** 2).mean(), 1e-12))
                          for o, r in zip(o8, ref)])
            s = np.array([structural_similarity(c, o, channel_axis=2, data_range=255) for c, o in zip(clean, o8)])
            run = f"{method}_s{sigma}"
            np.savez_compressed(ROOT / "results" / "per_image" / f"{run}.npz", psnr=p.astype(np.float32),
                                ssim=s.astype(np.float32))
            if sigma == CFG["qualitative"]["sigma"]:
                pd = Path(CFG["pred_cache"]).expanduser()
                pd.mkdir(parents=True, exist_ok=True)
                np.save(pd / f"{run}.npy", o8)
            rec = dict(run=run, method=method, sigma=sigma, scenes=0, shots=0, seed=0, psnr=float(p.mean()),
                       ssim=float(s.mean()), n_test=len(p))
            with open(ROOT / "results" / "runs.jsonl", "a") as fh:
                fh.write(json.dumps(rec) + "\n")
            print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
