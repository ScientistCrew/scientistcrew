# Brief for the paper

## Working title
What frozen features miss: boundaries in label-efficient segmentation

## The idea in one paragraph
Segmentation labels are expensive, so practitioners want models that learn from a few dozen masks. We show that a
frozen self-supervised backbone (DINOv2 ViT-S/14) with a small trained head already segments pets from 25 labeled
images better than a fully fine-tuned ImageNet U-Net does from 400, and matches fully supervised ImageNet models at
the full training set while training about 1.6M parameters instead of 24-26M. What the frozen features miss is the
boundary: their patch grid is 14 pixels wide, so region IoU saturates while boundary IoU stays far from it. We add
StemFuse, a shallow convolutional stem run on the full-resolution image whose features are fused coarse to fine with
the frozen patch features (under 1M trained parameters). The stem sharpens boundaries once there are about 100 labels
or more; with 25 labels it does not help.

## What we want to claim
- Frozen DINOv2 features carry most of what pet segmentation needs: with a light head they beat fine-tuned ImageNet
  encoders (U-Net ResNet-34, FPN MiT-B2) at every label budget from 25 to 3,680 images, and a U-Net from scratch is
  far behind.
- The remaining error is concentrated at object boundaries: region IoU is nearly flat across budgets while boundary
  IoU stays low and keeps rising with labels.
- A shallow full-resolution stem (StemFuse) improves boundary IoU over the same frozen backbone with a convolutional
  head at 100, 400 and 3,680 labels. The gain is small in absolute terms (about one point of boundary IoU) but
  consistent: StemFuse wins on most test images (paired per-image Wilcoxon test over 3,669 test images x 3 seeds).
  At 25 labels it gives no gain; say so plainly.
- Ablations at 100 labels: concatenating the last four ViT blocks beats the last block alone; letting the stem reach
  full resolution is slightly better than stopping at 1/4 or 1/2; fine-tuning the backbone together with the stem
  gives the best boundary score at 100 labels but trains about 23M parameters.

## Where the results live
- results/runs.jsonl: one line per run (method, labeled images, seed, mean IoU, boundary IoU with a 13 px band,
  boundary IoU with a thin 5 px band, trained parameters). 6 methods x 4 budgets x 3 seeds, plus 4 ablations at 100
  labels x 3 seeds.
- results/per_image/<run>.npz: per-test-image iou, biou, biou_thin for every run (3,669 test images).
- results/qual/: five test images chosen by a fixed rule (cases.json states it: the 10th, 30th, 50th, 70th and 90th
  percentile of the per-image boundary IoU difference between StemFuse and the strongest baseline at 100 labels,
  seed 0). For each: the image, the ground-truth mask, and every method's predicted mask as PNGs. The 10th
  percentile case is one where StemFuse does worse; show it.
- Code: experiments/train.py (models, training, metrics), experiments/config.json (all settings and method labels),
  experiments/prepare.py, experiments/select_cases.py.

## Setup facts
- Oxford-IIIT Pet: 3,680 trainval images (labeled subsets of 25, 100, 400 and all 3,680, stratified by breed, drawn
  per seed and shared by all methods) and the full 3,669-image test split. Foreground is the pet plus the trimap's
  border band. Images and masks resized to 448 x 448.
- Every model trains for the same 3,000 iterations (batch 8, AdamW, cosine schedule, BCE + Dice loss, random
  resized crops, flips and photometric jitter), with no validation set and no model selection.
- Boundary IoU follows Cheng et al. (2021) with a band of 2% of the image diagonal (13 px); the thin band is 5 px.
- GPUs were shared with other jobs, so the timing fields in runs.jsonl are not reliable: do not make speed claims.

## Must-cite work
DINOv2 (Oquab et al., 2023), U-Net (Ronneberger et al., 2015), FPN (Lin et al., 2017), SegFormer (Xie et al., 2021),
Boundary IoU (Cheng et al., 2021), the Oxford-IIIT Pet dataset (Parkhi et al., 2012), ResNet (He et al., 2016).

## Anything to avoid
- One dataset of pets: do not claim the result holds for all of segmentation; frame it as evidence and say what a
  broader study needs.
- Do not overstate the stem: its gain is consistent but about one boundary-IoU point, and absent at 25 labels.
- No speed or latency claims (shared GPUs).
