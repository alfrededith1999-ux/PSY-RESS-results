# Guide to the data

## What each row represents

The archive contains **condition-level estimates and table summaries**. Counts of conditions do not measure sample size. Within a simulation series, the same instances may be evaluated with different controllers and fees. Preserve the study, comparator, base, fee, demand and wear distribution when filtering. Means and intervals describe the stated setting.

| Directory under `results/` | Meaning | Source in the supplement |
| --- | --- | --- |
| fixed_rule | Paired contrasts for the initial six-policy workload experiment. Full Regulation here is the earlier fixed rule. | B and F, Data 2 |
| tasks_tier1 | Workload, navigation and scheduling. Policy and settlement prices can differ. | C and F, Data 3 |
| tasks_tier2 | Changes in signals, burden, demand and recovery. | C and F, Data 4 |
| demand_increments | Independent comparisons of demand changes. | S2 and F, Data 5 |
| feedback | Overall paired stream comparisons. | D and F, Data 6 |
| milling_original | First simulated milling series and model-law sensitivity. | D and F, Data 7 |
| milling_075 | 0.75 mm milling simulations under calibration and held-out wear laws. | G and H |
| milling_150 | 1.5 mm whole-tool holdout simulations with fixed forecasts. | I |
| milling_updated | Comparisons of forecast updating and planning. | J |
| maintenance | Production with delayed maintenance. Separate sampled estimates from exact model calculations. | N |

## Reading the fields

- `base` identifies the underlying controller. B and C are study-specific. In milling, B looks ahead one period and C looks ahead three. In production, B tracks demand and C uses an operating-cost policy.
- `method`, `comparator`, `reference` and `contrast` identify the policy and comparison. A pair of success counts refers to the same set of scenarios. `STOCHASTIC_DP` is the full-horizon planner in the milling comparison.
- `fee`, `lambda_value` and related fields give the cost per change of the proposed action. Counts include interventions on unsuccessful runs. For T4, subtract 0.01 times total overrides from the increase in successes, then divide by the number of pairs.
- In price matrices the decision price determines the actions. The evaluation price is applied to those actions. Changing the former may change the path. Repricing only changes its valuation.
- `n_scenes`, `paired_scenes`, `scenes` and similar fields give the number of comparisons or instances within each setting. A shock identifies a demand change. `physical_law` separates calibration from held-out wear. The series use separate samples.
- Rates are proportions unless a column indicates a percentage or percentage points (pp). Use the indicated interval and adjustment family. A difference whose interval includes zero does not establish equivalence.
- Original field names are retained under `results/`. In the fixed-rule file, 本轮新增重分析 marks a post hoc reanalysis.

## Table extracts

The files under `tables/` preserve the displayed precision. Read them as UTF-8 strings before parsing. Commas may separate thousands. Brackets enclose interval endpoints. The Unicode minus sign and the ASCII minus sign both indicate negative values. Empty entries and dashes should not be converted automatically to zeros. Table labels and descriptions appear in [index.csv](index.csv).

- A1a to A4 contain aggregate estimates or counts. In A2, the same workers can appear across waves. Zero availability refers to the measure at that wave. A1b reports indirect associations in 300 workers.
- T3 and B1–B3 describe the original workload rule, distinct from the later predictive supervisor. In T9 and E3, slash-separated counts give higher, equal and lower estimates, in order.
- In C2, the duplicate interval headings were expanded to identify the appropriate controller. In I3 and I4 the first entry is PSY minus base and the second is PSY minus planner. J2 and J3 use the one-period controller. J4 and J5 use the three-period controller.
- L2, L3 and L9 summarize forecast errors by tool. The last-cut error column from L3 was excluded. M1 contains differences in terminal capital measured in units of initial capital, without prices or market paths.
- The extracts omit per-run measurements, episode examples, individual inspection records, one-off probe outputs and all participant-level data. The remaining file labels therefore have gaps.

## External sources

Source materials are linked for attribution. No source dataset or third-party code is redistributed.

- [Production and maintenance model](https://doi.org/10.1371/journal.pone.0357000) · ref. 27
- [NASA Milling Wear](https://data.nasa.gov/dataset/milling-wear) · ref. 33
- [PHM Society 2010 challenge](https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/) · ref. 34
- [RWTH Aachen force-control dataset](https://doi.org/10.18154/RWTH-2026-03847) and [tool-wear comparison](https://doi.org/10.18154/RWTH-2026-05233) · refs. 36 and 38

