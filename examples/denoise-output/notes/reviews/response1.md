# Response to review0 (revision 1)

State of the checks: main text is 4 pages; every tagged number recomputes; lint reports no flags; consistency reports no errors (the remaining warnings are scope words in claims the ledger supports); figlint and cite verify pass.

Two limits shaped several answers. The number caps of style.md (two in the abstract, three in the introduction, two per results paragraph and in the closing section) mean some settings are named in words, with the values in the title, tables and captions. The 4-page limit meant tightening text throughout.

## Required changes

- **1. Scope the headline.** Done. The new title names Noise2Noise, 100 and 13,600 scenes, the basic masked-pixel blind-spot model and sigma = 25. The abstract, Figure 1 caption, Sec. 4.2 and the conclusion name the variant, and the abstract and conclusion add "this training length". All Figure 1 slogans, badges and "1/68 the shots" are gone, as are the slogan run-in and contribution heads. Sec. 1 and Sec. 4.2 present 100 versus 13,600 scenes as following from the flat curve and the equal-scene deficit, and say that no exchange rate or break-even point is measured.
- **2. Under-training and what differs between arms.** Done. Sec. 3 replaces "Little differs" with the differences (input swap; masked input; loss on only 2% of pixels, so equal iterations and batches do not give the same training signal; unmasked test input). Sec. 4.2 and Limitations say that convergence, longer training and other mask rates were not tested, that under-training may explain part of the deficit, and that the flat curve cannot separate this from a limit of the objective. Sec. 4.1 adds the wavelet-shrinkage deficit at sigma = 15 (PSNR, not SSIM). Sec. 4.2 notes that the whole-pool blind spot is also below non-local means in mean PSNR, tested only at 1,600 scenes (inconclusive; SSIM favors the blind spot). "Inconclusive" is backed by a new one-sample equivalence recipe (`ptost_s25_n2s_nlm`).
- **3. Prior work.** Done, using only the reading cards. Sec. 2 states the Lehtinen parity report, the Noise2Void moderate drop (not cited for the training-free comparison), and Laine et al.'s on-par result for i.i.d. Gaussian noise, concludes that our deficit describes one variant, and states the increment. Sec. 4.2 puts the 100-scene penalty next to Klug et al. (sample complexity) and the flat stretch next to the scaling-law study, says how the setups differ, and claims neither confirmation nor contradiction. No first-comparison claim, and nothing about an unverified budget study.
- **4. What the shot-budget experiment shows.** Done. Sec. 4.3 says each strategy changes by at most 0.09 dB (`range_budget_multi_max`), the budgets do not discriminate and give no allocation rule, and 400-scene Noise2Noise is already equivalent to the 1,700-shot settings. The same-scene gain at 100 scenes is reported (text; the 0.20 dB and the every-seed sign in the Table 4 caption). The new same-scene test at 400 scenes (`p_sc400_n2n_avg16`, `ptost_sc400_n2n_avg16`) finds the two equivalent. Sec. 4.3 states the equivalence of 400-scene Noise2Noise with the 100-scene 16-shot run and that stopping at a second shot is not shown to be best. The "guidance" contribution is merged and reduced.
- **5. Three outcomes.** Done. Sec. 3 defines different, equivalent and inconclusive (not exclusive), and "tie" as the no-ranking rule, with the margin described as our convention near the largest seed sd. The abstract and Sec. 4.3 heading say the multi-shot means are within the margin and unranked, with all pairs equivalent only at 1,700 shots. In words, because of the caps; the Figure 1 label prints the computed span (0.11 dB). Table 4 names the inconclusive pairs. Sec. 4.1 names 400 and 6,400 scenes. Sec. 4.2 and Table 3 report that 400 scenes is significantly above 6,400 (0.06 dB) while equivalent. The Table 2 caption says bold does not imply equivalence.
- **6. Settings by value.** Mostly done: sigma = 25 and 1,600 scenes are in the abstract, and "There", "middle level", "fewest scenes" and "this one" are gone. Where the number caps would be exceeded, the text still says "smallest budget" (abstract), "lowest and highest" noise levels, and "whole pool"; the title, Figure 1 and tables carry the values.
- **7. Conclusion.** Done within the two-number cap: it prints the 1.99 dB lead and sigma = 25, states the larger equal-budget deficit as "by even more" with a pointer to Table 4 (the 2.14 to 2.33 dB range is in Sec. 4.3), draws the "So" from these, and gives parity its own sentence with its scope. The 400-scene premise is dropped.
- **8. Fixed-input reference.** Done in Sec. 3, Sec. 4.1 and Limitations (fresh-noise supervised training not run). Sec. 4.1 says the reference varies across scene counts without a steady order and that Table 2 uses its lowest mean; the 0.22 dB span is in the Table 3 caption.
- **9. Parity first and contributions.** Done. The noise-level subsection and its table open Results; the contributions are shot-counted comparison, parity with scope, and scene count with shot budget; the repeated Sec. 2 sentence is cut.
- **10. Reconstructable arms.** Done. Table 1 has an input column and writes the averaged targets as clean plus noise with sigma/2 and sigma/4; the simulated-target sentence is rewritten; the three experiments are introduced together by name; "Data are fixed too" is deleted; the year is 2027.

## Optional changes

- **Figure 1.** Decluttered, caption shortened, pooling stated, averaged markers offset, gray non-local means line added.
- **Figure 2.** Replaced by a scene-count table (new Table 3), which shows the values that appeared in no table and saves space.
- **Figure 3.** "Hard for noisy targets" removed, the 0.09 dB gap and the flat crop stated, tiles labelled "wide view" and "crop", landscape crops to save height. The 10th-percentile case is kept; the median case was not added for lack of space.
- **Per-image consistency.** Added: Noise2Noise on 100 scenes is higher on all 200 test images after averaging over seeds (`nimg_n2n100_gt_n2s13600`; it reads the .npz files with `np.load`).
- **Pairing and interval.** Sec. 3 says tests pair by seed even where subsets differ. The Table 2 caption gives the paired interval for Noise2Noise minus clean target at sigma = 25. Unpaired tests were not added.
- **Setup facts.** Added: one crop and flip per batch, possible self-replacement at the border, scoring at the last iterate without validation, U-Net widths, non-local means filter strength, and the distribution and noise-map reuse of the simulated averages.
- **Classical comparison.** "Untuned; BM3D not run" is next to the margin; "although those get the true sigma" is replaced by matching to the noise level.
- **Static, aligned scene.** Stated in Sec. 1 and the conclusion.
- **Noise dependence.** Named in contribution 2.
- **Run-in heads.** Rewritten as claims; the clean target's initial rise and the SSIM order are stated.
- **PSNR and wording.** PSNR is expanded at first use, "same images" is now "equal number of scenes", and Noise2Noise is cited directly.
- **Tables.** Budgets are grouped and headers fit one line. Bold stays on method names under one stated rule in all three result tables, because the table tool can bold only a single best value, not all values within the margin.

## Points not changed

- **ScientistCrew sentence.** Kept, as the area chair directed; anonymity is for the authors to decide.
- **Missing venue fields.** refs.bib is not hand-edited.
- **Cost of a K-shot arm.** Already explained by the Table 1 caption.
- **Rounding-effect estimate, recalled Noise2Void figure, expectations at other noise levels.** Not stated: no recipe, verified source or run supports them.
- **Longer training, other mask rates, fresh-noise supervision, stronger baselines.** Cannot be run; covered by narrowed claims and Limitations.
- **Dropping Figure 3.** Kept, as the brief asks for the case.
- **K-shot equation, optimizer details in running text, crops per scene.** Not added for space and the number caps; the target formula is in Sec. 3 and Table 1, and optimizer settings stay in the Table 1 caption.

## Reviewer questions

- **Had the blind spot converged, and are there longer runs or other mask rates?** No convergence check, longer run or other mask rate exists in the repository; stated as a limitation.
- **What explains the clean-target variation and the plateau near 30.3 dB?** Not tested; we report the variation and attribute neither.
- **Was the 0.2 dB margin fixed in advance?** Nothing in the repository shows this, so the paper does not claim it.
- **Does the 100-scene 16-shot gain appear in every seed and in SSIM?** Every seed in PSNR (`seeddiff_n2n_avg16_n100_max`). Table 4 shows the SSIM means; no SSIM test was added or claimed.
- **Inputs of the clean and averaged arms?** The first noisy shot (Table 1).
- **Which pairs pass equivalence at the larger budgets?** All except those named in the Table 4 caption.
- **Parity versus the need for more examples?** Sec. 4.2 reports the 100-scene penalty beside that finding without claiming agreement.
- **Why fixed noise for the reference?** It is what the training code does; parity is limited to that reference.
- **When is a second shot cheaper, and what happens at sigma 15 or 50 with more scenes?** The paper counts shots only, conditions the advice on a static, aligned scene, and says scene and budget tests use one noise level.
- **Fraction of images won?** All 200 (see above).

## Files changed outside the text

- `paper/sources.py`: new recipes for the 400-scene same-scene test, the 100-scene seed sign, the 400 versus 6,400 gap, the per-image count, the largest budget range, the blind-spot equivalence test and the sqrt(K) factors.
- `.scientistcrew/`: table specs, `outline.json` and `figures/plan.json` (scene figure replaced by a table), and two new ledger claims.
- Unused leftovers that can be deleted: `.scientistcrew/tables/probe.json` and `paper/table_probe.tex` (a scratch table I created while testing the table tool; not included in the paper), and the old `paper/figures/scenes.*`.
