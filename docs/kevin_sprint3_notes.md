# Kevin, Sprint 3 notes: final Tier 2 run (tier2_ml.ipynb)

- Run: M0, M1 on 29,216 segments (SAMPLE_FRAC = 0.1), 23 county blocks, random forest 60 trees, XGBoost 150 rounds, 5 age shuffles per held-out county.

- M0 · random forest: blocked-CV RMSE 1.019 (± 0.236 across counties) vs. 0.855 under a random split; MAE ≈ 1,550 vehicles/day; residual Moran's I 0.891. Shuffling age raises RMSE by +0.011, so age does not pass the Tier 2 test.
- M0 · XGBoost: blocked-CV RMSE 1.019 (± 0.210 across counties) vs. 0.854 under a random split; MAE ≈ 1,554 vehicles/day; residual Moran's I 0.890. Shuffling age raises RMSE by +0.012, so age does not pass the Tier 2 test.
- M1 · random forest: blocked-CV RMSE 1.095 (± 0.300 across counties) vs. 0.281 under a random split; MAE ≈ 1,545 vehicles/day; residual Moran's I 0.910. Shuffling age raises RMSE by +0.000, so age does not pass the Tier 2 test.
- M1 · XGBoost: blocked-CV RMSE 1.086 (± 0.297 across counties) vs. 0.278 under a random split; MAE ≈ 1,538 vehicles/day; residual Moran's I 0.909. Shuffling age raises RMSE by +0.001, so age does not pass the Tier 2 test.

## M0 → M1 (adding the spatial features)

- random forest: blocked RMSE 1.019 → 1.095 (+7%), random RMSE 0.855 → 0.281, residual Moran's I 0.891 → 0.910.
- XGBoost: blocked RMSE 1.019 → 1.086 (+7%), random RMSE 0.854 → 0.278, residual Moran's I 0.890 → 0.909.

- The spatial features do **not** help in unseen counties, even though they make the random split look much better. The neighbor-traffic feature is strong when a road's neighbors are in training (random split) and weak when the whole county is held out, so the random-split gain is mostly leakage.

## β_age first look (OLS, county-clustered SE; not the primary Tier 1 test)

- M0: β_age = 0.0222 (95% CI 0.0031 to 0.0414), +24.9% per decade: statistically significant; size uncertain (CI crosses the threshold).
- M1: β_age = 0.0021 (95% CI -0.0220 to 0.0262), +2.1% per decade: inconclusive (CI too wide).

## Files shared with the team

- `docs/tier2_metrics.csv`, `docs/tier2_fold_metrics.csv`, `docs/tier2_results.csv`, `docs/tier2_beta_first_look.csv`, `docs/tier2_settings.json`
- `data/clean/oof_<model>_<learner>.parquet` (Nandita: permutation analysis; Hyowon: extrapolation check)
