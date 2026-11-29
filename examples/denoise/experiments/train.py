"""Train one denoiser and score it on the 200 test images.

  python train.py --method n2n --sigma 25 --scenes 1600 --seed 0 --gpu 0

Methods (all use the same U-Net, L2 loss, same schedule; they differ only in the training target):
  n2c       noisy shot -> the true clean image (an upper reference; no camera gives this)
  n2c_avgK  noisy shot -> the mean of K further shots of the same scene (how a "clean" target is captured)
  n2n       noisy shot -> a second, independent noisy shot of the same scene (Noise2Noise)
  n2s       one noisy shot, blind-spot masking: masked pixels predicted from their neighbors (Noise2Void-style)

Every scene has fixed shots: shot j of scene i always carries the same noise, so a method sees exactly the captures
its shot budget pays for. Appends to results/runs.jsonl, writes per-image scores to results/per_image/<run>.npz.
"""
import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CFG = json.loads((HERE / "config.json").read_text())


def block(cin, cout):
    return nn.Sequential(nn.Conv2d(cin, cout, 3, 1, 1), nn.LeakyReLU(0.1, inplace=True),
                         nn.Conv2d(cout, cout, 3, 1, 1), nn.LeakyReLU(0.1, inplace=True))


class UNet(nn.Module):
    def __init__(self, w=32):
        super().__init__()
        c = [w, 2 * w, 4 * w, 8 * w]
        self.e0, self.e1, self.e2, self.e3 = block(3, c[0]), block(c[0], c[1]), block(c[1], c[2]), block(c[2], c[3])
        self.u2, self.u1, self.u0 = block(c[3] + c[2], c[2]), block(c[2] + c[1], c[1]), block(c[1] + c[0], c[0])
        self.out = nn.Conv2d(c[0], 3, 1)

    def forward(self, x):
        e0 = self.e0(x)
        e1 = self.e1(F.max_pool2d(e0, 2))
        e2 = self.e2(F.max_pool2d(e1, 2))
        e3 = self.e3(F.max_pool2d(e2, 2))
        up = lambda a, b: torch.cat([F.interpolate(a, size=b.shape[-2:], mode="nearest"), b], 1)
        d = self.u2(up(e3, e2))
        d = self.u1(up(d, e1))
        d = self.u0(up(d, e0))
        return x + self.out(d)


def shot(scene_ids, j, seed, shape, dev):
    """The fixed noise of shot j for each scene (unit variance)."""
    out = torch.empty((len(scene_ids),) + shape, device=dev)
    g = torch.Generator(device=dev)
    for b, i in enumerate(scene_ids):
        g.manual_seed(int(seed) * 10_000_000 + int(i) * 64 + j)
        out[b] = torch.randn(shape, generator=g, device=dev)
    return out


def blind_spot(x, frac, gen):
    """Replace a random fraction of pixels with a random neighbor in a 5x5 window; return the input and the mask."""
    b, c, h, w = x.shape
    m = (torch.rand(b, 1, h, w, device=x.device, generator=gen) < frac).float()
    dy = torch.randint(-2, 3, (b, 1, h, w), device=x.device, generator=gen)
    dx = torch.randint(-2, 3, (b, 1, h, w), device=x.device, generator=gen)
    same = (dy == 0) & (dx == 0)
    dx = torch.where(same, torch.ones_like(dx), dx)
    yy = torch.arange(h, device=x.device).view(1, 1, h, 1)
    xx = torch.arange(w, device=x.device).view(1, 1, 1, w)
    sy = (yy + dy).clamp(0, h - 1)
    sx = (xx + dx).clamp(0, w - 1)
    flat = (sy * w + sx).expand(b, c, h, w).reshape(b, c, -1)
    nb = torch.gather(x.reshape(b, c, -1), 2, flat).view(b, c, h, w)
    return x * (1 - m) + nb * m, m


def psnr(a, b):
    mse = ((a - b) ** 2).mean((1, 2, 3)).clamp(min=1e-12)
    return 10 * torch.log10(1 / mse)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True)
    ap.add_argument("--sigma", type=float, required=True)
    ap.add_argument("--scenes", type=int, required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--gpu", type=int, default=0)
    ap.add_argument("--iters", type=int, default=CFG["iters"])
    ap.add_argument("--save-pred", action="store_true")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    try:
        import setproctitle
        setproctitle.setproctitle(f"SCR_denoise_{a.method}_{int(a.sigma)}_{a.scenes}_{a.seed}")
    except ImportError:
        pass
    from skimage.metrics import structural_similarity

    torch.manual_seed(a.seed)
    dev = torch.device(f"cuda:{a.gpu}")
    cache = Path(CFG["cache"]).expanduser()
    pool = np.load(cache / "train.npy", mmap_mode="r")
    rng = np.random.default_rng(20_000 + a.seed)
    scenes = np.sort(rng.choice(len(pool), a.scenes, replace=False))
    X = torch.from_numpy(np.ascontiguousarray(pool[scenes])).permute(0, 3, 1, 2).contiguous()
    sig = a.sigma / 255
    k = int(a.method[len("n2c_avg"):]) if a.method.startswith("n2c_avg") else 0
    shots_per_scene = {"n2c": 1, "n2n": 2, "n2s": 1}.get(a.method, k + 1)

    model = UNet(CFG["width"]).to(dev)
    opt = torch.optim.Adam(model.parameters(), lr=CFG["lr"])
    gen = torch.Generator(device=dev)
    gen.manual_seed(a.seed)
    bs, cs, S = CFG["batch"], CFG["crop"], X.shape[-1]
    t0 = time.time()
    model.train()
    for it in range(a.iters):
        for g in opt.param_groups:
            g["lr"] = CFG["lr"] * min(1.0, (it + 1) / CFG["warmup"]) * 0.5 * (1 + math.cos(math.pi * it / a.iters))
        j = rng.integers(0, len(scenes), bs)
        ids = scenes[j]
        clean = X[j].to(dev).float() / 255
        n0 = shot(ids, 0, a.seed, (3, S, S), dev)
        if a.method == "n2n":
            n1 = shot(ids, 1, a.seed, (3, S, S), dev)
            swap = (torch.rand(bs, 1, 1, 1, device=dev, generator=gen) < 0.5).float()
            n0, n1 = n0 * (1 - swap) + n1 * swap, n1 * (1 - swap) + n0 * swap
            target = clean + sig * n1
        elif a.method == "n2c":
            target = clean
        elif k:
            # the mean of K further shots carries noise sigma / sqrt(K); one fixed draw per scene
            target = clean + sig / math.sqrt(k) * shot(ids, 1, a.seed, (3, S, S), dev)
        noisy = clean + sig * n0
        # same random crop and flip for input and target
        oy, ox = (torch.randint(0, S - cs + 1, (2,), generator=gen, device=dev)).tolist()
        sl = (slice(None), slice(None), slice(oy, oy + cs), slice(ox, ox + cs))
        noisy = noisy[sl]
        if torch.rand(1, generator=gen, device=dev).item() < 0.5:
            noisy = noisy.flip(-1)
            flip = True
        else:
            flip = False
        if a.method == "n2s":
            inp, m = blind_spot(noisy, CFG["blind_frac"], gen)
            out = model(inp)
            loss = (((out - noisy) ** 2) * m).sum() / (m.sum() * 3).clamp(min=1)
        else:
            target = target[sl]
            target = target.flip(-1) if flip else target
            loss = F.mse_loss(model(noisy), target)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), CFG["clip"])
        opt.step()
        if it % 1000 == 0:
            print(f"it {it} loss {loss.item():.5f}", flush=True)
    train_s = time.time() - t0

    test = np.load(cache / "test.npy")
    T = torch.from_numpy(test).permute(0, 3, 1, 2).float().to(dev) / 255
    g = torch.Generator(device=dev)
    g.manual_seed(CFG["test_noise_seed"] + int(a.sigma))
    noisy_t = T + sig * torch.randn(T.shape, generator=g, device=dev)
    model.eval()
    outs = []
    with torch.no_grad():
        for s in range(0, len(T), 20):
            outs.append(model(noisy_t[s:s + 20]).clamp(0, 1))
    out = torch.cat(outs)
    p = psnr(out, T).cpu().numpy()
    o8 = (out.permute(0, 2, 3, 1).cpu().numpy() * 255).round().astype(np.uint8)
    ssim = np.array([structural_similarity(test[i], o8[i], channel_axis=2, data_range=255) for i in range(len(test))])

    run = f"{a.method}_s{int(a.sigma)}_n{a.scenes}_r{a.seed}{a.tag}"
    (ROOT / "results" / "per_image").mkdir(parents=True, exist_ok=True)
    np.savez_compressed(ROOT / "results" / "per_image" / f"{run}.npz", psnr=p.astype(np.float32),
                        ssim=ssim.astype(np.float32))
    if a.save_pred:
        pd = Path(CFG["pred_cache"]).expanduser()
        pd.mkdir(parents=True, exist_ok=True)
        np.save(pd / f"{run}.npy", o8)
    rec = dict(run=run, method=a.method, sigma=a.sigma, scenes=a.scenes, shots=a.scenes * shots_per_scene,
               seed=a.seed, iters=a.iters, psnr=float(p.mean()), ssim=float(ssim.mean()),
               params=sum(q.numel() for q in model.parameters()), train_s=round(train_s, 1), n_test=len(test))
    with open(ROOT / "results" / "runs.jsonl", "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
