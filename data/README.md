# Data

Large original files are **not committed** (GitHub's limit is 100 MB per file). Download them into `data/raw/`
exactly as named below; the notebooks expect these paths.

## data/raw/ (download)

| File | Source | Used by |
|---|---|---|
| `FORT_Roads_Age_Traffic.shp` with its `.shx`, `.dbf` and `.prj` (keep all four together) | USGS data release, DOI [10.5066/P137JNBY](https://doi.org/10.5066/P137JNBY) (ScienceBase) | Trent's cleaning, Nandita's variables |
| `Inman_etal_2024_RoadTrafficMetaData.xml` | Same release (metadata) | Rawane's audit |
| `tl_2026_us_county.zip` (keep zipped) | Census TIGER/Line Counties ([2024 version](https://www2.census.gov/geo/tiger/TIGER2024/COUNTY/tl_2024_us_county.zip) also works; set `COUNTIES_PATH` to match) | County assignment, county sizes for the block plan |
| `hpms_wy_2020.gpkg` | FHWA Highway Performance Monitoring System (HPMS), Wyoming 2020 | Nandita's measured-count robustness |

## Key fields in the USGS release (from the metadata XML)

| Field | Meaning |
|---|---|
| `keyID` | Segment id (becomes `seg_id`) |
| `road_age` | Build year, 1986–2015; **1986 means "existed by 1986"** (left-censored) |
| `a_YYYY_p` | Estimated AADT for year YYYY (with `lpi`/`upi` interval bounds; `t_` prefix = trucks) |
| `ENTITY_LAB` | Road class code: 1700203 divided primary highway (interstate proxy), 1700201 primary, 1700205 secondary, 1700209 light-duty, 1700210 graded natural-surface, 1700402 ramp |
| `-9999` | Missing value |

Reported accuracy: road age about 89% correct (1,330 roads); traffic MAE 269–517 vehicles/day.

## data/clean/ (built by the notebooks)

| File | Built by | Contents |
|---|---|---|
| `roads_clean.parquet` (not committed, 145 MB) | Trent (notebook 1) | All 292,940 segments in EPSG:5070 with `seg_id` (= row number), `length_km`, `ENTITY_LAB`, `road_age` and every traffic field |
| `snapshot_2020.parquet` | Nandita (notebook 2) | One row per segment: `seg_id`, `age`, `pre1986`, `log_aadt`, `log_dist_interstate`, `road_class`, `county`, geometry (EPSG:5070) |
| `county_blocks.csv` | Kevin (notebook 3) | `county`, `block`: the cross-validation blocks |
| `baseline_residuals.parquet` | Rawane (notebook 4) | `seg_id`, `fitted`, `resid` from the baseline model |
| `oof_<model>_<learner>.parquet` | Kevin (notebook 9) | Out-of-fold predictions for Tier 2 |
| `adjacency.npz` (in the repo, 2.2 MB) | Trent (notebook 1) | Road-network links: segments sharing an endpoint (to 1 m), for the 292,155 segments with 2020 traffic, in `roads_clean.parquet` row order. `spatial_weights.network_seg_ids()` gives each row's `seg_id` |
| `spatial_model_residuals.csv` | Hyowon (notebook 7) | `seg_id`, `sem_residual`, `sem_filtered_residual` from the spatial error model with the team's baseline formula. The November draft's version (distance to divided + undivided primary highways) is reproduced with `DRAFT = True` |

Not committed because of size (GitHub's web upload takes at most 25 MB a file, git at most 100 MB): `panel.parquet` (125 MB), `roads_clean.parquet` (145 MB) and, if uploaded through the website, `snapshot_2020.parquet` (55 MB). Run notebooks 0–2 to rebuild them, or ask the team for a copy.
