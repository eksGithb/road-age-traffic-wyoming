# Block plan (Kevin, Sprint 1)

**Global Moran's I of log(1 + AADT):** I = 0.977 (p = 0.001, kNN k = 5, 999 permutations)
**After removing road class:** I = 0.973 (p = 0.001)

**Correlogram** (class residuals, 5,000-segment sample): see correlogram.png / correlogram.csv.
|   from_km |   to_km |            pairs |   moran_I |    p |
|----------:|--------:|-----------------:|----------:|-----:|
|         0 |      10 |  72748           |     0.78  | 0.01 |
|        10 |      25 | 148332           |     0.316 | 0.01 |
|        25 |      50 | 356492           |     0.003 | 0.02 |
|        50 |     100 |      1.10314e+06 |    -0.074 | 0.01 |
|       100 |     150 |      1.30967e+06 |    -0.058 | 0.01 |
|       150 |     200 |      1.53263e+06 |     0.04  | 0.01 |

**Range:** clustering fades by about 25 km.
**County width:** median 103 km (square root of area).
**Decision:** single counties: 23 validation blocks (3,312–49,159 segments each).
The mapping is in data/clean/county_blocks.csv (columns county, block); tier2_ml.ipynb reads it.

**Conley cutoffs for Sprint 2:** 12, 25 and 50 km (½×, 1× and 2× the range).
