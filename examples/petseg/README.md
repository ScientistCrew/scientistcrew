# Example: label-efficient pet segmentation (8-page CVPR paper)

A small vision study to try ScientistCrew on. `experiments/train.py` (PyTorch) trains six segmenters on 25, 100, 400 and
3,680 labeled Oxford-IIIT Pet images, three seeds each: U-Nets (from scratch and ImageNet ResNet-34), an FPN with a
MiT-B2 encoder, a frozen DINOv2 ViT-S/14 with a linear or convolutional head, and StemFuse, the same frozen backbone
with a shallow full-resolution stem. Four ablations run at 100 labels. All 84 runs are already in
`results/runs.jsonl`, with per-image scores in `results/per_image/` and the qualitative cases in `results/qual/`, so
you do not need a GPU to write the paper.

```bash
cd examples/petseg
scientistcrew init      # keeps brief.md and scientistcrew.toml; locks the data
scientistcrew run       # writes paper/main.pdf and .scientistcrew/report.md
```

To rerun the experiments (about 8 GPU-hours): download Oxford-IIIT Pet, run `experiments/prepare.py`, set the paths
in `experiments/config.json`, then `python experiments/run_all.py --gpus 0 1 2` and
`python experiments/select_cases.py`. Needs torch, torchvision, segmentation-models-pytorch and a local DINOv2 hub
checkout.
