# Trent, Sprint 3 notes: spatial lag features (M1)

The M1 features are in `tier2_ml.ipynb`, Steps 8–9 (Kevin's notebook). This is what I checked in `notebooks/sprint3_spatial_lags.ipynb`:

- **No leakage.** Changing held-out traffic never changes the traffic lag, on synthetic data and with Campbell held out, and training roads never average themselves. All three checks: passed.
- **Age overlaps with its own lag.** A road's age and its 5 nearest neighbors' average age correlate at r = 0.70, so in M1 the model can still get age information from `lag_age` after `age` is shuffled. Keep that in mind when reading the M1 age test.
- **Why M1 looks great under a random split.** Under a random split, a held-out road's 5th-nearest training road is a median 1.5 km away and the traffic lag tracks its traffic at r = 0.96. With the whole county held out, that distance is 27.4 km and r = 0.35. Neighbor traffic is a strong clue only when the neighbors are in training, which is exactly what county-blocked CV takes away.
- Counties farthest from the training roads: Sweetwater, Laramie, Fremont.

Files: `docs/spatial_lag_checks.csv`, `docs/lag_distance_by_block.csv`, `docs/lag_distance_by_block.png`.
