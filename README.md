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
| 1 | **The presentation:** [`presentation/Road Age and Traffic Volume in Wyoming Final Presentation.pdf`](presentation/Road Age and Traffic Volume in Wyoming Final Presentation.pdf) (video link below; draft deck: [`Road_Age_Project_Draft.pdf`](presentation/Road_Age_Project_Draft.pdf)) | 12 min |
| 1b | **The report:** [`report/Road_Age_Final_Report.pdf`](report/Road_Age_Final_Report.pdf) | 15 min |
| 2 | **The results:** [Results at a glance](#results-at-a-glance) below, then the tables in [`docs/`](docs/) | 5 min |
| 3 | **The code:** the notebooks in [`notebooks/`](notebooks/), in the [run order](#run-order) below. Each one is saved with its outputs, so you can read it without running anything | 15 min |
| 4 | *(Optional)* **Reproduce it:** [How to run](#how-to-run) | ~30 min |

**Final presentation video:** [watch the final presentation](https://gmuedu-my.sharepoint.com/:p:/g/personal/nsenthil_gmu_edu/cQqTBpNEnH45Qa-n2pIpLaMHEgUDxN9DpfiwanOX2TWVU7aNfQ)

**Draft presentation video (before the draft feedback):** [watch the draft recording](https://gmuedu-my.sharepoint.com/:p:/g/personal/rlehouim_gmu_edu/cQqCte9rbgCfRYG7eziG7lKZEgUDOuzw5zT8Q3Dmd_3EU2ViNA)

> *The draft recording was made before the draft review. Slide numbers below refer to the draft deck. The final slides, report and video include these corrections:*
>
> - *Slide 11:* the spatial error model removes the positive clustering (kNN Moran's I ≈ 0), but on the road network it overshoots to −0.15 (p = 0.001).
> - *Slide 12:* the spatial error model decides the size of β_age: 0.0016 (95% CI 0.0013 to 0.0019), real but too small to matter. H₀ is rejected under Conley SEs and the spatial error model, but not under the county wild cluster bootstrap (p = 0.14).
> - *Slide 14:* M1's random-split gain is optimistic, not a leak (the leakage checks pass). Age's ΔRMSE is now shown with paired 95% CIs next to road class and distance to the interstate.
> - *Slides 2, 7 and 9:* the stretch questions were dropped, the wild bootstrap was run, and Ding et al. (2025) is cited.

---

## Repository map

```
road-age-traffic-wyoming/
├── README.md                  ← you are here
├── run_all.py                 ← runs every notebook in order and saves it with its outputs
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
| Spatial clustering of traffic (Moran's I) | 10–11 | Clustering of road-class residuals fades by about 25 km (correlogram), well below county size, so each of the 23 counties is its own CV block. Residual Moran's I: baseline residuals I = 0.957 (kNN) / 0.963 (network) → −0.002 / −0.146 after the spatial error model: the positive clustering is gone (kNN ≈ 0), but on the road network the model overshoots to significant negative autocorrelation (p = 0.001), so it over-corrects along connected roads | `docs/block_plan.md`, `docs/moran_before_after.csv` |
| Tier 1: size of β_age (**spatial error model decides**) | 12 | β_age = 0.0016 (95% CI 0.0013 to 0.0019), about +1.6% per decade: the whole CI is inside ±0.01, so β_age is **real but too small to matter**. The spatial error model decides the size because it models the network correlation directly | `docs/sem_results.csv`, `docs/beta_age_table.csv` |
| Tier 1: is β_age ≠ 0? (Conley SEs; county wild cluster bootstrap as a check) | 12 | Conley at the 25 km correlogram range: β_age = 0.022 (95% CI 0.004 to 0.040), significant (same at 12 and 50 km; Conley SEs are 2.5–3.9× the HC3 SE). With only 23 counties, the county wild cluster bootstrap does **not** reject H₀ (95% CI −0.008 to 0.052, p = 0.14), so the evidence for any age effect depends on the method | `docs/sprint2_se_table.csv`, `docs/wild_bootstrap.csv` |
| Robustness on WYDOT traffic (HPMS, state highways) | 13 | On segments matched to WYDOT counts, β_age = 0.048 (95% CI 0.023 to 0.072): significant and practically meaningful. USGS traffic on the same segments gives 0.072, so the modeled outcome does not drive the result. These matched segments are mostly state highways, a small subset that differs from the statewide sample | `docs/robustness_table.csv`, `docs/robustness_notes.md` |
| Tier 2: M0 random forest, county-blocked CV | 14 | RMSE 1.019 (± 0.236 across blocks) vs. 0.855 under a random split. Shuffling age raises RMSE by only +0.011: **fails** | `docs/tier2_metrics.csv` |
| Tier 2: M0 XGBoost, county-blocked CV | 14 | RMSE 1.019 (± 0.210) vs. 0.854 random. Shuffling age: +0.012: **fails** | `docs/tier2_metrics.csv` |
| Tier 2: M1 (adds spatial lag features), both learners | 14 | Blocked RMSE 1.095 / 1.086, *worse* than M0, while the random split drops to 0.28. The leakage checks pass (no held-out traffic is used); the random-split gain comes from spatial autocorrelation, because a test road's neighbors are in training. Shuffling age: +0.000 / +0.001: **fails** | `docs/tier2_metrics.csv`, `docs/slide14_table.csv` |
| Tier 2 verdict (permutation importance) | 14 | Age fails the pre-set rule (ΔRMSE > county-to-county spread) for every model. With paired 95% CIs over the 23 held-out counties: in M0, shuffling age costs +0.011 (0.004 to 0.019), road class +0.023 (0.016 to 0.029) and distance to the interstate +0.110 (0.025 to 0.195) (random forest); in M1, age adds almost nothing | `docs/tier2_verdict.md`, `docs/perm_feature_compare.csv` |
| **Answer on H₀** | 16 | Accounting for spatial dependence, β_age is significant under Conley SEs and the spatial error model, so we reject H₀ with our primary methods; the county wild cluster bootstrap (23 counties) does not, so that evidence is not robust to the most cautious check. Road age does **not** matter by our pre-set rule (slide 8: it has to pass both tiers): its size is too small to matter in Tier 1 (spatial error model) and it does not help predict traffic in unseen counties (Tier 2). | `docs/results_draft.md` (written by `sprint3_results_draft.ipynb`) |

RMSE is on the log scale: 1.02 means a typical prediction in an unseen county is off by about 2.8×.

---

## Run order

Run the notebooks from the repository root, in this order (\* run notebook 6 after notebook 7, which writes the spatial error residuals it reads; run 7b after 4, 5, 5b and 7); notebooks 12–16 are Sprint 3 and read the files from Sprint 2). Each one reads its inputs from `data/clean/` and writes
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
| 5b | [`notebooks/sprint4_wild_bootstrap.ipynb`](notebooks/sprint4_wild_bootstrap.ipynb) | Kevin | 4 | 2 | County wild cluster bootstrap for β_age: `docs/wild_bootstrap.csv`, `docs/wild_bootstrap_notes.md` | 12 |
| 7b | [`notebooks/sprint2_beta_age_table.ipynb`](notebooks/sprint2_beta_age_table.ipynb) | Hyowon | 2 | 4, 5, 5b, 7 | `docs/beta_age_table.csv` (all β_age rows, shared format), `docs/beta_age_ci.png`, `docs/hyowon_sprint2_notes.md` | 12 |
| 8 | [`notebooks/sprint2_robustness.ipynb`](notebooks/sprint2_robustness.ipynb) | Nandita | 2 | 2, HPMS traffic (`hpms_wy_2020.gpkg`) | `docs/robustness_table.csv`, `docs/robustness_notes.md`, `docs/measured_vs_usgs.png` | 13 |
| 9 | [`notebooks/tier2_ml.ipynb`](notebooks/tier2_ml.ipynb) | Kevin | 2 | 2, 3 | `docs/tier2_metrics.csv`, `docs/tier2_fold_metrics.csv` | 14 |
| 10 | [`notebooks/kevin_sprint1_2.ipynb`](notebooks/kevin_sprint1_2.ipynb), Step 12 | Kevin | 2 | 9 | M0 summary in `docs/kevin_sprint2_notes.md` | 14 |
| 11 | [`notebooks/sprint2_memo.ipynb`](notebooks/sprint2_memo.ipynb) | Rawane | 2 | 4–10 | `docs/sprint2_memo.md`, `docs/sprint2_main_table.csv`: reject H₀? practically meaningful? | 16 |
| 12 | [`notebooks/tier2_ml.ipynb`](notebooks/tier2_ml.ipynb), final run (`SPECS_TO_RUN = ["M0", "M1"]`) | Kevin (Trent's Steps 8–9) | 3 | 2, 3 | `docs/tier2_metrics.csv`, `docs/tier2_fold_metrics.csv`, `docs/tier2_beta_first_look.csv`, `docs/tier2_settings.json`, `docs/kevin_sprint3_notes.md`, `data/clean/oof_*.parquet` | 14 |
| 13 | [`notebooks/sprint3_spatial_lags.ipynb`](notebooks/sprint3_spatial_lags.ipynb) | Trent | 3 | 2, 12 | Leakage and distance checks for the M1 features: `docs/spatial_lag_checks.csv`, `docs/lag_distance_by_block.png`, `docs/trent_sprint3_notes.md` | 14 |
| 14 | [`notebooks/sprint3_permutation.ipynb`](notebooks/sprint3_permutation.ipynb) | Nandita | 3 | 12 | Tier 2 verdict, age vs. road class and distance with paired CIs: `docs/tier2_verdict.csv`, `docs/tier2_verdict.md`, `docs/perm_by_county.png`, `docs/perm_feature_compare.csv`/`.png` | 14 |
| 15 | [`notebooks/sprint3_extrapolation.ipynb`](notebooks/sprint3_extrapolation.ipynb) | Hyowon | 3 | 2, 12, 14 | Final slide 14 table (`docs/slide14_table.csv`/`.png`), extrapolation check (`docs/extrapolation_check.csv`, `docs/extrapolation_vs_error.png`), `docs/hyowon_sprint3_notes.md` | 14 |
| 16 | [`notebooks/sprint3_results_draft.ipynb`](notebooks/sprint3_results_draft.ipynb) | Rawane | 3 | 4–15 | `docs/results_draft.md` (both tiers + decision on H₀), `docs/methods_limitations.md`, `docs/results_main_table.csv` | 16, report |
| 17 | [`notebooks/sprint4_tuning.ipynb`](notebooks/sprint4_tuning.ipynb) | Kevin | 4 (final) | 2, 12 | Model tuning since the draft: nested county-blocked CV (outer: one county held out; inner: 3-fold grouped CV) for RF and XGBoost on M0, tuned vs. draft RMSE with paired CIs, age ΔRMSE under the tuned models: `docs/tuning_results.csv`, `docs/tuning_by_county.csv`, `docs/tuning_chosen_params.csv`, `docs/tuning_notes.md` | final slide 14 |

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
   Or run all of them in order from the repository root with `python run_all.py` (it saves each notebook with its
   outputs; `python run_all.py --from 4` skips the data download and rebuild).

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
- **Tier 1 inference:** HC3 (reference), county-clustered with a **county wild cluster bootstrap** (Webb weights,
  9,999 draws; only 23 counties), **Conley spatial SEs** at ½×, 1× and 2× the correlogram range (primary: is
  β_age ≠ 0?), and a **spatial error model** (primary: **decides the size of β_age**, because it models the network
  correlation directly).
- **Scope:** 2020 only. The 1990 vs. 2020 and paved vs. gravel comparisons from the proposal were dropped.
- **Spatial diagnostics:** global and residual Moran's I (k = 5 nearest neighbors), LISA, correlogram.
- **Tier 2 prediction:** random forest and XGBoost:
  - **M0:** baseline features
  - **M1 (Sprint 3):** adds neighbors' average age and distance (k = 5, 10, 15) and neighbors' traffic, computed
    from training counties only
  - Scored with **leave-one-block-out CV** (county blocks sized from the correlogram), compared with a random split
    that has the same number of folds
  - Age and the pre-1986 flag are shuffled together inside each held-out block; road class and distance to the
    interstate are shuffled the same way, and every ΔRMSE gets a paired 95% CI over the held-out counties (the pre-set
    rule compares ΔRMSE with the county-to-county SD of RMSE, which measures how much counties differ)
- **Threshold rule:** [`notebooks/threshold.py`](notebooks/threshold.py) classifies each 95% CI against ±0.01
  (slide 3).

---

## Team

| Member | Role | Owns |
|---|---|---|
| Nandita | Data lead (Sprint 1 PM) | Data acquisition, variables and snapshot, measured-count robustness, permutation analysis |
| Rawane | Provenance & writing | Metadata audit, baseline OLS, `threshold.py`, memo and report |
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


## AI disclosure

We used Claude (Anthropic) throughout this project. It helped us fix code for many of
the notebooks, guide us on how to organize the files into this repository, and draft the README and result summaries. 
We designed the study ourselves (research question, hypotheses, the ±0.01
threshold, the two-tier decision rule), ran every notebook on the real USGS data, checked the
outputs against each other, and edited the final text and slides. Every number reported here
comes from our own runs of the notebooks. We reviewed all of it and take responsibility for it.
