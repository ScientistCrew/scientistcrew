# Figure `qual`

Files: `paper/figures/qual.py` writes `qual.pdf`, `qual.png` and `qual.layout.json`. Width: one column.

## Include width (open layout fix, belongs in `paper/04_results.tex`)

The figure is drawn 3.25 in wide, with all text at 7.5 pt. It must be included with `width=\linewidth`. At
`0.88\linewidth` (found by the layout inspector on page 3) the text prints at about 7 pt or less and the crops shrink,
so grain, blur and blockiness are harder to see. Change that one `\includegraphics` width, rebuild and recheck the
column breaks. The figure task did not edit the `.tex` file, which is outside its allowed folders.

## Caption (LaTeX, every number tagged)

Outputs on one test image at noise level 50\src{sigma_high} (learned models trained on
1,600\src{scenes_e1} scenes, seed 0\src{qual_seed}). The first tile is the clean test image; the other tiles enlarge
its boxed central region, chosen by position only, with no contrast or sharpness changes. The numbers are whole-image
PSNR, and the frames mark the three learned models. The image sits at the 10\src{qual_pct_low}th percentile of the
per-image Noise2Noise-minus-clean-target PSNR difference, so it is a hard case for noisy targets but not the worst
one. Noise2Noise and clean-target outputs look alike (bracket: size of their PSNR difference). The blind-spot output
is grainier and scores lower, and non-local means (blurred) and wavelet shrinkage (blocky) score lower still. This
single image from one seed is an illustration, without error bars, and adds no evidence beyond the tables.

## What the figure shows

- Row 1: clean image, wide view, with the detail box; clean image, crop; noisy input, labelled "Noisy input, level 50";
  wavelet shrinkage.
- Row 2: non-local means; blind spot; Noise2Noise; clean target; bracket under the last two.
- Image: test index 98 (`results/qual/098_*.png`, picked from `results/qual/cases.json` by its percentile).
- Crop: central 96 x 72 pixels of the 256 x 256 image, same pixels for every method, enlarged by pixel repetition.
- Labels: each name line sits on a fixed baseline, so lines align across a row whether or not they have descenders.
- Colour roles: Noise2Noise (the series treated as ours) has an accent name and frame; blind spot has a partner-colour
  frame; clean target has a reference-gray frame. The other tiles have no frame.

## Values shown

| shown | value | recipe key |
|---|---|---|
| noise level | 50 | `sigma_high` |
| noisy input, PSNR | 14.46 dB | `qual_psnr_noisy_p10` |
| wavelet shrinkage, PSNR | 27.96 dB | `qual_psnr_wavelet_p10` |
| non-local means, PSNR | 28.11 dB | `qual_psnr_nlm_p10` |
| blind spot, PSNR | 29.07 dB | `qual_psnr_n2s_p10` |
| Noise2Noise, PSNR | 30.77 dB | `qual_psnr_n2n_p10` |
| clean target, PSNR | 30.86 dB | `qual_psnr_n2c_p10` |
| bracket, "dB apart" (magnitude; the recipe is negative) | 0.09 dB | `qual_diff_p10` |

Caption only: 1,600 scenes (`scenes_e1`), seed 0 (`qual_seed`), percentile 10 (`qual_pct_low`).

## Differences from the plan

- The noise level is in the noisy tile's label, not in a tag on the first tile. On the printed page the tag read as
  calling the clean image noisy, covered the top of that image and nearly touched the detail box. The PSNR line of the
  noisy tile stays on the same baseline as the wavelet shrinkage one.
- Labels use the names in `notation.md`: "Noisy input", "Wavelet shrinkage" and "Non-local means" (the plan had
  "Noisy", "Wavelet" and "NL means").
- The "Blind spot" and "Clean target" names are in neutral text because the partner colour and reference gray fail the
  4.5:1 contrast check for small text. Their role colour is on the tile frame, so the clean target also has a frame.
- The caption draft's "under 0.1 dB" and "more than 1 dB" are left out: those thresholds have no recipe key. The
  figure prints the values.

## Reading notes for the writer

- At print size the clearest differences are blocky wavelet and blurred non-local means. The blind-spot grain is
  subtler. All outputs lose some of the fine court lines visible in the clean image crop.
