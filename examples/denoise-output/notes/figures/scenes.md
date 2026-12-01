# Figure `scenes`

Files: `paper/figures/scenes.py` writes `paper/figures/scenes.pdf`, `.png` and `.layout.json`. Column width, one panel.

## Caption

Test-set PSNR against the number of training scenes (log axis) at noise level 25. Lines join 3-seed means and bars are +/-1 sample standard deviation over the seeds; hollow squares are blind-spot runs from the shot-budget experiment, and the vertical axis does not start at zero. More scenes do not close the blind-spot deficit: the blind spot spans 0.08 dB from 100 to 13,600 scenes and stays 2.07 to 2.33 dB below clean-target training at the four scene counts both were run (arrow), while Noise2Noise is 0.25 dB lower at 100 scenes than at 400 and the clean target shows no consistent trend.

## How to read it

- Clean target: reference colour, dashed line, open circles. Noise2Noise: "ours" accent, solid line, filled circles. Blind spot: partner colour, solid line, filled squares (scene-count runs) and larger hollow squares (shot-budget runs), joined in scene order.
- The double-headed arrow sits between 400 and 1,600 scenes and ends on the straight segments joining the measured means. Its label (2.1 to 2.3 dB) is the range over the four measured scene counts, not the length at that position.
- The note under the blind-spot line gives the max minus min of its seed means over all its scene counts.
- The small note at the Noise2Noise point at 100 scenes compares it with Noise2Noise at 400 scenes.

## Values shown (PSNR in dB, mean and sample standard deviation over 3 seeds)

| Training scenes | Clean target | Noise2Noise | Blind spot |
|---|---|---|---|
| 100 | 30.24 (0.04) | 30.06 (0.02) | 28.02 (0.07) |
| 400 | 30.35 (0.03) | 30.31 (0.05) | 28.01 (0.06) |
| 1,600 | 30.13 (0.15) | 30.30 (0.08) | 28.06 (0.12) |
| 1,700 (budget run) | not run | not plotted | 28.00 (0.04) |
| 6,400 | 30.23 (0.12) | 30.25 (0.04) | 28.05 (0.09) |
| 6,800 (budget run) | not run | not plotted | 28.04 (0.06) |
| 13,600 (budget run) | not run | not plotted | 28.07 (0.08) |

"Not plotted": the Noise2Noise shot-budget runs belong to the teaser and are left out here on purpose.

Recipe keys: means `psnr_{n2c,n2n,n2s}_s25_n{100,400,1600,6400}` and `psnr_n2s_b{1700,6800,13600}`; standard deviations the matching `psnrstd_*`.

## Numbers in the annotations and caption

| Printed | Recipe key | Recipe value |
|---|---|---|
| noise level 25 | `sigma_mid` | 25 |
| 3 seeds | `n_seeds` | 3 |
| 100 scenes | `scenes_min` | 100 |
| 400 scenes | `scenes_second` | 400 |
| 1,600 scenes | `scenes_e1` | 1600 |
| 6,400 scenes | `scenes_max` | 6400 |
| 13,600 scenes | `scenes_n2s_b13600` | 13600 |
| 2.07 (figure: 2.1) | `gap_n2c_n2s_scenes_min` | 2.0699 |
| 2.33 (figure: 2.3) | `gap_n2c_n2s_scenes_max` | 2.3338 |
| 0.08 | `range_allscenes_n2s` | 0.0790 |
| 136× | `scene_ratio_n2s_all` | 136 |
| 0.25 lower | `diff_scenes100_400_n2n` | -0.2485 (signed; the figure and caption print the magnitude with "below" / "lower") |

Claims used: `blind_flat_in_scenes`, `blind_trails_every_setting`, `n2n_penalty_at_100_scenes`, `clean_scene_curve_no_clear_trend` (weak) in `.scientistcrew/ledger.md`.
