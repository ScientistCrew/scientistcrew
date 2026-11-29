# Experimental setup (each fact quoted from its source file)

## baselines

- The classical baselines are evaluated at each noise level on test images with noise generated from the same seed rule as for the learned methods. (`experiments/classical.py`: "g.manual_seed(CFG["test_noise_seed"] + int(sigma))")
- Non-local means (scikit-image) is given the true noise level and uses filter strength h equal to 0.8 sigma, patch size 5, patch search distance 6 and fast mode. (`experiments/classical.py`: "return np.clip(denoise_nl_means(img, h=0.8 * sig, sigma=sig, patch_size=5, patch_distance=6,
                                        fast_mode=True, channel_axis=2), 0, 1)")
- Wavelet shrinkage (scikit-image) is given the true noise level and uses BayesShrink soft thresholding in YCbCr space with sigma rescaling enabled. (`experiments/classical.py`: "return np.clip(denoise_wavelet(img, sigma=sig, method="BayesShrink", mode="soft", channel_axis=2,
                                   convert2ycbcr=True, rescale_sigma=True), 0, 1)")
- The noisy-input reference scores the noisy test image itself after clipping it to [0, 1]. (`experiments/classical.py`: "if method == "noisy":
        return np.clip(img, 0, 1)")

## data

- The training pool holds 13,600 COCO train2017 images and the test set holds 200 COCO val2017 images, all at a side length of 256 pixels. (`experiments/prepare.py`: "S, N_TRAIN, N_TEST = 256, 13600, 200")
- Both image sets are drawn without replacement from the sorted COCO file lists with a NumPy generator seeded 2026. (`experiments/prepare.py`: "rng = np.random.default_rng(2026)
    tr = sorted((images / "train2017").glob("*.jpg"))")
- Training noise is fixed per shot: the noise of shot j of a scene is generated from a seed set by the run seed, the scene index and j, so it is the same every time that scene is sampled. (`experiments/train.py`: "g.manual_seed(int(seed) * 10_000_000 + int(i) * 64 + j)")

## evaluation

- The noise-level experiment trains n2c, n2n and n2s at sigma 15, 25 and 50 (0-255 scale) with 1,600 training scenes. (`experiments/config.json`: ""e1_noise": {
    "sigmas": [
      15,
      25,
      50
    ],
    "scenes": 1600
  }")
- The scene-count experiment trains n2c, n2n and n2s at sigma 25 with 100, 400, 1,600 and 6,400 training scenes. (`experiments/config.json`: ""e2_scenes": {
    "sigma": 25,
    "scenes": [
      100,
      400,
      1600,
      6400
    ]
  }")
- The shot-budget experiment trains n2c_avg16, n2c_avg4, n2n and n2s at sigma 25 with budgets of 1,700, 6,800 and 13,600 camera shots. (`experiments/config.json`: ""e3_shots": {
    "sigma": 25,
    "shots": [
      1700,
      6800,
      13600
    ],
    "strategies": [
      "n2c_avg16",
      "n2c_avg4",
      "n2n",
      "n2s"
    ]
  }")
- A training scene is counted as 1 shot for n2c and n2s, 2 shots for n2n and K + 1 shots for a K-shot average target. (`experiments/train.py`: "shots_per_scene = {"n2c": 1, "n2n": 2, "n2s": 1}.get(a.method, k + 1)")
- In the shot-budget experiment each method's number of training scenes is the budget divided by its shots per scene. (`experiments/run_all.py`: "want.append((m, CFG["e3_shots"]["sigma"], b // SHOTS_PER_SCENE(m), s))")
- Test noise is generated on the GPU with a seed equal to a base test-noise seed plus sigma, so it is the same for all learned methods and training seeds at a given noise level. (`experiments/train.py`: "g.manual_seed(CFG["test_noise_seed"] + int(a.sigma))
    noisy_t = T + sig * torch.randn(T.shape, generator=g, device=dev)")
- After the last training iteration each model denoises the full noisy test images, without blind-spot masking for any method, and its output is clipped to [0, 1]. (`experiments/train.py`: "outs.append(model(noisy_t[s:s + 20]).clamp(0, 1))")
- Qualitative examples come from the models trained at sigma 50 with 1,600 scenes and seed 0. (`experiments/config.json`: ""qualitative": {
    "sigma": 50,
    "scenes": 1600,
    "seed": 0
  }")
- The qualitative test images are those at the 10th, 50th and 90th percentiles of the per-image PSNR difference between Noise2Noise and the clean-target reference. (`experiments/select_cases.py`: "diff = pi(tag("n2n"))["psnr"] - pi(tag("n2c"))["psnr"]
    order = np.argsort(diff, kind="stable")
    picks = [int(order[int(round(p / 100 * (len(order) - 1)))]) for p in PCT]")

## hardware

- Each training run executes on a single CUDA GPU. (`experiments/train.py`: "dev = torch.device(f"cuda:{a.gpu}")")

## metrics

- For learned methods, PSNR is computed per image from the mean squared error over all pixels and color channels of the clipped floating-point output, with peak value 1. (`experiments/train.py`: "mse = ((a - b) ** 2).mean((1, 2, 3)).clamp(min=1e-12)
    return 10 * torch.log10(1 / mse)")
- For the classical baselines and the noisy input, PSNR is computed per image after rounding the output to 8 bits. (`experiments/classical.py`: "p = np.array([10 * np.log10(1 / max(((o.astype(np.float64) / 255 - r) ** 2).mean(), 1e-12))")
- SSIM is computed per image with scikit-image's structural_similarity on 8-bit RGB images with a data range of 255. (`experiments/train.py`: "ssim = np.array([structural_similarity(test[i], o8[i], channel_axis=2, data_range=255) for i in range(len(test))])")
- Each learned run reports the mean per-image PSNR and the mean per-image SSIM over the test set. (`experiments/train.py`: "seed=a.seed, iters=a.iters, psnr=float(p.mean()), ssim=float(ssim.mean()),")

## models

- Every learned method uses the same U-Net with four resolution levels whose channel counts are 1, 2, 4 and 8 times the base width. (`experiments/train.py`: "c = [w, 2 * w, 4 * w, 8 * w]")
- The U-Net base width is 32. (`experiments/config.json`: ""width": 32")
- Each U-Net block is two 3 x 3 convolutions, each followed by a leaky ReLU with negative slope 0.1, with no normalization layer. (`experiments/train.py`: "return nn.Sequential(nn.Conv2d(cin, cout, 3, 1, 1), nn.LeakyReLU(0.1, inplace=True),
                         nn.Conv2d(cout, cout, 3, 1, 1), nn.LeakyReLU(0.1, inplace=True))")
- The U-Net downsamples three times by 2 x 2 max pooling and upsamples by nearest-neighbor interpolation, concatenating the matching encoder features. (`experiments/train.py`: "e1 = self.e1(F.max_pool2d(e0, 2))
        e2 = self.e2(F.max_pool2d(e1, 2))
        e3 = self.e3(F.max_pool2d(e2, 2))
        up = lambda a, b: torch.cat([F.interpolate(a, size=b.shape[-2:], mode="nearest"), b], 1)")
- A final 1 x 1 convolution produces a three-channel residual that is added to the network input. (`experiments/train.py`: "return x + self.out(d)")
- The U-Net has 1,946,947 parameters. (`results/runs.jsonl`: ""params": 1946947")

## preprocessing

- Each image is converted to RGB, center-cropped to a square, resized to 256 x 256 pixels with bicubic interpolation and stored as 8-bit integers. (`experiments/prepare.py`: "im = im.crop(((w - m) // 2, (h - m) // 2, (w - m) // 2 + m, (h - m) // 2 + m))
    return np.asarray(im.resize((S, S), Image.BICUBIC))")
- Noise is synthetic additive Gaussian noise with standard deviation sigma/255, added to images scaled to [0, 1] without clipping or re-quantizing the noisy result. (`experiments/train.py`: "noisy = clean + sig * n0")
- At each training step one random crop position is drawn and shared by all images in the batch, for both input and target. (`experiments/train.py`: "oy, ox = (torch.randint(0, S - cs + 1, (2,), generator=gen, device=dev)).tolist()")
- With probability 0.5 the whole batch, input and target alike, is flipped horizontally. (`experiments/train.py`: "if torch.rand(1, generator=gen, device=dev).item() < 0.5:
            noisy = noisy.flip(-1)")

## seeds

- Each learned setting is trained with three seeds (0, 1 and 2). (`experiments/config.json`: ""seeds": [
    0,
    1,
    2
  ]")
- PyTorch is seeded with the run seed before the network is initialized. (`experiments/train.py`: "torch.manual_seed(a.seed)")
- The crop, flip, blind-spot mask and Noise2Noise swap draws come from a PyTorch generator seeded with the run seed. (`experiments/train.py`: "gen = torch.Generator(device=dev)
    gen.manual_seed(a.seed)")
- The base test-noise seed is 777. (`experiments/config.json`: ""test_noise_seed": 777")

## splits

- The training scenes of a run are drawn without replacement from the training pool by a NumPy generator seeded 20,000 plus the run seed. (`experiments/train.py`: "rng = np.random.default_rng(20_000 + a.seed)
    scenes = np.sort(rng.choice(len(pool), a.scenes, replace=False))")

## training

- Each training batch samples scenes uniformly with replacement from the run's scene subset. (`experiments/train.py`: "j = rng.integers(0, len(scenes), bs)")
- The clean-target reference (n2c) takes the first noisy shot as input and the true clean image as target. (`experiments/train.py`: "elif a.method == "n2c":
            target = clean")
- Noise2Noise (n2n) uses two independent noisy shots of a scene as input and target, swapping their roles for each sample with probability 0.5. (`experiments/train.py`: "swap = (torch.rand(bs, 1, 1, 1, device=dev, generator=gen) < 0.5).float()
            n0, n1 = n0 * (1 - swap) + n1 * swap, n1 * (1 - swap) + n0 * swap
            target = clean + sig * n1")
- The K-shot average targets (n2c_avg4 and n2c_avg16) are simulated as the clean image plus one fixed Gaussian noise draw with standard deviation sigma divided by the square root of K, while the input is the first noisy shot. (`experiments/train.py`: "target = clean + sig / math.sqrt(k) * shot(ids, 1, a.seed, (3, S, S), dev)")
- The blind-spot method (n2s) selects each pixel independently at random for masking, with one mask shared by the three color channels. (`experiments/train.py`: "m = (torch.rand(b, 1, h, w, device=x.device, generator=gen) < frac).float()")
- The blind-spot masking probability is 0.02 per pixel. (`experiments/config.json`: ""blind_frac": 0.02")
- Each masked pixel is replaced by a neighbor whose row and column offsets are drawn from -2 to 2 (a 5 x 5 window), where a zero offset is changed to a shift of one column and coordinates are clamped at the crop border. (`experiments/train.py`: "dy = torch.randint(-2, 3, (b, 1, h, w), device=x.device, generator=gen)
    dx = torch.randint(-2, 3, (b, 1, h, w), device=x.device, generator=gen)
    same = (dy == 0) & (dx == 0)
    dx = torch.where(same, torch.ones_like(dx), dx)
    yy = torch.arange(h, device=x.device).view(1, 1, h, 1)
    xx = torch.arange(w, device=x.device).view(1, 1, 1, w)
    sy = (yy + dy).clamp(0, h - 1)
    sx = (xx + dx).clamp(0, w - 1)")
- The blind-spot loss is the mean squared error between the network output and the original noisy crop over the masked pixels only. (`experiments/train.py`: "loss = (((out - noisy) ** 2) * m).sum() / (m.sum() * 3).clamp(min=1)")
- The clean-target, average-target and Noise2Noise models minimize the mean squared error between the output and the target. (`experiments/train.py`: "loss = F.mse_loss(model(noisy), target)")
- All models are trained with the Adam optimizer, with only the learning rate set explicitly. (`experiments/train.py`: "opt = torch.optim.Adam(model.parameters(), lr=CFG["lr"])")
- Every model is trained for 6,000 iterations with a batch size of 16 and 128 x 128 pixel crops. (`experiments/config.json`: ""iters": 6000,
  "batch": 16,
  "crop": 128,")
- The base learning rate is 0.0003 and the warmup lasts 200 iterations. (`experiments/config.json`: ""lr": 0.0003,
  "warmup": 200,")
- The learning rate is the base rate multiplied by a linear warmup factor and by a half-cosine decay toward zero that spans the whole training run. (`experiments/train.py`: "g["lr"] = CFG["lr"] * min(1.0, (it + 1) / CFG["warmup"]) * 0.5 * (1 + math.cos(math.pi * it / a.iters))")
- The gradient norm is clipped to 1.0. (`experiments/config.json`: ""clip": 1.0")

## Not found in the repository

- Hardware: no file states the GPU model, the number of GPUs or the runs per GPU used. run_all.py defaults to one GPU and one run per GPU, its docstring shows '--gpus 0 1 2 --per-gpu 2' and README.md shows '--gpus 0'; which was used is not recorded. README.md says a rerun takes about 7 GPU-hours; train_s in results/runs.jsonl is per-run wall-clock time on unrecorded hardware.
- Software: no requirements file; versions of Python, PyTorch, NumPy, scikit-image and Pillow are not recorded (a cpython-310 cache file for run_all.py suggests Python 3.10 but does not prove what ran the experiments).
- Library defaults: Adam betas, epsilon and weight decay and the network weight initialization are not set in code, so PyTorch defaults of an unrecorded version apply.
- Classical baselines: the wavelet family and decomposition level are not set in classical.py (scikit-image defaults of an unrecorded version apply), and no parameter tuning for non-local means or wavelet shrinkage is recorded; h = 0.8 sigma is fixed in code. No BM3D or DnCNN baseline was found in the code.
- Code vs description (code wins): train.py's docstring and brief.md describe the n2c_avgK target as the mean of K further shots, but the code adds a single Gaussian draw with standard deviation sigma/sqrt(K) and does not simulate or average K shots. That draw uses shot index 1, so it is the same noise map as the Noise2Noise second shot at that scene and seed, scaled by 1/sqrt(K).
- Code vs description (code wins): brief.md says 2% of pixels are replaced; the code masks each pixel independently with probability 0.02, so the fraction per crop varies. Coordinate clamping also lets a masked pixel on the crop border be replaced by its own value, so the blind spot is not strict there.
- Code vs description: the select_cases.py docstring and brief.md call the 10th-percentile case the one where noisy targets fall furthest behind clean ones; the code picks the 10th percentile (index round(p/100 * (n - 1)) of an ascending stable sort), not the minimum.
- Augmentation: the crop position and flip are drawn once per batch, not per image. They are not matched across methods after the random streams diverge, because n2n and n2s take extra draws (swap, mask) from the same generator.
- Scene subsets: methods share scenes and first-shot noise only at the same seed and scene count; subsets of different sizes are not guaranteed to be nested, the shot-budget experiment compares methods on different scene counts, and a run using the whole 13,600-image pool has the same scene set for every seed.
- Shot accounting: n2c is counted as one shot per scene although its clean target is not a captured shot, so its count is not a camera cost.
- Metric mismatch: PSNR uses floating-point outputs for learned methods and 8-bit rounded outputs for the classical baselines and noisy input; SSIM uses 8-bit outputs for all. The SSIM window is not set (scikit-image default).
- No validation split, checkpoint selection or convergence check was found in the code; each model is scored after the final iteration. The config defines one model size and one training length and no ablations.
- Aggregation: no script in experiments/ combines results across seeds or tests differences, so the summary statistic, spread and significance test over seeds are not defined by the code.
- Data provenance: the image caches are outside the repository (config.json 'cache'), the training and test file lists are not included (only the file names of the qualitative cases appear in results/qual/cases.json), and result records carry no code or config version.
- Noise is synthetic Gaussian only; no real camera noise data was found in the repository.
