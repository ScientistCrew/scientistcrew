# Inventory (scout)

All paths are relative to the repository root `examples/denoise`. Sources: brief.md, README.md, experiments/*, results/*.
Numbers marked **[hand]** were averaged or subtracted by hand from results/runs.jsonl. They are NOT recipe-checked: recompute with recipes in paper/sources.py before use.
Nothing was run (no training or evaluation). `scientistcrew lock --verify` reports no created, modified or deleted data files.

## Research question and method

**Question (brief.md):** with the same U-Net, loss and schedule, which training target does a Gaussian-noise image denoiser need (clean, K-shot average, second noisy shot, single shot with blind spot), what does each cost in camera shots, and do more training scenes help? This is a comparison study; the repository proposes no new architecture or loss. The brief's focal condition is Noise2Noise (`n2n`), presented as "a second shot".

**Where implemented:** `experiments/train.py` (one run = one method, sigma, scene count, seed). `UNet` (lines 35-52): channels 32/64/128/256 from `width`=32; each block is two 3x3 convs each followed by LeakyReLU(0.1); 3 max-pool downsamplings; nearest-neighbor upsampling with skip concatenation; 1x1 output conv; residual output `x + out(d)`; no normalization layers; 1,946,947 parameters. `shot()` (55-62): fixed unit-variance Gaussian noise per (seed, scene id, shot index j), generator seed `seed*10_000_000 + i*64 + j`. Training input is always `clean + sigma/255 * shot0`. Targets: `n2c` = clean; `n2n` = `clean + sigma/255 * shot1`, with input and target swapped per sample with probability 0.5; `n2c_avgK` = `clean + sigma/255/sqrt(K) * shot(j=1)`, i.e. **one synthetic draw with the variance of a K-shot mean, not an average of K simulated shots**; `n2s` = `blind_spot()` (65-79): each pixel masked independently with probability `blind_frac`=0.02 (mask shared across RGB), masked pixels replaced by a random neighbor with offsets in [-2, 2] (offset (0,0) is changed to dx=1; coordinates clamped at borders), squared error on masked pixels only, target = the noisy input. At test time every model, including `n2s`, receives the unmasked noisy image. Loss: L2 (MSE). Optimizer: Adam, linear warmup then cosine factor, gradient-norm clipping. Crop offset and horizontal flip (p = 0.5) are drawn **once per batch**, shared by all images in it. Batches sample scenes with replacement. Noisy images are float, neither clipped nor 8-bit quantized, at training and test input.

**Seeds:** `torch.manual_seed(seed)` (init); `np.random.default_rng(20_000+seed)` chooses the scene subset from the 13,600 pool and samples batches; `torch.Generator` seeded `seed` for crop/flip/mask/swap. At the same seed and scene count, all methods use the same scenes and the same shot-0 noise. Subsets of different sizes are not guaranteed nested. At 13,600 scenes the seed cannot change the scene set.

**Shots per scene** (train.py line 114; run_all.py line 11): `n2c` 1, `n2n` 2, `n2s` 1, `n2c_avgK` K+1 (so 5 and 17). `shots = scenes * shots_per_scene`. For `n2c` this counts only the input shot; the clean target is free in the count and no camera gives it. Do not place `n2c` on a shot-budget axis.

## Datasets

- **Training pool:** 13,600 COCO train2017 images. **Test set:** 200 COCO val2017 images. Defined in `experiments/prepare.py`: `N_TRAIN, N_TEST = 13600, 200`, `S = 256`; center square crop, bicubic resize to 256x256 RGB, uint8; drawn without replacement with `np.random.default_rng(2026)` from sorted file lists.
- **Splits:** train and test only. No validation split; no model selection (the final-iteration model is scored).
- **Storage:** `config.json` key `cache` = `~/datasets/coco/denoise_cache256` (train.npy, test.npy, *_files.txt). Outside the repository, not inspected. The test file list is not in the repo; only the 3 file names in results/qual/cases.json are.
- **Noise:** synthetic additive Gaussian, sigma 15, 25, 50 on the 0-255 scale. Test noise: torch GPU generator seeded `test_noise_seed + sigma` (777 + sigma), same for all methods and training seeds (train.py 168-170; classical.py 22-25).
- No real-camera noise data anywhere.

## Baselines and ablations

| `method` in result files | Meaning | sigma | scene counts | runs |
|---|---|---|---|---|
| `n2c` | noisy shot -> true clean image (upper reference) | 15, 25, 50 | 1600 at all; also 100, 400, 6400 at sigma 25 | 18 |
| `n2c_avg4` | target with noise sigma/sqrt(4) (5 shots/scene) | 25 | 340, 1360, 2720 | 9 |
| `n2c_avg16` | target with noise sigma/sqrt(16) (17 shots/scene) | 25 | 100, 400, 800 | 9 |
| `n2n` | Noise2Noise (2 shots/scene) | 15, 25, 50 | 1600 at all; also 100, 400, 850, 3400, 6400, 6800 at sigma 25 | 27 |
| `n2s` | single-shot blind spot (docstring: "Noise2Void-style"; brief: "Noise2Void / Noise2Self style") | 15, 25, 50 | 1600 at all; also 100, 400, 1700, 6400, 6800, 13600 at sigma 25 | 27 |
| `noisy` | noisy input clipped to [0,1] | 15, 25, 50 | 0 | 3 |
| `nlm` | skimage `denoise_nl_means(h=0.8*sigma, sigma=sigma, patch_size=5, patch_distance=6, fast_mode=True)`, true sigma | 15, 25, 50 | 0 | 3 |
| `wavelet` | skimage `denoise_wavelet(method="BayesShrink", mode="soft", convert2ycbcr=True, rescale_sigma=True)`, true sigma | 15, 25, 50 | 0 | 3 |

- Total 99 runs: 90 learned (30 settings x 3 seeds) + 9 non-learned (1 each).
- Experiments (config.json): **E1** `e1_noise` = {n2c, n2n, n2s} x sigma {15,25,50} x 1600 scenes (27 runs). **E2** `e2_scenes` = same 3 methods x scenes {100,400,1600,6400} at sigma 25 (36 runs, 9 shared with E1). **E3** `e3_shots` = {n2c_avg16, n2c_avg4, n2n, n2s} x budgets {1700, 6800, 13600} shots at sigma 25 (36 runs). E3 scenes: avg16 100/400/800; avg4 340/1360/2720; n2n 850/3400/6800; n2s 1700/6800/13600.
- No ablation runs (no blind_frac, window, width, iteration-count or loss variants). No exploratory, debug or old result files were found; all 99 records appear final.

## Result files

- `results/runs.jsonl` (JSON lines, 99 lines, 99 unique `run` names). One record = one run scored on the 200 test images. Fields: `run` (`{method}_s{sigma}_n{scenes}_r{seed}`; non-learned `{method}_s{sigma}`), `method`, `sigma` (0-255 scale; float in learned rows, int in non-learned), `scenes`, `shots`, `seed` (0,1,2; 0 for non-learned), `psnr` (dB, mean of per-image PSNR), `ssim` (mean of per-image SSIM, 0-1), `n_test` (200 in all). Learned rows only: `iters` (6000 in all 90), `params` (1946947 in all 90), `train_s` (training wall-clock seconds, 122.6 to 307.4; machine-load dependent, GPU and parallelism not recorded).
- `results/per_image/<run>.npz` (99 files, names match the run pattern). Arrays `psnr` and `ssim`, float32, shape (200,), in test-set order (same index = same image across files). Checked with `scientistcrew peek`, which shows only the first 8 values; npz means were not compared with runs.jsonl.
- PSNR/SSIM computation: per image over all RGB values. Learned: PSNR on float output clamped to [0,1]; SSIM on the 8-bit rounded output. Non-learned: both on 8-bit rounded output. SSIM = skimage `structural_similarity(channel_axis=2, data_range=255)`, default window.
- `results/qual/cases.json`: keys `sigma`=50, `scenes`=1600, `seed`=0, `rule` (text), `cases` (3). Each case: `test_index`, `coco_file`, `percentile`, `psnr_diff` (n2n minus n2c, dB), `scores.{n2c,n2n,n2s,nlm,wavelet,noisy}.{psnr,ssim}`. Cases (not cross-checked against npz):

| percentile | test_index | coco_file | content (viewed) | n2n-n2c | PSNR n2c / n2n / n2s / nlm / wavelet / noisy |
|---|---|---|---|---|---|
| 10 | 98 | 000000451435.jpg | tennis court | -0.092 | 30.86 / 30.77 / 29.07 / 28.11 / 27.96 / 14.46 |
| 50 | 15 | 000000099053.jpg | bowl of noodles | -0.046 | 26.56 / 26.51 / 25.22 / 23.89 / 22.90 / 15.04 |
| 90 | 171 | 000000032861.jpg | person holding umbrella indoors | -0.019 | 27.79 / 27.77 / 26.42 / 25.49 / 24.06 / 15.49 |

- `results/qual/{015,098,171}_{clean,noisy,n2c,n2n,n2s,nlm,wavelet}.png`: 21 PNGs (+ cases.json = 22 files); 256x256 per pipeline; `noisy` is clipped to 8 bits. No avg4/avg16 outputs (not trained at sigma 50). `098_wavelet.png` shows visible block artifacts.
- Selection code: `experiments/select_cases.py` (stable argsort of n2n-n2c PSNR; index `round(p/100*199)`).

### Seed-mean PSNR in dB / SSIM **[hand]**

E1, 1600 scenes:

| method | sigma 15 | sigma 25 | sigma 50 |
|---|---|---|---|
| n2c | 32.646 / .906 | 30.129 / .856 | 27.369 / .778 |
| n2n | 32.684 / .907 | 30.303 / .862 | 27.331 / .775 |
| n2s | 29.241 / .831 | 28.059 / .794 | 25.844 / .706 |
| nlm | 30.923 / .856 | 28.212 / .780 | 24.809 / .650 |
| wavelet | 29.932 / .812 | 27.294 / .730 | 24.196 / .609 |
| noisy | 24.883 / .582 | 20.631 / .414 | 15.132 / .224 |

E2, sigma 25:

| method | 100 scenes | 400 | 1600 | 6400 |
|---|---|---|---|---|
| n2c | 30.238 / .860 | 30.346 / .863 | 30.129 / .856 | 30.231 / .860 |
| n2n | 30.062 / .854 | 30.311 / .862 | 30.303 / .862 | 30.251 / .861 |
| n2s | 28.021 / .793 | 28.012 / .793 | 28.059 / .794 | 28.046 / .793 |

E3, sigma 25:

| method | 1700 shots | 6800 | 13600 |
|---|---|---|---|
| n2c_avg16 | 30.265 / .861 | 30.296 / .861 | 30.292 / .861 |
| n2c_avg4 | 30.281 / .861 | 30.304 / .862 | 30.214 / .859 |
| n2n | 30.325 / .862 | 30.278 / .861 | 30.294 / .862 |
| n2s | 27.996 / .792 | 28.039 / .793 | 28.075 / .794 |

## Settings the paper may report

`experiments/config.json`:

| key | value | key | value |
|---|---|---|---|
| `width` | 32 | `iters` | 6000 |
| `batch` | 16 | `crop` | 128 (px) |
| `lr` | 0.0003 | `warmup` | 200 (iterations) |
| `blind_frac` | 0.02 | `clip` | 1.0 (grad norm) |
| `test_noise_seed` | 777 | `seeds` | [0,1,2] |
| `methods` | n2c, n2n, n2s | `e1_noise.sigmas` / `.scenes` | [15,25,50] / 1600 |
| `e2_scenes.sigma` / `.scenes` | 25 / [100,400,1600,6400] | `e3_shots.sigma` / `.shots` | 25 / [1700,6800,13600] |
| `e3_shots.strategies` | n2c_avg16, n2c_avg4, n2n, n2s | `qualitative` | sigma 50, scenes 1600, seed 0 |
| `cache`, `pred_cache` | external paths | | |

Set only in code:
- train.py: U-Net structure and LeakyReLU slope 0.1; LR formula `lr * min(1,(it+1)/warmup) * 0.5*(1+cos(pi*it/iters))`; 5x5 blind-spot window (`randint(-2, 3)`); scene RNG offset 20_000; test batch 20.
- classical.py: NLM and wavelet arguments (table above). The wavelet family and decomposition level are not set, so the scikit-image defaults apply (documented default wavelet is `db1`/Haar; library version not recorded). No parameter tuning is recorded for either classical method.
- prepare.py: image counts, size 256, draw seed 2026.
- run_all.py: job list; `--save-pred` for the qualitative setting; logs to `logs/` (directory absent).
- Not recorded anywhere: library versions (no requirements file), GPU model. `experiments/__pycache__` suggests Python 3.10. README says a rerun takes "about 7 GPU-hours" (README claim only).
- Paper setup (scientistcrew.toml): CVPR template, review mode, anonymous, 4-page limit, figure theme `harbor`.

## Existing figures or tables

- No plots, tables or figure scripts. Only image assets: the 21 PNGs in results/qual/.
- `paper/` holds only `cvpr.sty`, `ieeenat_fullname.bst` and `sources.py` (commented template, no recipes). No .tex or .bib yet.

## Gaps

### Brief claims checked against the data (all differences **[hand]**, seed means)

1. **"n2n matches n2c at sigma 15, 25, 50 within about 0.2 dB at 1600 scenes":** supported. n2n-n2c = +0.038, +0.175, -0.038 dB. Per seed: s15 +0.087/-0.001/+0.027; s25 +0.259/+0.205/+0.060; s50 -0.053/-0.077/+0.016. The sigma-25 value exceeds 0.2 in two seeds; n2c_s25_n1600_r0 (29.961, SSIM .851) is low against r1 30.165 and r2 30.260. Sigma 15 and 50 exist only at 1600 scenes.
2. **"Both beat NLM and wavelet by a wide margin":** supported. n2n minus NLM (the stronger classical method at all sigma): 1.76, 2.09, 2.52 dB; n2c minus NLM: 1.72, 1.92, 2.56 dB. The classical baselines are untuned; no BM3D run.
3. **"From 100 to 6400 scenes each stays within a fraction of a dB":** supported at sigma 25 only. Range of means: n2c 0.22, n2n 0.25, n2s 0.05 dB.
4. **"100 scenes train a denoiser as well as 6400":** n2c +0.007, n2s -0.025, but **n2n -0.188 dB** at 100 vs 6400 (per seed -0.141/-0.209/-0.214) and -0.25 vs 400 (-0.196/-0.293/-0.256). n2n is lower at 100 scenes in every seed. At 100 scenes n2n-n2c = -0.175 (-0.128/-0.169/-0.229); at 400 -0.035; at 6400 +0.020. Sigma 25 only.
5. **"Blind spot stays about 2 dB behind":** holds at sigma 25 (n2c-n2s at 100/400/1600/6400: 2.22, 2.33, 2.07, 2.19). At 1600 scenes the gap is **3.40 dB at sigma 15** and **1.53 dB at sigma 50**. A single "about 2 dB" is not valid across noise levels.
6. **"All >=2-shot strategies reach the same quality at every budget":** supported at sigma 25; the nine E3 two-or-more-shot means span 30.214 to 30.325 (0.11 dB, inside the brief's 0.2 dB tie rule; do not rank). Only three budgets (1700, 6800, 13600), not a continuous range.
7. **"Blind spot about 2 dB lower at every budget":** the gap to the two-or-more-shot means is 2.14 to 2.33 dB.
8. **"n2n with 100 scenes (200 shots) beats n2s with 13600 shots":** supported, +1.99 dB (per seed +2.06/+1.90/+2.00). It combines an E2 run with an E3 run; sigma 25 only.
9. **"At sigma 15 and 25 blind spot is no better than NLM; at 50 it beats both":** PSNR n2s-NLM: **-1.68** (sigma 15; also -0.69 below wavelet, so worse than both), -0.15 (sigma 25, per seed -0.19/-0.02/-0.25; +0.76 over wavelet), +1.04 (sigma 50; +1.65 over wavelet). **SSIM disagrees at sigma 25:** n2s .794 > NLM .780. At sigma 15 n2s SSIM .831 is below NLM .856 but above wavelet .812. State this claim for PSNR only, or report the disagreement.
10. **"Blind-spot gap grows as noise falls":** supported at the three levels, 1600 scenes: n2c-n2s = 1.53 (50), 2.07 (25), 3.40 (15).
11. **Title / "the cheapest route is a second shot of a few scenes":** no runs below 100 scenes, so the minimum is not located. Cost is counted only in shots (scene setup, alignment and motion are not modeled). The scene and budget evidence is sigma 25 only.

### Missing evidence and limits

- No real camera noise (brief: name as next step).
- One model size and one training length; no learning curves, training logs or convergence check. The flat scene curve cannot be generalized beyond this (brief says the same).
- Blind-spot results describe this one implementation (2% masking, 5x5 neighbor replacement, unmasked inference); no other blind-spot variant was run. No DnCNN run, although the brief lists DnCNN as must-cite.
- No n2c_avg runs at sigma 15 or 50. No E3 run of n2c (by config design).
- All learned settings have 3 seeds; non-learned have 1 (deterministic given the fixed test noise). No seed is missing.
- Seed-to-seed range reaches 0.39 dB (n2c_avg4_s25_n2720: 30.238 / 30.394 / 30.009; r2 is low, SSIM .851), 0.30 dB for n2c_s25_n1600 and 0.26 dB for n2c_s15_n1600. With 3 seeds, sub-0.2 dB differences are not resolvable across seeds. Paired tests over the 200 images (per_image npz) measure image variation, not training-seed variation.

### Implementation facts that qualify the comparison (state in setup)

- n2n sees both noisy shots as inputs (random swap); n2c, n2c_avgK and n2s see only shot 0 as input.
- n2c_avgK targets are simulated by a single Gaussian draw with std sigma/sqrt(K) (brief: "averaged from 4 / 16 further shots").
- E3 compares methods at different scene counts, hence different scene subsets.
- PSNR is computed on float outputs for learned methods and 8-bit outputs for non-learned ones.
- Brief omits: lr 3e-4, 200-iteration warmup, clip value 1.0, per-batch crop/flip. "2% of pixels" is a per-pixel probability.
- File times: non-learned npz written 19:20-19:21; experiments/config.json and train.py last modified 21:25; learned npz from 21:28 to about 22:08 (Nov 28). No file records the config version used by each run.
