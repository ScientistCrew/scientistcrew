# Statistical tests

| comparison | setting | test | p | verdict |
|---|---|---|---|---|
| Noise2Noise vs clean target | PSNR, sigma 15, 1600 scenes, 3 seeds | `p_s15_n2n_n2c` | 0.282 | not significant |
| Noise2Noise vs clean target | PSNR, sigma 25, 1600 scenes, 3 seeds | `p_s25_n2n_n2c` | 0.0989 | not significant |
| Noise2Noise vs clean target | PSNR, sigma 50, 1600 scenes, 3 seeds | `p_s50_n2n_n2c` | 0.305 | not significant |
| Noise2Noise vs clean target | SSIM, sigma 15, 1600 scenes, 3 seeds | `p_s15_n2n_n2c_ssim` | 0.472 | not significant |
| Noise2Noise vs clean target | SSIM, sigma 25, 1600 scenes, 3 seeds | `p_s25_n2n_n2c_ssim` | 0.144 | not significant |
| Noise2Noise vs clean target | SSIM, sigma 50, 1600 scenes, 3 seeds | `p_s50_n2n_n2c_ssim` | 0.202 | not significant |
| clean target vs blind spot | PSNR, sigma 15, 1600 scenes, 3 seeds | `p_s15_n2c_n2s` | 3.71e-05 | significant |
| clean target vs blind spot | PSNR, sigma 25, 1600 scenes, 3 seeds | `p_s25_n2c_n2s` | 0.00299 | significant |
| clean target vs blind spot | PSNR, sigma 50, 1600 scenes, 3 seeds | `p_s50_n2c_n2s` | 0.000489 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 15, 1600 scenes, 3 seeds | `p_s15_n2n_n2s` | 2.77e-06 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 25, 1600 scenes, 3 seeds | `p_s25_n2n_n2s` | 0.000619 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 50, 1600 scenes, 3 seeds | `p_s50_n2n_n2s` | 0.000391 | significant |
| clean target vs blind spot | SSIM, sigma 15, 1600 scenes, 3 seeds | `p_s15_n2c_n2s_ssim` | 0.000361 | significant |
| clean target vs blind spot | SSIM, sigma 25, 1600 scenes, 3 seeds | `p_s25_n2c_n2s_ssim` | 0.0041 | significant |
| clean target vs blind spot | SSIM, sigma 50, 1600 scenes, 3 seeds | `p_s50_n2c_n2s_ssim` | 0.00118 | significant |
| clean target vs non-local means | PSNR, sigma 15, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s15_n2c_nlm` | 0.002 | significant |
| clean target vs non-local means | PSNR, sigma 25, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s25_n2c_nlm` | 0.00212 | significant |
| clean target vs non-local means | PSNR, sigma 50, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s50_n2c_nlm` | 4.6e-05 | significant |
| Noise2Noise vs non-local means | PSNR, sigma 15, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s15_n2n_nlm` | 0.000966 | significant |
| Noise2Noise vs non-local means | PSNR, sigma 25, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s25_n2n_nlm` | 0.000449 | significant |
| Noise2Noise vs non-local means | PSNR, sigma 50, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s50_n2n_nlm` | 3.27e-05 | significant |
| clean target vs wavelet shrinkage | PSNR, sigma 15, 1600 scenes, one-sample test | `p_s15_n2c_wav` | 0.000807 | significant |
| clean target vs wavelet shrinkage | PSNR, sigma 25, 1600 scenes, one-sample test | `p_s25_n2c_wav` | 0.00097 | significant |
| clean target vs wavelet shrinkage | PSNR, sigma 50, 1600 scenes, one-sample test | `p_s50_n2c_wav` | 3e-05 | significant |
| Noise2Noise vs wavelet shrinkage | PSNR, sigma 15, 1600 scenes, one-sample test | `p_s15_n2n_wav` | 0.000396 | significant |
| Noise2Noise vs wavelet shrinkage | PSNR, sigma 25, 1600 scenes, one-sample test | `p_s25_n2n_wav` | 0.000217 | significant |
| Noise2Noise vs wavelet shrinkage | PSNR, sigma 50, 1600 scenes, one-sample test | `p_s50_n2n_wav` | 2.12e-05 | significant |
| clean target vs non-local means | SSIM, sigma 15, 1600 scenes, one-sample test | `p_s15_n2c_nlm_ssim` | 0.00123 | significant |
| clean target vs non-local means | SSIM, sigma 25, 1600 scenes, one-sample test | `p_s25_n2c_nlm_ssim` | 0.00146 | significant |
| clean target vs non-local means | SSIM, sigma 50, 1600 scenes, one-sample test | `p_s50_n2c_nlm_ssim` | 0.000175 | significant |
| Noise2Noise vs non-local means | SSIM, sigma 15, 1600 scenes, one-sample test | `p_s15_n2n_nlm_ssim` | 0.000441 | significant |
| Noise2Noise vs non-local means | SSIM, sigma 25, 1600 scenes, one-sample test | `p_s25_n2n_nlm_ssim` | 0.000112 | significant |
| Noise2Noise vs non-local means | SSIM, sigma 50, 1600 scenes, one-sample test | `p_s50_n2n_nlm_ssim` | 2.06e-05 | significant |
| blind spot vs non-local means | PSNR, sigma 15, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s15_n2s_nlm` | 0.00128 | significant |
| blind spot vs non-local means | PSNR, sigma 25, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s25_n2s_nlm` | 0.152 | not significant |
| blind spot vs non-local means | PSNR, sigma 50, 1600 scenes, 3 seeds against one deterministic classical run (one-sample test) | `p_s50_n2s_nlm` | 0.000395 | significant |
| blind spot vs wavelet shrinkage | PSNR, sigma 15, 1600 scenes, one-sample test | `p_s15_n2s_wav` | 0.00754 | significant |
| blind spot vs wavelet shrinkage | PSNR, sigma 25, 1600 scenes, one-sample test | `p_s25_n2s_wav` | 0.0078 | significant |
| blind spot vs wavelet shrinkage | PSNR, sigma 50, 1600 scenes, one-sample test | `p_s50_n2s_wav` | 0.000156 | significant |
| blind spot vs non-local means | SSIM, sigma 15, 1600 scenes, one-sample test | `p_s15_n2s_nlm_ssim` | 0.00453 | significant |
| blind spot vs non-local means | SSIM, sigma 25, 1600 scenes, one-sample test | `p_s25_n2s_nlm_ssim` | 0.0318 | significant |
| blind spot vs non-local means | SSIM, sigma 50, 1600 scenes, one-sample test | `p_s50_n2s_nlm_ssim` | 0.000899 | significant |
| blind spot vs wavelet shrinkage | SSIM, sigma 15, 1600 scenes, one-sample test | `p_s15_n2s_wav_ssim` | 0.00712 | significant |
| blind spot vs wavelet shrinkage | SSIM, sigma 25, 1600 scenes, one-sample test | `p_s25_n2s_wav_ssim` | 0.00171 | significant |
| blind spot vs wavelet shrinkage | SSIM, sigma 50, 1600 scenes, one-sample test | `p_s50_n2s_wav_ssim` | 0.000303 | significant |
| clean-minus-blind-spot gap at sigma 15 vs the same gap at sigma 50 | PSNR, 1600 scenes, 3 seeds paired across noise levels | `p_gap_s15_s50` | 0.000783 | significant |
| clean-minus-blind-spot gap at sigma 15 vs the same gap at sigma 25 | PSNR, 1600 scenes, 3 seeds paired across noise levels | `p_gap_s15_s25` | 0.0064 | significant |
| clean-minus-blind-spot gap at sigma 25 vs the same gap at sigma 50 | PSNR, 1600 scenes, 3 seeds paired across noise levels | `p_gap_s25_s50` | 0.0617 | not significant |
| Noise2Noise-minus-blind-spot gap at sigma 15 vs the same gap at sigma 50 | PSNR, 1600 scenes, 3 seeds paired across noise levels | `p_gapn2n_s15_s50` | 0.000147 | significant |
| Noise2Noise-minus-blind-spot gap at sigma 15 vs the same gap at sigma 25 | PSNR, 1600 scenes, 3 seeds paired across noise levels | `p_gapn2n_s15_s25` | 0.00208 | significant |
| Noise2Noise-minus-blind-spot gap at sigma 25 vs the same gap at sigma 50 | PSNR, 1600 scenes, 3 seeds paired across noise levels | `p_gapn2n_s25_s50` | 0.00599 | significant |
| clean-minus-blind-spot gap at sigma 15 vs the same gap at sigma 50 | SSIM, 1600 scenes, 3 seeds paired across noise levels | `p_gap_s15_s50_ssim` | 0.552 | not significant |
| clean-minus-blind-spot gap at sigma 15 vs the same gap at sigma 25 | SSIM, 1600 scenes, 3 seeds paired across noise levels | `p_gap_s15_s25_ssim` | 0.0475 | significant |
| clean-minus-blind-spot gap at sigma 25 vs the same gap at sigma 50 | SSIM, 1600 scenes, 3 seeds paired across noise levels | `p_gap_s25_s50_ssim` | 0.268 | not significant |
| Noise2Noise vs clean target | PSNR, sigma 25, 100 scenes, 3 seeds | `p_sc100_n2n_n2c` | 0.0268 | significant |
| Noise2Noise vs clean target | PSNR, sigma 25, 400 scenes, 3 seeds | `p_sc400_n2n_n2c` | 0.108 | not significant |
| Noise2Noise vs clean target | PSNR, sigma 25, 6400 scenes, 3 seeds | `p_sc6400_n2n_n2c` | 0.778 | not significant |
| clean target vs blind spot | PSNR, sigma 25, 100 scenes, 3 seeds | `p_sc100_n2c_n2s` | 0.000685 | significant |
| clean target vs blind spot | PSNR, sigma 25, 400 scenes, 3 seeds | `p_sc400_n2c_n2s` | 0.000244 | significant |
| clean target vs blind spot | PSNR, sigma 25, 6400 scenes, 3 seeds | `p_sc6400_n2c_n2s` | 0.000245 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 25, 100 scenes, 3 seeds | `p_sc100_n2n_n2s` | 0.000263 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 25, 400 scenes, 3 seeds | `p_sc400_n2n_n2s` | 0.000211 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 25, 6400 scenes, 3 seeds | `p_sc6400_n2n_n2s` | 0.00021 | significant |
| Noise2Noise-minus-clean difference at 100 scenes vs the same difference at 400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_deficit_sc100_sc400` | 0.0371 | significant |
| Noise2Noise-minus-clean difference at 100 scenes vs the same difference at 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_deficit_sc100_sc6400` | 0.132 | not significant |
| clean target, 100 scenes vs clean target, 400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2c_sc100_sc400` | 0.0224 | significant |
| clean target, 100 scenes vs clean target, 1600 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2c_sc100_sc1600` | 0.245 | not significant |
| clean target, 100 scenes vs clean target, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2c_sc100_sc6400` | 0.939 | not significant |
| clean target, 400 scenes vs clean target, 1600 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2c_sc400_sc1600` | 0.0996 | not significant |
| clean target, 400 scenes vs clean target, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2c_sc400_sc6400` | 0.199 | not significant |
| clean target, 1600 scenes vs clean target, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2c_sc1600_sc6400` | 0.447 | not significant |
| Noise2Noise, 100 scenes vs Noise2Noise, 400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc100_sc400` | 0.0127 | significant |
| Noise2Noise, 100 scenes vs Noise2Noise, 1600 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc100_sc1600` | 0.0353 | significant |
| Noise2Noise, 100 scenes vs Noise2Noise, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc100_sc6400` | 0.0152 | significant |
| Noise2Noise, 100 scenes vs Noise2Noise, 400 scenes | SSIM, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc100_sc400_ssim` | 0.0134 | significant |
| Noise2Noise, 100 scenes vs Noise2Noise, 6400 scenes | SSIM, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc100_sc6400_ssim` | 0.00811 | significant |
| Noise2Noise, 400 scenes vs Noise2Noise, 1600 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc400_sc1600` | 0.744 | not significant |
| Noise2Noise, 400 scenes vs Noise2Noise, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc400_sc6400` | 0.0407 | significant |
| Noise2Noise, 1600 scenes vs Noise2Noise, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n_sc1600_sc6400` | 0.16 | not significant |
| blind spot, 100 scenes vs blind spot, 400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_sc100_sc400` | 0.446 | not significant |
| blind spot, 100 scenes vs blind spot, 1600 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_sc100_sc1600` | 0.421 | not significant |
| blind spot, 100 scenes vs blind spot, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_sc100_sc6400` | 0.65 | not significant |
| blind spot, 400 scenes vs blind spot, 1600 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_sc400_sc1600` | 0.398 | not significant |
| blind spot, 400 scenes vs blind spot, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_sc400_sc6400` | 0.535 | not significant |
| blind spot, 1600 scenes vs blind spot, 6400 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_sc1600_sc6400` | 0.757 | not significant |
| blind spot, 100 scenes vs blind spot, 13600 scenes | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_sc100_sc13600` | 0.32 | not significant |
| clean target, PSNR slope on log2 scenes vs zero slope | sigma 25, 100 to 6400 scenes, 3 per-seed slopes | `p_slope_scene_n2c` | 0.385 | not significant |
| Noise2Noise, PSNR slope on log2 scenes vs zero slope | sigma 25, 100 to 6400 scenes, 3 per-seed slopes | `p_slope_scene_n2n` | 0.0254 | significant |
| Noise2Noise, PSNR slope on log2 scenes vs zero slope | sigma 25, 400 to 6400 scenes, 3 per-seed slopes | `p_slope_scene_n2n_from400` | 0.0407 | significant |
| blind spot, PSNR slope on log2 scenes vs zero slope | sigma 25, 100 to 6400 scenes, 3 per-seed slopes | `p_slope_scene_n2s` | 0.543 | not significant |
| Noise2Noise vs 4-shot-average target | PSNR, sigma 25, 1700 shots, 3 seeds, scene subsets differ | `p_b1700_n2n_avg4` | 0.205 | not significant |
| Noise2Noise vs 16-shot-average target | PSNR, sigma 25, 1700 shots, 3 seeds, scene subsets differ | `p_b1700_n2n_avg16` | 0.277 | not significant |
| 4-shot-average target vs 16-shot-average target | PSNR, sigma 25, 1700 shots, 3 seeds, scene subsets differ | `p_b1700_avg4_avg16` | 0.593 | not significant |
| Noise2Noise vs 4-shot-average target | PSNR, sigma 25, 6800 shots, 3 seeds, scene subsets differ | `p_b6800_n2n_avg4` | 0.62 | not significant |
| Noise2Noise vs 16-shot-average target | PSNR, sigma 25, 6800 shots, 3 seeds, scene subsets differ | `p_b6800_n2n_avg16` | 0.804 | not significant |
| 4-shot-average target vs 16-shot-average target | PSNR, sigma 25, 6800 shots, 3 seeds, scene subsets differ | `p_b6800_avg4_avg16` | 0.773 | not significant |
| Noise2Noise vs 4-shot-average target | PSNR, sigma 25, 13600 shots, 3 seeds, scene subsets differ | `p_b13600_n2n_avg4` | 0.517 | not significant |
| Noise2Noise vs 16-shot-average target | PSNR, sigma 25, 13600 shots, 3 seeds, scene subsets differ | `p_b13600_n2n_avg16` | 0.946 | not significant |
| 4-shot-average target vs 16-shot-average target | PSNR, sigma 25, 13600 shots, 3 seeds, scene subsets differ | `p_b13600_avg4_avg16` | 0.555 | not significant |
| Noise2Noise vs 4-shot-average target | SSIM, sigma 25, 1700 shots | `p_b1700_n2n_avg4_ssim` | 0.134 | not significant |
| Noise2Noise vs 16-shot-average target | SSIM, sigma 25, 1700 shots | `p_b1700_n2n_avg16_ssim` | 0.372 | not significant |
| 4-shot-average target vs 16-shot-average target | SSIM, sigma 25, 1700 shots | `p_b1700_avg4_avg16_ssim` | 0.501 | not significant |
| Noise2Noise vs 4-shot-average target | SSIM, sigma 25, 6800 shots | `p_b6800_n2n_avg4_ssim` | 0.474 | not significant |
| Noise2Noise vs 16-shot-average target | SSIM, sigma 25, 6800 shots | `p_b6800_n2n_avg16_ssim` | 0.85 | not significant |
| 4-shot-average target vs 16-shot-average target | SSIM, sigma 25, 6800 shots | `p_b6800_avg4_avg16_ssim` | 0.506 | not significant |
| Noise2Noise vs 4-shot-average target | SSIM, sigma 25, 13600 shots | `p_b13600_n2n_avg4_ssim` | 0.53 | not significant |
| Noise2Noise vs 16-shot-average target | SSIM, sigma 25, 13600 shots | `p_b13600_n2n_avg16_ssim` | 0.858 | not significant |
| 4-shot-average target vs 16-shot-average target | SSIM, sigma 25, 13600 shots | `p_b13600_avg4_avg16_ssim` | 0.578 | not significant |
| Noise2Noise vs blind spot | PSNR, sigma 25, 1700 shots, 3 seeds, scene subsets differ | `p_b1700_n2n_n2s` | 0.000304 | significant |
| 4-shot-average target vs blind spot | PSNR, sigma 25, 1700 shots, 3 seeds, scene subsets differ | `p_b1700_avg4_n2s` | 8.88e-05 | significant |
| 16-shot-average target vs blind spot | PSNR, sigma 25, 1700 shots, 3 seeds, scene subsets differ | `p_b1700_avg16_n2s` | 7.43e-06 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 25, 6800 shots, 3 seeds, scene subsets differ | `p_b6800_n2n_n2s` | 0.000636 | significant |
| 4-shot-average target vs blind spot | PSNR, sigma 25, 6800 shots, 3 seeds, scene subsets differ | `p_b6800_avg4_n2s` | 4.94e-05 | significant |
| 16-shot-average target vs blind spot | PSNR, sigma 25, 6800 shots, 3 seeds, scene subsets differ | `p_b6800_avg16_n2s` | 0.000134 | significant |
| Noise2Noise vs blind spot | PSNR, sigma 25, 13600 shots, 3 seeds, scene subsets differ | `p_b13600_n2n_n2s` | 6.84e-05 | significant |
| 4-shot-average target vs blind spot | PSNR, sigma 25, 13600 shots, 3 seeds, scene subsets differ | `p_b13600_avg4_n2s` | 0.00159 | significant |
| 16-shot-average target vs blind spot | PSNR, sigma 25, 13600 shots, 3 seeds, scene subsets differ | `p_b13600_avg16_n2s` | 0.000382 | significant |
| Noise2Noise vs blind spot | SSIM, sigma 25, 1700 shots | `p_b1700_n2n_n2s_ssim` | 0.000335 | significant |
| 4-shot-average target vs blind spot | SSIM, sigma 25, 1700 shots | `p_b1700_avg4_n2s_ssim` | 0.000113 | significant |
| 16-shot-average target vs blind spot | SSIM, sigma 25, 1700 shots | `p_b1700_avg16_n2s_ssim` | 4.14e-05 | significant |
| Noise2Noise vs blind spot | SSIM, sigma 25, 6800 shots | `p_b6800_n2n_n2s_ssim` | 0.000726 | significant |
| 4-shot-average target vs blind spot | SSIM, sigma 25, 6800 shots | `p_b6800_avg4_n2s_ssim` | 0.000277 | significant |
| 16-shot-average target vs blind spot | SSIM, sigma 25, 6800 shots | `p_b6800_avg16_n2s_ssim` | 0.000488 | significant |
| Noise2Noise vs blind spot | SSIM, sigma 25, 13600 shots | `p_b13600_n2n_n2s_ssim` | 0.000744 | significant |
| 4-shot-average target vs blind spot | SSIM, sigma 25, 13600 shots | `p_b13600_avg4_n2s_ssim` | 0.00166 | significant |
| 16-shot-average target vs blind spot | SSIM, sigma 25, 13600 shots | `p_b13600_avg16_n2s_ssim` | 0.00142 | significant |
| Noise2Noise, 1700 shots vs Noise2Noise, 13600 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n_b1700_b13600` | 0.516 | not significant |
| 4-shot-average target, 1700 shots vs 4-shot-average target, 13600 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_avg4_b1700_b13600` | 0.597 | not significant |
| 16-shot-average target, 1700 shots vs 16-shot-average target, 13600 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_avg16_b1700_b13600` | 0.32 | not significant |
| blind spot, 1700 shots vs blind spot, 13600 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2s_b1700_b13600` | 0.218 | not significant |
| Noise2Noise, 100 scenes (200 shots) vs blind spot, 13600 scenes (13600 shots) | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n100_n2s13600` | 0.000533 | significant |
| Noise2Noise, 100 scenes (200 shots) vs blind spot, 13600 scenes (13600 shots) | SSIM, sigma 25, 3 seeds, scene subsets differ | `p_n2n100_n2s13600_ssim` | 0.00157 | significant |
| Noise2Noise, 100 scenes (200 shots) vs 16-shot-average target, 100 scenes (1700 shots) | PSNR, sigma 25, 3 seeds, same scenes | `p_n2n100_avg16b1700` | 0.0234 | significant |
| Noise2Noise, 100 scenes (200 shots) vs 4-shot-average target, 1700 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n100_avg4b1700` | 0.00112 | significant |
| Noise2Noise, 100 scenes (200 shots) vs Noise2Noise, 1700 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n100_n2nb1700` | 0.00576 | significant |
| Noise2Noise, 400 scenes (800 shots) vs 16-shot-average target, 1700 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n400_avg16b1700` | 0.162 | not significant |
| Noise2Noise, 400 scenes (800 shots) vs 4-shot-average target, 1700 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n400_avg4b1700` | 0.346 | not significant |
| Noise2Noise, 400 scenes (800 shots) vs Noise2Noise, 1700 shots | PSNR, sigma 25, 3 seeds, scene subsets differ | `p_n2n400_n2nb1700` | 0.626 | not significant |
| clean target vs 16-shot-average target | PSNR, sigma 25, 100 scenes, 3 seeds, same scenes | `p_sc100_n2c_avg16` | 0.11 | not significant |
| clean target vs 16-shot-average target | PSNR, sigma 25, 400 scenes, 3 seeds, same scenes | `p_sc400_n2c_avg16` | 0.0368 | significant |
| non-local means vs wavelet shrinkage | sigma 15 | `-` |  | untestable |
| non-local means vs wavelet shrinkage | sigma 25 | `-` |  | untestable |
| non-local means vs wavelet shrinkage | sigma 50 | `-` |  | untestable |
| Noise2Noise vs clean target and other methods | three qualitative test images, sigma 50, 1600 scenes, seed 0 | `-` |  | untestable |
| few training scenes vs many training scenes | sigma 15 and 50 | `-` |  | untestable |
| averaged targets vs Noise2Noise or blind spot | sigma 15 and 50 | `-` |  | untestable |
| Noise2Noise with fewer than 100 scenes vs Noise2Noise with more scenes | sigma 25 | `-` |  | untestable |
| clean target vs strategies that use camera shots | equal camera-shot budget | `-` |  | untestable |
| Noise2Noise vs clean target or blind spot | real camera noise | `-` |  | untestable |
| the four training targets vs DnCNN, BM3D or other blind-spot variants | any | `-` |  | untestable |
