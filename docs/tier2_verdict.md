# Nandita, Sprint 3: Tier 2 verdict (permutation importance)

**Tier 2 verdict: road age fails the prediction test.** Under county-blocked cross-validation, shuffling road age (with the pre-1986 flag) raised held-out error by less than the county-to-county spread in every model: M0 random forest: ΔRMSE +0.011 (95% CI +0.004 to +0.019) vs. fold SD 0.236; M0 XGBoost: ΔRMSE +0.012 (95% CI +0.005 to +0.020) vs. fold SD 0.210; M1 random forest: ΔRMSE +0.000 (95% CI -0.000 to +0.000) vs. fold SD 0.300; M1 XGBoost: ΔRMSE +0.001 (95% CI +0.000 to +0.001) vs. fold SD 0.297. The biggest effect is only 6% of the fold SD, so age adds little that road class and distance to the interstate don't already cover. Age mattered most for prediction in Uinta, Sublette, Sweetwater (M0). Adding the spatial features (M1) changed the age effect from +0.0118 to +0.0005 on average (lower in 16 of 23 counties, Wilcoxon p = 0.00146). Part of this is because neighbors' average age is one of the M1 features, so the model can still see age after `age` itself is shuffled. Because the decision rule (slide 8) says age matters only if it passes both tiers, this result alone means age does not "matter" for prediction in our data. In M1 random forest, shuffling age raises held-out RMSE by +0.000 (95% CI -0.000 to +0.000), compared with +0.002 (95% CI +0.001 to +0.004) for road class and -0.000 (95% CI -0.001 to +0.001) for distance to the interstate. In M1 XGBoost, shuffling age raises held-out RMSE by +0.001 (95% CI +0.000 to +0.001), compared with +0.009 (95% CI +0.005 to +0.012) for road class and +0.011 (95% CI -0.003 to +0.025) for distance to the interstate. So age's contribution is measurable in M0 (its CI is above zero) but about 10% of what distance to the interstate adds; the fold SD used in the pre-set rule measures how much counties differ, so these paired CIs are the better guide to how sure we are about each ΔRMSE.

| Model | Learner | Mean ΔRMSE | 95% CI | Fold SD | Counties with ΔRMSE > 0 | Passes |
|---|---|---|---|---|---|---|
| M0 | Random forest | +0.0113 | +0.0039 to +0.0187 | 0.236 | 17 of 23 | no |
| M0 | XGBoost | +0.0123 | +0.0047 to +0.0200 | 0.210 | 16 of 23 | no |
| M1 | Random forest | +0.0001 | -0.0000 to +0.0002 | 0.300 | 15 of 23 | no |
| M1 | XGBoost | +0.0009 | +0.0004 to +0.0013 | 0.297 | 21 of 23 | no |

| Model | Learner | Feature shuffled | Mean ΔRMSE | 95% CI (paired over counties) | Minus age (95% CI) |
|---|---|---|---|---|---|
| M0 | Random forest | Road age (+ pre-1986) | +0.0113 | +0.0039 to +0.0187 |  |
| M0 | Random forest | Road class | +0.0225 | +0.0156 to +0.0294 | +0.0112 (+0.0026 to +0.0198) |
| M0 | Random forest | Distance to interstate | +0.1097 | +0.0245 to +0.1949 | +0.0984 (+0.0143 to +0.1825) |
| M0 | XGBoost | Road age (+ pre-1986) | +0.0123 | +0.0047 to +0.0200 |  |
| M0 | XGBoost | Road class | +0.0236 | +0.0174 to +0.0297 | +0.0113 (+0.0026 to +0.0199) |
| M0 | XGBoost | Distance to interstate | +0.1161 | +0.0323 to +0.1999 | +0.1038 (+0.0204 to +0.1872) |
| M1 | Random forest | Road age (+ pre-1986) | +0.0001 | -0.0000 to +0.0002 |  |
| M1 | Random forest | Road class | +0.0025 | +0.0012 to +0.0037 | +0.0024 (+0.0011 to +0.0036) |
| M1 | Random forest | Distance to interstate | -0.0003 | -0.0014 to +0.0008 | -0.0004 (-0.0015 to +0.0007) |
| M1 | XGBoost | Road age (+ pre-1986) | +0.0009 | +0.0004 to +0.0013 |  |
| M1 | XGBoost | Road class | +0.0085 | +0.0046 to +0.0124 | +0.0076 (+0.0037 to +0.0116) |
| M1 | XGBoost | Distance to interstate | +0.0108 | -0.0032 to +0.0249 | +0.0100 (-0.0041 to +0.0240) |

Figures: `docs/perm_by_county.png`, `docs/perm_feature_compare.png`. Tables: `docs/tier2_verdict.csv`, `docs/perm_feature_compare.csv`.
