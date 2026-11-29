"""Pick the qualitative test cases by a rule fixed before looking at any image, and export them as PNGs.

Rule: at the qualitative budget (seed 0), take the per-image boundary IoU of StemFuse minus that of the strongest
baseline (the non-StemFuse main method with the highest mean IoU at that budget). Export the test images at the
10th, 30th, 50th, 70th and 90th percentile of that difference. The 10th percentile case is one where StemFuse
does worse.

Writes results/qual/<test id>_{image,gt,<method>}.png and results/qual/cases.json.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CFG = json.loads((HERE / "config.json").read_text())
PCT = [10, 30, 50, 70, 90]


def main():
    b = CFG["ablation_budget"]
    runs = [json.loads(l) for l in (ROOT / "results" / "runs.jsonl").read_text().splitlines() if l.strip()]
    means = {}
    for r in runs:
        if r["budget"] == b and r["method"] in CFG["main_methods"]:
            means.setdefault(r["method"], []).append(r["iou"])
    base = max((m for m in means if m != "stemfuse"), key=lambda m: np.mean(means[m]))
    pi = lambda m: np.load(ROOT / "results" / "per_image" / f"{m}_b{b}_s0.npz")
    diff = pi("stemfuse")["biou"] - pi(base)["biou"]
    order = np.argsort(diff, kind="stable")
    picks = [int(order[min(len(order) - 1, int(round(p / 100 * (len(order) - 1))))]) for p in PCT]

    cache = Path(CFG["cache"]).expanduser()
    img = np.load(cache / "test_img.npy", mmap_mode="r")
    gt = np.load(cache / "test_mask.npy", mmap_mode="r")
    ids = (cache / "test_ids.txt").read_text().split()
    out = ROOT / "results" / "qual"
    out.mkdir(parents=True, exist_ok=True)
    S = CFG["image_size"]
    preds = {m: np.load(Path(CFG["pred_cache"]).expanduser() / f"{m}_b{b}_s0.npy", mmap_mode="r") for m in CFG["main_methods"]}
    cases = []
    for p, i in zip(PCT, picks):
        Image.fromarray(np.asarray(img[i])).save(out / f"{ids[i]}_image.png")
        Image.fromarray(np.asarray(gt[i]) * 255).save(out / f"{ids[i]}_gt.png")
        row = {"id": ids[i], "test_index": i, "percentile": p, "biou_diff": float(diff[i]), "scores": {}}
        for m, arr in preds.items():
            mask = np.unpackbits(arr[i], axis=-1)[:, :S]
            Image.fromarray(mask * 255).save(out / f"{ids[i]}_{m}.png")
            row["scores"][m] = {k: float(pi(m)[k][i]) for k in ("iou", "biou")}
        cases.append(row)
    (out / "cases.json").write_text(json.dumps({"budget": b, "seed": 0, "baseline": base, "rule": __doc__.strip(),
                                                "cases": cases}, indent=1))
    print("baseline", base, [c["id"] for c in cases])


if __name__ == "__main__":
    main()
