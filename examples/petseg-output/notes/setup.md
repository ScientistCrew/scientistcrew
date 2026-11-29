# Experimental setup (each fact quoted from its source file)

## baselines

- The U-Net baselines are segmentation_models_pytorch U-Nets with one output channel, built with or without pretrained encoder weights as configured, and all their parameters are trained. (`experiments/train.py`: "return smp.Unet(spec["encoder"], encoder_weights=spec.get("weights"), classes=1)")
- U-Net (scratch) uses a ResNet-34 encoder with no pretrained weights. (`experiments/config.json`: ""encoder": "resnet34",
      "label": "U-Net (scratch)"")
- The pretrained U-Net uses a ResNet-34 encoder with ImageNet weights. (`experiments/config.json`: ""encoder": "resnet34",
      "weights": "imagenet",
      "label": "U-Net (ResNet-34, ImageNet)"")
- The FPN baseline uses a MiT-B2 encoder with ImageNet weights. (`experiments/config.json`: ""encoder": "mit_b2",
      "weights": "imagenet",
      "label": "FPN (MiT-B2, ImageNet)"")
- The FPN is the segmentation_models_pytorch implementation with one output channel, and all its parameters are trained. (`experiments/train.py`: "return smp.FPN(spec["encoder"], encoder_weights=spec.get("weights"), classes=1)")
- DINOv2 + linear applies batch normalisation and a 1x1 convolution to the patch features and upsamples the logits bilinearly to the input size. (`experiments/train.py`: "self.head = nn.Sequential(nn.BatchNorm2d(self.enc.dim), nn.Conv2d(self.enc.dim, 1, 1))")
- DINOv2 + conv head applies a 1x1 convolution to 256 channels, one 256-channel convolutional block and a 1x1 output convolution at patch resolution, then upsamples the logits bilinearly to the input size. (`experiments/train.py`: "self.head = nn.Sequential(nn.Conv2d(self.enc.dim, 256, 1), block(256, 256), nn.Conv2d(256, 1, 1))")

## data

- We use the Oxford-IIIT Pet dataset, taking the training pool from its trainval annotation list and the test data from its test list. (`experiments/prepare.py`: "for split in ("trainval", "test"):")
- The training pool consists of 3,680 trainval images. (`brief.md`: "Oxford-IIIT Pet: 3,680 trainval images")
- Every recorded run was scored on 3,669 test images. (`results/runs.jsonl`: ""n_test": 3669")

## evaluation

- There is no validation split or model selection. (`brief.md`: "with no validation set and no model selection.")
- The model as it stands after the final training iteration is evaluated on the test split. (`experiments/train.py`: "train_s = time.time() - t0

    te_img = np.load(cache / "test_img.npy", mmap_mode="r")")
- At test time a pixel is predicted as foreground when its logit is greater than zero. (`experiments/train.py`: "pr = (logit.float() > 0).float()")
- The whole test split is processed in batches of 32, and predictions are scored against the resized masks. (`experiments/train.py`: "for s in range(0, len(te_img), 32):")
- Qualitative cases are the test images at the 10th, 30th, 50th, 70th and 90th percentiles of the per-image boundary IoU difference between StemFuse and a baseline. (`experiments/select_cases.py`: "PCT = [10, 30, 50, 70, 90]")
- The qualitative comparison uses the seed-0 runs at the ablation budget of 100 labels. (`experiments/select_cases.py`: "pi = lambda m: np.load(ROOT / "results" / "per_image" / f"{m}_b{b}_s0.npz")")
- The qualitative baseline is the non-StemFuse main method with the highest mean IoU at that budget. (`experiments/select_cases.py`: "base = max((m for m in means if m != "stemfuse"), key=lambda m: np.mean(means[m]))")
- The rule selected DINOv2 + conv head as the qualitative baseline. (`results/qual/cases.json`: ""baseline": "dino_head"")

## hardware

- The recorded runs report an NVIDIA H200 NVL GPU. (`results/runs.jsonl`: ""gpu": "NVIDIA H200 NVL"")
- Each training run uses a single GPU device. (`experiments/train.py`: "dev = torch.device(f"cuda:{a.gpu}")")

## metrics

- IoU is the foreground intersection over union computed for each image, with an empty union scored as 1. (`experiments/train.py`: "iou = torch.where(union > 0, inter / union.clamp(min=1), torch.ones_like(union))")
- A mask's boundary band is the mask minus its erosion by a square window of side 2d + 1. (`experiments/train.py`: "eroded = 1 - F.max_pool2d(1 - m, 2 * d + 1, 1, d)
    return m - eroded")
- Boundary IoU is the per-image IoU between the boundary bands of the prediction and the ground truth, with an empty union scored as 1. (`experiments/train.py`: "biou = torch.where(bu > 0, bi / bu.clamp(min=1), torch.ones_like(bu))")
- The main boundary band width d is 13 pixels, about 2% of the diagonal of a 448 x 448 image. (`experiments/config.json`: "13 px is 2% of the 448 px image diagonal")
- A second, thin boundary IoU uses a band width of 5 pixels. (`experiments/config.json`: ""boundary_px_thin": 5")
- Each run reports IoU and both boundary IoU scores as unweighted means of the per-image values over the test images. (`experiments/train.py`: "iou=float(iou.mean()), biou=float(biou.mean()), biou_thin=float(biou5.mean())")
- The reported parameter count includes only parameters that require gradients, so a frozen backbone is excluded. (`experiments/train.py`: "if not p.requires_grad:
            continue")

## models

- The DINOv2 methods use the ViT-S/14 model (dinov2_vits14) loaded through torch.hub from a local copy of the DINOv2 repository. (`experiments/train.py`: "self.vit = torch.hub.load(str(DINO_HUB), "dinov2_vits14", source="local")")
- The backbone returns patch features at 1/14 of the input height and width. (`experiments/train.py`: "returns patch features (B, C, H/14, W/14) from the last n blocks, concatenated.")
- Patch features from the last n transformer blocks are reshaped to a spatial grid and concatenated along the channel dimension. (`experiments/train.py`: "f = self.vit.get_intermediate_layers(x, n=self.layers, reshape=True)")
- By default the DINOv2 methods use the last four blocks and keep the backbone frozen. (`experiments/train.py`: "kw = dict(layers=spec.get("layers", 4), frozen=spec.get("frozen", True))")
- Each concatenated block contributes 384 feature channels. (`experiments/train.py`: "self.dim = 384 * layers")
- A frozen DINOv2 backbone receives no gradients and stays in evaluation mode during training. (`experiments/train.py`: "self.vit.requires_grad_(False).eval()")
- A convolutional block consists of two 3x3 convolutions, each without bias and followed by batch normalisation and ReLU, with any stride applied in the first convolution. (`experiments/train.py`: "return nn.Sequential(nn.Conv2d(cin, cout, 3, stride, 1, bias=False), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
                         nn.Conv2d(cout, cout, 3, 1, 1, bias=False), nn.BatchNorm2d(cout), nn.ReLU(inplace=True))")
- The StemFuse stem is a chain of three convolutional blocks on the input image with 32, 64 and 96 channels at full, 1/2 and 1/4 resolution. (`experiments/train.py`: "self.s1 = block(3, 32)            # 1/1
        self.s2 = block(32, 64, 2)        # 1/2
        self.s4 = block(64, 96, 2)        # 1/4")
- StemFuse projects the DINOv2 features to 128 channels with a 1x1 convolution, then from coarse to fine upsamples the decoder features bilinearly, concatenates the stem features and applies a convolutional block with 128, 64 and 32 output channels at 1/4, 1/2 and full resolution. (`experiments/train.py`: "self.proj = nn.Conv2d(self.enc.dim, 128, 1)
        self.d4 = block(128 + 96, 128)
        self.d2 = block(128 + 64, 64)
        self.d1 = block(64 + 32, 32)")
- A 1x1 convolution on the last decoder stage gives one logit map, which is bilinearly resized to the input size. (`experiments/train.py`: "return F.interpolate(self.out(z), size=x.shape[-2:], mode="bilinear", align_corners=False)


def build(method):")
- The proposed StemFuse model decodes up to full resolution. (`experiments/config.json`: ""levels": 1,
      "label": "StemFuse (ours)"")
- The Stem to 1/4 ablation stops decoding at 1/4 resolution. (`experiments/config.json`: ""levels": 4,
      "label": "Stem to 1/4"")
- The Stem to 1/2 ablation stops decoding at 1/2 resolution. (`experiments/config.json`: ""levels": 2,
      "label": "Stem to 1/2"")
- In the resolution ablations the full-resolution first stem block is still computed, because the coarser stem blocks take its output as input. (`experiments/train.py`: "f1 = self.s1(x)
        f2 = self.s2(f1)
        f4 = self.s4(f2)")
- The last-block ablation is full-resolution StemFuse using features from only the last DINOv2 block. (`experiments/config.json`: ""levels": 1,
      "layers": 1,
      "label": "Last block only"")
- The fine-tuning ablation is full-resolution StemFuse with the DINOv2 backbone trained together with the stem and decoder. (`experiments/config.json`: ""frozen": false,
      "label": "Fine-tuned backbone"")

## preprocessing

- The task is binary segmentation in which the foreground is the trimap's pet class together with its border band, and the background is trimap class 2. (`experiments/prepare.py`: "msk[i] = (np.asarray(tm) != 2).astype(np.uint8)")
- All images and masks are brought to a fixed size of 448 x 448 pixels once, before training and testing. (`experiments/prepare.py`: "S = 448")
- Images are converted to RGB and resized to the square input size with bicubic interpolation, without preserving the aspect ratio. (`experiments/prepare.py`: "convert("RGB").resize((S, S), Image.BICUBIC)")
- Trimaps are resized to the same size with nearest-neighbour interpolation. (`experiments/prepare.py`: "resize((S, S), Image.NEAREST)")
- For all methods, inputs are scaled to [0, 1] and normalised with the ImageNet channel mean (0.485, 0.456, 0.406) and standard deviation (0.229, 0.224, 0.225). (`experiments/train.py`: "MEAN = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
STD = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)")
- Training uses random resized crops with an area factor drawn uniformly from [0.5, 1] and an aspect ratio drawn log-uniformly from [3/4, 4/3]. (`experiments/train.py`: "s = torch.sqrt(torch.empty(b, device=img.device).uniform_(0.5, 1.0, generator=gen))
    ar = torch.exp(torch.empty(b, device=img.device).uniform_(math.log(3 / 4), math.log(4 / 3), generator=gen))")
- Each side of the crop is capped at the corresponding side of the image. (`experiments/train.py`: "sx, sy = sx.clamp(max=1), sy.clamp(max=1)")
- Training images and masks are flipped horizontally with probability 0.5. (`experiments/train.py`: "flip = (torch.rand(b, device=img.device, generator=gen) < 0.5).float() * 2 - 1")
- Crops are resampled to the input size bilinearly with reflection padding for images and by nearest neighbour with border padding for masks. (`experiments/train.py`: "img = F.grid_sample(img, grid, mode="bilinear", align_corners=False, padding_mode="reflection")
    msk = F.grid_sample(msk, grid, mode="nearest", align_corners=False, padding_mode="border")")
- Photometric jitter draws one brightness shift from [-0.2, 0.2] and one contrast factor from [0.8, 1.2] per training image. (`experiments/train.py`: "br = torch.empty(b, 1, 1, 1, device=img.device).uniform_(-0.2, 0.2, generator=gen)
    ct = torch.empty(b, 1, 1, 1, device=img.device).uniform_(0.8, 1.2, generator=gen)")
- Contrast is scaled about the image's mean intensity, the brightness shift is added, and the result is clamped to [0, 1]. (`experiments/train.py`: "img = ((img - m) * ct + m + br).clamp(0, 1)")

## seeds

- Each run configuration is repeated with three seeds: 0, 1 and 2. (`experiments/config.json`: ""seeds": [
    0,
    1,
    2
  ]")
- The run seed seeds the global PyTorch and NumPy generators before the model is built. (`experiments/train.py`: "torch.manual_seed(a.seed)
    np.random.seed(a.seed)")
- The run seed also seeds the separate generators used for augmentation and batch sampling. (`experiments/train.py`: "gen.manual_seed(a.seed)
    rng = np.random.default_rng(a.seed)")

## splits

- Models are trained with label budgets of 25, 100, 400 and 3,680 images, the last being the whole training pool. (`experiments/config.json`: ""budgets": [
    25,
    100,
    400,
    3680
  ]")
- A budget smaller than the pool is split as evenly as possible over the breeds, with the remainder going to randomly chosen breeds and images drawn without replacement within each breed. (`experiments/train.py`: "per[rng.permutation(len(classes))[: budget - per.sum()]] += 1")
- The labeled subset depends only on the budget and the seed, so all methods train on the same images for a given budget and seed. (`experiments/train.py`: "rng = np.random.default_rng(10_000 + seed)")
- At the full budget every training image is used, so the seed does not change which images are used. (`experiments/train.py`: "if budget >= n:
        return np.arange(n)")

## training

- The four ablations are run only at a budget of 100 labeled images. (`experiments/config.json`: ""ablation_budget": 100")
- The six main methods are run at all four budgets and the four ablations at one budget, each over all seeds. (`experiments/run_all.py`: "for m in CFG["ablations"]:
        for s in CFG["seeds"]:
            out.append((m, CFG["ablation_budget"], s))")
- Every model is trained for 3,000 iterations regardless of the label budget. (`experiments/config.json`: ""iters": 3000")
- The training batch size is 8. (`experiments/config.json`: ""batch": 8")
- Each batch is drawn uniformly at random with replacement from the labeled subset. (`experiments/train.py`: "j = rng.integers(0, len(idx), bs)")
- All models are optimised with AdamW, with the configured weight decay applied to every parameter group. (`experiments/train.py`: "opt = torch.optim.AdamW(groups, weight_decay=CFG["weight_decay"])")
- The weight decay is 0.0001. (`experiments/config.json`: ""weight_decay": 0.0001")
- The base learning rate for parameters that are neither a pretrained ImageNet encoder nor the DINOv2 backbone, including all of the from-scratch U-Net, is 0.001. (`experiments/config.json`: ""lr_new": 0.001")
- ImageNet-pretrained encoders use a base learning rate of 0.0001. (`experiments/config.json`: ""lr_pretrained": 0.0001")
- Encoder parameters get the pretrained learning rate only when the method loads pretrained encoder weights. (`experiments/train.py`: "elif n.startswith("encoder.") and spec.get("weights"):")
- In the fine-tuning ablation the DINOv2 backbone uses a base learning rate of 0.00001. (`experiments/config.json`: ""lr_dino_finetune": 1e-05")
- All learning rates are multiplied by a linear warm-up factor times a half-cosine decay towards zero over the training iterations. (`experiments/train.py`: "mult = min(1.0, (it + 1) / warm) * 0.5 * (1 + math.cos(math.pi * f))")
- The linear warm-up lasts 100 iterations. (`experiments/config.json`: ""warmup": 100")
- The loss is the sum of binary cross-entropy on the logits, averaged over pixels, and a soft Dice loss with smoothing constant 1, computed per image and averaged over the batch. (`experiments/train.py`: "dice = 1 - (2 * (p * y).sum((1, 2, 3)) + 1) / (p.sum((1, 2, 3)) + y.sum((1, 2, 3)) + 1)
        loss = F.binary_cross_entropy_with_logits(logit, y) + dice.mean()")
- The model forward pass runs under bfloat16 automatic mixed precision in both training and testing. (`experiments/train.py`: "with torch.autocast("cuda", dtype=torch.bfloat16):")

## Not found in the repository

- Library versions (Python, torch, torchvision, segmentation-models-pytorch, NumPy, Pillow, CUDA) are not stated; no requirements or environment file was found.
- The DINOv2 hub commit and weight file are not recorded; train.py loads dinov2_vits14 from a local checkout in ~/.cache/torch/hub. The pretraining data of those weights is not stated in the code or configs.
- The exact ImageNet weight versions that segmentation-models-pytorch loaded for ResNet-34 and MiT-B2 are not recorded.
- Library defaults are not set in code and depend on the unrecorded versions: U-Net and FPN decoder settings, AdamW betas and epsilon, and the norm argument of get_intermediate_layers (not passed).
- Trainable-parameter counts are recorded in results/runs.jsonl (field trainable_params) and need evidence recipes. The frozen backbone's parameter count and total model sizes are not stored.
- stemfuse_l4 and stemfuse_l2 still instantiate the decoder blocks that forward never uses (d2 and d1 for l4, d1 for l2), and their recorded trainable_params include them, so the counts overstate the parameters in use.
- The number of breeds is not stated in any code or config file (prepare.py reads breed IDs from the second column of the split lists). With fewer labels than breeds, some breeds get no image; whether this happens at 25 labels depends on that count.
- Dataset sizes are not hard-coded as such: 3,680 is the largest budget in config.json and is stated in brief.md; 3,669 is n_test in results/runs.jsonl and is stated in brief.md. The cached arrays lie outside the repository and were not inspected. The dataset download source and version are not stated.
- Config versus code: config.json sets image_size = 448, but only select_cases.py reads it; prepare.py, which produced the resized data, hard-codes S = 448. The values agree.
- Config versus code: config.json lr_note names only ImageNet encoders for lr_pretrained and does not mention decoders. In param_groups, only encoder.* parameters of methods with weights get lr_pretrained; U-Net and FPN decoders and segmentation heads use lr_new.
- Boundary band at the image border: the max-pooling erosion does not treat pixels outside the image as background, so foreground edges lying on the image border are not counted as boundary. The repository does not establish that this matches the reference Boundary IoU implementation; state the definition used and verify before saying it follows Cheng et al. without qualification.
- No rationale for the 5 px thin band is given beyond reporting it as a second score. 13 px is a rounding of 2% of the 448 x 448 diagonal.
- Augmentation: because each crop side is capped after the area and aspect ratio are drawn, the realised crop area can be smaller than the drawn area factor.
- Nondeterminism: train.py sets no deterministic torch or cuDNN options, so reruns with the same seed need not match exactly.
- No hyperparameter search, per-method tuning or convergence check is recorded; training logs and loss curves are absent (run_all.py writes logs/, which is not in the repository).
- The number of GPUs, concurrent runs per GPU, CPU, memory and the launch command actually used are not recorded (run_all.py defaults to GPU 0 with one job per GPU; the README example uses --gpus 0 1 2). brief.md says GPUs were shared with other jobs, so train_s and infer_ms_per_image must not be reported.
- The README's figure of about 8 GPU-hours for a rerun is not backed by any log in the repository.
- The qualitative rule's 'strongest baseline' is chosen by mean IoU, although the cases are ranked by boundary IoU difference; the paper should say 'highest-IoU baseline' rather than imply it is strongest on boundary IoU.
- The paired per-image Wilcoxon test named in brief.md is not implemented in any script in experiments/ and no test output was found in results/.
