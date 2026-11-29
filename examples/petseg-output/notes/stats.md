# Statistical tests

| comparison | setting | test | p | verdict |
|---|---|---|---|---|
| StemFuse (ours) vs DINOv2 + conv head | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_stemfuse_vs_dino_head_b25` | 0.8 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_vs_dino_head_b100` | 0.0818 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_stemfuse_vs_dino_head_b400` | 0.0376 | significant |
| StemFuse (ours) vs DINOv2 + conv head | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_stemfuse_vs_dino_head_b3680` | 0.039 | significant |
| StemFuse (ours) vs DINOv2 + conv head | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_head_b25` | 0.815 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_head_b100` | 0.0409 | significant |
| StemFuse (ours) vs DINOv2 + conv head | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_head_b400` | 0.0162 | significant |
| StemFuse (ours) vs DINOv2 + conv head | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_head_b3680` | 0.0152 | significant |
| StemFuse (ours) vs DINOv2 + conv head | foreground IoU, 25 labels, 3 seeds | `p_iou_stemfuse_vs_dino_head_b25` | 0.282 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_vs_dino_head_b100` | 0.202 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | foreground IoU, 400 labels, 3 seeds | `p_iou_stemfuse_vs_dino_head_b400` | 0.145 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | foreground IoU, 3680 labels, 3 seeds | `p_iou_stemfuse_vs_dino_head_b3680` | 0.124 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | boundary IoU 13 px averaged over 100, 400, 3680 labels per seed, 3 seeds; post hoc summary | `p_biou_stemfuse_vs_dino_head_avg_b100_to_b3680` | 0.00759 | significant |
| StemFuse (ours) vs DINOv2 + conv head | thin boundary IoU 5 px averaged over 100, 400, 3680 labels per seed, 3 seeds; post hoc summary | `p_bthin_stemfuse_vs_dino_head_avg_b100_to_b3680` | 0.000393 | significant |
| StemFuse minus conv head at 100 labels vs the same difference at 25 labels | trend: does the boundary IoU 13 px gain appear with more labels, 3 seeds | `p_stemgain_biou_b100_vs_b25` | 0.231 | not significant |
| StemFuse minus conv head at 100 labels vs the same difference at 25 labels | trend: does the thin boundary IoU gain appear with more labels, 3 seeds | `p_stemgain_bthin_b100_vs_b25` | 0.129 | not significant |
| StemFuse minus conv head at 3680 labels vs the same difference at 100 labels | trend: does the boundary IoU 13 px gain shrink with more labels, 3 seeds | `p_stemgain_biou_b3680_vs_b100` | 0.421 | not significant |
| StemFuse minus conv head at 3680 labels vs the same difference at 100 labels | trend: does the thin boundary IoU gain shrink with more labels, 3 seeds | `p_stemgain_bthin_b3680_vs_b100` | 0.62 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 25 labels | `p_pi_biou_stemfuse_vs_dino_head_b25` | 0.169 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 100 labels | `p_pi_biou_stemfuse_vs_dino_head_b100` | 1.23e-61 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 400 labels | `p_pi_biou_stemfuse_vs_dino_head_b400` | 3.93e-45 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 3680 labels | `p_pi_biou_stemfuse_vs_dino_head_b3680` | 8.32e-30 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, thin boundary IoU 5 px, 25 labels | `p_pi_bthin_stemfuse_vs_dino_head_b25` | 0.16 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, thin boundary IoU 5 px, 100 labels | `p_pi_bthin_stemfuse_vs_dino_head_b100` | 1.15e-92 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, thin boundary IoU 5 px, 400 labels | `p_pi_bthin_stemfuse_vs_dino_head_b400` | 9.51e-92 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images (3-seed average), Wilcoxon, thin boundary IoU 5 px, 3680 labels | `p_pi_bthin_stemfuse_vs_dino_head_b3680` | 1.55e-61 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images within each seed, largest one-sided Wilcoxon p, boundary IoU 13 px, 25 labels | `p_piseed_biou_stemfuse_vs_dino_head_b25` | 1 | not significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images within each seed, largest one-sided Wilcoxon p, boundary IoU 13 px, 100 labels | `p_piseed_biou_stemfuse_vs_dino_head_b100` | 6.89e-08 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images within each seed, largest one-sided Wilcoxon p, boundary IoU 13 px, 400 labels | `p_piseed_biou_stemfuse_vs_dino_head_b400` | 2.12e-12 | significant |
| StemFuse (ours) vs DINOv2 + conv head | over test images within each seed, largest one-sided Wilcoxon p, boundary IoU 13 px, 3680 labels | `p_piseed_biou_stemfuse_vs_dino_head_b3680` | 3.86e-15 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 25 labels | `p_pi_biou_stemfuse_vs_fpn_mitb2_b25` | 9.66e-07 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 100 labels | `p_pi_biou_stemfuse_vs_fpn_mitb2_b100` | 0.969 | not significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 400 labels | `p_pi_biou_stemfuse_vs_fpn_mitb2_b400` | 1.89e-39 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 3680 labels | `p_pi_biou_stemfuse_vs_fpn_mitb2_b3680` | 7.6e-07 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | over test images (3-seed average), Wilcoxon, thin boundary IoU 5 px, 100 labels | `p_pi_bthin_stemfuse_vs_fpn_mitb2_b100` | 1.68e-05 | significant |
| StemFuse (ours) vs Stem to 1/4 | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 100 labels | `p_pi_biou_stemfuse_vs_stemfuse_l4_b100` | 2.64e-18 | significant |
| StemFuse (ours) vs Stem to 1/2 | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 100 labels | `p_pi_biou_stemfuse_vs_stemfuse_l2_b100` | 6.36e-12 | significant |
| StemFuse (ours) vs Last block only | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 100 labels | `p_pi_biou_stemfuse_vs_stemfuse_last1_b100` | 1.42e-62 | significant |
| Fine-tuned backbone vs StemFuse (ours) | over test images (3-seed average), Wilcoxon, boundary IoU 13 px, 100 labels | `p_pi_biou_stemfuse_ft_vs_stemfuse_b100` | 7.84e-117 | significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | foreground IoU, 25 labels, 3 seeds | `p_iou_dino_head_vs_fpn_mitb2_b25` | 0.00572 | significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_dino_head_vs_fpn_mitb2_b100` | 0.0451 | significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | foreground IoU, 400 labels, 3 seeds | `p_iou_dino_head_vs_fpn_mitb2_b400` | 0.0803 | not significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | foreground IoU, 3680 labels, 3 seeds | `p_iou_dino_head_vs_fpn_mitb2_b3680` | 0.0245 | significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_dino_head_vs_fpn_mitb2_b25` | 0.0313 | significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_dino_head_vs_fpn_mitb2_b100` | 0.266 | not significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_dino_head_vs_fpn_mitb2_b400` | 0.209 | not significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_dino_head_vs_fpn_mitb2_b3680` | 0.302 | not significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_dino_head_vs_fpn_mitb2_b25` | 0.0555 | not significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_dino_head_vs_fpn_mitb2_b100` | 0.0174 | significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_dino_head_vs_fpn_mitb2_b400` | 0.977 | not significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_dino_head_vs_fpn_mitb2_b3680` | 0.0276 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | foreground IoU, 25 labels, 3 seeds | `p_iou_dino_head_vs_unet_r34_b25` | 0.00178 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_dino_head_vs_unet_r34_b100` | 0.00318 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | foreground IoU, 400 labels, 3 seeds | `p_iou_dino_head_vs_unet_r34_b400` | 0.000816 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | foreground IoU, 3680 labels, 3 seeds | `p_iou_dino_head_vs_unet_r34_b3680` | 5.8e-05 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_dino_head_vs_unet_r34_b25` | 0.000196 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_dino_head_vs_unet_r34_b100` | 0.0107 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_dino_head_vs_unet_r34_b400` | 0.00305 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_dino_head_vs_unet_r34_b3680` | 5.33e-05 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_dino_head_vs_unet_r34_b25` | 0.00345 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_dino_head_vs_unet_r34_b100` | 0.0943 | not significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_dino_head_vs_unet_r34_b400` | 0.0162 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_dino_head_vs_unet_r34_b3680` | 0.000513 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | foreground IoU, 25 labels, 3 seeds | `p_iou_stemfuse_vs_fpn_mitb2_b25` | 0.00682 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_vs_fpn_mitb2_b100` | 0.00322 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | foreground IoU, 400 labels, 3 seeds | `p_iou_stemfuse_vs_fpn_mitb2_b400` | 0.0501 | not significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | foreground IoU, 3680 labels, 3 seeds | `p_iou_stemfuse_vs_fpn_mitb2_b3680` | 0.00917 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_stemfuse_vs_fpn_mitb2_b25` | 0.115 | not significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_vs_fpn_mitb2_b100` | 0.0772 | not significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_stemfuse_vs_fpn_mitb2_b400` | 0.0477 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_stemfuse_vs_fpn_mitb2_b3680` | 0.00367 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_stemfuse_vs_fpn_mitb2_b25` | 0.401 | not significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_vs_fpn_mitb2_b100` | 0.114 | not significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_stemfuse_vs_fpn_mitb2_b400` | 0.0797 | not significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_stemfuse_vs_fpn_mitb2_b3680` | 0.00411 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 25 labels, 3 seeds | `p_iou_stemfuse_vs_unet_r34_b25` | 0.00465 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_vs_unet_r34_b100` | 0.00461 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 400 labels, 3 seeds | `p_iou_stemfuse_vs_unet_r34_b400` | 0.000365 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 3680 labels, 3 seeds | `p_iou_stemfuse_vs_unet_r34_b3680` | 0.000482 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_stemfuse_vs_unet_r34_b25` | 0.00546 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_vs_unet_r34_b100` | 0.00703 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_stemfuse_vs_unet_r34_b400` | 0.000378 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_stemfuse_vs_unet_r34_b3680` | 0.00149 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_stemfuse_vs_unet_r34_b25` | 0.00958 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_vs_unet_r34_b100` | 0.0258 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_stemfuse_vs_unet_r34_b400` | 0.000874 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_stemfuse_vs_unet_r34_b3680` | 0.00477 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | foreground IoU, 25 labels, 3 seeds | `p_iou_dino_linear_vs_fpn_mitb2_b25` | 0.01 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_dino_linear_vs_fpn_mitb2_b100` | 0.258 | not significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | foreground IoU, 400 labels, 3 seeds | `p_iou_dino_linear_vs_fpn_mitb2_b400` | 0.991 | not significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | foreground IoU, 3680 labels, 3 seeds | `p_iou_dino_linear_vs_fpn_mitb2_b3680` | 0.00177 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_dino_linear_vs_fpn_mitb2_b25` | 0.0451 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_dino_linear_vs_fpn_mitb2_b100` | 0.0132 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_dino_linear_vs_fpn_mitb2_b400` | 0.0447 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_dino_linear_vs_fpn_mitb2_b3680` | 0.000577 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_dino_linear_vs_fpn_mitb2_b25` | 0.0181 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_dino_linear_vs_fpn_mitb2_b100` | 0.0131 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_dino_linear_vs_fpn_mitb2_b400` | 0.0306 | significant |
| DINOv2 + linear vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_dino_linear_vs_fpn_mitb2_b3680` | 0.000136 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | foreground IoU, 25 labels, 3 seeds | `p_iou_dino_linear_vs_unet_r34_b25` | 0.00282 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_dino_linear_vs_unet_r34_b100` | 0.00391 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | foreground IoU, 400 labels, 3 seeds | `p_iou_dino_linear_vs_unet_r34_b400` | 0.00524 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | foreground IoU, 3680 labels, 3 seeds | `p_iou_dino_linear_vs_unet_r34_b3680` | 0.00509 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_dino_linear_vs_unet_r34_b25` | 0.0175 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_dino_linear_vs_unet_r34_b100` | 0.0283 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_dino_linear_vs_unet_r34_b400` | 0.518 | not significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_dino_linear_vs_unet_r34_b3680` | 4.16e-05 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_dino_linear_vs_unet_r34_b25` | 0.686 | not significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_dino_linear_vs_unet_r34_b100` | 0.00578 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_dino_linear_vs_unet_r34_b400` | 0.0328 | significant |
| DINOv2 + linear vs U-Net (ResNet-34, ImageNet) | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_dino_linear_vs_unet_r34_b3680` | 0.000145 | significant |
| DINOv2 + conv head vs DINOv2 + linear | foreground IoU, 25 labels, 3 seeds | `p_iou_dino_head_vs_dino_linear_b25` | 0.00224 | significant |
| DINOv2 + conv head vs DINOv2 + linear | foreground IoU, 100 labels, 3 seeds | `p_iou_dino_head_vs_dino_linear_b100` | 0.029 | significant |
| DINOv2 + conv head vs DINOv2 + linear | foreground IoU, 400 labels, 3 seeds | `p_iou_dino_head_vs_dino_linear_b400` | 0.00164 | significant |
| DINOv2 + conv head vs DINOv2 + linear | foreground IoU, 3680 labels, 3 seeds | `p_iou_dino_head_vs_dino_linear_b3680` | 7.94e-06 | significant |
| DINOv2 + conv head vs DINOv2 + linear | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_dino_head_vs_dino_linear_b25` | 0.0127 | significant |
| DINOv2 + conv head vs DINOv2 + linear | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_dino_head_vs_dino_linear_b100` | 0.0083 | significant |
| DINOv2 + conv head vs DINOv2 + linear | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_dino_head_vs_dino_linear_b400` | 0.00236 | significant |
| DINOv2 + conv head vs DINOv2 + linear | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_dino_head_vs_dino_linear_b3680` | 4.43e-05 | significant |
| DINOv2 + conv head vs DINOv2 + linear | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_dino_head_vs_dino_linear_b25` | 0.0172 | significant |
| DINOv2 + conv head vs DINOv2 + linear | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_dino_head_vs_dino_linear_b100` | 0.0204 | significant |
| DINOv2 + conv head vs DINOv2 + linear | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_dino_head_vs_dino_linear_b400` | 0.00166 | significant |
| DINOv2 + conv head vs DINOv2 + linear | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_dino_head_vs_dino_linear_b3680` | 6.67e-05 | significant |
| StemFuse (ours) vs DINOv2 + linear | foreground IoU, 25 labels, 3 seeds | `p_iou_stemfuse_vs_dino_linear_b25` | 0.0313 | significant |
| StemFuse (ours) vs DINOv2 + linear | foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_vs_dino_linear_b100` | 0.00825 | significant |
| StemFuse (ours) vs DINOv2 + linear | foreground IoU, 400 labels, 3 seeds | `p_iou_stemfuse_vs_dino_linear_b400` | 0.00607 | significant |
| StemFuse (ours) vs DINOv2 + linear | foreground IoU, 3680 labels, 3 seeds | `p_iou_stemfuse_vs_dino_linear_b3680` | 0.000425 | significant |
| StemFuse (ours) vs DINOv2 + linear | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_stemfuse_vs_dino_linear_b25` | 0.00116 | significant |
| StemFuse (ours) vs DINOv2 + linear | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_vs_dino_linear_b100` | 0.00458 | significant |
| StemFuse (ours) vs DINOv2 + linear | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_stemfuse_vs_dino_linear_b400` | 0.00502 | significant |
| StemFuse (ours) vs DINOv2 + linear | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_stemfuse_vs_dino_linear_b3680` | 0.000511 | significant |
| StemFuse (ours) vs DINOv2 + linear | thin boundary IoU 5 px, 25 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_linear_b25` | 0.000566 | significant |
| StemFuse (ours) vs DINOv2 + linear | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_linear_b100` | 0.0131 | significant |
| StemFuse (ours) vs DINOv2 + linear | thin boundary IoU 5 px, 400 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_linear_b400` | 0.00347 | significant |
| StemFuse (ours) vs DINOv2 + linear | thin boundary IoU 5 px, 3680 labels, 3 seeds | `p_bthin_stemfuse_vs_dino_linear_b3680` | 0.000209 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 25 labels, 3 seeds | `p_iou_fpn_mitb2_vs_unet_r34_b25` | 0.00767 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_fpn_mitb2_vs_unet_r34_b100` | 0.0115 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 400 labels, 3 seeds | `p_iou_fpn_mitb2_vs_unet_r34_b400` | 0.0328 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | foreground IoU, 3680 labels, 3 seeds | `p_iou_fpn_mitb2_vs_unet_r34_b3680` | 0.00202 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 25 labels, 3 seeds | `p_biou_fpn_mitb2_vs_unet_r34_b25` | 0.00328 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_fpn_mitb2_vs_unet_r34_b100` | 0.0157 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 400 labels, 3 seeds | `p_biou_fpn_mitb2_vs_unet_r34_b400` | 0.0155 | significant |
| FPN (MiT-B2, ImageNet) vs U-Net (ResNet-34, ImageNet) | boundary IoU 13 px, 3680 labels, 3 seeds | `p_biou_fpn_mitb2_vs_unet_r34_b3680` | 0.00208 | significant |
| each other main method vs U-Net (scratch) | foreground IoU, 25 labels, largest of 5 paired t-tests, 3 seeds | `p_iou_all_vs_unet_scratch_b25` | 0.00273 | significant |
| each other main method vs U-Net (scratch) | foreground IoU, 100 labels, largest of 5 paired t-tests, 3 seeds | `p_iou_all_vs_unet_scratch_b100` | 0.00137 | significant |
| each other main method vs U-Net (scratch) | foreground IoU, 400 labels, largest of 5 paired t-tests, 3 seeds | `p_iou_all_vs_unet_scratch_b400` | 0.00164 | significant |
| each other main method vs U-Net (scratch) | foreground IoU, 3680 labels, largest of 5 paired t-tests, 3 seeds | `p_iou_all_vs_unet_scratch_b3680` | 0.00102 | significant |
| each other main method vs U-Net (scratch) | boundary IoU 13 px, 25 labels, largest of 5 paired t-tests, 3 seeds | `p_biou_all_vs_unet_scratch_b25` | 0.00262 | significant |
| each other main method vs U-Net (scratch) | boundary IoU 13 px, 100 labels, largest of 5 paired t-tests, 3 seeds | `p_biou_all_vs_unet_scratch_b100` | 0.00167 | significant |
| each other main method vs U-Net (scratch) | boundary IoU 13 px, 400 labels, largest of 5 paired t-tests, 3 seeds | `p_biou_all_vs_unet_scratch_b400` | 0.00189 | significant |
| each other main method vs U-Net (scratch) | boundary IoU 13 px, 3680 labels, largest of 5 paired t-tests, 3 seeds | `p_biou_all_vs_unet_scratch_b3680` | 0.0016 | significant |
| DINOv2 + conv head at 25 labels vs U-Net (ResNet-34, ImageNet) at 400 labels | foreground IoU, 3 seeds paired by index | `p_iou_dino_head_b25_vs_unet_r34_b400` | 0.0822 | not significant |
| DINOv2 + conv head at 25 labels vs U-Net (ResNet-34, ImageNet) at 400 labels | boundary IoU 13 px, 3 seeds paired by index | `p_biou_dino_head_b25_vs_unet_r34_b400` | 0.082 | not significant |
| DINOv2 + conv head at 25 labels vs U-Net (ResNet-34, ImageNet) at 400 labels | thin boundary IoU 5 px, 3 seeds paired by index | `p_bthin_dino_head_b25_vs_unet_r34_b400` | 0.0102 | significant |
| StemFuse (ours) at 25 labels vs U-Net (ResNet-34, ImageNet) at 400 labels | foreground IoU, 3 seeds paired by index | `p_iou_stemfuse_b25_vs_unet_r34_b400` | 0.298 | not significant |
| StemFuse (ours) at 25 labels vs U-Net (ResNet-34, ImageNet) at 400 labels | boundary IoU 13 px, 3 seeds paired by index | `p_biou_stemfuse_b25_vs_unet_r34_b400` | 0.304 | not significant |
| DINOv2 + linear at 25 labels vs U-Net (ResNet-34, ImageNet) at 400 labels | foreground IoU, 3 seeds paired by index | `p_iou_dino_linear_b25_vs_unet_r34_b400` | 0.4 | not significant |
| DINOv2 + conv head at 25 labels vs FPN (MiT-B2, ImageNet) at 100 labels | foreground IoU, 3 seeds paired by index | `p_iou_dino_head_b25_vs_fpn_mitb2_b100` | 0.661 | not significant |
| DINOv2 + conv head at 25 labels vs FPN (MiT-B2, ImageNet) at 400 labels | foreground IoU, 3 seeds paired by index | `p_iou_dino_head_b25_vs_fpn_mitb2_b400` | 0.303 | not significant |
| DINOv2 + conv head at 25 labels vs U-Net (ResNet-34, ImageNet) at 3680 labels | foreground IoU, 3 seeds paired by index | `p_iou_dino_head_b25_vs_unet_r34_b3680` | 0.0643 | not significant |
| StemFuse (ours) vs Stem to 1/4 | ablation, foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_vs_stemfuse_l4_b100` | 0.303 | not significant |
| StemFuse (ours) vs Stem to 1/4 | ablation, boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_vs_stemfuse_l4_b100` | 0.186 | not significant |
| StemFuse (ours) vs Stem to 1/4 | ablation, thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_vs_stemfuse_l4_b100` | 0.323 | not significant |
| StemFuse (ours) vs Stem to 1/2 | ablation, foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_vs_stemfuse_l2_b100` | 0.25 | not significant |
| StemFuse (ours) vs Stem to 1/2 | ablation, boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_vs_stemfuse_l2_b100` | 0.124 | not significant |
| StemFuse (ours) vs Stem to 1/2 | ablation, thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_vs_stemfuse_l2_b100` | 0.126 | not significant |
| StemFuse (ours) vs Last block only | ablation, foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_vs_stemfuse_last1_b100` | 0.0535 | not significant |
| StemFuse (ours) vs Last block only | ablation, boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_vs_stemfuse_last1_b100` | 0.0429 | significant |
| StemFuse (ours) vs Last block only | ablation, thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_vs_stemfuse_last1_b100` | 0.0444 | significant |
| Fine-tuned backbone vs StemFuse (ours) | ablation, foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_ft_vs_stemfuse_b100` | 0.0795 | not significant |
| Fine-tuned backbone vs StemFuse (ours) | ablation, boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_ft_vs_stemfuse_b100` | 0.0539 | not significant |
| Fine-tuned backbone vs StemFuse (ours) | ablation, thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_ft_vs_stemfuse_b100` | 0.0542 | not significant |
| Fine-tuned backbone vs each of the 9 other methods and ablations | is it the best: foreground IoU, 100 labels, largest of 9 paired t-tests, 3 seeds | `p_iou_stemfuse_ft_vs_all_others_b100` | 0.116 | not significant |
| Fine-tuned backbone vs each of the 9 other methods and ablations | is it the best: boundary IoU 13 px, 100 labels, largest of 9 paired t-tests, 3 seeds | `p_biou_stemfuse_ft_vs_all_others_b100` | 0.0539 | not significant |
| Fine-tuned backbone vs each of the 9 other methods and ablations | is it the best: thin boundary IoU 5 px, 100 labels, largest of 9 paired t-tests, 3 seeds | `p_bthin_stemfuse_ft_vs_all_others_b100` | 0.0542 | not significant |
| Fine-tuned backbone vs FPN (MiT-B2, ImageNet) | foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_ft_vs_fpn_mitb2_b100` | 0.00921 | significant |
| Fine-tuned backbone vs FPN (MiT-B2, ImageNet) | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_ft_vs_fpn_mitb2_b100` | 0.0202 | significant |
| Fine-tuned backbone vs FPN (MiT-B2, ImageNet) | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_ft_vs_fpn_mitb2_b100` | 0.0424 | significant |
| Fine-tuned backbone vs DINOv2 + conv head | foreground IoU, 100 labels, 3 seeds | `p_iou_stemfuse_ft_vs_dino_head_b100` | 0.0455 | significant |
| Fine-tuned backbone vs DINOv2 + conv head | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_ft_vs_dino_head_b100` | 0.0171 | significant |
| Fine-tuned backbone vs DINOv2 + conv head | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_bthin_stemfuse_ft_vs_dino_head_b100` | 0.0134 | significant |
| Stem to 1/4 vs DINOv2 + conv head | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_l4_vs_dino_head_b100` | 0.0893 | not significant |
| Stem to 1/2 vs DINOv2 + conv head | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_l2_vs_dino_head_b100` | 0.078 | not significant |
| Last block only vs DINOv2 + conv head | boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_last1_vs_dino_head_b100` | 0.813 | not significant |
| Stem to 1/2 vs Stem to 1/4 | trend with decoder reach, boundary IoU 13 px, 100 labels, 3 seeds | `p_biou_stemfuse_l2_vs_stemfuse_l4_b100` | 0.263 | not significant |
| gain of Fine-tuned backbone over frozen StemFuse vs gain of StemFuse over conv head | boundary IoU 13 px, 100 labels, 3 seeds | `p_ftgain_vs_stemgain_biou_b100` | 0.302 | not significant |
| gain of Fine-tuned backbone over frozen StemFuse vs gain of StemFuse over conv head | thin boundary IoU 5 px, 100 labels, 3 seeds | `p_ftgain_vs_stemgain_bthin_b100` | 0.547 | not significant |
| U-Net (scratch) at 3680 labels vs U-Net (scratch) at 25 labels | trend ends, foreground IoU, 3 seeds | `p_iou_unet_scratch_b3680_vs_unet_scratch_b25` | 0.00325 | significant |
| U-Net (ResNet-34, ImageNet) at 3680 labels vs U-Net (ResNet-34, ImageNet) at 25 labels | trend ends, foreground IoU, 3 seeds | `p_iou_unet_r34_b3680_vs_unet_r34_b25` | 0.000459 | significant |
| FPN (MiT-B2, ImageNet) at 3680 labels vs FPN (MiT-B2, ImageNet) at 25 labels | trend ends, foreground IoU, 3 seeds | `p_iou_fpn_mitb2_b3680_vs_fpn_mitb2_b25` | 0.00544 | significant |
| DINOv2 + linear at 3680 labels vs DINOv2 + linear at 25 labels | trend ends, foreground IoU, 3 seeds | `p_iou_dino_linear_b3680_vs_dino_linear_b25` | 0.0128 | significant |
| DINOv2 + conv head at 3680 labels vs DINOv2 + conv head at 25 labels | trend ends, foreground IoU, 3 seeds | `p_iou_dino_head_b3680_vs_dino_head_b25` | 0.00681 | significant |
| StemFuse (ours) at 3680 labels vs StemFuse (ours) at 25 labels | trend ends, foreground IoU, 3 seeds | `p_iou_stemfuse_b3680_vs_stemfuse_b25` | 0.0165 | significant |
| U-Net (scratch) at 3680 labels vs U-Net (scratch) at 25 labels | trend ends, boundary IoU 13 px, 3 seeds | `p_biou_unet_scratch_b3680_vs_unet_scratch_b25` | 0.00148 | significant |
| U-Net (ResNet-34, ImageNet) at 3680 labels vs U-Net (ResNet-34, ImageNet) at 25 labels | trend ends, boundary IoU 13 px, 3 seeds | `p_biou_unet_r34_b3680_vs_unet_r34_b25` | 0.000106 | significant |
| FPN (MiT-B2, ImageNet) at 3680 labels vs FPN (MiT-B2, ImageNet) at 25 labels | trend ends, boundary IoU 13 px, 3 seeds | `p_biou_fpn_mitb2_b3680_vs_fpn_mitb2_b25` | 0.000947 | significant |
| DINOv2 + linear at 3680 labels vs DINOv2 + linear at 25 labels | trend ends, boundary IoU 13 px, 3 seeds | `p_biou_dino_linear_b3680_vs_dino_linear_b25` | 0.0102 | significant |
| DINOv2 + conv head at 3680 labels vs DINOv2 + conv head at 25 labels | trend ends, boundary IoU 13 px, 3 seeds | `p_biou_dino_head_b3680_vs_dino_head_b25` | 0.000131 | significant |
| StemFuse (ours) at 3680 labels vs StemFuse (ours) at 25 labels | trend ends, boundary IoU 13 px, 3 seeds | `p_biou_stemfuse_b3680_vs_stemfuse_b25` | 0.0034 | significant |
| U-Net (scratch) at 100 labels vs U-Net (scratch) at 25 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_unet_scratch_b100_vs_unet_scratch_b25` | 0.00434 | significant |
| U-Net (scratch) at 400 labels vs U-Net (scratch) at 100 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_unet_scratch_b400_vs_unet_scratch_b100` | 0.00574 | significant |
| U-Net (scratch) at 3680 labels vs U-Net (scratch) at 400 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_unet_scratch_b3680_vs_unet_scratch_b400` | 0.0313 | significant |
| U-Net (ResNet-34, ImageNet) at 100 labels vs U-Net (ResNet-34, ImageNet) at 25 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_unet_r34_b100_vs_unet_r34_b25` | 0.000634 | significant |
| U-Net (ResNet-34, ImageNet) at 400 labels vs U-Net (ResNet-34, ImageNet) at 100 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_unet_r34_b400_vs_unet_r34_b100` | 0.00163 | significant |
| U-Net (ResNet-34, ImageNet) at 3680 labels vs U-Net (ResNet-34, ImageNet) at 400 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_unet_r34_b3680_vs_unet_r34_b400` | 0.00264 | significant |
| FPN (MiT-B2, ImageNet) at 100 labels vs FPN (MiT-B2, ImageNet) at 25 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_fpn_mitb2_b100_vs_fpn_mitb2_b25` | 0.00154 | significant |
| FPN (MiT-B2, ImageNet) at 400 labels vs FPN (MiT-B2, ImageNet) at 100 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_fpn_mitb2_b400_vs_fpn_mitb2_b100` | 0.217 | not significant |
| FPN (MiT-B2, ImageNet) at 3680 labels vs FPN (MiT-B2, ImageNet) at 400 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_fpn_mitb2_b3680_vs_fpn_mitb2_b400` | 0.0229 | significant |
| DINOv2 + linear at 100 labels vs DINOv2 + linear at 25 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_dino_linear_b100_vs_dino_linear_b25` | 0.0286 | significant |
| DINOv2 + linear at 400 labels vs DINOv2 + linear at 100 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_dino_linear_b400_vs_dino_linear_b100` | 0.0249 | significant |
| DINOv2 + linear at 3680 labels vs DINOv2 + linear at 400 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_dino_linear_b3680_vs_dino_linear_b400` | 0.0446 | significant |
| DINOv2 + conv head at 100 labels vs DINOv2 + conv head at 25 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_dino_head_b100_vs_dino_head_b25` | 0.00695 | significant |
| DINOv2 + conv head at 400 labels vs DINOv2 + conv head at 100 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_dino_head_b400_vs_dino_head_b100` | 0.00395 | significant |
| DINOv2 + conv head at 3680 labels vs DINOv2 + conv head at 400 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_dino_head_b3680_vs_dino_head_b400` | 0.000557 | significant |
| StemFuse (ours) at 100 labels vs StemFuse (ours) at 25 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_stemfuse_b100_vs_stemfuse_b25` | 0.0299 | significant |
| StemFuse (ours) at 400 labels vs StemFuse (ours) at 100 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_stemfuse_b400_vs_stemfuse_b100` | 0.0215 | significant |
| StemFuse (ours) at 3680 labels vs StemFuse (ours) at 400 labels | budget step, boundary IoU 13 px, 3 seeds | `p_biou_stemfuse_b3680_vs_stemfuse_b400` | 0.00398 | significant |
| boundary IoU gain vs foreground IoU gain | points gained from 25 to 3680 labels, U-Net (scratch), 3 seeds | `p_gain_biou_vs_iou_unet_scratch` | 0.275 | not significant |
| boundary IoU gain vs foreground IoU gain | points gained from 25 to 3680 labels, U-Net (ResNet-34, ImageNet), 3 seeds | `p_gain_biou_vs_iou_unet_r34` | 0.00376 | significant |
| boundary IoU gain vs foreground IoU gain | points gained from 25 to 3680 labels, FPN (MiT-B2, ImageNet), 3 seeds | `p_gain_biou_vs_iou_fpn_mitb2` | 0.00394 | significant |
| boundary IoU gain vs foreground IoU gain | points gained from 25 to 3680 labels, DINOv2 + linear, 3 seeds | `p_gain_biou_vs_iou_dino_linear` | 0.0115 | significant |
| boundary IoU gain vs foreground IoU gain | points gained from 25 to 3680 labels, DINOv2 + conv head, 3 seeds | `p_gain_biou_vs_iou_dino_head` | 0.000469 | significant |
| boundary IoU gain vs foreground IoU gain | points gained from 25 to 3680 labels, StemFuse (ours), 3 seeds | `p_gain_biou_vs_iou_stemfuse` | 0.000971 | significant |
| share of foreground IoU shortfall removed vs share of boundary IoU shortfall removed | 25 to 3680 labels, DINOv2 + linear, 3 seeds | `p_shortfall_iou_vs_biou_dino_linear` | 0.0144 | significant |
| share of foreground IoU shortfall removed vs share of boundary IoU shortfall removed | 25 to 3680 labels, DINOv2 + conv head, 3 seeds | `p_shortfall_iou_vs_biou_dino_head` | 0.0241 | significant |
| share of foreground IoU shortfall removed vs share of boundary IoU shortfall removed | 25 to 3680 labels, StemFuse (ours), 3 seeds | `p_shortfall_iou_vs_biou_stemfuse` | 0.0277 | significant |
| DINOv2 + conv head vs FPN (MiT-B2, ImageNet) | foreground IoU points gained from 25 to 3680 labels, 3 seeds | `p_gain_iou_dino_head_vs_fpn_mitb2` | 0.00609 | significant |
| DINOv2 + conv head vs U-Net (ResNet-34, ImageNet) | foreground IoU points gained from 25 to 3680 labels, 3 seeds | `p_gain_iou_dino_head_vs_unet_r34` | 0.00267 | significant |
| StemFuse (ours) vs FPN (MiT-B2, ImageNet) | foreground IoU points gained from 25 to 3680 labels, 3 seeds | `p_gain_iou_stemfuse_vs_fpn_mitb2` | 0.00936 | significant |
| StemFuse (ours) vs U-Net (ResNet-34, ImageNet) | foreground IoU points gained from 25 to 3680 labels, 3 seeds | `p_gain_iou_stemfuse_vs_unet_r34` | 0.00689 | significant |
| error near object boundaries vs error elsewhere | claim that the remaining error is concentrated at boundaries | `-` |  | untestable |
| 14 px patch grid vs other patch size or input resolution | claim that the patch grid causes the low boundary IoU | `-` |  | untestable |
| StemFuse decoder with stem features vs the same decoder without stem features | attributing the gain to the stem itself | `-` |  | untestable |
| fine-tuned DINOv2 without stem vs Fine-tuned backbone (with stem) | separating fine-tuning from the stem | `-` |  | untestable |
| StemFuse (ours) and ablations vs each other | ablation effects at 25, 400 and 3680 labels | `-` |  | untestable |
| StemFuse (ours) vs DINOv2 + conv head | the label count at which a gain starts, between 25 and 100 | `-` |  | untestable |
| DINOv2 + conv head vs fine-tuned ImageNet models | claim of matching them at 3680 labels (equivalence) | `-` |  | untestable |
| StemFuse (ours) vs DINOv2 + conv head | Wilcoxon over all image-seed pairs pooled (3669 images x 3 seeds), as worded in the brief | `-` |  | untestable |
| StemFuse (ours) vs other methods | five qualitative test images, 100 labels, seed 0 | `-` |  | untestable |
| frozen DINOv2 methods vs fine-tuned ImageNet models | segmentation tasks other than binary pet segmentation | `-` |  | untestable |
| any method vs any other method | training time or inference latency | `-` |  | untestable |
