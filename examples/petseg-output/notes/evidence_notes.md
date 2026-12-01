# Evidence notes

Source: `paper/sources.py` (values in `.scientistcrew/numbers.md`). IoU = foreground IoU, BIoU = 13 px boundary IoU,
thin = 5 px. Values in %, gaps in points, 3-seed means unless stated. Rounded here for reading only. No significance
test has been run; that is the statistician's job.

One-time checks (temporary recipes, since removed): per-image array means match `runs.jsonl` up to float rounding;
the five qualitative cases reproduce from the arrays under the stated rule; `cases.json` scores match the arrays.

## What the data supports

1. **Frozen DINOv2 + conv head leads both fine-tuned ImageNet models on IoU at all budgets** (8/8 pairs). Margin over
   FPN: +2.32, +0.63, +0.91, +0.26 at 25/100/400/3680. The lead over U-Net R34 is larger. (`diff_iou_dino_head_vs_*`)
2. **StemFuse leads both ImageNet models on IoU (8/8) and BIoU (8/8)**, not on thin (6/8: FPN is ahead at 25 and 100).
   BIoU over FPN: +1.27, +0.44, +1.64, +0.65. This is a cleaner "beats ImageNet on boundaries too" statement than the
   conv head allows, but per image it is close to a coin flip against FPN at 25, 100 and 3680 (see C3).
3. **Few labels:** all three DINOv2 methods exceed 90 IoU at 25 labels; FPN 88.99, U-Net R34 84.55, scratch 66.06.
4. **Scratch U-Net is far behind everywhere:** its smallest deficit to any other main method, over all budgets, is
   10.29 points IoU and 15.87 points BIoU.
5. **BIoU rises with every budget step for all six main methods** and never exceeds 61.33 (StemFuse, 3680).
6. **StemFuse over the conv head at 100/400/3680:** BIoU +0.88, +0.72, +0.51; thin +1.14, +1.14, +0.94; 3/3 seeds
   positive on both. IoU gain is negligible (+0.18, +0.10, +0.06). At 25: BIoU -0.13, IoU -0.23.
7. **Trained parameters:** conv head 1.57M, StemFuse 0.99M, U-Net 24.44M, FPN 26.08M, fine-tuned StemFuse 23.05M.
8. **Fine-tuning the backbone** is best of all ten configurations at 100 labels on IoU, BIoU and thin.

## Claims in brief.md, one by one

### Idea paragraph

- **"From 25 labels, better than a fine-tuned ImageNet U-Net does from 400": NARROWER, region IoU only.**
  Conv head@25 minus U-Net@400: IoU +0.78, **BIoU -0.84, thin -2.37**. Linear head loses even on IoU (-0.29). Does not
  extend to FPN: conv head@25 is below FPN@100 (-0.08) and FPN@400 (-0.60), and below U-Net@3680 (-0.71). In a paper
  about boundaries, the sentence as written is misleading unless it says "region IoU".
- **"Matches ImageNet models at the full set, training 1.6M instead of 24-26M": SUPPORTED on IoU and BIoU, not thin.**
  Conv head vs FPN@3680: IoU +0.26, BIoU +0.14, **thin -0.59**; ahead of U-Net on all three. Say "trained parameters":
  with the frozen backbone (22.06M) the conv-head model has 23.63M in total, close to the baselines. All models got the
  same 3,000 iterations with no convergence check, so full-set baselines may be under-trained (untested).
- **"Patch grid is 14 px wide, so boundaries are what frozen features miss": NOT SUPPORTED as cause; evidence points
  against it being specific.** No patch-size or resolution experiment exists. Models without a ViT patch grid are as
  low or lower at 3680: BIoU U-Net R34 58.15, FPN 60.69, conv head 60.82. Low BIoU is shared by all models here.
  The working title ("What frozen features miss") implies a contrast the data do not show. Do not write "because of
  the patch grid"; at most offer it as an untested hypothesis.
- **"Region IoU saturates while BIoU stays far from it": NARROWER** (see C2).
- **StemFuse under 1M trained parameters: SUPPORTED** (0.99M trained; 23.05M with backbone).
- **"Sharpens boundaries from about 100 labels; no help at 25": SUPPORTED against the conv head only.** Nothing was run
  between 25 and 100, so write "at 100, 400 and 3,680". At 25 the seeds disagree (2/3 positive; -1.00 to +0.53).

### "What we want to claim"

- **C1. "Frozen features beat ImageNet encoders at every budget with a light head": CONTRADICTED as written.**

  | frozen method, pairs won out of 8 | IoU | BIoU | thin |
  |---|---|---|---|
  | linear head | 6 | 2 | 1 |
  | conv head | 8 | 7 | 5 |
  | StemFuse | 8 | 8 | 6 |

  Conv head loses BIoU to FPN at 100 (-0.44) and thin to FPN at 25, 100, 3680. Its BIoU edge over FPN at 3680 (+0.14)
  is not same-sign on all seeds. Linear head is below FPN on BIoU at every budget (-2.31 to -5.65).
  Usable version: "on region IoU, a conv head on frozen DINOv2 is ahead at every budget, with the margin over FPN
  small at the full set; on boundary metrics the comparison with FPN is mixed." "U-Net from scratch far behind" holds.
  "Carry most of what segmentation needs" is rhetoric on one binary pet task.
- **C2. "Remaining error is concentrated at boundaries": NOT TESTED. Do not claim it.** Nothing localises errors (no
  error-vs-distance analysis; predicted masks for only five images). BIoU is below IoU by construction.
  - "IoU nearly flat": only for the DINOv2 methods and only in points. IoU gain 25 to 3680: linear 1.91, conv head
    2.15, StemFuse 2.45, **FPN 4.21, U-Net R34 7.47, scratch 15.67**.
  - "BIoU stays low and keeps rising": supported (gains 5.28 linear, 7.37 head, 8.01 StemFuse).
  - **Counter-reading a reviewer will raise:** as a share of the remaining shortfall (100 - score), IoU improves
    *more* than BIoU: head 24.8% vs 15.8%, StemFuse 27.5% vs 17.2%, linear 19.6% vs 10.5%
    (`shortfall_removed_*`). "Saturates" is about absolute points; say so.
- **C3. StemFuse over the conv head at 100/400/3680: SUPPORTED, but tone it down.**
  - "About one point of BIoU": overstated. It is 0.88, 0.72, 0.51 (average 0.70), shrinking with labels. "About one
    point" fits only thin BIoU. Write "0.5 to 0.9 points".
  - "Wins on most test images": a modest majority. Seed-averaged per image, BIoU wins at 100/400/3680: 62.3, 60.1,
    58.5% (losses 37.5, 39.7, 41.3%). Pooled image-seed pairs: 56.8, 58.1, 58.0%. Single runs at 100: 53.3 to 58.9%.
    At 25: 48.9%. State which definition is printed. Per-image spread dwarfs the mean (10th/90th percentile at 100:
    -3.06 / +4.84).
  - Wilcoxon: not in the repository. The brief's pooling of 3,669 x 3 treats repeats of one image as independent;
    prefer seed-averaged differences (n = 3,669) and say it measures test-image, not training-seed, variation.
  - **Only against the conv head.** Against FPN at 100: mean BIoU +0.44 but StemFuse wins only 48.1% of images, and
    FPN is ahead on thin BIoU in all 3 seeds (-0.29). Never write an unqualified "wins on most images".
  - **Attribution confound:** StemFuse and the conv head differ in the whole decoder (resolution, widths, depth,
    0.99M vs 1.57M), not just the stem. No run has the StemFuse decoder without stem features. Write "StemFuse
    (stem plus coarse-to-fine decoder)" and list this as a limitation.
  - "No gain at 25": supported; say it plainly.
- **C4. Ablations (100 labels only, 3 seeds):**
  - Four blocks over last block: **SUPPORTED** (BIoU +1.01, thin +0.86; 3/3 seeds). Note the last-block StemFuse is
    *below* the four-block conv head on BIoU (-0.13), so the stem's gain does not survive without multi-block features.
  - "Full resolution slightly better than 1/4 or 1/2": **WEAK.** BIoU +0.41 and +0.22; 3/3 seeds, but the smallest
    seed gaps are about 0.05-0.06, below StemFuse's seed std (0.46); thin vs 1/4 flips sign on one seed. Say "small
    differences, within seed variation". The first full-resolution stem block runs in all variants (the ablation
    changes how far the decoder goes). Recorded params of these two include unused blocks; used: 0.81M and 0.95M.
  - Fine-tuned backbone best BIoU, about 23M trained: **SUPPORTED** (BIoU +1.73 over frozen StemFuse and over the next
    best of all; thin +1.53 over StemFuse; 3/3 seeds on BIoU). It gains about twice what StemFuse gains over the conv
    head, which cuts against "frozen carries most". No fine-tuned DINOv2 without the stem and no other budget, so
    stem and fine-tuning cannot be separated.

### Setup facts

- Splits, shared subsets, 448 resize, foreground = pet + border band, schedule, loss, no validation: match the code.
  Also true and worth stating: 100-iteration warm-up; batches drawn with replacement.
- **"Boundary IoU follows Cheng et al.": needs a qualifier.** 13 px is 2.05% of the diagonal of the *resized* square
  (aspect not preserved), and the code does not count foreground edges on the image border as boundary. From outside
  knowledge the reference implementation zero-pads and does count them; verify before asserting either way.
- Timing: no recipes on purpose (shared GPUs).

## Qualitative figure

- The baseline was picked by highest **IoU** (conv head). On BIoU, FPN is the stronger baseline at 100 labels. Write
  "highest-IoU baseline".
- **Two** of five cases are losses against the conv head (10th: -5.40, 30th: -1.43), not only the 10th.
- Among all six methods StemFuse has the best BIoU in **only the 50th-percentile case**; U-Net R34 beats it in the 30th
  and 90th, FPN in the 70th. The caption must not suggest StemFuse is visibly best.

## Limits to state

One dataset, binary task, one backbone size, one resolution, 3 seeds, ablations at one budget, fixed learning rates
with no recorded tuning, no convergence check. Several gaps are small next to seed variation (largest seed std among
main cells: IoU 1.89, BIoU 1.73, both scratch U-Net at 25 labels; most other cells are well below 1).

## Story the data can carry (suggestion)

Frozen DINOv2 with a small decoder is strong on region IoU with few labels; boundary quality stays low for every model;
a full-resolution stem decoder gives a small, repeatable boundary gain over a patch-resolution head from 100 labels
(not at 25); fine-tuning gives a larger one at 100 labels at much higher trained-parameter cost. Experiments that would
be needed for the stronger story: error-vs-distance-to-contour, decoder-without-stem control, patch size/resolution
sweep, fine-tuned DINOv2 without stem, a second dataset.
