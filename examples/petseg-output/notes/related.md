# Verified related work

Cite only the keys below, with `\citet{key}` in running text and `\citep{key}` in parentheses. "Does" lines rest on the
paper's fetched abstract. Entries marked **(title only)** have no abstract: claim nothing about them beyond the title.
"Differs" lines are given for the closest work.

## ssl_frozen (frozen self-supervised ViT features for dense prediction)

- `oquab2023dinov2` (DINOv2): scales mainly self-supervised pretraining on curated data to give all-purpose visual features usable without fine-tuning, and distills a large ViT into smaller models.
  - Differs: we take its ViT-S/14, keep it frozen (one ablation fine-tunes it), train small heads or StemFuse from few masks, and score boundary IoU as well as region IoU.
- `dosovitskiy2020image` (ViT): applies a pure transformer to sequences of image patches for image classification, with strong transfer after large-scale pretraining.
- `caron2021emerging` (DINO): self-distillation without labels; its self-supervised ViT features carry explicit information about the semantic segmentation of an image.
  - Differs: we measure trained heads on frozen features across label budgets, on region and boundary IoU.
- `simeoni2025dinov3` (DINOv3): scales self-supervised training, adds Gram anchoring against degrading dense feature maps, and reports strong dense features without fine-tuning.
  - Differs: a newer backbone that we do not test, so it bounds the scope of our findings.
- `strudel2021segmenter` (Segmenter): decodes ViT patch embeddings with a linear or mask transformer decoder; the linear decoder already does well, and large models with small patches do better.
  - Differs: it fine-tunes its transformer; we keep the backbone frozen and do not vary patch size, so it is not evidence that patch size causes our boundary scores.
- `kerssies2024how`: studies how to benchmark vision foundation models for segmentation with fine-tuning; rankings vary across datasets, and linear probing is not representative of end-to-end fine-tuning.
  - Differs: we train heads on frozen features (one fine-tuned ablation) on a single dataset; its two cautions apply to the reach of our results.
- `kerssies2025your` (EoMT): argues that, with large models and extensive pretraining, a plain ViT can itself learn what adapters and task-specific decoders add, reaching similar segmentation accuracy.
  - Differs: there the ViT takes over the decoder's role; we keep a small ViT frozen, so the decoder is what is trained and what we compare.

## seg_architectures (encoder-decoder segmentation architectures and ImageNet encoders)

- `ronneberger2015unet` (U-Net) **(title only)**: convolutional networks for biomedical image segmentation; the decoder of both our U-Net baselines.
- `he2016deep` (ResNet): residual learning eases the training of much deeper networks; ResNet-34 is the encoder of our U-Net baselines.
- `lin2017feature` (FPN): top-down pathway with lateral connections that builds semantic feature maps at all scales, introduced for object detection.
  - Differs: we use an FPN decoder on a MiT-B2 encoder as a fine-tuned segmentation baseline; it has no frozen backbone and no separate full-resolution stem.
- `xie2021segformer` (SegFormer): hierarchical transformer encoder with multiscale outputs and a lightweight MLP decoder.
  - Differs: our baseline uses only its MiT-B2 encoder (variant name from our code), with an FPN decoder, not the MLP decoder.
- `long2015fully` (FCN): fully convolutional networks fine-tuned for segmentation, with skips that combine deep coarse and shallow fine layers.
  - Differs: the fine features in StemFuse come from a separate trained stem, not from earlier layers of the backbone.

## detail_recovery (recovering spatial detail from coarse features)

- `ranftl2021vision` (DPT): assembles tokens from several ViT stages at several resolutions and fuses them progressively with a convolutional decoder into full-resolution predictions, with substantial gains especially when much training data is available.
  - Differs: our decoder also takes features from a shallow stem on the full-resolution image, over a frozen backbone, at small label budgets.
- `chen2022vision` (ViT-Adapter): a pretraining-free adapter that gives a plain ViT image-related inductive biases for dense prediction. (The abstract does not mention a convolutional branch; do not attribute one on this card.)
  - Differs: StemFuse is a small stem and decoder beside a frozen backbone, studied for boundary quality across label budgets.
- `yao2024vitmatte` (ViTMatte) **(title only)**: image matting with pretrained plain vision transformers.
  - Differs: by its title it addresses matting; ours is binary segmentation with few labels. Do not describe its architecture.
- `fu2024featup` (FeatUp): task- and model-agnostic restoration of spatial resolution in deep features, either feed-forward with high-resolution guidance or fitted per image.
  - Differs: it upsamples features as a separate general module; we train the stem and decoder directly on the segmentation masks.
- `huang2025loftup` (LoftUp): coordinate-based cross-attention upsampler for foundation-model features, using the high-resolution image and trained on pseudo-groundtruth features.
  - Differs: we use a convolutional stem and decoder trained on the labeled masks, with no feature-upsampling objective.
- `lin2017refinenet` (RefineNet): refines deep semantic features with finer features from along the down-sampling path, for high-resolution segmentation.
  - Differs: our fine features come from a separate stem on the input image, fused with frozen ViT features.
- `chen2018encoderdecoder` (DeepLabv3+) **(title only)**: encoder-decoder with atrous separable convolution for semantic segmentation.
- `yu2018bisenet` (BiSeNet) **(title only)**: bilateral segmentation network for real-time semantic segmentation. (We make no speed claim.)

## boundary_eval (boundary evaluation and boundary-aware segmentation)

- `cheng2021boundary` (Boundary IoU): a boundary-focused measure, more sensitive than mask IoU to boundary errors on large objects without over-penalising small ones.
  - Differs: we use it rather than propose it, with an extra thin band; our band is computed on the resized square image and does not count foreground edges on the image border.
- `csurka2013what`: reviews segmentation measures, argues for per-image scores, and proposes taking contours more carefully into account.
- `perazzi2016benchmark` (DAVIS): video object segmentation benchmark whose metrics include region extent and contour accuracy. (The abstract says "contour accuracy" and does not use the name F-measure.)
- `kirillov2020pointrend` (PointRend): predicts at adaptively selected points to give crisp boundaries where earlier methods over-smooth.
  - Differs: StemFuse decodes densely from a full-resolution stem and frozen features, and we study it across label budgets.
- `yuan2020segfix` (SegFix) **(title only)**: model-agnostic boundary refinement for segmentation.
  - Differs: we run no separate refinement model.
- `takikawa2019gatedscnn` (Gated-SCNN): a shallow shape stream at image resolution, gated by the main stream, gives sharper boundaries.
  - Differs: our stem sits beside a frozen ViT and is fused coarse to fine, in a label-budget study; the parallel-shallow-path idea is not new to us.
- `kervadec2021boundary` **(title only)**: boundary loss for highly unbalanced segmentation.
  - Differs: our models train with BCE plus Dice only.

## label_efficient (label-efficient and few-shot semantic segmentation)

- `shen2023survey`: survey of label-efficient segmentation, organised by type of weak supervision and segmentation problem; notes that pixel-level annotation is expensive.
- `yang2025unimatch` (UniMatch V2): semi-supervised segmentation by weak-to-strong consistency on a ViT encoder such as DINOv2.
  - Differs: it also learns from unlabeled images; we add no unlabeled data and no new training objective.
- `baranchuk2021labelefficient`: uses activations of pretrained diffusion models as pixel representations for segmentation with few labeled images.
  - Differs: a generative backbone that we do not compare against; our focus is boundary scores of fixed models at fixed budgets.
- `shaban2017oneshot`: one-shot segmentation of new classes, with a network that produces the parameters of an FCN from a small annotated set.
  - Differs: our task is a single fixed foreground class, trained in the ordinary supervised way on each labeled subset.
- `cai2021revisiting`: region-based active learning with superpixels for segmentation, with annotation cost measured in clicks.
  - Differs: we do not select what to annotate; subsets of fully labeled images are drawn at random, stratified by breed.
- `he2019rethinking`: on COCO detection and instance segmentation, random initialisation can match ImageNet pretraining when trained long enough to converge.
  - Differs: our schedule is fixed and not checked for convergence, so this is a caveat for our comparison with the from-scratch U-Net.

## pet_dataset (Oxford-IIIT Pet)

- `parkhi2012cats`: introduces an annotated dataset of 37 cat and dog breeds and studies breed classification, with animal segmentation as part of model fitting. (The abstract does not mention trimaps; the trimap and border-band definition comes from `experiments/prepare.py`.)
  - Differs: we use it for binary pet segmentation, with breed labels to stratify the labeled subsets.

## Datasets, baselines and tools

- `parkhi2012cats`: Oxford-IIIT Pet, the only dataset.
- `deng2009imagenet`: ImageNet, the source of the pretrained weights of the ResNet-34 and MiT-B2 baseline encoders.
- `oquab2023dinov2`: DINOv2 ViT-S/14, the backbone of the linear head, the convolutional head and StemFuse.
- `ronneberger2015unet`: U-Net decoder (from-scratch and ImageNet U-Net baselines).
- `he2016deep`: ResNet-34 encoder of both U-Net baselines.
- `lin2017feature`: FPN decoder of the MiT-B2 baseline.
- `xie2021segformer`: MiT-B2 encoder of the FPN baseline.
- `milletari2016vnet`: Dice-based segmentation objective (we use a per-image soft Dice term added to BCE).
- `loshchilov2017decoupled`: AdamW optimiser.
- `loshchilov2016sgdr`: cosine learning-rate annealing, proposed there with warm restarts. (Our schedule has a linear warm-up and no restarts.)
- `paszke2019pytorch`: PyTorch, the framework of the training and evaluation code.
- `wilcoxon1945individual` **(title only)**: ranking methods for individual comparisons; the source of the signed-rank test.

## Notes for writers

- No entry was found for the `segmentation_models_pytorch` library (builds the U-Net and FPN baselines) or for Holm's correction. Name them without a citation; do not cite another paper in their place.
- Only `cheng2021boundary` supports "region (mask) IoU is insensitive to boundary errors on large objects". `csurka2013what` and `perazzi2016benchmark` support contour-aware evaluation.
- Several entries are arXiv records (`oquab2023dinov2`, `dosovitskiy2020image`, `xie2021segformer`, `chen2022vision`, `fu2024featup`, `baranchuk2021labelefficient`, `loshchilov2017decoupled`, `loshchilov2016sgdr`, `paszke2019pytorch`, `simeoni2025dinov3`) because DBLP could not be reached.
- `refs.bib` also holds `scientistcrew2026`, which was there before this pass; it is not a related-work source.
