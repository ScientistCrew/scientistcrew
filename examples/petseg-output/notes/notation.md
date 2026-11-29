# Notation and names

Use the canonical name every time; never a listed variant.

| canonical | kind | definition | never write |
|---|---|---|---|
| StemFuse | method | our method: a shallow trained convolutional stem on the full-resolution image, fused coarse to fine with the patch features of a frozen DINOv2 ViT-S/14 | Stem Fuse, Stem-Fuse, stem-fuse, stemfuse, Stemfuse, stemFuse, STEMFUSE, stem_fuse, StemFusion |
| last block only | method | StemFuse ablation that uses the patch features of the last DINOv2 block only (100 labels) | stemfuse_last1, StemFuse-Last1, last-block-only |
| decoder to 1/4 | method | StemFuse ablation whose decoder stops at 1/4 resolution; the full-resolution first stem block still runs | Stem to 1/4, stemfuse_l4, StemFuse-L4 |
| decoder to 1/2 | method | StemFuse ablation whose decoder stops at 1/2 resolution; the full-resolution first stem block still runs | Stem to 1/2, stemfuse_l2, StemFuse-L2 |
| fine-tuned backbone | method | StemFuse ablation that trains the DINOv2 backbone together with the stem and decoder | stemfuse_ft, StemFuse-FT, StemFuse (FT) |
| linear head | baseline | batch normalization and a 1x1 convolution on the frozen DINOv2 patch features, upsampled bilinearly | dino_linear, DinoLinear, DINOv2 + linear, DINOv2+linear, DINO linear |
| convolutional head | baseline | convolutional decoder at patch resolution on the frozen DINOv2 patch features, upsampled bilinearly; the main comparator of StemFuse | conv head, Conv head, Conv Head, conv. head, Conv. head, conv-head, Conv-head, convolution head, ConvHead, CNN head, dino_head, DinoHead |
| U-Net (scratch) | baseline | U-Net with a ResNet-34 encoder, all parameters trained from random initialization | unet_scratch, U-Net (from scratch), U-Net scratch, U-Net-scratch |
| U-Net (ResNet-34) | baseline | U-Net with an ImageNet-pretrained ResNet-34 encoder, fine-tuned | unet_r34, U-Net-R34, U-Net R34, U-Net (R34), R34 |
| FPN (MiT-B2) | baseline | feature pyramid network with an ImageNet-pretrained MiT-B2 encoder, fine-tuned | fpn_mitb2, FPN-MiT, FPN-B2, FPN (B2) |
| Oxford-IIIT Pet | dataset | the only segmentation dataset: 3,680 trainval images and 3,669 test images with trimaps | Oxford IIIT Pet, Oxford-IIIT-Pet, Oxford-IIIT pet, Oxford-IIIT Pets, Oxford-IIT Pet, Oxford-III Pet, Oxford Pet, Oxford Pets, Oxford-Pet, Oxford-Pets, oxford_pets |
| ImageNet | dataset | pretraining data of the ResNet-34 and MiT-B2 encoders of the fine-tuned baselines | Imagenet, imagenet, Image-Net, Image Net |
| region IoU | metric | foreground intersection over union computed per test image and averaged over images | region Iou, region iou, regional IoU, area IoU, region mIoU, region-wise IoU |
| boundary IoU | metric | per-image IoU of the predicted and ground-truth boundary bands, averaged over images; band width 13 px unless stated | boundary Iou, boundary iou, BIoU, bIoU, BIOU, biou, B-IoU, BoundaryIoU, boundary mIoU, boundary-band IoU |
| thin boundary IoU | metric | boundary IoU with the 5 px band | thin BIoU, thin-boundary IoU, Thin-boundary IoU, thin-band IoU, thin band IoU, narrow boundary IoU, narrow-band IoU, biou_thin, bthin |
| trained parameters | metric | number of parameters that receive gradients; a frozen backbone is excluded | trainable parameters, Trainable parameters, trainable params, Trainable params, trained params, trainable_params |
| win rate | metric | percentage of test images on which one method has a higher per-image score than another, on seed-averaged scores | winrate, Winrate, win ratio |
| pet segmentation | task | binary segmentation of the pet and its trimap border band against the background | pets segmentation |
| DINOv2 | term | the self-supervised model that provides the frozen backbone | Dinov2, DinoV2, dinov2, DINOV2, DINO v2, DINO-v2, DINO V2 |
| ViT-S/14 | term | small vision transformer with 14 px patches, the DINOv2 backbone size used | Vit-S/14, ViT-s/14, ViT-S14, ViT-S-14, ViT S/14, ViTS/14, ViT-Small/14, dinov2_vits14, vits14 |
| U-Net | term | encoder-decoder architecture with skip connections | UNet, Unet, UNET, unet, U-net, U Net |
| ResNet-34 | term | encoder of both U-Net baselines | Resnet-34, resnet-34, ResNet34, Resnet34, resnet34, ResNet 34 |
| MiT-B2 | term | hierarchical transformer encoder from SegFormer, used in the FPN baseline | Mit-B2, MIT-B2, MiT-b2, mit-b2, mit_b2, MiT B2, MiTB2 |
| SegFormer | term | the segmentation architecture that introduced the MiT encoders | Segformer, segformer, Seg-Former, Seg Former |
| frozen backbone | term | the DINOv2 ViT-S/14 when it receives no gradients and stays in evaluation mode |  |
| patch features | term | the DINOv2 patch tokens arranged on the patch grid; by default those of the last four blocks, concatenated | patchwise features, patch-wise features |
| patch grid | term | the grid of 14 px patches on which the frozen features are computed (32 x 32 for a 448 x 448 input) | patchgrid |
| stem | term | the shallow trained convolutional path of StemFuse on the full-resolution image | conv stem, Conv stem, CNN stem |
| full resolution | term | the resolution of the 448 x 448 input; hyphenated only as an adjective before a noun | fullres |
| coarse-to-fine fusion | term | StemFuse decoder: upsample, concatenate stem features and convolve at 1/4, 1/2 and full resolution | coarse2fine |
| label budget | term | the number of labeled training images: 25, 100, 400 or 3,680 | labeling budget, labelling budget, annotation budget |
| labeled | term | carrying a ground-truth mask (American spelling) | labelled, Labelled |
| fine-tuning | term | training pretrained weights; hyphenated in every form (fine-tune, fine-tuned) | finetuning, Finetuning, finetuned, Finetuned, finetune, Finetune, fine tuning, Fine tuning, fine tuned, fine tune |
| pretrained | term | initialized with weights learned beforehand; written without a hyphen | pre-trained, Pre-trained, pre-training, Pre-training, pre-train |
| self-supervised | term | learned without labels | self supervised, Self supervised, selfsupervised |
| trimap | term | dataset annotation with pet, background and border classes | tri-map, Tri-map, tri map |
| border band | term | the border class of the trimap, counted as foreground |  |
| boundary band | term | a mask minus its erosion by a square window; the region compared by boundary IoU | contour band |
| warm-up | term | initial linear increase of the learning rate | warmup, Warmup, warm up |
| Wilcoxon signed-rank test | term | paired per-image test on seed-averaged scores over the test images | Wilcoxon signed rank, signed rank test |

Abbreviations (define once in the body as "long (SHORT)" at first use, then use SHORT):

- IoU: intersection over union
- FPN: feature pyramid network
- ViT: vision transformer

Symbols:

- $\mathbf{x}$: the input RGB image
- $\mathbf{F}$: the patch features of the last four frozen blocks, concatenated along channels on the patch grid
- $\phi$: the trained 1x1 convolution that projects the concatenated patch features to the first decoder width
- $i$: the index of a fusion step, counted from coarse to fine (1/4, 1/2, full resolution)
- $\mathbf{S}_i$: the stem features at the resolution of fusion step i
- $\mathbf{Z}_i$: the decoder features after fusion step i, with step zero denoting the projected patch features
- $\mathrm{up}(\cdot)$: bilinear upsampling to the next resolution in use (that of the stem features or of the input image)
- $[\cdot,\cdot]$: concatenation along the channel dimension
- $\beta_i$: the convolutional block of fusion step i
- $\psi$: the final 1x1 convolution that maps the last decoder features to the mask logit
- $\hat{\mathbf{y}}$: the predicted mask logit map at the input resolution
- $P$: the predicted binary foreground mask
- $G$: the ground-truth binary foreground mask
- $d$: the width of the boundary band in pixels
- $\mathcal{B}_d(\cdot)$: the boundary band of width d of a binary mask
