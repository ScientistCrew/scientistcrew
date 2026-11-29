# Example: what self-supervised denoisers need (4-page CVPR workshop paper)

A small vision study to try Scriptorium on. `experiments/train.py` (PyTorch) trains the same U-Net denoiser with four
kinds of target on COCO images under synthetic Gaussian noise: the true clean image, a target averaged from 4 or 16
further shots, a second noisy shot (Noise2Noise), and a single shot with a blind spot. It varies the noise level, the
number of training scenes and the budget of camera shots, three seeds each, and `experiments/classical.py` adds
non-local means and wavelet shrinkage. All 99 runs are already in `results/runs.jsonl`, with per-image scores in
`results/per_image/` and the qualitative cases in `results/qual/`, so you do not need a GPU to write the paper.

```bash
cd examples/denoise
scriptorium init      # keeps brief.md and scriptorium.toml; locks the data
scriptorium run       # writes paper/main.pdf and .scriptorium/report.md
```

To rerun the experiments (about 7 GPU-hours): set the COCO path, run `experiments/prepare.py`, then
`python experiments/run_all.py --gpus 0`, `python experiments/classical.py` and `python experiments/select_cases.py`.
