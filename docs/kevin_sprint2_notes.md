# Kevin, Sprint 2 notes for the memo

- Conley SEs are 2.5–3.9× the HC3 SE (0.0027), so HC3 understated the
  uncertainty around beta_age by that factor.
- At the correlogram range (25 km), beta_age = 0.0220 (95% CI 0.0044 to 0.0395),
  about +24.6% traffic per decade of road age: statistically significant; size uncertain (CI crosses the threshold) against the ±0.01 threshold.
- At half and double that cutoff the verdict is the same,
  so the result does not depend on the cutoff choice.
- Model: Rawane's formula on random sample of 20,000 segments (memory).

## M0 models (tier2_ml.ipynb)
- M0 · RF: blocked-CV RMSE 1.019 (± 0.236 across blocks) vs. 0.855 under a random split; MAE ≈ 1,550 vehicles/day (USGS model: 269–517). Permuting age raises RMSE by +0.011: age does not pass the first Tier 2 test.
- M0 · XGBoost: blocked-CV RMSE 1.019 (± 0.210 across blocks) vs. 0.854 under a random split; MAE ≈ 1,554 vehicles/day (USGS model: 269–517). Permuting age raises RMSE by +0.013: age does not pass the first Tier 2 test.
