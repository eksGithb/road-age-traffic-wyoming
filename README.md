# Road Age and Traffic Volume in Wyoming

**CDS 403-002 · Group 2 · Project Draft**
Rawane, Nandita, Trent, Kevin, Hyowon

**Question:** Are older Wyoming roads linked to more or less traffic (AADT) once road class, network position and
spatial dependence are accounted for?

- **H₀:** β_age = 0 · **H₁:** β_age ≠ 0 (two-sided, α = 0.05)
- **Practical threshold:** |β_age| ≥ 0.01, about a 10% change in traffic per decade of road age, set before any model was run
- **Decision rule:** age "matters" only if it passes both tiers:
  - **Tier 1 (inference):** regression with spatially valid standard errors
  - **Tier 2 (prediction):** does age improve machine-learning predictions in counties the model never saw?

---

## How to review this project (start here)

| Step | What to open | Time |
|---|---|---|
| 1 | **The presentation:** [`presentation/Road_Age_Project_Draft.pdf`](presentation/Road_Age_Project_Draft.pdf) (video link below) | 10 min |
| 2 | **The results:** [Results at a glance](#results-at-a-glance) below, then the tables in [`docs/`](docs/) | 5 min |
| 3 | **The code:** the notebooks in [`notebooks/`](notebooks/), in the [run order](#run-order) below. Each one is saved with its outputs, so you can read it without running anything | 15 min |
| 4 | *(Optional)* **Reproduce it:** [How to run](#how-to-run) | ~30 min |

**Video presentation:** _[add link]_

---

## Repository map

```
road-age-traffic-wyoming/
├── README.md                  ← you are here
├── requirements.txt           ← Python packages
├── data/
│   ├── README.md              ← where every data file comes from and how to get it
│   ├── raw/                   ← original downloads (not committed: too large; see data/README.md)
│   └── clean/                 ← files the team builds (snapshot, county blocks, residuals)
├── notebooks/                 ← all analysis code, one notebook per task (run order below)
│   └── threshold.py           ← the shared ±0.01 decision rule, imported by every notebook
├── docs/
│   ├── README.md              ← which output file feeds which slide
│   └── *.csv, *.png, *.md     ← tables, figures and memos produced by the notebooks
└── presentation/              ← slide deck (.pptx and .pdf)

```

---

## Results at a glance

| Check | Slide | Result | Source file |
|---|---|---|---|
| Spatial clustering of traffic (Moran's I) | 10–11 | Clustering of road-class residuals fades by about 25 km (correlogram), well below county size, so each of the 23 counties is its own CV block. Residual Moran's I: baseline residuals I = 0.957 (kNN) / 0.963 (network) → −0.002 / −0.146 after the spatial error model, so the clustering is gone | `docs/block_plan.md`, `docs/moran_before_after.csv` |
| Tier 1: β_age with Conley SEs vs. ±0.01 | 12 | β_age = 0.022 (95% CI 0.004 to 0.040) at the 25 km correlogram range: significant, but the CI crosses 0.01, so the size is uncertain. Same verdict at 12 and 50 km. Conley SEs are 2.5–3.9× the HC3 SE | `docs/sprint2_se_table.csv`, `docs/beta_age_table.csv` |
| Robustness on WYDOT traffic (HPMS, state highways) | 13 | On segments matched to WYDOT counts, β_age = 0.048 (95% CI 0.023 to 0.072): significant and practically meaningful. USGS traffic on the same segments gives 0.072, so the modeled outcome does not drive the result. These matched segments are mostly state highways, a small subset that differs from the statewide sample | `docs/robustness_table.csv`, `docs/robustness_notes.md` |
| Tier 2: M0 random forest, county-blocked CV | 14 | RMSE 1.019 (± 0.236 across blocks) vs. 0.855 under a random split. Shuffling age raises RMSE by only +0.011: **fails** | `docs/tier2_metrics.csv` |
| Tier 2: M0 XGBoost, county-blocked CV | 14 | RMSE 1.019 (± 0.210) vs. 0.854 random. Shuffling age: +0.012: **fails** | `docs/tier2_metrics.csv` |
| Tier 2: M1 (adds spatial lag features), both learners | 14 | Blocked RMSE 1.095 / 1.086, *worse* than M0, while the random split drops to 0.28: the neighbor-traffic feature only helps when a road's neighbors are in training. Shuffling age: +0.000 / +0.001: **fails** | `docs/tier2_metrics.csv`, `docs/slide14_table.csv` |
| Tier 2 verdict (permutation importance) | 14 | Age fails for every model; the largest effect is about 6% of the county-to-county spread | `docs/tier2_verdict.md` |
| **Answer on H₀** | 16 | Accounting for spatial dependence, we reject H₀: β_age stays significant under Conley SEs and the spatial error model. Road age does **not** matter by our pre-set rule (slide 8: it has to pass both tiers). It is statistically associated with traffic, but its size is not established in Tier 1 and it does not help predict traffic in unseen counties (Tier 2). | `docs/results_draft.md` (written by `sprint3_results_draft.ipynb`) |

RMSE is on the log scale: 1.02 means a typical prediction in an unseen county is off by about 2.8×.

---

## Run order

Run the notebooks from the repository root, in this order (\* run notebook 6 after notebook 7, which writes the spatial error residuals it reads; run 7b after 4, 5 and 7); notebooks 12–16 are Sprint 3 and read the files from Sprint 2). Each one reads its inputs from `data/clean/` and writes
to `data/clean/` or `docs/`, so the next one can pick them up.

| # | Notebook | Owner | Sprint | Needs | Produces | Slide |
|---|---|---|---|---|---|---|
| 0 | [`notebooks/acquire_data.ipynb`](notebooks/acquire_data.ipynb) | Nandita | 1 | Internet | Raw files in `data/raw/` | 4 |
| 1 | [`notebooks/sprint1_clean_network.ipynb`](notebooks/sprint1_clean_network.ipynb) | Trent | 1 | USGS roads (`data/raw/`) | `data/clean/roads_clean.parquet`, `data/clean/adjacency.npz`, `docs/cleaning_notes.md` | 9 |
| 2 | [`notebooks/sprint1_variables.ipynb`](notebooks/sprint1_variables.ipynb) | Nandita | 1 | 1, TIGER counties | **`data/clean/snapshot_2020.parquet`** (used by everything below) | 4 |
| 2b | [`notebooks/sprint1_data_dictionary.ipynb`](notebooks/sprint1_data_dictionary.ipynb) + [`docs/audit_memo.md`](docs/audit_memo.md) | Rawane | 1 | 2, metadata XML | `docs/data_dictionary.csv`, outcome decision | 5 |
| 2c | [`notebooks/sprint1_eda_plots.ipynb`](notebooks/sprint1_eda_plots.ipynb) | Hyowon | 1 | 1 (`roads_clean`) | `docs/eda_figures/*.png`, `docs/flagged_segments.csv` | backup |
| 3 | [`notebooks/kevin_sprint1_2.ipynb`](notebooks/kevin_sprint1_2.ipynb), Part A | Kevin | 1 | 2 | Moran's I, correlogram, `data/clean/county_blocks.csv`, `docs/block_plan.md` | 10, 11 |
| 4 | [`notebooks/sprint2_baseline_ols.ipynb`](notebooks/sprint2_baseline_ols.ipynb) | Rawane | 2 | 2, `threshold.py` | `docs/baseline_comparison.csv`, `data/clean/baseline_residuals.parquet` | 12 |
| 5 | [`notebooks/kevin_sprint1_2.ipynb`](notebooks/kevin_sprint1_2.ipynb), Part B | Kevin | 2 | 3, 4 | Conley SEs: `docs/sprint2_se_table.csv` | 12 |
| 6* | [`notebooks/sprint2_moran.ipynb`](notebooks/sprint2_moran.ipynb) + [`notebooks/spatial_weights.py`](notebooks/spatial_weights.py) | Trent | 2 | 1, 2, 4, 7 (spatial error residuals) | `docs/moran_before_after.csv`, `docs/lisa_baseline.png`, `docs/moran_note.md` | 11 |
| 7 | [`notebooks/sprint2_spatial_error.ipynb`](notebooks/sprint2_spatial_error.ipynb) | Hyowon | 2 | 1 (`roads_clean`, `adjacency.npz`) | Spatial error model (GMM, network weights, team baseline predictors): `data/clean/spatial_model_residuals.csv`, `docs/sem_results.csv` | 12 |
| 7b | [`notebooks/sprint2_beta_age_table.ipynb`](notebooks/sprint2_beta_age_table.ipynb) | Hyowon | 2 | 4, 5, 7 | `docs/beta_age_table.csv` (all β_age rows, shared format), `docs/beta_age_ci.png`, `docs/hyowon_sprint2_notes.md` | 12 |
| 8 | [`notebooks/sprint2_robustness.ipynb`](notebooks/sprint2_robustness.ipynb) | Nandita | 2 | 2, HPMS traffic (`hpms_wy_2020.gpkg`) | `docs/robustness_table.csv`, `docs/robustness_notes.md`, `docs/measured_vs_usgs.png` | 13 |
| 9 | [`notebooks/tier2_ml.ipynb`](notebooks/tier2_ml.ipynb) | Kevin | 2 | 2, 3 | `docs/tier2_metrics.csv`, `docs/tier2_fold_metrics.csv` | 14 |
| 10 | [`notebooks/kevin_sprint1_2.ipynb`](notebooks/kevin_sprint1_2.ipynb), Step 12 | Kevin | 2 | 9 | M0 summary in `docs/kevin_sprint2_notes.md` | 14 |
| 11 | [`notebooks/sprint2_memo.ipynb`](notebooks/sprint2_memo.ipynb) | Rawane | 2 | 4–10 | `docs/sprint2_memo.md`, `docs/sprint2_main_table.csv`: reject H₀? practically meaningful? | 16 |
| 12 | [`notebooks/tier2_ml.ipynb`](notebooks/tier2_ml.ipynb), final run (`SPECS_TO_RUN = ["M0", "M1"]`) | Kevin (Trent's Steps 8–9) | 3 | 2, 3 | `docs/tier2_metrics.csv`, `docs/tier2_fold_metrics.csv`, `docs/tier2_beta_first_look.csv`, `docs/tier2_settings.json`, `docs/kevin_sprint3_notes.md`, `data/clean/oof_*.parquet` | 14 |
| 13 | [`notebooks/sprint3_spatial_lags.ipynb`](notebooks/sprint3_spatial_lags.ipynb) | Trent | 3 | 2, 12 | Leakage and distance checks for the M1 features: `docs/spatial_lag_checks.csv`, `docs/lag_distance_by_block.png`, `docs/trent_sprint3_notes.md` | 14 |
| 14 | [`notebooks/sprint3_permutation.ipynb`](notebooks/sprint3_permutation.ipynb) | Nandita | 3 | 12 | Tier 2 verdict: `docs/tier2_verdict.csv`, `docs/tier2_verdict.md`, `docs/perm_by_county.png` | 14 |
| 15 | [`notebooks/sprint3_extrapolation.ipynb`](notebooks/sprint3_extrapolation.ipynb) | Hyowon | 3 | 2, 12, 14 | Final slide 14 table (`docs/slide14_table.csv`/`.png`), extrapolation check (`docs/extrapolation_check.csv`, `docs/extrapolation_vs_error.png`), `docs/hyowon_sprint3_notes.md` | 14 |
| 16 | [`notebooks/sprint3_results_draft.ipynb`](notebooks/sprint3_results_draft.ipynb) | Rawane | 3 | 4–15 | `docs/results_draft.md` (both tiers + decision on H₀), `docs/methods_limitations.md`, `docs/results_main_table.csv` | 16, report |

---

## How to run

1. **Python 3.12.** On the course Jupyter server, use the `anaconda-2025.12-py312` kernel.
2. **Install packages** from the repository root:
   ```bash
   pip install -r requirements.txt
   ```
3. **Get the data.** Follow [`data/README.md`](data/README.md): download the USGS roads release and the TIGER counties
   into `data/raw/`. The clean snapshot is in `data/clean/` if it fits GitHub's size limit; otherwise notebook 2 rebuilds it.
4. **Run the notebooks** in the order above with **Kernel → Restart & Run All**.

**Quick check without any data:** in `kevin_sprint1_2.ipynb` or `tier2_ml.ipynb`, set `DEMO = True` in Step 1. They
then run on a small synthetic road network in about a minute. Demo outputs go to `demo_outputs/` and are never used in
the results.

**Run settings used for the draft results** (Step 1 of each notebook): `tier2_ml.ipynb` (final Sprint 3 run) uses
`SPECS_TO_RUN = ["M0", "M1"]`, `SAMPLE_FRAC = 0.10` (features are built on the full network, then 10% of segments are
modeled), reduced model sizes (random forest: 60 trees; XGBoost: 150 rounds) and 5 age shuffles per held-out county.
The exact settings are saved in `docs/tier2_settings.json`. Conley
SEs are computed on a random sample of 20,000 segments when the data are larger than 60,000 segments (stated in the
`n` column of `docs/sprint2_se_table.csv`).

---

## Methods in brief

- **Outcome:** log(1 + AADT) for 2020 from the USGS release. **Predictor:** road age (2020 − build year; build years
  are capped at 1986), plus a pre-1986 flag.
- **Baseline model:** `log_aadt ~ age + pre1986 + log_dist_interstate + C(road_class)`.
- **Tier 1 inference:** HC3 (reference), county-clustered, **Conley spatial SEs** at ½×, 1× and 2× the correlogram range
  (primary), and a **spatial error model** (primary).
- **Spatial diagnostics:** global and residual Moran's I (k = 5 nearest neighbors), LISA, correlogram.
- **Tier 2 prediction:** random forest and XGBoost:
  - **M0:** baseline features
  - **M1 (Sprint 3):** adds neighbors' average age and distance (k = 5, 10, 15) and neighbors' traffic, computed
    from training counties only
  - Scored with **leave-one-block-out CV** (county blocks sized from the correlogram), compared with a random split
    that has the same number of folds
  - Age and the pre-1986 flag are shuffled together inside each held-out block
- **Threshold rule:** [`notebooks/threshold.py`](notebooks/threshold.py) classifies each 95% CI against ±0.01
  (slide 3).

---

## Team

| Member | Role | Owns |
|---|---|---|
| Nandita | Data lead (Sprint 1 PM) | Data acquisition, variables and snapshot, measured-count robustness, permutation analysis |
| Rawane | Provenance & writing (Sprint 4 PM) | Metadata audit, baseline OLS, `threshold.py`, memo and report |
| Trent | Network | Cleaning, adjacency graph, spatial weights, Moran's I / LISA, M1 spatial features |
| Kevin | Spatial stats & validation (Sprint 2 PM) | Correlogram and county blocks, Conley SEs, `tier2_ml.ipynb` |
| Hyowon | Modeling & visuals (Sprint 3 PM) | Plots, spatial error model, β_age table, results table |



---

## Data sources

- Inman, R. D., et al. (2024). *Wyoming road age and traffic volume estimated with machine learning and graph theory*
  [Data release]. U.S. Geological Survey. https://doi.org/10.5066/P137JNBY
- Inman, R. D., et al. (2024). Estimating traffic volume and road age in Wyoming to inform resource management
  planning. *Ecological Indicators*, 166, 112410.
- U.S. Census Bureau, TIGER/Line Shapefiles 2024: Counties.
- Federal Highway Administration, Highway Performance Monitoring System (HPMS), Wyoming 2020: measured traffic for the robustness check.

Full references are on slide 17 of the deck.

## AI disclosure.

   ## AI disclosure

We used Claude (Anthropic) throughout this project. It helped us write and fix code for many of
the notebooks, organize the files into this repository, and draft the README, result summaries
and slide text. We designed the study ourselves (research question, hypotheses, the ±0.01
threshold, the two-tier decision rule), ran every notebook on the real USGS data, checked the
outputs against each other, and edited the final text and slides. Every number reported here
comes from our own runs of the notebooks. We reviewed all of it and take responsibility for it.
