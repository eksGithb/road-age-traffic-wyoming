# Outputs: which file feeds which slide

Every file here is written by a notebook in `../notebooks/`. Nothing is typed in by hand.

| Slide | File | Made by | Notebook |
|---|---|---|---|
| 9 | `cleaning_notes.md` | Trent | `sprint1_clean_network.ipynb` |
| 10 | `correlogram.png`, `correlogram.csv`, `block_plan.md`, `block_map.png` | Kevin | `kevin_sprint1_2.ipynb`, Part A |
| 11 | `moran_before_after.csv`, `lisa_baseline.png`, `moran_note.md` | Trent | `sprint2_moran.ipynb` |
| 12 | `baseline_comparison.csv` (original HC3, baseline HC3, clustered) | Rawane | `sprint2_baseline_ols.ipynb` |
| 12 | `sprint2_se_table.csv` (Conley at ½×, 1×, 2× the range) | Kevin | `kevin_sprint1_2.ipynb`, Part B |
| 12 | `beta_age_table.csv`, `beta_age_ci.png` (all methods combined), `hyowon_sprint2_notes.md` | Hyowon | `sprint2_beta_age_table.ipynb` |
| 12 | `sem_results.csv` (spatial error model row) | Hyowon | `sprint2_spatial_error.ipynb` |
| backup | `eda_figures/` (road age, log traffic, age vs traffic by class, statewide map), `flagged_segments.csv` | Hyowon | `sprint1_eda_plots.ipynb` |
| 13 | `robustness_table.csv`, `robustness_notes.md`, `measured_vs_usgs.png` | Nandita | `sprint2_robustness.ipynb` |
| 14 | `tier2_metrics.csv`, `tier2_fold_metrics.csv`, `tier2_results.csv` | Kevin | `tier2_ml.ipynb` |
| — | `baseline_checks.png` (residual normality and leverage) | Rawane | `sprint2_baseline_ols.ipynb` |
| 5 | `audit_memo.md` (outcome decision), `data_dictionary.csv` | Rawane | `sprint1_data_dictionary.ipynb` |
| 16 | `sprint2_memo.md`, `sprint2_main_table.csv` | Rawane | `sprint2_memo.ipynb` |
| 16 | `kevin_sprint2_notes.md` | Kevin | `kevin_sprint1_2.ipynb` |
| 14 | `tier2_beta_first_look.csv`, `tier2_settings.json`, `kevin_sprint3_notes.md` (final M0 + M1 run) | Kevin | `tier2_ml.ipynb` |
| 14 | `spatial_lag_checks.csv`, `lag_distance_by_block.csv`/`.png`, `trent_sprint3_notes.md` | Trent | `sprint3_spatial_lags.ipynb` |
| 14 | `tier2_verdict.csv`, `tier2_verdict.md`, `perm_by_county.png`, `perm_feature_compare.csv`/`.png` | Nandita | `sprint3_permutation.ipynb` |
| 12 | `wild_bootstrap.csv`, `wild_bootstrap_notes.md` | Kevin | `sprint4_wild_bootstrap.ipynb` |
| 14 | `slide14_table.csv`/`.png`, `extrapolation_check.csv`, `extrapolation_vs_error.png`, `hyowon_sprint3_notes.md` | Hyowon | `sprint3_extrapolation.ipynb` |
| 16, report | `results_draft.md`, `methods_limitations.md`, `results_main_table.csv` | Rawane | `sprint3_results_draft.ipynb` |
| final | `tuning_results.csv`, `tuning_by_county.csv`, `tuning_chosen_params.csv`, `tuning_notes.md` | Kevin | `sprint4_tuning.ipynb` |

Shared table format for every β_age result: `method, beta_age, se, ci_lo, ci_hi, p` (+ `pct_per_decade`, `verdict`
from `threshold.py`).
