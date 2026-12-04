# Hyowon, Sprint 3 notes: slide 14 table and extrapolation check

## Slide 14 table

Paste from `docs/slide14_table.csv` (or use `docs/slide14_table.png`):

| Model | Blocked RMSE | Random RMSE | MAE (veh/day) | Residual Moran's I | ΔRMSE, age shuffled | Tier 2 (age) |
|---|---|---|---|---|---|---|
| M0 · Random forest | 1.019 ± 0.236 | 0.855 | 1,550 | 0.89 (p < 0.01) | +0.011 | fails |
| M0 · XGBoost | 1.019 ± 0.210 | 0.854 | 1,554 | 0.89 (p < 0.01) | +0.012 | fails |
| M1 · Random forest | 1.095 ± 0.300 | 0.281 | 1,545 | 0.91 (p < 0.01) | +0.000 | fails |
| M1 · XGBoost | 1.086 ± 0.297 | 0.278 | 1,538 | 0.91 (p < 0.01) | +0.001 | fails |

Tier 2 verdict (Nandita): age **fails**.

## Extrapolation check

- Out-of-fold errors from M1 · Random forest. A held-out road is "outside" if its age or distance to the interstate falls outside the training 1st–99th percentile, or its road class is under 0.5% of the training roads. Overall 4.8% of held-out roads are outside.
- 1 of 23 counties are flagged (more than 10% of roads outside, or a road-class mix that differs by more than 0.25): Teton.
- The counties with the largest errors are Goshen (1.79), Laramie (1.51), Albany (1.48). 0 of the 5 worst counties are flagged.
- Extrapolation vs. error: Spearman ρ = 0.30 (p = 0.17) for the share outside the training range, and ρ = 0.20 (p = 0.36) for the road-class mix.
- Road level: mean absolute error 0.86 outside the training range vs. 0.82 inside (Mann–Whitney p = 3.3e-07).
- **Reading:** extrapolation does not explain which counties are hard to predict. The large errors come from counties whose roads look like the training roads on these predictors, so the missing piece is something the predictors don't measure (local demand, tourism, energy development).

Files: `docs/slide14_table.csv`, `docs/slide14_table.png`, `docs/extrapolation_check.csv`, `docs/extrapolation_vs_error.png`.
