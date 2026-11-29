# Figure `teaser` (Figure 1, full width, use `figure*`)

Script: `paper/figures/teaser.py`. Output: `paper/figures/teaser.pdf` (also `.png`, `.layout.json`). 2.8 in tall.

## Caption

Against a fine-tuned FPN (MiT-B2), only one region-boundary reversal survives correction: the linear head with the
fewest labels, on the thin band. (a) Methods on a frozen DINOv2 backbone minus the FPN (star at the origin), in points
on 3,669 test images, one column per label budget: region IoU across; boundary IoU (13 px, top) or thin boundary IoU
(5 px, bottom) up. All planes share their limits. Large markers are means over three seeds and small dots the
seed-paired differences; there are no error bars. Shaded: a reversal in means (higher region IoU and a lower boundary
score than the FPN). A ring marks a reversal with both differences at p < 0.05 (paired t-test over three seeds): solid
if both stay below 0.05 after Holm correction over the budgets, dashed if only uncorrected. An arrow's length is the
gain of StemFuse over the convolutional head on that row's score, significant only uncorrected (n.s.: not even then; no
arrow). (b) A crop of the median image by StemFuse minus convolutional head boundary IoU (13 px; 100 labels, seed 0),
taken where those two masks differ most: predictions (solid) over the ground truth (dashed), with each method's
whole-image boundary IoU (13 px). It illustrates a single image.

## Recipe keys for the numbers in the caption

| in the caption | key |
|---|---|
| 3,669 test images | `n_test` |
| 13 px, 5 px | `cfg_boundary_px`, `cfg_boundary_px_thin` |
| three seeds | `n_seeds` |
| 100 labels, seed 0 in (b) | `qual_budget`, `qual_seed` |
| budgets (plane titles) | `n_labels_b25`, `n_labels_b100`, `n_labels_b400`, `n_labels_b3680` |
| median image (not printed) | `qual_percentile_p50` |
| rings (not printed) | `p_...` and `p_holm_...` for `iou`, `biou`, `bthin` `_<method>_vs_fpn_mitb2_b<n>` |
| gains, uncorrected only (not printed) | `p_` and `p_holm_` `<biou|bthin>_stemfuse_vs_dino_head_b<n>` |

## What the figure shows

Message: light heads on frozen DINOv2 can lead a fine-tuned FPN on region IoU yet trail it on a boundary score, and
StemFuse raises the convolutional head's thin boundary IoU at 100, 400 and 3,680 labels, not at 25.

Values are rounded here for reading; the script takes each one from `sf.recipe`.

### (a) Difference from FPN (MiT-B2) in points: region IoU / boundary IoU / thin boundary IoU (3-seed means)

Keys: `diff_<iou|biou|bthin>_<method>_vs_fpn_mitb2_b<n>`; dots `seeddiff_..._s0` to `_s2`.

| method (`<method>`) | 25 labels | 100 labels | 400 labels | 3,680 labels |
|---|---|---|---|---|
| Linear head (`dino_linear`) | +1.3 / −2.3 / −3.1 | +0.2 / −2.9 / −3.0 | 0.0 / −3.2 / −3.4 | −1.0 / −5.7 / −5.8 |
| Convolutional head (`dino_head`) | +2.3 / +1.4 / −0.5 | +0.6 / −0.4 / −1.4 | +0.9 / +0.9 / 0.0 | +0.3 / +0.1 / −0.6 |
| StemFuse (`stemfuse`) | +2.1 / +1.3 / −0.4 | +0.8 / +0.4 / −0.3 | +1.0 / +1.6 / +1.2 | +0.3 / +0.6 / +0.4 |

Rings: solid on the linear head at 25 labels (thin band); dashed on the linear head at 25 labels (13 px band) and on
the convolutional head at 100 and 3,680 labels (thin band). No other rings.

### Gain numbers: StemFuse minus convolutional head, points

Keys: `diff_<biou|bthin>_stemfuse_vs_dino_head_b<n>`, `p_<biou|bthin>_stemfuse_vs_dino_head_b<n>`.

| row | 25 labels | 100 labels | 400 labels | 3,680 labels |
|---|---|---|---|---|
| Boundary IoU, 13 px | −0.1 n.s. | +0.9 n.s. | +0.7 | +0.5 |
| Thin boundary IoU, 5 px | +0.1 n.s. | +1.1 | +1.1 | +0.9 |

### (b) Crops

`results/qual/Bengal_67_{image,gt,fpn_mitb2,dino_head,stemfuse}.png`; the case is the middle percentile in
`results/qual/cases.json`. Tiles: image with the crop box; FPN (MiT-B2), convolutional head and StemFuse contours over
the ground truth. The crop is the 160 px square (on the 448 px image) with the most pixels where the StemFuse and
convolutional-head masks differ, ties to the top-most then left-most window (same rule as `qual.py`).

Whole-image boundary IoU (13 px) on the tiles, keys `qual_biou_<method>_p50`: FPN 65.8, convolutional head 70.7,
StemFuse 71.7.

## Notes for the writer

- Name the band. The only reversal against the FPN that survives Holm correction is on thin boundary IoU; on boundary
  IoU the linear head's reversal at 25 labels holds only uncorrected.
- The StemFuse gain at 100 labels is significant (uncorrected) on thin boundary IoU only. No gain on either band stays
  below 0.05 after Holm correction.
- There is no ring at 400 labels, and StemFuse has none at any budget. A missing ring does not show that a method
  matches the FPN.
- The gain belongs to StemFuse as a whole: its decoder also differs from the convolutional head (ledger
  `stem_gain_not_isolated`). Do not credit the stem alone.
- An arrow's length (its two end heights) is the gain. Its horizontal position carries no data: it stands just right of
  the two means, moved further where a seed dot would sit under it. Thin gray ticks lead back to the two markers.
- The single image does not show a method difference; on this measure StemFuse is behind the convolutional head in two
  of the five fixed-rule cases (`qual_biou_diff_p10`, `qual_biou_diff_p30`; see the qualitative grid).
- The two frozen-feature crops stay similar at print size; do not rest a claim on the visual difference.

## Departures from the plan

- Two rows of planes (13 px above, 5 px below) instead of one, at 2.8 in tall.
- Rings are solid for Holm-corrected reversals and dashed for uncorrected ones. They are thin, unfilled and drawn above
  every mean marker, so each reads as a complete circle centred on the method it marks, also where the StemFuse marker
  is close.
- Gain arrows are vertical and stand beside each pair. A gain that is not significant has no arrow; a short leader
  joins its number to the pair, and the number is moved right of the region IoU zero line where that line would cross
  it.
- The quadrant label reads "Reversal in means" and sits in the thin-band plane at 3,680 labels.
- The key takes two rows.
- (b) is headed "One image, 100 labels"; its tiles are the image, FPN, convolutional head and StemFuse (no separate
  ground-truth tile), and the prediction tiles print whole-image boundary IoU.
