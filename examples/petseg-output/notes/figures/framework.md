# Figure `framework`

Files: `paper/figures/framework.py`, `.pdf`, `.png`, `.layout.json`. One column (3.25 x 2.30 in).
`scientistcrew figlint framework`: ok.

`paper/03_method.tex` includes the figure at `\linewidth` with the caption below; keep that caption.

## Caption (as in `paper/03_method.tex`)

StemFuse beside a frozen DINOv2 backbone.
For a 448\src{cfg_image_size}-pixel input, stem boxes and fusion circles give resolution ($1\times$ is full) and
channel width.
Patch features $\mathbf{F}$ join the tokens of the last 4\src{arch_vit_blocks} blocks (384\src{arch_vit_dim}
channels each).
Dashed: the convolutional head on $\mathbf{F}$, with its hidden width.
Thumbnails: a test image and its predicted masks (100\src{qual_budget} labels, seed 0\src{qual_seed}).

## What it shows

One panel with no in-figure title: a U whose rows are resolutions.

- The 448 px input feeds the trained stem (1x, 1/2, 1/4, with channel widths) and the frozen DINOv2 (padlock).
- The frozen backbone gives the patch features F (32 x 32 x 1,536). The projection and the three fusion nodes go up
  from them to full resolution, each node also taking the stem features of its row.
- The output is the StemFuse mask in an accent frame.
- A thin dashed branch in the partner colour goes from F to the convolutional head and its upsampled mask.
- Key: "Frozen", "Trained (StemFuse)", "0.99M trained".

## Evidence behind the figure

- Sizes, widths and parameter count come from `cfg_image_size`, `arch_*` and `params_m_stemfuse`.
- Thumbnails: `results/qual/Bengal_67_{image,stemfuse,dino_head}.png`. They illustrate one image and are not
  evidence of a method difference.

## Notes for the writer

- The patch grid motivates the stem; it is not tested as the cause of low boundary scores
  (ledger `boundary_error_and_patch_grid_cause`, unsupported).
- Do not credit a gain to the stem alone (ledger `stem_gain_not_isolated`).

## Departures from the plan

- The figure is architecture only. The findings panel was removed after the printed-page layout review (small text,
  crowded lines, repeated the caption), so the plan's problem band and budget-study band are not drawn, and the
  plan's `message` and `caption_draft` no longer describe this figure. The results must be carried by the text,
  tables and other figures.
- With one panel left, it has no numbered circle.
- The panel has no title: it repeated the opening line of the caption.
- "Convolutional head" and "Full-resolution mask" replace "conv head" and "full-res mask" (`notation.md`).
