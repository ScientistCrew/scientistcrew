# ScientistCrew report: Noise2Noise on 100 Scenes Beats a Basic Masked-Pixel Blind-Spot Model on 13,600 Scenes under Gaussian Noise at sigma = 25

All checks pass.

| Check | Result |
|---|---|
| Build | 5 pages, main text 4, 0 undefined refs, 0 overfull boxes |
| Numbers | 237 tagged numbers in the text, 650 recipes; all recompute |
| Citations | 26 entries, all fetched from bibliographic databases; 0 missing, 3 unused |
| Prose lint | 0 flag(s) |
| Review scores | review0: 5.0, review1: 5.0 |
| Agent sessions | 90 sessions, 3800 turns, 3,245,250 output tokens, 155,489,142 input tokens |

## Revision decisions

- revise1: kept: mean score 5.00 -> 5.00

## Storytelling notes

- 03_setup.tex: paragraph 5 ("Shared network and schedule.} Each arm trains the same residual U-Net~...") prints 9 numbers; at most 4 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 04_results.tex: paragraph 3 ("Parity depends on the scene count.} At the remaining noise level, the ...") prints 5 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 04_results.tex: paragraph 9 ("Noise2Noise on far fewer scenes beats the blind spot.} This follows fr...") prints 4 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 04_results.tex: paragraph 11 ("From 400\src{scenes_second} to 6,400\src{scenes_max} scenes, Noise2Noi...") prints 3 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 04_results.tex: paragraph 12 (", tied multi-shot means are unranked (all equivalent only at 1,700\src...") prints 3 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 04_results.tex: paragraph 14 ("These budgets do not separate the multi-shot strategies.} Each strateg...") prints 3 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
- 04_results.tex: paragraph 15 ("On 100\src{scenes_min} scenes, extra shots help.} The 16\src{avg_k_lar...") prints 5 numbers; at most 2 per paragraph. Open with the insight, keep one headline number, move the rest to a table
