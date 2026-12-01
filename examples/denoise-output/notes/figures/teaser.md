# Figure `teaser`

Files: `paper/figures/teaser.py` writes `paper/figures/teaser.pdf`, `.png` and `.layout.json`. Column width, 2.92 in high, two stacked panels.

## Caption

Noise2Noise and a basic masked-pixel blind spot at noise level 25: (a) one U-Net learns from second shots or masked single shots (schematic), and (b) test PSNR (3-seed means with one standard deviation, truncated axis) of pooled scene-count and shot-budget runs, with simulated averaged targets offset sideways and the clean target omitted. Noise2Noise on 100 scenes leads the blind spot on 13,600 scenes by 1.99 dB; multi-shot strategies are not ranked (all pairs are equivalent only at 1,700 shots).

## What it shows and how to read it

- Message: at noise level 25, Noise2Noise on 100 scenes is 1.99 dB above this blind-spot model trained on 13,600 scenes. Multi-shot strategies are not ranked.
- Panel (a), "Camera shots": the two training sets of the headline comparison, each with its scenes, shots per scene and total shots, feeding one card labelled "Same U-Net". A short stack of paired frames (the front pair tied by a bracket) stands for few scenes with two shots each. A deep stack of single frames with masked pixels stands for many scenes with one shot each. The arrow labels are "Second shot" and "Masked pixels". A small tag gives the noise level.
- Panel (b): mean PSNR over 3 seeds, with bars of one sample standard deviation, against training camera shots on a log axis. The runs that vary the scene count and the shot budget are pooled. Rings mark the two compared points, and the bracket between their levels is labelled "+1.99 dB" and "100 vs. 13,600 scenes". The brace over the three shot budgets reads "Multi-shot means span 0.11 dB: unranked". The dashed gray line is non-local means.
- Noise2Noise: "ours" accent, filled circles, solid line. Blind spot: partner colour, filled squares, solid line. 4-shot and 16-shot averages: other-baseline colours, hollow triangles and diamonds, at the three budgets only, not joined, and offset sideways (4-shot to the left, drawn at 0.76 times the budget; 16-shot to the right, at 1.19 times). The offsets are for legibility only and are not shot counts.
- The legend sits below the axes and gives camera shots per training scene, input shot included.
- The PSNR axis runs from about 27.7 to 30.9 dB and does not start at zero.
- No image thumbnails: all frames are vector drawings.

## Values shown (PSNR in dB, mean and sample standard deviation over 3 seeds)

| Training camera shots | Noise2Noise | Blind spot | 4-shot average | 16-shot average |
|---|---|---|---|---|
| 100 | not run | 28.02 (0.07) | not run | not run |
| 200 | 30.06 (0.02) | not run | not run | not run |
| 400 | not run | 28.01 (0.06) | not run | not run |
| 800 | 30.31 (0.05) | not run | not run | not run |
| 1,600 | not run | 28.06 (0.12) | not run | not run |
| 1,700 (budget) | 30.33 (0.05) | 28.00 (0.04) | 30.28 (0.01) | 30.27 (0.04) |
| 3,200 | 30.30 (0.08) | not run | not run | not run |
| 6,400 | not run | 28.05 (0.09) | not run | not run |
| 6,800 (budget) | 30.28 (0.10) | 28.04 (0.06) | 30.30 (0.04) | 30.30 (0.02) |
| 12,800 | 30.25 (0.04) | not run | not run | not run |
| 13,600 (budget) | 30.29 (0.07) | 28.07 (0.08) | 30.21 (0.19) | 30.29 (0.01) |

Non-local means (no training): 28.21.

Recipe keys: means `psnr_{n2n,n2s}_s25_n{100,400,1600,6400}`, `psnr_{n2n,n2s}_b{1700,6800,13600}`, `psnr_n2c_avg{4,16}_b{1700,6800,13600}` and `psnr_nlm_s25`; standard deviations the matching `psnrstd_*`. Shot positions of the scene-count runs are scenes times shots per scene.

## Numbers in the figure and caption

| Printed | Recipe key | Recipe value |
|---|---|---|
| noise level 25 | `sigma_mid` | 25 |
| 100 scenes | `scenes_min` | 100 |
| 2 shots each, (2/scene) | `shots_per_scene_n2n` | 2 |
| 200 shots | `shots_n2n_n100` | 200 |
| 13,600 scenes | `scenes_n2s_b13600` | 13600 |
| 1 shot each, (1/scene) | `shots_per_scene_n2s` | 1 |
| 13,600 shots | `budget_high` | 13600 |
| +1.99 dB | `diff_n2n100_n2s13600` | 1.9878 |
| span 0.11 dB | `budget_multi_span` | 0.1116 |
| 4-shot, 16-shot | `avg_k_small`, `avg_k_large` | 4, 16 |
| (5/scene), (17/scene) | `shots_per_scene_avg4`, `shots_per_scene_avg16` | 5, 17 |
| 3 seeds (caption) | `n_seeds` | 3 |
| 1,700 shots (caption) | `budget_low` | 1700 |
| PSNR axis, about 27.7 to 30.9 dB (this note) | axis setting in the script, not a result | 27.72, 30.90 |

Claims used: `second_shot_beats_more_scenes`, `multi_shot_means_within_tie_band`, `multi_shot_equivalent_at_1700` in `.scientistcrew/ledger.md`.
