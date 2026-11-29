# Brief for the paper

## Working title
A second shot beats more scenes: what self-supervised denoisers need

## The idea in one paragraph
Learned denoisers are trained on pairs of noisy and clean images, but a clean image is expensive to capture: in
practice it is the average of many exposures of a static scene. Self-supervised methods avoid clean targets, either
by pairing two independent noisy shots of the same scene (Noise2Noise) or by learning from a single shot with a blind
spot (Noise2Void / Noise2Self style). We compare these training targets with the same U-Net, loss and schedule, and
count what each one costs in camera shots. Two noisy shots are as good as a clean target at every noise level we
test. The number of training scenes barely matters in this regime: 100 scenes train a denoiser as well as 6,400. The
single-shot blind-spot model stays about 2 dB behind however many scenes it gets. So the cheapest route to a good
denoiser is a second shot of a few scenes, not more scenes and not clean targets.

## What we want to claim
- Noise2Noise matches clean-target training at sigma 15, 25 and 50 (within about 0.2 dB PSNR at 1,600 scenes), and
  both beat non-local means and wavelet shrinkage given the true noise level by a wide margin.
- More scenes do not help: from 100 to 6,400 training scenes, clean-target, Noise2Noise and blind-spot training each
  stay within a fraction of a dB.
- Under a fixed budget of camera shots (1,700 to 13,600), every strategy that uses at least two shots per scene
  (Noise2Noise, or a target averaged from 4 or 16 shots) reaches the same quality, and the single-shot blind-spot
  model is about 2 dB lower at every budget. Noise2Noise with 100 scenes (200 shots) beats the blind-spot model trained
  on 13,600 shots.
- The blind-spot gap grows as noise falls: at sigma 15 and 25 the blind-spot model is no better than non-local means;
  at sigma 50 it beats both classical methods.

## Where the results live
- results/runs.jsonl: one line per run: method (n2c = true clean target, n2c_avg4 / n2c_avg16 = target averaged from
  4 / 16 further shots, n2n = Noise2Noise, n2s = blind-spot; noisy, nlm, wavelet = the input and classical baselines),
  sigma, scenes, shots (camera shots the method's training set costs), seed, mean PSNR and SSIM over the 200 test
  images, parameters.
- results/per_image/<run>.npz: per-test-image psnr and ssim for every run.
- results/qual/: three test images chosen by a fixed rule (cases.json states it: the 10th, 50th and 90th percentile
  of the per-image PSNR difference between Noise2Noise and the clean-target model at sigma 50, 1,600 scenes, seed 0).
  For each: clean, noisy, and every method's output as PNGs. The 10th percentile case is where noisy targets fall
  furthest behind clean ones; show it.
- Code: experiments/train.py, experiments/classical.py, experiments/config.json (all settings), experiments/
  select_cases.py, experiments/prepare.py.

## Setup facts
- Images: 13,600 COCO train2017 images and 200 COCO val2017 test images, center-cropped and resized to 256 x 256 RGB.
- Synthetic additive Gaussian noise, sigma 15, 25, 50 on the 0-255 scale. Every scene has fixed shots (the same noise
  realization each time it is drawn); test noise is fixed per sigma and shared by all methods.
- Same U-Net (about 1.9M parameters, residual output) for every learned method; 6,000 iterations, batch 16, 128 px
  crops, Adam with cosine schedule and gradient clipping, L2 loss. Blind-spot: 2% of pixels replaced by a random
  neighbor in a 5 x 5 window, loss on those pixels only.
- 3 seeds per learned setting (seed changes the scenes, the shots and the initialization).

## Must-cite work
Noise2Noise (Lehtinen et al., ICML 2018), Noise2Void (Krull et al., CVPR 2019), Noise2Self (Batson and Royer, ICML
2019), DnCNN (Zhang et al., TIP 2017), non-local means (Buades et al., CVPR 2005), BayesShrink (Chang et al., TIP
2000), U-Net (Ronneberger et al., 2015), COCO (Lin et al., ECCV 2014).

## Anything to avoid
- Synthetic Gaussian noise only: do not claim the result for real camera noise; name it as the next step.
- The flat scene curve holds for this model size and training length; do not claim data never matters.
- PSNR differences under about 0.2 dB between the two-shot strategies are ties; do not rank them.
