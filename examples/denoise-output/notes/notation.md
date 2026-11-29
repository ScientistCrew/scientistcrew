# Notation and names

Use the canonical name every time; never a listed variant.

| canonical | kind | definition | never write |
|---|---|---|---|
| Noise2Noise | method | the focal training target, from prior work (not a method we propose): the target is a second independent noisy shot of the same scene, with input and target swapped at random; 2 camera shots per scene | noise2noise, Noise2noise, Noise-2-Noise, Noise 2 Noise, Noise-to-Noise, Noise to Noise, noise-to-noise, N2N, n2n |
| clean target | baseline | training arm and upper reference whose target is the true clean image (hyphenate before a noun: clean-target training); its count of 1 camera shot per scene omits the cost of that image, so it never appears on a shot axis | N2C, n2c, Noise2Clean, noise2clean, Noise-to-Clean, clean-GT target, ground-truth target, clean-image target |
| 4-shot average | baseline | averaged target simulated as one Gaussian noise draw with standard deviation sigma divided by the square root of 4; 5 camera shots per scene | avg4, Avg4, avg-4, Avg-4, n2c_avg4, n2c\_avg4, four-shot average, Four-shot average, 4 shot average, 4-frame average |
| 16-shot average | baseline | averaged target simulated as one Gaussian noise draw with standard deviation sigma divided by the square root of 16; 17 camera shots per scene | avg16, Avg16, avg-16, Avg-16, n2c_avg16, n2c\_avg16, sixteen-shot average, Sixteen-shot average, 16 shot average, 16-frame average |
| blind spot | baseline | the single-shot training arm (one variant): random pixels of the noisy input are replaced by a neighbor and the loss is scored on those masked pixels only; 1 camera shot per scene. Hyphenate before a noun: blind-spot model | blindspot, Blindspot, BlindSpot, blind-spotting, N2S, n2s, blind spot model, blind spot models, Blind spot model, blind spot method, blind spot methods, blind spot training, blind spot variant |
| non-local means | baseline | training-free classical denoiser given the true sigma, not tuned | nonlocal means, Nonlocal means, non local means, Non local means, NL-means, NL means, NLmeans, NLM, nlm |
| wavelet shrinkage | baseline | training-free classical denoiser with BayesShrink soft thresholding, given the true sigma, not tuned; table and figure labels keep the full name | wavelet-BayesShrink, Wavelet-BayesShrink, BayesShrink-wavelet, BayesShrink wavelet denoiser |
| noisy input | baseline | the noisy test image scored as is (after clipping), the floor of the comparison | identity baseline, no-op baseline, unprocessed input |
| COCO | dataset | source of all training scenes and test images | Coco, coco, MS COCO, MS-COCO, MSCOCO, Microsoft COCO |
| train2017 | dataset | the COCO split from which the training pool of 13,600 images is drawn | Train2017, train-2017, train 2017, training2017 |
| val2017 | dataset | the COCO split from which the 200 test images are drawn; used only for testing | Val2017, val-2017, val 2017, validation2017 |
| training pool | term | the 13,600 train2017 images from which each run draws its training scenes | train pool, scene pool, image pool |
| test set | term | the 200 val2017 images with fixed test noise per sigma, shared by all methods | testset, testing set, evaluation set |
| PSNR | metric | peak signal-to-noise ratio in dB, computed per image and averaged over the test set; higher is better | Psnr, psnr, P-SNR, peak signal to noise ratio, Peak signal to noise ratio, peak-signal-to-noise ratio |
| SSIM | metric | structural similarity, computed per image on 8-bit RGB and averaged over the test set; higher is better | Ssim, ssim, S-SIM, structural similarity index, structural similarity index measure |
| image denoising | task | recovering a clean image from a noisy one; here synthetic additive Gaussian noise | image de-noising, de-noising, image denoisation |
| camera shot | term | one noisy capture of a scene; the unit in which training cost is counted | camera captures |
| shot budget | term | the total number of camera shots in a training set (1,700, 6,800 or 13,600 in the equal-budget experiment) | capture budget, capture budgets, frame budget, frame budgets, exposure budget, exposure budgets, photo budget, photo budgets |
| shots per scene | term | camera shots that one training scene costs under a given training target | photos per scene, shots per image |
| second shot | term | a second independent noisy camera shot of the same scene, which Noise2Noise needs | second capture, second noisy capture, second exposure, second noisy frame |
| single-shot | term | using one camera shot per scene (adjective, as in single-shot scenes) | singleshot, Singleshot, single-capture |
| multi-shot | term | using at least two shots per scene: Noise2Noise, the 4-shot average and the 16-shot average | multishot, Multishot, multiple-shot, multi-capture |
| scene count | term | the number of distinct training scenes in a run | scene-number |
| training target | term | what the network is asked to predict during training; the main variable of the comparison | supervision target, supervision targets |
| averaged target | term | a target with the noise level of a K-shot mean, simulated as one Gaussian draw (the 4-shot average and the 16-shot average); never described as an average of captured shots | avgK, AvgK, n2c_avgK, n2c\_avgK, averaged-shot target |
| blind-spot deficit | term | how far the blind-spot model scores below another arm on the same metric and setting | blind spot deficit, blind-spot gap, blind spot gap, blind-spot penalty |
| tie | term | mean PSNR difference under 0.2 dB between multi-shot strategies; reported without ranking | dead heat |
| equivalence test | term | paired two one-sided tests over seeds with a 0.2 dB PSNR margin | TOST |
| U-Net | term | the one residual encoder-decoder network shared by all learned arms | UNet, Unet, unet, U-net, u-net, U Net |
| squared-error loss | term | the training loss of every learned arm; the blind spot scores it on masked pixels only | L2 loss, L2-loss, $L_2$ loss, $\ell_2$ loss, MSE loss, mean-squared-error loss, mean squared error loss |
| Gaussian noise | term | synthetic additive Gaussian noise with standard deviation sigma on the 0-255 scale | gaussian noise, AWGN |
| noise level | term | the noise standard deviation sigma: 15, 25 or 50 | noise strength, noise intensity |
| self-supervised | term | training without clean targets (Noise2Noise and the blind spot) | self supervised, Self supervised, selfsupervised, self supervision, selfsupervision |
| Noise2Void | term | prior blind-spot method (cited work, not the name of our blind-spot arm) | noise2void, Noise2void, Noise-2-Void, Noise 2 Void, Noise-to-Void, N2V |
| Noise2Self | term | prior blind-spot method (cited work, not the name of our blind-spot arm) | noise2self, Noise2self, Noise-2-Self, Noise 2 Self, Noise-to-Self |
| BayesShrink | term | the thresholding rule used by wavelet shrinkage | Bayesshrink, bayesshrink, Bayes Shrink, Bayes-Shrink |
| DnCNN | term | prior supervised convolutional denoiser; cited, not run | DNCNN, DnCnn, dncnn, Dn-CNN |
| BM3D | term | prior classical denoiser; cited, not run | Bm3d, bm3d, BM-3D, BM 3D |

Abbreviations (define once in the body as "long (SHORT)" at first use, then use SHORT):

- PSNR: peak signal-to-noise ratio
- SSIM: structural similarity

Symbols:

- $\sigma$: the noise level: standard deviation of the additive Gaussian noise on the 0-255 scale
- $x$: the true clean image of a scene, with values in [0, 1]
- $j$: index of a shot of a scene
- $z_j$: the fixed unit-variance Gaussian noise of shot j of a scene (the averaged targets reuse the draw z_2, scaled down)
- $y_j$: noisy shot j of a scene, x plus sigma/255 times z_j; y_1 is the network input and y_2 the Noise2Noise target before the random swap
- $K$: number of shots whose mean an averaged target stands for (4 or 16)
- $\bar{y}_K$: the simulated K-shot average target
- $f_\theta$: the shared residual U-Net with weights theta
- $m$: the binary blind-spot mask (1 on masked pixels, shared across color channels)
- $\tilde{y}_1$: the first noisy shot with its masked pixels replaced by random neighbors
- $\mathcal{L}$: the training loss
- $n$: number of seeds behind a reported mean
- $p$: p-value of a statistical test
