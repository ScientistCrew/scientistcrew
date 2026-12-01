# Inventory (scout)

Sources read: `brief.md`, `README.md`, `scientistcrew.toml`, all five files in `experiments/`, `results/runs.jsonl` (all 84 lines), `results/qual/cases.json`, `scientistcrew peek` on all 84 `.npz` files, 4 of the 40 qualitative PNGs, listing of `paper/`.
Paths are relative to the repository root. Aggregates below were **hand-computed from `results/runs.jsonl`** (Python was blocked in this session). They are for orientation only; every printed number needs a recipe in `paper/sources.py`.

## Research question and method

Question (from `brief.md`): with few labeled masks, how far does a frozen DINOv2 ViT-S/14 with a small trained head get on binary pet segmentation, is what it misses at object boundaries, and does a shallow full-resolution convolutional stem (StemFuse) recover boundary quality? Everything is implemented in `experiments/train.py`: `block` (l.29-31, two 3×3 conv-BN-ReLU); `Dino` (l.34-54, torch-hub `dinov2_vits14` from local `~/.cache/torch/hub/facebookresearch_dinov2_main`, `get_intermediate_layers(n=layers, reshape=True)`, channel concatenation, 384×layers channels, `norm` argument not passed); `DinoLinear` (l.57-64); `DinoHead` (l.67-76); `StemFuse` (l.79-109): stem `s1` (3→32, 1/1), `s2` (32→64, 1/2), `s4` (64→96, 1/4) on the 448×448 input; `proj` 1×1 conv 1536→128 on the patch features; bilinear upsample + concat + `block` at 1/4 (`d4`, →128), 1/2 (`d2`, →64), 1/1 (`d1`, →32); 1×1 output conv; `levels` ∈ {4,2,1} sets where decoding stops (the stem itself, including `s1`, runs at full resolution in all three). Also: `build` l.112-127, `param_groups` l.130-148, `subset` l.152-165, `augment` l.168-188, `boundary`/`scores` l.192-207, training and test loop l.211-308. Other scripts: `experiments/prepare.py` (data cache), `experiments/run_all.py` (run matrix), `experiments/select_cases.py` (qualitative cases).

## Datasets

- **Oxford-IIIT Pet** (only dataset).
  - Train pool: `trainval`, 3,680 images (brief; budget 3680 in `config.json`). Test: `test`, 3,669 images (brief; `n_test` = 3669 in all 84 records; npz shape (3669,)).
  - Splits read from `annotations/{trainval,test}.txt`; second column used as breed ID (`prepare.py` l.15-22). The number of breeds is not stated in any repository file.
  - Mask: foreground = trimap ≠ 2, i.e. pet (1) **plus border band (3)**; background = 2 (`prepare.py` l.36). So the ground-truth contour is the outer edge of the border band.
  - Resize to 448×448 (aspect not preserved): images bicubic, trimaps nearest (`prepare.py` l.33-34). Metrics are computed at 448×448, not original resolution.
  - Label budgets 25, 100, 400, 3680 (`config.json` `budgets`). `subset(budget, seed, breeds)` (`train.py` l.152-165): RNG `default_rng(10000+seed)`; `budget // n_classes` per breed, remainder to randomly chosen breeds; same subset for every method at a given budget and seed; 3680 returns all images (seeds then differ only in init, batch order, augmentation). If there are 37 breeds (dataset knowledge, not in repo), 25 labels cover only 25 breeds (one each).
  - No validation split.
  - The cached arrays (`config.json` `cache`, `pred_cache`) are under `~/datasets/oxford_pets/`, outside the repository; not inspected.

## Baselines and ablations

Key = `method` field in `runs.jsonl` and file-name prefix; label = `config.json` `methods.<key>.label`. Params = `trainable_params` (identical across seeds and budgets).

| key | label | definition | trained params | budgets |
|---|---|---|---|---|
| `unet_scratch` | U-Net (scratch) | smp.Unet, ResNet-34, no weights | 24,436,369 | all 4 |
| `unet_r34` | U-Net (ResNet-34, ImageNet) | smp.Unet, ImageNet encoder, fine-tuned | 24,436,369 | all 4 |
| `fpn_mitb2` | FPN (MiT-B2, ImageNet) | smp.FPN, `mit_b2` ImageNet encoder, fine-tuned | 26,083,393 | all 4 |
| `dino_linear` | DINOv2 + linear | frozen, last 4 blocks, BatchNorm + 1×1 conv | 4,609 | all 4 |
| `dino_head` | DINOv2 + conv head | frozen, last 4 blocks, 1×1 conv→256, `block(256,256)`, 1×1 conv; at patch resolution, bilinear up | 1,574,401 | all 4 |
| `stemfuse` | StemFuse (ours) | frozen, last 4 blocks, `levels`=1 | 991,873 | all 4 |
| `stemfuse_l4` | Stem to 1/4 | `levels`=4 | 991,969* | 100 |
| `stemfuse_l2` | Stem to 1/2 | `levels`=2 | 991,905* | 100 |
| `stemfuse_last1` | Last block only | `layers`=1, `levels`=1 | 844,417 | 100 |
| `stemfuse_ft` | Fine-tuned backbone | `frozen`=false, `levels`=1 | 23,048,449 | 100 |

\* Includes decoder blocks that are built but never used in `forward` (`d2`, `d1`). Hand-derived from the code: parameters actually used ≈ 807,265 (l4) and 954,913 (l2).

`main_methods` = the first six; `ablations` = the last four; `ablation_budget` = 100. The full StemFuse reference for the ablations is `stemfuse` at budget 100.

"Strongest baseline" depends on the metric: by IoU it is `dino_head` at all four budgets; by boundary IoU it is `dino_head` at 25, 400, 3680 but **`fpn_mitb2` at 100**.

## Result files

All 84 runs match the config matrix exactly (6×4×3 = 72, plus 4×3 = 12), 3 seeds (0,1,2) per cell, no duplicate run names, no tagged/debug/old files. All are treated as final. Records show `iters`=3000, `n_test`=3669, `gpu`="NVIDIA H200 NVL" throughout.

- **`results/runs.jsonl`** (JSON lines, 84 records, in completion order, not sorted). One record = one trained model evaluated on the full test split. Fields (`train.py` l.302-305):
  - `run` (`<method>_b<budget>_s<seed>`), `method`, `budget` (number of training images actually used), `seed`, `iters`
  - `iou`: **mean over test images of per-image foreground IoU**, fraction 0-1 (not two-class mIoU, not pixel-pooled); empty union counts as 1
  - `biou`: mean per-image boundary IoU, 13 px band, 0-1
  - `biou_thin`: same with 5 px band, 0-1
  - `trainable_params`: count
  - `train_s` (seconds), `infer_ms_per_image` (ms): **unreliable per brief (shared GPUs); do not report**
  - `gpu`, `n_test`
- **`results/per_image/<run>.npz`** (84 files, one per record). Arrays `iou`, `biou`, `biou_thin`, float32, shape (3669,), 0-1; index = test-image order of the cached test split. Shapes confirmed for all 84. No image IDs stored. Not verified: that array means equal the `runs.jsonl` values.
- **`results/qual/cases.json`**: `budget`=100, `seed`=0, `baseline`="dino_head", `rule` (text), `cases[5]` each with `id`, `test_index`, `percentile`, `biou_diff` (StemFuse − dino_head, 0-1), `scores.<method>.{iou,biou}` for the six main methods. Not verified against the npz arrays.

  | percentile | id | test_index | biou_diff |
  |---|---|---|---|
  | 10 | miniature_pinscher_73 | 2151 | −0.0540 |
  | 30 | British_Shorthair_273 | 907 | −0.0143 |
  | 50 | Bengal_67 | 561 | +0.0107 |
  | 70 | miniature_pinscher_19 | 2090 | +0.0372 |
  | 90 | chihuahua_39 | 1017 | +0.0767 |

- **`results/qual/<id>_{image,gt,unet_scratch,unet_r34,fpn_mitb2,dino_linear,dino_head,stemfuse}.png`**: 40 PNGs (5×8); masks are 0/255. The ones opened (pinscher_73 image, gt, stemfuse, dino_head) are 448×448; in that case StemFuse's contour is visibly wavier than dino_head's, and the foreground touches the bottom image border. No ablation masks in the repository.
- No training logs, loss curves, statistical-test outputs or timing benchmarks exist (`run_all.py` writes `logs/`, which is absent).

### Orientation aggregates (3-seed means, ×100; hand-computed; IoU / boundary IoU / thin boundary IoU)

| method | 25 | 100 | 400 | 3680 |
|---|---|---|---|---|
| unet_scratch | 66.06 / 22.89 / 10.14 | 76.15 / 33.28 / 15.81 | 80.15 / 37.62 / 18.19 | 81.73 / 39.16 / 19.11 |
| unet_r34 | 84.55 / 46.12 / 22.80 | 89.08 / 51.94 / 26.21 | 90.54 / 54.29 / 27.88 | 92.02 / 58.15 / 31.23 |
| fpn_mitb2 | 88.99 / 52.06 / 26.01 | 91.40 / 55.58 / 28.08 | 91.92 / 57.16 / 29.44 | 93.20 / 60.69 / 32.57 |
| dino_linear | 90.25 / 49.75 / 22.95 | 91.55 / 52.72 / 25.04 | 91.91 / 53.98 / 26.07 | 92.16 / 55.03 / 26.80 |
| dino_head | 91.32 / 53.45 / 25.51 | 92.03 / 55.13 / 26.65 | 92.83 / 58.08 / 29.46 | 93.47 / 60.82 / 31.98 |
| stemfuse | 91.08 / 53.32 / 25.59 | 92.20 / 56.02 / 27.79 | 92.93 / 58.80 / 30.60 | 93.53 / 61.33 / 32.92 |
| stemfuse_l4 | | 92.05 / 55.61 / 27.60 | | |
| stemfuse_l2 | | 92.13 / 55.79 / 27.62 | | |
| stemfuse_last1 | | 91.98 / 55.01 / 26.93 | | |
| stemfuse_ft | | 92.51 / 57.75 / 29.32 | | |

StemFuse minus comparator, points (mean; per seed 0/1/2 in brackets):

| metric, comparator | 25 | 100 | 400 | 3680 |
|---|---|---|---|---|
| BIoU vs dino_head | −0.13 [+0.53, +0.08, −1.00] | +0.88 [+1.11, +0.35, +1.19] | +0.72 [+0.44, +0.79, +0.92] | +0.51 [+0.48, +0.70, +0.35] |
| thin vs dino_head | +0.08 | +1.14 | +1.14 | +0.94 |
| IoU vs dino_head | −0.23 | +0.18 | +0.10 | +0.06 |
| BIoU vs fpn_mitb2 | +1.27 | +0.44 [+0.21, +0.44, +0.66] | +1.64 | +0.65 |
| thin vs fpn_mitb2 | −0.42 | −0.29 | +1.16 | +0.35 |

## Settings the paper may report

From `experiments/config.json`:

| key | value |
|---|---|
| `image_size` | 448 (read only by `select_cases.py`; `prepare.py` hard-codes `S = 448`) |
| `iters` / `batch` / `warmup` | 3000 / 8 / 100 iterations |
| `lr_new` | 1e-3 (decoders, heads, stem; also the whole scratch U-Net) |
| `lr_pretrained` | 1e-4 (ImageNet encoders) |
| `lr_dino_finetune` | 1e-5 (`stemfuse_ft` backbone) |
| `weight_decay` | 1e-4 (all parameter groups) |
| `boundary_px` / `boundary_px_thin` | 13 / 5 px (`boundary_note`: 13 px = 2% of the 448 px image diagonal) |
| `budgets` / `seeds` | [25, 100, 400, 3680] / [0, 1, 2] |
| `main_methods`, `ablations`, `ablation_budget`, `methods.*` | see table above |

Hard-coded in `experiments/train.py`:
- AdamW (l.240). LR multiplier `min(1,(it+1)/warmup) * 0.5*(1+cos(pi*it/iters))` (l.251-252).
- Batches drawn **with replacement** from the subset (l.255). At 3,680 labels 3000×8 = 24,000 draws (about 6.5 per image); at 25 labels about 960 per image.
- Loss: BCE-with-logits + soft Dice (smoothing 1, per image, averaged) (l.263-264).
- Augmentation (l.168-188): random resized crop, area factor U(0.5,1.0), aspect log-uniform in [3/4, 4/3], side scales clamped to ≤1; horizontal flip p=0.5; brightness shift U(−0.2,0.2); contrast factor U(0.8,1.2); clamp to [0,1]; image reflection padding, mask nearest/border.
- ImageNet mean/std normalisation for all methods (l.23-24). bfloat16 autocast. Test threshold logit > 0; test batch 32. The model after the last iteration is evaluated; no model selection.
- Boundary band (l.192-195): mask minus its erosion by a (2d+1)×(2d+1) square (max-pooling). Max-pool padding means pixels outside the image are not treated as background, so foreground edges lying on the image border are **not** counted as boundary. The reference Boundary IoU code zero-pads before eroding (outside knowledge; verify before saying "follows Cheng et al." without qualification).

Qualitative rule (`select_cases.py` l.19, 26-33): budget 100, seed 0; baseline = non-StemFuse main method with highest mean **IoU**; sort per-image BIoU differences; take percentiles 10/30/50/70/90.

Not recorded anywhere: library versions (torch, torchvision, segmentation-models-pytorch), DINOv2 hub commit, any hyperparameter search. README states a rerun takes about 8 GPU-hours.

## Existing figures or tables

- No figures, figure scripts, tables, `.tex` or `.bib` files. `paper/` holds only `cvpr.sty`, `ieeenat_fullname.bst` and `sources.py` (commented example, no recipes).
- The only visual material is `results/qual/` (5 cases × image, GT, six predictions).

## Gaps

### Brief claims that the data contradict or only partly support
1. **"Frozen DINOv2 + light head beats fine-tuned ImageNet encoders at every budget"**: true for `dino_head` on IoU only (vs both `unet_r34` and `fpn_mitb2`).
   - BIoU: `dino_head` is below `fpn_mitb2` at 100 (−0.44; seeds −0.89, +0.10, −0.53) and about tied at 3680 (+0.14; seed 1 −0.005).
   - Thin BIoU: `dino_head` is below `fpn_mitb2` at 25 (−0.50), 100 (−1.44), 3680 (−0.59), tied at 400 (+0.02).
   - `dino_linear`: BIoU below `fpn_mitb2` at all four budgets (−2.3 to −5.7) and below `unet_r34` at 400 and 3680; IoU below `fpn_mitb2` at 400 (−0.004) and 3680 (−1.05).
2. **"25 labels beats the fine-tuned ImageNet U-Net at 400"**: IoU only (`dino_head` 91.32 vs `unet_r34` 90.54). BIoU is lower (53.45 vs 54.29), thin BIoU lower (25.51 vs 27.88). `dino_linear` at 25 is lower on IoU too (90.25). `dino_head` at 25 is below `fpn_mitb2` at 400 on IoU (91.32 vs 91.92).
3. **"Matches fully supervised ImageNet models at the full set"**: holds on IoU and BIoU for `dino_head`, not thin BIoU vs FPN. All under a fixed 3,000-iteration schedule with no convergence check, so ImageNet models may be under-trained at 3,680.
4. **"Region IoU nearly flat while BIoU keeps rising"**: change 25→3680 (IoU / BIoU, points): dino_linear 1.91 / 5.28; dino_head 2.15 / 7.37; stemfuse 2.45 / 8.01; fpn 4.21 / 8.63; unet_r34 7.47 / 12.03; scratch 15.67 / 16.27. "Nearly flat" can only be scoped to frozen-DINOv2 methods.
5. **"Remaining error is concentrated at boundaries"**: no file localises errors (no error-vs-distance-to-contour analysis, no trimap-region metric; predictions in the repo cover 5 images). BIoU is lower than IoU by construction, so the gap between them is not evidence by itself.
6. **"The 14 px patch grid is why boundaries are missed"**: untested (no patch-size or input-resolution variation, no grid-limited upper bound). `fpn_mitb2` and `unet_r34`, which do not use a ViT patch grid, also have low BIoU (60.69 and 58.15 at 3680, vs `dino_head` 60.82).
7. **StemFuse "about one point" of BIoU**: vs `dino_head` it is +0.88 / +0.72 / +0.51 at 100 / 400 / 3680, shrinking with budget. Vs `fpn_mitb2` at 100 it is +0.44 BIoU and **−0.29 thin BIoU**. "From about 100 labels": nothing was run between 25 and 100.
8. **Attribution to the stem**: `stemfuse` and `dino_head` differ in the decoder (widths, depth, parameter count 0.99M vs 1.57M), not only in the stem. No run uses the StemFuse decoder without stem features. The `levels` ablation changes decoder depth while the full-resolution `s1` is present in every variant.
9. **"Wins on most test images" / Wilcoxon**: no file holds any test result or win rate; not computed here. The per-image arrays allow it. Pooling 3,669 images × 3 seeds treats repeats of one image as independent; per-seed tests or seed-averaged per-image differences (n = 3,669) avoid that. Only indication available now: at budget 100, seed 0, the 50th percentile difference is positive and the 30th is negative, so the share of images where StemFuse is ahead of `dino_head` is between about 50% and 70% for that run. The 30th-percentile case is also a loss, not only the 10th.
10. **Ablations**: only at 100 labels and only on StemFuse variants.
    - Last 4 vs last 1: +1.01 BIoU, same sign on 3 seeds.
    - Full vs 1/2: +0.22; full vs 1/4: +0.41 BIoU (same sign on 3 seeds, but seed 1 gaps are +0.06 and +0.05; thin BIoU full vs 1/4 is −0.05 on seed 1). `stemfuse` BIoU seed range at 100 is 0.91 points.
    - Fine-tuned backbone: highest IoU, BIoU and thin BIoU of all ten methods at 100 (+1.73 BIoU over `stemfuse`; 23,048,449 trained params). No fine-tuned DINOv2 without the stem, so fine-tuning and stem cannot be separated.

### Supported as stated (still need recipes)
- Trained parameters: `dino_head` 1.57M vs 24.4M / 26.1M; `stemfuse` < 1M; `stemfuse_ft` about 23M. "Trained" only: the frozen backbone is about 22.06M (difference `stemfuse_ft` − `stemfuse`), so total model size is not much smaller than the baselines.
- Scratch U-Net is far behind at every budget.
- BIoU rises monotonically with budget for the six main methods.
- No StemFuse BIoU gain over `dino_head` at 25.

### Other limits
- One dataset, binary foreground/background, one backbone size, one input resolution, 3 seeds per cell.
- Foreground includes the trimap border band, which affects what the boundary metrics measure.
- No validation set; learning rates fixed, no record of per-method tuning.
- Seed outlier to be aware of: `fpn_mitb2_b400_s0` (IoU 91.34, BIoU 56.09) is below seeds 1-2 (about 92.2, 57.6-57.8).
- No speed or latency claims (timing fields unreliable).
- Not verified by the scout: npz means vs `runs.jsonl`; `cases.json` scores and selection vs npz; 36 of the 40 PNGs not opened.
- Must-cite list in the brief (DINOv2, U-Net, FPN, SegFormer, Boundary IoU, Oxford-IIIT Pet, ResNet) has no bibliography entries yet.
