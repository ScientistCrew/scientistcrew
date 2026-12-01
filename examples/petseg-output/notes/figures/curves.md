# Figure `curves`

Files: `paper/figures/curves.py`, `curves.pdf`, `curves.png`. Single column (`figure`, `width=\linewidth`).

## Caption

Test scores against the number of labeled images (log scale), each score on its own vertical range: region IoU, boundary IoU (13 px band) and thin boundary IoU (5 px band). Markers are means over three seeds on 3,669 test images, with sample standard deviation bars that are mostly smaller than the markers; at each label budget, methods other than StemFuse are shifted slightly sideways to limit overlap. U-Net (scratch), which scores far lower, is omitted. From 25 to 3,680 labeled images, the frozen-feature methods and the FPN gain more points on both boundary scores than on region IoU, but the frozen-feature methods recover a larger share of their shortfall from a perfect score on region IoU than on boundary IoU.

## What it shows

Mean test score (%) at 25 / 100 / 400 / 3,680 labels. Values are rounded here for reading; the script takes each one from `sf.recipe`.

Keys: `iou_<method>_b<n>`, `biou_<method>_b<n>`, `bthin_<method>_b<n>`; error bars `<metric>_std_<method>_b<n>` (every one is below 1 point). Budgets: `n_labels_b<n>`.

| Method (`<method>`) | Region IoU | Boundary IoU, 13 px | Thin boundary IoU, 5 px |
|---|---|---|---|
| U-Net (ResNet-34) (`unet_r34`) | 84.6 / 89.1 / 90.5 / 92.0 | 46.1 / 51.9 / 54.3 / 58.1 | 22.8 / 26.2 / 27.9 / 31.2 |
| FPN (MiT-B2) (`fpn_mitb2`) | 89.0 / 91.4 / 91.9 / 93.2 | 52.1 / 55.6 / 57.2 / 60.7 | 26.0 / 28.1 / 29.4 / 32.6 |
| Linear head (`dino_linear`) | 90.2 / 91.5 / 91.9 / 92.2 | 49.7 / 52.7 / 54.0 / 55.0 | 23.0 / 25.0 / 26.1 / 26.8 |
| Convolutional head (`dino_head`) | 91.3 / 92.0 / 92.8 / 93.5 | 53.5 / 55.1 / 58.1 / 60.8 | 25.5 / 26.6 / 29.5 / 32.0 |
| StemFuse (`stemfuse`) | 91.1 / 92.2 / 92.9 / 93.5 | 53.3 / 56.0 / 58.8 / 61.3 | 25.6 / 27.8 / 30.6 / 32.9 |

The caption's last sentence rests on values that are not plotted as such: `gain_<metric>_<method>_b25_to_b3680` with tests `p_gain_biou_vs_iou_<method>` and `p_gain_bthin_vs_iou_<method>` (`fpn_mitb2`, `dino_linear`, `dino_head`, `stemfuse`; all below 0.05, uncorrected), and `shortfall_removed_iou_<method>_b25_to_b3680` against `shortfall_removed_biou_<method>_b25_to_b3680` (`dino_linear`, `dino_head`, `stemfuse`). "Far lower" for U-Net (scratch) rests on `<metric>_unet_scratch_b<n>`.

## Reading and layout notes

- Message: every pretrained method scores far lower on boundary IoU than on region IoU (compare the y ranges), and all curves rise with more labels.
- This is the revised design, not the two-panel full-width chart in `plan.json`: the review revision dropped the gain panel and gave each score its own y range (`.scientistcrew/reviews/response1.md`, item 7).
- Legend above the panels, filled column by column: U-Net (ResNet-34) and convolutional head share the first column, FPN and linear head the second, and StemFuse is in the third.
- Method names follow `.scientistcrew/notation.md`; the house style capitalizes "Linear head" and "Convolutional head" in the legend.
- StemFuse sits exactly on the budget ticks; the other four methods are shifted by at most 0.08 decades.
- Markers: StemFuse circle, convolutional head square, linear head triangle, FPN star, U-Net (ResNet-34) diamond.
