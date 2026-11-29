# What the literature says (one card per paper, from its abstract)

## noisy-pair training

- `arxiv:1803.04189` Noise2Noise: Learning Image Restoration without Clean Data (2018), builds-on: Shows that image restoration can be learned by looking only at corrupted examples, at performance at and sometimes exceeding training with clean data.

## single-shot self-supervised denoising

- `doi:10.1109/cvpr.2019.00223` Noise2Void - Learning Denoising From Single Noisy Images (2019), baseline: Introduces Noise2Void (N2V), a training scheme for denoising that requires neither noisy image pairs nor clean target images.
- `arxiv:1901.11365` Noise2Self: Blind Denoising by Self-Supervision (2019), baseline: Proposes a general framework for denoising high-dimensional measurements that requires no signal prior, no noise estimate and no clean training data.
- `arxiv:1901.10277` High-Quality Self-Supervised Deep Image Denoising (2019), competing: Trains denoisers from unorganized collections of corrupted images, improving the image quality and training efficiency of blind-spot networks.
- `doi:10.3389/fcomp.2020.00005` Probabilistic Noise2Void: Unsupervised Content-Aware Denoising (2020), competing: Proposes PN2V, which trains CNNs to predict per-pixel intensity distributions for self-supervised denoising.
- `arxiv:2010.11971` Noise2Same: Optimizing A Self-Supervised Bound for Image Denoising (2020), competing: Proposes a self-supervised denoising framework trained on individual noisy images that does not require J-invariance.
- `doi:10.1109/cvpr52688.2022.00207` Blind2Unblind: Self-Supervised Image Denoising with Visible Blind Spots (2022), competing: Proposes Blind2Unblind to overcome the information loss of blind-spot-driven self-supervised denoising.
- `doi:10.1109/cvpr46437.2021.01454` Neighbor2Neighbor: Self-Supervised Denoising from Single Noisy Images (2021), competing: Trains a denoiser from single noisy images using training pairs sub-sampled from neighboring pixels of the same image.
- `doi:10.1109/cvpr46437.2021.00208` Recorrupted-to-Recorrupted: Unsupervised Deep Learning for Image Denoising (2021), competing: Proposes recorrupted-to-recorrupted (R2R), a data augmentation technique for training deep denoisers without truth images, using constructed noisy/noisy image pairs.
- `doi:10.1109/cvpr42600.2020.01208` Noisier2Noise: Learning to Denoise From Unpaired Noisy Data (2020), competing: Trains a denoising network without clean or paired noisy examples, from a single noisy realization of each training example and a statistical noise model.
- `arxiv:1803.01314` Training Deep Learning Based Denoisers without Ground Truth Data (2018), competing: Trains deep denoisers from noisy images only, under Gaussian noise, with a method based on Stein's unbiased risk estimator (SURE).
- `doi:10.1109/cvpr42600.2020.00196` Self2Self With Dropout: Learning Self-Supervised Denoising From Single Image (2020), competing: Self-supervised denoising that trains only on the noisy input image itself, using dropout on pairs of Bernoulli-sampled instances of it.
- `doi:10.1109/cvpr52729.2023.01347` Zero-Shot Noise2Noise: Efficient Image Denoising without any Data (2023), competing: ZS-N2N denoises with a simple 2-layer network that needs no training data or knowledge of the noise distribution.

## training data and denoising limits

- `doi:10.52202/075280-2876` Analyzing the Sample Complexity of Self-Supervised Image Reconstruction Methods (2023), competing: Analyzes in theory and experiments how many training examples self-supervised image reconstruction needs compared with supervised training, for a class of methods that includes Noise2Noise.
- `arxiv:2209.13435` Scaling Laws For Deep Learning Based Image Reconstruction (2023), competing: Studies whether scaling up the training set (while also scaling network size) gives major gains for deep networks trained end-to-end on image denoising, accelerated MRI and super-resolution, and finds that the gains slow significantly at moderate training set sizes.
- `doi:10.1109/cvpr.2011.5995309` Natural image denoising: Optimality and inherent bounds (2011), background: Asks how much natural image denoising can still improve and derives a lower bound on the optimal Bayesian minimum mean square error, using a very large set of natural image patches as a non-parametric image distribution.

## supervised and classical denoisers

- `doi:10.1109/cvpr.2005.38` A Non-Local Algorithm for Image Denoising (2005), baseline: Proposes the method noise as a measure for comparing image denoising methods, and the non-local means (NL-means) denoising algorithm.
- `doi:10.1109/83.862633` Adaptive wavelet thresholding for image denoising and compression (2000), baseline: Proposes BayesShrink, an adaptive data-driven threshold for wavelet soft-thresholding denoising, and also studies lossy compression as a means of denoising.
- `doi:10.1109/tip.2017.2662206` Beyond a Gaussian Denoiser: Residual Learning of Deep CNN for Image Denoising (2017), background: Investigates feed-forward denoising convolutional neural networks (DnCNNs) that use residual learning and batch normalization, including for Gaussian denoising at unknown noise level.
- `doi:10.1109/tip.2007.901238` Image Denoising by Sparse 3-D Transform-Domain Collaborative Filtering (2007), background: Proposes a denoiser that groups similar 2-D image blocks into 3-D arrays and filters each group collaboratively in a transform domain.

## architecture, data, metrics and tools

- `doi:10.1007/978-3-319-24574-4_28` U-Net: Convolutional Networks for Biomedical Image Segmentation (2015), builds-on: Title only (no abstract could be fetched): U-Net, convolutional networks for biomedical image segmentation. (abstract unavailable)
- `doi:10.1007/978-3-319-10602-1_48` Microsoft COCO: Common Objects in Context (2014), dataset: Title only (no abstract could be fetched): Microsoft COCO, Common Objects in Context. (abstract unavailable)
- `doi:10.1109/tip.2003.819861` Image quality assessment: from error visibility to structural similarity (2004), evaluation: Introduces a framework for image quality assessment based on the degradation of structural information, and develops the Structural Similarity (SSIM) Index as an example of it.
- `doi:10.7717/peerj.453` scikit-image: image processing in Python (2014), tool: Presents scikit-image, an open-source image processing library with a Python API for research, education and industry applications.
- `arxiv:1912.01703` PyTorch: An Imperative Style, High-Performance Deep Learning Library (2019), tool: Describes the design principles, architecture and runtime of PyTorch, a machine learning library that aims to combine usability and speed.

## surveys and real noise

- `doi:10.1137/23m1545859` Image Denoising: The Deep Learning Revolution and Beyond—A Survey Paper (2023), background: Surveys the history of image denoising through the deep learning era, then recent uses of denoisers for other problems such as inverse problems and diffusion-based image synthesis.
- `doi:10.1016/j.neunet.2020.07.025` Deep learning on image denoising: An overview (2020), background: From the title only (no abstract fetched): an overview of deep learning for image denoising. (abstract unavailable)
- `doi:10.1108/ftsig-10-2025-0133` Self-supervised learning from noisy and incomplete data (2026), background: Summarizes self-supervised methods that learn solvers for inverse problems from measurement data alone, with emphasis on theory and with imaging applications.
- `doi:10.1109/cvpr.2018.00182` A High-Quality Denoising Dataset for Smartphone Cameras (2018), background: Proposes a procedure for estimating ground truth for noisy smartphone images, captures the SIDD dataset with it and benchmarks denoising algorithms.
