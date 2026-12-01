# Verified related work

Writers cite only the keys below. Every entry was fetched with `scientistcrew cite add`; do not edit paper/refs.bib.
One-liners rest on each paper's reading card and abstract (`scientistcrew cite card KEY`). Do not attribute more to a
paper than its line says. "Core" = expected by a reviewer or named in the brief. "Optional" = cite if space allows.

## self_supervised_denoising

- `lehtinen2018noise2noise` (core, must-cite): Noise2Noise; learns restoration from corrupted examples only, at performance at and sometimes exceeding clean-target training.
  - Differs: we compare a second shot with clean, averaged and blind-spot targets under one U-Net and schedule, count camera shots and vary scene count (sigma 25).
- `krull2019noise2void` (core, must-cite): Noise2Void; trains from single noisy images with neither noisy pairs nor clean targets; reports a moderate drop against methods that have them, and compares favorably to training-free methods.
  - Differs: our blind spot is a Noise2Void-style variant whose cost we count in shots and scenes. Its standing against non-local means here depends on the noise level (see ledger), so do not cite this paper as agreeing with that part.
- `batson2019noise2self` (core, must-cite): Noise2Self; self-supervision framework for J-invariant denoisers, assuming noise independent across measurement dimensions and a correlated signal; needs no clean data.
  - Differs: we run one random-neighbor masking variant, give it the unmasked image at test time, and compare it with multi-shot targets by shot cost.

## blind_spot_variants

None of these is run. Our blind-spot deficit applies to our one variant only.
For "later methods narrow the gap to supervised training", cite only laine, pang, moran or krull2020 (their abstracts report it); wang and huang do not state it.

- `laine2019highquality` (core): improved blind-spot networks; reports quality on par with state-of-the-art neural denoisers for i.i.d. additive Gaussian noise.
  - Differs: closest stronger single-shot method for our noise model; we use simple masked-pixel replacement.
- `pang2021recorruptedtorecorrupted` (core): Recorrupted-to-Recorrupted; builds noisy/noisy pairs from each noisy image, with a loss statistically equivalent to the supervised one; reports being competitive with representative supervised denoisers.
  - Differs: it synthesizes pairs from noisy images; our pairs come from a second shot of the scene.
- `huang2021neighbor2neighbor` (core): Neighbor2Neighbor; forms training pairs by sub-sampling neighboring pixels of one noisy image, avoiding heavy dependence on noise-distribution assumptions.
  - Differs: a single-shot route to pairs that we do not test.
- `wang2022blind2unblind` (optional): Blind2Unblind; makes blind spots visible to recover information lost by blind-spot denoising; reports superior results to previous work.
- `moran2020noisier2noise` (optional): Noisier2Noise; trains from one noisy realization per example plus a statistical noise model; reports competitiveness with methods that need richer data.
- `krull2020probabilistic` (optional): Probabilistic Noise2Void; predicts per-pixel intensity distributions and combines them with a noise description; reports competitive results with supervised methods on microscopy data.

## supervised_denoisers

- `zhang2017beyond` (core, must-cite): DnCNN; feed-forward denoising CNN with residual learning and batch normalization, including Gaussian denoising at unknown noise level.
  - Differs: not run; we fix one residual U-Net and study the training target.
- `ronneberger2015unet` (core, must-cite): U-Net, a convolutional network introduced for biomedical image segmentation (title only, no abstract fetched: cite for the architecture alone).

## classical_denoising

- `buadesnonlocal` (core, must-cite, baseline): non-local means, denoising by nonlocal averaging of all pixels in the image (CVPR 2005).
- `chang2000adaptive` (core, must-cite, baseline): BayesShrink, an adaptive data-driven threshold for wavelet soft-thresholding denoising.
- `dabov2007image` (optional): BM3D; groups similar blocks into 3-D arrays and filters them collaboratively in a transform domain. Not run: cite when limiting the classical comparison.

## clean_target_capture

Wording warning: only `zhang2019poissongaussian` states in its abstract that clean images come from image averaging
(fluorescence microscopy). The other three abstracts do not say averaging. So do not write "real-noise benchmarks
average many exposures" and cite all four. Safe form: "Real-noise datasets construct their reference images through
dedicated capture and processing \citep{...}, for example by image averaging in microscopy \citep{zhang2019poissongaussian}."
This is narrower than the wording in outline.json.

- `zhang2019poissongaussian` (core): fluorescence microscopy denoising dataset (Poisson-Gaussian noise); uses image averaging to obtain ground truth images.
- `abdelhamed2018highquality` (core): SIDD; systematic ground-truth estimation for noisy smartphone images; reports that CNNs train better on this ground truth than on low-ISO proxies.
  - Differs: real camera noise, which we do not test (next step).
- `plotz2017benchmarking` (core): Darmstadt Noise Dataset; real photographs with a low-ISO reference, corrected for misalignment, exposure and low-frequency bias.
- `anaya2018renoir` (optional): RENOIR; low-light noisy color images with spatially and intensity-aligned low-noise images of the same scenes.

## denoiser_data_scaling

- `klug2023analyzing` (core, closest prior study): sample complexity of self-supervised reconstruction for methods giving unbiased estimates of supervised-loss gradients, including Noise2Noise; analysis says they match supervised training but need more examples, and experiments (denoising, accelerated MRI) show the gap vanishing as examples grow.
  - Differs: they measure extra training examples against supervised training; we count camera shots across clean, averaged, paired and blind-spot targets and vary scenes at sigma 25. Their result does not cover our blind-spot arm by this summary, so do not extend it to blind spots. Our Noise2Noise penalty at the fewest scenes belongs next to this citation; do not claim our scene curve contradicts or confirms their theory.
- `klug2022scaling` (core): scaling laws for deep image reconstruction including denoising; gains from more training images slow considerably at moderate set sizes, even with network size scaled up (published at ICLR 2023; entry is the arXiv record).
  - Differs: we fix network size and training length, compare training targets, and test scene counts at sigma 25 only.

## coco_data

- `lin2014microsoft` (core, must-cite): Microsoft COCO dataset (title only, no abstract fetched: cite as the image source alone).

## Datasets, baselines and tools

- `lin2014microsoft`: COCO; source of train2017 training scenes and val2017 test images.
- `buadesnonlocal`: non-local means baseline.
- `chang2000adaptive`: BayesShrink threshold of the wavelet shrinkage baseline.
- `lehtinen2018noise2noise`: source of the Noise2Noise target.
- `krull2019noise2void`, `batson2019noise2self`: sources of the blind-spot arm's idea.
- `ronneberger2015unet`: backbone of every learned arm.
- `wang2004image` (core): SSIM, an image quality index based on degradation of structural information.
- `vanderwalt2014scikitimage` (core): scikit-image library; the code uses it for non-local means, wavelet shrinkage and SSIM (the code, not the paper's abstract, supports that use).
- `paszke2019pytorch` (optional): PyTorch, the deep learning library the training code is written in.
- `kingma2014adam` (core): Adam, a first-order stochastic optimizer based on adaptive moment estimates; the optimizer of every learned arm.

## Bibliography notes

- `buadesnonlocal` has no year field: the DOI record carries none, and DBLP, OpenAlex and Semantic Scholar did not
  return another record. The venue name in the entry contains 2005. The key also lacks a year; use it as written.
  paper/main.tex declares the prime character in that venue name so pdfLaTeX can set it.
- arXiv records stand in for published versions because DBLP did not respond: `lehtinen2018noise2noise` (ICML 2018),
  `batson2019noise2self` (ICML 2019), `laine2019highquality` (NeurIPS 2019), `klug2022scaling` (ICLR 2023),
  `paszke2019pytorch` (NeurIPS 2019), `kingma2014adam` (ICLR 2015).
