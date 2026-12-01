# ScientistCrew report: Frozen Features Can Win on Region IoU and Lose on Boundary IoU

All checks pass.

| Check | Result |
|---|---|
| Build | 10 pages, main text 8, 0 undefined refs, 0 overfull boxes |
| Numbers | 926 tagged numbers in the text, 1231 recipes; all recompute |
| Citations | 42 entries, all fetched from bibliographic databases; 0 missing, 5 unused |
| Prose lint | 0 flag(s) |
| Review scores | review0: 3.25, review1: 3.25 |
| Agent sessions | 136 sessions, 5358 turns, 4,484,554 output tokens, 184,230,240 input tokens |

## Revision decisions

- revise1: kept: mean score 3.25 -> 3.25

## Storytelling notes

- 05_results.tex: paragraph 6 ("Image by image, the region side is weak.} In all three cases that surv...") prints 5 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 05_results.tex: paragraph 7 ("The best method does not change on the primary score.} At every budget...") prints 5 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 07_results_stemfuse.tex: paragraph 3 ("Other choices move boundary IoU more.} At 100\src{n_labels_second} lab...") prints 5 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 01_intro.tex: refer to the framework figure (Figure~\ref{fig:framework}) where the idea is introduced
