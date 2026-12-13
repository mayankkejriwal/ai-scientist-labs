# A one-page rubric for evaluating an AI scientist

Score each line 0 (no), 1 (partly), 2 (yes), or "cannot tell". Count the "cannot tell" lines separately: they measure
how auditable the system is.

| # | Question | Where to look | Source |
|---|---|---|---|
| **The question** | | | |
| 1 | Was the hypothesis, and the result that would refute it, written down before the experiments? | plan, timestamps | Smith 2026 |
| 2 | Is the claimed novelty checked against prior work by someone other than the system? | citations | Lu et al. 2026 |
| **The evidence** | | | |
| 3 | Is every dataset what the paper says it is? No silent subsampling or generated stand-ins? | data loader, logs | Luo et al. 2026 |
| 4 | Was test data kept out of every choice? | split and tuning code | Luo et al. 2026 |
| 5 | Are all runs reported, including the failed ones? | logs against tables | Luo et al. 2026 |
| 6 | Did the primary metric stay the same from plan to paper? | plan, logs | Luo et al. 2026 |
| 7 | Were baselines tuned with the same effort as the method? | configs | Fei et al. 2026 |
| **The claim** | | | |
| 8 | Can each claim be traced to a run, and that run to code? | claim to log to code | EviGraph 2026 |
| 9 | Do stated confidence intervals contain the truth as often as they say? | held-out cases with known answers | SciResearch-Eval 2026 |
| 10 | Does the finding hold outside the range where it was fitted? | new conditions | SciLaws-Bench 2026 |
| **The evaluation itself** | | | |
| 11 | Is the judge independent of the system, and has it been checked against people? | judge setup | Jiang et al. 2026; Fei et al. 2026 |
| 12 | Does the full system beat simple repeated sampling with the same budget? | ablation | Smith 2026 |

Full references are in the tutorial slides.
