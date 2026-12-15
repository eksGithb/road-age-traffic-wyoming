# Kevin, final: tuning the Tier 2 models (M0)

Nested county-blocked CV: 23 held-out counties; settings chosen by a 3-fold grouped CV inside the other 22 counties (6 RF settings, 8 XGBoost settings). 29,216 segments (same 10% sample).

| Learner | Draft RMSE | Tuned RMSE | Change (95% CI) | MAE draft → tuned (veh/day) | Age ΔRMSE, tuned (95% CI) | Age passes |
|---|---|---|---|---|---|---|
| Random forest | 1.012 ± 0.235 | 0.991 ± 0.233 | -0.021 (-0.035 to -0.006) | 1,469 → 1,452 | +0.013 (+0.006 to +0.020) | no |
| XGBoost | 1.009 ± 0.210 | 0.996 ± 0.227 | -0.013 (-0.027 to +0.002) | 1,469 → 1,459 | +0.011 (+0.005 to +0.018) | no |

- Random forest: tuning lowered the held-out RMSE by 0.021 (CI below zero, a real gain). Setting chosen most often (22 of 23 folds): `{"n_estimators": 150, "max_depth": 8, "min_samples_leaf": 20, "max_features": 0.5, "max_samples": 0.5}`.
- XGBoost: tuning lowered the held-out RMSE by 0.013 (CI includes zero, so no clear gain). Setting chosen most often (23 of 23 folds): `{"n_estimators": 150, "learning_rate": 0.05, "max_depth": 3, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_weight": 5}`.
- Age verdict with tuned models: age still fails Tier 2 for both learners.
