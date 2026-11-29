# What the literature says (one card per paper, from its abstract)

## segmentation architectures

- `doi:10.1007/978-3-319-24574-4_28` U-Net: Convolutional Networks for Biomedical Image Segmentation (2015), baseline: Title only (no abstract could be fetched): convolutional networks named U-Net, for biomedical image segmentation. (abstract unavailable)
- `doi:10.1109/cvpr.2017.106` Feature Pyramid Networks for Object Detection (2017), baseline: Builds high-level semantic feature maps at all scales from a deep convolutional network's pyramidal hierarchy, using a top-down architecture with lateral connections (FPN).
- `arxiv:2105.15203` SegFormer: Simple and Efficient Design for Semantic Segmentation with Transformers (2021), tool: Semantic segmentation framework that unifies a hierarchical Transformer encoder, which outputs multiscale features, with lightweight MLP decoders.
- `doi:10.1109/cvpr.2016.90` Deep Residual Learning for Image Recognition (2016), tool: Residual learning framework that reformulates layers as residual functions of their inputs to ease the training of substantially deeper networks.
- `doi:10.1109/cvpr.2015.7298965` Fully convolutional networks for semantic segmentation (2015), background: Adapts classification networks into fully convolutional networks, fine-tunes them for segmentation, and adds a skip architecture that combines deep, coarse semantic information with shallow, fine appearance information.
- `doi:10.1109/iccv48922.2021.00717` Segmenter: Transformer for Semantic Segmentation (2021), background: Transformer model for semantic segmentation that decodes image-patch output embeddings into class labels with a point-wise linear decoder or a mask transformer decoder.

## pretrained backbones

- `arxiv:2304.07193` DINOv2: Learning Robust Visual Features without Supervision (2024), builds-on: Combines and scales existing, especially self-supervised, pretraining methods on curated data to produce all-purpose visual features, training a 1B-parameter ViT and distilling it into a series of smaller models.
- `arxiv:2010.11929` An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale (2020), builds-on: Shows that a pure transformer applied directly to sequences of image patches (Vision Transformer, ViT) can perform very well on image classification.
- `doi:10.1109/iccv48922.2021.00951` Emerging Properties in Self-Supervised Vision Transformers (2021), background: Examines properties that self-supervised learning gives Vision Transformers and implements the findings in DINO, a self-distillation method with no labels.
- `arxiv:2508.10104` DINOv3 (2026), background: Technical report on DINOv3, a self-supervised vision foundation model that scales data and model size and introduces Gram anchoring against the degradation of dense feature maps.

## label-efficient segmentation

- `doi:10.1109/tpami.2023.3246102` A Survey on Label-Efficient Deep Image Segmentation: Bridging the Gap Between Weak Supervision and Dense Prediction (2023), background: Reviews label-efficient deep image segmentation, organizing methods by type of weak supervision and segmentation problem.
- `arxiv:2112.03126` Label-Efficient Semantic Segmentation with Diffusion Models (2022), competing: Uses intermediate activations of pretrained diffusion models as pixel-level representations for semantic segmentation when labeled data is scarce.
- `doi:10.1109/tpami.2025.3528453` UniMatch V2: Pushing the Limit of Semi-Supervised Semantic Segmentation (2025), background: Argues that semi-supervised semantic segmentation should move from ResNet encoders to ViT-based encoders such as DINOv2, and builds UniMatch V2, an upgraded and simplified weak-to-strong consistency method, on that baseline.
- `doi:10.1109/cvprw63382.2024.00123` How to Benchmark Vision Foundation Models for Semantic Segmentation? (2024), evaluation: Studies how vision foundation models should be benchmarked for semantic segmentation, where they require supervised fine-tuning.
- `doi:10.1109/iccv.2019.00502` Rethinking ImageNet Pre-Training (2019), background: Shows that standard models trained from random initialization for COCO object detection and instance segmentation can be no worse than ImageNet pre-trained ones when trained long enough to converge.

## spatial detail for coarse features

- `arxiv:2205.08534` Vision Transformer Adapter for Dense Predictions (2023), competing: Proposes ViT-Adapter, a pre-training-free adapter that introduces image-related inductive biases into a plain ViT for dense prediction tasks.
- `doi:10.1016/j.inffus.2023.102091` ViTMatte: Boosting image matting with pre-trained plain vision transformers (2023), background: From the title only (no abstract fetched): concerns image matting with pre-trained plain vision transformers. (abstract unavailable)
- `doi:10.1109/iccv48922.2021.01196` Vision Transformers for Dense Prediction (2021), background: Introduces dense prediction transformers, which use a vision transformer backbone and a convolutional decoder that progressively combines multi-stage token representations into full-resolution predictions.
- `arxiv:2403.10516` FeatUp: A Model-Agnostic Framework for Features at Any Resolution (2024), competing: Introduces FeatUp, a task- and model-agnostic framework that restores lost spatial information in deep features, in a feed-forward variant and a per-image implicit-model variant.
- `doi:10.1109/iccv51701.2025.00924` LoftUp: Learning a Coordinate-Based Feature Upsampler for Vision Foundation Models (2025), competing: Learns a feature upsampler for vision foundation models by addressing both the upsampler architecture and the training objective.
- `doi:10.1007/978-3-030-01234-2_49` Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation (2018), background: From the title only: an encoder-decoder with atrous separable convolution for semantic image segmentation. (abstract unavailable)
- `doi:10.1109/cvpr.2017.549` RefineNet: Multi-path Refinement Networks for High-Resolution Semantic Segmentation (2017), background: Presents RefineNet, a multi-path refinement network that uses information from along the down-sampling process to enable high-resolution semantic segmentation.
- `doi:10.1007/978-3-030-01261-8_20` BiSeNet: Bilateral Segmentation Network for Real-Time Semantic Segmentation (2018), background: From the title only: a bilateral segmentation network for real-time semantic segmentation. (abstract unavailable)

## boundary quality

- `doi:10.1109/cvpr42600.2020.00982` PointRend: Image Segmentation As Rendering (2020), competing: Treats image segmentation as a rendering problem and presents PointRend, a module that predicts at adaptively selected locations.
- `doi:10.1007/978-3-030-58610-2_29` SegFix: Model-Agnostic Boundary Refinement for Segmentation (2020), competing: Title only (no abstract could be fetched): the title names SegFix and its topic, model-agnostic boundary refinement for segmentation. (abstract unavailable)
- `doi:10.1109/iccv.2019.00533` Gated-SCNN: Gated Shape CNNs for Semantic Segmentation (2019), competing: A two-stream CNN for semantic segmentation that processes shape information in a separate shallow stream, parallel to the classical stream and gated by it.
- `doi:10.52202/075280-1303` Segment Anything in High Quality (2023), competing: Title only (no abstract could be fetched): the title names its topic, segmenting anything in high quality. (abstract unavailable)
- `arxiv:1210.5644` Efficient Inference in Fully Connected CRFs with Gaussian Edge Potentials (2011), competing: Gives an efficient approximate inference algorithm for conditional random fields that connect all pixels of an image, for multi-class segmentation and labeling.
- `doi:10.1016/j.media.2020.101851` Boundary loss for highly unbalanced segmentation (2020), competing: Title only (no abstract could be fetched): the title names its topic, a boundary loss for highly unbalanced segmentation. (abstract unavailable)

## evaluation

- `doi:10.1109/cvpr46437.2021.01508` Boundary IoU: Improving Object-Centric Image Segmentation Evaluation (2021), evaluation: Proposes Boundary IoU, a segmentation evaluation measure focused on boundary quality, and builds boundary-sensitive metrics for instance and panoptic segmentation on it.
- `doi:10.5244/c.27.32` What is a good evaluation measure for semantic segmentation? (2013), evaluation: Discusses the strengths and limitations of existing semantic segmentation measures and proposes new ones, arguing for per-image scores and for taking contours more carefully into account.
- `doi:10.2307/3001968` Individual Comparisons by Ranking Methods (1945), evaluation: Title only (no abstract could be fetched): individual comparisons by ranking methods. (abstract unavailable)

## datasets

- `doi:10.1109/cvpr.2012.6248092` Cats and dogs (2012), dataset: Introduces an annotated dataset of pets covering 37 breeds of cats and dogs and studies fine-grained breed classification with models combining shape and appearance.
- `doi:10.1109/cvpr.2009.5206848` ImageNet: A large-scale hierarchical image database (2009), dataset: Introduces ImageNet, a large-scale image database organized on the WordNet structure, and analyses its state at the time of writing.

## training and tools

- `doi:10.1109/3dv.2016.79` V-Net: Fully Convolutional Neural Networks for Volumetric Medical Image Segmentation (2016), tool: Proposes a volumetric fully convolutional network for 3D medical image segmentation, trained end-to-end on prostate MRI volumes with an objective based on the Dice coefficient.
- `arxiv:1711.05101` Decoupled Weight Decay Regularization (2017), tool: Shows that L2 regularization and weight decay are not equivalent for adaptive gradient methods such as Adam, and proposes decoupling weight decay from the loss-driven optimization steps.
- `arxiv:1912.01703` PyTorch: An Imperative Style, High-Performance Deep Learning Library (2019), tool: Presents the design principles, architecture and runtime implementation of PyTorch, a machine learning library with an imperative, Pythonic programming style that aims at both usability and speed.
