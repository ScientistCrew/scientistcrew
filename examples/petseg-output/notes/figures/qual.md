# Figure `qual` (column width, qualitative grid)

Script: `paper/figures/qual.py`. Output: `paper/figures/qual.pdf` (also `.png`, `.layout.json`).

## Caption

Five test images at fixed percentiles of the per-image 13 px boundary IoU difference, StemFuse minus convolutional
head (columns), a rule fixed before looking at any image. The convolutional head is the baseline with the highest mean
region IoU at 100 labels; FPN (MiT-B2) is higher on mean boundary IoU. All masks come from the 100-label runs with
seed 0. The top row shows the image, its ground truth and the crop box; the other rows show each method's contour
(solid) over the ground truth (dashed white). Each column's square crop is the one where the masks of StemFuse and the
convolutional head differ most, so it need not reflect the whole-image score. Δ above each column is the difference in
points, computed from unrounded scores. Corner numbers are whole-image 13 px boundary IoU (%); bold and a frame mark
the highest of the six methods in the column, which is StemFuse only in the median case. In that case, U-Net (scratch)
marks almost the whole crop as foreground, so only its left contour is visible. Each score is from one image and one
seed, so there are no error bars. The cases illustrate contour differences and are not evidence of a method difference.

## Recipe keys for the numbers in the caption

| in the caption | key |
|---|---|
| percentiles (column headings) | `qual_percentile_p10`, `qual_percentile_p30`, `qual_percentile_p50`, `qual_percentile_p70`, `qual_percentile_p90` |
| 13 px | `cfg_boundary_px` |
| 100 labels | `qual_budget` |
| seed 0 | `qual_seed` |
| FPN higher on mean boundary IoU (not printed) | `biou_fpn_mitb2_b100`, `biou_dino_head_b100` |
| head highest on mean region IoU among baselines (not printed) | `iou_dino_head_b100`, `iou_dino_linear_b100`, `iou_fpn_mitb2_b100`, `iou_unet_r34_b100`, `iou_unet_scratch_b100` |

## What the figure shows

Message: on five cases fixed by a percentile rule, StemFuse is behind the convolutional head in two and ahead in
three, and is the best of all six methods in only one.

Values as drawn (one decimal; boundary IoU 13 px in %, difference in points). Bold marks the highest of the six for
that case. Keys: `qual_biou_diff_p<pct>` and `qual_biou_<method>_p<pct>`. In the figure the cases are columns and the
methods are rows; the table below lists one case per line.

| percentile | case id | StemFuse minus convolutional head | U-Net (scratch) | U-Net (ResNet-34) | FPN (MiT-B2) | linear head | convolutional head | StemFuse |
|---|---|---|---|---|---|---|---|---|
| 10th | miniature_pinscher_73 | −5.4 | 20.5 | 40.9 | 52.4 | 47.0 | **61.3** | 55.9 |
| 30th | British_Shorthair_273 | −1.4 | 49.1 | **56.9** | 54.3 | 49.5 | 53.5 | 52.1 |
| 50th | Bengal_67 | +1.1 | 22.9 | 68.4 | 65.8 | 67.4 | 70.7 | **71.7** |
| 70th | miniature_pinscher_19 | +3.7 | 41.8 | 46.4 | **63.5** | 48.7 | 59.0 | 62.7 |
| 90th | chihuahua_39 | +7.7 | 44.1 | **61.9** | 49.6 | 46.7 | 49.5 | 57.2 |

Text inside the figure: column group labels "StemFuse behind" (10th, 30th) and "StemFuse ahead" (50th to 90th), each
with a rule; the left header "Percentile, Δ (points)"; row labels "Image and ground truth" and the six method names.

## Score boxes

- One corner per column, the same for all its method tiles: of the four corners, the one where the white boxes hide the
  fewest ground-truth and prediction contour pixels, summed over the six rows (a tie goes to a bottom corner). Each box
  is fitted to the digits and sits flush in the corner.
- Chosen: bottom left (10th, 30th), bottom right (50th, 70th), top left (90th). The boxes hide no contour in the 30th
  to 90th percentile columns.
- In the 10th percentile column all four corners hold contour. Bottom left hides the least, but a short stretch of
  outline is still covered in some rows there.

## Notes for the writer

- The figure does not explain the corner numbers, the bold frame or the line styles, so the caption has to.
- Corners are not always at the bottom (top left in the 90th percentile column): write "corners", not "bottom corners".
- Corner scores describe the whole image, while the tiles show one crop chosen where two of the methods disagree
  most. Do not read a score off the crop, and do not present the crops as typical of either method.
- The crop rule is the one in `teaser.py` (Figure 1(b)). The crop side is a constant of the two figure scripts and has
  no recipe, so the caption does not print it.
- The script stops the build if StemFuse is no longer the best of the six in the median case alone, or if U-Net
  (scratch) no longer marks almost the whole median crop as foreground (both are stated in the caption).
- For text contrast, coloured method names and differences use a darker shade of the theme colour. A bar beside each
  method name carries the exact contour colour.
- Ground truth is white dashes over a continuous dark edge. No contour is drawn along an image border.
