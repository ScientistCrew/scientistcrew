# Numbers the paper may print

Each row is a recipe in paper/sources.py. Print a number with its key right after it, e.g. `81.8\%\src{acc}`; choose the precision in the text; the checker rounds the recipe's value to that precision. Values below are unrounded.

| key | value | what it is | files read |
|---|---|---|---|
| `avg_k_large` | 16 | K of the larger averaged-target strategy (n2c_avg16) | experiments/config.json |
| `avg_k_small` | 4 | K of the smaller averaged-target strategy (n2c_avg4): shots whose average the target noise level corresponds to | experiments/config.json |
| `batch_size` | 16 | training batch size (config batch) | experiments/config.json |
| `blind_frac_pct` | 2 | blind spot: percent probability that a pixel is masked (config blind_frac times 100) | experiments/config.json |
| `blind_window` | 5 | blind spot: side length in pixels of the square neighbor window used for replacement (train.py randint range) | experiments/train.py |
| `budget_high` | 13600 | largest camera-shot budget in the shot-budget experiment | experiments/config.json |
| `budget_low` | 1700 | smallest camera-shot budget in the shot-budget experiment | experiments/config.json |
| `budget_mid` | 6800 | middle camera-shot budget in the shot-budget experiment | experiments/config.json |
| `budget_multi_psnr_max` | 30.3253 | highest 3-seed mean PSNR (dB) among the 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25 | experiments/config.json, results/runs.jsonl |
| `budget_multi_psnr_min` | 30.2136 | lowest 3-seed mean PSNR (dB) among the 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25 | experiments/config.json, results/runs.jsonl |
| `budget_multi_span` | 0.111631 | max minus min 3-seed mean PSNR (dB) over all 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25 | experiments/config.json, results/runs.jsonl |
| `budget_multi_span_b13600` | 0.0807972 | max minus min 3-seed mean PSNR (dB) among n2n, avg4, avg16 at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `budget_multi_span_b1700` | 0.0598691 | max minus min 3-seed mean PSNR (dB) among n2n, avg4, avg16 at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `budget_multi_span_b6800` | 0.0262616 | max minus min 3-seed mean PSNR (dB) among n2n, avg4, avg16 at 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `budget_multi_ssim_span` | 0.00359656 | max minus min 3-seed mean SSIM over all 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_avg16_b1700_b13600` | 0.0598647 | 95% t-interval, high end, paired by seed: 16-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_avg4_b1700_b13600` | 0.532248 | 95% t-interval, high end, paired by seed: 4-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b13600_avg16_n2s` | 2.40366 | 95% t-interval, high end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b13600_avg4_avg16` | 0.399185 | 95% t-interval, high end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b13600_avg4_n2s` | 2.50639 | 95% t-interval, high end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b13600_n2n_avg16` | 0.157241 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b13600_n2n_avg4` | 0.526011 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b13600_n2n_n2s` | 2.2989 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b1700_avg16_n2s` | 2.29641 | 95% t-interval, high end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b1700_avg4_avg16` | 0.120893 | 95% t-interval, high end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b1700_avg4_n2s` | 2.37791 | 95% t-interval, high end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b1700_n2n_avg16` | 0.233807 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b1700_n2n_avg4` | 0.147341 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b1700_n2n_n2s` | 2.50457 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b6800_avg16_n2s` | 2.36952 | 95% t-interval, high end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b6800_avg4_avg16` | 0.106936 | 95% t-interval, high end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b6800_avg4_n2s` | 2.33334 | 95% t-interval, high end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b6800_n2n_avg16` | 0.265675 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b6800_n2n_avg4` | 0.167929 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_b6800_n2n_n2s` | 2.48153 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_gap_s15_s50` | 2.10591 | 95% t-interval, high end, paired by seed: n2c-minus-n2s PSNR gap (dB) at sigma 15 minus at sigma 50 | experiments/config.json, results/runs.jsonl |
| `cihi_n2c_sc100_sc400` | -0.0372265 | 95% t-interval, high end, paired by seed: n2c PSNR (dB) at 100 minus at 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2c_sc100_sc6400` | 0.33579 | 95% t-interval, high end, paired by seed: n2c PSNR (dB) at 100 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n100_avg16b1700` | -0.0670764 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes minus 16-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n100_avg4b1700` | -0.186955 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes minus 4-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n100_n2nb1700` | -0.176623 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes minus n2n at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n100_n2s13600` | 2.18538 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes (200 shots) minus n2s 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n400_avg16b1700` | 0.135403 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n 400 scenes minus 16-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n400_avg4b1700` | 0.135778 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n 400 scenes minus 4-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n400_n2nb1700` | 0.0943303 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n 400 scenes minus n2n at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n_b1700_b13600` | 0.200272 | 95% t-interval, high end, paired by seed: n2n PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n_sc100_sc1600` | -0.0408489 | 95% t-interval, high end, paired by seed: n2n PSNR (dB) at 100 minus at 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n_sc100_sc400` | -0.126898 | 95% t-interval, high end, paired by seed: n2n PSNR (dB) at 100 minus at 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n_sc100_sc6400` | -0.0873361 | 95% t-interval, high end, paired by seed: n2n PSNR (dB) at 100 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2n_sc400_sc6400` | 0.114013 | 95% t-interval, high end, paired by seed: n2n PSNR (dB) at 400 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2s_b1700_b13600` | 0.11265 | 95% t-interval, high end, paired by seed: n2s PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2s_sc100_sc13600` | 0.122686 | 95% t-interval, high end, paired by seed: n2s PSNR (dB) at 100 minus at 13600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_n2s_sc100_sc6400` | 0.177672 | 95% t-interval, high end, paired by seed: n2s PSNR (dB) at 100 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_s15_n2c_n2s` | 3.49378 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s15_n2c_nlm` | 2.05498 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s15_n2n_n2c` | 0.149613 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s15_n2n_n2s` | 3.46702 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s15_n2n_nlm` | 1.99653 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s15_n2s_nlm` | -1.42204 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s25_n2c_n2s` | 2.55833 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s25_n2c_nlm` | 2.2967 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s25_n2n_n2c` | 0.430548 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s25_n2n_n2s` | 2.48506 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s25_n2n_nlm` | 2.28188 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s25_n2s_nlm` | 0.138746 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s25_n2s_nlm_ssim` | 0.0259268 | 95% t-interval, high end over 3 seeds: SSIM n2s minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s50_n2c_n2s` | 1.67018 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s50_n2c_nlm` | 2.635 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s50_n2n_n2c` | 0.0817417 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s50_n2n_n2s` | 1.6136 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s50_n2n_nlm` | 2.58436 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_s50_n2s_nlm` | 1.12376 | 95% t-interval, high end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc100_n2c_avg16` | 0.0154382 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc100_n2c_n2s` | 2.46674 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc100_n2n_n2c` | -0.0493137 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc100_n2n_n2s` | 2.18424 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc400_n2c_avg16` | 0.0906573 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc400_n2c_n2s` | 2.49052 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc400_n2n_avg16` | 0.107912 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, same 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cihi_sc400_n2n_n2c` | 0.0187049 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc400_n2n_n2s` | 2.44283 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc6400_n2c_n2s` | 2.33288 | 95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc6400_n2n_n2c` | 0.280803 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_sc6400_n2n_n2s` | 2.34262 | 95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `cihi_slope_scene_n2c` | 0.0342909 | 95% t-interval, high end of the PSNR slope (dB per doubling), n2c, sigma 25, 100 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `cihi_slope_scene_n2n` | 0.0473499 | 95% t-interval, high end of the PSNR slope (dB per doubling), n2n, sigma 25, 100 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `cihi_slope_scene_n2n_from400` | -0.00157125 | 95% t-interval, high end of the PSNR slope (dB per doubling), n2n, sigma 25, 400 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `cihi_slope_scene_n2s` | 0.0421578 | 95% t-interval, high end of the PSNR slope (dB per doubling), n2s, sigma 25, 100 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `cilo_avg16_b1700_b13600` | -0.112394 | 95% t-interval, low end, paired by seed: 16-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_avg4_b1700_b13600` | -0.397805 | 95% t-interval, low end, paired by seed: 4-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b13600_avg16_n2s` | 2.03055 | 95% t-interval, low end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b13600_avg4_avg16` | -0.555239 | 95% t-interval, low end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b13600_avg4_n2s` | 1.77177 | 95% t-interval, low end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b13600_n2n_avg16` | -0.151701 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b13600_n2n_avg4` | -0.364416 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b13600_n2n_n2s` | 2.14086 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b1700_avg16_n2s` | 2.24318 | 95% t-interval, low end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b1700_avg4_avg16` | -0.0899745 | 95% t-interval, low end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b1700_avg4_n2s` | 2.1926 | 95% t-interval, low end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b1700_n2n_avg16` | -0.114069 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b1700_n2n_avg4` | -0.0585207 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b1700_n2n_n2s` | 2.15476 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b6800_avg16_n2s` | 2.14496 | 95% t-interval, low end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b6800_avg4_avg16` | -0.0917203 | 95% t-interval, low end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b6800_avg4_n2s` | 2.19634 | 95% t-interval, low end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b6800_n2n_avg16` | -0.302982 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b6800_n2n_avg4` | -0.220452 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_b6800_n2n_n2s` | 1.99563 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_gap_s15_s50` | 1.65299 | 95% t-interval, low end, paired by seed: n2c-minus-n2s PSNR gap (dB) at sigma 15 minus at sigma 50 | experiments/config.json, results/runs.jsonl |
| `cilo_n2c_sc100_sc400` | -0.178292 | 95% t-interval, low end, paired by seed: n2c PSNR (dB) at 100 minus at 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2c_sc100_sc6400` | -0.322643 | 95% t-interval, low end, paired by seed: n2c PSNR (dB) at 100 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n100_avg16b1700` | -0.338919 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes minus 16-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n100_avg4b1700` | -0.249959 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes minus 4-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n100_n2nb1700` | -0.349111 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes minus n2n at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n100_n2s13600` | 1.79031 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes (200 shots) minus n2s 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n400_avg16b1700` | -0.0444481 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n 400 scenes minus 16-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n400_avg4b1700` | -0.0757407 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n 400 scenes minus 4-shot-average at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n400_n2nb1700` | -0.123113 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n 400 scenes minus n2n at 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n_b1700_b13600` | -0.138604 | 95% t-interval, low end, paired by seed: n2n PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n_sc100_sc1600` | -0.440916 | 95% t-interval, low end, paired by seed: n2n PSNR (dB) at 100 minus at 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n_sc100_sc400` | -0.370053 | 95% t-interval, low end, paired by seed: n2n PSNR (dB) at 100 minus at 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n_sc100_sc6400` | -0.289317 | 95% t-interval, low end, paired by seed: n2n PSNR (dB) at 100 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2n_sc400_sc6400` | 0.006285 | 95% t-interval, low end, paired by seed: n2n PSNR (dB) at 400 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2s_b1700_b13600` | -0.270562 | 95% t-interval, low end, paired by seed: n2s PSNR (dB) at 1700 minus at 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2s_sc100_sc13600` | -0.230332 | 95% t-interval, low end, paired by seed: n2s PSNR (dB) at 100 minus at 13600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_n2s_sc100_sc6400` | -0.22751 | 95% t-interval, low end, paired by seed: n2s PSNR (dB) at 100 minus at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_s15_n2c_n2s` | 3.31529 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s15_n2c_nlm` | 1.39107 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s15_n2n_n2c` | -0.0739245 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s15_n2n_n2s` | 3.41774 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s15_n2n_nlm` | 1.52522 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s15_n2s_nlm` | -1.94098 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s25_n2c_n2s` | 1.58145 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s25_n2c_nlm` | 1.53641 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s25_n2n_n2c` | -0.0811408 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s25_n2n_n2s` | 2.00413 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s25_n2n_nlm` | 1.90064 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s25_n2s_nlm` | -0.445419 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s25_n2s_nlm_ssim` | 0.00310782 | 95% t-interval, low end over 3 seeds: SSIM n2s minus non-local means (single score), sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s50_n2c_n2s` | 1.38 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s50_n2c_nlm` | 2.48553 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s50_n2n_n2c` | -0.15775 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s50_n2n_n2s` | 1.36057 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s50_n2n_nlm` | 2.46017 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_s50_n2s_nlm` | 0.946589 | 95% t-interval, low end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc100_n2c_avg16` | -0.0707361 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc100_n2c_n2s` | 1.96729 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc100_n2n_n2c` | -0.301384 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc100_n2n_n2s` | 1.89909 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc400_n2c_avg16` | 0.00743505 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc400_n2c_n2s` | 2.17705 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc400_n2n_avg16` | -0.0790857 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, same 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `cilo_sc400_n2n_n2c` | -0.0879709 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc400_n2n_n2s` | 2.15548 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc6400_n2c_n2s` | 2.03816 | 95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc6400_n2n_n2c` | -0.241701 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_sc6400_n2n_n2s` | 2.06753 | 95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `cilo_slope_scene_n2c` | -0.0579559 | 95% t-interval, low end of the PSNR slope (dB per doubling), n2c, sigma 25, 100 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `cilo_slope_scene_n2n` | 0.0083887 | 95% t-interval, low end of the PSNR slope (dB per doubling), n2n, sigma 25, 100 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `cilo_slope_scene_n2n_from400` | -0.0285032 | 95% t-interval, low end of the PSNR slope (dB per doubling), n2n, sigma 25, 400 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `cilo_slope_scene_n2s` | -0.0299855 | 95% t-interval, low end of the PSNR slope (dB per doubling), n2s, sigma 25, 100 to 6400 scenes, 3 seeds | experiments/config.json, results/runs.jsonl |
| `crop_size` | 128 | side length in pixels of the training crops (config crop) | experiments/config.json |
| `deficit_n2n_avg16_n100` | 0.202998 | how much lower (PSNR dB, positive) Noise2Noise is than the 16-shot average, both on 100 scenes, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `deficit_n2s_nlm_s25` | 0.153336 | how much lower (PSNR dB, positive) the blind spot (1600 scenes, 3-seed mean) is than non-local means, sigma 25 | experiments/config.json, results/runs.jsonl |
| `diff_n2c_nlm_s15` | 1.72303 | PSNR (dB) clean target (1600 scenes, 3-seed mean) minus non-local means, sigma 15 | experiments/config.json, results/runs.jsonl |
| `diff_n2c_nlm_s25` | 1.91656 | PSNR (dB) clean target (1600 scenes, 3-seed mean) minus non-local means, sigma 25 | experiments/config.json, results/runs.jsonl |
| `diff_n2c_nlm_s50` | 2.56026 | PSNR (dB) clean target (1600 scenes, 3-seed mean) minus non-local means, sigma 50 | experiments/config.json, results/runs.jsonl |
| `diff_n2n100_n2s13600` | 1.98784 | PSNR (dB) Noise2Noise with 100 scenes (200 shots) minus blind spot with 13600 scenes (13600 shots), sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg16_b13600` | 0.00277011 | PSNR (dB) Noise2Noise minus 16-shot-average target, 13600 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg16_b1700` | 0.0598691 | PSNR (dB) Noise2Noise minus 16-shot-average target, 1700 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg16_b6800` | -0.0186539 | PSNR (dB) Noise2Noise minus 16-shot-average target, 6800 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg16_n100` | -0.202998 | PSNR (dB) Noise2Noise (200 shots) minus 16-shot-average target (1700 shots), both with 100 scenes, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg16_n400` | 0.0144132 | PSNR (dB) Noise2Noise (800 shots) minus 16-shot-average target (6800 shots), both with 400 scenes, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg4_b13600` | 0.0807972 | PSNR (dB) Noise2Noise minus 4-shot-average target, 13600 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg4_b1700` | 0.0444101 | PSNR (dB) Noise2Noise minus 4-shot-average target, 1700 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_avg4_b6800` | -0.0262616 | PSNR (dB) Noise2Noise minus 4-shot-average target, 6800 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_n2c_s15` | 0.0378443 | PSNR (dB) Noise2Noise minus clean target, sigma 15, 1600 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_n2c_s25` | 0.174704 | PSNR (dB) Noise2Noise minus clean target, sigma 25, 1600 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_n2c_s25_n100` | -0.175349 | PSNR (dB) Noise2Noise minus clean target, sigma 25, 100 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_n2c_s25_n400` | -0.034633 | PSNR (dB) Noise2Noise minus clean target, sigma 25, 400 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_n2c_s25_n6400` | 0.019551 | PSNR (dB) Noise2Noise minus clean target, sigma 25, 6400 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_n2c_s50` | -0.0380039 | PSNR (dB) Noise2Noise minus clean target, sigma 50, 1600 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_n2n_nlm_s15` | 1.76087 | PSNR (dB) Noise2Noise (1600 scenes, 3-seed mean) minus non-local means, sigma 15 | experiments/config.json, results/runs.jsonl |
| `diff_n2n_nlm_s25` | 2.09126 | PSNR (dB) Noise2Noise (1600 scenes, 3-seed mean) minus non-local means, sigma 25 | experiments/config.json, results/runs.jsonl |
| `diff_n2n_nlm_s50` | 2.52226 | PSNR (dB) Noise2Noise (1600 scenes, 3-seed mean) minus non-local means, sigma 50 | experiments/config.json, results/runs.jsonl |
| `diff_n2s_nlm_s15` | -1.68151 | PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 15; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diff_n2s_nlm_s25` | -0.153336 | PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 25; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diff_n2s_nlm_s50` | 1.03518 | PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 50; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diff_n2s_wavelet_s15` | -0.690453 | PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 15; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diff_n2s_wavelet_s25` | 0.764306 | PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 25; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diff_n2s_wavelet_s50` | 1.64821 | PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 50; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diff_scenes100_400_n2n` | -0.248475 | Noise2Noise, sigma 25: PSNR (dB) at 100 scenes minus at 400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_scenes100_6400_n2c` | 0.00657336 | clean target, sigma 25: PSNR (dB) at 100 scenes minus at 6400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_scenes100_6400_n2n` | -0.188327 | Noise2Noise, sigma 25: PSNR (dB) at 100 scenes minus at 6400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_scenes100_6400_n2s` | -0.0249189 | blind spot, sigma 25: PSNR (dB) at 100 scenes minus at 6400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diff_scenes400_6400_n2n` | 0.0601489 | Noise2Noise, sigma 25: PSNR (dB) at 400 scenes minus at 6400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diffssim_n2n100_n2s13600` | 0.0599275 | SSIM Noise2Noise with 100 scenes (200 shots) minus blind spot with 13600 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diffssim_n2n_n2c_s15` | 0.000752295 | SSIM Noise2Noise minus clean target, sigma 15, 1600 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diffssim_n2n_n2c_s25` | 0.00523643 | SSIM Noise2Noise minus clean target, sigma 25, 1600 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diffssim_n2n_n2c_s50` | -0.00257503 | SSIM Noise2Noise minus clean target, sigma 50, 1600 scenes, difference of 3-seed means | experiments/config.json, results/runs.jsonl |
| `diffssim_n2s_nlm_s15` | -0.024286 | SSIM blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 15; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diffssim_n2s_nlm_s25` | 0.0145173 | SSIM blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 25; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diffssim_n2s_nlm_s50` | 0.0563056 | SSIM blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 50; negative = blind spot worse | experiments/config.json, results/runs.jsonl |
| `diffssim_n2s_wavelet_s15` | 0.019331 | SSIM blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 15; positive = blind spot better | experiments/config.json, results/runs.jsonl |
| `diffssim_n2s_wavelet_s25` | 0.0639945 | SSIM blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 25; positive = blind spot better | experiments/config.json, results/runs.jsonl |
| `diffssim_n2s_wavelet_s50` | 0.0969907 | SSIM blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 50; positive = blind spot better | experiments/config.json, results/runs.jsonl |
| `diffssim_scenes100_6400_n2n` | -0.00614303 | Noise2Noise, sigma 25: SSIM at 100 scenes minus at 6400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `diffstd_n2n_n2c_s15` | 0.044993 | sample std over 3 seeds of the same-seed PSNR difference (dB) n2n minus n2c, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `diffstd_n2n_n2c_s25` | 0.102991 | sample std over 3 seeds of the same-seed PSNR difference (dB) n2n minus n2c, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `diffstd_n2n_n2c_s50` | 0.0482041 | sample std over 3 seeds of the same-seed PSNR difference (dB) n2n minus n2c, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `drop_n2n_scenes100_400` | 0.248475 | Noise2Noise, sigma 25: how much lower (PSNR dB, positive) the 3-seed mean is at the smallest scene count (100) than at the second-smallest (400) | experiments/config.json, results/runs.jsonl |
| `dz_gap_s15_s50` | 20.6166 | Cohen's dz of the per-seed change in the n2c-minus-n2s PSNR gap, sigma 15 minus sigma 50 (3 seeds) | experiments/config.json, results/runs.jsonl |
| `dz_n2n100_n2s13600` | 24.9984 | Cohen's dz of the per-seed PSNR differences n2n 100 scenes minus n2s 13600 shots, sigma 25 (3 seeds) | experiments/config.json, results/runs.jsonl |
| `dz_n2n_sc100_sc400` | -5.07698 | Cohen's dz of the per-seed n2n PSNR differences, 100 minus 400 scenes, sigma 25 (3 seeds) | experiments/config.json, results/runs.jsonl |
| `dz_n2n_sc100_sc6400` | -4.63241 | Cohen's dz of the per-seed n2n PSNR differences, 100 minus 6400 scenes, sigma 25 (3 seeds) | experiments/config.json, results/runs.jsonl |
| `dz_s15_n2n_n2s` | 347.061 | Cohen's dz of the per-seed PSNR differences n2n minus n2s, sigma 15, 1600 scenes (3 seeds) | experiments/config.json, results/runs.jsonl |
| `dz_s25_n2n_n2c` | 1.6963 | Cohen's dz of the per-seed PSNR differences n2n minus n2c, sigma 25, 1600 scenes (3 seeds) | experiments/config.json, results/runs.jsonl |
| `dz_s25_n2n_n2s` | 23.1882 | Cohen's dz of the per-seed PSNR differences n2n minus n2s, sigma 25, 1600 scenes (3 seeds) | experiments/config.json, results/runs.jsonl |
| `dz_s50_n2n_n2s` | 29.1991 | Cohen's dz of the per-seed PSNR differences n2n minus n2s, sigma 50, 1600 scenes (3 seeds) | experiments/config.json, results/runs.jsonl |
| `flip_prob` | 0.5 | probability of the horizontal flip, drawn once per batch (train.py) | experiments/train.py |
| `gap_budget_blind_max` | 2.32967 | largest PSNR lead (dB) of any of n2n, avg4, avg16 over blind spot at the same budget (1700, 6800, 13600 shots), sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_budget_blind_min` | 2.13908 | smallest PSNR lead (dB) of any of n2n, avg4, avg16 over blind spot at the same budget (1700, 6800, 13600 shots), sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_s15` | 3.40454 | blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 15, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_s25` | 2.06989 | blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_s25_n100` | 2.21702 | blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 100 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_s25_n400` | 2.33379 | blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_s25_n6400` | 2.18552 | blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 6400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_s50` | 1.52509 | blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 50, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_scenes_max` | 2.33379 | largest blind-spot gap (clean target minus blind spot, PSNR dB, 3-seed means) over 100, 400, 1600, 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `gap_n2c_n2s_scenes_min` | 2.06989 | smallest blind-spot gap (clean target minus blind spot, PSNR dB, 3-seed means) over 100, 400, 1600, 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_b13600` | 2.21988 | PSNR (dB) Noise2Noise minus blind spot at 13600 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_b1700` | 2.32967 | PSNR (dB) Noise2Noise minus blind spot at 1700 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_b6800` | 2.23858 | PSNR (dB) Noise2Noise minus blind spot at 6800 shots, sigma 25, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_s15` | 3.44238 | blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 15, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_s25` | 2.2446 | blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_s25_n100` | 2.04167 | blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 100 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_s25_n400` | 2.29915 | blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_s25_n6400` | 2.20507 | blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 6400 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gap_n2n_n2s_s50` | 1.48708 | blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 50, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gapssim_n2c_n2s_s15` | 0.0745434 | blind-spot gap in SSIM: clean target minus blind spot, sigma 15, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gapssim_n2c_n2s_s25` | 0.0621925 | blind-spot gap in SSIM: clean target minus blind spot, sigma 25, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `gapssim_n2c_n2s_s50` | 0.07179 | blind-spot gap in SSIM: clean target minus blind spot, sigma 50, 1600 scenes, 3-seed means | experiments/config.json, results/runs.jsonl |
| `grad_clip` | 1 | gradient-norm clipping threshold (config clip) | experiments/config.json |
| `img_size` | 256 | side length in pixels of the square RGB images (experiments/prepare.py) | experiments/prepare.py |
| `iters` | 6000 | training iterations of every learned run | experiments/config.json, results/runs.jsonl |
| `leaky_slope` | 0.1 | negative slope of the LeakyReLU activations in the U-Net (train.py) | experiments/train.py |
| `learning_rate` | 0.0003 | peak Adam learning rate (config lr) | experiments/config.json |
| `learning_rate_e4` | 3 | peak Adam learning rate in units of 1e-4 (the mantissa when written as x times 10^-4) | experiments/config.json |
| `margin_pair_classical_max` | 2.56026 | largest PSNR margin (dB) of n2c or n2n (1600 scenes, 3-seed mean) over the better of NLM and wavelet, over sigma 15, 25, 50 | experiments/config.json, results/runs.jsonl |
| `margin_pair_classical_min` | 1.72303 | smallest PSNR margin (dB) of n2c or n2n (1600 scenes, 3-seed mean) over the better of NLM and wavelet, over sigma 15, 25, 50 | experiments/config.json, results/runs.jsonl |
| `maxabsdiff_n2n_n2c_n1600` | 0.174704 | largest absolute difference (dB) of 3-seed mean PSNR between n2n and n2c over sigma 15, 25, 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `n_runs_learned` | 90 | number of trained and scored U-Net runs | results/runs.jsonl |
| `n_runs_total` | 99 | number of scored runs in results/runs.jsonl (learned and non-learned, incl. the noisy input) | results/runs.jsonl |
| `n_seeds` | 3 | number of training seeds per learned setting | experiments/config.json |
| `n_settings_learned` | 30 | number of distinct learned settings (method, sigma, scene count) | experiments/config.json, results/runs.jsonl |
| `n_test` | 200 | number of COCO val2017 test images scored in every run | results/runs.jsonl |
| `n_train_pool` | 13600 | number of COCO train2017 images in the training pool (experiments/prepare.py) | experiments/prepare.py |
| `nimg_n2n100_gt_n2s13600` | 200 | number of test images on which the seed-averaged PSNR of Noise2Noise at 100 scenes exceeds that of the blind spot at 13600 scenes, sigma 25 | experiments/config.json, results/per_image/n2n_s25_n100_r0.npz, results/per_image/n2n_s25_n100_r1.npz, results/per_image/n2n_s25_n100_r2.npz, results/per_image/n2s_s25_n13600_r0.npz, results/per_image/n2s_s25_n13600_r1.npz, results/per_image/n2s_s25_n13600_r2.npz, results/runs.jsonl |
| `nlm_h_factor` | 0.8 | non-local means: filter strength h as a multiple of the true sigma (classical.py) | experiments/classical.py |
| `nlm_patch_distance` | 6 | non-local means: maximum patch search distance in pixels (classical.py) | experiments/classical.py |
| `nlm_patch_size` | 5 | non-local means: patch side length in pixels (classical.py) | experiments/classical.py |
| `noise_scale_max` | 255 | pixel scale on which sigma is given: sigma is divided by this value in train.py | experiments/train.py |
| `p_avg16_b1700_b13600` | 0.319862 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_avg4_b1700_b13600` | 0.597419 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_avg16_n2s` | 0.000382219 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_avg16_n2s_ssim` | 0.00142287 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s SSIM, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_avg4_avg16` | 0.554609 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_avg4_avg16_ssim` | 0.578114 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average SSIM, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_avg4_n2s` | 0.0015889 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_avg4_n2s_ssim` | 0.00165945 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s SSIM, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_n2n_avg16` | 0.945521 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_n2n_avg16_ssim` | 0.857996 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average SSIM, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_n2n_avg4` | 0.516643 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_n2n_avg4_ssim` | 0.529687 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average SSIM, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_n2n_n2s` | 6.84366e-05 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b13600_n2n_n2s_ssim` | 0.000744358 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s SSIM, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_avg16_n2s` | 7.42718e-06 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_avg16_n2s_ssim` | 4.13674e-05 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s SSIM, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_avg4_avg16` | 0.592605 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_avg4_avg16_ssim` | 0.501239 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average SSIM, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_avg4_n2s` | 8.87895e-05 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_avg4_n2s_ssim` | 0.000113184 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s SSIM, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_n2n_avg16` | 0.276782 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_n2n_avg16_ssim` | 0.372058 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average SSIM, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_n2n_avg4` | 0.204529 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_n2n_avg4_ssim` | 0.134128 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average SSIM, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_n2n_n2s` | 0.000304334 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b1700_n2n_n2s_ssim` | 0.000334666 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s SSIM, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_avg16_n2s` | 0.000133624 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_avg16_n2s_ssim` | 0.000488065 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s SSIM, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_avg4_avg16` | 0.773053 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_avg4_avg16_ssim` | 0.506069 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average SSIM, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_avg4_n2s` | 4.94074e-05 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_avg4_n2s_ssim` | 0.000277323 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s SSIM, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_n2n_avg16` | 0.804257 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_n2n_avg16_ssim` | 0.849647 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average SSIM, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_n2n_avg4` | 0.619501 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_n2n_avg4_ssim` | 0.473933 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average SSIM, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_n2n_n2s` | 0.000635614 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_b6800_n2n_n2s_ssim` | 0.000726292 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s SSIM, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_deficit_sc100_sc400` | 0.0370841 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n-minus-n2c PSNR at 100 scenes vs at 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_deficit_sc100_sc6400` | 0.132199 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n-minus-n2c PSNR at 100 scenes vs at 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_gap_s15_s25` | 0.00640331 | p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2c-minus-n2s PSNR gap at sigma 15 vs sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gap_s15_s25_ssim` | 0.0475437 | p-value, paired t-test over 3 seeds (paired across sigma): n2c-minus-n2s SSIM gap at sigma 15 vs sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gap_s15_s50` | 0.00078331 | p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2c-minus-n2s PSNR gap at sigma 15 vs sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gap_s15_s50_ssim` | 0.551971 | p-value, paired t-test over 3 seeds (paired across sigma): n2c-minus-n2s SSIM gap at sigma 15 vs sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gap_s25_s50` | 0.0616818 | p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2c-minus-n2s PSNR gap at sigma 25 vs sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gap_s25_s50_ssim` | 0.267896 | p-value, paired t-test over 3 seeds (paired across sigma): n2c-minus-n2s SSIM gap at sigma 25 vs sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gapn2n_s15_s25` | 0.00207792 | p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2n-minus-n2s PSNR gap at sigma 15 vs sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gapn2n_s15_s50` | 0.000147065 | p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2n-minus-n2s PSNR gap at sigma 15 vs sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_gapn2n_s25_s50` | 0.0059865 | p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2n-minus-n2s PSNR gap at sigma 25 vs sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_n2c_sc100_sc1600` | 0.244859 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 100 vs 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2c_sc100_sc400` | 0.0223684 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 100 vs 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2c_sc100_sc6400` | 0.939364 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 100 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2c_sc1600_sc6400` | 0.447098 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 1600 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2c_sc400_sc1600` | 0.0996439 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 400 vs 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2c_sc400_sc6400` | 0.199241 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 400 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n100_avg16b1700` | 0.0233714 | p-value, paired t-test over 3 seeds (same 100 scenes, shot-0 noise, init): n2n (200 shots) vs 16-shot-average (1700 shots), PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n100_avg4b1700` | 0.00112136 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs 4-shot-average (1700 shots), PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n100_n2nb1700` | 0.0057643 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs n2n at 1700 shots, PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n100_n2s13600` | 0.000532973 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs n2s 13600 shots, PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n100_n2s13600_ssim` | 0.00156606 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs n2s 13600 shots, SSIM, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n400_avg16b1700` | 0.161529 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 400 scenes (800 shots) vs 16-shot-average (1700 shots), PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n400_avg4b1700` | 0.346414 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 400 scenes (800 shots) vs 4-shot-average (1700 shots), PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n400_n2nb1700` | 0.626428 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 400 scenes (800 shots) vs n2n at 1700 shots, PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_b1700_b13600` | 0.515624 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc100_sc1600` | 0.0352897 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 100 vs 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc100_sc400` | 0.0126865 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 100 vs 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc100_sc400_ssim` | 0.0134298 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n SSIM, 100 vs 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc100_sc6400` | 0.0151805 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 100 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc100_sc6400_ssim` | 0.00810504 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n SSIM, 100 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc1600_sc6400` | 0.160049 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 1600 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc400_sc1600` | 0.744174 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 400 vs 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2n_sc400_sc6400` | 0.0406922 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 400 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_b1700_b13600` | 0.21823 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_sc100_sc13600` | 0.319881 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 13600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_sc100_sc1600` | 0.421496 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_sc100_sc400` | 0.446035 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_sc100_sc6400` | 0.649516 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_sc1600_sc6400` | 0.756544 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 1600 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_sc400_sc1600` | 0.398091 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 400 vs 1600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_n2s_sc400_sc6400` | 0.534545 | p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 400 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_s15_n2c_n2s` | 3.71153e-05 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2c_n2s_ssim` | 0.00036088 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s SSIM, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2c_nlm` | 0.00199894 | p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2c_nlm_ssim` | 0.00122619 | p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, SSIM, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2c_wav` | 0.000807078 | p-value, one-sample t-test, 3 seeds of n2c vs the single wavelet score, PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2n_n2c` | 0.28247 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2n_n2c_ssim` | 0.472466 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c SSIM, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2n_n2s` | 2.76735e-06 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2n_nlm` | 0.000966039 | p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2n_nlm_ssim` | 0.000440977 | p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, SSIM, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2n_wav` | 0.000395865 | p-value, one-sample t-test, 3 seeds of n2n vs the single wavelet score, PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2s_nlm` | 0.00128371 | p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2s_nlm_ssim` | 0.00452896 | p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, SSIM, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2s_wav` | 0.00754221 | p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s15_n2s_wav_ssim` | 0.00712032 | p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, SSIM, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2c_n2s` | 0.00299437 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2c_n2s_ssim` | 0.00410053 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s SSIM, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2c_nlm` | 0.00211842 | p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2c_nlm_ssim` | 0.00145982 | p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, SSIM, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2c_wav` | 0.000970382 | p-value, one-sample t-test, 3 seeds of n2c vs the single wavelet score, PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2n_n2c` | 0.0989488 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2n_n2c_ssim` | 0.144447 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c SSIM, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2n_n2s` | 0.000619359 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2n_nlm` | 0.000448507 | p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2n_nlm_ssim` | 0.000111515 | p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, SSIM, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2n_wav` | 0.000216731 | p-value, one-sample t-test, 3 seeds of n2n vs the single wavelet score, PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2s_nlm` | 0.152418 | p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2s_nlm_ssim` | 0.0317827 | p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, SSIM, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2s_wav` | 0.00779652 | p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s25_n2s_wav_ssim` | 0.00171261 | p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, SSIM, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2c_n2s` | 0.000488519 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2c_n2s_ssim` | 0.00118042 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s SSIM, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2c_nlm` | 4.60206e-05 | p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2c_nlm_ssim` | 0.000175052 | p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, SSIM, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2c_wav` | 2.99577e-05 | p-value, one-sample t-test, 3 seeds of n2c vs the single wavelet score, PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2n_n2c` | 0.305381 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2n_n2c_ssim` | 0.202363 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c SSIM, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2n_n2s` | 0.000390738 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2n_nlm` | 3.27365e-05 | p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2n_nlm_ssim` | 2.05598e-05 | p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, SSIM, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2n_wav` | 2.11866e-05 | p-value, one-sample t-test, 3 seeds of n2n vs the single wavelet score, PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2s_nlm` | 0.000395352 | p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2s_nlm_ssim` | 0.000899194 | p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, SSIM, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2s_wav` | 0.000156006 | p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_s50_n2s_wav_ssim` | 0.000303309 | p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, SSIM, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc100_n2c_avg16` | 0.109962 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2c vs 16-shot-average PSNR, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc100_n2c_n2s` | 0.000684654 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc100_n2n_n2c` | 0.0267901 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc100_n2n_n2s` | 0.000263316 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc400_n2c_avg16` | 0.0367509 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2c vs 16-shot-average PSNR, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc400_n2c_n2s` | 0.000243549 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc400_n2n_avg16` | 0.575379 | p-value, paired t-test over 3 seeds (same 400 scenes, shot-0 noise, init): n2n (800 shots) vs 16-shot-average (6800 shots) PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `p_sc400_n2n_n2c` | 0.107797 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc400_n2n_n2s` | 0.000210869 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc6400_n2c_n2s` | 0.000245478 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc6400_n2n_n2c` | 0.777999 | p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `p_sc6400_n2n_n2s` | 0.000210095 | p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `p_slope_scene_n2c` | 0.384721 | p-value, one-sample t-test over 3 per-seed slopes against zero: n2c PSNR on log2(scenes), sigma 25, 100 to 6400 scenes | experiments/config.json, results/runs.jsonl |
| `p_slope_scene_n2n` | 0.0253916 | p-value, one-sample t-test over 3 per-seed slopes against zero: n2n PSNR on log2(scenes), sigma 25, 100 to 6400 scenes | experiments/config.json, results/runs.jsonl |
| `p_slope_scene_n2n_from400` | 0.0406922 | p-value, one-sample t-test over 3 per-seed slopes against zero: n2n PSNR on log2(scenes), sigma 25, 400 to 6400 scenes | experiments/config.json, results/runs.jsonl |
| `p_slope_scene_n2s` | 0.543325 | p-value, one-sample t-test over 3 per-seed slopes against zero: n2s PSNR on log2(scenes), sigma 25, 100 to 6400 scenes | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_avg16_b13600` | 30.2917 | PSNR (dB), 16-shot-average target, sigma 25, budget 13600 shots (800 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_avg16_b1700` | 30.2654 | PSNR (dB), 16-shot-average target, sigma 25, budget 1700 shots (100 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_avg16_b6800` | 30.2965 | PSNR (dB), 16-shot-average target, sigma 25, budget 6800 shots (400 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_avg4_b13600` | 30.2136 | PSNR (dB), 4-shot-average target, sigma 25, budget 13600 shots (2720 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_avg4_b1700` | 30.2809 | PSNR (dB), 4-shot-average target, sigma 25, budget 1700 shots (340 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_avg4_b6800` | 30.3041 | PSNR (dB), 4-shot-average target, sigma 25, budget 6800 shots (1360 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_s15_n1600` | 32.6457 | PSNR (dB), clean-target training, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_s25_n100` | 30.2377 | PSNR (dB), clean target, sigma 25, 100 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_s25_n1600` | 30.1286 | PSNR (dB), clean-target training, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_s25_n400` | 30.3455 | PSNR (dB), clean target, sigma 25, 400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_s25_n6400` | 30.2312 | PSNR (dB), clean target, sigma 25, 6400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2c_s50_n1600` | 27.3688 | PSNR (dB), clean-target training, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_b13600` | 30.2944 | PSNR (dB), Noise2Noise, sigma 25, budget 13600 shots (6800 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_b1700` | 30.3253 | PSNR (dB), Noise2Noise, sigma 25, budget 1700 shots (850 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_b6800` | 30.2778 | PSNR (dB), Noise2Noise, sigma 25, budget 6800 shots (3400 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_s15_n1600` | 32.6835 | PSNR (dB), Noise2Noise, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_s25_n100` | 30.0624 | PSNR (dB), Noise2Noise, sigma 25, 100 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_s25_n1600` | 30.3033 | PSNR (dB), Noise2Noise, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_s25_n400` | 30.3109 | PSNR (dB), Noise2Noise, sigma 25, 400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_s25_n6400` | 30.2507 | PSNR (dB), Noise2Noise, sigma 25, 6400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2n_s50_n1600` | 27.3308 | PSNR (dB), Noise2Noise, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_b13600` | 28.0746 | PSNR (dB), blind spot, sigma 25, budget 13600 shots (13600 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_b1700` | 27.9956 | PSNR (dB), blind spot, sigma 25, budget 1700 shots (1700 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_b6800` | 28.0392 | PSNR (dB), blind spot, sigma 25, budget 6800 shots (6800 scenes), mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_s15_n1600` | 29.2411 | PSNR (dB), single-shot blind spot, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_s25_n100` | 28.0207 | PSNR (dB), blind spot, sigma 25, 100 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_s25_n1600` | 28.0587 | PSNR (dB), single-shot blind spot, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_s25_n400` | 28.0117 | PSNR (dB), blind spot, sigma 25, 400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_s25_n6400` | 28.0457 | PSNR (dB), blind spot, sigma 25, 6400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_n2s_s50_n1600` | 25.8438 | PSNR (dB), single-shot blind spot, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `psnr_nlm_s15` | 30.9226 | PSNR (dB), non-local means given true sigma, sigma 15, 200 test images, one run (no training) | results/runs.jsonl |
| `psnr_nlm_s25` | 28.212 | PSNR (dB), non-local means given true sigma, sigma 25, 200 test images, one run (no training) | results/runs.jsonl |
| `psnr_nlm_s50` | 24.8086 | PSNR (dB), non-local means given true sigma, sigma 50, 200 test images, one run (no training) | results/runs.jsonl |
| `psnr_noisy_s15` | 24.8829 | PSNR (dB) of the noisy input clipped to [0,1], sigma 15, 200 test images, one run | results/runs.jsonl |
| `psnr_noisy_s25` | 20.6306 | PSNR (dB) of the noisy input clipped to [0,1], sigma 25, 200 test images, one run | results/runs.jsonl |
| `psnr_noisy_s50` | 15.132 | PSNR (dB) of the noisy input clipped to [0,1], sigma 50, 200 test images, one run | results/runs.jsonl |
| `psnr_wavelet_s15` | 29.9316 | PSNR (dB), BayesShrink wavelet shrinkage given true sigma, sigma 15, 200 test images, one run | results/runs.jsonl |
| `psnr_wavelet_s25` | 27.2944 | PSNR (dB), BayesShrink wavelet shrinkage given true sigma, sigma 25, 200 test images, one run | results/runs.jsonl |
| `psnr_wavelet_s50` | 24.1955 | PSNR (dB), BayesShrink wavelet shrinkage given true sigma, sigma 50, 200 test images, one run | results/runs.jsonl |
| `psnrrange_learned_max` | 0.385283 | largest max-minus-min test PSNR (dB) over the 3 seeds of one setting, among all 30 learned settings | experiments/config.json, results/runs.jsonl |
| `psnrstd_learned_max` | 0.193805 | largest sample std over 3 seeds of test PSNR (dB) among all 30 learned settings | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_avg16_b13600` | 0.0112484 | sample std over 3 seeds of test PSNR (dB), 16-shot-average target, sigma 25, 13600 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_avg16_b1700` | 0.0449517 | sample std over 3 seeds of test PSNR (dB), 16-shot-average target, sigma 25, 1700 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_avg16_b6800` | 0.021327 | sample std over 3 seeds of test PSNR (dB), 16-shot-average target, sigma 25, 6800 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_avg4_b13600` | 0.193805 | sample std over 3 seeds of test PSNR (dB), 4-shot-average target, sigma 25, 13600 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_avg4_b1700` | 0.00800349 | sample std over 3 seeds of test PSNR (dB), 4-shot-average target, sigma 25, 1700 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_avg4_b6800` | 0.0403549 | sample std over 3 seeds of test PSNR (dB), 4-shot-average target, sigma 25, 6800 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_s15_n1600` | 0.13363 | sample std over 3 seeds of test PSNR (dB), clean target, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_s25_n100` | 0.0374569 | sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_s25_n1600` | 0.153031 | sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_s25_n400` | 0.0336756 | sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_s25_n6400` | 0.124915 | sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2c_s50_n1600` | 0.0300841 | sample std over 3 seeds of test PSNR (dB), clean target, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_b13600` | 0.0731404 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 13600 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_b1700` | 0.0481131 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 1700 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_b6800` | 0.10382 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 6800 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_s15_n1600` | 0.0948638 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_s25_n100` | 0.0153907 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_s25_n1600` | 0.076736 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_s25_n400` | 0.0498702 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_s25_n6400` | 0.0351573 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2n_s50_n1600` | 0.0249964 | sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_b13600` | 0.0841661 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 13600 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_b1700` | 0.0380995 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 1700 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_b6800` | 0.056938 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 6800 shots | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_s15_n1600` | 0.104451 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_s25_n100` | 0.0722098 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_s25_n1600` | 0.117579 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_s25_n400` | 0.0558356 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_s25_n6400` | 0.0855875 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `psnrstd_n2s_s50_n1600` | 0.0356612 | sample std over 3 seeds of test PSNR (dB), blind spot, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ptost_avg16_b1700_b13600` | 0.00650851 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 16-shot-average PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_avg4_b1700_b13600` | 0.172096 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot-average PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b13600_avg4_avg16` | 0.193066 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot vs 16-shot-average PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b13600_n2n_avg16` | 0.0157866 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b13600_n2n_avg4` | 0.184216 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 4-shot-average PSNR, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b1700_avg4_avg16` | 0.00858945 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot vs 16-shot-average PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b1700_n2n_avg16` | 0.0370466 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b1700_n2n_avg4` | 0.0114169 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 4-shot-average PSNR, 1700 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b6800_avg4_avg16` | 0.00704708 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot vs 16-shot-average PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b6800_n2n_avg16` | 0.0555462 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_b6800_n2n_avg4` | 0.0306696 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 4-shot-average PSNR, 6800 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2c_sc100_sc400` | 0.0150812 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2c PSNR, 100 vs 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2c_sc100_sc6400` | 0.0636406 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2c PSNR, 100 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n100_avg16b1700` | 0.533476 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 100 scenes vs 16-shot-average at 1700 shots, PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n400_avg16b1700` | 0.00890347 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 400 scenes vs 16-shot-average at 1700 shots, PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n400_avg4b1700` | 0.0101382 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 400 scenes vs 4-shot-average at 1700 shots, PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n400_n2nb1700` | 0.00901701 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 400 scenes vs n2n at 1700 shots, PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n_b1700_b13600` | 0.0250745 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n_sc100_sc400` | 0.88581 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 100 vs 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n_sc100_sc6400` | 0.334121 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 100 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2n_sc400_sc6400` | 0.00395894 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 400 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2s_b1700_b13600` | 0.0564442 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2s PSNR, 1700 vs 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2s_sc100_sc13600` | 0.0352643 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2s PSNR, 100 vs 13600 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_n2s_sc100_sc6400` | 0.0326594 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2s PSNR, 100 vs 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_s15_n2n_n2c` | 0.0123577 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ptost_s25_n2n_n2c` | 0.355967 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ptost_s25_n2s_nlm` | 0.28142 | p-value, equivalence (TOST, margin 0.2 dB, one-sample): blind spot (1600 scenes, 3 seeds) vs the single non-local means PSNR, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_s50_n2n_n2c` | 0.0141346 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ptost_sc100_n2n_n2c` | 0.244313 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `ptost_sc400_n2n_avg16` | 0.0067173 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, same 400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `ptost_sc400_n2n_n2c` | 0.00278631 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 400 scenes | experiments/config.json, results/runs.jsonl |
| `ptost_sc6400_n2n_n2c` | 0.0485126 | p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `qual_absdiff_p10` | 0.0922222 | one image (10th-percentile case): absolute PSNR difference (dB) between Noise2Noise and clean target, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_diff_p10` | -0.0922222 | one image (10th-percentile case): PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_diff_p50` | -0.0462627 | one image (50th-percentile case): PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_diff_p90` | -0.0186501 | one image (90th-percentile case): PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_pct_high` | 90 | highest percentile of per-image PSNR (n2n minus n2c) used to pick a qualitative case | results/qual/cases.json |
| `qual_pct_low` | 10 | lowest percentile of per-image PSNR (n2n minus n2c) used to pick a qualitative case | results/qual/cases.json |
| `qual_pct_mid` | 50 | middle percentile of per-image PSNR (n2n minus n2c) used to pick a qualitative case | results/qual/cases.json |
| `qual_psnr_n2c_p10` | 30.8618 | one image (10th-percentile case): PSNR (dB) of clean target, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2c_p50` | 26.5574 | one image (50th-percentile case): PSNR (dB) of clean target, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2c_p90` | 27.7875 | one image (90th-percentile case): PSNR (dB) of clean target, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2n_p10` | 30.7696 | one image (10th-percentile case): PSNR (dB) of Noise2Noise, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2n_p50` | 26.5112 | one image (50th-percentile case): PSNR (dB) of Noise2Noise, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2n_p90` | 27.7688 | one image (90th-percentile case): PSNR (dB) of Noise2Noise, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2s_p10` | 29.0664 | one image (10th-percentile case): PSNR (dB) of blind spot, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2s_p50` | 25.2217 | one image (50th-percentile case): PSNR (dB) of blind spot, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_n2s_p90` | 26.4242 | one image (90th-percentile case): PSNR (dB) of blind spot, sigma 50, 1600 scenes, seed 0 | results/qual/cases.json |
| `qual_psnr_nlm_p10` | 28.1135 | one image (10th-percentile case): PSNR (dB) of non-local means, sigma 50 | results/qual/cases.json |
| `qual_psnr_nlm_p50` | 23.8852 | one image (50th-percentile case): PSNR (dB) of non-local means, sigma 50 | results/qual/cases.json |
| `qual_psnr_nlm_p90` | 25.4909 | one image (90th-percentile case): PSNR (dB) of non-local means, sigma 50 | results/qual/cases.json |
| `qual_psnr_noisy_p10` | 14.4558 | one image (10th-percentile case): PSNR (dB) of the noisy input, sigma 50 | results/qual/cases.json |
| `qual_psnr_noisy_p50` | 15.0411 | one image (50th-percentile case): PSNR (dB) of the noisy input, sigma 50 | results/qual/cases.json |
| `qual_psnr_noisy_p90` | 15.4873 | one image (90th-percentile case): PSNR (dB) of the noisy input, sigma 50 | results/qual/cases.json |
| `qual_psnr_wavelet_p10` | 27.9638 | one image (10th-percentile case): PSNR (dB) of wavelet shrinkage, sigma 50 | results/qual/cases.json |
| `qual_psnr_wavelet_p50` | 22.9011 | one image (50th-percentile case): PSNR (dB) of wavelet shrinkage, sigma 50 | results/qual/cases.json |
| `qual_psnr_wavelet_p90` | 24.0602 | one image (90th-percentile case): PSNR (dB) of wavelet shrinkage, sigma 50 | results/qual/cases.json |
| `qual_seed` | 0 | training seed whose outputs are shown in the qualitative cases | results/qual/cases.json |
| `range_allscenes_n2s` | 0.078956 | blind spot, sigma 25: max minus min 3-seed mean PSNR (dB) over all 7 scene counts run (100 to 13600; scene and budget experiments) | experiments/config.json, results/runs.jsonl |
| `range_budget_multi_max` | 0.0904344 | largest, over n2n, 4-shot and 16-shot average, of the max-minus-min 3-seed mean PSNR (dB) of one strategy across budgets 1700, 6800, 13600 shots, sigma 25 | experiments/config.json, results/runs.jsonl |
| `range_budget_n2c_avg16` | 0.0310644 | 16-shot-average target, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots | experiments/config.json, results/runs.jsonl |
| `range_budget_n2c_avg4` | 0.0904344 | 4-shot-average target, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots | experiments/config.json, results/runs.jsonl |
| `range_budget_n2n` | 0.0474586 | Noise2Noise, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots | experiments/config.json, results/runs.jsonl |
| `range_budget_n2s` | 0.078956 | blind spot, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots | experiments/config.json, results/runs.jsonl |
| `range_scenes_max` | 0.248475 | largest over n2c, n2n, n2s of the max-minus-min 3-seed mean PSNR (dB) across 100 to 6400 scenes, sigma 25 | experiments/config.json, results/runs.jsonl |
| `range_scenes_n2c` | 0.21693 | clean target, sigma 25: max minus min of the 3-seed mean PSNR (dB) over 100, 400, 1600, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `range_scenes_n2n` | 0.248475 | Noise2Noise, sigma 25: max minus min of the 3-seed mean PSNR (dB) over 100, 400, 1600, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `range_scenes_n2n_from400` | 0.0601489 | Noise2Noise, sigma 25: max minus min 3-seed mean PSNR (dB) over 400, 1600, 6400 scenes (100 scenes left out) | experiments/config.json, results/runs.jsonl |
| `range_scenes_n2s` | 0.0469659 | blind spot, sigma 25: max minus min of the 3-seed mean PSNR (dB) over 100, 400, 1600, 6400 scenes | experiments/config.json, results/runs.jsonl |
| `scene_ratio` | 64 | largest divided by smallest training-scene count in the scene-count experiment | experiments/config.json |
| `scene_ratio_n2s_all` | 136 | blind spot, sigma 25: largest divided by smallest scene count run (13600 / 100) | results/runs.jsonl |
| `scenes_avg16_b13600` | 800 | training scenes of the 16-shot-average target at 13600 shots | experiments/config.json, results/runs.jsonl |
| `scenes_avg16_b1700` | 100 | training scenes of the 16-shot-average target at 1700 shots | experiments/config.json, results/runs.jsonl |
| `scenes_avg16_b6800` | 400 | training scenes of the 16-shot-average target at 6800 shots | experiments/config.json, results/runs.jsonl |
| `scenes_avg4_b13600` | 2720 | training scenes of the 4-shot-average target at 13600 shots | experiments/config.json, results/runs.jsonl |
| `scenes_avg4_b1700` | 340 | training scenes of the 4-shot-average target at 1700 shots | experiments/config.json, results/runs.jsonl |
| `scenes_avg4_b6800` | 1360 | training scenes of the 4-shot-average target at 6800 shots | experiments/config.json, results/runs.jsonl |
| `scenes_e1` | 1600 | training scenes in the noise-level experiment (config e1_noise.scenes) | experiments/config.json |
| `scenes_max` | 6400 | largest training-scene count in the scene-count experiment (not the largest blind-spot budget run) | experiments/config.json |
| `scenes_min` | 100 | smallest training-scene count in the scene-count experiment | experiments/config.json |
| `scenes_n2n_b13600` | 6800 | training scenes of Noise2Noise at 13600 shots | experiments/config.json, results/runs.jsonl |
| `scenes_n2n_b1700` | 850 | training scenes of Noise2Noise at 1700 shots | experiments/config.json, results/runs.jsonl |
| `scenes_n2n_b6800` | 3400 | training scenes of Noise2Noise at 6800 shots | experiments/config.json, results/runs.jsonl |
| `scenes_n2s_b13600` | 13600 | training scenes of blind spot at 13600 shots | experiments/config.json, results/runs.jsonl |
| `scenes_n2s_b1700` | 1700 | training scenes of blind spot at 1700 shots | experiments/config.json, results/runs.jsonl |
| `scenes_n2s_b6800` | 6800 | training scenes of blind spot at 6800 shots | experiments/config.json, results/runs.jsonl |
| `scenes_n2s_largest` | 13600 | largest number of training scenes of any blind-spot run at the shot-budget noise level (sigma 25), read from the run records | experiments/config.json, results/runs.jsonl |
| `scenes_second` | 400 | second-smallest training-scene count in the scene-count experiment | experiments/config.json |
| `seeddiff_budget_multi_absmax` | 0.28767 | largest same-seed absolute PSNR difference (dB) between any two of n2n, avg4, avg16 at the same budget, over 3 budgets x 3 seeds, sigma 25 | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2n100_n2s13600_min` | 1.90141 | smallest same-seed PSNR lead (dB) of Noise2Noise at 100 scenes over blind spot at 13600 scenes, 3 seeds, sigma 25 | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2n_avg16_n100_max` | -0.14291 | least negative same-seed PSNR difference (dB) Noise2Noise (200 shots) minus 16-shot average (1700 shots), same 100 scenes, 3 seeds, sigma 25; negative = 16-shot average higher in every seed | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2n_n2c_n1600_max` | 0.259033 | largest same-seed PSNR difference (dB) n2n minus n2c over sigma 15, 25, 50 x 3 seeds, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2n_n2c_n1600_min` | -0.0766735 | smallest same-seed PSNR difference (dB) n2n minus n2c over sigma 15, 25, 50 x 3 seeds, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2n_n2c_s25_n100_max` | -0.128218 | least negative same-seed PSNR difference (dB) n2n minus n2c over 3 seeds, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2n_n2c_s25_n100_min` | -0.22905 | most negative same-seed PSNR difference (dB) n2n minus n2c over 3 seeds, sigma 25, 100 scenes | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2s_nlm_s25_max` | -0.0217248 | least negative PSNR difference (dB) of one blind-spot seed (1600 scenes) minus non-local means, sigma 25 | experiments/config.json, results/runs.jsonl |
| `seeddiff_n2s_nlm_s25_min` | -0.248015 | most negative PSNR difference (dB) of one blind-spot seed (1600 scenes) minus non-local means, sigma 25 | experiments/config.json, results/runs.jsonl |
| `seeddiff_scenes100_400_n2n_max` | -0.196226 | least negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 400 scenes over 3 seeds, sigma 25 | experiments/config.json, results/runs.jsonl |
| `seeddiff_scenes100_400_n2n_min` | -0.293249 | most negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 400 scenes over 3 seeds, sigma 25 | experiments/config.json, results/runs.jsonl |
| `seeddiff_scenes100_6400_n2n_max` | -0.141474 | least negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 6400 scenes over 3 seeds, sigma 25 | experiments/config.json, results/runs.jsonl |
| `seeddiff_scenes100_6400_n2n_min` | -0.214277 | most negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 6400 scenes over 3 seeds, sigma 25 | experiments/config.json, results/runs.jsonl |
| `shotratio_n2s13600_n2n100` | 68 | camera shots of blind spot at 13600 scenes divided by camera shots of Noise2Noise at 100 scenes | experiments/config.json, results/runs.jsonl |
| `shots_n2n_n100` | 200 | camera shots used by Noise2Noise with 100 training scenes | experiments/config.json, results/runs.jsonl |
| `shots_n2n_n400` | 800 | camera shots used by Noise2Noise with 400 training scenes (sigma 25 scene-count runs) | experiments/config.json, results/runs.jsonl |
| `shots_per_scene_avg16` | 17 | camera shots per training scene, 16-shot-average target (1 input + 16 for the target) | results/runs.jsonl |
| `shots_per_scene_avg4` | 5 | camera shots per training scene, 4-shot-average target (1 input + 4 for the target) | results/runs.jsonl |
| `shots_per_scene_n2c` | 1 | camera shots counted per training scene, clean-target runs (counts the input shot only; the clean target is not counted) | results/runs.jsonl |
| `shots_per_scene_n2n` | 2 | camera shots per training scene, Noise2Noise | results/runs.jsonl |
| `shots_per_scene_n2s` | 1 | camera shots per training scene, blind spot | results/runs.jsonl |
| `sigma_high` | 50 | highest noise standard deviation (0-255 scale) in the noise-level experiment; also the qualitative setting | experiments/config.json |
| `sigma_low` | 15 | lowest noise standard deviation (0-255 scale) in the noise-level experiment | experiments/config.json |
| `sigma_mid` | 25 | middle noise standard deviation (0-255 scale); the only one used for the scene-count and shot-budget experiments | experiments/config.json |
| `slope_scene_n2c` | -0.0118325 | mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2c, sigma 25, 100/400/1600/6400 scenes | experiments/config.json, results/runs.jsonl |
| `slope_scene_n2n` | 0.0278693 | mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2n, sigma 25, 100/400/1600/6400 scenes | experiments/config.json, results/runs.jsonl |
| `slope_scene_n2n_from400` | -0.0150372 | mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2n, sigma 25, 400/1600/6400 scenes | experiments/config.json, results/runs.jsonl |
| `slope_scene_n2s` | 0.00608613 | mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2s, sigma 25, 100/400/1600/6400 scenes | experiments/config.json, results/runs.jsonl |
| `sqrt_avg_k_large` | 4 | square root of the larger K of the averaged targets: the factor that divides sigma for the 16-shot average | experiments/config.json |
| `sqrt_avg_k_small` | 2 | square root of the smaller K of the averaged targets: the factor that divides sigma for the 4-shot average | experiments/config.json |
| `ssim_n2c_avg16_b13600` | 0.861454 | SSIM, 16-shot-average target, sigma 25, 13600 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_avg16_b1700` | 0.861304 | SSIM, 16-shot-average target, sigma 25, 1700 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_avg16_b6800` | 0.861342 | SSIM, 16-shot-average target, sigma 25, 6800 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_avg4_b13600` | 0.858793 | SSIM, 4-shot-average target, sigma 25, 13600 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_avg4_b1700` | 0.86083 | SSIM, 4-shot-average target, sigma 25, 1700 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_avg4_b6800` | 0.86201 | SSIM, 4-shot-average target, sigma 25, 6800 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_s15_n1600` | 0.90576 | SSIM (0-1), clean-target training, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_s25_n100` | 0.860016 | SSIM, clean target, sigma 25, 100 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_s25_n1600` | 0.856268 | SSIM (0-1), clean-target training, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_s25_n400` | 0.862662 | SSIM, clean target, sigma 25, 400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_s25_n6400` | 0.860205 | SSIM, clean target, sigma 25, 6400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2c_s50_n1600` | 0.777964 | SSIM (0-1), clean-target training, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_b13600` | 0.861614 | SSIM, Noise2Noise, sigma 25, 13600 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_b1700` | 0.862389 | SSIM, Noise2Noise, sigma 25, 1700 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_b6800` | 0.860893 | SSIM, Noise2Noise, sigma 25, 6800 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_s15_n1600` | 0.906513 | SSIM (0-1), Noise2Noise, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_s25_n100` | 0.854384 | SSIM, Noise2Noise, sigma 25, 100 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_s25_n1600` | 0.861504 | SSIM (0-1), Noise2Noise, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_s25_n400` | 0.861641 | SSIM, Noise2Noise, sigma 25, 400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_s25_n6400` | 0.860527 | SSIM, Noise2Noise, sigma 25, 6400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2n_s50_n1600` | 0.775389 | SSIM (0-1), Noise2Noise, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_b13600` | 0.794456 | SSIM, blind spot, sigma 25, 13600 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_b1700` | 0.792213 | SSIM, blind spot, sigma 25, 1700 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_b6800` | 0.793008 | SSIM, blind spot, sigma 25, 6800 shots, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_s15_n1600` | 0.831217 | SSIM (0-1), single-shot blind spot, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_s25_n100` | 0.793113 | SSIM, blind spot, sigma 25, 100 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_s25_n1600` | 0.794075 | SSIM (0-1), single-shot blind spot, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_s25_n400` | 0.792694 | SSIM, blind spot, sigma 25, 400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_s25_n6400` | 0.792647 | SSIM, blind spot, sigma 25, 6400 scenes, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_n2s_s50_n1600` | 0.706174 | SSIM (0-1), single-shot blind spot, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds | experiments/config.json, results/runs.jsonl |
| `ssim_nlm_s15` | 0.855503 | SSIM (0-1), non-local means given true sigma, sigma 15, 200 test images, one run | results/runs.jsonl |
| `ssim_nlm_s25` | 0.779558 | SSIM (0-1), non-local means given true sigma, sigma 25, 200 test images, one run | results/runs.jsonl |
| `ssim_nlm_s50` | 0.649868 | SSIM (0-1), non-local means given true sigma, sigma 50, 200 test images, one run | results/runs.jsonl |
| `ssim_noisy_s15` | 0.581708 | SSIM (0-1) of the noisy input clipped to [0,1], sigma 15, 200 test images, one run | results/runs.jsonl |
| `ssim_noisy_s25` | 0.413839 | SSIM (0-1) of the noisy input clipped to [0,1], sigma 25, 200 test images, one run | results/runs.jsonl |
| `ssim_noisy_s50` | 0.224317 | SSIM (0-1) of the noisy input clipped to [0,1], sigma 50, 200 test images, one run | results/runs.jsonl |
| `ssim_wavelet_s15` | 0.811886 | SSIM (0-1), BayesShrink wavelet shrinkage given true sigma, sigma 15, 200 test images, one run | results/runs.jsonl |
| `ssim_wavelet_s25` | 0.73008 | SSIM (0-1), BayesShrink wavelet shrinkage given true sigma, sigma 25, 200 test images, one run | results/runs.jsonl |
| `ssim_wavelet_s50` | 0.609183 | SSIM (0-1), BayesShrink wavelet shrinkage given true sigma, sigma 50, 200 test images, one run | results/runs.jsonl |
| `ssimstd_n2c_s15_n1600` | 0.00305098 | sample std over 3 seeds of test SSIM, clean target, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2c_s25_n1600` | 0.00508203 | sample std over 3 seeds of test SSIM, clean target, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2c_s50_n1600` | 0.00293586 | sample std over 3 seeds of test SSIM, clean target, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2n_s15_n1600` | 0.00185595 | sample std over 3 seeds of test SSIM, Noise2Noise, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2n_s25_n1600` | 0.00149897 | sample std over 3 seeds of test SSIM, Noise2Noise, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2n_s50_n1600` | 0.000985807 | sample std over 3 seeds of test SSIM, Noise2Noise, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2s_s15_n1600` | 0.0028405 | sample std over 3 seeds of test SSIM, blind spot, sigma 15, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2s_s25_n1600` | 0.00459295 | sample std over 3 seeds of test SSIM, blind spot, sigma 25, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `ssimstd_n2s_s50_n1600` | 0.00292639 | sample std over 3 seeds of test SSIM, blind spot, sigma 50, 1600 scenes | experiments/config.json, results/runs.jsonl |
| `swap_prob` | 0.5 | probability, per sample, of swapping input and target shot in Noise2Noise (train.py) | experiments/train.py |
| `target_sigma_avg16` | 6.25 | noise std (0-255 scale) of the simulated 16-shot-average target at sigma 25: sigma / sqrt(16) | experiments/config.json |
| `target_sigma_avg4` | 12.5 | noise std (0-255 scale) of the simulated 4-shot-average target at sigma 25: sigma / sqrt(4) | experiments/config.json |
| `test_noise_seed` | 777 | base seed of the fixed test noise (generator seed is this plus sigma) | experiments/config.json |
| `unet_downsamplings` | 3 | number of 2x max-pool downsamplings in the U-Net (train.py) | experiments/train.py |
| `unet_params` | 1.94695e+06 | trainable parameters of the U-Net, identical in all learned runs | results/runs.jsonl |
| `unet_params_m` | 1.94695 | trainable parameters of the U-Net in millions, identical in all learned runs | results/runs.jsonl |
| `unet_width` | 32 | channels of the first U-Net level (config width) | experiments/config.json |
| `unet_width_max` | 256 | channels of the deepest U-Net level: 8 times the config width (train.py) | experiments/config.json, experiments/train.py |
| `warmup_iters` | 200 | linear learning-rate warmup length in iterations (config warmup) | experiments/config.json |
