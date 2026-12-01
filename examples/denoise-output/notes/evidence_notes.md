# Evidence notes (for the outliner)

All values come from recipes in `paper/sources.py` (keys in backticks; rounded here). `scientistcrew numbers`: every recipe returns a value. No significance tests yet (statistician). PSNR differences are first minus second, in dB, seed means unless marked "same seed".

## Bottom line

The data carries this story, and no wider one:

1. At 1600 scenes, Noise2Noise (n2n) ties clean-target training (n2c) at sigma 15, 25, 50.
2. At sigma 25, the blind spot (n2s) is about 2.0 to 2.3 dB behind n2c and n2n at every scene count and budget tried. More scenes do not close the gap; changing to a two-shot method does.
3. At sigma 25 and budgets of 1700 shots or more, 2, 5 or 17 shots per scene give the same quality.
4. Few scenes are **not free** for n2n: 100 scenes cost it about 0.2 to 0.25 dB.

## What is supported

| finding | keys | scope |
|---|---|---|
| n2n minus n2c: +0.04, +0.17, -0.04 at sigma 15/25/50; largest absolute 0.17 | `diff_n2n_n2c_s15/25/50`, `maxabsdiff_n2n_n2c_n1600` | 1600 scenes; same seed -0.08 to +0.26 (`seeddiff_n2n_n2c_n1600_min/max`) |
| n2c and n2n lead the better classical method by 1.72 to 2.56 | `margin_pair_classical_min/max` | 1600 scenes; classical untuned, true sigma |
| n2n at 400/1600/6400 scenes spans 0.06 | `range_scenes_n2n_from400` | sigma 25 |
| n2s spans 0.08 over 100 to 13600 scenes (136x) | `range_allscenes_n2s`, `scene_ratio_n2s_all` | sigma 25; pools scene and budget runs |
| n2c minus n2s: 2.07 to 2.33 over 100 to 6400 scenes | `gap_n2c_n2s_scenes_min/max` | sigma 25 |
| nine n2n/avg4/avg16 budget settings span 0.11 (SSIM 0.004) | `budget_multi_span`, `budget_multi_ssim_span` | sigma 25, 1700/6800/13600 shots |
| those strategies lead n2s at equal budget by 2.14 to 2.33 | `gap_budget_blind_min/max` | sigma 25 |
| n2n with 200 shots beats n2s with 13600 by 1.99 (same seed at least 1.90), 68x fewer shots | `diff_n2n100_n2s13600`, `seeddiff_n2n100_n2s13600_min`, `shotratio_n2s13600_n2n100` | sigma 25 |
| n2c minus n2s: 3.40, 2.07, 1.53 at sigma 15/25/50 | `gap_n2c_n2s_s15/25/50` | 1600 scenes, PSNR only |

## Claims in brief.md, one by one

Verdicts: SUPPORTED, NARROWER (print only the narrower form), CONTRADICTED.

### Title and summary paragraph

| claim | verdict | why / what to write instead |
|---|---|---|
| Title: "A second shot beats more scenes" | NARROWER | True at sigma 25: n2n over n2s is about 2 dB, while n2s gains at most 0.08 from more scenes. It compares two methods (n2n vs one blind-spot implementation), not an isolated "extra shot". Scene counts were varied at sigma 25 only. |
| Same U-Net, loss and schedule; costs counted in shots | NARROWER | Same network and schedule; n2s uses masked L2. n2c's clean target has no shot cost (`shots_per_scene_n2c` counts the input only), so keep n2c off any shot axis. |
| "Two noisy shots are as good as a clean target at every noise level" | NARROWER | At 1600 scenes. At 100 scenes (sigma 25) n2n is 0.18 below n2c (`diff_n2n_n2c_s25_n100`), in every seed (-0.23 to -0.13). At 400 and 6400 they tie (-0.03, +0.02). |
| "100 scenes train a denoiser as well as 6,400" | **CONTRADICTED for n2n** | n2n: 100 minus 6400 = -0.19 (`diff_scenes100_6400_n2n`; same seed -0.21 to -0.14); 100 minus 400 = -0.25 (`diff_scenes100_400_n2n`; -0.29 to -0.20). Holds for n2c (+0.01) and n2s (-0.02). 100 scenes is also below every other n2n setting at sigma 25 in each seed (hand check of runs.jsonl). Do not hide this under the 0.2 dB tie rule, which the brief states for comparing two-shot strategies. |
| Blind spot "about 2 dB behind however many scenes" | NARROWER | Sigma 25 only. The gap is 3.4 at sigma 15 and 1.5 at sigma 50. |
| "Cheapest route is a second shot of a few scenes, not more scenes and not clean targets" | NARROWER, close to unsupported as worded | (a) "Few" has a price: see the 100-scene deficit. (b) Nothing below 100 scenes; the minimum is not located. (c) At every equal budget tested, averaged targets **tie** n2n, so n2n is not shown cheaper than averaged "clean" targets at 1700 shots or more. (d) Below 1700 shots only n2n was run among multi-shot strategies. At 100 scenes, n2n uses 200 shots and is 0.20 below avg16 with 1700 shots (`diff_n2n_avg16_n100`): a trade, not an equal-budget win. |

### "What we want to claim"

| claim | verdict | detail |
|---|---|---|
| n2n matches n2c within about 0.2 dB at sigma 15/25/50, 1600 scenes | SUPPORTED | One seed at sigma 25 reaches +0.26. Do not say n2n beats n2c at sigma 25: n2c at 1600 scenes is low compared with its own 400-scene result (30.13 vs 30.35). |
| Both beat NLM and wavelet by a wide margin | SUPPORTED | At least 1.72 dB. No BM3D, no tuning, no DnCNN run. |
| 100 to 6400 scenes: each method stays within a fraction of a dB | SUPPORTED literally, sigma 25 | Ranges: n2c 0.22, n2n 0.25, n2s 0.05 (`range_scenes_*`). |
| "More scenes do not help" | **CONTRADICTED for n2n from 100 to 400** | Write: "beyond 400 scenes, more scenes change n2n by at most 0.06 dB". n2c's 0.22 range is not monotone (dip at 1600). |
| All strategies with 2+ shots reach the same quality at every budget | SUPPORTED, sigma 25, three budgets | Per-budget spans 0.06, 0.03, 0.08; single seeds differ by up to 0.29 (`seeddiff_budget_multi_absmax`). Do not rank. Caveat: every strategy is flat across budgets (`range_budget_*` all below 0.1), so these budgets sit on a plateau and cannot separate the strategies. Strategy and scene count change together. |
| Blind spot about 2 dB lower at every budget | SUPPORTED, sigma 25 | 2.14 to 2.33. |
| n2n 100 scenes (200 shots) beats n2s on 13600 shots | SUPPORTED, sigma 25 | +1.99 dB, SSIM +0.060. Joins runs from two experiments (same test set). |
| Blind-spot gap grows as noise falls | NARROWER: PSNR only | SSIM gap is not monotone: 0.075, 0.062, 0.072 at sigma 15/25/50 (`gapssim_n2c_n2s_*`). Three noise levels, 1600 scenes. |
| At sigma 15 and 25 blind spot is no better than NLM | NARROWER: PSNR only; **SSIM contradicts at sigma 25** | PSNR n2s minus NLM: -1.68, -0.15 (same-seed range -0.25 to -0.02). SSIM at 25: n2s above NLM by 0.015 (`diffssim_n2s_nlm_s25`). At 15, PSNR puts n2s below wavelet too (-0.69) but SSIM puts it above (+0.019). At 25 n2s beats wavelet (+0.76). |
| At sigma 50 blind spot beats both classical methods | SUPPORTED | +1.04 over NLM, +1.65 over wavelet; SSIM agrees. |

### Setup facts, qualitative request, cautions

| item | verdict | correction |
|---|---|---|
| Data, noise levels, U-Net size, iterations, batch, crop, 3 seeds, fixed shots and test noise | SUPPORTED by code/config | Also state: lr 3e-4, 200-iteration warmup, clip 1.0, crop and flip drawn once per batch. At 13600 scenes the seed cannot change the scene set. |
| Targets "averaged from 4 / 16 further shots" | NARROWER wording | Code draws one Gaussian target with std sigma/sqrt(K). Same distribution as a K-shot mean for this synthetic noise; say it is simulated. |
| "2% of pixels replaced by a random neighbor in 5 x 5" | NARROWER wording | Each pixel masked with probability 0.02; centre offset excluded; offsets clamped at borders (an edge pixel can map to itself). Test input is unmasked. n2n also swaps input and target, so it sees both shots as inputs. |
| 10th-percentile case is "where noisy targets fall furthest behind" | NARROWER | It is the 10th percentile, not the worst image. Gap is only -0.09 dB (`qual_diff_p10`); all three cases are slightly negative, likely invisible. Sigma 50, seed 0. |
| Synthetic noise only; flat curve is specific to this model and training length; sub-0.2 dB two-shot differences are ties | Keep all three | No real-noise data, one model size, one training length, no convergence check. The plateau may reflect model or training length rather than data. |

## Limits that bind any wording

- Scene-count and budget evidence: sigma 25 only. avg4/avg16 exist only at sigma 25.
- "Blind spot" means this one untuned implementation (one mask rate, one window, no ablation). No ablation runs exist at all.
- 3 seeds; largest seed std 0.19, largest seed range 0.39 (`psnrstd_learned_max`, `psnrrange_learned_max`).
- PSNR is on clamped float output for learned methods and 8-bit output for classical ones; the margins quoted against classical methods are far larger than that rounding is likely to matter (not measured).
- Training time (`train_s`) depends on machine load and has no recipe; do not report it.
- Per-image files (`results/per_image/*.npz`): `load` cannot read them (UnicodeDecodeError), so no recipe uses per-image data, and `qual_*` values come from cases.json, not cross-checked against the npz files.

## For the statistician

Per-seed values, seed order 0,1,2: `_psnrs(method, sigma, scenes)`, `_ssims(...)`, `_psnrs_budget(method, shots)`, `_ssims_budget(...)`, `_paired(a, b, sigma, scenes)`; nlm, wavelet, noisy have one value (scenes=0). Same seed and scene count share scenes and shot-0 noise across methods. Across scene counts (including strategies at one budget) the seed is shared but the scene subset differs.
