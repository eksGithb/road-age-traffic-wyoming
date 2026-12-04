# Nandita, Sprint 3: Tier 2 verdict (permutation importance)

**Tier 2 verdict: road age fails the prediction test.** Under county-blocked cross-validation, shuffling road age (with the pre-1986 flag) raised held-out error by less than the county-to-county spread in every model: M0 random forest: ΔRMSE +0.011 (95% CI +0.004 to +0.019) vs. fold SD 0.236; M0 XGBoost: ΔRMSE +0.012 (95% CI +0.005 to +0.020) vs. fold SD 0.210; M1 random forest: ΔRMSE +0.000 (95% CI -0.000 to +0.000) vs. fold SD 0.300; M1 XGBoost: ΔRMSE +0.001 (95% CI +0.000 to +0.001) vs. fold SD 0.297. The biggest effect is only 6% of the fold SD, so age adds little that road class and distance to the interstate don't already cover. Age mattered most for prediction in Uinta, Sublette, Sweetwater (M0). Adding the spatial features (M1) changed the age effect from +0.0118 to +0.0005 on average (lower in 16 of 23 counties, Wilcoxon p = 0.00146). Part of this is because neighbors' average age is one of the M1 features, so the model can still see age after `age` itself is shuffled. Because the decision rule (slide 8) says age matters only if it passes both tiers, this result alone means age does not "matter" for prediction in our data.

| Model | Learner | Mean ΔRMSE | 95% CI | Fold SD | Counties with ΔRMSE > 0 | Passes |
|---|---|---|---|---|---|---|
| M0 | Random forest | +0.0113 | +0.0039 to +0.0187 | 0.236 | 17 of 23 | no |
| M0 | XGBoost | +0.0123 | +0.0047 to +0.0200 | 0.210 | 16 of 23 | no |
| M1 | Random forest | +0.0001 | -0.0000 to +0.0002 | 0.300 | 15 of 23 | no |
| M1 | XGBoost | +0.0009 | +0.0004 to +0.0013 | 0.297 | 21 of 23 | no |

Figure: `docs/perm_by_county.png`. Table: `docs/tier2_verdict.csv`.
