# Response to review0 (meta-review and reviewers)

Numbering used below: Table 1 scores, Table 2 differences from the FPN, Table 3 reversals, Table 4 StemFuse gain,
Table 5 ablations. The former Table 1 (architecture) is gone.

Status: the main text is 8 pages (the earlier attempt ran to 9). `scientistcrew build`, `check`, `lint`, `figlint` and
`cite verify` pass; `consistency` reports no errors (its warnings are scope words). The compiled PDF could not be
rendered here to inspect it visually (no PDF renderer); figures were checked as PNGs.

## Required changes

1. **One correction rule; narrow the headline (done).** Recipes confirm the chair's hand calculation: against the FPN
   only the linear head at 25 labels reverses after Holm correction (thin band), its 13 px deficit does not survive,
   and neither convolutional-head case survives. Across all pairs of the six methods there are two more corrected
   cases, both linear head against the U-Net (ResNet-34), one of them also on 13 px; the paper reports all three.
   Stated in the abstract, contribution 1, Sec. 4.2 and Sec. 6; the convolutional-head cases are "in means" with seed
   ranges (Table 2). Title now names pet segmentation. Fig. 1a has a 13 px row, solid (corrected) and dashed
   (uncorrected) rings, "reversal in means" shading and arrows marked uncorrected; its caption now opens with the one
   surviving FPN case. The old Fig. 2 panel 1 was replaced (see 2). "Reversal" is defined in Sec. 4.1. Other "above"
   and "leads" statements follow the adjusted p-values. Claim ledger entries updated.
2. **Evidence on the page (done).** Table 2 gives every frozen-feature method minus the FPN with mean difference, seed
   range, raw and Holm p. Table 3 gives images won and Wilcoxon p for the reversal cells, and now also the share of
   images with higher region IoU but lower thin boundary IoU than the FPN. Sec. 4.1 and 4.2 say these describe test
   images, not seeds. Space came from the old Fig. 3b, the "Across label budgets" paragraph, the old architecture
   table (its widths and the symbols of Eq. (1) are now in Fig. 2) and the old Fig. 2 panels 1 and 3, replaced by one
   compact findings band.
3. **Narrow the metric claim (done).** Abstract, Sec. 1, Sec. 4.2, Sec. 5 and Sec. 6 say that the leader on mean region
   IoU also leads on mean 13 px boundary IoU at every budget. Sec. 4.2 adds that other pairs can order differently,
   more often on the thin band (counts in Table 3). Sec. 1, Sec. 2 and Sec. 5 say what is new beyond the known
   disagreement. The takeaway leads with the head effect, verified after correction by recipe. Ledger claim added.
4. **Define the boundary target (done).** Sec. 4.1 says the scored contour is the outer edge of the annotation band on
   squared masks; 13 px is primary, 5 px secondary; thin-band-only findings are marked, including in the abstract and
   Sec. 1. No rationale or pre-registration is claimed for 5 px. Sec. 5 adds the threat and the study that would settle
   it. Sec. 4.4 says the head scores higher in row two and partly matches the annotated whisker region.
5. **StemFuse as a probe (done).** Reordered after the measurement study. Table 4 caption sets the gain against head
   choice, more labels and fine-tuning. Sec. 4.5 says decoding to 1/4 already holds about half of the 13 px gain and
   most of the thin-band gain, that neither ablation nor U-Net comparison tests the patch grid, and that the ablated
   budget has no resolved 13 px gain. Heading softened to higher boundary means; Table 5 shows adjusted p.
6. **Whole training recipes (done).** Sec. 4.1 gives draws per image at 25 and 3,680 labels (now noting the schedule
   may suit budgets unequally), the pretraining, architecture and decoder differences, and default library settings.
   The FPN output resolution is not stated because the library version is not recorded; the text says so. The schedule
   caveat sits beside the all-labels result, and "controlled" was replaced by what is shared.
7. **Compress Sec. 4.3 (done).** One paragraph, new heading, both normalizations in the text and the Fig. 3 caption,
   Fig. 3b dropped, separate y ranges per score. The introduction no longer summarizes the gains at all, so it cannot
   give only one reading.
8. **Storyline (done, one limit).** The abstract defines both bands first and was rewritten around the three corrected
   cases, the leader agreement and a one-sentence StemFuse result. The introduction runs reversal, head effect,
   StemFuse; a repeated head-effect sentence and the gains sentence were cut. Both low-budget FPN sentences are in.
   Contributions are one sentence each. Ordinal budget names are gone; "fewest labels" is now tied to 25 at first use,
   because the style guide caps numbers per paragraph.
9. **Build and main table (done).** T1 font encoding restores bold and italic (no shape warnings in the log); Table 1
   is stacked by score; year set to 2027; 8 pages rechecked.
10. **Related work (partly done).** HQ-SAM was added after verification, and the paragraph ends with concrete
    differences and says none is compared. The fetched ViT-Adapter source (abstract and reading card) does not confirm
    a convolutional branch on the input image, so the paper does not state one.

## Optional changes

- Post hoc three-budget average: deleted.
- "Across label budgets" paragraph: cut.
- No data-sampling variation at 3,680: said in Sec. 4.1 and the Table 1 caption.
- Median per-image differences: printed in Table 4, now with Wilcoxon p-values.
- Count of opposite orderings: Table 3 caption, with how many survive and the number of distinct cases.
- Setup details (threshold, augmentation, breed split, library, boundary IoU formula, compute not measured): added.
- Border handling against the reference code: not verifiable from the repository, so "may differ" stays; Sec. 5 lists it.
- Fig. 1b: FPN crop added, panel labeled, scores printed, "fixed-rule cases" removed from the text.
- Fig. 4: thicker ground truth, comparator named in plainer words.
- Architecture figure and table: done (see required change 2); the figure still shows the results.
- Ablation prose: variant names italicized; paired differences and p-values replace the gap-versus-sd comparison.
- "Because the baselines gain more" clause: dropped.
- Pipeline sentence: moved out of "Data" into a short "Checks" paragraph; it stays in the main text as required.
- References and typography: titles brace-protected; math minus signs; two-decimal standard deviations, now also in
  Table 5. The "Procedings" typo remains: it is in the fetched records, and editing them fails `cite verify`.

## Dismissed points (not changed, for the chair's reasons)

- More datasets, classes, backbones, resolutions: limitation in Sec. 5.
- DPT-style decoders, upsamplers, stem-free decoder, fine-tuned head control: named as missing in Sec. 3, 4.5 and 5.
- Baseline convergence: not checked and no training curves; stated in Sec. 4.1 and 5.
- Trimap band width, rescoring without it, patch-grid oracle: needs masks or predictions the repository lacks.
- Patch-grid framing and Sec. 3 heading: the grid is stated as untested; heading kept.
- Table 1 bolding and parameter units: caption and entries already explain them.
- Pipeline citation under anonymity: required by the pipeline; only moved.

## Remaining reviewer questions

- Was 5 px, the design or the schedule chosen after seeing test scores? The repository does not say; Sec. 4.1 states
  there was no validation set or recorded search, and no prior choice is claimed.
- Is the region IoU lead driven by FPN failures? Sec. 4.2 reports images won and the share of low-region-IoU images.
- Breeds absent at 25 labels: Sec. 4.1 describes the split; no count is reported.
- Which method at 25 or 100 labels? Table 1 and Sec. 4.2: the mean leader is the same on region and boundary IoU; no
  further recommendation is made, since not every leading margin is resolved.

## Notes

- `scientistcrew ledger` rewrites ledger.md with the updated claims but also asks for `holds` and `limits` fields on
  many older entries; these were not added.
