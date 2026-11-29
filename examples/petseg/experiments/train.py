"""Train one pet segmentation model on a labeled subset of Oxford-IIIT Pet and score it on the full test split.

  python train.py --method stemfuse --budget 100 --seed 0 --gpu 0

Appends one line to results/runs.jsonl and writes per-image scores to results/per_image/<run>.npz.
With --save-pred, also writes the bit-packed test predictions to the cache (for the qualitative figure).
"""
import argparse
import json
import math
import os
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CFG = json.loads((HERE / "config.json").read_text())
MEAN = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
STD = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)
DINO_HUB = Path(os.path.expanduser("~/.cache/torch/hub/facebookresearch_dinov2_main"))


# ---------------------------------------------------------------- models
def block(cin, cout, stride=1):
    return nn.Sequential(nn.Conv2d(cin, cout, 3, stride, 1, bias=False), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
                         nn.Conv2d(cout, cout, 3, 1, 1, bias=False), nn.BatchNorm2d(cout), nn.ReLU(inplace=True))


class Dino(nn.Module):
    """DINOv2 ViT-S/14; returns patch features (B, C, H/14, W/14) from the last n blocks, concatenated."""

    def __init__(self, layers=4, frozen=True):
        super().__init__()
        self.vit = torch.hub.load(str(DINO_HUB), "dinov2_vits14", source="local")
        self.layers, self.frozen = layers, frozen
        self.dim = 384 * layers
        if frozen:
            self.vit.requires_grad_(False).eval()

    def train(self, mode=True):
        super().train(mode)
        if self.frozen:
            self.vit.eval()
        return self

    def forward(self, x):
        with torch.set_grad_enabled(not self.frozen and self.training):
            f = self.vit.get_intermediate_layers(x, n=self.layers, reshape=True)
        return torch.cat(f, 1)


class DinoLinear(nn.Module):
    def __init__(self, **kw):
        super().__init__()
        self.enc = Dino(**kw)
        self.head = nn.Sequential(nn.BatchNorm2d(self.enc.dim), nn.Conv2d(self.enc.dim, 1, 1))

    def forward(self, x):
        return F.interpolate(self.head(self.enc(x)), size=x.shape[-2:], mode="bilinear", align_corners=False)


class DinoHead(nn.Module):
    """Frozen DINOv2 with a two-block convolutional head at patch resolution, upsampled bilinearly."""

    def __init__(self, **kw):
        super().__init__()
        self.enc = Dino(**kw)
        self.head = nn.Sequential(nn.Conv2d(self.enc.dim, 256, 1), block(256, 256), nn.Conv2d(256, 1, 1))

    def forward(self, x):
        return F.interpolate(self.head(self.enc(x)), size=x.shape[-2:], mode="bilinear", align_corners=False)


class StemFuse(nn.Module):
    """Frozen DINOv2 semantics fused, coarse to fine, with a shallow convolutional stem run on the full-resolution image.

    levels: how far up the stem reaches (4 = stops at 1/4 resolution, 2 = 1/2, 1 = full resolution).
    """

    def __init__(self, levels=1, **kw):
        super().__init__()
        self.enc = Dino(**kw)
        self.levels = levels
        self.s1 = block(3, 32)            # 1/1
        self.s2 = block(32, 64, 2)        # 1/2
        self.s4 = block(64, 96, 2)        # 1/4
        self.proj = nn.Conv2d(self.enc.dim, 128, 1)
        self.d4 = block(128 + 96, 128)
        self.d2 = block(128 + 64, 64)
        self.d1 = block(64 + 32, 32)
        width = {4: 128, 2: 64, 1: 32}[levels]
        self.out = nn.Conv2d(width, 1, 1)

    def forward(self, x):
        f1 = self.s1(x)
        f2 = self.s2(f1)
        f4 = self.s4(f2)
        z = self.proj(self.enc(x))
        z = self.d4(torch.cat([F.interpolate(z, size=f4.shape[-2:], mode="bilinear", align_corners=False), f4], 1))
        if self.levels <= 2:
            z = self.d2(torch.cat([F.interpolate(z, size=f2.shape[-2:], mode="bilinear", align_corners=False), f2], 1))
        if self.levels <= 1:
            z = self.d1(torch.cat([F.interpolate(z, size=f1.shape[-2:], mode="bilinear", align_corners=False), f1], 1))
        return F.interpolate(self.out(z), size=x.shape[-2:], mode="bilinear", align_corners=False)


def build(method):
    import segmentation_models_pytorch as smp
    spec = CFG["methods"][method]
    kind = spec["kind"]
    if kind == "unet":
        return smp.Unet(spec["encoder"], encoder_weights=spec.get("weights"), classes=1)
    if kind == "fpn":
        return smp.FPN(spec["encoder"], encoder_weights=spec.get("weights"), classes=1)
    kw = dict(layers=spec.get("layers", 4), frozen=spec.get("frozen", True))
    if kind == "dino_linear":
        return DinoLinear(**kw)
    if kind == "dino_head":
        return DinoHead(**kw)
    if kind == "stemfuse":
        return StemFuse(levels=spec.get("levels", 1), **kw)
    raise ValueError(kind)


def param_groups(model, method):
    spec = CFG["methods"][method]
    lr_new, lr_pre = CFG["lr_new"], CFG["lr_pretrained"]
    pre, vit, new = [], [], []
    for n, p in model.named_parameters():
        if not p.requires_grad:
            continue
        if n.startswith("enc.vit."):
            vit.append(p)
        elif n.startswith("encoder.") and spec.get("weights"):
            pre.append(p)
        else:
            new.append(p)
    groups = [{"params": new, "lr": lr_new}]
    if pre:
        groups.append({"params": pre, "lr": lr_pre})
    if vit:
        groups.append({"params": vit, "lr": CFG["lr_dino_finetune"]})
    return groups, sum(p.numel() for p in pre + vit + new)


# ---------------------------------------------------------------- data
def subset(budget, seed, breeds):
    """A label budget drawn per seed, stratified by breed, the same for every method."""
    rng = np.random.default_rng(10_000 + seed)
    n = len(breeds)
    if budget >= n:
        return np.arange(n)
    idx = []
    classes = np.unique(breeds)
    per = np.full(len(classes), budget // len(classes))
    per[rng.permutation(len(classes))[: budget - per.sum()]] += 1
    for c, k in zip(classes, per):
        pool = np.flatnonzero(breeds == c)
        idx.extend(rng.choice(pool, size=min(k, len(pool)), replace=False))
    return np.sort(np.array(idx))


def augment(img, msk, gen):
    """Random resized crop (area 0.5-1), horizontal flip, brightness/contrast jitter, on the GPU."""
    b, _, h, w = img.shape
    theta = torch.zeros(b, 2, 3, device=img.device)
    s = torch.sqrt(torch.empty(b, device=img.device).uniform_(0.5, 1.0, generator=gen))
    ar = torch.exp(torch.empty(b, device=img.device).uniform_(math.log(3 / 4), math.log(4 / 3), generator=gen))
    sx, sy = s * torch.sqrt(ar), s / torch.sqrt(ar)
    sx, sy = sx.clamp(max=1), sy.clamp(max=1)
    flip = (torch.rand(b, device=img.device, generator=gen) < 0.5).float() * 2 - 1
    tx = (torch.rand(b, device=img.device, generator=gen) * 2 - 1) * (1 - sx)
    ty = (torch.rand(b, device=img.device, generator=gen) * 2 - 1) * (1 - sy)
    theta[:, 0, 0], theta[:, 0, 2] = sx * flip, tx
    theta[:, 1, 1], theta[:, 1, 2] = sy, ty
    grid = F.affine_grid(theta, img.shape, align_corners=False)
    img = F.grid_sample(img, grid, mode="bilinear", align_corners=False, padding_mode="reflection")
    msk = F.grid_sample(msk, grid, mode="nearest", align_corners=False, padding_mode="border")
    br = torch.empty(b, 1, 1, 1, device=img.device).uniform_(-0.2, 0.2, generator=gen)
    ct = torch.empty(b, 1, 1, 1, device=img.device).uniform_(0.8, 1.2, generator=gen)
    m = img.mean((1, 2, 3), keepdim=True)
    img = ((img - m) * ct + m + br).clamp(0, 1)
    return img, msk


# ---------------------------------------------------------------- metrics
def boundary(m, d):
    """Pixels of mask m within d pixels of its contour (inner band), as in Boundary IoU (Cheng et al., 2021)."""
    eroded = 1 - F.max_pool2d(1 - m, 2 * d + 1, 1, d)
    return m - eroded


def scores(pred, gt, d):
    """Per-image foreground IoU and boundary IoU for (B,1,H,W) binary float tensors."""
    inter = (pred * gt).sum((1, 2, 3))
    union = ((pred + gt) > 0).float().sum((1, 2, 3))
    iou = torch.where(union > 0, inter / union.clamp(min=1), torch.ones_like(union))
    bp, bg = boundary(pred, d), boundary(gt, d)
    bi = (bp * bg).sum((1, 2, 3))
    bu = ((bp + bg) > 0).float().sum((1, 2, 3))
    biou = torch.where(bu > 0, bi / bu.clamp(min=1), torch.ones_like(bu))
    return iou, biou


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True)
    ap.add_argument("--budget", type=int, required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--gpu", type=int, default=0)
    ap.add_argument("--save-pred", action="store_true")
    ap.add_argument("--iters", type=int, default=CFG["iters"])
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    try:
        import setproctitle
        setproctitle.setproctitle(f"SCR_petseg_{a.method[:8]}_{a.budget}_{a.seed}")
    except ImportError:
        pass

    torch.manual_seed(a.seed)
    np.random.seed(a.seed)
    dev = torch.device(f"cuda:{a.gpu}")
    cache = Path(CFG["cache"]).expanduser()
    tr_img = np.load(cache / "trainval_img.npy", mmap_mode="r")
    tr_msk = np.load(cache / "trainval_mask.npy", mmap_mode="r")
    breeds = np.load(cache / "trainval_breed.npy")
    idx = subset(a.budget, a.seed, breeds)
    X = torch.from_numpy(np.ascontiguousarray(tr_img[idx])).permute(0, 3, 1, 2).contiguous()
    Y = torch.from_numpy(np.ascontiguousarray(tr_msk[idx])).unsqueeze(1).contiguous()

    model = build(a.method).to(dev)
    groups, n_train = param_groups(model, a.method)
    opt = torch.optim.AdamW(groups, weight_decay=CFG["weight_decay"])
    base = [g["lr"] for g in opt.param_groups]
    mean, std = MEAN.to(dev), STD.to(dev)
    gen = torch.Generator(device=dev)
    gen.manual_seed(a.seed)
    rng = np.random.default_rng(a.seed)
    bs, warm = CFG["batch"], CFG["warmup"]

    t0 = time.time()
    model.train()
    for it in range(a.iters):
        f = it / a.iters
        mult = min(1.0, (it + 1) / warm) * 0.5 * (1 + math.cos(math.pi * f))
        for g, lr in zip(opt.param_groups, base):
            g["lr"] = lr * mult
        j = rng.integers(0, len(idx), bs)
        x = X[j].to(dev, non_blocking=True).float() / 255
        y = Y[j].to(dev, non_blocking=True).float()
        x, y = augment(x, y, gen)
        with torch.autocast("cuda", dtype=torch.bfloat16):
            logit = model((x - mean) / std)
        logit = logit.float()
        p = torch.sigmoid(logit)
        dice = 1 - (2 * (p * y).sum((1, 2, 3)) + 1) / (p.sum((1, 2, 3)) + y.sum((1, 2, 3)) + 1)
        loss = F.binary_cross_entropy_with_logits(logit, y) + dice.mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if it % 500 == 0:
            print(f"it {it} loss {loss.item():.4f}", flush=True)
    train_s = time.time() - t0

    te_img = np.load(cache / "test_img.npy", mmap_mode="r")
    te_msk = np.load(cache / "test_mask.npy", mmap_mode="r")
    model.eval()
    ious, bious, thin, preds = [], [], [], []
    t1 = time.time()
    with torch.no_grad():
        for s in range(0, len(te_img), 32):
            x = torch.from_numpy(np.ascontiguousarray(te_img[s:s + 32])).permute(0, 3, 1, 2).to(dev).float() / 255
            y = torch.from_numpy(np.ascontiguousarray(te_msk[s:s + 32])).unsqueeze(1).to(dev).float()
            with torch.autocast("cuda", dtype=torch.bfloat16):
                logit = model((x - mean) / std)
            pr = (logit.float() > 0).float()
            i, b = scores(pr, y, CFG["boundary_px"])
            _, b5 = scores(pr, y, CFG["boundary_px_thin"])
            ious.append(i.cpu())
            bious.append(b.cpu())
            thin.append(b5.cpu())
            if a.save_pred:
                preds.append(np.packbits(pr[:, 0].bool().cpu().numpy(), axis=-1))
    infer_ms = (time.time() - t1) / len(te_img) * 1000
    iou, biou, biou5 = torch.cat(ious).numpy(), torch.cat(bious).numpy(), torch.cat(thin).numpy()

    run = f"{a.method}_b{a.budget}_s{a.seed}{a.tag}"
    (ROOT / "results" / "per_image").mkdir(parents=True, exist_ok=True)
    np.savez_compressed(ROOT / "results" / "per_image" / f"{run}.npz", iou=iou.astype(np.float32),
                        biou=biou.astype(np.float32), biou_thin=biou5.astype(np.float32))
    if a.save_pred:
        pd = Path(CFG["pred_cache"]).expanduser()
        pd.mkdir(parents=True, exist_ok=True)
        np.save(pd / f"{run}.npy", np.concatenate(preds))
    rec = dict(run=run, method=a.method, budget=int(len(idx)), seed=a.seed, iters=a.iters,
               iou=float(iou.mean()), biou=float(biou.mean()), biou_thin=float(biou5.mean()), trainable_params=int(n_train),
               train_s=round(train_s, 1), infer_ms_per_image=round(infer_ms, 2),
               gpu=torch.cuda.get_device_name(dev), n_test=int(len(iou)))
    with open(ROOT / "results" / "runs.jsonl", "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
