# Hyowon, Sprint 2: β_age table (slide 12)

- Spatial error model (network): beta_age = 0.0016 (95% CI 0.0013 to 0.0019), about +1.6% per decade; lambda = 0.95: statistically significant, but too small to matter.
- OLS baseline: beta_age = 0.0217 (+24.3% per decade). The spatial error estimate is 7% of it: once errors shared by connected roads are modeled, much less of the traffic difference is tied to age.
- Baseline, county wild cluster bootstrap (Webb, B = 9,999): 95% CI -0.0076 to 0.0521, p = 0.14: inconclusive (ci too wide).
- Conley, 12 km (½× range): 95% CI 0.0088 to 0.0352: statistically significant; size uncertain (ci crosses the threshold).
- Conley, 25 km (correlogram range, PRIMARY): 95% CI 0.0044 to 0.0395: statistically significant; size uncertain (ci crosses the threshold).
- Conley, 50 km (2× range): 95% CI 0.0013 to 0.0427: statistically significant; size uncertain (ci crosses the threshold).
