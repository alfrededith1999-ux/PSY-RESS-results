# PSY mission reliability · Aggregate results

**Dataset title**  
Aggregate results for Testing PSY, a psychology-inspired supervisor for mission reliability across simulated tasks

**Release 1.0** · 89 result tables · CSV, UTF-8 · No individual records

This dataset accompanies the study *Testing PSY, a psychology-inspired supervisor for mission reliability across simulated tasks*. It reports what happened when a supervisor could revise a controller's proposed action while the available capabilities stayed fixed. The outcome of interest is whether the original assignment still succeeds by its deadline, after accounting for the cost of intervening.

## Start here

| Question | Files | What to look for |
| --- | --- | --- |
| What can quarterly observations establish? | [A2](tables/A2.csv), [A4](tables/A4.csv) | Wave counts and lagged associations. No timing of recovery within an assignment was observed. |
| Does resuming progress imply success? | [B2](tables/B2.csv) | In the earlier fixed-rule task, 554 of the 655 instances with repair and renewed progress finished after the base rule failed. |
| Does a second opportunity to intervene help? | [C5](tables/C5.csv), [ablation estimates](results/tasks_tier1/14_ablation_results.csv) | At a fee of 0.01, full PSY improved completion and net utility over first-decision-only supervision in five of six comparisons. One tied. |
| When do more completions cover the fee? | [T4](tables/T4.csv), [T9](tables/T9.csv), [E3](tables/E3.csv) | Compare outcomes by baseline, task, wear law and fee. T9 counts the directions of estimates, independently of interval width. |
| How did maintenance affect simulated production? | [N1](tables/N1.csv), [N3](tables/N3.csv) | For the demand-tracking policy under steady demand at 0.01, successes went from 0 to 29 out of 1,024. |
| What changed in the milling simulation? | [1.5 mm policy summaries](results/milling_150/arm_fee_shock.csv), [L4](tables/L4.csv) | At steady demand and a 0.01 fee, the one-period base, PSY and planner delivered 89, 177 and 194 compliant orders per 1,024. |
| What did forecast updating change? | [L9](tables/L9.csv), [L11](tables/L11.csv) | Compare forecast errors separately from delivery and intervention outcomes. |

## Using the release

Start with [index.csv](index.csv) for the path, study reference, dimensions and description of every result file. [GUIDE.md](GUIDE.md) explains the units, comparators, denominators and source datasets.

- `tables/` contains 51 readable extracts from the manuscript and supplement. T denotes a main-text table. Other letter prefixes denote supplementary tables. For example, A1b is Table A.1(b).
- `results/` contains 38 archived summaries with the analytical columns and numeric precision retained. The two directories present overlapping evidence. Do not pool their rows.
- `verify.py` checks the file hashes, table dimensions and selected claims against these tables. Extract the package and run `python verify.py` with Python 3.9 or later. No other packages, network access or raw data are required.
- `SHA256SUMS.txt` lists checksums of the other release files.

## Scope and access

The rescue-worker surveys motivated the question of when to revise an action. Human results are group summaries. Engineering outcomes come from simulations. Published machine measurements inform the wear and forecast analyses. The package excludes participant-level data, source measurements, market histories, individual simulation runs and traces, original research scripts and private working documents. The verification program was written for this release and does not run the experiments.

The totals can be checked from these summaries. Re-estimating participant models or rebuilding trajectories would require data outside this release. The availability of the public source datasets is governed by their respective providers.

